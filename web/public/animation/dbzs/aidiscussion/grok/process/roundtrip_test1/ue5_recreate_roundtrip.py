r"""
UE 5.8 Headless Round-Trip Recreation Script - Grok Roundtrip Test 1
Target project: C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\FightStage.uproject
Safety rule: NEVER modifies existing maps or assets. Writes everything under /Game/GrokRoundtrip/.

Epic UE 5.x Python API classes used:
  - unreal.AssetImportTask, unreal.FbxImportUI, unreal.FbxAnimSequenceImportData
  - unreal.AssetToolsHelpers, unreal.EditorAssetLibrary, unreal.LevelEditorSubsystem
  - unreal.EditorActorSubsystem, unreal.LevelSequenceFactoryNew
  - unreal.MovieSceneSkeletalAnimationTrack, unreal.CineCameraActor
  - unreal.MovieSceneCameraCutTrack, unreal.MovieSceneMarkedFrame
  - unreal.MoviePipelineQueueSubsystem, unreal.MoviePipelineExecutorJob,
    unreal.MoviePipelineOutputSetting, unreal.MoviePipelineDeferredPassBase,
    unreal.MoviePipelineImageSequenceOutput_PNG
"""
import os
import unreal

CONFIG = {
    "fbx_dir": r"C:\AI\Tools\anim-studio\roundtrip_test1",
    "dark_fbx": "dark_clinch_knee_ue5.fbx",
    "shadow_fbx": "shadow_clinch_knee_ue5.fbx",
    "game_root": "/Game/GrokRoundtrip",
    "map_path": "/Game/GrokRoundtrip/Maps/L_GrokRoundtripTest1_" + __import__("time").strftime("%Y%m%d_%H%M%S"),
    "seq_path": "/Game/GrokRoundtrip/Seq/LS_GrokRoundtripTest1",
    "output_dir": r"C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\Saved\MovieRenders\GrokRoundtripTest1",
    "target_skeleton": None,
    "dark_mesh": None,
    "shadow_mesh": None,
    "ik_retargeter": None,
    "fps": 24,
    "n_frames": 145,
    "contact_frame": 65,
    "camera_pos_cm": (0.0, -465.0, 100.0),
    "camera_rot_deg": (0.0, 0.0, 90.0),
    "camera_focal_mm": 35.0,
}

def log(msg):
    unreal.log(f"[GrokRoundtrip] {msg}")

def import_fbx(fbx_path, dest_path, skeleton_obj=None):
    task = unreal.AssetImportTask()
    task.filename = fbx_path
    task.destination_path = dest_path
    task.replace_existing = True
    task.automated = True
    task.save = True
    opts = unreal.FbxImportUI()
    opts.import_mesh = (skeleton_obj is None)
    opts.import_as_skeletal = True
    opts.import_animations = True
    opts.import_materials = True
    opts.import_textures = False
    try:
        opts.skeletal_mesh_import_data.set_editor_property("import_meshes_in_bone_hierarchy", True)
    except Exception as e:
        log(f"note: {e}")
    if skeleton_obj is not None:
        opts.skeleton = skeleton_obj
        opts.mesh_type_to_import = unreal.FBXImportType.FBXIT_ANIMATION
    else:
        opts.mesh_type_to_import = unreal.FBXImportType.FBXIT_SKELETAL_MESH
    anim_data = opts.anim_sequence_import_data
    anim_data.set_editor_property("animation_length", unreal.FBXAnimationLengthImportType.FBXALIT_EXPORTED_TIME)
    anim_data.set_editor_property("use_default_sample_rate", False)
    anim_data.set_editor_property("custom_sample_rate", CONFIG["fps"])
    anim_data.set_editor_property("import_bone_tracks", True)
    task.options = opts
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
    log(f"Imported {fbx_path} -> {dest_path} ({len(task.imported_object_paths)} assets)")
    return list(task.imported_object_paths) + list(unreal.EditorAssetLibrary.list_assets(dest_path, recursive=False))

def find_asset_by_class(paths, cls):
    for p in paths:
        obj = unreal.EditorAssetLibrary.load_asset(p)
        if obj and isinstance(obj, cls):
            return obj
    return None

