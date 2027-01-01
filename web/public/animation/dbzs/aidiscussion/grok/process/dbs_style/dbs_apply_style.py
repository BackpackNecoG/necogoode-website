
r"""
dbs_apply_style.py
One-time (or re-runnable) DBS Style Engine applier for Unreal Engine 5.8.
Reads dbs_style_rules.json, duplicates /Game/GrokEngineScene/L_StyledStage ->
/Game/GrokEngineScene/DBS/L_DBSStage, tags every actor by asset class (component tags +
CustomDepth stencil values), creates per-class DBS MaterialInstances, builds procedural
DBS post-process & FX materials (ImpactFrame, SpeedLines, AuraFlame, LimbSmear, EnergyBlast),
and spawns reusable DBS FX actors on L_DBSStage.
Writes ONLY under /Game/GrokEngineScene/DBS/.
"""
import json, os, time
import unreal

t0 = time.time()
RULES_PATH = r"C:\AI\Tools\anim-studio\grok_engine\dbs\dbs_style_rules.json"
TIMING_OUT = r"C:\AI\Tools\anim-studio\grok_engine\dbs\style_apply_timing.json"
SRC_MAP = "/Game/GrokEngineScene/L_StyledStage"
DBS_ROOT = "/Game/GrokEngineScene/DBS"
MAT_DIR = f"{DBS_ROOT}/Materials"
CHAR_MAT_DIR = f"{MAT_DIR}/Chars"
ENV_MAT_DIR = f"{MAT_DIR}/Env"
DST_MAP = f"{DBS_ROOT}/L_DBSStage"

rules = json.load(open(RULES_PATH, encoding="utf-8"))
EAL = unreal.EditorAssetLibrary
MEL = unreal.MaterialEditingLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()

def log(msg):
    unreal.log(f"[DBSStyle] {msg}")

for d in [DBS_ROOT, MAT_DIR, CHAR_MAT_DIR, ENV_MAT_DIR, f"{DBS_ROOT}/Anims", f"{DBS_ROOT}/Seq"]:
    EAL.make_directory(d)

# 1. Load or create MaterialParameterCollection MPC_DBS for Sequencer-driven PP & FX parameters
mpc_path = f"{MAT_DIR}/MPC_DBS"
if EAL.does_asset_exist(mpc_path):
    mpc = EAL.load_asset(mpc_path)
else:
    mpc_fac = unreal.MaterialParameterCollectionFactoryNew()
    mpc = AT.create_asset("MPC_DBS", MAT_DIR, unreal.MaterialParameterCollection, mpc_fac)
scalar_defs = [
    ("ImpactIntensity", 0.0),
    ("ImpactInvert", 1.0),
    ("SpeedLineIntensity", 0.0),
    ("AuraIntensity", 0.0),
]
s_params = []
for name, val in scalar_defs:
    sp = unreal.CollectionScalarParameter()
    sp.set_editor_property("parameter_name", name)
    sp.set_editor_property("default_value", float(val))
    s_params.append(sp)
mpc.set_editor_property("scalar_parameters", s_params)
EAL.save_loaded_asset(mpc)
log("Created MPC_DBS")

def make_custom_input(name):
    inp = unreal.CustomInput()
    inp.set_editor_property("input_name", name)
    return inp

def create_fresh_material(name, directory):
    path = f"{directory}/{name}"
    if EAL.does_asset_exist(path):
        m = EAL.load_asset(path)
        MEL.delete_all_material_expressions(m)
        return m
    fac = unreal.MaterialFactoryNew()
    return AT.create_asset(name, directory, unreal.Material, fac)

# 2. Build M_DBS_ImpactFrame (PostProcess B&W / inverted high-contrast flash driven by MPC_DBS)
m_imp = create_fresh_material("M_DBS_ImpactFrame", MAT_DIR)
m_imp.set_editor_property("material_domain", unreal.MaterialDomain.MD_POST_PROCESS)
m_imp.set_editor_property("blendable_location", unreal.BlendableLocation.BL_SCENE_COLOR_AFTER_TONEMAPPING)

n_sc = MEL.create_material_expression(m_imp, unreal.MaterialExpressionSceneTexture, -500, -100)
n_sc.set_editor_property("scene_texture_id", unreal.SceneTextureId.PPI_POST_PROCESS_INPUT0)
n_int = MEL.create_material_expression(m_imp, unreal.MaterialExpressionScalarParameter, -500, 120)
n_int.set_editor_property("parameter_name", "ImpactIntensity")
n_int.set_editor_property("default_value", 1.0)
n_inv = MEL.create_material_expression(m_imp, unreal.MaterialExpressionScalarParameter, -500, 240)
n_inv.set_editor_property("parameter_name", "ImpactInvert")
n_inv.set_editor_property("default_value", 1.0)
n_uv = MEL.create_material_expression(m_imp, unreal.MaterialExpressionScreenPosition, -500, 360)

