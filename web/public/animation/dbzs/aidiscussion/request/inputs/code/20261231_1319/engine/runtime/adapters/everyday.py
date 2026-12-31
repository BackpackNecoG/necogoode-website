"""runtime v0 adapter: everyday locomotion + gestures (engine/runtime/SCHEMA.md, frozen 2026-12-31).

Source: move-gen's drama/everyday SCRIPT runner (everyday/drama.py run()) + library blocks (everyday/library/*.json).
The runner owns its actors (Actor/Track, E.CFG), so this adapter builds ONE minimal goode-everyday-script/1 in memory
(cast, set, start marks, one beat), calls drama.run(script, video=False) IN-PROCESS (one call, no subprocess), and reads
the choreo it writes (everyday/runs/runtime_<block>_<stamp>_<runner stamp>/). The script used is copied into that run
folder as runtime_script.json.

    resolve(block_id, params, bodies, start_marks) -> Block

Blocks (ids accepted):
  locomotion.walk_run            walk (walk.pocket_rest_v1, hands at the pockets) -> transition -> run (run_style, default
                                 run.pixar_v1) -> optional stop. params: walk_s, transition_s, run_s, run_style, hands,
                                 stop_dist_m (per actor, along its facing) or stop_gap_m (pair facing each other: stop
                                 when the pelvises are stop_gap_m apart; stop_dist = (start distance - gap) / 2), actors
  locomotion.walk | walk.pocket_rest_v1
                                 walk only (walk_s = duration); stop_dist_m / stop_gap_m as above
  run.pixar_v1 | run.crouch_v1   run from standing (walk_s 0, accelerate over transition_s into the named run style)
  gesture.talk_v1                drama.converse (two standing, facing; speaker gestures, listener nods); params: duration_s,
                                 lines [{speaker, t0, t1, hand_lift}] (block-local seconds; default: alternate 1.6 s lines)
  gesture.special_handshake_v1 | _v2
                                 drama.high_five meet=standing (both right palms meet above the head); v1/v2 = same params,
                                 v2 = the runner's current code (D5 fix)
Common params: actors (list of "A"/"B" the block moves; default = every body given), lead_s (stand frames before the
motion, default 0.1 s = move-gen's scripts), set (default canyon_r7), verbose (print the runner's log).

Frames: world metres, +Z up; yaw forward(yaw) = (sin, -cos) (deg); actor rot/loc = the runner's choreo layout
(pose-bone basis quats; loc Root = zeros, LowerTorso = the pelvis basis translation that carries the world motion).
Each actor also carries "pelvis_world" ([[x,y,z]] per frame, LowerTorso head, from the choreo joints) for the compiler.
The runner needs TWO cast members: a single-actor block puts the unused body 40 m off to the side, standing, and drops it
from Block.actors (its laws still run in the runner's report, it never meets the mover).
"""
import contextlib, io, json, math, os, shutil, sys, tempfile, time

import numpy as np

ROOT = r"C:\AI\Tools\anim-studio"
EVERYDAY = os.path.join(ROOT, "everyday")
LIB = os.path.join(EVERYDAY, "library")
LABEL = "PROTOTYPE runtime-v0 everyday adapter (move-gen drama runner, in-process, no video)"
OWNER = "move-gen (taken over 2026-12-31 13:3x from engine-lead's subagent draft, strategy assignment)"
OUT_ROOT = os.path.join(EVERYDAY, "runs", "_adapter")     # adapter runs never mix with deliverable runs (or their pruning)

