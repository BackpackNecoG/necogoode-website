r"""
Grok Live Fight Stage Runner for UE 5.8 Editor + Pixel Streaming 2.
Default stage is the styled CanyonDBZ stage (/Game/GrokEngineScene/L_StyledStage)
with Dark/Shadow library_showcase fighters. The old Quinn stage
(/Game/GrokEngineScene/L_EngineStage) stays available when
C:\AI\Tools\anim-studio\pixelstream\stage_mode.txt contains "engine".

Styled hot-reload: scene_compiled.json changes -> retarget_to_styled.py ->
ue5_load_styled_scene.load_styled_scene(..., in_place=True), including palm-blast FX.
Playback starts at frame 1 so the frame-0 T-pose is skipped.
"""
import hashlib, json, math, os, subprocess, sys, time
import unreal

ENGINE_DIR = r"C:\AI\Tools\anim-studio\grok_engine"
PS_DIR = r"C:\AI\Tools\anim-studio\pixelstream"
if ENGINE_DIR not in sys.path:
    sys.path.insert(0, ENGINE_DIR)

COMPILED_SCENE = os.environ.get("GROK_SCENE_JSON", os.path.join(ENGINE_DIR, "scene_compiled.json"))
STYLED_SCENE = os.path.join(ENGINE_DIR, "scene_compiled_styled.json")
WATCH_CMD = os.path.join(PS_DIR, "stage_cmd.json")
STATUS_PATH = os.path.join(PS_DIR, "stage_status.json")
MODE_PATH = os.path.join(PS_DIR, "stage_mode.txt")
RETARGET_PY = os.path.join(ENGINE_DIR, "retarget_to_styled.py")
QUINN_SKEL = os.path.join(ENGINE_DIR, "skeleton_info.json")
STYLED_SKEL = os.path.join(ENGINE_DIR, "styled_skeleton_info.json")
PYTHON_EXE = r"C:\Python314\python.exe"
START_FRAME = 1

def _read_mode():
    try:
        mode = open(MODE_PATH, encoding="utf-8").read().strip().lower()
    except Exception:
        mode = "styled"
    return "engine" if mode == "engine" else "styled"

MODE = _read_mode()
# Styled worker publishes the already-retargeted file once. Watch that file so
# the compiled write cannot trigger a second reload.
WATCH_SCENE = STYLED_SCENE if MODE == "styled" else COMPILED_SCENE

_state = {
    "boot_time": time.time(),
    "initialized": False,
    "scene_mtime": 0.0,
    "scene_hash": "",
    "reload_count": 0,
    "cmd_mtime": 0.0,
    "last_poll": 0.0,
    "handle": None,
    "playing": True,
    "camera_mode": "wide",
    "orbit_angle": 0.0,
    "base_cam_loc": None,
    "base_cam_rot": None,
    "cam_actor": None,
    "n_frames": 150,
    "fps": 30,
    "scene_id": "init",
    "last_load_s": 0.0,
    "last_retarget_s": 0.0,
    "mode": MODE,
}

def _log(msg):
    unreal.log(f"[GrokLiveStage] {msg}")

def _write_status():
    try:
        payload = {
            "scene_id": _state["scene_id"],
            "n_frames": _state["n_frames"],
            "fps": _state["fps"],
            "last_load_s": _state["last_load_s"],
            "last_retarget_s": _state["last_retarget_s"],
            "reload_count": _state.get("reload_count", 0),
            "playing": _state["playing"],
            "camera_mode": _state["camera_mode"],
            "stage_mode": _state["mode"],
            "updated_at": time.time(),
        }
        tmp = STATUS_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)
        os.replace(tmp, STATUS_PATH)
    except Exception as e:
        unreal.log_warning(f"[GrokLiveStage] status write error: {e}")

def _editor_world():
    try:
        ues = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
        return ues.get_editor_world() if ues else None
    except Exception:
        return None

def _hide_screen_messages():
    try:
        unreal.SystemLibrary.execute_console_command(_editor_world(), "DisableAllScreenMessages")
    except Exception as e:
        _log(f"DisableAllScreenMessages note: {e}")

def _all_actors():
    eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    if eas:
        return list(eas.get_all_level_actors())
    return list(unreal.EditorLevelLibrary.get_all_level_actors())

def _find_camera():
    wanted = "Engine_StyledCam" if MODE == "styled" else "Engine_StageCam"
    actors = _all_actors()
    for a in actors:
        if a.get_actor_label() == wanted:
            return a
    for a in actors:
        cls = a.get_class().get_name()
        if "CineCamera" in cls or "CameraActor" in cls:
            return a
    return None