n_cust = MEL.create_material_expression(m_imp, unreal.MaterialExpressionCustom, -180, 0)
n_cust.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
n_cust.set_editor_property("inputs", [make_custom_input("SceneCol"), make_custom_input("Intensity"), make_custom_input("Invert"), make_custom_input("UV")])
n_cust.set_editor_property("code", """
float3 col = SceneCol.rgb;
if (Intensity <= 0.001) return col;
float lum = dot(col, float3(0.299, 0.587, 0.114));
float bw = smoothstep(0.32, 0.38, lum);
float2 d = UV - float2(0.5, 0.5);
float ang = atan2(d.y, d.x);
float rad = length(d);
float burst = smoothstep(0.45, 0.92, sin(ang * 42.0) * 0.5 + 0.5) * smoothstep(0.16, 0.55, rad);
float inv_bw = lerp(bw, 1.0 - bw, saturate(Invert));
float3 impactCol = lerp(float3(0.02, 0.02, 0.05), float3(0.96, 0.99, 1.0), saturate(inv_bw + burst * 0.45));
return lerp(col, impactCol, saturate(Intensity));
""")
MEL.connect_material_expressions(n_sc, "Color", n_cust, "SceneCol")
MEL.connect_material_expressions(n_int, "", n_cust, "Intensity")
MEL.connect_material_expressions(n_inv, "", n_cust, "Invert")
MEL.connect_material_expressions(n_uv, "", n_cust, "UV")
MEL.connect_material_property(n_cust, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
MEL.recompile_material(m_imp)
EAL.save_loaded_asset(m_imp)
log("Built M_DBS_ImpactFrame")

# 3. Build M_DBS_SpeedLines (PostProcess radial anime speed lines driven by MPC_DBS)
m_spd = create_fresh_material("M_DBS_SpeedLines", MAT_DIR)
m_spd.set_editor_property("material_domain", unreal.MaterialDomain.MD_POST_PROCESS)
m_spd.set_editor_property("blendable_location", unreal.BlendableLocation.BL_SCENE_COLOR_AFTER_TONEMAPPING)

n_sc2 = MEL.create_material_expression(m_spd, unreal.MaterialExpressionSceneTexture, -500, -100)
n_sc2.set_editor_property("scene_texture_id", unreal.SceneTextureId.PPI_POST_PROCESS_INPUT0)
n_sp_int = MEL.create_material_expression(m_spd, unreal.MaterialExpressionScalarParameter, -500, 120)
n_sp_int.set_editor_property("parameter_name", "SpeedLineIntensity")
n_sp_int.set_editor_property("default_value", 1.0)
n_uv2 = MEL.create_material_expression(m_spd, unreal.MaterialExpressionScreenPosition, -500, 240)
n_t2 = MEL.create_material_expression(m_spd, unreal.MaterialExpressionTime, -500, 360)

n_cust2 = MEL.create_material_expression(m_spd, unreal.MaterialExpressionCustom, -180, 0)
n_cust2.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
n_cust2.set_editor_property("inputs", [make_custom_input("SceneCol"), make_custom_input("Intensity"), make_custom_input("UV"), make_custom_input("T")])
n_cust2.set_editor_property("code", """
float3 col = SceneCol.rgb;
if (Intensity <= 0.001) return col;
float2 p = UV - float2(0.5, 0.5);
p.x *= 1.777;
float r = length(p);
float a = atan2(p.y, p.x);
float stepT = floor(T * 24.0);
float h1 = frac(sin(floor(a * 38.0) * 127.1 + stepT * 311.7) * 43758.5453);
float h2 = frac(sin(floor(a * 73.0) * 269.5 + stepT * 183.3) * 43758.5453);
float innerMask = smoothstep(0.30 + h1 * 0.22, 0.62 + h1 * 0.20, r);
float whiteStreak = step(0.76, h2) * innerMask;
float darkStreak = step(0.84, h1) * innerMask * (1.0 - whiteStreak);
float3 res = col;
res = lerp(res, float3(0.02, 0.02, 0.04), darkStreak * Intensity * 0.85);
res = lerp(res, float3(1.0, 0.98, 0.90), whiteStreak * Intensity * 0.92);
return res;
""")
MEL.connect_material_expressions(n_sc2, "Color", n_cust2, "SceneCol")
MEL.connect_material_expressions(n_sp_int, "", n_cust2, "Intensity")
MEL.connect_material_expressions(n_uv2, "", n_cust2, "UV")
MEL.connect_material_expressions(n_t2, "", n_cust2, "T")
MEL.connect_material_property(n_cust2, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
MEL.recompile_material(m_spd)
EAL.save_loaded_asset(m_spd)
log("Built M_DBS_SpeedLines")

# 4. Build M_DBS_AuraFlame (Translucent Unlit Two-Sided Fresnel + upward flame noise)
m_aura = create_fresh_material("M_DBS_AuraFlame", MAT_DIR)
m_aura.set_editor_property("blend_mode", unreal.BlendMode.BLEND_ADDITIVE)
m_aura.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
m_aura.set_editor_property("two_sided", True)
m_aura.set_editor_property("b_used_with_skeletal_mesh", True) if hasattr(m_aura, "b_used_with_skeletal_mesh") else None
try:
    m_aura.set_editor_property("used_with_skeletal_mesh", True)
except Exception:
    pass

n_fr = MEL.create_material_expression(m_aura, unreal.MaterialExpressionFresnel, -500, -140)
n_fr.set_editor_property("exponent", 2.2)
n_wp = MEL.create_material_expression(m_aura, unreal.MaterialExpressionWorldPosition, -500, 0)
n_ta = MEL.create_material_expression(m_aura, unreal.MaterialExpressionTime, -500, 120)
n_ac = MEL.create_material_expression(m_aura, unreal.MaterialExpressionVectorParameter, -500, 240)
n_ac.set_editor_property("parameter_name", "AuraColor")
n_ac.set_editor_property("default_value", unreal.LinearColor(0.25, 0.72, 1.0, 1.0))

n_acust = MEL.create_material_expression(m_aura, unreal.MaterialExpressionCustom, -180, 0)
n_acust.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
n_acust.set_editor_property("inputs", [make_custom_input("Fr"), make_custom_input("WP"), make_custom_input("T"), make_custom_input("Col")])
n_acust.set_editor_property("code", """
float z = WP.z * 0.08 - T * 14.0;
float x = (WP.x + WP.y) * 0.12;
float w1 = sin(x * 2.7 + sin(z * 1.9)) * 0.5 + 0.5;
float w2 = sin(x * 5.3 - z * 3.1 + 1.3) * 0.5 + 0.5;
float flame = smoothstep(0.22, 0.78, w1 * 0.6 + w2 * 0.4);
float edge = pow(saturate(Fr), 1.45);
float3 inner = lerp(Col.rgb, float3(1.0, 0.98, 0.85), smoothstep(0.65, 0.95, flame * edge));
return inner * (0.45 + 1.65 * flame) * edge * 7.5;
""")
MEL.connect_material_expressions(n_fr, "", n_acust, "Fr")
MEL.connect_material_expressions(n_wp, "", n_acust, "WP")
MEL.connect_material_expressions(n_ta, "", n_acust, "T")
MEL.connect_material_expressions(n_ac, "", n_acust, "Col")
MEL.connect_material_property(n_acust, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
MEL.recompile_material(m_aura)
EAL.save_loaded_asset(m_aura)
log("Built M_DBS_AuraFlame")

# 5. Build M_DBS_LimbSmear (Additive Unlit tapered motion smear streak)
m_smear = create_fresh_material("M_DBS_LimbSmear", MAT_DIR)
m_smear.set_editor_property("blend_mode", unreal.BlendMode.BLEND_ADDITIVE)
m_smear.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
m_smear.set_editor_property("two_sided", True)

n_suv = MEL.create_material_expression(m_smear, unreal.MaterialExpressionTextureCoordinate, -450, -60)
n_scol = MEL.create_material_expression(m_smear, unreal.MaterialExpressionVectorParameter, -450, 80)
n_scol.set_editor_property("parameter_name", "SmearColor")
n_scol.set_editor_property("default_value", unreal.LinearColor(0.85, 0.95, 1.0, 1.0))

n_smcust = MEL.create_material_expression(m_smear, unreal.MaterialExpressionCustom, -180, 0)
n_smcust.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
n_smcust.set_editor_property("inputs", [make_custom_input("UV"), make_custom_input("Col")])
n_smcust.set_editor_property("code", """
float u = UV.x;
float v = abs(UV.y - 0.5) * 2.0;
float along = smoothstep(0.0, 0.35, u) * (1.0 - smoothstep(0.65, 1.0, u));
float across = 1.0 - smoothstep(0.15, 0.95, v);
float streaks = 0.65 + 0.35 * sin(UV.y * 42.0);
return Col.rgb * along * across * streaks * 3.8;
""")
MEL.connect_material_expressions(n_suv, "", n_smcust, "UV")
MEL.connect_material_expressions(n_scol, "", n_smcust, "Col")
MEL.connect_material_property(n_smcust, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
MEL.recompile_material(m_smear)
EAL.save_loaded_asset(m_smear)
log("Built M_DBS_LimbSmear")

# 6. Build M_DBS_EnergyBlast (Additive Unlit plasma energy with Fresnel & scrolling bands for core/beam/explosion)
m_en = create_fresh_material("M_DBS_EnergyBlast", MAT_DIR)
m_en.set_editor_property("blend_mode", unreal.BlendMode.BLEND_ADDITIVE)
m_en.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
m_en.set_editor_property("two_sided", True)

n_efr = MEL.create_material_expression(m_en, unreal.MaterialExpressionFresnel, -500, -140)
n_efr.set_editor_property("exponent", 1.8)
n_euv = MEL.create_material_expression(m_en, unreal.MaterialExpressionTextureCoordinate, -500, -20)
n_et = MEL.create_material_expression(m_en, unreal.MaterialExpressionTime, -500, 100)
n_ec1 = MEL.create_material_expression(m_en, unreal.MaterialExpressionVectorParameter, -500, 220)
n_ec1.set_editor_property("parameter_name", "CoreColor")
n_ec1.set_editor_property("default_value", unreal.LinearColor(0.95, 0.99, 1.0, 1.0))
n_ec2 = MEL.create_material_expression(m_en, unreal.MaterialExpressionVectorParameter, -500, 340)
n_ec2.set_editor_property("parameter_name", "EdgeColor")
n_ec2.set_editor_property("default_value", unreal.LinearColor(0.08, 0.62, 1.0, 1.0))
n_eg = MEL.create_material_expression(m_en, unreal.MaterialExpressionScalarParameter, -500, 460)
n_eg.set_editor_property("parameter_name", "EmissiveGain")
n_eg.set_editor_property("default_value", 9.0)

n_ecust = MEL.create_material_expression(m_en, unreal.MaterialExpressionCustom, -160, 40)
n_ecust.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
n_ecust.set_editor_property("inputs", [make_custom_input("Fr"), make_custom_input("UV"), make_custom_input("T"), make_custom_input("CoreCol"), make_custom_input("EdgeCol"), make_custom_input("Gain")])
n_ecust.set_editor_property("code", """
float pulse = 0.78 + 0.22 * sin(UV.y * 28.0 - T * 36.0);
float band = 0.75 + 0.25 * sin(UV.x * 18.0 + T * 24.0);
float3 c = lerp(CoreCol.rgb, EdgeCol.rgb, saturate(Fr * 1.25));
return c * pulse * band * Gain;
""")
MEL.connect_material_expressions(n_efr, "", n_ecust, "Fr")
MEL.connect_material_expressions(n_euv, "", n_ecust, "UV")
MEL.connect_material_expressions(n_et, "", n_ecust, "T")
MEL.connect_material_expressions(n_ec1, "", n_ecust, "CoreCol")
MEL.connect_material_expressions(n_ec2, "", n_ecust, "EdgeCol")
MEL.connect_material_expressions(n_eg, "", n_ecust, "Gain")
MEL.connect_material_property(n_ecust, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
MEL.recompile_material(m_en)
EAL.save_loaded_asset(m_en)
log("Built M_DBS_EnergyBlast")

def make_mi(name, directory, parent, scalars=None, vectors=None):
    path = f"{directory}/{name}"
    if EAL.does_asset_exist(path):
        mi = EAL.load_asset(path)
    else:
        fac = unreal.MaterialInstanceConstantFactoryNew()
        mi = AT.create_asset(name, directory, unreal.MaterialInstanceConstant, fac)
    MEL.set_material_instance_parent(mi, parent)
    for k, v in (scalars or {}).items():
        MEL.set_material_instance_scalar_parameter_value(mi, k, float(v))
    for k, rgba in (vectors or {}).items():
        MEL.set_material_instance_vector_parameter_value(mi, k, unreal.LinearColor(rgba[0], rgba[1], rgba[2], rgba[3]))
    MEL.update_material_instance(mi)
    EAL.save_loaded_asset(mi)
    return mi

mi_blast_core = make_mi("MI_DBS_BlastCore", MAT_DIR, m_en, {"EmissiveGain": 13.0}, {"CoreColor": [1.0, 1.0, 1.0, 1.0], "EdgeColor": [0.15, 0.78, 1.0, 1.0]})
mi_blast_beam = make_mi("MI_DBS_BlastBeam", MAT_DIR, m_en, {"EmissiveGain": 10.0}, {"CoreColor": [0.92, 0.99, 1.0, 1.0], "EdgeColor": [0.05, 0.55, 1.0, 1.0]})
mi_blast_sheath = make_mi("MI_DBS_BlastSheath", MAT_DIR, m_aura, {}, {"AuraColor": [0.15, 0.72, 1.0, 1.0]})
mi_blast_expl = make_mi("MI_DBS_BlastExplosion", MAT_DIR, m_en, {"EmissiveGain": 14.0}, {"CoreColor": [1.0, 0.98, 0.85, 1.0], "EdgeColor": [0.15, 0.70, 1.0, 1.0]})
mi_aura_dark = make_mi("MI_DBS_AuraDark", MAT_DIR, m_aura, {}, {"AuraColor": [0.18, 0.68, 1.0, 1.0]})
mi_smear_a = make_mi("MI_DBS_SmearA", MAT_DIR, m_smear, {}, {"SmearColor": [0.75, 0.92, 1.0, 1.0]})
mi_smear_b = make_mi("MI_DBS_SmearB", MAT_DIR, m_smear, {}, {"SmearColor": [1.0, 0.82, 0.55, 1.0]})

# 7. Load L_StyledStage and save as /Game/GrokEngineScene/DBS/L_DBSStage (avoids duplicate_asset UWorld leak)
lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
ed_sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
lvl_sub.load_level(SRC_MAP)
actor_sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
all_actors = actor_sub.get_all_level_actors()

def tag_actor(actor, class_key):
    cfg = rules["classes"][class_key]
    tag = cfg["tag"]
    stencil = int(cfg["stencil"])
    tags = list(actor.tags)
    if tag not in tags:
        tags.append(tag)
        actor.tags = tags
    for comp in actor.get_components_by_class(unreal.PrimitiveComponent):
        ctags = list(comp.component_tags)
        if tag not in ctags:
            ctags.append(tag)
            comp.component_tags = ctags
        try:
            use_cd = (class_key != "fx")
            comp.set_editor_property("render_custom_depth", use_cd)
            if use_cd:
                comp.set_editor_property("custom_depth_stencil_value", stencil)
        except Exception:
            pass

def clone_mi_with_overrides(src_mat, new_name, out_dir, scalar_overrides, vector_overrides=None):
    dst_path = f"{out_dir}/{new_name}"
    if not EAL.does_asset_exist(dst_path):
        EAL.duplicate_asset(src_mat.get_path_name().split(".")[0], dst_path)
    mi = EAL.load_asset(dst_path)
    if not isinstance(mi, unreal.MaterialInstanceConstant):
        return src_mat
    for k, v in (scalar_overrides or {}).items():
        try:
            MEL.set_material_instance_scalar_parameter_value(mi, k, float(v))
        except Exception:
            pass
    for k, rgba in (vector_overrides or {}).items():
        try:
            MEL.set_material_instance_vector_parameter_value(mi, k, unreal.LinearColor(rgba[0], rgba[1], rgba[2], rgba[3]))
        except Exception:
            pass
    MEL.update_material_instance(mi)
    EAL.save_loaded_asset(mi)
    return mi

styled_counts = {"character": 0, "character_outline": 0, "environment_canyon": 0, "buildings_props": 0, "sky": 0, "fx": 0}
env_mi_cache = {}
fighter_a_mesh = None

for a in all_actors:
    lbl = a.get_actor_label()
    comps = a.get_components_by_class(unreal.MeshComponent)

    # Characters
    if lbl in ("Fighter_A", "Fighter_B") and comps:
        tag_actor(a, "character_skin")
        mc = comps[0]
        if lbl == "Fighter_A" and isinstance(mc, unreal.SkeletalMeshComponent):
            fighter_a_mesh = mc.get_skinned_asset() if hasattr(mc, "get_skinned_asset") else mc.skeletal_mesh
        for idx, m in enumerate(mc.get_materials()):
            if not m or not isinstance(m, unreal.MaterialInstanceConstant):
                continue
            mn = m.get_name()
            if "_SKIN" in mn:
                c = rules["classes"]["character_skin"]
                sc = {**c["shading_model"], **c["rim_light"]}
                sc.pop("cel_bands", None)
                new_m = clone_mi_with_overrides(m, f"MI_DBS_{lbl}_{idx}_SKIN", CHAR_MAT_DIR, sc)
            elif "_HAIR" in mn:
                c = rules["classes"]["character_hair"]
                sc = {**c["shading_model"], **c["rim_light"]}
                sc.pop("cel_bands", None)
                vec = {"HairHighlight": c["specular"]["HairHighlight"]}
                new_m = clone_mi_with_overrides(m, f"MI_DBS_{lbl}_{idx}_HAIR", CHAR_MAT_DIR, sc, vec)
            elif "_EYE" in mn:
                c = rules["classes"]["character_eyes"]
                sc = {"Flat": c["shading_model"]["Flat"]}
                new_m = clone_mi_with_overrides(m, f"MI_DBS_{lbl}_{idx}_EYE", CHAR_MAT_DIR, sc)
            elif "_CLOTH" in mn:
                c = rules["classes"]["character_clothing"]
                sc = {**c["shading_model"], **c["rim_light"]}
                sc.pop("cel_bands", None)
                new_m = clone_mi_with_overrides(m, f"MI_DBS_{lbl}_{idx}_CLOTH", CHAR_MAT_DIR, sc)
            else:
                continue
            mc.set_material(idx, new_m)
        styled_counts["character"] += 1

    # Character Outlines
    elif lbl.startswith("Hull_") and comps:
        tag_actor(a, "character_outline")
        oc = rules["classes"]["character_outline"]["outline"]
        mc = comps[0]
        for idx, m in enumerate(mc.get_materials()):
            if not m or not isinstance(m, unreal.MaterialInstanceConstant):
                continue
            is_hair = "OLH" in m.get_name()
            w = oc["WidthCm_hair"] if is_hair else oc["WidthCm_body"]
            cache_k = f"OL_{lbl}_{'H' if is_hair else 'B'}"
            if cache_k not in env_mi_cache:
                env_mi_cache[cache_k] = clone_mi_with_overrides(
                    m, f"MI_DBS_{cache_k}", CHAR_MAT_DIR,
                    {"WidthCm": w, "ScreenScale": oc["ScreenScale"], "RefDistCm": oc["RefDistCm"]},
                    {"LineColor": oc["LineColor"]}
                )
            mc.set_material(idx, env_mi_cache[cache_k])
        styled_counts["character_outline"] += 1

    # Sky
    elif lbl in ("SkyGradient", "Clouds", "Sun", "HeightHaze") and comps:
        tag_actor(a, "sky")
        if lbl == "SkyGradient":
            mc = comps[0]
            m = mc.get_material(0)
            if m and isinstance(m, unreal.MaterialInstanceConstant):
                sc_cfg = rules["classes"]["sky"]["shading_model"]
                new_m = clone_mi_with_overrides(
                    m, "MI_DBS_SkyGradient", ENV_MAT_DIR,
                    {"MidElevDeg": sc_cfg["MidElevDeg"], "SoftDeg": sc_cfg["SoftDeg"], "GradeAmt": sc_cfg["GradeAmt"]},
                    {"Zenith": sc_cfg["Zenith"], "Mid": sc_cfg["Mid"], "Horizon": sc_cfg["Horizon"]}
                )
                mc.set_material(0, new_m)
        styled_counts["sky"] += 1

    # Buildings / Props / Pillars / Debris
    elif any(lbl.startswith(p) for p in ("Debris_", "GC_Pillar_", "GC_Boulder_", "Building", "Prop", "SM_Staff")) and comps:
        tag_actor(a, "buildings_props")
        pc = rules["classes"]["buildings_props"]
        sc = {**pc["shading_model"], **pc["rim_light"], **pc["outline"], **pc["depth_fade"]}
        for drop in ("cel_bands", "enabled"):
            sc.pop(drop, None)
        mc = comps[0]
        for idx, m in enumerate(mc.get_materials()):
            if m and isinstance(m, unreal.MaterialInstanceConstant):
                ck = f"PROP_{m.get_name()}"
                if ck not in env_mi_cache:
                    env_mi_cache[ck] = clone_mi_with_overrides(m, f"MI_DBS_{ck}", ENV_MAT_DIR, sc)
                mc.set_material(idx, env_mi_cache[ck])
        styled_counts["buildings_props"] += 1

    # Canyon Environment (Ground, Walls, FarRings, Mesas)
    elif any(lbl.startswith(p) for p in ("Ground", "Wall_", "FarRing_", "GC_Mesa_")) and comps:
        tag_actor(a, "environment_canyon")
        ec = rules["classes"]["environment_canyon"]
        sc = {**ec["shading_model"], **ec["rim_light"], **ec["outline"], **ec["depth_fade"]}
        for drop in ("cel_bands", "enabled"):
            sc.pop(drop, None)
        mc = comps[0]
        for idx, m in enumerate(mc.get_materials()):
            if m and isinstance(m, unreal.MaterialInstanceConstant):
                ck = f"CANYON_{m.get_name()}"
                if ck not in env_mi_cache:
                    env_mi_cache[ck] = clone_mi_with_overrides(m, f"MI_DBS_{ck}", ENV_MAT_DIR, sc)
                mc.set_material(idx, env_mi_cache[ck])
        styled_counts["environment_canyon"] += 1

# 8. Add 3 dedicated DBS PostProcessVolumes so Sequencer keys BlendWeight cleanly and GPU skips inactive passes
pp_bloom = actor_sub.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0, 0, 0))
pp_bloom.set_actor_label("PP_DBS_Bloom")
pp_bloom.unbound = True
pp_bloom.priority = 10.0
pp_bloom.blend_weight = 1.0
sb = pp_bloom.settings
sb.override_bloom_intensity = True
sb.bloom_intensity = 1.45
sb.override_bloom_threshold = True
sb.bloom_threshold = 1.0
pp_bloom.settings = sb
tag_actor(pp_bloom, "fx")

pp_spd = actor_sub.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0, 0, 0))
pp_spd.set_actor_label("PP_DBS_SpeedLines")
pp_spd.unbound = True
pp_spd.priority = 15.0
pp_spd.blend_weight = 0.0
ss = pp_spd.settings
ss.weighted_blendables = unreal.WeightedBlendables(array=[unreal.WeightedBlendable(weight=1.0, object=m_spd)])
pp_spd.settings = ss
tag_actor(pp_spd, "fx")

pp_imp = actor_sub.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0, 0, 0))
pp_imp.set_actor_label("PP_DBS_Impact")
pp_imp.unbound = True
pp_imp.priority = 20.0
pp_imp.blend_weight = 0.0
si = pp_imp.settings
si.weighted_blendables = unreal.WeightedBlendables(array=[unreal.WeightedBlendable(weight=1.0, object=m_imp)])
pp_imp.settings = si
tag_actor(pp_imp, "fx")