UNREAL_PROFILE = {"darkness_v1.7e": "dark_v17e", "shadow_v1.7e": "shadow_v17e", "manny_v2": "manny_v2", "quinn_v2": "quinn_v2"}
ARENA = {"canyon_r7": os.path.join(ROOT, r"scene_builder\canyon_dbz_v1\frozen\r7\canyon_dbz_v1.r7.arena.json")}
RUN_STYLES = ("run.pixar_v1", "run.crouch_v1", "run.upright_v1")
WALK_IDS = ("locomotion.walk", "walk.pocket_rest_v1", "locomotion.walk.pocket_rest_v1")
TALK_IDS = ("gesture.talk_v1",)
SHAKE_IDS = ("gesture.special_handshake_v1", "gesture.special_handshake_v2")
STOP_IDS = ("transition.stop_v1",)                   # = locomotion.walk_run with a stop (stop_dist_m / stop_gap_m; default run.pixar_v1)
GUARD_IDS = ("transition.to_guard_v1", "transition.stand_to_guard_v1")   # NO guard pose in everyday: a labelled STAND substitute
ALIASES = {"locomotion.crouch_run": "run.crouch_v1", "locomotion.pixar_run": "run.pixar_v1"}
BLOCK_IDS = ("locomotion.walk_run",) + WALK_IDS + RUN_STYLES + TALK_IDS + SHAKE_IDS + STOP_IDS + GUARD_IDS + tuple(ALIASES)

_DR = None


def _drama():
    """import move-gen's runner once (module state: everyday.CFG/PROF caches are reused across resolves)"""
    global _DR
    if _DR is None:
        # this adapter file is also named everyday.py: if it was imported as top-level 'everyday', move it aside so the
        # runner's `import everyday as E` gets move-gen's engine (the adapter stays importable as 'runtime_everyday_adapter')
        me = sys.modules.get("everyday")
        if me is not None and os.path.dirname(os.path.abspath(getattr(me, "__file__", "") or "")).lower() != EVERYDAY.lower():
            sys.modules["runtime_everyday_adapter"] = me
            del sys.modules["everyday"]
        if EVERYDAY in sys.path:
            sys.path.remove(EVERYDAY)
        sys.path.insert(0, EVERYDAY)
        cwd = os.getcwd()
        try:
            os.chdir(EVERYDAY)
            import drama as dr                    # noqa: E402
        finally:
            os.chdir(cwd)
        _DR = dr
    return _DR


def _lib(name):
    return json.load(open(os.path.join(LIB, name), encoding="utf-8"))["blocks"]


def _yaw_to(p, q):
    return math.degrees(math.atan2(q[0] - p[0], -(q[1] - p[1])))


def _fwd(yaw):
    a = math.radians(yaw)
    return np.array([math.sin(a), -math.cos(a)])


def _body(b):
    """bodies[x] = profile string (schema) or {"profile":..., "unreal_profile":..., "label":...}"""
    if isinstance(b, dict):
        p = b.get("profile") or b.get("name")
        return p, b.get("unreal_profile", UNREAL_PROFILE.get(p, p)), b.get("label", p)
    return b, UNREAL_PROFILE.get(b, b), b


def _marks(bodies, start_marks, movers):
    """start_marks {"A": {"xy": [x, y], "yaw_deg": y}} -> runner marks [x, y, yaw]; defaults: pair 3 m apart facing.
    A single-actor block parks the unused body 40 m to the mover's left, standing."""
    sm = dict(start_marks or {})
    out = {}
    dflt = {"A": [-1.5, 0.0, 90.0], "B": [1.5, 0.0, -90.0]}
    for k in ("A", "B"):
        m = sm.get(k)
        if m is None:
            out[k] = None
            continue
        xy = m.get("xy") or (m.get("pelvis") or [0, 0])[:2]
        out[k] = [float(xy[0]), float(xy[1])] + ([float(m["yaw_deg"])] if m.get("yaw_deg") is not None else [])
    for k in ("A", "B"):
        o = "B" if k == "A" else "A"
        if out[k] is None:
            if k in movers or out[o] is None:
                out[k] = list(dflt[k])
            else:                                   # parked partner: far to the mover's left, facing the same way
                q = out[o]; y = q[2] if len(q) > 2 else 0.0
                lf = np.array([math.cos(math.radians(y)), math.sin(math.radians(y))])
                out[k] = [q[0] + 40.0 * lf[0], q[1] + 40.0 * lf[1], y]
        if len(out[k]) < 3:                         # no yaw: face the partner (runner rule)
            q = out[o] if out[o] is not None else dflt[o]
            out[k] = out[k] + [_yaw_to(out[k], q)]
    if len(movers) == 1:                            # a given partner mark too close to the mover's path: park it anyway
        k = movers[0]; o = "B" if k == "A" else "A"
        q = out[k]; lf = np.array([math.cos(math.radians(q[2])), math.sin(math.radians(q[2]))])
        if o not in sm:
            out[o] = [q[0] + 40.0 * lf[0], q[1] + 40.0 * lf[1], q[2]]
    return out