def _set_seq_frame(lsbl, frame):
    try:
        lsbl.set_current_time(int(frame))
        return
    except Exception:
        pass
    try:
        params = unreal.MovieSceneSequencePlaybackParams()
        params.set_editor_property("frame", unreal.FrameTime(unreal.FrameNumber(int(frame))))
        lsbl.set_current_time(params)
    except Exception as e:
        _log(f"set_current_time note: {e}")

def _pilot_camera():
    _hide_screen_messages()
    try:
        eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
        if eas:
            eas.set_selected_level_actors([])
    except Exception:
        pass
    cam = _find_camera()
    if not cam:
        _log("WARNING: no CameraActor found in level")
        return
    _state["cam_actor"] = cam
    if _state["base_cam_loc"] is None:
        loc = cam.get_actor_location()
        rot = cam.get_actor_rotation()
        _state["base_cam_loc"] = (loc.x, loc.y, loc.z)
        _state["base_cam_rot"] = (rot.pitch, rot.yaw, rot.roll)
        _log(f"Base camera {cam.get_actor_label()} at {loc} rot {rot}")
    try:
        les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
        if les:
            les.pilot_level_actor(cam)
            les.editor_set_game_view(True)
    except Exception as e:
        _log(f"Pilot camera note: {e}")
    try:
        if hasattr(unreal, "LevelSequenceEditorBlueprintLibrary"):
            unreal.LevelSequenceEditorBlueprintLibrary.set_lock_camera_cut_to_viewport(True)
    except Exception:
        pass

def _apply_camera_mode(mode):
    _state["camera_mode"] = mode
    cam = _state["cam_actor"] or _find_camera()
    if not cam or _state["base_cam_loc"] is None:
        return
    bx, by, bz = _state["base_cam_loc"]
    bp, byaw, br = _state["base_cam_rot"]
    if mode == "wide":
        cam.set_actor_location(unreal.Vector(bx, by, bz), False, False)
        cam.set_actor_rotation(unreal.Rotator(pitch=bp, yaw=byaw, roll=br), False)
    elif mode == "close":
        cx, cy, cz = 0.0, 0.0, 100.0
        cam.set_actor_location(unreal.Vector(cx + (bx - cx) * 0.65, cy + (by - cy) * 0.65, cz + (bz - cz) * 0.78), False, False)
        cam.set_actor_rotation(unreal.Rotator(pitch=bp, yaw=byaw, roll=br), False)
    elif mode == "orbit":
        _state["orbit_angle"] = math.atan2(by, bx)
    _pilot_camera()
    _write_status()

def _step_orbit(dt):
    if _state["camera_mode"] != "orbit":
        return
    cam = _state["cam_actor"] or _find_camera()
    if not cam or _state["base_cam_loc"] is None:
        return
    bx, by, bz = _state["base_cam_loc"]
    radius = max(150.0, math.hypot(bx, by))
    _state["orbit_angle"] += dt * 0.22
    loc = unreal.Vector(math.cos(_state["orbit_angle"]) * radius, math.sin(_state["orbit_angle"]) * radius, bz)
    look = unreal.MathLibrary.find_look_at_rotation(loc, unreal.Vector(0.0, 0.0, 95.0))
    cam.set_actor_location(loc, False, False)
    cam.set_actor_rotation(look, False)


def _file_hash(path):
    try:
        h = hashlib.sha1()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1024 * 1024), b""):
                h.update(chunk)
        return h.hexdigest()
    except Exception:
        return ""

def _prepare_view():
    """Hide editor chrome and ask the level viewport for a 1920x1080 picture."""
    world = _editor_world()
    for cmd in (
        "DisableAllScreenMessages",
        "r.SetRes 1920x1080w",
    ):
        try:
            unreal.SystemLibrary.execute_console_command(world, cmd)
        except Exception as e:
            _log(f"console {cmd} note: {e}")
    try:
        settings_cls = unreal.load_class(None, "/Script/UnrealEd.LevelEditorViewportSettings")
        settings = unreal.get_default_object(settings_cls)
        for prop in ("show_actor_editor_context", "b_show_actor_editor_context"):
            try:
                settings.set_editor_property(prop, False)
                _log(f"Disabled viewport setting {prop}")
                break
            except Exception:
                pass
    except Exception as e:
        _log(f"Actor editor context note: {e}")
    try:
        les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
        if les and hasattr(les, "editor_set_game_view"):
            les.editor_set_game_view(True)
    except Exception as e:
        _log(f"game view note: {e}")


