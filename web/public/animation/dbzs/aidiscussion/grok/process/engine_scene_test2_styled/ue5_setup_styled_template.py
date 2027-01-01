r"""
ONE-TIME SETUP: Build persistent /Game/GrokEngineScene/L_StyledStage from Neco's latest
styled ChoreoStage (CanyonDBZ + A_dark_v17e + B_shadow_v17e + Hull outlines + PP_Canyon),
create reusable in-Unreal palm blast FX MaterialInstances (from M_Ring / M_Spark),
and export styled_skeleton_info.json for direct bone track writing.
Writes ONLY under /Game/GrokEngineScene/.
"""
import json, os, time
import unreal

GAME_ROOT = "/Game/GrokEngineScene"
SRC_MAP = "/Game/ChoreoLive/Maps/ChoreoStage"
DST_MAP = f"{GAME_ROOT}/L_StyledStage"
ENGINE_DIR = r"C:\AI\Tools\anim-studio\grok_engine"

def log(msg):
    unreal.log(f"[GrokStyledSetup] {msg}")

def make_mi(name, parent_path, color_rgba, opacity=1.0, thick=None):
    mat_dir = f"{GAME_ROOT}/Materials"
    unreal.EditorAssetLibrary.make_directory(mat_dir)
    mi_path = f"{mat_dir}/{name}"
    if unreal.EditorAssetLibrary.does_asset_exist(mi_path):
        unreal.EditorAssetLibrary.delete_asset(mi_path)
    parent = unreal.EditorAssetLibrary.load_asset(parent_path)
    if parent is None:
        raise RuntimeError(f"Parent material not found: {parent_path}")
    factory = unreal.MaterialInstanceConstantFactoryNew()
    at = unreal.AssetToolsHelpers.get_asset_tools()
    mi = at.create_asset(name, mat_dir, unreal.MaterialInstanceConstant, factory)
    unreal.MaterialEditingLibrary.set_material_instance_parent(mi, parent)
    unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
        mi, "Color", unreal.LinearColor(color_rgba[0], color_rgba[1], color_rgba[2], color_rgba[3])
    )
    unreal.MaterialEditingLibrary.set_material_instance_scalar_parameter_value(mi, "Opacity", float(opacity))
    if thick is not None:
        unreal.MaterialEditingLibrary.set_material_instance_scalar_parameter_value(mi, "Thick", float(thick))
    unreal.EditorAssetLibrary.save_loaded_asset(mi)
    return mi

def extract_skel_info(actor):
    comp = actor.skeletal_mesh_component
    mesh = comp.get_skeletal_mesh_asset()
    skel = mesh.skeleton
    n = comp.get_num_bones()
    bones = []
    for i in range(n):
        bn = str(comp.get_bone_name(i))
        pn = str(comp.get_parent_bone(bn))
        tf = comp.get_socket_transform(bn, unreal.RelativeTransformSpace.RTS_COMPONENT)
        p = tf.translation
        q = tf.rotation
        bones.append({
            "index": i,
            "name": bn,
            "parent": pn,
            "cs_pos_cm": [round(p.x, 3), round(p.y, 3), round(p.z, 3)],
            "cs_quat_xyzw": [round(q.x, 5), round(q.y, 5), round(q.z, 5), round(q.w, 5)],
        })
    bnds = mesh.get_bounds()
    min_z = round(bnds.origin.z - bnds.box_extent.z, 3)
    max_z = round(bnds.origin.z + bnds.box_extent.z, 3)
    return {
        "mesh": mesh.get_path_name(),
        "skeleton": skel.get_path_name(),
        "num_bones": n,
        "bounds_min_z_cm": min_z,
        "bounds_max_z_cm": max_z,
        "bones": bones,
    }

