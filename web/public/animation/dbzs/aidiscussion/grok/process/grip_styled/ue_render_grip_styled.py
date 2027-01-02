#!/usr/bin/env python3
"""
ue_render_grip_styled.py — UE 5.8 Loader for Styled Grip Engage v1
Applies Look Engine v2 (ArcSys CustomNormal + ILM + UVLineMask) on CLOTH & HAIR
while preserving original Body (dark leggings/boots) & Face/Eye slots, plus stormy canyon sky.
"""
import json, math, os, time
import unreal

t0 = time.time()
COMP_JSON = os.environ["GRIP_COMPILED_JSON"]
LOOK_JSON = os.environ["GRIP_LOOK_JSON"]
OUT_DIR = "C:/AI/Tools/anim-studio/unreal_target_dev/FightStage/Saved/MovieRenders/grip_styled_v1"
ROOT = "/Game/GrokEngineScene/GripStyled"
ANIM_DIR = f"{ROOT}/Anims"
MAT_DIR = f"{ROOT}/Materials"
TEX_DIR = f"{ROOT}/Textures"
SEQ_DIR = f"{ROOT}/Seq"
MAP_PATH = f"{ROOT}/L_GripStyled"

comp = json.load(open(COMP_JSON, encoding="utf-8"))
look = json.load(open(LOOK_JSON, encoding="utf-8"))
fps = int(comp["fps"])
n_frames = int(comp["n_frames"])

EAL = unreal.EditorAssetLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()
MEL = unreal.MaterialEditingLibrary
ed_sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)

wp = ed_sub.get_editor_world().get_path_name().split(".")[0]
if wp != MAP_PATH:
    raise RuntimeError(f"Launch directly on {MAP_PATH}; current world: {wp}")

for d in (ROOT, ANIM_DIR, MAT_DIR, TEX_DIR, SEQ_DIR):
    EAL.make_directory(d)

# Clean old dynamic cameras/drivers if any
for a in list(sub.get_all_level_actors()):
    lbl = a.get_actor_label()
    cls = a.get_class().get_name()
    if cls == "FightEventDriver" or lbl.startswith(("GripCam_", "Grip_StormySky", "Grip_DesertFloor")):
        sub.destroy_actor(a)

by_label = {a.get_actor_label(): a for a in sub.get_all_level_actors()}

def import_png_tex(src_path, asset_name, srgb=False):
    dest = f"{TEX_DIR}/{asset_name}"
    if EAL.does_asset_exist(dest):
        return unreal.load_asset(dest)
    if not os.path.exists(src_path):
        return None
    task = unreal.AssetImportTask()
    task.filename = src_path
    task.destination_path = TEX_DIR
    task.destination_name = asset_name
    task.automated = True
    task.replace_existing = True
    task.save = True
    AT.import_asset_tasks([task])
    tex = unreal.load_asset(dest)
    if tex is not None:
        tex.set_editor_property("srgb", bool(srgb))
        EAL.save_loaded_asset(tex)
    return tex

