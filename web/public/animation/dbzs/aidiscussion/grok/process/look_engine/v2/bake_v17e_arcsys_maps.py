#!/usr/bin/env python3
"""
bake_v17e_arcsys_maps.py — Headless Blender 5.2 ArcSys/DBFZ Map Baker for SKM_Fighter_v17e
Produces per-class (FACE, BODY, CLOTH, HAIR) 1024x1024 UV textures from SKM_Fighter_v17e.fbx:
  1) T_Look_CustomNormal_<CLASS>.png — Sphere-proxy (face) & smoothed hair-clump radial normals
  2) T_Look_ILM_Bias_<CLASS>.png     — ArcSys ILM shadow-threshold bias (R=bias, G=rim, B=soft)
  3) T_Look_UVLineMask_<CLASS>.png   — UV-aligned interior ink lines (creases, folds, seams, hair clumps)
Zero manual steps; pure scripted geometry -> UV rasterization.
"""
import math, os, sys, json
import bpy, bmesh
import numpy as np
from mathutils import Vector

OUT_DIR = "C:/AI/Tools/anim-studio/grok_engine/look/v2_bake/maps"
FBX_PATH = "C:/AI/Tools/anim-studio/grok_engine/look/v2_bake/SKM_Fighter_v17e.fbx"
RES = 1024
os.makedirs(OUT_DIR, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=FBX_PATH)

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
print(f"[Baker] Imported {len(meshes)} mesh objects")

# Classify each material slot name into FACE, BODY, CLOTH, HAIR, or OTHER
def classify_mat(name, slot_idx):
    lo = (name or "").lower()
    if "face" in lo and ("skin" in lo or "00_face_00" in lo or slot_idx in (0, 10, 11)):
        return "FACE"
    if "hair" in lo:
        return "HAIR"
    if "cloth" in lo or "tops" in lo or "shoe" in lo or "coat" in lo or "skirt" in lo:
        return "CLOTH"
    if "body" in lo or "skin" in lo:
        return "BODY"
    return "OTHER"

# Collect all mesh geometry in world space
all_verts = []
for obj in meshes:
    mat_w = obj.matrix_world
    for v in obj.data.vertices:
        all_verts.append(mat_w @ v.co)
all_verts_np = np.array([[v.x, v.y, v.z] for v in all_verts], dtype=np.float32)
z_min, z_max = float(all_verts_np[:, 2].min()), float(all_verts_np[:, 2].max())
H = max(1e-3, z_max - z_min)
# Head sphere proxy center (at ~88% of character height, slightly behind front face)
head_center = np.array([
    float(np.median(all_verts_np[:, 0])),
    float(np.median(all_verts_np[:, 1])) + 0.02 * H,
    z_min + 0.875 * H
], dtype=np.float32)
print(f"[Baker] Bounds Z=[{z_min:.2f}, {z_max:.2f}] H={H:.2f} head_center={head_center.tolist()}")

# Rasterization helpers (pure numpy — blazing fast in Blender's Python!)
def draw_line_uv(img, u0, v0, u1, v1, val=0.0, thickness=2):
    x0, y0 = int(round(u0 * (RES - 1))), int(round((1.0 - v0) * (RES - 1)))
    x1, y1 = int(round(u1 * (RES - 1))), int(round((1.0 - v1) * (RES - 1)))
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    xs = np.round(np.linspace(x0, x1, steps + 1)).astype(np.int32)
    ys = np.round(np.linspace(y0, y1, steps + 1)).astype(np.int32)
    r = max(1, thickness // 2)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            xx = np.clip(xs + dx, 0, RES - 1)
            yy = np.clip(ys + dy, 0, RES - 1)
            img[yy, xx] = np.minimum(img[yy, xx], val)

def raster_tri_rgb(img, mask, uvs, cols):
    # uvs: (3,2) in [0,1], cols: (3,3) in [0,1]
    pts = np.stack([uvs[:, 0] * (RES - 1), (1.0 - uvs[:, 1]) * (RES - 1)], axis=1)
    x0 = max(0, int(math.floor(pts[:, 0].min())))
    x1 = min(RES - 1, int(math.ceil(pts[:, 0].max())))
    y0 = max(0, int(math.floor(pts[:, 1].min())))
    y1 = min(RES - 1, int(math.ceil(pts[:, 1].max())))
    if x1 <= x0 or y1 <= y0 or (x1 - x0) * (y1 - y0) > 250000:
        return
    ax, ay = pts[0]; bx, by = pts[1]; cx, cy = pts[2]
    denom = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    if abs(denom) < 1e-6:
        return
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1, dtype=np.float32), np.arange(y0, y1 + 1, dtype=np.float32))
    w0 = ((by - cy) * (gx - cx) + (cx - bx) * (gy - cy)) / denom
    w1 = ((cy - ay) * (gx - cx) + (ax - cx) * (gy - cy)) / denom
    w2 = 1.0 - w0 - w1
    inside = (w0 >= -1e-3) & (w1 >= -1e-3) & (w2 >= -1e-3)
    if not np.any(inside):
        return
    c = (w0[..., None] * cols[0] + w1[..., None] * cols[1] + w2[..., None] * cols[2])
    sub = img[y0:y1+1, x0:x1+1]
    sub[inside] = c[inside]
    mask[y0:y1+1, x0:x1+1][inside] = True