def main():
    t0 = time.time()
    unreal.EditorAssetLibrary.make_directory(GAME_ROOT)

    # 1. Load source ChoreoStage cleanly in memory (never save back to SRC_MAP)
    t_load0 = time.time()
    lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    ed_sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
    if not lvl_sub.load_level(SRC_MAP):
        raise RuntimeError(f"Failed to load {SRC_MAP}")
    t_load = round(time.time() - t_load0, 3)

    # 2. Configure actors, camera, and in-Unreal FX
    t_cfg0 = time.time()
    actor_sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    all_actors = actor_sub.get_all_level_actors()
    by_label = {a.get_actor_label(): a for a in all_actors}

    removed = []
    for a in list(all_actors):
        if a.get_class().get_name() == "FightEventDriver":
            removed.append(a.get_actor_label())
            actor_sub.destroy_actor(a)

    fa = by_label.get("Fighter_A")
    fb = by_label.get("Fighter_B")
    ha = by_label.get("Hull_A_dark_v17e")
    hb = by_label.get("Hull_B_shadow_v17e")
    if not (fa and fb):
        raise RuntimeError("Fighter_A or Fighter_B missing in ChoreoStage")
    for a in (fa, fb, ha, hb):
        if a:
            a.set_actor_location(unreal.Vector(0.0, 0.0, 0.0), False, False)
            a.set_actor_rotation(unreal.Rotator(0.0, 0.0, 0.0), False)
    if ha:
        ha.skeletal_mesh_component.set_leader_pose_component(fa.skeletal_mesh_component)
    if hb:
        hb.skeletal_mesh_component.set_leader_pose_component(fb.skeletal_mesh_component)

    # Locked wide side-on camera facing -Y (toward CanyonDBZ walls, mesas, sky & clouds)
    cam = by_label.get("Engine_StyledCam")
    if cam is None:
        cam = actor_sub.spawn_actor_from_class(unreal.CineCameraActor, unreal.Vector(0.0, 480.0, 112.0), unreal.Rotator(0.0, 0.0, 0.0))
        cam.set_actor_label("Engine_StyledCam")
    cam.set_actor_location(unreal.Vector(0.0, 480.0, 112.0), False, False)
    cam.set_actor_rotation(unreal.MathLibrary.find_look_at_rotation(unreal.Vector(0.0, 480.0, 112.0), unreal.Vector(0.0, 0.0, 92.0)), False)
    cc = cam.get_cine_camera_component()
    fb_set = cc.get_editor_property("filmback")
    fb_set.set_editor_property("sensor_width", 36.0)
    fb_set.set_editor_property("sensor_height", 20.25)
    cc.set_editor_property("filmback", fb_set)
    cc.set_editor_property("current_focal_length", 35.0)
    fs = cc.get_editor_property("focus_settings")
    fs.set_editor_property("focus_method", unreal.CameraFocusMethod.DISABLE)
    cc.set_editor_property("focus_settings", fs)

    # Create in-Unreal palm blast FX MaterialInstances from Neco's M_Spark & M_Ring
    mi_core = make_mi("MI_PalmBlast_Core", "/Game/ChoreoLive/FX/M_Spark", (0.75, 0.95, 1.0, 1.0), opacity=1.0)
    mi_beam = make_mi("MI_PalmBlast_Beam", "/Game/ChoreoLive/FX/M_Spark", (0.15, 0.68, 1.0, 1.0), opacity=1.0)
    mi_ring = make_mi("MI_PalmBlast_Ring", "/Game/ChoreoLive/FX/M_Ring", (0.25, 0.85, 1.0, 1.0), opacity=1.0, thick=0.14)

    sphere = unreal.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Sphere.Sphere")
    cyl = unreal.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Cylinder.Cylinder")
    plane = unreal.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Plane.Plane")

    def spawn_fx(label, mesh, mi):
        old = by_label.get(label)
        if old:
            actor_sub.destroy_actor(old)
        a = actor_sub.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0.0, 0.0, -500.0))
        a.set_actor_label(label)
        a.set_actor_scale3d(unreal.Vector(0.001, 0.001, 0.001))
        c = a.static_mesh_component
        c.set_static_mesh(mesh)
        c.set_material(0, mi)
        c.set_cast_shadow(False)
        c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        return a

    spawn_fx("FX_PalmBlast_Core", sphere, mi_core)
    spawn_fx("FX_PalmBlast_Beam", cyl, mi_beam)
    spawn_fx("FX_PalmBlast_Ring", plane, mi_ring)

    # Save directly as /Game/GrokEngineScene/L_StyledStage
    world = ed_sub.get_editor_world()
    ok_save = unreal.EditorLoadingAndSavingUtils.save_map(world, DST_MAP)
    if not ok_save:
        raise RuntimeError(f"Failed to save map to {DST_MAP}")
    t_cfg = round(time.time() - t_cfg0, 3)

    # 3. Extract styled skeleton reference info (one-time)
    t_sk0 = time.time()
    skel_info = {
        "dark_v17e": extract_skel_info(fa),
        "shadow_v17e": extract_skel_info(fb),
    }
    os.makedirs(ENGINE_DIR, exist_ok=True)
    with open(os.path.join(ENGINE_DIR, "styled_skeleton_info.json"), "w", encoding="utf-8") as fh:
        json.dump(skel_info, fh, indent=2)
    t_sk = round(time.time() - t_sk0, 3)

    t_tot = round(time.time() - t0, 3)
    timing = {
        "stage_map": DST_MAP,
        "source_map": SRC_MAP,
        "removed_drivers": removed,
        "load_source_map_s": t_load,
        "configure_and_save_stage_s": t_cfg,
        "extract_skeleton_info_s": t_sk,
        "total_in_process_s": t_tot,
        "dark_bounds_z": [skel_info["dark_v17e"]["bounds_min_z_cm"], skel_info["dark_v17e"]["bounds_max_z_cm"]],
        "shadow_bounds_z": [skel_info["shadow_v17e"]["bounds_min_z_cm"], skel_info["shadow_v17e"]["bounds_max_z_cm"]],
    }
    with open(os.path.join(ENGINE_DIR, "styled_setup_timing.json"), "w", encoding="utf-8") as fh:
        json.dump(timing, fh, indent=2)
    log(f"SUCCESS: {json.dumps(timing)}")

if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        unreal.log_error("[GrokStyledSetup] FAILED: " + traceback.format_exc())
        raise

