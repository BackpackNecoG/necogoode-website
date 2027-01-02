#!/usr/bin/env python3
"""
ue_render_interaction_v1.py — Plain-Stage UE 5.8 Loader for Interaction Engine v1
Uses full-finger SKM_Quinn_Simple fighters with crisp 2-band unlit toon shading on a neutral studio stage.
"""
import json, math, os, time
import unreal

t0 = time.time()
COMP_JSON = os.environ["INTERACTION_COMPILED_JSON"]
OUT_DIR = "C:/AI/Tools/anim-studio/unreal_target_dev/FightStage/Saved/MovieRenders/interaction_v1"
ROOT = "/Game/GrokEngineScene/InteractionV1"
ANIM_DIR = f"{ROOT}/Anims"
MAT_DIR = f"{ROOT}/Materials"
SEQ_DIR = f"{ROOT}/Seq"
MAP_PATH = f"{ROOT}/L_InteractionStage"

comp = json.load(open(COMP_JSON, encoding="utf-8"))
fps = 30
n_frames = int(comp["n_frames"])

EAL = unreal.EditorAssetLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()
MEL = unreal.MaterialEditingLibrary
sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)

for d in (ROOT, ANIM_DIR, MAT_DIR, SEQ_DIR):
    EAL.make_directory(d)

if EAL.does_asset_exist(MAP_PATH):
    EAL.delete_asset(MAP_PATH)
EAL.duplicate_asset("/Game/GrokEngineScene/DBS/L_DBSStage_v2", MAP_PATH)
lvl_sub.load_level(MAP_PATH)
# Clear all old visual actors so L_InteractionStage is a 100% clean neutral plain studio stage!
for _a in list(sub.get_all_level_actors()):
    if isinstance(_a, (unreal.SkeletalMeshActor, unreal.StaticMeshActor, unreal.CineCameraActor, unreal.PostProcessVolume)):
        sub.destroy_actor(_a)

# Unbound PostProcessVolume locking neutral exposure so plain toon colors never clip or go black
ppv = sub.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0, 0, 0))
ppv.set_actor_label("NeutralPP")
ppv.set_editor_property("unbound", True)
pps = ppv.settings
pps.override_auto_exposure_min_brightness = True
pps.override_auto_exposure_max_brightness = True
pps.auto_exposure_min_brightness = 1.0
pps.auto_exposure_max_brightness = 1.0
ppv.settings = pps

def make_cel_mat(name, rgb, is_bg=False):
    p = f"{MAT_DIR}/{name}"
    if EAL.does_asset_exist(p):
        EAL.delete_asset(p)
    mat = AT.create_asset(name, MAT_DIR, unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property("used_with_skeletal_mesh", True)
    mat.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT)
    if is_bg:
        c = MEL.create_material_expression(mat, unreal.MaterialExpressionConstant3Vector, -300, 0)
        c.set_editor_property("constant", unreal.LinearColor(rgb[0], rgb[1], rgb[2], 1.0))
        MEL.connect_material_property(c, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    else:
        wn = MEL.create_material_expression(mat, unreal.MaterialExpressionVertexNormalWS, -520, 0)
        custom = MEL.create_material_expression(mat, unreal.MaterialExpressionCustom, -240, 0)
        custom.set_editor_property("output_type", unreal.CustomMaterialOutputType.CMOT_FLOAT3)
        inp = unreal.CustomInput()
        inp.set_editor_property("input_name", "N")
        custom.set_editor_property("inputs", [inp])
        custom.set_editor_property("code", (
            f"float3 base = float3({rgb[0]:.4f},{rgb[1]:.4f},{rgb[2]:.4f});"
            f"float3 L = normalize(float3(0.40, -0.72, 0.56));"
            f"float ndl = dot(normalize(N), L) * 0.5 + 0.5;"
            f"float band = smoothstep(0.44, 0.52, ndl);"
            f"float rim = pow(saturate(1.0 - abs(dot(normalize(N), float3(0.0, -1.0, 0.0)))), 3.0) * 0.18;"
            f"return lerp(base * 0.52, base * 1.08, band) + rim * float3(0.85, 0.90, 1.0);"
        ))
        MEL.connect_material_expressions(wn, "", custom, "N")
        MEL.connect_material_property(custom, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    MEL.recompile_material(mat)
    EAL.save_loaded_asset(mat)
    return mat

m_floor = make_cel_mat("M_PlainFloor", [0.46, 0.48, 0.52], is_bg=True)
m_bg    = make_cel_mat("M_PlainBackdrop", [0.72, 0.75, 0.80], is_bg=True)
m_B_0   = make_cel_mat("M_Shadow_Main", comp["fighters"]["B"]["base_color_rgb"], is_bg=False)
m_B_1   = make_cel_mat("M_Shadow_Acc",  comp["fighters"]["B"]["accent_color_rgb"], is_bg=False)
m_A_0   = make_cel_mat("M_Dark_Main",   comp["fighters"]["A"]["base_color_rgb"], is_bg=False)
m_A_1   = make_cel_mat("M_Dark_Acc",    comp["fighters"]["A"]["accent_color_rgb"], is_bg=False)

cube_mesh = unreal.load_asset("/Engine/BasicShapes/Cube")
floor_a = sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0, 0, -5))
floor_a.set_actor_label("NeutralFloor")
floor_a.static_mesh_component.set_static_mesh(cube_mesh)
floor_a.set_actor_scale3d(unreal.Vector(40.0, 40.0, 0.1))
floor_a.static_mesh_component.set_material(0, m_floor)

