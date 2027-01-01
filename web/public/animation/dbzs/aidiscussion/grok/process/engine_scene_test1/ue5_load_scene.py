r"""
Grok Engine UE 5.8 Scene Loader (ue5_load_scene.py)
Loads any scene_compiled.json directly into UE 5.8 AnimSequences via AnimationDataController
(zero FBX round-trip), dresses cast actors on persistent /Game/GrokEngineScene/L_EngineStage,
binds a fresh LevelSequence, and configures MRQ (1920x1080 @ script fps).
Writes ONLY under /Game/GrokEngineScene/.
"""
import json, os, time
import unreal

GAME_ROOT = "/Game/GrokEngineScene"
TEMPLATE_MAP = f"{GAME_ROOT}/L_EngineStage"
ENGINE_DIR = r"C:\AI\Tools\anim-studio\grok_engine"
RENDER_BASE = r"C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\Saved\MovieRenders"

BODY_MESHES = {
    "quinn": f"{GAME_ROOT}/Bodies/Quinn/SKM_Quinn_Simple",
    "manny": f"{GAME_ROOT}/Bodies/Manny/SKM_Manny_Simple",
}

def log(msg):
    unreal.log(f"[GrokEngineLoad] {msg}")

def get_or_create_anim(anim_name, anim_dir, skeleton):
    anim_path = f"{anim_dir}/{anim_name}"
    if unreal.EditorAssetLibrary.does_asset_exist(anim_path):
        anim = unreal.EditorAssetLibrary.load_asset(anim_path)
        if anim and anim.get_skeleton() == skeleton:
            return anim
        unreal.EditorAssetLibrary.delete_asset(anim_path)
    factory = unreal.AnimSequenceFactory()
    factory.target_skeleton = skeleton
    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    anim = asset_tools.create_asset(anim_name, anim_dir, unreal.AnimSequence, factory)
    return anim

def write_anim_tracks(anim, tracks_dict, fps, n_frames):
    ctrl = anim.controller
    ctrl.open_bracket("GrokEngineLoadTracks", False)
    try:
        ctrl.remove_all_bone_tracks(False)
        ctrl.set_frame_rate(unreal.FrameRate(int(fps), 1), False)
        ctrl.set_number_of_frames(unreal.FrameNumber(max(1, int(n_frames) - 1)), False)
        ones = [unreal.Vector(1.0, 1.0, 1.0)] * n_frames
        for bname, td in tracks_dict.items():
            pos_keys = [unreal.Vector(p[0], p[1], p[2]) for p in td["pos"]]
            rot_keys = [unreal.Quat(q[0], q[1], q[2], q[3]) for q in td["rot"]]
            ctrl.add_bone_track(bname, False)
            ctrl.set_bone_track_keys(bname, pos_keys, rot_keys, ones, False)
    finally:
        ctrl.close_bracket(False)
    unreal.EditorAssetLibrary.save_loaded_asset(anim)