# Allocate per-class buffers
CLASSES = ("FACE", "BODY", "CLOTH", "HAIR")
cn_buf = {c: np.full((RES, RES, 3), 0.5, dtype=np.float32) for c in CLASSES}
cn_msk = {c: np.zeros((RES, RES), dtype=bool) for c in CLASSES}
ilm_buf = {c: np.full((RES, RES, 3), [0.5, 0.35, 0.15], dtype=np.float32) for c in CLASSES}
ilm_msk = {c: np.zeros((RES, RES), dtype=bool) for c in CLASSES}
ink_buf = {c: np.ones((RES, RES), dtype=np.float32) for c in CLASSES}

slot_map_report = []

for obj in meshes:
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    uv_layer = bm.loops.layers.uv.active
    if uv_layer is None:
        bm.free()
        continue

    mat_w = obj.matrix_world
    n_mat = mat_w.to_3x3().inverted().transposed()
    slot_classes = {}
    for si, ms in enumerate(obj.material_slots):
        mname = ms.material.name if ms.material else f"slot_{si}"
        cls = classify_mat(mname, si)
        slot_classes[si] = cls
        slot_map_report.append({"obj": obj.name, "slot": si, "mat": mname, "class": cls})

    # Precompute smoothed vertex normals (2-pass Laplacian smoothing for hair clumps!)
    v_world = {v.index: np.array(mat_w @ v.co, dtype=np.float32) for v in bm.verts}
    v_norm = {}
    for v in bm.verts:
        wn = (n_mat @ v.normal).normalized()
        v_norm[v.index] = np.array([wn.x, wn.y, wn.z], dtype=np.float32)
    smooth_n = dict(v_norm)
    for _ in range(3):
        nxt = {}
        for v in bm.verts:
            acc = smooth_n[v.index].copy() * 2.0
            for e in v.link_edges:
                acc += smooth_n[e.other_vert(v).index]
            nrm = np.linalg.norm(acc) + 1e-6
            nxt[v.index] = acc / nrm
        smooth_n = nxt

    # Per-vertex geometric concavity / crease score for ILM shadow-threshold bias!
    v_concav = {}
    for v in bm.verts:
        angles = []
        for e in v.link_edges:
            if len(e.link_faces) == 2:
                f0, f1 = e.link_faces[0], e.link_faces[1]
                ang = f0.normal.angle(f1.normal, 0.0)
                # Concave vs convex check
                c_diff = f1.calc_center_median() - f0.calc_center_median()
                sign = 1.0 if f0.normal.dot(c_diff) > 0 else -1.0
                angles.append(sign * ang)
        v_concav[v.index] = float(np.mean(angles)) if angles else 0.0

    # 1) Bake Custom Normals + ILM Shadow Bias per triangle
    for f in bm.faces:
        cls = slot_classes.get(f.material_index, "OTHER")
        if cls not in CLASSES:
            continue
        loops = list(f.loops)
        for ti in range(1, len(loops) - 1):
            tri = (loops[0], loops[ti], loops[ti + 1])
            uvs = np.array([[lp[uv_layer].uv.x % 1.0, lp[uv_layer].uv.y % 1.0] for lp in tri], dtype=np.float32)
            cn_cols = []
            ilm_cols = []
            for lp in tri:
                vi = lp.vert.index
                p = v_world[vi]
                if cls == "FACE":
                    # Analytic sphere-proxy normal centered behind nose bridge (ArcSys face shading!)
                    sn = p - head_center
                    sn = sn / (np.linalg.norm(sn) + 1e-6)
                    # Blend 85% sphere proxy + 15% smoothed mesh normal
                    n_out = 0.85 * sn + 0.15 * smooth_n[vi]
                    n_out = n_out / (np.linalg.norm(n_out) + 1e-6)
                elif cls == "HAIR":
                    # Smoothed hair-clump normal blended with crown radial vector
                    rad = p - head_center
                    rad = rad / (np.linalg.norm(rad) + 1e-6)
                    n_out = 0.65 * smooth_n[vi] + 0.35 * rad
                    n_out = n_out / (np.linalg.norm(n_out) + 1e-6)
                else:
                    n_out = smooth_n[vi]
                cn_cols.append(n_out * 0.5 + 0.5)

                # ILM Shadow Bias: R=bias (concave/under-chin < 0.5 pushes into shadow earlier; face front > 0.5 stays lit)
                conc = v_concav[vi]
                bias = 0.5 - 0.38 * np.tanh(conc * 2.2)
                if cls == "FACE":
                    # Keep central face lit, bias under-chin/neck toward shadow
                    dz = (p[2] - head_center[2]) / (0.12 * H + 1e-6)
                    bias = np.clip(0.58 + 0.14 * np.tanh(dz) - 0.18 * max(0.0, conc), 0.15, 0.88)
                elif cls == "CLOTH":
                    bias = np.clip(0.48 - 0.42 * np.tanh(conc * 2.5), 0.12, 0.85)
                rim = 0.78 if cls == "HAIR" else (0.55 if cls == "CLOTH" else 0.30)
                ilm_cols.append([float(bias), float(rim), 0.12])
            raster_tri_rgb(cn_buf[cls], cn_msk[cls], uvs, np.array(cn_cols, dtype=np.float32))
            raster_tri_rgb(ilm_buf[cls], ilm_msk[cls], uvs, np.array(ilm_cols, dtype=np.float32))

    # 2) Bake UV-Aligned Interior Ink Line-Mask (creases, folds, UV seams, hair clump boundaries!)
    # Dihedral angle thresholds tuned per material class for crisp anime line density!
    thresh_deg = {"CLOTH": 17.0, "HAIR": 20.0, "FACE": 26.0, "BODY": 22.0}
    thick_px = {"CLOTH": 3, "HAIR": 3, "FACE": 2, "BODY": 2}
    for e in bm.edges:
        if not e.link_faces:
            continue
        cls = slot_classes.get(e.link_faces[0].material_index, "OTHER")
        if cls not in CLASSES:
            continue
        is_boundary = (len(e.link_faces) == 1)
        is_crease = False
        if len(e.link_faces) == 2:
            ang_deg = math.degrees(e.link_faces[0].normal.angle(e.link_faces[1].normal, 0.0))
            if ang_deg >= thresh_deg[cls]:
                is_crease = True
            # Also detect UV seams!
            f0, f1 = e.link_faces[0], e.link_faces[1]
            u0 = [lp[uv_layer].uv.copy() for lp in f0.loops if lp.vert in e.verts]
            u1 = [lp[uv_layer].uv.copy() for lp in f1.loops if lp.vert in e.verts]
            if len(u0) == 2 and len(u1) == 2:
                d_uv = min((u0[0]-u1[0]).length + (u0[1]-u1[1]).length, (u0[0]-u1[1]).length + (u0[1]-u1[0]).length)
                if d_uv > 0.02:
                    is_boundary = True
        if is_boundary or is_crease:
            for f in e.link_faces:
                fcls = slot_classes.get(f.material_index, "OTHER")
                if fcls not in CLASSES:
                    continue
                lps = [lp for lp in f.loops if lp.vert in e.verts]
                if len(lps) == 2:
                    uv0, uv1 = lps[0][uv_layer].uv, lps[1][uv_layer].uv
                    if abs(uv0.x - uv1.x) < 0.4 and abs(uv0.y - uv1.y) < 0.4:
                        draw_line_uv(ink_buf[fcls], uv0.x % 1.0, uv0.y % 1.0, uv1.x % 1.0, uv1.y % 1.0,
                                     val=0.0 if is_crease else 0.12, thickness=thick_px[fcls])
    bm.free()