bg_a = sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0, 420, 200))
bg_a.set_actor_label("NeutralBackdrop")
bg_a.static_mesh_component.set_static_mesh(cube_mesh)
bg_a.set_actor_scale3d(unreal.Vector(40.0, 0.2, 24.0))
bg_a.static_mesh_component.set_material(0, m_bg)

skm = unreal.load_asset("/Game/GrokEngineScene/Bodies/Quinn/SKM_Quinn_Simple")
skel = skm.skeleton

def write_anim(anim_name, tracks_dict):
    p = f"{ANIM_DIR}/{anim_name}"
    if EAL.does_asset_exist(p):
        EAL.delete_asset(p)
    fac = unreal.AnimSequenceFactory()
    fac.target_skeleton = skel
    anim = AT.create_asset(anim_name, ANIM_DIR, unreal.AnimSequence, fac)
    ctrl = anim.controller
    ctrl.open_bracket("InteractionV1Tracks", False)
    try:
        ctrl.remove_all_bone_tracks(False)
        ctrl.set_frame_rate(unreal.FrameRate(fps, 1), False)
        ctrl.set_number_of_frames(unreal.FrameNumber(max(1, n_frames - 1)), False)
        ones = [unreal.Vector(1.0, 1.0, 1.0)] * n_frames
        for bname, td in tracks_dict.items():
            pos_k = [unreal.Vector(v[0], v[1], v[2]) for v in td["pos"]]
            rot_k = [unreal.Quat(q[0], q[1], q[2], q[3]) for q in td["rot"]]
            ctrl.add_bone_curve(bname, False) if hasattr(ctrl, "add_bone_curve") else ctrl.add_bone_track(bname, False)
            ctrl.set_bone_track_keys(bname, pos_k, rot_k, ones, False)
    finally:
        ctrl.close_bracket(False)
    EAL.save_loaded_asset(anim)
    return anim

bound = []
for slot, lbl, m0, m1 in [("B", "Quinn_Shadow_B", m_B_0, m_B_1), ("A", "Quinn_Dark_A", m_A_0, m_A_1)]:
    act = sub.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(0, 0, 0))
    act.set_actor_label(lbl)
    skc = act.skeletal_mesh_component
    skc.set_skeletal_mesh_asset(skm) if hasattr(skc, "set_skeletal_mesh_asset") else skc.set_skeletal_mesh(skm)
    if skc.get_num_materials() >= 1: skc.set_material(0, m0)
    if skc.get_num_materials() >= 2: skc.set_material(1, m1)
    anim = write_anim(f"AS_InteractionV1_{slot}", comp["tracks"][slot])
    bound.append((act, anim))

