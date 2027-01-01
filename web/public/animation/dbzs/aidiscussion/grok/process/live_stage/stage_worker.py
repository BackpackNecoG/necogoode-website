"""Warm compile + retarget worker for the Grok live stage.

Imports scene_compile.py and retarget_to_styled.py once, caches library moves,
and publishes scene_compiled_styled.json with a single atomic replace so the
editor runner reloads exactly once per load_scene request.
Listens on 127.0.0.1:18765. One JSON line in, one JSON line out.
"""
import copy
import hashlib
import io
import json
import os
import socketserver
import sys
import time
import traceback
from contextlib import redirect_stdout, redirect_stderr

ENGINE_DIR = r"C:\AI\Tools\anim-studio\grok_engine"
PS_DIR = r"C:\AI\Tools\anim-studio\pixelstream"
LIB_DIR = os.path.join(PS_DIR, "repo_sync", "web", "public", "animation", "dbzs", "aidiscussion", "grok", "process", "move_library_v1")
SKEL_INFO = os.path.join(ENGINE_DIR, "skeleton_info.json")
STYLED_SKEL = os.path.join(ENGINE_DIR, "styled_skeleton_info.json")
INCOMING = os.path.join(PS_DIR, "incoming_scene_script.json")
WORK_COMPILED = os.path.join(PS_DIR, "worker_compiled.json")
WORK_CHAIN = os.path.join(PS_DIR, "worker_chain.json")
WORK_STYLED = os.path.join(PS_DIR, "worker_styled.json")
OUT_COMPILED = os.path.join(ENGINE_DIR, "scene_compiled.json")
OUT_CHAIN = os.path.join(PS_DIR, "last_resolved_chain.json")
OUT_STYLED = os.path.join(ENGINE_DIR, "scene_compiled_styled.json")
HOST, PORT = "127.0.0.1", 18765

if ENGINE_DIR not in sys.path:
    sys.path.insert(0, ENGINE_DIR)

import scene_compile
import retarget_to_styled

import math
import numpy as np

def _q_mul(a, b):
    ax, ay, az, aw = float(a[0]), float(a[1]), float(a[2]), float(a[3])
    bx, by, bz, bw = float(b[0]), float(b[1]), float(b[2]), float(b[3])
    return np.array([
        aw * bx + ax * bw + ay * bz - az * by,
        aw * by - ax * bz + ay * bw + az * bx,
        aw * bz + ax * by - ay * bx + az * bw,
        aw * bw - ax * bx - ay * by - az * bz,
    ])

def _q_norm(q):
    x, y, z, w = float(q[0]), float(q[1]), float(q[2]), float(q[3])
    n = math.sqrt(x * x + y * y + z * z + w * w)
    if n <= 1e-9:
        return np.array([0.0, 0.0, 0.0, 1.0])
    return np.array([x / n, y / n, z / n, w / n])

_np_norm = np.linalg.norm

def _norm(v, *a, **k):
    if a or k:
        return _np_norm(v, *a, **k)
    try:
        s = 0.0
        for x in v:
            fx = float(x)
            s += fx * fx
        return math.sqrt(s)
    except Exception:
        return _np_norm(v)

np.linalg.norm = _norm

scene_compile.q_mul = _q_mul
scene_compile.q_norm = _q_norm
retarget_to_styled.q_mul = _q_mul
retarget_to_styled.q_norm = _q_norm

_move_cache = {}
_orig_load = scene_compile.load_library_move

def _cached_load(lib, mid):
    key = (os.path.abspath(lib), mid)
    if key not in _move_cache:
        _move_cache[key] = _orig_load(lib, mid)
    return copy.deepcopy(_move_cache[key])

scene_compile.load_library_move = _cached_load

def _atomic_copy(src, dst):
    tmp = dst + ".tmp"
    with open(src, "rb") as fi, open(tmp, "wb") as fo:
        fo.write(fi.read())
    os.replace(tmp, dst)

def _run_main(mod, argv):
    old = sys.argv
    sys.argv = argv
    buf = io.StringIO()
    try:
        with redirect_stdout(buf), redirect_stderr(buf):
            mod.main()
        return 0, buf.getvalue()
    except SystemExit as e:
        code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
        return code, buf.getvalue() + ("" if isinstance(e.code, int) or e.code is None else str(e.code))
    finally:
        sys.argv = old

_result_cache = {}

def _cache_key(script_obj, stage_mode):
    h = hashlib.sha1()
    h.update(json.dumps(script_obj, sort_keys=True, separators=(",", ":")).encode("utf-8"))
    h.update(stage_mode.encode())
    for p in (
        os.path.join(ENGINE_DIR, "scene_compile.py"),
        os.path.join(ENGINE_DIR, "retarget_to_styled.py"),
    ):
        try:
            h.update(str(os.path.getmtime(p)).encode())
        except Exception:
            pass
    return h.hexdigest()