# 9. Spawn Reusable DBS FX Actors (hidden below floor at Z=-600 until keyed by Sequencer)
HIDE = unreal.Vector(0.0, 0.0, -600.0)
sm_plane = EAL.load_asset("/Engine/BasicShapes/Plane")
sm_sphere = EAL.load_asset("/Engine/BasicShapes/Sphere")
sm_cyl = EAL.load_asset("/Engine/BasicShapes/Cylinder")
sm_boulder = EAL.load_asset("/Game/Sets/CanyonDBZ_v1_dev3/Meshes/SM_Boulder_D") or sm_sphere

def spawn_fx_mesh(label, mesh, mat, scale=(0.001, 0.001, 0.001)):
    act = actor_sub.spawn_actor_from_class(unreal.StaticMeshActor, HIDE)
    act.set_actor_label(label)
    smc = act.static_mesh_component
    smc.set_static_mesh(mesh)
    smc.set_mobility(unreal.ComponentMobility.MOVABLE)
    smc.set_cast_shadow(False)
    if mat:
        smc.set_material(0, mat)
    act.set_actor_scale3d(unreal.Vector(scale[0], scale[1], scale[2]))
    tag_actor(act, "fx")
    styled_counts["fx"] += 1
    return act

# Aura Shell for Dark (duplicate SkeletalMeshActor with M_DBS_AuraFlame)
if fighter_a_mesh:
    aura_act = actor_sub.spawn_actor_from_class(unreal.SkeletalMeshActor, HIDE)
    aura_act.set_actor_label("FX_AuraShell_A")
    skc = aura_act.skeletal_mesh_component
    skc.set_skeletal_mesh_asset(fighter_a_mesh) if hasattr(skc, "set_skeletal_mesh_asset") else skc.set_skeletal_mesh(fighter_a_mesh)
    skc.set_mobility(unreal.ComponentMobility.MOVABLE)
    skc.set_cast_shadow(False)
    for i in range(skc.get_num_materials()):
        skc.set_material(i, mi_aura_dark)
    tag_actor(aura_act, "fx")
    styled_counts["fx"] += 1