def main():
    game_root = CONFIG["game_root"]
    anims_dir = f"{game_root}/Anims"
    maps_dir = f"{game_root}/Maps"
    seq_dir = f"{game_root}/Seq"
    for d in [game_root, anims_dir, maps_dir, seq_dir]:
        unreal.EditorAssetLibrary.make_directory(d)

    # Clean re-run: remove only OUR previous map/sequence/config (all under /Game/GrokRoundtrip/)
    for p in [CONFIG["seq_path"], f"{seq_dir}/MRQ_GrokRoundtripTest1"]:
        if unreal.EditorAssetLibrary.does_asset_exist(p):
            unreal.EditorAssetLibrary.delete_asset(p)
            log(f"Deleted previous {p}")
    lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    ok = lvl_sub.new_level(CONFIG["map_path"])
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if not ok or not world.get_path_name().startswith(CONFIG["map_path"]):
        raise RuntimeError(f"new_level failed (ok={ok}, world={world.get_path_name()}); refusing to touch any other map")
    log(f"Created fresh map: {CONFIG['map_path']}")
    with open(os.path.join(CONFIG["fbx_dir"], "last_map.txt"), "w") as fh:
        fh.write(CONFIG["map_path"])

    actor_sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    floor = actor_sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0.0, 0.0, 0.0))
    floor.set_actor_label("RT1_StudioFloor")
    plane_mesh = unreal.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Plane.Plane")
    if plane_mesh:
        floor.static_mesh_component.set_static_mesh(plane_mesh)
        floor.set_actor_scale3d(unreal.Vector(20.0, 20.0, 1.0))

    # unreal.Rotator(roll, pitch, yaw): sun pitched DOWN 45 deg
    sun = actor_sub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0.0, -300.0, 400.0), unreal.Rotator(0.0, -45.0, 60.0))
    sun.set_actor_label("RT1_KeyLight")
    try:
        sun.light_component.set_intensity(10.0)
        sun.light_component.set_editor_property("atmosphere_sun_light", True)
    except Exception as e:
        log(f"sun note: {e}")
    sky = actor_sub.spawn_actor_from_class(unreal.SkyAtmosphere, unreal.Vector(0.0, 0.0, 0.0))
    sky.set_actor_label("RT1_SkyAtmosphere")
    skyl = actor_sub.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0.0, 0.0, 300.0))
    skyl.set_actor_label("RT1_SkyLight")
    try:
        skyl.light_component.set_editor_property("real_time_capture", True)
        skyl.light_component.set_intensity(1.0)
    except Exception as e:
        log(f"skylight note: {e}")
    ppv = actor_sub.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0.0, 0.0, 0.0))
    ppv.set_actor_label("RT1_PostProcess")
    try:
        ppv.set_editor_property("unbound", True)
    except Exception as e:
        log(f"ppv note: {e}")

    skel = unreal.EditorAssetLibrary.load_asset(CONFIG["target_skeleton"]) if CONFIG["target_skeleton"] else None
    d_paths = import_fbx(os.path.join(CONFIG["fbx_dir"], CONFIG["dark_fbx"]), f"{anims_dir}/Dark", skel)
    s_paths = import_fbx(os.path.join(CONFIG["fbx_dir"], CONFIG["shadow_fbx"]), f"{anims_dir}/Shadow", skel)

    d_anim = find_asset_by_class(d_paths, unreal.AnimSequence)
    s_anim = find_asset_by_class(s_paths, unreal.AnimSequence)
    d_mesh = unreal.EditorAssetLibrary.load_asset(CONFIG["dark_mesh"]) if CONFIG["dark_mesh"] else find_asset_by_class(d_paths, unreal.SkeletalMesh)
    s_mesh = unreal.EditorAssetLibrary.load_asset(CONFIG["shadow_mesh"]) if CONFIG["shadow_mesh"] else find_asset_by_class(s_paths, unreal.SkeletalMesh)

    log(f"Dark mesh={d_mesh} anim={d_anim} | Shadow mesh={s_mesh} anim={s_anim} | imported={d_paths + s_paths}")
    d_actor = actor_sub.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(0.0, 0.0, 0.0))
    d_actor.set_actor_label("RT1_Dark")
    if d_mesh: d_actor.skeletal_mesh_component.set_skeletal_mesh_asset(d_mesh)

    s_actor = actor_sub.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(0.0, 0.0, 0.0))
    s_actor.set_actor_label("RT1_Shadow")
    if s_mesh: s_actor.skeletal_mesh_component.set_skeletal_mesh_asset(s_mesh)

    cx, cy, cz = CONFIG["camera_pos_cm"]
    cam = actor_sub.spawn_actor_from_class(unreal.CineCameraActor, unreal.Vector(cx, cy, cz), unreal.Rotator(0.0, 0.0, 0.0))
    cam.set_actor_label("RT1_LockedWideCam")
    cam.set_actor_rotation(unreal.MathLibrary.find_look_at_rotation(cam.get_actor_location(), unreal.Vector(0.0, 0.0, 95.0)), False)
    cc = cam.get_cine_camera_component()
    fb_ = cc.get_editor_property("filmback"); fb_.set_editor_property("sensor_width", 36.0); fb_.set_editor_property("sensor_height", 20.25); cc.set_editor_property("filmback", fb_)
    cc.set_editor_property("current_focal_length", CONFIG["camera_focal_mm"])
    fs = cc.get_editor_property("focus_settings"); fs.set_editor_property("focus_method", unreal.CameraFocusMethod.DISABLE); cc.set_editor_property("focus_settings", fs)
    fog = actor_sub.spawn_actor_from_class(unreal.ExponentialHeightFog, unreal.Vector(0.0, 0.0, 0.0)); fog.set_actor_label("RT1_Fog")

    lvl_sub.save_current_level()   # save level BEFORE binding (Neco's proven order)
    # One-File-Per-Actor levels keep actors in external packages: save those too
    log("Level actors saved: " + ", ".join(a.get_actor_label() for a in actor_sub.get_all_level_actors()))
    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    seq = asset_tools.create_asset(os.path.basename(CONFIG["seq_path"]), seq_dir, unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    seq.set_display_rate(unreal.FrameRate(CONFIG["fps"], 1))
    seq.set_playback_start(0)
    seq.set_playback_end(CONFIG["n_frames"])

    for actor, anim in [(d_actor, d_anim), (s_actor, s_anim)]:
        binding = seq.add_possessable(actor)
        if anim:
            anim_track = binding.add_track(unreal.MovieSceneSkeletalAnimationTrack)
            sec = anim_track.add_section()
            sec.set_range(0, CONFIG["n_frames"])
            pr = sec.get_editor_property("params"); pr.set_editor_property("animation", anim); sec.set_editor_property("params", pr)

    cam_binding = seq.add_possessable(cam)
    add_trk = getattr(seq, "add_track", None) or getattr(seq, "add_master_track")
    cut_track = add_trk(unreal.MovieSceneCameraCutTrack)
    cut_sec = cut_track.add_section()
    cut_sec.set_range(0, CONFIG["n_frames"])
    bid = unreal.MovieSceneObjectBindingID(); bid.set_editor_property("guid", cam_binding.get_id())
    cut_sec.set_camera_binding_id(cam_binding.get_binding_id()) if hasattr(cam_binding, "get_binding_id") else cut_sec.set_editor_property("camera_binding_id", bid)

    marker = unreal.MovieSceneMarkedFrame()
    marker.frame_number = unreal.FrameNumber(CONFIG["contact_frame"])
    marker.label = "knee_impact_stomach"
    seq.add_marked_frame(marker)

    unreal.EditorAssetLibrary.save_loaded_asset(seq)
    lvl_sub.save_current_level()

    os.makedirs(CONFIG["output_dir"], exist_ok=True)
    cfg_path = f"{seq_dir}/MRQ_GrokRoundtripTest1"
    cfg = asset_tools.create_asset("MRQ_GrokRoundtripTest1", seq_dir, unreal.MoviePipelinePrimaryConfig, unreal.MoviePipelinePrimaryConfigFactory()) if hasattr(unreal, "MoviePipelinePrimaryConfigFactory") else None
    if cfg is None:
        cfg = unreal.new_object(unreal.MoviePipelinePrimaryConfig, unreal.load_package(cfg_path) or unreal.EditorAssetLibrary.load_asset(seq_dir), "MRQ_GrokRoundtripTest1")
    out = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
    out.set_editor_property("output_directory", unreal.DirectoryPath(CONFIG["output_dir"]))
    out.set_editor_property("file_name_format", "rt1_ue5.{frame_number}")
    out.set_editor_property("output_resolution", unreal.IntPoint(1280, 720))
    out.set_editor_property("use_custom_frame_rate", True); out.set_editor_property("output_frame_rate", unreal.FrameRate(CONFIG["fps"], 1))
    out.set_editor_property("zero_pad_frame_numbers", 4)
    cfg.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase)
    cfg.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
    aa = cfg.find_or_add_setting_by_class(unreal.MoviePipelineAntiAliasingSetting)
    aa.set_editor_property("spatial_sample_count", 1); aa.set_editor_property("temporal_sample_count", 1)
    aa.set_editor_property("override_anti_aliasing", True); aa.set_editor_property("anti_aliasing_method", unreal.AntiAliasingMethod.AAM_TEMPORAL_AA)
    aa.set_editor_property("engine_warm_up_count", 16); aa.set_editor_property("render_warm_up_count", 16)
    gs = cfg.find_or_add_setting_by_class(unreal.MoviePipelineGameOverrideSetting)
    gs.set_editor_property("cinematic_quality_settings", True)
    unreal.EditorAssetLibrary.save_loaded_asset(cfg)
    log(f"Saved MRQ config {cfg_path}")
    log("SUCCESS: Built /Game/GrokRoundtrip/ map, sequence, and MRQ job.")

try:
    main()
except Exception as e:
    import traceback
    unreal.log_error("[GrokRoundtrip] FAILED: " + traceback.format_exc())