# 1. Stormy Sky & Cloud materials from look_grip_v1.json
env = look["environment"]
def make_storm_sky_mat(name, is_cloud=False):
    p = f"{MAT_DIR}/{name}"
    if EAL.does_asset_exist(p):
        EAL.delete_asset(p)
    mat = AT.create_asset(name, MAT_DIR, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    hz = env["sky_horizon_rgb"]; zn = env["sky_zenith_rgb"]; cl = env["cloud_tint_rgb"]
    c0 = f"float3({hz[0]:.4f},{hz[1]:.4f},{hz[2]:.4f})"
    c1 = f"float3({zn[0]:.4f},{zn[1]:.4f},{zn[2]:.4f})"
    cc = f"float3({cl[0]:.4f},{cl[1]:.4f},{cl[2]:.4f})"
    custom = MEL.create_material_expression(mat, unreal.MaterialExpressionCustom, -220, 0)
    custom.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
    wp_node = MEL.create_material_expression(mat, unreal.MaterialExpressionWorldPosition, -500, 0)
    inp = unreal.CustomInput(); inp.set_editor_property("input_name", "WP")
    custom.set_editor_property("inputs", [inp])
    if is_cloud:
        custom.set_editor_property("code", (
            f"float b = 0.5 + 0.5*sin(WP.x*0.002 + WP.z*0.003);"
            f"return lerp({cc} * 0.65, {c0} * 0.95, smoothstep(0.25, 0.78, b));"
        ))
    else:
        custom.set_editor_property("code", (
            f"float t = saturate((WP.z + 200.0) / 2600.0);"
            f"float3 base = lerp({c0}, {c1}, pow(t, 0.65));"
            f"float diag = WP.x * 0.0014 + WP.z * 0.0022;"
            f"float n1 = 0.5 + 0.5*sin(diag + sin(WP.x*0.0009 - WP.z*0.0018)*2.1);"
            f"float n2 = 0.5 + 0.5*cos(WP.x*0.0031 - WP.z*0.0025 + n1*1.8);"
            f"float cloud = smoothstep(0.32, 0.78, n1*0.62 + n2*0.38);"
            f"float3 col = lerp(base, {cc} * 0.72, cloud * 0.68);"
            f"float rim = smoothstep(0.62, 0.88, n2) * (1.0 - t*0.5);"
            f"return lerp(col, {c0} * 1.15, rim * 0.25);"
        ))
    MEL.connect_material_expressions(wp_node, "", custom, "WP")
    MEL.connect_material_property(custom, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.recompile_material(mat)
    EAL.save_loaded_asset(mat)
    return mat

m_sky = make_storm_sky_mat("M_Grip_StormySky", is_cloud=False)
m_cld = make_storm_sky_mat("M_Grip_StormCloud", is_cloud=True)
if "SkyGradient" in by_label:
    by_label["SkyGradient"].static_mesh_component.set_material(0, m_sky)
for lbl, a in by_label.items():
    if lbl.startswith("Cloud_") and isinstance(a, unreal.StaticMeshActor):
        a.static_mesh_component.set_material(0, m_cld)


# Spawn stormy-sky + distant canyon mesa backdrop behind fighters (so close brown cliff wall doesn't block the stormy sky!)
def make_storm_backdrop_mat():
    p = f"{MAT_DIR}/M_Grip_StormBackdrop"
    if EAL.does_asset_exist(p): EAL.delete_asset(p)
    mat = AT.create_asset("M_Grip_StormBackdrop", MAT_DIR, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    hz = env["sky_horizon_rgb"]; zn = env["sky_zenith_rgb"]; cl = env["cloud_tint_rgb"]
    ms = env.get("mesa_rgb", [0.26, 0.22, 0.20])
    c0 = f"float3({hz[0]:.4f},{hz[1]:.4f},{hz[2]:.4f})"
    c1 = f"float3({zn[0]:.4f},{zn[1]:.4f},{zn[2]:.4f})"
    cc = f"float3({cl[0]:.4f},{cl[1]:.4f},{cl[2]:.4f})"
    cm = f"float3({ms[0]:.4f},{ms[1]:.4f},{ms[2]:.4f})"
    custom = MEL.create_material_expression(mat, unreal.MaterialExpressionCustom, -220, 0)
    custom.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
    wp_node = MEL.create_material_expression(mat, unreal.MaterialExpressionWorldPosition, -500, 0)
    inp = unreal.CustomInput(); inp.set_editor_property("input_name", "WP")
    custom.set_editor_property("inputs", [inp])
    custom.set_editor_property("code", (
        f"float t = saturate((WP.z - 50.0) / 360.0);"
        f"float3 sky = lerp({c0}, {c1}, pow(t, 0.75));"
        f"float2 p = float2(WP.x, WP.z) * 0.009;"
        f"float n1 = 0.5 + 0.5*sin(p.x*1.1 - p.y*1.4 + sin(p.x*0.6 + p.y*0.8)*2.1);"
        f"float n2 = 0.5 + 0.5*cos(p.x*2.7 - p.y*2.1 + n1*2.4);"
        f"float n3 = 0.5 + 0.5*sin(p.x*6.2 + p.y*4.8 - n2*2.0);"
        f"float n4 = 0.5 + 0.5*cos(p.x*13.5 - p.y*11.0 + n3*1.7);"
        f"float cld = n1*0.42 + n2*0.28 + n3*0.18 + n4*0.12;"
        f"float cBand1 = smoothstep(0.34, 0.52, cld);"
        f"float cBand2 = smoothstep(0.56, 0.76, cld);"
        f"float3 col = lerp(sky * 1.12, {cc} * 0.72, cBand1);"
        f"col = lerp(col, {cc} * 0.42, cBand2);"
        f"float wisp = smoothstep(0.68, 0.86, n3*0.55 + n4*0.45) * (1.0 - cBand2*0.6);"
        f"col = lerp(col, {c0} * 1.38, wisp * 0.38);"
        f"float m1 = smoothstep(0.42, 0.82, 0.5 + 0.5*sin(WP.x*0.0055 + 0.8));"
        f"float m2 = abs(sin(WP.x*0.022 + 0.4)) * 22.0 + abs(cos(WP.x*0.053)) * 9.0;"
        f"float mesaH = 52.0 + 62.0*m1 + m2;"
        f"float isMesa = 1.0 - smoothstep(mesaH - 2.0, mesaH + 2.0, WP.z);"
        f"float crag = 0.5 + 0.5*sin(WP.x*0.08 + sin(WP.z*0.05)*2.2);"
        f"float3 mesaCol = lerp({cm} * 0.42, {cm} * 1.08, smoothstep(0.35, 0.65, crag));"
        f"float rimLine = smoothstep(0.08, 0.0, abs(crag - 0.5));"
        f"mesaCol = lerp(mesaCol, float3(0.04, 0.04, 0.06), rimLine * 0.45);"
        f"return lerp(col, mesaCol, isMesa);"
    ))
    MEL.connect_material_expressions(wp_node, "", custom, "WP")
    MEL.connect_material_property(custom, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.recompile_material(mat)
    EAL.save_loaded_asset(mat)
    return mat

def make_desert_ground_mat():
    p = f"{MAT_DIR}/M_Grip_DesertGround"
    if EAL.does_asset_exist(p): EAL.delete_asset(p)
    mat = AT.create_asset("M_Grip_DesertGround", MAT_DIR, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    gr = env.get("ground_rgb", [0.23, 0.21, 0.21])
    cg = f"float3({gr[0]:.4f},{gr[1]:.4f},{gr[2]:.4f})"
    custom = MEL.create_material_expression(mat, unreal.MaterialExpressionCustom, -220, 0)
    custom.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
    wp_node = MEL.create_material_expression(mat, unreal.MaterialExpressionWorldPosition, -500, 0)
    inp = unreal.CustomInput(); inp.set_editor_property("input_name", "WP")
    custom.set_editor_property("inputs", [inp])
    custom.set_editor_property("code", (
        f"float n1 = 0.5 + 0.5*sin(WP.x*0.025 + sin(WP.y*0.022)*1.8)*cos(WP.y*0.028);"
        f"float n2 = 0.5 + 0.5*sin(WP.x*0.095 - WP.y*0.085 + n1*2.0);"
        f"float3 c = lerp({cg}*0.72, {cg}*1.14, smoothstep(0.32, 0.68, n1*0.65+n2*0.35));"
        f"return lerp(c, {cg}*0.45, smoothstep(0.06, 0.0, abs(n2 - 0.5))*0.35);"
    ))
    MEL.connect_material_expressions(wp_node, "", custom, "WP")
    MEL.connect_material_property(custom, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.recompile_material(mat)
    EAL.save_loaded_asset(mat)
    return mat

m_bd = make_storm_backdrop_mat()
m_gr = make_desert_ground_mat()
cube_mesh = unreal.load_asset("/Engine/BasicShapes/Cube")
bd_a = sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0.0, -520.0, 220.0))
bd_a.set_actor_label("Grip_StormySkyCard")
bd_a.static_mesh_component.set_static_mesh(cube_mesh)
bd_a.set_actor_scale3d(unreal.Vector(36.0, 0.2, 16.0))
bd_a.static_mesh_component.set_material(0, m_bd)
if "Ground" in by_label:
    by_label["Ground"].static_mesh_component.set_material(0, m_gr)
fl_a = sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0.0, 0.0, -5.0))
fl_a.set_actor_label("Grip_DesertFloor")
fl_a.static_mesh_component.set_static_mesh(cube_mesh)
fl_a.set_actor_scale3d(unreal.Vector(50.0, 50.0, 0.1))
fl_a.static_mesh_component.set_material(0, m_gr)

# Lighting & Fog from look.json
if "Sun" in by_label:
    sun = by_label["Sun"]
    k = look["lighting"]["key"]
    sun.set_actor_rotation(unreal.Rotator(0.0, float(k["pitch_deg"]), float(k["yaw_deg"])), False)
    sun.light_component.set_intensity(float(k["intensity"]))
    kc = k["color_rgb"]
    sun.light_component.set_light_color(unreal.LinearColor(kc[0], kc[1], kc[2], 1.0))

if "HeightHaze" in by_label:
    try:
        fc = by_label["HeightHaze"].component
        fc.set_fog_density(float(env["fog_density"]))
        c = env["fog_color_rgb"]
        fc.set_fog_inscattering_color(unreal.LinearColor(c[0], c[1], c[2], 1.0))
    except Exception as e:
        print("[GripStyled] fog skip:", e)

def apply_pp(pps):
    p = look["post"]
    def put(name, val):
        try:
            pps.set_editor_property("override_" + name, True)
            pps.set_editor_property(name, val)
        except Exception:
            pass
    put("color_saturation", unreal.Vector4(p["saturation"], p["saturation"], p["saturation"], 1.0))
    put("color_contrast", unreal.Vector4(p["contrast"], p["contrast"], p["contrast"], 1.0))
    put("color_gamma", unreal.Vector4(p["gamma"], p["gamma"], p["gamma"], 1.0))
    g = p["gain_rgb"]
    put("color_gain", unreal.Vector4(g[0], g[1], g[2], 1.0))
    put("vignette_intensity", float(p["vignette"]))
    put("bloom_intensity", float(p["bloom_intensity"]))
    put("motion_blur_amount", 0.0)
    return pps

for pp_lbl in ("PP_Canyon", "PP"):
    if pp_lbl in by_label:
        by_label[pp_lbl].settings = apply_pp(by_label[pp_lbl].settings)

# 2. Look Engine v2 ArcSys Materials on CLOTH & HAIR ONLY (preserving original Body leggings & Face/Eye slots!)
maps_dir = look["toon_shading"]["shadow_bias_map"]["texture_dir"]
baked = {}
for cls in ("CLOTH", "HAIR"):
    baked[cls] = {
        "cn": import_png_tex(f"{maps_dir}/T_Look_CustomNormal_{cls}.png", f"T_Grip_CN_{cls}", srgb=False),
        "ilm": import_png_tex(f"{maps_dir}/T_Look_ILM_Bias_{cls}.png", f"T_Grip_ILM_{cls}", srgb=False),
        "ink": import_png_tex(f"{maps_dir}/T_Look_UVLineMask_{cls}.png", f"T_Grip_Ink_{cls}", srgb=False),
    }

def build_char_master(def_main):
    mname = "M_Grip_Character_v2"
    mpath = f"{MAT_DIR}/{mname}"
    if EAL.does_asset_exist(mpath):
        EAL.delete_asset(mpath)
    mat = AT.create_asset(mname, MAT_DIR, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    mat.set_editor_property("used_with_skeletal_mesh", True)
    mat.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED)
    mat.set_editor_property("opacity_mask_clip_value", 0.45)
    mat.set_editor_property("two_sided", True)

    def add_tex(pname, y, dt, lin=False):
        n = MEL.create_material_expression(mat, unreal.MaterialExpressionTextureSampleParameter2D, -720, y)
        n.set_editor_property("parameter_name", pname)
        if dt is not None: n.set_editor_property("texture", dt)
        n.set_editor_property("sampler_type", unreal.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR if lin else unreal.MaterialSamplerType.SAMPLERTYPE_COLOR)
        return n

    def add_sc(pname, val, y):
        n = MEL.create_material_expression(mat, unreal.MaterialExpressionScalarParameter, -720, y)
        n.set_editor_property("parameter_name", pname)
        n.set_editor_property("default_value", float(val))
        return n

    t_main = add_tex("MainTex", -260, def_main, False)
    t_cn   = add_tex("CustomNormalTex", -80, baked["CLOTH"]["cn"], True)
    t_ilm  = add_tex("ILMBiasTex", 100, baked["CLOTH"]["ilm"], True)
    t_ink  = add_tex("UVLineMaskTex", 280, baked["CLOTH"]["ink"], True)
    wn = MEL.create_material_expression(mat, unreal.MaterialExpressionVertexNormalWS, -720, 460)

    p_cnw  = add_sc("CustomNormalWeight", 0.0, -400)
    p_ilms = add_sc("ShadowBiasStrength", 0.0, -340)
    p_inkw = add_sc("UVLineWeight", 0.0, -280)
    p_inkt = add_sc("UVLineThreshold", 0.68, -220)

    ld = look["lighting"]["char_light_dir"]
    sh_c = look["toon_shading"]["shadow_tint_rgb"]
    ink_c = look["ink"]["ink_color_rgb"]

    custom = MEL.create_material_expression(mat, unreal.MaterialExpressionCustom, -220, 0)
    custom.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
    in_names = ["BaseCol", "CNTex", "ILMTex", "InkTex", "MeshN", "CNW", "ILMS", "InkW", "InkT"]
    c_in = []
    for nm in in_names:
        ci = unreal.CustomInput(); ci.set_editor_property("input_name", nm); c_in.append(ci)
    custom.set_editor_property("inputs", c_in)
    custom.set_editor_property("code", (
        f"float3 L = normalize(float3({ld[0]:.4f},{ld[1]:.4f},{ld[2]:.4f}));"
        f"float3 cn = normalize(CNTex * 2.0 - 1.0);"
        f"float3 N = normalize(lerp(normalize(MeshN), cn, saturate(CNW)));"
        f"float ndl = dot(N, L) * 0.5 + 0.5;"
        f"float bias = (ILMTex.r - 0.5) * ILMS;"
        f"float lit = smoothstep(0.45, 0.53, ndl + bias);"
        f"float3 shTint = float3({sh_c[0]:.4f},{sh_c[1]:.4f},{sh_c[2]:.4f});"
        f"float3 shadowCol = BaseCol * lerp(float3(0.58,0.58,0.66), shTint, 0.45);"
        f"float3 cel = lerp(shadowCol, BaseCol * 1.04, lit);"
        f"float rim = pow(saturate(1.0 - abs(dot(N, float3(0.0, 1.0, 0.0)))), 3.0) * ILMTex.g * 0.14;"
        f"cel += rim * float3(0.78, 0.85, 0.98);"
        f"float lineMask = 1.0 - smoothstep(InkT - 0.12, InkT + 0.08, InkTex.r);"
        f"float3 inkCol = float3({ink_c[0]:.4f},{ink_c[1]:.4f},{ink_c[2]:.4f});"
        f"return lerp(cel, inkCol, saturate(lineMask * InkW));"
    ))
    MEL.connect_material_expressions(t_main, "RGB", custom, "BaseCol")
    MEL.connect_material_expressions(t_cn, "RGB", custom, "CNTex")
    MEL.connect_material_expressions(t_ilm, "RGB", custom, "ILMTex")
    MEL.connect_material_expressions(t_ink, "RGB", custom, "InkTex")
    MEL.connect_material_expressions(wn, "", custom, "MeshN")
    MEL.connect_material_expressions(p_cnw, "", custom, "CNW")
    MEL.connect_material_expressions(p_ilms, "", custom, "ILMS")
    MEL.connect_material_expressions(p_inkw, "", custom, "InkW")
    MEL.connect_material_expressions(p_inkt, "", custom, "InkT")
    MEL.connect_material_property(custom, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.connect_material_property(t_main, "A", unreal.MaterialProperty.MP_OPACITY_MASK)
    MEL.recompile_material(mat)
    EAL.save_loaded_asset(mat)
    return mat

def get_main_tex(m):
    if isinstance(m, unreal.MaterialInstance):
        for tv in m.get_editor_property("texture_parameter_values"):
            if str(tv.parameter_info.name) == "MainTex" and tv.parameter_value is not None:
                return tv.parameter_value
    return None

SLOT_CLASS = {1: "CLOTH", 2: "CLOTH", 3: "HAIR", 4: "HAIR", 16: "HAIR", 17: "HAIR", 18: "HAIR"}
fa = by_label["Fighter_A"]; fb = by_label["Fighter_B"]
def_main = get_main_tex(fa.skeletal_mesh_component.get_material(1))
m_char = build_char_master(def_main)

cn_cfg = look["toon_shading"]["custom_normals"]
ilm_cfg = look["toon_shading"]["shadow_bias_map"]
uvl_cfg = look["ink"]["uv_line_mask"]

for lbl in ("Fighter_A", "Fighter_B"):
    skc = by_label[lbl].skeletal_mesh_component
    for si, cls in SLOT_CLASS.items():
        if si >= skc.get_num_materials(): continue
        mt = get_main_tex(skc.get_material(si))
        if mt is None: continue
        mi_name = f"MI_GripV1_{lbl}_{si}_{cls}"
        mi_path = f"{MAT_DIR}/{mi_name}"
        if EAL.does_asset_exist(mi_path): EAL.delete_asset(mi_path)
        mi = AT.create_asset(mi_name, MAT_DIR, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
        MEL.set_material_instance_parent(mi, m_char)
        MEL.set_material_instance_texture_parameter_value(mi, "MainTex", mt)
        bt = baked[cls]
        if bt["cn"]:  MEL.set_material_instance_texture_parameter_value(mi, "CustomNormalTex", bt["cn"])
        if bt["ilm"]: MEL.set_material_instance_texture_parameter_value(mi, "ILMBiasTex", bt["ilm"])
        if bt["ink"]: MEL.set_material_instance_texture_parameter_value(mi, "UVLineMaskTex", bt["ink"])
        MEL.set_material_instance_scalar_parameter_value(mi, "CustomNormalWeight", float(cn_cfg[f"weight_{cls.lower()}"]))
        MEL.set_material_instance_scalar_parameter_value(mi, "ShadowBiasStrength", float(ilm_cfg["strength"]))
        MEL.set_material_instance_scalar_parameter_value(mi, "UVLineWeight", float(uvl_cfg["weight_by_class"][cls]))
        MEL.set_material_instance_scalar_parameter_value(mi, "UVLineThreshold", float(uvl_cfg["threshold"]))
        EAL.save_loaded_asset(mi)
        skc.set_material(si, mi)

# 3. Position fighters + hulls at origin and write AnimSequences (57 bones incl. 30 fingers)
for lbl in ("Fighter_A", "Fighter_B", "Hull_A_dark_v17e", "Hull_B_shadow_v17e"):
    if lbl in by_label:
        by_label[lbl].set_actor_location(unreal.Vector(0, 0, 0), False, False)
        by_label[lbl].set_actor_rotation(unreal.Rotator(0, 0, 0), False)
if "Hull_A_dark_v17e" in by_label:
    by_label["Hull_A_dark_v17e"].skeletal_mesh_component.set_leader_pose_component(fa.skeletal_mesh_component)
if "Hull_B_shadow_v17e" in by_label:
    by_label["Hull_B_shadow_v17e"].skeletal_mesh_component.set_leader_pose_component(fb.skeletal_mesh_component)

def write_anim(name, skel, tracks_dict):
    p = f"{ANIM_DIR}/{name}"
    if EAL.does_asset_exist(p): EAL.delete_asset(p)
    fac = unreal.AnimSequenceFactory(); fac.target_skeleton = skel
    anim = AT.create_asset(name, ANIM_DIR, unreal.AnimSequence, fac)
    ctrl = anim.controller
    ctrl.open_bracket("GripStyledTracks", False)
    try:
        ctrl.remove_all_bone_tracks(False)
        ctrl.set_frame_rate(unreal.FrameRate(fps, 1), False)
        ctrl.set_number_of_frames(unreal.FrameNumber(max(1, n_frames - 1)), False)
        ones = [unreal.Vector(1.0, 1.0, 1.0)] * n_frames
        hundreds = [unreal.Vector(100.0, 100.0, 100.0)] * n_frames
        for bname, td in tracks_dict.items():
            pos_k = [unreal.Vector(v[0], v[1], v[2]) for v in td["pos"]]
            rot_k = [unreal.Quat(q[0], q[1], q[2], q[3]) for q in td["rot"]]
            scl_k = hundreds if bname == "Darkness" else ones
            ctrl.add_bone_curve(bname, False) if hasattr(ctrl, "add_bone_curve") else ctrl.add_bone_track(bname, False)
            ctrl.set_bone_track_keys(bname, pos_k, rot_k, scl_k, False)
    finally:
        ctrl.close_bracket(False)
    EAL.save_loaded_asset(anim)
    return anim

bound = []
anims = {}
for slot, flbl, hlbl in [("A", "Fighter_A", "Hull_A_dark_v17e"), ("B", "Fighter_B", "Hull_B_shadow_v17e")]:
    act = by_label[flbl]
    skc = act.skeletal_mesh_component
    skel = (skc.get_skinned_asset() if hasattr(skc, "get_skinned_asset") else skc.skeletal_mesh).skeleton
    anim = write_anim(f"AS_GripStyled_{slot}", skel, comp["tracks"][slot])
    anims[slot] = anim
    bound.append((act, anim))
    if hlbl in by_label:
        bound.append((by_label[hlbl], anim))

# 4. LevelSequence + Push-In Camera & Hand Close-Up Camera
seq_path = f"{SEQ_DIR}/LS_GripStyled"
if EAL.does_asset_exist(seq_path): EAL.delete_asset(seq_path)
seq = AT.create_asset("LS_GripStyled", SEQ_DIR, unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
seq.set_display_rate(unreal.FrameRate(fps, 1))
seq.set_playback_start(0)
seq.set_playback_end(n_frames)

for act, anim in bound:
    ab = seq.add_possessable(act)
    tr = ab.add_track(unreal.MovieSceneSkeletalAnimationTrack)
    sec = tr.add_section()
    sec.set_range(0, n_frames)
    sec.params.animation = anim

cut_trk = seq.add_track(unreal.MovieSceneCameraCutTrack)
cam_cfg = look["camera"]
side_y = float(cam_cfg["side_y"])
pi = cam_cfg["main_push_in"]
hc = cam_cfg["hand_closeup"]
frames = comp["frames"]

def sm(t):
    t = max(0.0, min(1.0, float(t)))
    return t * t * (3.0 - 2.0 * t)

def spawn_cam(label, init_focal):
    cam = sub.spawn_actor_from_class(unreal.CineCameraActor, unreal.Vector(0, side_y * 250.0, 130.0))
    cam.set_actor_label(label)
    cc = cam.get_cine_camera_component()
    cc.set_editor_property("current_focal_length", float(init_focal))
    fb_s = cc.get_editor_property("filmback")
    fb_s.set_editor_property("sensor_width", float(cam_cfg["sensor_width_mm"]))
    fb_s.set_editor_property("sensor_height", float(cam_cfg["sensor_height_mm"]))
    cc.set_editor_property("filmback", fb_s)
    cc.set_editor_property("constrain_aspect_ratio", False)
    cc.set_editor_property("post_process_settings", apply_pp(cc.get_editor_property("post_process_settings")))
    cc.set_editor_property("post_process_blend_weight", 1.0)
    try:
        fs = cc.get_editor_property("focus_settings")
        fs.set_editor_property("focus_method", unreal.CameraFocusMethod.DISABLE)
        cc.set_editor_property("focus_settings", fs)
    except Exception:
        pass
    return cam, cc

def add_focal_keys(cam_b, cc, keys):
    cc_b = seq.add_possessable(cc)
    ft = cc_b.add_track(unreal.MovieSceneFloatTrack)
    ft.set_property_name_and_path("CurrentFocalLength", "CurrentFocalLength")
    fsec = ft.add_section()
    fsec.set_range(0, n_frames)
    ch = fsec.get_all_channels()[0]
    for fi, val in keys:
        ch.add_key(unreal.FrameNumber(int(fi)), float(val), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

# Main push-in camera (f0..f104)
cam_main, cc_main = spawn_cam("GripCam_Main", pi["start"]["focal_mm"])
cb_main = seq.add_possessable(cam_main)
tt_main = cb_main.add_track(unreal.MovieScene3DTransformTrack)
ts_main = tt_main.add_section(); ts_main.set_range(0, n_frames)
chs_m = ts_main.get_all_channels()
focal_keys = []
for fi in range(0, int(pi["hold_until"]) + 1):
    u = sm((fi - float(pi["start_frame"])) / max(1.0, float(pi["end_frame"] - pi["start_frame"])))
    st, en = pi["start"], pi["end"]
    focal = st["focal_mm"]*(1-u) + en["focal_mm"]*u
    dist  = st["distance_cm"]*(1-u) + en["distance_cm"]*u
    hz    = st["height_cm"]*(1-u) + en["height_cm"]*u
    tz    = st["target_z_cm"]*(1-u) + en["target_z_cm"]*u
    mid_x = 0.5*(frames[fi]["pts"]["A"]["LowerTorso"][0] + frames[fi]["pts"]["B"]["LowerTorso"][0])
    pos = [mid_x, side_y * dist, hz]
    tgt = [mid_x, 0.0, tz]
    rr = unreal.MathLibrary.find_look_at_rotation(unreal.Vector(*pos), unreal.Vector(*tgt))
    fn = unreal.FrameNumber(int(fi))
    for ci, v in enumerate((pos[0], pos[1], pos[2], rr.roll, rr.pitch, rr.yaw, 1.0, 1.0, 1.0)):
        chs_m[ci].add_key(fn, float(v), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)
    focal_keys.append((fi, focal))
add_focal_keys(cb_main, cc_main, focal_keys)

cs0 = cut_trk.add_section()
cs0.set_range(-2, int(pi["hold_until"]) + 1)
bid0 = unreal.MovieSceneObjectBindingID(); bid0.set_editor_property('guid', cb_main.get_id()); cs0.set_editor_property('camera_binding_id', bid0)

# Hand close-up camera (f105..f119)
cam_hc, cc_hc = spawn_cam("GripCam_CloseUp", hc["focal_mm"])
cb_hc = seq.add_possessable(cam_hc)
tt_hc = cb_hc.add_track(unreal.MovieScene3DTransformTrack)
ts_hc = tt_hc.add_section(); ts_hc.set_range(0, n_frames)
chs_h = ts_hc.get_all_channels()
fo = hc["focus"]
for fi in range(int(hc["start_frame"]), int(hc["end_frame"]) + 1):
    bp = frames[fi]["pts"][fo["actor"]][fo["bone"]]
    tgt = [bp[j] + float(fo["offset_cm"][j]) for j in range(3)]
    pos = [tgt[0], tgt[1] + side_y * float(hc["distance_cm"]), tgt[2] + float(hc["height_offset_cm"])]
    rr = unreal.MathLibrary.find_look_at_rotation(unreal.Vector(*pos), unreal.Vector(*tgt))
    fn = unreal.FrameNumber(int(fi))
    for ci, v in enumerate((pos[0], pos[1], pos[2], rr.roll, rr.pitch, rr.yaw, 1.0, 1.0, 1.0)):
        chs_h[ci].add_key(fn, float(v), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

cs1 = cut_trk.add_section()
cs1.set_range(int(hc["start_frame"]), n_frames + 2)
bid1 = unreal.MovieSceneObjectBindingID(); bid1.set_editor_property('guid', cb_hc.get_id()); cs1.set_editor_property('camera_binding_id', bid1)

EAL.save_loaded_asset(seq)

# 5. MRQ Config
mrq_path = f"{SEQ_DIR}/MRQ_GripStyled"
if EAL.does_asset_exist(mrq_path): EAL.delete_asset(mrq_path)
cfg = AT.create_asset("MRQ_GripStyled", SEQ_DIR, unreal.MoviePipelinePrimaryConfig, unreal.MoviePipelinePrimaryConfigFactory())
cfg.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
cfg.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase)
aa_s = cfg.find_or_add_setting_by_class(unreal.MoviePipelineAntiAliasingSetting)
aa_s.engine_warm_up_count = 4
aa_s.render_warm_up_count = 1
out_s = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
out_s.output_resolution = unreal.IntPoint(1920, 1080)
out_s.output_directory = unreal.DirectoryPath(OUT_DIR)
out_s.file_name_format = "grip_styled.{frame_number}"
out_s.use_custom_playback_range = True
out_s.custom_start_frame = 0
out_s.custom_end_frame = n_frames
EAL.save_loaded_asset(cfg)

# 6. UE Pose Readback verification
lib = unreal.AnimPoseExtensions
opts = unreal.AnimPoseEvaluationOptions()
chk_bones = ["LowerTorso","Chest","NeckMid","HeadBase","LeftHand","RightHand","LeftHandMiddle3","RightHandMiddle3"]
max_delta = 0.0
for slot in ("A", "B"):
    for fi in (0, 45, 85):
        pose = lib.get_anim_pose_at_time(anims[slot], fi / float(fps), opts)
        for bn in chk_bones:
            t = lib.get_bone_pose(pose, bn, unreal.AnimPoseSpaces.WORLD).translation
            ref = frames[fi]["pts"][slot][bn]
            max_delta = max(max_delta, math.dist([t.x, t.y, t.z], ref))
json.dump({"max_delta_cm": round(max_delta, 4)}, open(os.path.join(os.path.dirname(COMP_JSON), "ue_pose_readback.json"), "w"))
print(f"[GripStyled] UE readback max delta cm: {max_delta:.4f}")

lvl_sub.save_current_level()
print(f"[GripStyled] SUCCESS {n_frames}f in {round(time.time()-t0, 2)}s")
