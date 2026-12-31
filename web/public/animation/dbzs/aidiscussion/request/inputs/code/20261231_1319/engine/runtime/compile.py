"""runtime v0 SCENE COMPILER (engine-lead 2026-12-31; Neco: "querying 3 sources and compiling a script should take seconds").
  python compile.py <scene.json> [--out DIR] [--gates] [--preview]
scene.json:
  {"name": "...", "fps": 24, "cast": {"A": "darkness_v1.7e", "B": "shadow_v1.7e"},
   "start_marks": {"A": {"xy": [-6, 0], "yaw_deg": 90}, "B": {"xy": [6, 0], "yaw_deg": -90}},
   "beats": [ {"id": "b1", "block": "locomotion.walk_run", "params": {...}},                       # one block (1 or 2 actors)
              {"id": "b9", "layers": [{"block": "knockdown.fall_back", "params": {"actor": "B"}},   # parallel single-actor blocks
                                      {"block": "dash", "params": {"actor": "A"}}]} ],
   "cinema": {"shots": [{"id": "C1", "beats": ["b1"], ...post_cinema shot fields...}],
              "pace": [{"beat": "b5", "contact": 0, "hold": 8, ...}], "fx": [{"beat": "b5", "contact": 0, "kind": "dust", "actor": "A", "joint": "lead_foot"}],
              "grade": {"reset_at_cuts": true, "cues": [{"beat": "b11", "contact": 0, "offset": 0, "saturation": 0.4}]}}}
Every block comes from engine/runtime/adapters (strike / everyday / fight). Placement (SCHEMA.md): a block that cannot start from the marks
(built at its own origin) is moved RIGIDLY onto the actors' current pelvises (two-actor: A-B pelvis line + midpoint; one actor: its pelvis +
facing); actors a beat does not move HOLD their last pose. Seams are hard cuts (put them on camera cuts) unless params.blend > 0; every
seam's pelvis jump is reported. Joints by FK; gates ONCE (--gates); camera + pace by post_cinema; CPU preview (--preview).
"""
import copy, importlib.util, json, math, os, sys, time
import numpy as np

AS = "C:/AI/Tools/anim-studio"; HERE = os.path.dirname(os.path.abspath(__file__))
for p in (AS + "/engine", AS + "/engine/timing", AS + "/choreographer", AS + "/choreographer/tools", AS + "/physics_check", HERE):
    if p not in sys.path: sys.path.insert(0, p)
PYV = AS + "/physics_check/venv/Scripts/python.exe"


def _load(name):
    spec = importlib.util.spec_from_file_location("runtime_adapter_" + name, os.path.join(HERE, "adapters", name + ".py"))
    m = importlib.util.module_from_spec(spec); sys.modules["runtime_adapter_" + name] = m; spec.loader.exec_module(m); return m


ROUTE = [("punch.", "strike"), ("combo.", "strike"), ("kick.", "strike"), ("strike.", "strike"),
         ("locomotion.", "everyday"), ("run.", "everyday"), ("walk.", "everyday"), ("gesture.", "everyday"), ("transition.", "everyday"), ("stand.", "everyday"),
         ("react.", "fight"), ("knockdown", "fight"), ("getup", "fight"), ("dodge.", "fight"), ("dash", "fight"), ("segment.", "fight")]
_AD = {}


def adapter(block_id):
    mod = next((m for pre, m in ROUTE if block_id.startswith(pre)), None)
    if mod is None: raise KeyError("no adapter routes block %r" % block_id)
    if mod not in _AD: _AD[mod] = _load(mod)
    return mod, _AD[mod]


def qmul(a, b):
    w1, x1, y1, z1 = a; w2, x2, y2, z2 = b
    return [w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2, w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2]


def rig_of(profile):
    import profiles as PR
    cands = [profile.get(k) for k in ("name", "physics", "id") if profile.get(k)] if isinstance(profile, dict) else [profile]
    for nm in cands:
        try: return PR.get(PR.resolve(nm))["rig_json"]
        except Exception: pass
    if isinstance(profile, dict) and profile.get("rest_json"): return profile["rest_json"]
    raise KeyError("no rig for profile %r" % (profile,))


def pose_pf(actor, profile, f):
    """(pelvis world xyz, forward unit xy) of a block actor at frame f, by FK"""
    import choreo_fk
    A = {"id": "X", "rot": actor["rot"], "loc": actor["loc"], "scale": {}}
    D, H, T = choreo_fk.pose_frames(A, rig_of(profile), [f])[0]
    fw = np.asarray(D["LowerTorso"]) @ np.array([0, -1.0, 0]); fw[2] = 0; fw /= (np.linalg.norm(fw) or 1.0)
    return np.asarray(H["LowerTorso"], float), fw


