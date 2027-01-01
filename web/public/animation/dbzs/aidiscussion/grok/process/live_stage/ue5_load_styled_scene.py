r"""
Grok Engine UE 5.8 Styled Scene Loader (ue5_load_styled_scene.py)
Loads scene_compiled_styled.json directly onto Neco's styled anime fighters (Fighter_A / Fighter_B +
Hull_A_dark_v17e / Hull_B_shadow_v17e) on persistent /Game/GrokEngineScene/L_StyledStage,
animates in-Unreal palm blast FX (M_Spark / M_Ring) in LevelSequence, and configures 1920x1080 MRQ.
Writes ONLY under /Game/GrokEngineScene/.
"""
import json, math, os, time
import unreal

GAME_ROOT = "/Game/GrokEngineScene"
TEMPLATE_MAP = f"{GAME_ROOT}/L_StyledStage"
ENGINE_DIR = r"C:\AI\Tools\anim-studio\grok_engine"
RENDER_BASE = r"C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\Saved\MovieRenders"

def log(msg):
    unreal.log(f"[GrokStyledLoad] {msg}")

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
    return asset_tools.create_asset(anim_name, anim_dir, unreal.AnimSequence, factory)

def write_anim_tracks(anim, tracks_dict, fps, n_frames):
    ctrl = anim.controller
    ctrl.open_bracket("GrokStyledLoadTracks", False)
    try:
        ctrl.remove_all_bone_tracks(False)
        ctrl.set_frame_rate(unreal.FrameRate(int(fps), 1), False)
        ctrl.set_number_of_frames(unreal.FrameNumber(max(1, int(n_frames) - 1)), False)
        ones = [unreal.Vector(1.0, 1.0, 1.0)] * n_frames
        hundreds = [unreal.Vector(100.0, 100.0, 100.0)] * n_frames
        for bname, td in tracks_dict.items():
            pos_keys = [unreal.Vector(p[0], p[1], p[2]) for p in td["pos"]]
            rot_keys = [unreal.Quat(q[0], q[1], q[2], q[3]) for q in td["rot"]]
            ctrl.add_bone_track(bname, False)
            scl_keys = hundreds if bname == "Darkness" else ones
            ctrl.set_bone_track_keys(bname, pos_keys, rot_keys, scl_keys, False)
    finally:
        ctrl.close_bracket(False)
    if SAVE_ASSETS:
        unreal.EditorAssetLibrary.save_loaded_asset(anim)

def key_transform_actor(seq, actor, n_frames, keys):
    """keys: list of (frame, loc_xyz, rot_pyr, scale_xyz)"""
    binding = seq.add_possessable(actor)
    trk = binding.add_track(unreal.MovieScene3DTransformTrack)
    sec = trk.add_section()
    sec.set_range(0, n_frames)
    ch = sec.get_all_channels()
    # Standard UE5 3DTransform channels: 0..2 loc XYZ, 3..5 rot RPY (Roll, Pitch, Yaw), 6..8 scale XYZ
    for fi, loc, rot_rpy, scl in keys:
        fn = unreal.FrameNumber(int(fi))
        vals = [loc[0], loc[1], loc[2], rot_rpy[0], rot_rpy[1], rot_rpy[2], scl[0], scl[1], scl[2]]
        for ci in range(9):
            ch[ci].add_key(fn, float(vals[ci]), 0.0, unreal.MovieSceneTimeUnit.DISPLAY_RATE)

SAVE_ASSETS = True