def load_scene(json_path, in_place=False):
    t_start = time.time()
    data = json.load(open(json_path, encoding="utf-8"))
    scene_id = data["scene_id"]
    fps = int(data.get("fps", 30))
    n_frames = int(data["n_frames"])
    cast = data["cast"]
    actors_data = data["actors"]
    contacts = data.get("contact_frames", [])

    anims_dir = f"{GAME_ROOT}/Anims"
    seq_dir = f"{GAME_ROOT}/Seq"
    for d in [anims_dir, seq_dir]:
        unreal.EditorAssetLibrary.make_directory(d)

    # 1. Load persistent template stage (skip reload if already open in live-watcher mode)
    t_map0 = time.time()
    lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    ed_sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
    cur_world = ed_sub.get_editor_world()
    if not (in_place and cur_world and cur_world.get_path_name().startswith(TEMPLATE_MAP)):
        ok = lvl_sub.load_level(TEMPLATE_MAP)
        if not ok:
            raise RuntimeError(f"Failed to load template map {TEMPLATE_MAP}")
    t_map = round(time.time() - t_map0, 3)

    # Find actors on stage
    actor_sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    by_label = {a.get_actor_label(): a for a in actor_sub.get_all_level_actors()}
    cam = by_label.get("Engine_StageCam")
    if cam is None:
        raise RuntimeError("Engine_StageCam missing from L_EngineStage")

    # 2. Dress cast actors & write AnimSequences directly via AnimationDataController
    t_anim0 = time.time()
    bound_pairs = []
    for c in cast:
        slot = c["slot"]
        cid = c["id"]
        body = c.get("body", "quinn").lower()
        skin = c.get("skin", "dark_v1")
        mesh_path = BODY_MESHES.get(body, BODY_MESHES["quinn"])
        mesh = unreal.EditorAssetLibrary.load_asset(mesh_path)
        if mesh is None:
            raise RuntimeError(f"Body mesh not found: {mesh_path}")
        skel = mesh.skeleton

        label = f"Actor_{slot}"
        actor = by_label.get(label)
        if actor is None:
            actor = actor_sub.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(0.0, 0.0, 0.0))
            actor.set_actor_label(label)
        comp = actor.skeletal_mesh_component
        comp.set_skeletal_mesh_asset(mesh)

        mi_path = f"{GAME_ROOT}/Materials/MI_{skin}"
        mi = unreal.EditorAssetLibrary.load_asset(mi_path) if unreal.EditorAssetLibrary.does_asset_exist(mi_path) else None
        if mi:
            for si in range(comp.get_num_materials()):
                comp.set_material(si, mi)

        anim_name = f"AS_{scene_id}_{cid}"
        anim = get_or_create_anim(anim_name, anims_dir, skel)
        write_anim_tracks(anim, actors_data[slot]["tracks"], fps, n_frames)
        bound_pairs.append((actor, anim))
        log(f"Wrote {anim.get_path_name()} ({n_frames}f @ {fps}fps, {len(actors_data[slot]['tracks'])} bones) for {cid} ({body}/{skin})")
    t_anim = round(time.time() - t_anim0, 3)

    # 3. Save level before binding, then create/overwrite LevelSequence & MRQ config
    t_seq0 = time.time()
    lvl_sub.save_current_level()

    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    seq_name = f"LS_{scene_id}"
    seq_path = f"{seq_dir}/{seq_name}"
    if unreal.EditorAssetLibrary.does_asset_exist(seq_path):
        unreal.EditorAssetLibrary.delete_asset(seq_path)
    seq = asset_tools.create_asset(seq_name, seq_dir, unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    seq.set_display_rate(unreal.FrameRate(fps, 1))
    seq.set_playback_start(0)
    seq.set_playback_end(n_frames)

    for actor, anim in bound_pairs:
        binding = seq.add_possessable(actor)
        anim_track = binding.add_track(unreal.MovieSceneSkeletalAnimationTrack)
        sec = anim_track.add_section()
        sec.set_range(0, n_frames)
        pr = sec.get_editor_property("params")
        pr.set_editor_property("animation", anim)
        sec.set_editor_property("params", pr)

    cam_binding = seq.add_possessable(cam)
    add_trk = getattr(seq, "add_track", None) or getattr(seq, "add_master_track")
    cut_track = add_trk(unreal.MovieSceneCameraCutTrack)
    cut_sec = cut_track.add_section()
    cut_sec.set_range(0, n_frames)
    if hasattr(cam_binding, "get_binding_id"):
        cut_sec.set_camera_binding_id(cam_binding.get_binding_id())
    else:
        bid = unreal.MovieSceneObjectBindingID()
        bid.set_editor_property("guid", cam_binding.get_id())
        cut_sec.set_editor_property("camera_binding_id", bid)

    for cw in contacts:
        mk = unreal.MovieSceneMarkedFrame()
        mk.frame_number = unreal.FrameNumber(int(cw["global_frame"]))
        mk.label = str(cw.get("label", "CONTACT"))
        seq.add_marked_frame(mk)

    unreal.EditorAssetLibrary.save_loaded_asset(seq)
    lvl_sub.save_current_level()

    # MRQ Primary Config (1920x1080 @ fps)
    out_dir = os.path.join(RENDER_BASE, scene_id)
    os.makedirs(out_dir, exist_ok=True)
    cfg_name = f"MRQ_{scene_id}"
    cfg_path = f"{seq_dir}/{cfg_name}"
    if unreal.EditorAssetLibrary.does_asset_exist(cfg_path):
        unreal.EditorAssetLibrary.delete_asset(cfg_path)
    cfg = asset_tools.create_asset(cfg_name, seq_dir, unreal.MoviePipelinePrimaryConfig, unreal.MoviePipelinePrimaryConfigFactory())
    out = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
    out.set_editor_property("output_directory", unreal.DirectoryPath(out_dir))
    out.set_editor_property("file_name_format", f"{scene_id}.{{frame_number}}")
    out.set_editor_property("output_resolution", unreal.IntPoint(1920, 1080))
    out.set_editor_property("use_custom_frame_rate", True)
    out.set_editor_property("output_frame_rate", unreal.FrameRate(fps, 1))
    out.set_editor_property("zero_pad_frame_numbers", 4)
    cfg.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase)
    cfg.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
    aa = cfg.find_or_add_setting_by_class(unreal.MoviePipelineAntiAliasingSetting)
    aa.set_editor_property("spatial_sample_count", 1)
    aa.set_editor_property("temporal_sample_count", 1)
    aa.set_editor_property("override_anti_aliasing", True)
    aa.set_editor_property("anti_aliasing_method", unreal.AntiAliasingMethod.AAM_TEMPORAL_AA)
    aa.set_editor_property("engine_warm_up_count", 8)
    aa.set_editor_property("render_warm_up_count", 8)
    gs = cfg.find_or_add_setting_by_class(unreal.MoviePipelineGameOverrideSetting)
    gs.set_editor_property("cinematic_quality_settings", True)
    unreal.EditorAssetLibrary.save_loaded_asset(cfg)
    t_seq = round(time.time() - t_seq0, 3)

    t_tot = round(time.time() - t_start, 3)
    timing = {
        "scene_id": scene_id,
        "map_path": TEMPLATE_MAP,
        "seq_path": seq_path,
        "mrq_path": cfg_path,
        "output_dir": out_dir,
        "fps": fps,
        "n_frames": n_frames,
        "load_map_s": t_map,
        "anim_write_s": t_anim,
        "seq_and_mrq_bind_s": t_seq,
        "total_ue_python_s": t_tot,
    }
    os.makedirs(ENGINE_DIR, exist_ok=True)
    with open(os.path.join(ENGINE_DIR, "last_load_timing.json"), "w", encoding="utf-8") as fh:
        json.dump(timing, fh, indent=2)
    log(f"SUCCESS: {scene_id} loaded in {t_tot}s (map={t_map}s, anim={t_anim}s, seq={t_seq}s)")
    return timing

if __name__ == "__main__":
    try:
        jp = os.environ.get("GROK_SCENE_JSON", os.path.join(ENGINE_DIR, "scene_compiled.json"))
        load_scene(jp)
    except Exception:
        import traceback
        unreal.log_error("[GrokEngineLoad] FAILED: " + traceback.format_exc())
        raise