# Procedural Translucent Radial Ground Crack (no opaque black rectangle!)
m_gcrack = create_fresh_material("M_DBS_GroundCrack", MAT_DIR)
m_gcrack.set_editor_property("blend_mode", unreal.BlendMode.BLEND_TRANSLUCENT)
m_gcrack.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
m_gcrack.set_editor_property("two_sided", True)
n_guv = MEL.create_material_expression(m_gcrack, unreal.MaterialExpressionTextureCoordinate, -450, 0)
n_gcol = MEL.create_material_expression(m_gcrack, unreal.MaterialExpressionCustom, -180, -80)
n_gcol.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
n_gcol.set_editor_property("inputs", [make_custom_input("UV")])
n_gcol.set_editor_property("code", "return float3(0.03, 0.02, 0.04);")
n_gop = MEL.create_material_expression(m_gcrack, unreal.MaterialExpressionCustom, -180, 100)
n_gop.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT1)
n_gop.set_editor_property("inputs", [make_custom_input("UV")])
n_gop.set_editor_property("code", """
float2 p = (UV - float2(0.5, 0.5)) * 2.0;
float r = length(p);
if (r > 0.96) return 0.0;
float a = atan2(p.y, p.x);
float jagged = a + 0.09 * sin(r * 22.0) + 0.05 * cos(r * 41.0);
float spokes = pow(abs(sin(jagged * 7.0)), 14.0);
float ring1 = smoothstep(0.035, 0.0, abs(r - 0.38 - 0.05 * sin(a * 9.0)));
float ring2 = smoothstep(0.028, 0.0, abs(r - 0.68 - 0.06 * cos(a * 11.0)));
float fade = (1.0 - smoothstep(0.65, 0.95, r)) * smoothstep(0.06, 0.14, r);
return saturate((spokes * 0.95 + ring1 * 0.85 + ring2 * 0.65) * fade);
""")
MEL.connect_material_expressions(n_guv, "", n_gcol, "UV")
MEL.connect_material_expressions(n_guv, "", n_gop, "UV")
MEL.connect_material_property(n_gcol, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
MEL.connect_material_property(n_gop, "", unreal.MaterialProperty.MP_OPACITY)
MEL.recompile_material(m_gcrack)
EAL.save_loaded_asset(m_gcrack)

# Procedural Additive Anime Eye Glow Glint (no opaque square!)
m_eglow = create_fresh_material("M_DBS_EyeGlow", MAT_DIR)
m_eglow.set_editor_property("blend_mode", unreal.BlendMode.BLEND_ADDITIVE)
m_eglow.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
m_eglow.set_editor_property("two_sided", True)
n_euv2 = MEL.create_material_expression(m_eglow, unreal.MaterialExpressionTextureCoordinate, -450, 0)
n_ecust2 = MEL.create_material_expression(m_eglow, unreal.MaterialExpressionCustom, -180, 0)
n_ecust2.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
n_ecust2.set_editor_property("inputs", [make_custom_input("UV")])
n_ecust2.set_editor_property("code", """
float2 p = (UV - float2(0.5, 0.5)) * 2.0;
float r = length(p);
float core = exp(-r * r * 18.0);
float hbar = exp(-abs(p.y) * 26.0) * exp(-abs(p.x) * 2.4);
float vbar = exp(-abs(p.x) * 22.0) * exp(-abs(p.y) * 5.0);
float flare = saturate(core + hbar * 0.9 + vbar * 0.65);
return lerp(float3(0.15, 0.78, 1.0), float3(1.0, 1.0, 1.0), core) * flare * 11.0;
""")
MEL.connect_material_expressions(n_euv2, "", n_ecust2, "UV")
MEL.connect_material_property(n_ecust2, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
MEL.recompile_material(m_eglow)
EAL.save_loaded_asset(m_eglow)

mat_crack = m_gcrack
mat_eye = m_eglow
mat_spark = EAL.load_asset("/Game/ChoreoLive/FX/M_Spark")
mat_ring = EAL.load_asset("/Game/ChoreoLive/FX/M_Ring")
mat_star = EAL.load_asset("/Game/ChoreoLive/FX/FlipbookDBZS/MI_FB_impact_star") or mat_spark
mat_dust = EAL.load_asset("/Game/ChoreoLive/FX/FlipbookDBZS/MI_FB_dust_burst") or EAL.load_asset("/Game/ChoreoLive/Materials/M_Puff")
mat_puff = EAL.load_asset("/Game/ChoreoLive/Materials/M_Puff") or mat_dust
mat_pebble = EAL.load_asset("/Game/ChoreoLive/FX/MP_pebble") or EAL.load_asset("/Game/Sets/CanyonDBZ_v1_r8/Materials/MI_PaintedRockFar_Debris")

# Power-up FX
spawn_fx_mesh("FX_GroundCrack_A", sm_plane, mat_crack)
spawn_fx_mesh("FX_EyeGlow_A", sm_plane, mat_eye)
for i in range(6):
    spawn_fx_mesh(f"FX_AuraSpark_{i}", sm_plane, mat_spark)

# Contact Burst FX (2 pools so overlapping bursts never clash)
for i in range(2):
    spawn_fx_mesh(f"FX_ImpactStar_{i}", sm_plane, mat_star)
    spawn_fx_mesh(f"FX_ImpactRing_{i}", sm_plane, mat_ring)
    spawn_fx_mesh(f"FX_ImpactSpark_{i}", sm_plane, mat_spark)

# Dust & Debris FX
for i in range(3):
    spawn_fx_mesh(f"FX_DustBurst_{i}", sm_plane, mat_dust)
for i in range(6):
    spawn_fx_mesh(f"FX_DebrisPebble_{i}", sm_boulder, mat_pebble)

# Limb Smear FX
spawn_fx_mesh("FX_LimbSmear_A", sm_plane, mi_smear_a)
spawn_fx_mesh("FX_LimbSmear_B", sm_plane, mi_smear_b)

# Upgraded Palm Blast FX
spawn_fx_mesh("FX_DBS_BlastCore", sm_sphere, mi_blast_core)
spawn_fx_mesh("FX_DBS_BlastBeam", sm_cyl, mi_blast_beam)
spawn_fx_mesh("FX_DBS_BlastSheath", sm_cyl, mi_blast_sheath)
spawn_fx_mesh("FX_DBS_BlastRing1", sm_plane, mat_ring)
spawn_fx_mesh("FX_DBS_BlastRing2", sm_plane, mat_ring)
spawn_fx_mesh("FX_DBS_BlastExplosion", sm_sphere, mi_blast_expl)

unreal.EditorLoadingAndSavingUtils.save_map(ed_sub.get_editor_world(), DST_MAP)
dt = time.time() - t0
timing = {
    "style_apply_in_ue_s": round(dt, 3),
    "dst_map": DST_MAP,
    "styled_counts": styled_counts,
    "materials_created": [
        f"{MAT_DIR}/MPC_DBS",
        f"{MAT_DIR}/M_DBS_ImpactFrame",
        f"{MAT_DIR}/M_DBS_SpeedLines",
        f"{MAT_DIR}/M_DBS_AuraFlame",
        f"{MAT_DIR}/M_DBS_LimbSmear",
        f"{MAT_DIR}/M_DBS_EnergyBlast",
    ],
}
with open(TIMING_OUT, "w", encoding="utf-8") as f:
    json.dump(timing, f, indent=2)
log(f"DONE in {dt:.2f}s | counts={styled_counts}")