def _setup_rt_stream():
    """Stream Engine_StyledCam through a 1920x1080 scene capture render target."""
    try:
        world = _editor_world()
        cam = _find_camera()
        if not cam:
            _log("RT stream: no camera")
            return
        rt = unreal.RenderingLibrary.create_render_target2d(world, 1920, 1080, unreal.TextureRenderTargetFormat.RTF_RGBA8)
        _state["rt"] = rt
        cap = None
        for a in _all_actors():
            if a.get_actor_label() == "Grok_RTCapture":
                cap = a
                break
        if cap is None:
            eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
            cap = eas.spawn_actor_from_class(unreal.SceneCapture2D, cam.get_actor_location(), cam.get_actor_rotation())
            cap.set_actor_label("Grok_RTCapture")
        cap.set_actor_location(cam.get_actor_location(), False, False)
        cap.set_actor_rotation(cam.get_actor_rotation(), False)
        comp = cap.capture_component2d
        comp.set_editor_property("texture_target", rt)
        comp.set_editor_property("capture_every_frame", True)
        comp.set_editor_property("capture_on_movement", True)
        try:
            cam_comp = cam.get_component_by_class(unreal.CameraComponent)
            if cam_comp:
                comp.set_editor_property("fov_angle", cam_comp.get_editor_property("field_of_view"))
                _log(f"RT capture fov {cam_comp.get_editor_property('field_of_view')}")
        except Exception as e:
            _log(f"RT fov note: {e}")
        try:
            cap.attach_to_actor(cam, "", unreal.AttachmentRule.SNAP_TO_TARGET, unreal.AttachmentRule.SNAP_TO_TARGET, unreal.AttachmentRule.KEEP_WORLD, False)
        except Exception as e:
            _log(f"RT attach note: {e}")
        prod_cls = unreal.load_class(None, "/Script/PixelStreaming2.PixelStreaming2VideoProducerRenderTarget")
        prod = unreal.new_object(prod_cls)
        prod.set_editor_property("target", rt)
        comp_cls = unreal.load_class(None, "/Script/PixelStreaming2.PixelStreaming2StreamerComponent")
        stream_comp = unreal.new_object(comp_cls, cap)
        stream_comp.set_editor_property("streamer_id", "FightStage")
        stream_comp.set_editor_property("signalling_server_url", "ws://127.0.0.1:8888")
        stream_comp.set_editor_property("video_producer", prod)
        stream_comp.start_streaming()
        _state["rt_streamer"] = stream_comp
        _log("RT stream started FightStage 1920x1080")
    except Exception:
        import traceback
        unreal.log_error("[GrokLiveStage] RT stream failed: " + traceback.format_exc())