def transform(actor, yaw, t):
    """rigid move of one block actor: yaw about +Z then translate (Root channel; children follow)"""
    R = np.array([[math.cos(yaw), -math.sin(yaw), 0], [math.sin(yaw), math.cos(yaw), 0], [0, 0, 1.0]]); qy = [math.cos(yaw / 2), 0.0, 0.0, math.sin(yaw / 2)]
    N = len(next(iter(actor["rot"].values())))
    if "Root" not in actor["rot"]: actor["rot"]["Root"] = [[1.0, 0.0, 0.0, 0.0]] * N
    if "Root" not in actor["loc"]: actor["loc"]["Root"] = [[0.0, 0.0, 0.0]] * N
    actor["rot"]["Root"] = [qmul(qy, q) for q in actor["rot"]["Root"]]
    actor["loc"]["Root"] = [(R @ np.asarray(v, float) + np.asarray(t, float)).tolist() for v in actor["loc"]["Root"]]


def place(blk, state, cast):
    """move a block's actors onto the scene state (pelvis + facing per actor); returns the residual per actor (cm)"""
    ids = list(blk["actors"]); res = {}
    if blk.get("_starts_at_marks"): return {a: 0.0 for a in ids}
    if len(ids) == 2:
        pa, _ = pose_pf(blk["actors"]["A"], cast["A"], 0); pb, _ = pose_pf(blk["actors"]["B"], cast["B"], 0)
        qa, qb = state["A"]["pelvis"], state["B"]["pelvis"]
        di, dj = pb - pa, qb - qa; yaw = math.atan2(dj[1], dj[0]) - math.atan2(di[1], di[0])
        R = np.array([[math.cos(yaw), -math.sin(yaw), 0], [math.sin(yaw), math.cos(yaw), 0], [0, 0, 1.0]])
        t = (qa + qb) / 2 - R @ ((pa + pb) / 2); t[2] = 0.0
        for a in ids: transform(blk["actors"][a], yaw, t)
    else:
        a = ids[0]; p0, f0 = pose_pf(blk["actors"][a], cast[a], 0); q0, g0 = state[a]["pelvis"], state[a]["fwd"]
        yaw = math.atan2(g0[1], g0[0]) - math.atan2(f0[1], f0[0])
        R = np.array([[math.cos(yaw), -math.sin(yaw), 0], [math.sin(yaw), math.cos(yaw), 0], [0, 0, 1.0]])
        t = q0 - R @ p0; t[2] = 0.0
        transform(blk["actors"][a], yaw, t)
    for a in ids:
        p, _ = pose_pf(blk["actors"][a], cast[a], 0); res[a] = round(float(np.linalg.norm((p - state[a]["pelvis"])[:2])) * 100, 1)
    return res


