#!/usr/bin/env python3
"""Measure golden reference clips (clinch_knee_clip1, sweep_throw_clip2) and old engine_scene_test2
on unified root speed (cm/s), summed 8-limb angular speed (deg/s), active %, longest idle streak,
and both-active overlap."""
import json, math
import numpy as np

H_CM = 172.0
GOLDEN_FILES = [
    "/workspace/aidiscussion-golden/keypoints/clinch_knee_clip1_fullbody_tracks.json",
    "/workspace/aidiscussion-golden/keypoints/sweep_throw_clip2_fullbody_tracks.json",
]

# 8 main limb segments using COCO-17 indices
SEGMENTS_2D = [
    (5, 7), (7, 9),     # L upper arm, L forearm
    (6, 8), (8, 10),    # R upper arm, R forearm
    (11, 13), (13, 15), # L thigh, L shin
    (12, 14), (14, 16), # R thigh, R shin
]

def ang_diff_deg(a1, a2):
    d = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
    return abs(math.degrees(d))

def extract_golden_series(path):
    d = json.load(open(path))
    fps = float(d["fps"])
    frames = d["frames"]
    n = len(frames)
    fnames = sorted(frames[0]["fighters"].keys())
    out = {"clip_id": d["clip_id"], "fps": fps, "n_frames": n, "fighters": {}}
    for fn in fnames:
        rspd = np.zeros(n)
        lspd = np.zeros(n)
        prev_j = None
        for fi, fr in enumerate(frames):
            fobj = fr["fighters"][fn]
            rs = fobj.get("root_speed_Hs")
            if rs is not None and np.isfinite(rs):
                rspd[fi] = float(rs) * H_CM
            j = np.array(fobj["joints_rel_H"], float)  # (17, 2)
            if fi > 0 and prev_j is not None:
                s = 0.0
                for a, b in SEGMENTS_2D:
                    if np.all(np.isfinite(j[[a, b]])) and np.all(np.isfinite(prev_j[[a, b]])):
                        v0 = prev_j[b] - prev_j[a]
                        v1 = j[b] - j[a]
                        if np.linalg.norm(v0) > 1e-4 and np.linalg.norm(v1) > 1e-4:
                            s += ang_diff_deg(math.atan2(v0[1], v0[0]), math.atan2(v1[1], v1[0])) * fps
                lspd[fi] = s
            prev_j = j
        if n > 1:
            rspd[0], lspd[0] = rspd[1], lspd[1]
        out["fighters"][fn] = {"root_spd": rspd, "limb_spd": lspd}
    return out

def q_rot(q, v):
    x, y, z, w = q
    qv = np.array([x, y, z])
    t = 2.0 * np.cross(qv, v)
    return v + w * t + np.cross(qv, t)

def q_mul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return np.array([
        aw*bx + ax*bw + ay*bz - az*by,
        aw*by - ax*bz + ay*bw + az*bx,
        aw*bz + ax*by - ay*bx + az*bw,
        aw*bw - ax*bx - ay*by - az*bz
    ])

def measure_compiled(compiled_path, skel_path):
    sc = json.load(open(compiled_path))
    sk = json.load(open(skel_path))
    # sk may be {"dark_v1": {"bones": [...]}} or {"bones": [...]}
    if "bones" in sk:
        bones = sk["bones"]
    else:
        first_val = next(iter(sk.values()))
        bones = first_val["bones"] if isinstance(first_val, dict) and "bones" in first_val else first_val
    parent = {b["name"]: b["parent"] for b in bones}
    order = [b["name"] for b in bones]
    fps = float(sc["fps"])
    n = int(sc["n_frames"])
    LIMB_PAIRS_3D = [
        ("upperarm_l", "lowerarm_l"), ("lowerarm_l", "hand_l"),
        ("upperarm_r", "lowerarm_r"), ("lowerarm_r", "hand_r"),
        ("thigh_l", "calf_l"), ("calf_l", "foot_l"),
        ("thigh_r", "calf_r"), ("calf_r", "foot_r"),
    ]
    need = {"root", "pelvis", "spine_01", "spine_02", "spine_03", "spine_04", "spine_05",
            "clavicle_l", "upperarm_l", "lowerarm_l", "hand_l",
            "clavicle_r", "upperarm_r", "lowerarm_r", "hand_r",
            "thigh_l", "calf_l", "foot_l", "thigh_r", "calf_r", "foot_r"}
    out = {"clip_id": sc["scene_id"], "fps": fps, "n_frames": n, "fighters": {}}
    for slot, aobj in sc["actors"].items():
        tr = aobj["tracks"]
        cs_pos = {bn: np.zeros((n, 3)) for bn in tr if bn in need}
        for fi in range(n):
            p_map, q_map = {}, {}
            for bn in order:
                if bn not in tr: continue
                lp = np.array(tr[bn]["pos"][fi], float)
                lq = np.array(tr[bn]["rot"][fi], float)
                par = parent.get(bn, "None")
                if par not in p_map:
                    p_map[bn], q_map[bn] = lp, lq
                else:
                    p_map[bn] = p_map[par] + q_rot(q_map[par], lp)
                    q_map[bn] = q_mul(q_map[par], lq)
                if bn in cs_pos:
                    cs_pos[bn][fi] = p_map[bn]
        pel = cs_pos["pelvis"]
        rspd = np.zeros(n)
        lspd = np.zeros(n)
        for fi in range(1, n):
            rspd[fi] = float(np.linalg.norm(pel[fi] - pel[fi-1]) * fps)
            s = 0.0
            for a, b in LIMB_PAIRS_3D:
                if a in cs_pos and b in cs_pos:
                    v0 = cs_pos[b][fi-1] - cs_pos[a][fi-1]
                    v1 = cs_pos[b][fi] - cs_pos[a][fi]
                    n0, n1 = np.linalg.norm(v0), np.linalg.norm(v1)
                    if n0 > 1e-4 and n1 > 1e-4:
                        c = float(np.clip(np.dot(v0, v1) / (n0 * n1), -1.0, 1.0))
                        s += math.degrees(math.acos(c)) * fps
            lspd[fi] = s
        if n > 1:
            rspd[0], lspd[0] = rspd[1], lspd[1]
        out["fighters"][slot] = {"root_spd": rspd, "limb_spd": lspd}
    return out

