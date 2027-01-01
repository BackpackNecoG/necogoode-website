r"""
One-time setup for the persistent Grok Engine Stage template in UE 5.8.
Writes ONLY under /Game/GrokEngineScene/.
Imports SKM_Quinn_Simple and SKM_Manny_Simple, creates tinted skin MaterialInstances
(dark_v1, shadow_v1), and builds /Game/GrokEngineScene/Maps/L_EngineStage.
"""
import os, time
import unreal

t0 = time.time()
GAME_ROOT = "/Game/GrokEngineScene"
QUINN_FBX = r"C:\AI\Models\ue5_mannequins_2026-12-28\quinn\SKM_Quinn_Simple.fbx"
MANNY_FBX = r"C:\AI\Models\ue5_mannequins_2026-12-28\manny\SKM_Manny_Simple.fbx"

def log(msg):
    unreal.log(f"[GrokEngineSetup] {msg}")

def import_body_fbx(fbx_path, dest_dir):
    unreal.EditorAssetLibrary.make_directory(dest_dir)
    for p in unreal.EditorAssetLibrary.list_assets(dest_dir, recursive=False):
        obj = unreal.EditorAssetLibrary.load_asset(p)
        if obj and isinstance(obj, unreal.SkeletalMesh):
            log(f"Reusing existing SkeletalMesh {p}")
            return obj
    task = unreal.AssetImportTask()
    task.filename = fbx_path
    task.destination_path = dest_dir
    task.replace_existing = True
    task.automated = True
    task.save = True
    opts = unreal.FbxImportUI()
    opts.import_mesh = True
    opts.import_as_skeletal = True
    opts.import_animations = False
    opts.import_materials = True
    opts.import_textures = False
    opts.mesh_type_to_import = unreal.FBXImportType.FBXIT_SKELETAL_MESH
    task.options = opts
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
    paths = list(task.imported_object_paths) + list(unreal.EditorAssetLibrary.list_assets(dest_dir, recursive=False))
    for p in paths:
        obj = unreal.EditorAssetLibrary.load_asset(p)
        if obj and isinstance(obj, unreal.SkeletalMesh):
            unreal.EditorAssetLibrary.save_loaded_asset(obj)
            if obj.skeleton:
                unreal.EditorAssetLibrary.save_loaded_asset(obj.skeleton)
            log(f"Imported SkeletalMesh {obj.get_path_name()}")
            return obj
    raise RuntimeError(f"Failed to import SkeletalMesh from {fbx_path}")

def ensure_master_material(mat_dir):
    mat_path = f"{mat_dir}/M_FighterBase"
    if unreal.EditorAssetLibrary.does_asset_exist(mat_path):
        mat = unreal.EditorAssetLibrary.load_asset(mat_path)
        mat.set_editor_property("used_with_skeletal_mesh", True)
        unreal.MaterialEditingLibrary.recompile_material(mat)
        unreal.EditorAssetLibrary.save_loaded_asset(mat)
        return mat
    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    mat = asset_tools.create_asset("M_FighterBase", mat_dir, unreal.Material, unreal.MaterialFactoryNew())
    mel = unreal.MaterialEditingLibrary
    color_param = mel.create_material_expression(mat, unreal.MaterialExpressionVectorParameter, -300, 0)
    color_param.set_editor_property("parameter_name", "BaseColor")
    color_param.set_editor_property("default_value", unreal.LinearColor(0.7, 0.7, 0.75, 1.0))
    rough_param = mel.create_material_expression(mat, unreal.MaterialExpressionScalarParameter, -300, 200)
    rough_param.set_editor_property("parameter_name", "Roughness")
    rough_param.set_editor_property("default_value", 0.55)
    mel.connect_material_property(color_param, "", unreal.MaterialProperty.MP_BASE_COLOR)
    mel.connect_material_property(rough_param, "", unreal.MaterialProperty.MP_ROUGHNESS)
    mat.set_editor_property("used_with_skeletal_mesh", True)
    mel.recompile_material(mat)
    unreal.EditorAssetLibrary.save_loaded_asset(mat)
    log(f"Created master material {mat_path}")
    return mat

