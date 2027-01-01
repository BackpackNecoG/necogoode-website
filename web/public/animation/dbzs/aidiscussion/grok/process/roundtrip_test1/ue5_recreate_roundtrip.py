"""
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
    "map_path": "/Game/GrokRoundtrip/Maps/L_GrokRoundtripTest1",
    "seq_path": "/Game/GrokRoundtrip/Seq/LS_GrokRoundtripTest1",
    "output_dir": r"C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\Saved\MovieRenders\GrokRoundtripTest1",
    "target_skeleton": "/Game/Characters/Mannequins/Meshes/SK_Mannequin.SK_Mannequin",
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
    return list(task.imported_object_paths)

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

    lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    lvl_sub.new_level(CONFIG["map_path"])
    log(f"Created fresh map: {CONFIG['map_path']}")

    actor_sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    floor = actor_sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0.0, 0.0, 0.0))
    floor.set_actor_label("RT1_StudioFloor")
    plane_mesh = unreal.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Plane.Plane")
    if plane_mesh:
        floor.static_mesh_component.set_static_mesh(plane_mesh)
        floor.set_actor_scale3d(unreal.Vector(20.0, 20.0, 1.0))

    sun = actor_sub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0.0, -300.0, 400.0), unreal.Rotator(-45.0, 60.0, 0.0))
    sun.set_actor_label("RT1_KeyLight")

    skel = unreal.EditorAssetLibrary.load_asset(CONFIG["target_skeleton"]) if CONFIG["target_skeleton"] else None
    d_paths = import_fbx(os.path.join(CONFIG["fbx_dir"], CONFIG["dark_fbx"]), f"{anims_dir}/Dark", skel)
    s_paths = import_fbx(os.path.join(CONFIG["fbx_dir"], CONFIG["shadow_fbx"]), f"{anims_dir}/Shadow", skel)

    d_anim = find_asset_by_class(d_paths, unreal.AnimSequence)
    s_anim = find_asset_by_class(s_paths, unreal.AnimSequence)
    d_mesh = unreal.EditorAssetLibrary.load_asset(CONFIG["dark_mesh"]) if CONFIG["dark_mesh"] else find_asset_by_class(d_paths, unreal.SkeletalMesh)
    s_mesh = unreal.EditorAssetLibrary.load_asset(CONFIG["shadow_mesh"]) if CONFIG["shadow_mesh"] else find_asset_by_class(s_paths, unreal.SkeletalMesh)

    d_actor = actor_sub.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(0.0, 0.0, 0.0))
    d_actor.set_actor_label("RT1_Dark")
    if d_mesh: d_actor.skeletal_mesh_component.set_skeletal_mesh_asset(d_mesh)

    s_actor = actor_sub.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(0.0, 0.0, 0.0))
    s_actor.set_actor_label("RT1_Shadow")
    if s_mesh: s_actor.skeletal_mesh_component.set_skeletal_mesh_asset(s_mesh)

    cx, cy, cz = CONFIG["camera_pos_cm"]
    cr, cp, cyaw = CONFIG["camera_rot_deg"]
    cam = actor_sub.spawn_actor_from_class(unreal.CineCameraActor, unreal.Vector(cx, cy, cz), unreal.Rotator(cr, cp, cyaw))
    cam.set_actor_label("RT1_LockedWideCam")
    cam.get_cine_camera_component().current_focal_length = CONFIG["camera_focal_mm"]
    cam.get_cine_camera_component().focus_settings.manual_focus_distance = abs(cy)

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
            sec.params.animation = anim

    cam_binding = seq.add_possessable(cam)
    cut_track = seq.add_master_track(unreal.MovieSceneCameraCutTrack)
    cut_sec = cut_track.add_section()
    cut_sec.set_range(0, CONFIG["n_frames"])
    cut_sec.set_camera_binding_id(seq.make_binding_id(cam_binding))

    marker = unreal.MovieSceneMarkedFrame()
    marker.frame_number = unreal.FrameNumber(CONFIG["contact_frame"])
    marker.label = "knee_impact_stomach"
    seq.add_marked_frame(marker)

    unreal.EditorAssetLibrary.save_asset(CONFIG["seq_path"])
    lvl_sub.save_current_level()

    os.makedirs(CONFIG["output_dir"], exist_ok=True)
    mrq = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem)
    q = mrq.get_queue()
    q.delete_all_jobs()
    job = q.allocate_new_job(unreal.MoviePipelineExecutorJob)
    job.job_name = "GrokRoundtripTest1"
    job.map = unreal.SoftObjectPath(CONFIG["map_path"])
    job.sequence = unreal.SoftObjectPath(CONFIG["seq_path"])
    cfg = job.get_configuration()
    cfg.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase)
    cfg.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
    out_set = cfg.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
    out_set.output_directory = unreal.DirectoryPath(CONFIG["output_dir"])
    out_set.output_resolution = unreal.IntPoint(1280, 720)
    out_set.use_custom_frame_rate = True
    out_set.output_frame_rate = unreal.FrameRate(CONFIG["fps"], 1)
    out_set.file_name_format = "rt1_ue5_{frame_number}"
    log("SUCCESS: Built /Game/GrokRoundtrip/ map, sequence, and MRQ job.")

if __name__ == "__main__":
    main()
