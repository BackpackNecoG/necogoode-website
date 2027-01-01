r"""
Persistent live-preview watcher for UE 5.8 Editor (ue5_live_watcher.py).
Run once inside an open Unreal Editor session (Python console or startup script):
  exec(open(r"C:\AI\Tools\anim-studio\grok_engine\ue5_live_watcher.py").read())
Polls scene_compiled.json every 0.5s via register_slate_post_tick_callback and hot-reloads
AnimSequences + LevelSequence in-place (<1s) with zero UE relaunch or MRQ render.
"""
import os, sys, time
import unreal

ENGINE_DIR = r"C:\AI\Tools\anim-studio\grok_engine"
if ENGINE_DIR not in sys.path:
    sys.path.insert(0, ENGINE_DIR)
import ue5_load_scene

WATCH_PATH = os.environ.get("GROK_SCENE_JSON", os.path.join(ENGINE_DIR, "scene_compiled.json"))
_state = {"mtime": 0.0, "last_poll": 0.0, "handle": None}

def _tick(delta_seconds):
    now = time.time()
    if now - _state["last_poll"] < 0.5:
        return
    _state["last_poll"] = now
    if not os.path.exists(WATCH_PATH):
        return
    mt = os.path.getmtime(WATCH_PATH)
    if mt > _state["mtime"]:
        _state["mtime"] = mt
        try:
            timing = ue5_load_scene.load_scene(WATCH_PATH, in_place=True)
            seq = unreal.EditorAssetLibrary.load_asset(timing["seq_path"])
            if seq and hasattr(unreal, "LevelSequenceEditorBlueprintLibrary"):
                unreal.LevelSequenceEditorBlueprintLibrary.open_level_sequence(seq)
                unreal.LevelSequenceEditorBlueprintLibrary.play()
            unreal.log(f"[GrokLiveWatcher] Hot-reloaded {timing['scene_id']} in {timing['total_ue_python_s']}s")
        except Exception:
            import traceback
            unreal.log_error("[GrokLiveWatcher] Reload failed: " + traceback.format_exc())

def start_watcher():
    if _state["handle"] is not None:
        unreal.unregister_slate_post_tick_callback(_state["handle"])
    _state["handle"] = unreal.register_slate_post_tick_callback(_tick)
    unreal.log(f"[GrokLiveWatcher] Watching {WATCH_PATH} (in-place hot reload active)")

def stop_watcher():
    if _state["handle"] is not None:
        unreal.unregister_slate_post_tick_callback(_state["handle"])
        _state["handle"] = None
        unreal.log("[GrokLiveWatcher] Stopped")

start_watcher()