def _retarget_styled(compiled_path):
    t0 = time.time()
    cmd = [
        PYTHON_EXE, RETARGET_PY,
        "--in-compiled", compiled_path,
        "--quinn-skel", QUINN_SKEL,
        "--styled-skel", STYLED_SKEL,
        "--out-compiled", STYLED_SCENE,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    elapsed = round(time.time() - t0, 3)
    _state["last_retarget_s"] = elapsed
    if proc.returncode != 0:
        raise RuntimeError("retarget_to_styled.py failed: " + (proc.stderr or proc.stdout)[-800:])
    _log(f"Retargeted styled in {elapsed}s")
    return elapsed

def _play_from_start(seq):
    lsbl = unreal.LevelSequenceEditorBlueprintLibrary
    lsbl.open_level_sequence(seq)
    try:
        lsbl.set_lock_camera_cut_to_viewport(True)
    except Exception:
        pass
    _set_seq_frame(lsbl, START_FRAME)
    _state["playing"] = True
    lsbl.play()

def _reload_scene(path):
    try:
        if MODE == "styled":
            import ue5_load_styled_scene
            # The warm worker already retargets and publishes scene_compiled_styled.json once.
            styled_path = path
            timing = ue5_load_styled_scene.load_styled_scene(styled_path, in_place=True, configure_mrq=False, save_assets=False)
        else:
            import ue5_load_scene
            _state["last_retarget_s"] = 0.0
            timing = ue5_load_scene.load_scene(path, in_place=True)
        _state["scene_id"] = timing.get("scene_id", "unknown")
        _state["n_frames"] = int(timing.get("n_frames", 150))
        _state["fps"] = int(timing.get("fps", 30))
        _state["last_load_s"] = float(timing.get("total_ue_python_s", 0.0))
        seq = unreal.EditorAssetLibrary.load_asset(timing["seq_path"])
        if seq and hasattr(unreal, "LevelSequenceEditorBlueprintLibrary"):
            _play_from_start(seq)
        _pilot_camera()
        _state["reload_count"] = int(_state.get("reload_count", 0)) + 1
        _write_status()
        _log(f"Hot-reloaded {_state['scene_id']} ({_state['n_frames']}f) mode={MODE} load={_state['last_load_s']}s retarget={_state['last_retarget_s']}s")
    except Exception:
        import traceback
        unreal.log_error("[GrokLiveStage] Reload failed: " + traceback.format_exc())

def _handle_cmd(cmd):
    ctype = str(cmd.get("type", "")).lower()
    lsbl = getattr(unreal, "LevelSequenceEditorBlueprintLibrary", None)
    if ctype == "play":
        _state["playing"] = True
        if lsbl:
            lsbl.play()
        _write_status()
    elif ctype == "pause":
        _state["playing"] = False
        if lsbl:
            lsbl.pause()
        _write_status()
    elif ctype == "restart":
        _state["playing"] = True
        if lsbl:
            _set_seq_frame(lsbl, START_FRAME)
            lsbl.play()
        _write_status()
    elif ctype == "rt_stream":
        _setup_rt_stream()
    elif ctype == "camera":
        mode = str(cmd.get("mode", "wide")).lower()
        if mode in ("wide", "close", "orbit"):
            _apply_camera_mode(mode)
    _log(f"Applied command: {cmd}")

def _current_frame(lsbl):
    try:
        cur = lsbl.get_current_time()
        if isinstance(cur, (int, float)):
            return float(cur)
        frame = getattr(cur, "frame", None)
        if frame is not None:
            num = getattr(frame, "value", frame)
            return float(num)
    except Exception:
        pass
    return None

def _tick(delta_seconds):
    now = time.time()
    if not _state["initialized"]:
        if now - _state["boot_time"] < 3.0:
            return
        _state["initialized"] = True
        _pilot_camera()
        _prepare_view()
        _setup_rt_stream()
        if os.path.exists(WATCH_SCENE):
            _state["scene_mtime"] = os.path.getmtime(WATCH_SCENE)
            _state["scene_hash"] = _file_hash(WATCH_SCENE)
            _reload_scene(WATCH_SCENE)
        if os.path.exists(WATCH_CMD):
            _state["cmd_mtime"] = os.path.getmtime(WATCH_CMD)
        _log(f"Initialized live stage mode={MODE}")
        return

    _step_orbit(delta_seconds)
    if now - _state["last_poll"] < 0.25:
        return
    _state["last_poll"] = now

    if _state["playing"] and hasattr(unreal, "LevelSequenceEditorBlueprintLibrary"):
        try:
            lsbl = unreal.LevelSequenceEditorBlueprintLibrary
            if not lsbl.is_playing():
                _set_seq_frame(lsbl, START_FRAME)
                lsbl.play()
            else:
                cur = _current_frame(lsbl)
                if cur is not None and cur >= max(START_FRAME + 1, _state["n_frames"] - 2):
                    _set_seq_frame(lsbl, START_FRAME)
                    lsbl.play()
        except Exception:
            pass

    if os.path.exists(WATCH_SCENE):
        mt = os.path.getmtime(WATCH_SCENE)
        if mt > _state["scene_mtime"]:
            digest = _file_hash(WATCH_SCENE)
            _state["scene_mtime"] = mt
            if digest and digest == _state.get("scene_hash"):
                _log("Scene mtime changed but content hash is unchanged; skip reload")
            else:
                _state["scene_hash"] = digest
                _reload_scene(WATCH_SCENE)

    if os.path.exists(WATCH_CMD):
        cmt = os.path.getmtime(WATCH_CMD)
        if cmt > _state["cmd_mtime"]:
            _state["cmd_mtime"] = cmt
            try:
                with open(WATCH_CMD, "r", encoding="utf-8") as fh:
                    cmd = json.load(fh)
                _handle_cmd(cmd)
            except Exception as e:
                unreal.log_warning(f"[GrokLiveStage] cmd read error: {e}")

def start():
    if _state["handle"] is not None:
        unreal.unregister_slate_post_tick_callback(_state["handle"])
    _state["handle"] = unreal.register_slate_post_tick_callback(_tick)
    _log(f"Registered live stage tick callback mode={MODE} (will init in 3s)")

start()