seq_path = f"{SEQ_DIR}/LS_InteractionV1"
if EAL.does_asset_exist(seq_path):
    EAL.delete_asset(seq_path)
seq = AT.create_asset("LS_InteractionV1", SEQ_DIR, unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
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

frames = comp["frames"]
seg_ranges = []
cur_s = frames[0]["segment_id"]; s0 = 0
for i, fr in enumerate(frames):
    if fr["segment_id"] != cur_s:
        seg_ranges.append((cur_s, s0, i - 1))
        cur_s = fr["segment_id"]; s0 = i
seg_ranges.append((cur_s, s0, len(frames) - 1))
seg_by_id = {s["segment_id"]: s for s in comp["segments"]}

for sidx, (sid, sf, ef) in enumerate(seg_ranges):
    sc = seg_by_id[sid]["camera"]
    cam = sub.spawn_actor_from_class(unreal.CineCameraActor, unreal.Vector(0.0, -float(sc["distance_cm"]), float(sc["height_cm"])))
    cam.set_actor_label(f"InterCam_{sidx}_{sid}")
    cc = cam.get_cine_camera_component()
    cc.set_editor_property("current_focal_length", float(sc["focal_mm"]))
    try:
        fs_dof = cc.get_editor_property("focus_settings")
        fs_dof.set_editor_property("focus_method", unreal.CameraFocusMethod.DISABLE)
        cc.set_editor_property("focus_settings", fs_dof)
    except Exception:
        pass

    cam_b = seq.add_possessable(cam)
    t_trk = cam_b.add_track(unreal.MovieScene3DTransformTrack)
    t_sec = t_trk.add_section()
    t_sec.set_range(0, n_frames)
    chs = t_sec.get_all_channels()
    for fi in range(sf, ef + 1):
        pA = frames[fi]["pts"]["A"]["pelvis"]; pB = frames[fi]["pts"]["B"]["pelvis"]
        mid_x = 0.5 * (pA[0] + pB[0])
        cx, cy, cz = mid_x, -float(sc["distance_cm"]), float(sc["height_cm"])
        dz = float(sc["target_z_cm"]) - cz
        pitch = math.degrees(math.atan2(dz, float(sc["distance_cm"])))
        yaw = 90.0
        fn = unreal.FrameNumber(int(fi))
        for ci, v in enumerate((cx, cy, cz, 0.0, pitch, yaw, 1.0, 1.0, 1.0)):
            chs[ci].add_key(fn, float(v), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

    csec = cut_trk.add_section()
    csec.set_range(sf if sidx > 0 else -2, ef + 1 if sidx < len(seg_ranges) - 1 else n_frames + 2)
    if hasattr(cam_b, "get_binding_id"):
        csec.set_camera_binding_id(cam_b.get_binding_id())
    else:
        bid = unreal.MovieSceneObjectBindingID()
        bid.set_editor_property("guid", cam_b.get_id())
        csec.set_editor_property("camera_binding_id", bid)

EAL.save_loaded_asset(seq)

mrq_path = f"{SEQ_DIR}/MRQ_InteractionV1"
if EAL.does_asset_exist(mrq_path):
    EAL.delete_asset(mrq_path)
cfg = AT.create_asset("MRQ_InteractionV1", SEQ_DIR, unreal.MoviePipelinePrimaryConfig, unreal.MoviePipelinePrimaryConfigFactory())
cfg.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
cfg.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase)
out_s = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
out_s.output_resolution = unreal.IntPoint(1920, 1080)
out_s.output_directory = unreal.DirectoryPath(OUT_DIR)
out_s.file_name_format = "interaction_v1.{frame_number}"
out_s.use_custom_playback_range = True
out_s.custom_start_frame = 0
out_s.custom_end_frame = n_frames - 1
EAL.save_loaded_asset(cfg)

lvl_sub.save_current_level()
print(f"[InteractionV1] SUCCESS {n_frames}f in {round(time.time()-t0, 2)}s")