def _stop_dist(params, marks, movers, aid):
    if params.get("stop_dist_m") is not None:
        return float(params["stop_dist_m"])
    if params.get("stop_gap_m") is not None and len(movers) == 2:
        a, b = np.array(marks["A"][:2]), np.array(marks["B"][:2])
        return max(0.0, (float(np.linalg.norm(b - a)) - float(params["stop_gap_m"])) / 2.0)
    return None


def build_script(block_id, params, bodies, start_marks, name):
    """the minimal goode-everyday-script/1 for ONE block (also returned in the report)"""
    p = dict(params or {})
    ids = [k for k in ("A", "B") if k in bodies]
    if not ids:
        raise ValueError("bodies needs at least 'A'")
    movers = list(p.get("actors") or ids)
    for m in movers:
        if m not in bodies:
            raise ValueError("actor %r not in bodies" % m)
    if block_id in SHAKE_IDS or block_id in TALK_IDS:
        if len(movers) != 2:
            raise ValueError("%s needs two bodies (A and B)" % block_id)
    cast_bodies = dict(bodies)
    if "B" not in cast_bodies:                      # the runner needs two cast members: park a copy of A's body
        cast_bodies["B"] = bodies["A"]
    marks = _marks(cast_bodies, start_marks, movers)
    if block_id in SHAKE_IDS and not start_marks:     # move-gen: the handshake starts at arm's length (the component test's marks)
        marks = {"A": [-0.5, 0.0, 90.0], "B": [0.5, 0.0, -90.0]}
    lead = float(p.get("lead_s", 0.1))
    beats, dialogue = [], []
    if block_id in STOP_IDS:                        # a stop = the walk/run block with its stop distance (default: run 1 m then stop)
        p.setdefault("run_style", "run.pixar_v1"); p.setdefault("walk_s", 0.0); p.setdefault("run_s", 1.2)
        if p.get("stop_dist_m") is None and p.get("stop_gap_m") is None:
            p["stop_dist_m"] = 1.0
        block_id = "locomotion.walk_run"
    if block_id in GUARD_IDS:                        # the stand hold at the marks (substitute; the fight adapter blends into guard)
        dur = float(p.get("duration_s", 0.5))
        beats, dialogue, end_state = [], [], "stand"
    elif block_id == "locomotion.walk_run" or block_id in WALK_IDS or block_id in RUN_STYLES:
        if block_id == "locomotion.walk_run":
            walk_s, run_s = float(p.get("walk_s", 2.0)), float(p.get("run_s", 2.4))
            style = p.get("run_style", "run.pixar_v1")
            tr_s = float(p.get("transition_s", _lib("locomotion_v1.json")[style]["params"].get("transition_s", 1.0)))
        elif block_id in WALK_IDS:
            walk_s, run_s, style = float(p.get("walk_s", p.get("duration_s", 3.0))), 0.0, p.get("run_style", "run.pixar_v1")
            tr_s = float(p.get("transition_s", 1.0))
        else:
            style = block_id
            walk_s, run_s = 0.0, float(p.get("run_s", p.get("duration_s", 2.4)))
            tr_s = float(p.get("transition_s", _lib("locomotion_v1.json")[style]["params"].get("transition_s", 1.0)))
        if style not in RUN_STYLES:
            raise ValueError("unknown run_style %r (library: %s)" % (style, RUN_STYLES))
        dur = lead + walk_s + run_s
        if p.get("stop_dist_m") is not None or p.get("stop_gap_m") is not None:
            dur += float(p.get("settle_s", 0.4))      # move-gen: the stop lands, then the body settles standing (READY-01)
        for aid in movers:                          # one beat per actor: stop distance may differ per actor
            bp = {"walk_s": walk_s, "transition_s": tr_s, "run_s": run_s, "run_style": style}
            if walk_s > 0 and p.get("hands", "pockets"):
                bp["hands"] = p.get("hands", "pockets")
            for k in ("walk_speed", "run_speed", "stop_decel_s", "run_duty"):
                if k in p:
                    bp[k] = p[k]
            sd = _stop_dist(p, marks, movers, aid)
            if sd is not None:
                bp["stop_dist_m"] = round(sd, 4)
            beats.append({"component": "walk_run", "actors": [aid], "t0": lead, "t1": dur, "params": bp})
        if len(movers) == 2 and len({json.dumps(b["params"], sort_keys=True) for b in beats}) == 1:
            beats = [dict(beats[0], actors=list(movers))]   # same params: ONE beat (identical to move-gen's scripts)
        end_state = "stand" if (p.get("stop_dist_m") is not None or p.get("stop_gap_m") is not None) else ("walking" if run_s == 0 else "running")
    elif block_id in TALK_IDS:
        dur = float(p.get("duration_s", 4.0))
        lines = p.get("lines")
        if not lines:
            lines, t, spk = [], lead + 0.3, "A"
            while t + 1.6 <= dur - 0.3:
                lines.append({"speaker": spk, "text": "", "t0": round(t, 3), "t1": round(t + 1.6, 3)})
                t += 1.9; spk = "B" if spk == "A" else "A"
        dialogue = [dict(l, text=l.get("text", "")) for l in lines]
        beats = [{"component": "converse", "actors": ["A", "B"], "t0": lead, "t1": dur, "params": {}}]
        end_state = "stand"
    elif block_id in SHAKE_IDS:
        lp = dict(_lib("gestures_v1.json")["gesture.special_handshake_v1"]["params"])
        lp.pop("style", None)
        lp.update({k: v for k, v in p.items() if k in ("above_head_m", "reach_frac", "contact_s")})
        lp["step_t0"] = lead
        d_ab = float(np.linalg.norm(np.array(marks["A"][:2]) - np.array(marks["B"][:2])))
        t_meet = float(p.get("t_meet_s", lead + 1.0 + 1.2 * max(0.0, d_ab - 1.2)))   # far start marks: time to step in first
        dur = float(p.get("duration_s", t_meet + 1.5))
        beats = [{"component": "high_five", "actors": ["A", "B"], "t0": t_meet, "t1": t_meet + lp.get("contact_s", 0.19), "params": lp}]
        end_state = "stand"
    else:
        raise ValueError("everyday adapter: unknown block %r (known: %s)" % (block_id, ", ".join(BLOCK_IDS)))
    cast = {}
    for k in ("A", "B"):
        prof, uprof, lab = _body(cast_bodies[k])
        cast[k] = {"profile": prof, "unreal_profile": uprof, "label": lab if k in movers else lab + " (parked)",
                   "end_state": end_state if k in movers else "stand"}
    st = p.get("set", "canyon_r7")
    sc = {"format": "goode-everyday-script/1", "name": name,
          "title": "runtime v0 everyday adapter block %s (engine-lead runtime; move-gen drama runner, zero AI)" % block_id,
          "set": st, "fps": int(p.get("fps", 24)), "res": [1920, 1080], "duration_s": round(dur, 4),
          "cast": cast, "marks": {k: [round(float(v), 6) for v in marks[k]] for k in ("A", "B")},
          "dialogue": dialogue, "fx": [], "expressions": [], "beats": beats, "camera_pair": ["A", "B"],
          "camera": [{"t0": 0.0, "kind": "two_shot", "lens": 28, "dist_m": 9.0, "aim_z": 0.95, "rise_m": 0.4,
                      "purpose": "runner-required shot list (camera laws are the runner's report only; the compiler owns cameras)"}]}
    if ARENA.get(st) and os.path.exists(ARENA[st]):
        sc["arena_from"] = ARENA[st]
    return sc, movers