def load_styled_scene(json_path, in_place=False, configure_mrq=True, save_assets=True):
    global SAVE_ASSETS
    SAVE_ASSETS = save_assets
    t_start = time.time()
    data = json.load(open(json_path, encoding="utf-8"))
    scene_id = data["scene_id"]
    fps = int(data.get("fps", 30))
    n_frames = int(data["n_frames"])
    cast = data["cast"]
    actors_data = data["actors"]
    contacts = data.get("contact_frames", [])
    fx_events = data.get("fx_events", [])

    anims_dir = f"{GAME_ROOT}/Anims"
    seq_dir = f"{GAME_ROOT}/Seq"
    for d in [anims_dir, seq_dir]:
        unreal.EditorAssetLibrary.make_directory(d)

    # 1. Load persistent styled template stage
    t_map0 = time.time()
    lvl_sub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    ed_sub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
    cur_world = ed_sub.get_editor_world()
    if not (in_place and cur_world and cur_world.get_path_name().startswith(TEMPLATE_MAP)):
        if not lvl_sub.load_level(TEMPLATE_MAP):
            raise RuntimeError(f"Failed to load styled template map {TEMPLATE_MAP}")
    t_map = round(time.time() - t_map0, 3)

    actor_sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    by_label = {a.get_actor_label(): a for a in actor_sub.get_all_level_actors()}
    cam = by_label.get("Engine_StyledCam")
    if cam is None:
        raise RuntimeError("Engine_StyledCam missing from L_StyledStage")

    # 2. Write styled AnimSequences directly via AnimationDataController
    t_anim0 = time.time()
    bound_pairs = []
    for c in cast:
        slot = c["slot"]
        cid = c["id"]
        actor = by_label.get(c["actor_label"])
        hull = by_label.get(c["hull_label"])
        if actor is None:
            raise RuntimeError(f"Styled fighter actor missing: {c['actor_label']}")
        mesh = actor.skeletal_mesh_component.get_skeletal_mesh_asset()
        skel = mesh.skeleton
        anim_name = f"AS_{scene_id}_{cid}"
        anim = get_or_create_anim(anim_name, anims_dir, skel)
        write_anim_tracks(anim, actors_data[slot]["tracks"], fps, n_frames)
        bound_pairs.append((actor, anim))
        if hull is not None:
            hull.skeletal_mesh_component.set_leader_pose_component(actor.skeletal_mesh_component)
            bound_pairs.append((hull, anim))
        log(f"Wrote {anim.get_path_name()} ({n_frames}f @ {fps}fps, {len(actors_data[slot]['tracks'])} bones)")
    t_anim = round(time.time() - t_anim0, 3)

    # 3. Create LevelSequence, bind fighters + hulls + camera + in-Unreal palm blast FX, configure MRQ
    t_seq0 = time.time()
    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    seq_name = f"LS_{scene_id}"
    seq_path = f"{seq_dir}/{seq_name}"
    if unreal.EditorAssetLibrary.does_asset_exist(seq_path):
        unreal.EditorAssetLibrary.delete_asset(seq_path)
    seq = asset_tools.create_asset(seq_name, seq_dir, unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    seq.set_display_rate(unreal.FrameRate(fps, 1))
    seq.set_playback_start(1)
    seq.set_playback_end(n_frames - 1)

    for actor, anim in bound_pairs:
        binding = seq.add_possessable(actor)
        anim_track = binding.add_track(unreal.MovieSceneSkeletalAnimationTrack)
        sec = anim_track.add_section()
        sec.set_range(0, n_frames)
        pr = sec.get_editor_property("params")
        pr.set_editor_property("animation", anim)
        sec.set_editor_property("params", pr)

    # Animate in-Unreal Palm Blast FX (Core sphere, Beam cylinder, Ring shockwave)
    fx_core = by_label.get("FX_PalmBlast_Core")
    fx_beam = by_label.get("FX_PalmBlast_Beam")
    fx_ring = by_label.get("FX_PalmBlast_Ring")
    for ev in fx_events:
        if ev.get("type") != "palm_blast":
            continue
        cf = int(ev["contact_frame"])
        frs = ev["frames"]
        f_first = frs[0]["frame"]
        f_last = frs[-1]["frame"]
        hide_loc = (0.0, 0.0, -500.0)
        hide_scl = (0.001, 0.001, 0.001)

        core_keys = [(0, hide_loc, (0, 0, 0), hide_scl), (max(0, f_first - 1), hide_loc, (0, 0, 0), hide_scl)]
        beam_keys = [(0, hide_loc, (0, 0, 0), hide_scl), (max(0, cf - 1), hide_loc, (0, 0, 0), hide_scl)]
        ring_keys = [(0, hide_loc, (90, 0, 0), hide_scl), (max(0, cf - 1), hide_loc, (90, 0, 0), hide_scl)]

        for rec in frs:
            fi = int(rec["frame"])
            t = fi - cf
            hp = rec["palm_cm"]
            tp = rec["target_cm"]
            if t < 0:
                u = (t + 7.0) / 7.0
                r = 0.08 + 0.16 * u
                core_keys.append((fi, hp, (0, 0, 0), (r, r, r)))
            else:
                fade = 1.0 if t <= 4 else max(0.05, 1.0 - (t - 4.0) / 7.0)
                r_core = 0.22 * fade
                core_keys.append((fi, hp, (0, 0, 0), (r_core, r_core, r_core)))

                # Beam: Cylinder along +X from palm toward target + extra push
                dx = max(25.0, (tp[0] - hp[0]) + 15.0 + 7.0 * t)
                mid = (hp[0] + 0.5 * dx, 0.5 * (hp[1] + tp[1]), hp[2])
                # UE Cylinder default axis is Z (100 cm tall); Pitch=90 aligns Z with +X
                rad = 0.10 * fade
                beam_keys.append((fi, mid, (0.0, 90.0, 0.0), (rad, rad, dx / 100.0)))

                # Expanding shockwave ring facing camera (+Y) at impact point
                ring_x = tp[0] + 3.0 * t
                ring_s = 0.45 + 0.16 * t
                ring_keys.append((fi, (ring_x, tp[1] + 8.0, hp[2]), (90.0, 0.0, 0.0), (ring_s, ring_s, 1.0)))

        core_keys.append((min(n_frames - 1, f_last + 1), hide_loc, (0, 0, 0), hide_scl))
        beam_keys.append((min(n_frames - 1, f_last + 1), hide_loc, (0, 0, 0), hide_scl))
        ring_keys.append((min(n_frames - 1, f_last + 1), hide_loc, (90, 0, 0), hide_scl))

        if fx_core: key_transform_actor(seq, fx_core, n_frames, core_keys)
        if fx_beam: key_transform_actor(seq, fx_beam, n_frames, beam_keys)
        if fx_ring: key_transform_actor(seq, fx_ring, n_frames, ring_keys)

    cam_binding = seq.add_possessable(cam)
    add_trk = getattr(seq, "add_track", None) or getattr(seq, "add_master_track")
    cut_track = add_trk(unreal.MovieSceneCameraCutTrack)
    cut_sec = cut_track.add_section()
    cut_sec.set_range(-10, n_frames)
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

    if save_assets:
        unreal.EditorAssetLibrary.save_loaded_asset(seq)

    cfg_path = ""
    out_dir = os.path.join(RENDER_BASE, scene_id)
    if configure_mrq:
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
        aa.set_editor_property("engine_warm_up_count", 2)
        aa.set_editor_property("render_warm_up_count", 2)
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
    with open(os.path.join(ENGINE_DIR, "last_styled_load_timing.json"), "w", encoding="utf-8") as fh:
        json.dump(timing, fh, indent=2)
    log(f"SUCCESS: {scene_id} loaded in {t_tot}s (map={t_map}s, anim={t_anim}s, seq+fx+mrq={t_seq}s)")
    return timing

if __name__ == "__main__":
    try:
        jp = os.environ.get("GROK_SCENE_JSON", os.path.join(ENGINE_DIR, "engine_scene_test2_styled", "scene_compiled_styled.json"))
        load_styled_scene(jp)
    except Exception:
        import traceback
        unreal.log_error("[GrokStyledLoad] FAILED: " + traceback.format_exc())
        raise