def compile_and_retarget(script_obj, stage_mode):
    t_all = time.time()
    key = _cache_key(script_obj, stage_mode)
    cached = _result_cache.get(key)
    if cached and os.path.exists(cached["styled"] if stage_mode != "engine" else cached["compiled"]):
        if stage_mode != "engine":
            _atomic_copy(cached["styled"], OUT_STYLED)
        else:
            _atomic_copy(cached["compiled"], OUT_COMPILED)
        return {
            "ok": True,
            "scene_id": cached["scene_id"],
            "n_frames": cached["n_frames"],
            "compile_s": 0.0,
            "retarget_s": 0.0,
            "worker_s": round(time.time() - t_all, 3),
            "compile_ms": 0,
            "qa": cached["qa"],
            "stdout": cached["stdout"],
            "cached_moves": len(_move_cache),
            "result_cache": True,
            "published": "scene_compiled_styled.json" if stage_mode != "engine" else "scene_compiled.json",
        }
    with open(INCOMING, "w", encoding="utf-8") as fh:
        json.dump(script_obj, fh, separators=(",", ":"))
    t0 = time.time()
    code, out = _run_main(scene_compile, [
        "scene_compile.py",
        "--script", INCOMING,
        "--out-compiled", WORK_COMPILED,
        "--out-chain", WORK_CHAIN,
        "--lib", LIB_DIR,
        "--skel-info", SKEL_INFO,
    ])
    compile_s = round(time.time() - t0, 3)
    if code != 0:
        raise RuntimeError("scene_compile failed: " + out[-800:])
    qa_line = ""
    for line in out.splitlines():
        if "both_active" in line.lower() or "both-active" in line.lower() or "gate" in line.lower():
            qa_line = line.strip()
    retarget_s = 0.0
    if stage_mode != "engine":
        t1 = time.time()
        rcode, rout = _run_main(retarget_to_styled, [
            "retarget_to_styled.py",
            "--in-compiled", WORK_COMPILED,
            "--quinn-skel", SKEL_INFO,
            "--styled-skel", STYLED_SKEL,
            "--out-compiled", WORK_STYLED,
        ])
        retarget_s = round(time.time() - t1, 3)
        if rcode != 0:
            raise RuntimeError("retarget_to_styled failed: " + rout[-800:])
    # Publish supporting files first, then the watched file exactly once.
    _atomic_copy(WORK_COMPILED, OUT_COMPILED)
    if os.path.exists(WORK_CHAIN):
        _atomic_copy(WORK_CHAIN, OUT_CHAIN)
    if stage_mode != "engine":
        _atomic_copy(WORK_STYLED, OUT_STYLED)
    compiled = json.load(open(WORK_COMPILED, encoding="utf-8"))
    result = {
        "ok": True,
        "scene_id": compiled.get("scene_id", script_obj.get("scene_id", "live_scene")),
        "n_frames": compiled.get("n_frames"),
        "compile_s": compile_s,
        "retarget_s": retarget_s,
        "worker_s": round(time.time() - t_all, 3),
        "compile_ms": int(compile_s * 1000),
        "qa": qa_line,
        "stdout": out[-600:],
        "cached_moves": len(_move_cache),
        "published": "scene_compiled_styled.json" if stage_mode != "engine" else "scene_compiled.json",
        "result_cache": False,
    }
    cache_dir = os.path.join(PS_DIR, "worker_cache")
    os.makedirs(cache_dir, exist_ok=True)
    cpath = os.path.join(cache_dir, key + "_compiled.json")
    spath = os.path.join(cache_dir, key + "_styled.json")
    _atomic_copy(WORK_COMPILED, cpath)
    if stage_mode != "engine" and os.path.exists(WORK_STYLED):
        _atomic_copy(WORK_STYLED, spath)
    _result_cache[key] = {
        "compiled": cpath,
        "styled": spath,
        "scene_id": result["scene_id"],
        "n_frames": result["n_frames"],
        "qa": qa_line,
        "stdout": out[-600:],
    }
    return result

class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        line = self.rfile.readline()
        if not line:
            return
        try:
            req = json.loads(line.decode("utf-8"))
            if req.get("ping"):
                resp = {"ok": True, "pong": True, "cached_moves": len(_move_cache)}
            else:
                mode_path = os.path.join(PS_DIR, "stage_mode.txt")
                try:
                    mode = open(mode_path, encoding="utf-8").read().strip().lower()
                except Exception:
                    mode = "styled"
                resp = compile_and_retarget(req.get("scene_script") or req, mode)
        except Exception as e:
            resp = {"ok": False, "error": str(e), "trace": traceback.format_exc()[-800:]}
        self.wfile.write((json.dumps(resp) + "\n").encode("utf-8"))

class Server(socketserver.TCPServer):
    allow_reuse_address = True

if __name__ == "__main__":
    print(f"stage worker listening on {HOST}:{PORT}", flush=True)
    Server((HOST, PORT), Handler).serve_forever()