def ensure_mi(mat_dir, name, parent_mat, rgba, roughness=0.55):
    mi_path = f"{mat_dir}/{name}"
    if unreal.EditorAssetLibrary.does_asset_exist(mi_path):
        mi = unreal.EditorAssetLibrary.load_asset(mi_path)
    else:
        asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
        mi = asset_tools.create_asset(name, mat_dir, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mel = unreal.MaterialEditingLibrary
    mel.set_material_instance_parent(mi, parent_mat)
    mel.set_material_instance_vector_parameter_value(mi, "BaseColor", unreal.LinearColor(*rgba))
    mel.set_material_instance_scalar_parameter_value(mi, "Roughness", roughness)
    mel.update_material_instance(mi)
    unreal.EditorAssetLibrary.save_loaded_asset(mi)
    log(f"Saved MaterialInstance {mi_path}")
    return mi

def main():
    for d in [GAME_ROOT, f"{GAME_ROOT}/Bodies", f"{GAME_ROOT}/Materials", f"{GAME_ROOT}/Maps", f"{GAME_ROOT}/Anims", f"{GAME_ROOT}/Seq"]:
        unreal.EditorAssetLibrary.make_directory(d)

    quinn = import_body_fbx(QUINN_FBX, f"{GAME_ROOT}/Bodies/Quinn")
    _manny = import_body_fbx(MANNY_FBX, f"{GAME_ROOT}/Bodies/Manny")

    mat_dir = f"{GAME_ROOT}/Materials"
    master = ensure_master_material(mat_dir)
    mi_dark = ensure_mi(mat_dir, "MI_dark_v1", master, (0.86, 0.82, 0.98, 1.0), 0.45)
    mi_shadow = ensure_mi(mat_dir, "MI_shadow_v1", master, (0.24, 0.20, 0.38, 1.0), 0.50)
    mi_floor = ensure_mi(mat_dir, "MI_floor_stage", master, (0.42, 0.43, 0.46, 1.0), 0.78)
    mi_backdrop = ensure_mi(mat_dir, "MI_backdrop_stage", master, (0.68, 0.70, 0.74, 1.0), 0.90)

    map_path = f"{GAME_ROOT}/L_EngineStage"
    lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if unreal.EditorAssetLibrary.does_asset_exist(map_path):
        unreal.EditorAssetLibrary.delete_asset(map_path)
    ok = lvl_sub.new_level(map_path)
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if not ok or not world.get_path_name().startswith(map_path):
        raise RuntimeError(f"new_level failed (ok={ok}, world={world.get_path_name()})")

    actor_sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

    floor = actor_sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0.0, 0.0, 0.0))
    floor.set_actor_label("Engine_StudioFloor")
    plane = unreal.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Plane.Plane")
    if plane:
        floor.static_mesh_component.set_static_mesh(plane)
        floor.set_actor_scale3d(unreal.Vector(25.0, 25.0, 1.0))
        floor.static_mesh_component.set_material(0, mi_floor)

    # Backdrop wall behind the fighters (-Y is away from camera)
    wall = actor_sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0.0, -450.0, 350.0), unreal.Rotator(-90.0, 0.0, 0.0))
    wall.set_actor_label("Engine_StudioBackdrop")
    if plane:
        wall.static_mesh_component.set_static_mesh(plane)
        wall.set_actor_scale3d(unreal.Vector(30.0, 15.0, 1.0))
        wall.static_mesh_component.set_material(0, mi_backdrop)

    # Key light from front-left-above (+Y, -X, +Z) so fighters are cleanly lit toward camera
    sun = actor_sub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(-200.0, 300.0, 400.0), unreal.Rotator(0.0, -38.0, -125.0))
    sun.set_actor_label("Engine_KeyLight")
    try:
        sun.light_component.set_intensity(8.0)
        sun.light_component.set_editor_property("atmosphere_sun_light", True)
    except Exception as e:
        log(f"sun note: {e}")

    sky = actor_sub.spawn_actor_from_class(unreal.SkyAtmosphere, unreal.Vector(0.0, 0.0, 0.0))
    sky.set_actor_label("Engine_SkyAtmosphere")
    skyl = actor_sub.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0.0, 0.0, 300.0))
    skyl.set_actor_label("Engine_SkyLight")
    try:
        skyl.light_component.set_editor_property("real_time_capture", True)
        skyl.light_component.set_intensity(1.3)
    except Exception as e:
        log(f"skylight note: {e}")

    ppv = actor_sub.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0.0, 0.0, 0.0))
    ppv.set_actor_label("Engine_PostProcess")
    try:
        ppv.set_editor_property("unbound", True)
    except Exception as e:
        log(f"ppv note: {e}")

    fog = actor_sub.spawn_actor_from_class(unreal.ExponentialHeightFog, unreal.Vector(0.0, 0.0, 0.0))
    fog.set_actor_label("Engine_Fog")

    # Locked wide side-on camera at +Y looking along -Y -> -X is screen left, +X is screen right
    cam = actor_sub.spawn_actor_from_class(unreal.CineCameraActor, unreal.Vector(0.0, 480.0, 112.0), unreal.Rotator(0.0, 0.0, 0.0))
    cam.set_actor_label("Engine_StageCam")
    cam.set_actor_rotation(unreal.MathLibrary.find_look_at_rotation(cam.get_actor_location(), unreal.Vector(0.0, 0.0, 92.0)), False)
    cc = cam.get_cine_camera_component()
    fb = cc.get_editor_property("filmback")
    fb.set_editor_property("sensor_width", 36.0)
    fb.set_editor_property("sensor_height", 20.25)
    cc.set_editor_property("filmback", fb)
    cc.set_editor_property("current_focal_length", 35.0)
    fs = cc.get_editor_property("focus_settings")
    fs.set_editor_property("focus_method", unreal.CameraFocusMethod.DISABLE)
    cc.set_editor_property("focus_settings", fs)

    # Pre-place template actors Actor_A (left) and Actor_B (right)
    for label, mi in [("Actor_A", mi_dark), ("Actor_B", mi_shadow)]:
        a = actor_sub.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(0.0, 0.0, 0.0))
        a.set_actor_label(label)
        comp = a.skeletal_mesh_component
        comp.set_skeletal_mesh_asset(quinn)
        for slot_i in range(comp.get_num_materials()):
            comp.set_material(slot_i, mi)

    lvl_sub.save_current_level()
    log(f"SUCCESS: Built {map_path} in {time.time()-t0:.2f}s")

try:
    main()
except Exception as e:
    import traceback
    unreal.log_error("[GrokEngineSetup] FAILED: " + traceback.format_exc())
    raise
