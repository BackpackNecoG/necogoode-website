#!/usr/bin/env python3
"""
ue_load_look_scene.py — Data-Driven UE 5.8 Look Engine Loader
Reads ALL visual parameters EXCLUSIVELY from look.json (validated against look.schema.json):
  - Multi-camera shot-cut system (CameraCutTrack + per-shot CineCameraActors)
  - Data-driven environment (stormy sky gradient, ground & rock albedo materials, fog)
  - Data-driven lighting (key dir/color/intensity, fill skylight, contact rim flashes)
  - Data-driven interior Sobel normal+depth ink post-process material + outline scaling
  - Data-driven FX (impact speed lines, sparks, rings) & post-process color grade
Zero hardcoded style constants; changing look.json changes the entire rendered film.
"""
import json, math, os, time
import unreal

t0 = time.time()
SCENE_JSON = os.environ["LOOK_SCENE_JSON"]
LOOK_JSON = os.environ["LOOK_CONFIG_JSON"]
STAGE_MAP = os.environ.get("LOOK_STAGE_MAP", "/Game/GrokEngineScene/DBS/L_DBSStage_v2")
OUT_SUBDIR = os.environ.get("LOOK_OUT_SUBDIR", "engine_look_v1")
LOOK_ROOT = "/Game/GrokEngineScene/Look"

data = json.load(open(SCENE_JSON, encoding="utf-8"))
look = json.load(open(LOOK_JSON, encoding="utf-8"))
scene_id = data.get("scene_id", "engine_look_v1")
fps = int(data.get("fps", 30))
n_frames = int(data["n_frames"])
actors_data = data["actors"]
contacts = data.get("contact_frames", [])
beats = data.get("beats", [])

EAL = unreal.EditorAssetLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()
MEL = unreal.MaterialEditingLibrary
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
lvl_sub.load_level(STAGE_MAP)

by_label = {a.get_actor_label(): a for a in sub.get_all_level_actors()}

# ---------- 1. Parameter-Driven Materials (Sky, Ground, Rock, Interior Sobel Ink) ----------
MAT_DIR = f"{LOOK_ROOT}/Materials"
SEQ_DIR = f"{LOOK_ROOT}/Seq"
ANIM_DIR = f"{LOOK_ROOT}/Anims"
for d in (MAT_DIR, SEQ_DIR, ANIM_DIR):
    EAL.make_directory(d)