# Save PNGs via Blender's native Image API (zero extra deps!)
def save_png(arr_rgb_or_gray, path):
    if arr_rgb_or_gray.ndim == 2:
        rgba = np.stack([arr_rgb_or_gray, arr_rgb_or_gray, arr_rgb_or_gray, np.ones_like(arr_rgb_or_gray)], axis=-1)
    else:
        rgba = np.concatenate([arr_rgb_or_gray, np.ones((RES, RES, 1), dtype=np.float32)], axis=-1)
    # Flip Y for Blender bottom-up image pixels
    rgba = np.flipud(np.clip(rgba, 0.0, 1.0))
    img = bpy.data.images.new(os.path.basename(path), width=RES, height=RES, alpha=True)
    img.pixels.foreach_set(rgba.ravel())
    img.filepath_raw = path
    img.file_format = "PNG"
    img.save()
    bpy.data.images.remove(img)

stats = {}
for c in CLASSES:
    p_cn = f"{OUT_DIR}/T_Look_CustomNormal_{c}.png"
    p_ilm = f"{OUT_DIR}/T_Look_ILM_Bias_{c}.png"
    p_ink = f"{OUT_DIR}/T_Look_UVLineMask_{c}.png"
    save_png(cn_buf[c], p_cn)
    save_png(ilm_buf[c], p_ilm)
    save_png(ink_buf[c], p_ink)
    stats[c] = {
        "uv_coverage_pct": round(float(np.mean(cn_msk[c]) * 100.0), 2),
        "ink_line_coverage_pct": round(float(np.mean(ink_buf[c] < 0.5) * 100.0), 2),
        "ilm_mean_bias": round(float(np.mean(ilm_buf[c][ilm_msk[c], 0])) if np.any(ilm_msk[c]) else 0.5, 3),
    }

report = {"slots": slot_map_report, "baked_stats": stats}
open(f"{OUT_DIR}/bake_report.json", "w").write(json.dumps(report, indent=2))
print("[Baker] DONE:", json.dumps(stats))
