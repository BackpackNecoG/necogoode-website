r"""
Grok Live Fight Stage Runner for UE 5.8 Editor + Pixel Streaming 2.
Runs inside UnrealEditor.exe via -ExecCmds="py ...".
- Waits 3s for Editor viewport to finish initializing
- Suppresses screen messages, locks viewport to Engine_StageCam in Game View
- Hot-reloads scene_compiled.json in-place (<2s) and loops Level Sequence playback
- Polls stage_cmd.json for play/pause/restart and camera (wide/close/orbit)
"""
import json, math, os, sys, time
import unreal

ENGINE_DIR = r"C:\AI\Tools\anim-studio\grok_engine"
PS_DIR = r"C:\AI\Tools\anim-studio\pixelstream"
if ENGINE_DIR not in sys.path:
    sys.path.insert(0, ENGINE_DIR)
import ue5_load_scene

WATCH_SCENE = os.environ.get("GROK_SCENE_JSON", os.path.join(ENGINE_DIR, "scene_compiled.json"))
WATCH_CMD = os.path.join(PS_DIR, "stage_cmd.json")
STATUS_PATH = os.path.join(PS_DIR, "stage_status.json")

_state = {
    "boot_time": time.time(),
    "initialized": False,
    "scene_mtime": 0.0,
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
}

def _log(msg):
    unreal.log(f"[GrokLiveStage] {msg}")

def _write_status():
    try:
        os.makedirs(PS_DIR, exist_ok=True)
        payload = {
            "scene_id": _state["scene_id"],
            "n_frames": _state["n_frames"],
            "fps": _state["fps"],
            "last_load_s": _state["last_load_s"],
            "playing": _state["playing"],
            "camera_mode": _state["camera_mode"],
            "updated_at": time.time(),
        }
        tmp = STATUS_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)
        os.replace(tmp, STATUS_PATH)
    except Exception as e:
        unreal.log_warning(f"[GrokLiveStage] status write error: {e}")

def _find_camera():
    eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    actors = eas.get_all_level_actors() if eas else unreal.EditorLevelLibrary.get_all_level_actors()
    for a in actors:
        cls = a.get_class().get_name()
        if "CineCamera" in cls or "CameraActor" in cls:
            return a
    return None

def _pilot_camera():
    # Suppress on-screen red warnings (e.g. LIGHTING NEEDS TO BE REBUILT)
    try:
        ues = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
        w = ues.get_editor_world() if ues else None
        unreal.SystemLibrary.execute_console_command(w, "DisableAllScreenMessages")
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
        unreal.EditorLevelLibrary.set_level_viewport_camera_info(cam.get_actor_location(), cam.get_actor_rotation())
    except Exception:
        pass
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
        loc = unreal.Vector(bx, by, bz)
        rot = unreal.Rotator(pitch=bp, yaw=byaw, roll=br)
        cam.set_actor_location(loc, False, False)
        cam.set_actor_rotation(rot, False)
    elif mode == "close":
        cx, cy, cz = 0.0, 0.0, 100.0
        loc = unreal.Vector(cx + (bx - cx) * 0.65, cy + (by - cy) * 0.65, cz + (bz - cz) * 0.78)
        rot = unreal.Rotator(pitch=bp, yaw=byaw, roll=br)
        cam.set_actor_location(loc, False, False)
        cam.set_actor_rotation(rot, False)
    elif mode == "orbit":
        _state["orbit_angle"] = math.atan2(by, bx)
    try:
        unreal.EditorLevelLibrary.set_level_viewport_camera_info(cam.get_actor_location(), cam.get_actor_rotation())
    except Exception:
        pass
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
    try:
        unreal.EditorLevelLibrary.set_level_viewport_camera_info(loc, look)
    except Exception:
        pass

def _reload_scene(path):
    try:
        timing = ue5_load_scene.load_scene(path, in_place=True)
        _state["scene_id"] = timing.get("scene_id", "unknown")
        _state["n_frames"] = int(timing.get("n_frames", 150))
        _state["fps"] = int(timing.get("fps", 30))
        _state["last_load_s"] = float(timing.get("total_ue_python_s", 0.0))
        seq = unreal.EditorAssetLibrary.load_asset(timing["seq_path"])
        if seq and hasattr(unreal, "LevelSequenceEditorBlueprintLibrary"):
            lsbl = unreal.LevelSequenceEditorBlueprintLibrary
            lsbl.open_level_sequence(seq)
            try:
                lsbl.set_lock_camera_cut_to_viewport(True)
            except Exception:
                pass
            try:
                lsbl.set_current_time(0)
            except Exception:
                pass
            _state["playing"] = True
            lsbl.play()
        _pilot_camera()
        _write_status()
        _log(f"Hot-reloaded {_state['scene_id']} ({_state['n_frames']}f) in {_state['last_load_s']}s")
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
            try:
                lsbl.set_current_time(0)
            except Exception:
                pass
            lsbl.play()
        _write_status()
    elif ctype == "camera":
        mode = str(cmd.get("mode", "wide")).lower()
        if mode in ("wide", "close", "orbit"):
            _apply_camera_mode(mode)
    _log(f"Applied command: {cmd}")

def _tick(delta_seconds):
    now = time.time()
    if not _state["initialized"]:
        if now - _state["boot_time"] < 3.0:
            return
        _state["initialized"] = True
        _pilot_camera()
        if os.path.exists(WATCH_SCENE):
            _state["scene_mtime"] = os.path.getmtime(WATCH_SCENE)
            _reload_scene(WATCH_SCENE)
        if os.path.exists(WATCH_CMD):
            _state["cmd_mtime"] = os.path.getmtime(WATCH_CMD)
        _log("Initialized live stage after boot delay")
        return

    _step_orbit(delta_seconds)
    if now - _state["last_poll"] < 0.25:
        return
    _state["last_poll"] = now

    if _state["playing"] and hasattr(unreal, "LevelSequenceEditorBlueprintLibrary"):
        try:
            lsbl = unreal.LevelSequenceEditorBlueprintLibrary
            if not lsbl.is_playing():
                lsbl.set_current_time(0)
                lsbl.play()
            else:
                cur = lsbl.get_current_time()
                if cur >= max(1, _state["n_frames"] - 2):
                    lsbl.set_current_time(0)
                    lsbl.play()
        except Exception:
            pass

    if os.path.exists(WATCH_SCENE):
        mt = os.path.getmtime(WATCH_SCENE)
        if mt > _state["scene_mtime"]:
            _state["scene_mtime"] = mt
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
    _log("Registered live stage tick callback (will init in 3s)")

start()