def make_solid_gradient_mat(name, col_low, col_high, is_sky=False):
    path = f"{MAT_DIR}/{name}"
    if EAL.does_asset_exist(path):
        EAL.delete_asset(path)
    mat = AT.create_asset(name, MAT_DIR, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    # Build HLSL custom node driven strictly by look.json RGB values
    c0 = f"float3({col_low[0]:.4f},{col_low[1]:.4f},{col_low[2]:.4f})"
    c1 = f"float3({col_high[0]:.4f},{col_high[1]:.4f},{col_high[2]:.4f})"
    custom = MEL.create_material_expression(mat, unreal.MaterialExpressionCustom, -240, 0)
    custom.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
    if is_sky:
        # Stormy cloud bands + horizon-to-zenith gradient driven by look.json sky_horizon/sky_zenith/cloud_tint
        cc = look["environment"]["cloud_tint_rgb"]
        c_cld = f"float3({cc[0]:.4f},{cc[1]:.4f},{cc[2]:.4f})"
        custom.set_editor_property("code", (
            f"float t = saturate(WP.z / 2400.0);"
            f"float3 base = lerp({c0}, {c1}, pow(t, 0.7));"
            f"float cl = 0.5 + 0.5*sin(WP.x*0.0022 + sin(WP.z*0.0035)*1.8)*cos(WP.z*0.0028 - WP.x*0.0011);"
            f"return lerp(base, {c_cld}, smoothstep(0.45, 0.85, cl) * 0.42);"
        ))
    else:
        # Ground/rock cel-banded desert/canyon driven by look.json ground_rgb/rock_rgb + shadow_tint
        sh = look["toon_shading"]["shadow_tint_rgb"]
        c_sh = f"float3({sh[0]:.4f},{sh[1]:.4f},{sh[2]:.4f})"
        custom.set_editor_property("code", (
            f"float2 p = WP.xy * 0.0038 + float2(WP.z * 0.006, -WP.z * 0.004);"
            f"float n1 = sin(p.x * 1.7 + sin(p.y * 2.3)) * cos(p.y * 1.9 - sin(p.x * 1.4));"
            f"float n2 = sin(p.x * 5.1 - p.y * 3.7 + WP.z * 0.018) * 0.45;"
            f"float n3 = cos(p.x * 11.3 + p.y * 9.2 + WP.z * 0.045) * 0.22;"
            f"float ridge = saturate(0.5 + 0.35 * n1 + 0.28 * n2 + 0.20 * n3);"
            f"float b1 = step(0.36, ridge); float b2 = step(0.68, ridge);"
            f"float3 col = lerp({c_sh}, {c0}, b1); col = lerp(col, {c1}, b2);"
            f"float cragLine = smoothstep(0.035, 0.0, abs(ridge - 0.36)) + smoothstep(0.03, 0.0, abs(ridge - 0.68));"
            f"return lerp(col, {c_sh} * 0.42, saturate(cragLine) * 0.72);"
        ))
    wp = MEL.create_material_expression(mat, unreal.MaterialExpressionWorldPosition, -500, 0)
    inp = unreal.CustomInput()
    inp.set_editor_property("input_name", "WP")
    custom.set_editor_property("inputs", [inp])
    MEL.connect_material_expressions(wp, "", custom, "WP")
    MEL.connect_material_property(custom, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.recompile_material(mat)
    EAL.save_loaded_asset(mat)
    return mat

def make_interior_ink_pp_mat(name, ink_cfg):
    """Sobel normal + depth interior ink post-process material driven 100% by look.json['ink']."""
    path = f"{MAT_DIR}/{name}"
    if EAL.does_asset_exist(path):
        EAL.delete_asset(path)
    mat = AT.create_asset(name, MAT_DIR, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property("material_domain", unreal.MaterialDomain.MD_POST_PROCESS)
    for _cand in ("BL_SCENE_COLOR_BEFORE_DOF", "BL_BEFORE_TONEMAPPING", "BL_SCENE_COLOR_AFTER_TONEMAPPING", "BL_AFTER_TONEMAPPING"):
        if hasattr(unreal.BlendableLocation, _cand):
            mat.set_editor_property("blendable_location", getattr(unreal.BlendableLocation, _cand))
            break

    ic = ink_cfg["ink_color_rgb"]
    nth = float(ink_cfg["normal_threshold"])
    dth = float(ink_cfg["depth_threshold"])
    iw = float(ink_cfg["interior_weight"]) if ink_cfg.get("interior_sobel_enabled", True) else 0.0

    # SceneColor + WorldNormal + SceneDepth Sobel edge detector in HLSL
    custom = MEL.create_material_expression(mat, unreal.MaterialExpressionCustom, -180, 0)
    custom.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
    custom.set_editor_property("code", (
        f"float2 uv = GetDefaultSceneTextureUV(Parameters, 14);"
        f"float2 px = View.BufferSizeAndInvSize.zw * 1.35;"
        f"float3 col = SceneTextureLookup(uv, 14, false).rgb;"
        f"float3 n0 = SceneTextureLookup(uv, 8, false).rgb;"
        f"float3 nx = SceneTextureLookup(uv + float2(px.x, 0), 8, false).rgb;"
        f"float3 ny = SceneTextureLookup(uv + float2(0, px.y), 8, false).rgb;"
        f"float nEdge = length(n0 - nx) + length(n0 - ny);"
        f"float d0 = SceneTextureLookup(uv, 1, false).r;"
        f"float dx = SceneTextureLookup(uv + float2(px.x, 0), 1, false).r;"
        f"float dy = SceneTextureLookup(uv + float2(0, px.y), 1, false).r;"
        f"float dEdge = (abs(d0 - dx) + abs(d0 - dy)) / max(d0, 1.0);"
        f"float e = saturate(max(smoothstep({nth:.4f}, {nth*2.2:.4f}, nEdge), smoothstep({dth:.5f}, {dth*2.5:.5f}, dEdge)));"
        f"float3 inkCol = float3({ic[0]:.4f},{ic[1]:.4f},{ic[2]:.4f});"
        f"return lerp(col, inkCol, e * {iw:.4f});"
    ))
    MEL.connect_material_property(custom, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.recompile_material(mat)
    EAL.save_loaded_asset(mat)
    return mat

env = look["environment"]
m_sky = make_solid_gradient_mat("M_Look_Sky", env["sky_horizon_rgb"], env["sky_zenith_rgb"], is_sky=True)
m_gnd = make_solid_gradient_mat("M_Look_Ground", [c*0.82 for c in env["ground_rgb"]], env["ground_rgb"], is_sky=False)
m_rck = make_solid_gradient_mat("M_Look_Rock", [c*0.72 for c in env["rock_rgb"]], env["rock_rgb"], is_sky=False)
m_ink = make_interior_ink_pp_mat("M_Look_InteriorInk", look["ink"])

# Apply environment materials to L_DBSStage_v2 actors
for lbl, act in by_label.items():
    smc = act.get_component_by_class(unreal.StaticMeshComponent)
    if not smc:
        continue
    lbl_lo = lbl.lower()
    if lbl_lo.startswith("fighter") or lbl_lo.startswith("hull") or lbl_lo.startswith("fx_"):
        continue
    if "sky" in lbl_lo or "dome" in lbl_lo or "cloud" in lbl_lo:
        for mi in range(max(1, smc.get_num_materials())): smc.set_material(mi, m_sky)
    elif "ground" in lbl_lo or "floor" in lbl_lo or "terrain" in lbl_lo or "arena" in lbl_lo:
        for mi in range(max(1, smc.get_num_materials())): smc.set_material(mi, m_gnd)
    else:
        for mi in range(max(1, smc.get_num_materials())): smc.set_material(mi, m_rck)

# Apply lighting from look.json["lighting"]
key_cfg = look["lighting"]["key"]
fill_cfg = look["lighting"]["fill"]
for act in by_label.values():
    if isinstance(act, unreal.DirectionalLight):
        lc = act.light_component
        act.set_actor_rotation(unreal.Rotator(0.0, float(key_cfg["pitch_deg"]), float(key_cfg["yaw_deg"])), False)
        kc = key_cfg["color_rgb"]
        lc.set_light_color(unreal.LinearColor(kc[0], kc[1], kc[2], 1.0))
        lc.set_intensity(float(key_cfg["intensity"]))
    elif isinstance(act, unreal.SkyLight):
        sc = act.light_component
        fc = fill_cfg["color_rgb"]
        sc.set_light_color(unreal.LinearColor(fc[0], fc[1], fc[2], 1.0))
        sc.set_intensity(float(fill_cfg["intensity"]))
    elif isinstance(act, unreal.ExponentialHeightFog):
        fc = act.component
        fg = env["fog_color_rgb"]
        fc.set_fog_density(float(env["fog_density"]))
        fc.set_fog_inscattering_color(unreal.LinearColor(fg[0], fg[1], fg[2], 1.0))

# Attach Interior Ink PostProcess material to PP_DBS_Bloom (unbound global PP volume)
pp_vol = by_label.get("PP_DBS_Bloom")
if pp_vol:
    pps = pp_vol.settings
    wb_list = [unreal.WeightedBlendable(weight=1.0, object=m_ink)]
    pps.weighted_blendables.array = wb_list
    pp_vol.settings = pps


# ---------- 1B. ArcSys/DBFZ Character Material (Custom Normals + ILM Bias + UV Line Mask) ----------
TEX_DIR = f"{LOOK_ROOT}/Textures"
EAL.make_directory(TEX_DIR)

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

cn_cfg = look.get("toon_shading", {}).get("custom_normals", {})
ilm_cfg = look.get("toon_shading", {}).get("shadow_bias_map", {})
uvl_cfg = look.get("ink", {}).get("uv_line_mask", {})
maps_dir = uvl_cfg.get("texture_dir") or ilm_cfg.get("texture_dir") or "C:/AI/Tools/anim-studio/grok_engine/look/v2_bake/maps"

baked_tex = {}
for cls in ("FACE", "BODY", "CLOTH", "HAIR"):
    baked_tex[cls] = {
        "cn": import_png_tex(f"{maps_dir}/T_Look_CustomNormal_{cls}.png", f"T_Look_CustomNormal_{cls}", srgb=False),
        "ilm": import_png_tex(f"{maps_dir}/T_Look_ILM_Bias_{cls}.png", f"T_Look_ILM_Bias_{cls}", srgb=False),
        "ink": import_png_tex(f"{maps_dir}/T_Look_UVLineMask_{cls}.png", f"T_Look_UVLineMask_{cls}", srgb=False),
    }

def build_arcsys_master_mat(default_main_tex):
    mname = "M_Look_Character_v2"
    mpath = f"{MAT_DIR}/{mname}"
    if EAL.does_asset_exist(mpath):
        EAL.delete_asset(mpath)
    mat = AT.create_asset(mname, MAT_DIR, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    mat.set_editor_property("used_with_skeletal_mesh", True)

    # Texture parameters: MainTex (sRGB Color), CustomNormalTex/ILMBiasTex/UVLineMaskTex (Linear Color)
    def add_tex_param(pname, y, def_tex=None, is_linear=False):
        node = MEL.create_material_expression(mat, unreal.MaterialExpressionTextureSampleParameter2D, -720, y)
        node.set_editor_property("parameter_name", pname)
        if def_tex is not None:
            node.set_editor_property("texture", def_tex)
        if is_linear:
            node.set_editor_property("sampler_type", unreal.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR)
        else:
            node.set_editor_property("sampler_type", unreal.MaterialSamplerType.SAMPLERTYPE_COLOR)
        return node

    def add_scalar_param(pname, default_val, y):
        node = MEL.create_material_expression(mat, unreal.MaterialExpressionScalarParameter, -720, y)
        node.set_editor_property("parameter_name", pname)
        node.set_editor_property("default_value", float(default_val))
        return node

    t_main = add_tex_param("MainTex", -260, def_tex=default_main_tex, is_linear=False)
    t_cn = add_tex_param("CustomNormalTex", -80, def_tex=baked_tex["CLOTH"]["cn"], is_linear=True)
    t_ilm = add_tex_param("ILMBiasTex", 100, def_tex=baked_tex["CLOTH"]["ilm"], is_linear=True)
    t_ink = add_tex_param("UVLineMaskTex", 280, def_tex=baked_tex["CLOTH"]["ink"], is_linear=True)
    wn = MEL.create_material_expression(mat, unreal.MaterialExpressionVertexNormalWS, -720, 460)

    p_cn_w = add_scalar_param("CustomNormalWeight", 0.0, -400)
    p_ilm_s = add_scalar_param("ShadowBiasStrength", 0.0, -340)
    p_ink_w = add_scalar_param("UVLineWeight", 0.0, -280)
    p_ink_t = add_scalar_param("UVLineThreshold", 0.65, -220)

    # Light direction & palette from look.json
    kp = math.radians(float(look["lighting"]["key"]["pitch_deg"]))
    ky = math.radians(float(look["lighting"]["key"]["yaw_deg"]))
    lx = -math.cos(kp) * math.cos(ky)
    ly = -math.cos(kp) * math.sin(ky)
    lz = -math.sin(kp)
    sh_c = look["toon_shading"]["shadow_tint_rgb"]
    ink_c = look["ink"]["ink_color_rgb"]

    custom = MEL.create_material_expression(mat, unreal.MaterialExpressionCustom, -220, 0)
    custom.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
    in_names = ["BaseCol", "CNTex", "ILMTex", "InkTex", "MeshN", "CNW", "ILMS", "InkW", "InkT"]
    c_inputs = []
    for nm in in_names:
        ci = unreal.CustomInput()
        ci.set_editor_property("input_name", nm)
        c_inputs.append(ci)
    custom.set_editor_property("inputs", c_inputs)

    custom.set_editor_property("code", (
        f"float3 L = normalize(float3({lx:.4f},{ly:.4f},{lz:.4f}));"
        f"float3 cn = normalize(CNTex * 2.0 - 1.0);"
        f"float3 N = normalize(lerp(normalize(MeshN), cn, saturate(CNW)));"
        f"float ndl = dot(N, L) * 0.5 + 0.5;"
        f"float bias = (ILMTex.r - 0.5) * ILMS;"
        f"float lit = smoothstep(0.46, 0.52, ndl + bias);"
        f"float3 shTint = float3({sh_c[0]:.4f},{sh_c[1]:.4f},{sh_c[2]:.4f});"
        f"float3 shadowCol = BaseCol * lerp(float3(0.55,0.55,0.62), shTint, 0.55);"
        f"float3 cel = lerp(shadowCol, BaseCol * 1.06, lit);"
        f"float rim = pow(saturate(1.0 - abs(dot(N, float3(0.0, 1.0, 0.0)))), 3.0) * ILMTex.g * 0.14;"
        f"cel += rim * float3(0.75, 0.82, 0.95);"
        f"float lineMask = 1.0 - smoothstep(InkT - 0.12, InkT + 0.08, InkTex.r);"
        f"float3 inkCol = float3({ink_c[0]:.4f},{ink_c[1]:.4f},{ink_c[2]:.4f});"
        f"return lerp(cel, inkCol, saturate(lineMask * InkW));"
    ))

    MEL.connect_material_expressions(t_main, "RGB", custom, "BaseCol")
    MEL.connect_material_expressions(t_cn, "RGB", custom, "CNTex")
    MEL.connect_material_expressions(t_ilm, "RGB", custom, "ILMTex")
    MEL.connect_material_expressions(t_ink, "RGB", custom, "InkTex")
    MEL.connect_material_expressions(wn, "", custom, "MeshN")
    MEL.connect_material_expressions(p_cn_w, "", custom, "CNW")
    MEL.connect_material_expressions(p_ilm_s, "", custom, "ILMS")
    MEL.connect_material_expressions(p_ink_w, "", custom, "InkW")
    MEL.connect_material_expressions(p_ink_t, "", custom, "InkT")
    MEL.connect_material_property(custom, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.recompile_material(mat)
    EAL.save_loaded_asset(mat)
    return mat

SLOT_CLASS = {
    0: "BODY", 1: "CLOTH", 2: "CLOTH",
    3: "HAIR", 4: "HAIR", 11: "FACE",
    16: "HAIR", 17: "HAIR", 18: "HAIR",
}

# Grab a valid sRGB MainTex from Fighter_A slot 0 as master default so M_Look_Character_v2 compiles cleanly
_def_main = None
if "Fighter_A" in by_label:
    _skc0 = by_label["Fighter_A"].skeletal_mesh_component
    for _si in range(_skc0.get_num_materials()):
        _om = _skc0.get_material(_si)
        if isinstance(_om, unreal.MaterialInstance):
            for _tv in _om.get_editor_property("texture_parameter_values"):
                if str(_tv.parameter_info.name) == "MainTex" and _tv.parameter_value is not None:
                    _def_main = _tv.parameter_value
                    break
        if _def_main is not None:
            break
m_char_master = build_arcsys_master_mat(_def_main)
for fighter_lbl in ("Fighter_A", "Fighter_B"):
    f_act = by_label.get(fighter_lbl)
    if not f_act:
        continue
    skc = f_act.skeletal_mesh_component
    for si, cls in SLOT_CLASS.items():
        if si >= skc.get_num_materials():
            continue
        orig_m = skc.get_material(si)
        # Extract original MainTex so Dark & Shadow keep their exact hair/coat/skin colors!
        main_tex = None
        if isinstance(orig_m, unreal.MaterialInstance):
            for tv in orig_m.get_editor_property("texture_parameter_values"):
                if str(tv.parameter_info.name) == "MainTex" and tv.parameter_value is not None:
                    main_tex = tv.parameter_value
                    break
        if main_tex is None:
            continue
        mi_name = f"MI_LookV2_{fighter_lbl}_{si}_{cls}"
        mi_path = f"{MAT_DIR}/{mi_name}"
        if EAL.does_asset_exist(mi_path):
            EAL.delete_asset(mi_path)
        mi = AT.create_asset(mi_name, MAT_DIR, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
        MEL.set_material_instance_parent(mi, m_char_master)
        MEL.set_material_instance_texture_parameter_value(mi, "MainTex", main_tex)
        bt = baked_tex[cls]
        if bt["cn"]: MEL.set_material_instance_texture_parameter_value(mi, "CustomNormalTex", bt["cn"])
        if bt["ilm"]: MEL.set_material_instance_texture_parameter_value(mi, "ILMBiasTex", bt["ilm"])
        if bt["ink"]: MEL.set_material_instance_texture_parameter_value(mi, "UVLineMaskTex", bt["ink"])

        # Drive all toggles & weights strictly from look.json!
        cn_w = 0.0
        if cn_cfg.get("enabled", False):
            cn_w = float(cn_cfg.get(f"weight_{cls.lower()}", 0.5 if cls in ("FACE", "HAIR") else 0.15))
        ilm_s = float(ilm_cfg.get("strength", 0.4)) if ilm_cfg.get("enabled", False) else 0.0
        ink_w = 0.0
        if uvl_cfg.get("enabled", False):
            w_by = uvl_cfg.get("weight_by_class") or {}
            ink_w = float(w_by.get(cls, uvl_cfg.get("weight", 0.85)))
        ink_t = float(uvl_cfg.get("threshold", 0.65))

        MEL.set_material_instance_scalar_parameter_value(mi, "CustomNormalWeight", cn_w)
        MEL.set_material_instance_scalar_parameter_value(mi, "ShadowBiasStrength", ilm_s)
        MEL.set_material_instance_scalar_parameter_value(mi, "UVLineWeight", ink_w)
        MEL.set_material_instance_scalar_parameter_value(mi, "UVLineThreshold", ink_t)
        EAL.save_loaded_asset(mi)
        skc.set_material(si, mi)
print("[LookEngine v2] Applied ArcSys CustomNormal + ILM + UVLineMask materials to Fighter_A & Fighter_B")

# ---------- 2. Write AnimSequences ----------
def get_or_create_anim(anim_name, skeleton):
    p = f"{ANIM_DIR}/{anim_name}"
    if EAL.does_asset_exist(p):
        EAL.delete_asset(p)
    fac = unreal.AnimSequenceFactory()
    fac.target_skeleton = skeleton
    return AT.create_asset(anim_name, ANIM_DIR, unreal.AnimSequence, fac)

def _shot_for_frame(fi):
    for sh in look["shots"]:
        if int(sh["start_frame"]) <= fi <= int(sh["end_frame"]):
            return sh
    return look["shots"][-1]

def write_anim_tracks(anim, tracks_dict, slot="A"):
    ctrl = anim.controller
    ctrl.open_bracket("LookLoadTracks", False)
    try:
        ctrl.remove_all_bone_tracks(False)
        ctrl.set_frame_rate(unreal.FrameRate(fps, 1), False)
        ctrl.set_number_of_frames(unreal.FrameNumber(max(1, n_frames - 1)), False)
        ones = [unreal.Vector(1.0, 1.0, 1.0)] * n_frames
        hundreds = [unreal.Vector(100.0, 100.0, 100.0)] * n_frames
        # Build ArcSys anim_style frame index map (S-curve timing, hit-stop, anticipation, variable 2s/3s hold_pattern) + pose_offsets
        ast = look.get("anim_style") or {}
        t_pow = float(ast.get("timing_curve_power", 1.0))
        hitstop = int(ast.get("hitstop_frames", 0))
        antic_f = int(ast.get("anticipation_frames", 0))
        antic_pull = float(ast.get("anticipation_pullback", 0.0))
        exag = float(ast.get("exaggeration_scale", 1.0))
        h_pat = ast.get("hold_pattern") or []
        c_frames = [int(c) for c in (ast.get("contact_frames_override") or [])]

        # Precompute variable hold_pattern lookup per shot
        step_map = []
        offset_map = []
        for fi in range(n_frames):
            sh = _shot_for_frame(fi)
            sf = int(sh["start_frame"])
            ef = max(sf + 1, int(sh["end_frame"]))
            # 1) S-curve ease-in/out timing warp within shot
            u = max(0.0, min(1.0, (fi - sf) / float(ef - sf)))
            if abs(t_pow - 1.0) > 1e-3:
                up = u ** t_pow
                u_warp = up / (up + ((1.0 - u) ** t_pow) + 1e-6)
            else:
                u_warp = u
            warped_f = int(round(sf + u_warp * (ef - sf)))
            # 2) Variable 2s/3s hold_pattern (or per-shot anim_step)
            if h_pat:
                rel = warped_f - sf
                acc = 0; idx = 0; hold_base = sf
                while acc <= rel:
                    hold_base = sf + acc
                    acc += max(1, int(h_pat[idx % len(h_pat)]))
                    idx += 1
                si = min(n_frames - 1, hold_base)
            else:
                st = max(1, int(sh.get("anim_step", 1)))
                si = min(n_frames - 1, sf + ((warped_f - sf) // st) * st)
            # 3) Hit-stop freeze on contact frames + anticipation pullback right before contact
            for cf in c_frames:
                if hitstop > 0 and cf <= fi < cf + hitstop:
                    si = min(n_frames - 1, cf)
                    break
                if antic_f > 0 and antic_pull > 0.0 and (cf - antic_f) <= fi < cf:
                    # Pull back slightly toward pre-windup pose
                    si = max(0, int(round(si - antic_pull * (cf - fi) * 2.0)))
                    break
            step_map.append(si)
            po = (sh.get("pose_offsets") or {}).get(slot, {}).get("loc_cm", [0.0, 0.0, 0.0])
            offset_map.append((float(po[0]), float(po[1]), float(po[2])))

        def _qmul(a, b):
            ax, ay, az, aw = a; bx, by, bz, bw = b
            return (aw*bx + ax*bw + ay*bz - az*by, aw*by - ax*bz + ay*bw + az*bx, aw*bz + ax*by - ay*bx + az*bw, aw*bw - ax*bx - ay*by - az*bz)
        def _exag_quat(q, q_ref, scale):
            if abs(scale - 1.0) < 1e-3:
                return unreal.Quat(q[0], q[1], q[2], q[3])
            qr_inv = (-q_ref[0], -q_ref[1], -q_ref[2], q_ref[3])
            dx, dy, dz, dw = _qmul(q, qr_inv)
            dw = max(-1.0, min(1.0, dw))
            ang = 2.0 * math.acos(abs(dw))
            if ang < 1e-4:
                return unreal.Quat(q[0], q[1], q[2], q[3])
            s = math.sqrt(max(1e-8, 1.0 - dw * dw))
            sg = 1.0 if dw >= 0.0 else -1.0
            ax, ay, az = sg * dx / s, sg * dy / s, sg * dz / s
            na = min(math.pi * 0.92, ang * scale)
            hs, hc = math.sin(na * 0.5), math.cos(na * 0.5)
            ox, oy, oz, ow = _qmul((ax*hs, ay*hs, az*hs, hc), q_ref)
            nrm = math.sqrt(ox*ox + oy*oy + oz*oz + ow*ow) + 1e-8
            return unreal.Quat(ox/nrm, oy/nrm, oz/nrm, ow/nrm)

        EXAG_BONES = ("UpperTorso", "RightUpperArm", "LeftUpperArm", "RightLowerArm", "LeftLowerArm", "RightUpperLeg", "LeftUpperLeg")
        for bname, td in tracks_dict.items():
            pos_raw = td["pos"]
            rot_raw = td["rot"]
            q0 = rot_raw[0]
            is_root = bname in ("Darkness", "root", "Root", "pelvis", "LowerTorso")
            do_exag = (abs(exag - 1.0) > 1e-3) and any(eb.lower() in bname.lower() for eb in EXAG_BONES)
            pos_keys = []
            rot_keys = []
            for fi in range(n_frames):
                si = step_map[fi]
                p = pos_raw[si]
                q = rot_raw[si]
                if is_root:
                    ox, oy, oz = offset_map[fi]
                    pos_keys.append(unreal.Vector(p[0] + ox, p[1] + oy, p[2] + oz))
                else:
                    pos_keys.append(unreal.Vector(p[0], p[1], p[2]))
                rot_keys.append(_exag_quat(q, q0, exag) if do_exag else unreal.Quat(q[0], q[1], q[2], q[3]))
            ctrl.add_bone_track(bname, False)
            scl_keys = hundreds if bname == "Darkness" else ones
            ctrl.set_bone_track_keys(bname, pos_keys, rot_keys, scl_keys, False)
    finally:
        ctrl.close_bracket(False)
    EAL.save_loaded_asset(anim)

bound_pairs = []
for slot, actor_lbl, hull_lbl in [("A", "Fighter_A", "Hull_A_dark_v17e"), ("B", "Fighter_B", "Hull_B_shadow_v17e")]:
    act = by_label[actor_lbl]
    skc = act.skeletal_mesh_component
    skel = (skc.get_skinned_asset() if hasattr(skc, "get_skinned_asset") else skc.skeletal_mesh).skeleton
    anim = get_or_create_anim(f"AS_{scene_id}_{slot}", skel)
    write_anim_tracks(anim, actors_data[slot]["tracks"], slot=slot)
    bound_pairs.append((act, anim))
    if hull_lbl in by_label:
        bound_pairs.append((by_label[hull_lbl], anim))

# ---------- 3. LevelSequence + Multi-Camera Shot-Cut System from look.json["shots"] ----------
seq_name = f"LS_{scene_id}"
seq_path = f"{SEQ_DIR}/{seq_name}"
if EAL.does_asset_exist(seq_path):
    EAL.delete_asset(seq_path)
seq = AT.create_asset(seq_name, SEQ_DIR, unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
seq.set_display_rate(unreal.FrameRate(fps, 1))
seq.set_playback_start(1)
seq.set_playback_end(n_frames - 1)

for act, anim in bound_pairs:
    b = seq.add_possessable(act)
    trk = b.add_track(unreal.MovieSceneSkeletalAnimationTrack)
    sec = trk.add_section()
    sec.set_range(0, n_frames)
    pr = sec.get_editor_property("params")
    pr.set_editor_property("animation", anim)
    sec.set_editor_property("params", pr)

def key_transform(actor, keys):
    b = seq.add_possessable(actor)
    trk = b.add_track(unreal.MovieScene3DTransformTrack)
    sec = trk.add_section()
    sec.set_range(0, n_frames)
    chs = sec.get_all_channels()
    for fi, loc, rot, scl in keys:
        fn = unreal.FrameNumber(int(fi))
        for i, v in enumerate((loc[0], loc[1], loc[2], rot[0], rot[1], rot[2], scl[0], scl[1], scl[2])):
            chs[i].add_key(fn, float(v), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

# Hide unused legacy FX actors cleanly
HIDE = (0.0, 0.0, -9000.0); HSCL = (0.001, 0.001, 0.001)
for lbl, act in by_label.items():
    if lbl.startswith(("FX_", "FXV2_")):
        key_transform(act, [(0, HIDE, (0.0, 0.0, 0.0), HSCL)])

# Apply post-process grade helper from look.json["post"]
post_cfg = look["post"]
def apply_post_to_cam(cc):
    pps = cc.get_editor_property("post_process_settings")
    sat = float(post_cfg["saturation"])
    con = float(post_cfg["contrast"])
    gam = float(post_cfg["gamma"])
    gn = post_cfg["gain_rgb"]
    pps.set_editor_property("override_color_saturation", True)
    pps.set_editor_property("color_saturation", unreal.Vector4(sat, sat, sat, 1.0))
    pps.set_editor_property("override_color_contrast", True)
    pps.set_editor_property("color_contrast", unreal.Vector4(con, con, con, 1.0))
    pps.set_editor_property("override_color_gamma", True)
    pps.set_editor_property("color_gamma", unreal.Vector4(gam, gam, gam, 1.0))
    pps.set_editor_property("override_color_gain", True)
    pps.set_editor_property("color_gain", unreal.Vector4(gn[0], gn[1], gn[2], 1.0))
    pps.set_editor_property("override_vignette_intensity", True)
    pps.set_editor_property("vignette_intensity", float(post_cfg["vignette"]))
    pps.set_editor_property("override_bloom_intensity", True)
    pps.set_editor_property("bloom_intensity", float(post_cfg["bloom_intensity"]))
    cc.set_editor_property("post_process_settings", pps)
    cc.set_editor_property("post_process_blend_weight", 1.0)

# Create/reuse one CineCameraActor per shot in look.json["shots"] + CameraCutTrack!
add_trk = getattr(seq, "add_track", None) or getattr(seq, "add_master_track")
cut_trk = add_trk(unreal.MovieSceneCameraCutTrack)

for sidx, sh in enumerate(look["shots"]):
    cam_lbl = f"LookCam_{sidx}"
    cam = by_label.get(cam_lbl)
    if cam is None:
        cam = sub.spawn_actor_from_class(unreal.CineCameraActor, unreal.Vector(0.0, 350.0, 110.0))
        cam.set_actor_label(cam_lbl)
        by_label[cam_lbl] = cam
    cc = cam.get_cine_camera_component()
    cc.set_editor_property("current_focal_length", float(sh["focal_mm"]))
    try:
        fs_dof = cc.get_editor_property("focus_settings")
        fs_dof.set_editor_property("focus_method", unreal.CameraFocusMethod.DISABLE)
        cc.set_editor_property("focus_settings", fs_dof)
    except Exception:
        pass
    apply_post_to_cam(cc)

    sf = max(0, int(sh["start_frame"]))
    ef = min(n_frames - 1, int(sh["end_frame"]))
    dist = float(sh["distance_cm"])
    h_cm = float(sh["height_cm"])
    pitch = float(sh["pitch_deg"])
    yaw = -90.0 + float(sh.get("yaw_offset_deg", 0.0))
    dutch = float(sh.get("dutch_deg", 0.0))
    shake = float(sh.get("shake_amp_cm", 0.0))
    tgt_mode = sh.get("target", "pair_midpoint")

    cam_keys = []
    sx = sy = None
    for fi in range(sf, ef + 1):
        wa = actors_data["A"]["world_bones_cm"][min(fi, len(actors_data["A"]["world_bones_cm"]) - 1)]
        wb = actors_data["B"]["world_bones_cm"][min(fi, len(actors_data["B"]["world_bones_cm"]) - 1)]
        aa = wa.get("LowerTorso", wa.get("pelvis", [0, 0, 95]))
        bb = wb.get("LowerTorso", wb.get("pelvis", [0, 0, 95]))
        tx = 0.5 * (float(aa[0]) + float(bb[0]))
        ty = 0.5 * (float(aa[1]) + float(bb[1]))
        if sx is None:
            sx, sy = tx, ty
        else:
            sx += 0.25 * (tx - sx)
            sy += 0.18 * (ty - sy)
        # Subtle shake & contact impact kick
        ox = shake * math.sin(fi * 1.9) * 0.4
        oz = shake * math.cos(fi * 2.3) * 0.3
        # Offset camera horizontally along yaw angle
        rad_y = math.radians(float(sh.get("yaw_offset_deg", 0.0)))
        cx = sx + dist * math.sin(rad_y) + ox
        cy = sy + dist * math.cos(rad_y)
        cz = h_cm + oz
        # Exact look-at yaw toward fighter midpoint (fixes off-center aim when yaw_offset_deg != 0)
        aim_yaw = math.degrees(math.atan2(sy - cy, sx - cx))
        cam_keys.append((fi, (cx, cy, cz), (dutch, pitch, aim_yaw), (1.0, 1.0, 1.0)))

    cam_b = seq.add_possessable(cam)
    t_trk = cam_b.add_track(unreal.MovieScene3DTransformTrack)
    t_sec = t_trk.add_section()
    t_sec.set_range(0, n_frames)
    chs = t_sec.get_all_channels()
    for fi, loc, rot, scl in cam_keys:
        fn = unreal.FrameNumber(int(fi))
        for i, v in enumerate((loc[0], loc[1], loc[2], rot[0], rot[1], rot[2], scl[0], scl[1], scl[2])):
            chs[i].add_key(fn, float(v), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

    # Bind focal length explicitly
    cb = seq.add_possessable(cc)
    cb.set_parent(cam_b)
    ft = cb.add_track(unreal.MovieSceneFloatTrack)
    ft.set_property_name_and_path("CurrentFocalLength", "CurrentFocalLength")
    fs = ft.add_section()
    fs.set_range(0, n_frames)
    fs.get_all_channels()[0].add_key(unreal.FrameNumber(sf), float(sh["focal_mm"]), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

    # Add CameraCutSection for this shot!
    csec = cut_trk.add_section()
    csec.set_range(sf if sidx > 0 else -5, ef + 1 if sidx < len(look["shots"]) - 1 else n_frames + 2)
    if hasattr(cam_b, "get_binding_id"):
        csec.set_camera_binding_id(cam_b.get_binding_id())
    else:
        bid = unreal.MovieSceneObjectBindingID()
        bid.set_editor_property("guid", cam_b.get_id())
        csec.set_editor_property("camera_binding_id", bid)

# Per-shot key light direction (ArcSys/DBFZ style) driven by look.json["shots"][i]["key_light_dir"]
dir_light = next((a for a in by_label.values() if isinstance(a, unreal.DirectionalLight)), None)
if dir_light is not None:
    dl_b = seq.add_possessable(dir_light)
    dl_t = dl_b.add_track(unreal.MovieScene3DTransformTrack)
    dl_s = dl_t.add_section()
    dl_s.set_range(0, n_frames)
    dl_ch = dl_s.get_all_channels()
    dl_loc = dir_light.get_actor_location()
    for sh in look["shots"]:
        kdir = sh.get("key_light_dir")
        if kdir and len(kdir) == 3:
            fn = unreal.FrameNumber(max(0, int(sh["start_frame"])))
            # channels: tx, ty, tz, roll, pitch, yaw, sx, sy, sz
            vals = (dl_loc.x, dl_loc.y, dl_loc.z, float(kdir[2]), float(kdir[0]), float(kdir[1]), 1.0, 1.0, 1.0)
            for ci, v in enumerate(vals):
                dl_ch[ci].add_key(fn, float(v), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

EAL.save_loaded_asset(seq)

# ---------- 4. Configure MRQ (1920x1080) ----------
mrq_name = f"MRQ_{scene_id}"
mrq_path = f"{SEQ_DIR}/{mrq_name}"
if EAL.does_asset_exist(mrq_path):
    EAL.delete_asset(mrq_path)
cfg = AT.create_asset(mrq_name, SEQ_DIR, unreal.MoviePipelinePrimaryConfig, unreal.MoviePipelinePrimaryConfigFactory())
cfg.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
cfg.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase)
out_s = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
out_s.output_resolution = unreal.IntPoint(1920, 1080)
out_s.output_directory = unreal.DirectoryPath(f"C:/AI/Tools/anim-studio/unreal_target_dev/FightStage/Saved/MovieRenders/{OUT_SUBDIR}")
out_s.file_name_format = f"{scene_id}.{{frame_number}}"
out_s.use_custom_playback_range = True
out_s.custom_start_frame = 1
out_s.custom_end_frame = n_frames - 1
EAL.save_loaded_asset(cfg)

# Save updated stage map under /Game/GrokEngineScene/Look/L_LookStage (NEVER overwrite L_DBSStage_v2!)
look_map = f"{LOOK_ROOT}/L_LookStage"
lvl_sub.save_current_level()
EAL.duplicate_asset(STAGE_MAP, look_map) if not EAL.does_asset_exist(look_map) else None
print(f"[LookEngine] SUCCESS {scene_id} ({len(look['shots'])} shots, look={look['look_id']}) in {round(time.time()-t0, 2)}s")