def main():
    a = sys.argv[1:]; scene_p = a[0]; T0 = time.time()
    S = json.load(open(scene_p, encoding="utf-8")); cast = S["cast"]; fps = int(S.get("fps", 24))
    out = a[a.index("--out") + 1] if "--out" in a else os.path.join(AS, "engine", "runtime", "runs", "%s_%s" % (S.get("name", "scene"), time.strftime("%H%M%S")))
    os.makedirs(os.path.join(out, "pass1", "final"), exist_ok=True)
    timeline = {aid: {"rot": {}, "loc": {}} for aid in cast}; N = 0
    state = {}; beats_out = []; strikes = []; fx = []; seams = []; times = {}
    for aid, m in (S.get("start_marks") or {}).items():
        y = math.radians(m.get("yaw_deg", 0.0)); state[aid] = {"pelvis": np.array([m["xy"][0], m["xy"][1], 1.0]), "fwd": np.array([math.sin(y), -math.cos(y), 0.0]), "marks": m}
    def append(aid, actor, L):
        tl = timeline[aid]
        for kind in ("rot", "loc"):
            for b, v in actor[kind].items():
                if b not in tl[kind]: tl[kind][b] = ([[1.0, 0.0, 0.0, 0.0]] if kind == "rot" else [[0.0, 0.0, 0.0]]) * N   # new channel: rest before
                tl[kind][b] = tl[kind][b] + list(v[:L])
            for b in tl[kind]:
                if b not in actor[kind]: tl[kind][b] = tl[kind][b] + [(tl[kind][b][-1] if tl[kind][b] else ([1.0, 0, 0, 0] if kind == "rot" else [0, 0, 0]))] * L
    def hold(aid, L):
        tl = timeline[aid]
        for kind in ("rot", "loc"):
            for b in tl[kind]: tl[kind][b] = tl[kind][b] + [tl[kind][b][-1]] * L
    for bt in S["beats"]:
        t_b = time.time(); layers = bt.get("layers") or [{"block": bt["block"], "params": bt.get("params", {})}]
        blks = []
        for ly in layers:
            mod, ad = adapter(ly["block"]); prm = dict(ly.get("params") or {})
            sm = {k: {"xy": [float(v["pelvis"][0]), float(v["pelvis"][1])], "yaw_deg": math.degrees(math.atan2(v["fwd"][0], -v["fwd"][1]))} for k, v in state.items()}
            blk = ad.resolve(ly["block"], prm, cast, sm)
            blk["_starts_at_marks"] = (mod == "everyday")          # the everyday runner starts at the given marks itself
            blks.append(blk)
        L = max(b["frames"] for b in blks)
        moved = set()
        for blk in blks:
            res = place(blk, state, cast) if state else {}
            for aid, actor in blk["actors"].items():
                pad = L - blk["frames"]
                if pad: actor = {k: {b: v + [v[-1]] * pad for b, v in actor[k].items()} for k in ("rot", "loc")}
                append(aid, actor, L); moved.add(aid)
            for c_ in blk.get("contacts") or []:
                strikes.append(dict(attacker=c_.get("attacker"), defender=c_.get("defender"), effector=c_.get("effector"), target=c_.get("target"),
                                    kind=c_.get("kind") or "hit", screen_frame=N + int(c_["frame"]), story_frame=float(N + int(c_["frame"])), beat=bt["id"],
                                    block=blk["id"], gap_cm_block=c_.get("gap_cm"), clip=c_.get("clip")))
            for e in blk.get("events") or []:
                e2 = dict(e); e2["frame"] = N + int(e.get("frame", 0)); e2["t"] = float(e2["frame"]); fx.append(e2)
            seams.append(dict(at_frame=N, beat=bt["id"], block=blk["id"], source=blk["source"], pelvis_jump_cm=res, label=blk.get("label"),
                              substitute_for=blk.get("substitute_for")))
        for aid in cast:
            if aid not in moved and N > 0: hold(aid, L)
            elif aid not in moved: raise ValueError("beat %s: actor %s has no pose yet (the first beat must move every actor)" % (bt["id"], aid))
        beats_out.append(dict(id=bt["id"], f0=N, f1=N + L - 1, blocks=[b["id"] for b in blks], substitutes=[b["id"] for b in blks if b.get("substitute_for")],
                              build_s=round(time.time() - t_b, 1), reports={b["id"]: {k: v for k, v in (b.get("report") or {}).items() if k in ("build_s", "ik_status", "impact_refine_cm", "codes", "label")} for b in blks}))
        N += L
        # state = this beat's last frame (pelvis + facing) per actor
        for aid in cast:
            act = {"rot": {b: [v[-1]] for b, v in timeline[aid]["rot"].items()}, "loc": {b: [v[-1]] for b, v in timeline[aid]["loc"].items()}}
            p, f = pose_pf(act, cast[aid], 0); state[aid] = {"pelvis": p, "fwd": f}
        times[bt["id"]] = beats_out[-1]["build_s"]
    # ---- one choreo
    import profiles as PR
    actors = []
    for aid, prof in cast.items():
        actors.append(dict(id=aid, name=prof, profile={"name": prof}, rot=timeline[aid]["rot"], loc=timeline[aid]["loc"], scale={}, tint=None, aura=None,
                           face=[], face_symbols=[], shape_keys={}, lift=[0.0] * N, joints=[[[0.0, 0.0, 0.0]] * 17 for _ in range(N)]))
    ch = dict(format="choreo_v1", schema="goode-choreo/1", time_base="screen", name="library_showcase", fps=fps, frames=N, res=[1280, 720],
              made=time.strftime("%Y-%m-%d %H:%M:%S"), story=[float(k) for k in range(N)], bones=sorted(set().union(*[set(t["rot"]) for t in timeline.values()])),
              actors=actors, camera=[], shots=[], fx=sorted(fx, key=lambda e: e["frame"]), strikes=strikes, hitstops=[], exceptions=[], contracts=[], props=[],
              beats=[dict(t0=float(b["f0"]), t1=float(b["f1"] + 1), screen0=b["f0"], screen1=b["f1"], label=b["id"] + ": " + "+".join(b["blocks"]), mood="neutral") for b in beats_out],
              arena=S.get("arena") or {"floor_z": 0.0}, baked={"timing": True, "flutter": True, "by": "engine/runtime/compile.py"},
              runtime=dict(by="engine/runtime/compile.py v0", scene=scene_p, cast=cast, beats=beats_out, seams=seams, label="PROTOTYPE runtime v0 (not a counted run)"))
    import hold_separate as HS
    HS.derive_joints(ch, range(N))
    raw = os.path.join(out, "compiled.choreo.json"); json.dump(ch, open(raw, "w", encoding="utf-8"))
    times["assemble"] = round(time.time() - T0 - sum(v for k, v in times.items() if k != "assemble"), 1)
    # ---- cinema spec: beats / contacts -> frames
    cin = S.get("cinema")
    final = os.path.join(out, "pass1", "final", "library_showcase.choreo.json")
    if cin:
        B = {b["id"]: b for b in beats_out}
        def cf(x):
            if "at" in x: return int(x["at"])
            if "offset_in_beat" in x: return B[x["beat"]]["f0"] + int(x["offset_in_beat"])
            ss = [s for s in strikes if s["beat"] == x["beat"]]
            return ss[int(x.get("contact", 0))]["screen_frame"] if ss else B[x["beat"]]["f0"] + int(x.get("offset_in_beat", 0))
        spec = dict(shots=[], pace=[], fx=[], grade=copy.deepcopy(cin.get("grade") or {}))
        for sh in cin["shots"]:
            s2 = {k: v for k, v in sh.items() if k != "beats"}
            s2["f"] = [B[sh["beats"][0]]["f0"], B[sh["beats"][-1]]["f1"]] if "beats" in sh else sh["f"]; spec["shots"].append(s2)
        for p in cin.get("pace") or []: spec["pace"].append(dict({k: v for k, v in p.items() if k not in ("beat", "contact", "offset_in_beat")}, at=cf(p)))
        for e in cin.get("fx") or []: spec["fx"].append(dict({k: v for k, v in e.items() if k not in ("beat", "contact")}, at=cf(e)))
        for g in spec["grade"].get("cues") or []:
            g["at"] = cf(g); g.pop("beat", None); g.pop("contact", None)
        sp = os.path.join(out, "cinema_spec.json"); json.dump(spec, open(sp, "w"), indent=1)
        t_c = time.time()
        import subprocess
        r = subprocess.run([PYV, os.path.join(AS, "engine/analysis/exchange/post_cinema.py"), raw, sp, final], capture_output=True, text=True)
        open(os.path.join(out, "post_cinema.log"), "w").write(r.stdout + r.stderr); times["cinema"] = round(time.time() - t_c, 1)
    else:
        import shutil; shutil.copy(raw, final)
    if "--gates" in a:
        import subprocess; t_g = time.time()
        r = subprocess.run([PYV, os.path.join(AS, "engine/gate_manifest.py"), final], capture_output=True, text=True)
        open(os.path.join(out, "gate_manifest.txt"), "w").write(r.stdout[-6000:] + r.stderr[-3000:]); times["gates"] = round(time.time() - t_g, 1)
    if "--preview" in a:
        import subprocess; t_p = time.time()
        r = subprocess.run([PYV, os.path.join(AS, "choreographer/tools/cpu_preview.py"), os.path.join(out, "pass1"), "--shots", "1-99"], capture_output=True, text=True)
        open(os.path.join(out, "preview.log"), "w").write(r.stdout[-3000:] + r.stderr[-3000:]); times["preview"] = round(time.time() - t_p, 1)
    times["total"] = round(time.time() - T0, 1)
    json.dump(dict(scene=scene_p, out=out, frames=N, beats=beats_out, seams=seams, times=times), open(os.path.join(out, "COMPILE_REPORT.json"), "w"), indent=1, default=str)
    print("COMPILED", out, "frames", N, "times", times)
    for s in seams: print("  seam f%d %s %s jump %s%s" % (s["at_frame"], s["beat"], s["block"], s["pelvis_jump_cm"], (" SUBSTITUTE for " + s["substitute_for"]) if s.get("substitute_for") else ""))


if __name__ == "__main__":
    main()