def longest_false_streak(mask):
    best = cur = 0
    for v in mask:
        if not v:
            cur += 1
            if cur > best: best = cur
        else:
            cur = 0
    return best

def eval_thresholds(series, root_thr, limb_thr):
    fnames = sorted(series["fighters"].keys())
    masks = {}
    stats = {}
    for fn in fnames:
        r = series["fighters"][fn]["root_spd"]
        l = series["fighters"][fn]["limb_spd"]
        m = (r >= root_thr) | (l >= limb_thr)
        masks[fn] = m
        stats[fn] = {
            "active_pct": round(100.0 * float(np.mean(m)), 2),
            "longest_idle_f": int(longest_false_streak(m)),
            "root_med_cm_s": round(float(np.median(r)), 1),
            "limb_med_deg_s": round(float(np.median(l)), 1),
        }
    both = masks[fnames[0]] & masks[fnames[1]]
    return {
        "clip_id": series["clip_id"],
        "n_frames": series["n_frames"],
        "fps": series["fps"],
        "fighters": stats,
        "both_active_pct": round(100.0 * float(np.mean(both)), 2),
    }

g_series = [extract_golden_series(p) for p in GOLDEN_FILES]
old_s2 = measure_compiled("/workspace/engine-scene-test2/out/scene_compiled.json", "/workspace/engine-scene-test2/out/skeleton_info.json")

for s in g_series + [old_s2]:
    print(f"=== {s['clip_id']} ({s['n_frames']}f @ {s['fps']}fps) ===")
    for fn, d in s["fighters"].items():
        r, l = d["root_spd"], d["limb_spd"]
        print(f"  {fn:6s}: root_cm/s p5={np.percentile(r,5):5.1f} p10={np.percentile(r,10):5.1f} p25={np.percentile(r,25):5.1f} med={np.median(r):5.1f} p90={np.percentile(r,90):5.1f} | limb_deg/s p5={np.percentile(l,5):6.1f} p10={np.percentile(l,10):6.1f} p25={np.percentile(l,25):6.1f} med={np.median(l):6.1f} p90={np.percentile(l,90):6.1f}")

print("\n=== THRESHOLD SWEEP ===")
for rthr, lthr in [(15.0, 120.0), (20.0, 150.0), (25.0, 180.0), (30.0, 220.0), (35.0, 250.0)]:
    print(f"Threshold: root >= {rthr} cm/s OR limb >= {lthr} deg/s")
    for s in g_series + [old_s2]:
        e = eval_thresholds(s, rthr, lthr)
        fstr = " | ".join(f"{fn}: act={v['active_pct']:6.2f}% idleMax={v['longest_idle_f']:3d}f" for fn, v in e["fighters"].items())
        print(f"  {e['clip_id']:20s}: both={e['both_active_pct']:6.2f}% | {fstr}")

# Choose principled golden-derived threshold: root >= 25 cm/s OR summed 8-limb angular speed >= 180 deg/s
chosen = {"root_cm_s": 25.0, "limb_deg_s": 180.0}
report = {
    "thresholds": chosen,
    "golden_clips": [eval_thresholds(s, chosen["root_cm_s"], chosen["limb_deg_s"]) for s in g_series],
    "old_scene_test2": eval_thresholds(old_s2, chosen["root_cm_s"], chosen["limb_deg_s"]),
}
report["golden_both_active_min_pct"] = min(c["both_active_pct"] for c in report["golden_clips"])
report["golden_both_active_median_pct"] = round(float(np.median([c["both_active_pct"] for c in report["golden_clips"]])), 2)
json.dump(report, open("/workspace/engine-both-active/golden_thresholds.json", "w"), indent=2)
print("\nSaved /workspace/engine-both-active/golden_thresholds.json")