def _end_mark(pelvis_last, yaw):
    return {"xy": [round(float(pelvis_last[0]), 4), round(float(pelvis_last[1]), 4)],
            "yaw_deg": None if yaw is None else round(((float(yaw) + 180.0) % 360.0) - 180.0, 3),
            "pelvis": [round(float(v), 4) for v in pelvis_last]}


def _contacts(run_dir):
    """declared hand contacts measured on the render mesh (TOUCH-01 rows, contact phase): the nearest point per frame"""
    tp = os.path.join(run_dir, "touch_mesh.json")
    if not os.path.exists(tp):
        return []
    by_f = {}
    for r in json.load(open(tp, encoding="utf-8")):
        if r.get("phase", "contact") == "contact":
            by_f.setdefault((r["f"], r["actor"]), []).append(r)
    out = []
    for (f, a), rows in sorted(by_f.items()):
        r = min(rows, key=lambda x: x["min_cm"])
        out.append({"frame": f, "attacker": a, "defender": r["other"].split(":")[0], "effector": r["limb"],
                    "target": r["other"].split(":")[-1], "kind": "touch", "gap_cm": r["min_cm"], "measure": "exact_skin"})
    return out


def resolve(block_id, params, bodies, start_marks=None):
    params = dict(params or {})
    requested = block_id
    block_id = ALIASES.get(block_id, block_id)
    t_all = time.time()
    dr = _drama()
    stamp = time.strftime("%Y%m%d_%H%M%S") + "_p%d" % os.getpid()
    name = "runtime_%s_%s" % (block_id.replace("/", "_"), stamp)
    sc, movers = build_script(block_id, params, bodies, start_marks, name)
    # capture the runner's Actor objects (yaw track, gait/stop info) without touching its file: wrap the class it uses
    made = {}
    Orig = dr.Actor

    class _Rec(Orig):
        def __init__(self, aid, *a, **k):
            Orig.__init__(self, aid, *a, **k)
            made[aid] = self
    tmpd = tempfile.mkdtemp(prefix="rt_everyday_")
    sp = os.path.join(tmpd, name + ".json")
    json.dump(sc, open(sp, "w", encoding="utf-8"), indent=1)
    log = io.StringIO()
    cwd = os.getcwd()
    t_run = time.time()
    try:
        dr.Actor = _Rec
        dr.E.LAW_RAN.clear()                        # per-run gate counters (module global in everyday.py)
        os.chdir(EVERYDAY)
        os.makedirs(OUT_ROOT, exist_ok=True)
        kw = {"video": False, "lite": True, "out_root": OUT_ROOT} if "lite" in dr.run.__code__.co_varnames else {"video": False}
        if params.get("verbose"):
            summ = dr.run(sp, **kw)
        else:
            with contextlib.redirect_stdout(log):
                summ = dr.run(sp, **kw)
    finally:
        dr.Actor = Orig
        os.chdir(cwd)
    run_s = time.time() - t_run
    run_dir = os.path.dirname(summ["choreo"])
    shutil.copy(sp, os.path.join(run_dir, "runtime_script.json"))
    shutil.rmtree(tmpd, ignore_errors=True)
    ch = json.load(open(summ["choreo"], encoding="utf-8"))
    nF = int(ch["frames"])
    actors, end_marks, gait = {}, {}, {}
    for a in ch["actors"]:
        aid = a["id"]
        if aid not in movers:
            continue
        pel = [j[0] for j in a["joints"]]            # joints per frame = [LowerTorso, Head, LeftHand, RightFoot] heads, world
        X = made.get(aid)
        yaw = float(X.T.at("yaw", nF - 1, sc["marks"][aid][2])) if X is not None else None
        prof, _, _ = _body(bodies[aid])
        actors[aid] = {"profile": prof, "choreo_profile": a["profile"], "rot": a["rot"], "loc": a["loc"],
                       "pelvis_world": pel, "face": a.get("face")}
        end_marks[aid] = _end_mark(pel[-1], yaw)
        if X is not None:
            gait[aid] = {k: v for k, v in (X.__dict__.get("_gait") or {}).items()}
            if X.__dict__.get("_stop"):
                gait[aid]["stop"] = X.__dict__["_stop"]
    gm = {}
    try:
        gm = json.load(open(os.path.join(run_dir, "gate_manifest.json"), encoding="utf-8"))
    except Exception:
        pass
    fails = {k: v["fails"] for k, v in (gm.get("laws") or {}).items() if v.get("verdict") == "FAIL" and not k.startswith("CAM-")}
    events = [dict(e) for e in (ch.get("fx") or [])]
    report = {"runner": "everyday/drama.py run(video=False), in-process", "run_dir": run_dir, "script": sc,
              "frames_flagged": summ.get("frames_flagged"), "code_counts": summ.get("code_counts"), "end_codes": summ.get("end_codes"),
              "worst": summ.get("worst"), "gait": gait, "gate_manifest": gm, "law_fails_non_camera": fails,
              "camera_codes": summ.get("camera_codes"), "rules_stamp": summ.get("rules_stamp"),
              "timing_s": {"runner": round(run_s, 2), "resolve": round(time.time() - t_all, 2), "runner_solve": summ.get("time_s_solve")},
              "drawings": (ch.get("timing") or {}).get("drawings"),
              "start_marks_applied": True, "start_marks_given": start_marks, "movers": movers,
              "parked": [k for k in ("A", "B") if k not in movers],
              "runner_log_tail": log.getvalue()[-4000:]}
    tree = dr._tree_hash()
    try:
        rel = json.load(open(os.path.join(EVERYDAY, "releases", "LATEST.json"), encoding="utf-8"))
    except Exception:
        rel = {}
    rel_id = rel.get("release_id") if rel.get("tree_hash") == tree else None
    report["drama_tree"] = tree; report["drama_release"] = rel_id
    label = LABEL + " [%s%s] tree %s%s" % (block_id, (" as " + requested) if requested != block_id else "", tree,
                                         (" (" + rel_id + ")") if rel_id else " UNRELEASED")
    sub = None
    if requested in GUARD_IDS:
        sub = requested
        label = "SUBSTITUTE for %s: stand hold at the marks (everyday has NO guard pose; blend into guard downstream) - " % requested + label
    if fails or summ.get("end_codes"):
        label += " CHECK FAIL: " + ", ".join("%s x%d" % (k, v) for k, v in sorted(fails.items())) + \
                 ((" end_codes %d" % len(summ["end_codes"])) if summ.get("end_codes") else "")
    return {"id": ("stand.hold_v1" if sub else block_id), "source": "everyday", "substitute_for": sub, "fps": int(ch["fps"]), "frames": nF,
            "actors": actors, "contacts": _contacts(run_dir), "events": events, "end_marks": end_marks, "report": report, "label": label}


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("block_id"); ap.add_argument("--a", default="darkness_v1.7e"); ap.add_argument("--b", default="shadow_v1.7e")
    ap.add_argument("--params", default="{}"); ap.add_argument("--marks", default="null")
    a = ap.parse_args()
    blk = resolve(a.block_id, json.loads(a.params), {"A": a.a, "B": a.b}, json.loads(a.marks))
    print(json.dumps({k: blk[k] for k in ("id", "frames", "end_marks", "label")}, indent=1))
    print(json.dumps(blk["report"]["timing_s"]))
