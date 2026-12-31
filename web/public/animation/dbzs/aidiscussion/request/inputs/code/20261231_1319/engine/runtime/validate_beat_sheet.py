"""validate_beat_sheet.py: checks a beat sheet (beat_sheet/1) against beat_sheet_schema.json + block_registry.json.

Roundtable 2026-12-31 for engine-lead's runtime (SCHEMA.md). CPU only, no AI, stdlib only (a minimal schema walker; jsonschema is
used if installed). Every check has an ID and a CANARY: `--canaries` plants one fault per check into a copy of the sheet and
proves the check fires. A check that cannot fire on its canary is reported BROKEN, which fails the run (not-run = FAIL).

Usage:
  python validate_beat_sheet.py scenes/exchange_v60.json             # report + exit 1 on any ERROR
  python validate_beat_sheet.py scenes/exchange_v60.json --table     # + the component-existence table
  python validate_beat_sheet.py scenes/exchange_v60.json --canaries  # + prove every check fires
  python validate_beat_sheet.py scene.json --json out.json           # machine-readable result
Library use (compile.py):  from validate_beat_sheet import validate; res = validate(sheet)  ->  {"ok", "errors", "warnings", "table", "screen_frames"}
"""
import argparse, copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.dirname(os.path.dirname(HERE))
SCHEMA_PATH = os.path.join(HERE, "beat_sheet_schema.json")
REGISTRY_PATH = os.path.join(HERE, "block_registry.json")
CATALOGUE_PATH = os.path.join(STUDIO, "choreographer", "library_catalogue.json")

CHECKS = {
    "V01": "schema: the sheet matches beat_sheet_schema.json",
    "V02": "actor refs: every beat/target/fx actor is declared",
    "V03": "block ids: every block_id / substitute is in the registry (or clip:<catalogue id>)",
    "V04": "runnable: a not-runnable block (spec/missing) carries a runnable, labelled substitute",
    "V05": "params: the resolved block's required params are present",
    "V06": "frames: beats, events, shots, pace, grade, fx lie inside the scene",
    "V07": "outcome: the outcome is allowed for the requested block",
    "V08": "layers: no two beats of one actor own the same body part at the same time (base+base, overlay∩overlay)",
    "V09": "arity: pair blocks use 'X+Y'; single blocks one actor",
    "V10": "camera: shots tile the scene; no cut inside a launch/contact/reaction phrase",
    "V11": "grade: trio shape (instant in, ease 6-8 screen f, value >= 0.4, reset at cut) and it ends before the next cut",
    "V12": "dependencies: 'after' and event refs resolve; no cycles",
    "V13": "pace: remaps don't overlap; declared screen_frames == computed (±2 f)",
    "V14": "pairing (warn): a landed strike has a reaction on its target; a miss has an evasion",
    "V15": "overlay: as_overlay only on blocks with overlay_parts (warn while the adapter's decomposition is unverified)",
    "V16": "drawing clock: no cut splits a drawing (a cut inside a timing-on-N span lies on its N-frame grid)",
    "V17": "environment causality: one fracture beat per breakable set piece; crack/flash bound once per contact event",
    "V18": "ids: beat, event and shot ids are unique",
    "V19": "info: v0 compiler absorption (a strike absorbs the target's overlapping reaction; the rock absorbs driven_back; a standalone reaction is held)",
}


def _load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


# ---------- minimal JSON-schema walker (subset used by beat_sheet_schema.json) ----------
def _schema_errors(inst, sch, root, path="$"):
    errs = []
    if "$ref" in sch:
        ref = sch["$ref"].split("/")[-1]
        return _schema_errors(inst, root["$defs"][ref], root, path)
    if "oneOf" in sch:
        ok = [s for s in sch["oneOf"] if not _schema_errors(inst, s, root, path)]
        return [] if len(ok) == 1 else [f"{path}: matches {len(ok)} of oneOf"]
    t = sch.get("type")
    tmap = {"object": dict, "array": list, "string": str, "boolean": bool, "number": (int, float), "integer": int}
    if t and not (isinstance(inst, tmap[t]) and not (t in ("number", "integer") and isinstance(inst, bool))):
        return [f"{path}: expected {t}"]
    if "const" in sch and inst != sch["const"]:
        errs.append(f"{path}: must be {sch['const']!r}")
    if "enum" in sch and inst not in sch["enum"]:
        errs.append(f"{path}: {inst!r} not in {sch['enum']}")
    if isinstance(inst, (int, float)) and not isinstance(inst, bool):
        if "minimum" in sch and inst < sch["minimum"]: errs.append(f"{path}: < {sch['minimum']}")
        if "maximum" in sch and inst > sch["maximum"]: errs.append(f"{path}: > {sch['maximum']}")
        if "exclusiveMinimum" in sch and inst <= sch["exclusiveMinimum"]: errs.append(f"{path}: <= {sch['exclusiveMinimum']}")
    if isinstance(inst, str):
        if "minLength" in sch and len(inst) < sch["minLength"]: errs.append(f"{path}: shorter than {sch['minLength']}")
        if "pattern" in sch:
            import re
            if not re.match(sch["pattern"], inst): errs.append(f"{path}: {inst!r} !~ {sch['pattern']}")
    if isinstance(inst, dict):
        for k in sch.get("required", []):
            if k not in inst: errs.append(f"{path}: missing '{k}'")
        props = sch.get("properties", {})
        for k, v in inst.items():
            if k in props: errs += _schema_errors(v, props[k], root, f"{path}.{k}")
            elif sch.get("additionalProperties") is False: errs.append(f"{path}: unknown field '{k}'")
    if isinstance(inst, list):
        if "minItems" in sch and len(inst) < sch["minItems"]: errs.append(f"{path}: fewer than {sch['minItems']} items")
        if "maxItems" in sch and len(inst) > sch["maxItems"]: errs.append(f"{path}: more than {sch['maxItems']} items")
        if "items" in sch:
            for i, v in enumerate(inst): errs += _schema_errors(v, sch["items"], root, f"{path}[{i}]")
    return errs


# ---------- registry ----------
class Registry:
    def __init__(self, reg, catalogue_ids):
        self.reg = reg
        self.blocks = reg["blocks"]
        self.alias = {a: k for k, b in self.blocks.items() for a in b.get("aliases", [])}
        self.clips = catalogue_ids
        self.runnable = set(reg.get("runnable_status", ["golden", "engine", "prototype", "library"]))

    def get(self, bid):
        if bid is None:
            return None
        if bid.startswith("clip:"):
            if self.clips is not None and bid[5:] not in self.clips:
                return None
            return {"adapter": "fight", "status": "library", "owns": list(self.reg["body_parts"]), "mode": "base",
                    "outcomes": ["land", "miss", "block", "clash", "none"], "phrase": True, "actors": 1,
                    "params": {"required": [], "optional": []}, "nearest": [], "id": bid}
        k = bid if bid in self.blocks else self.alias.get(bid)
        if k is None:
            return None
        b = dict(self.blocks[k]); b["id"] = k
        return b


def _actors_of(beat):
    return [a for a in beat["actor"].split("+") if a]


def _frame(v):
    return v if isinstance(v, int) else (v or {}).get("est", 0)


def screen_map(sheet):
    """per-source-frame screen durations: 1 each, remaps scale by 1/speed (linear ramps), holds add frames."""
    n = sheet["scene"]["duration"]
    d = [1.0] * n
    for p in sheet.get("pace", []):
        if p["kind"] == "remap":
            t0, t1 = p["t0"], p["t1"]
            s0 = p.get("speed", p.get("speed_from", 1.0)); s1 = p.get("speed", p.get("speed_to", s0))
            L = max(1, t1 - t0)
            for f in range(max(0, t0), min(n, t1)):
                u = (f - t0 + 0.5) / L
                d[f] = 1.0 / (s0 + (s1 - s0) * u)
    holds = {}
    for p in sheet.get("pace", []):
        if p["kind"] == "hold":
            f = _frame(p["at"])
            if 0 <= f < n:
                d[f] += p["frames"]; holds[f] = holds.get(f, 0) + p["frames"]
    cum = [0.0] * (n + 1)
    for f in range(n):
        cum[f + 1] = cum[f] + d[f]
    return d, cum, holds


def validate(sheet, registry=None, catalogue_ids=None, schema=None):
    E, W = [], []
    err = lambda cid, msg: E.append({"check": cid, "msg": msg})
    warn = lambda cid, msg: W.append({"check": cid, "msg": msg})
    schema = schema or _load(SCHEMA_PATH)
    if registry is None:
        if catalogue_ids is None and os.path.exists(CATALOGUE_PATH):
            catalogue_ids = {m.get("id") for m in _load(CATALOGUE_PATH).get("moves", [])}
        registry = Registry(_load(REGISTRY_PATH), catalogue_ids)

    # V01 schema
    try:
        import jsonschema  # noqa
        v = jsonschema.Draft202012Validator(schema)
        for e in v.iter_errors(sheet):
            err("V01", f"{'/'.join(map(str, e.path))}: {e.message}")
    except ImportError:
        for m in _schema_errors(sheet, schema, schema):
            err("V01", m)
    if any(e["check"] == "V01" for e in E):
        return {"ok": False, "errors": E, "warnings": W, "table": [], "screen_frames": None}

    sc = sheet["scene"]; N = sc["duration"]
    actors = {a["id"]: a for a in sheet["actors"]}
    beats = sheet["beats"]; bmap = {b["id"]: b for b in beats}
    events = {e["id"]: e for e in sheet.get("events", [])}

    # V02 actors
    for b in beats:
        for a in _actors_of(b):
            if a not in actors: err("V02", f"beat {b['id']}: unknown actor '{a}'")
        t = b.get("target")
        if t and t["actor"] not in actors and t["actor"] != "self": err("V02", f"beat {b['id']}: unknown target actor '{t['actor']}'")
    for x in sheet.get("fx", []):
        if x.get("actor") and x["actor"] not in actors: err("V02", f"fx {x['kind']}@{_frame(x['at'])}: unknown actor '{x['actor']}'")

    # V03/V04/V05/V07/V09/V15 per beat; resolve the block actually run
    table, resolved = [], {}
    for b in beats:
        req = registry.get(b["block_id"])
        if req is None:
            err("V03", f"beat {b['id']}: block '{b['block_id']}' not in the registry/catalogue"); continue
        sub = b.get("substitute"); run, label = req, None
        if sub:
            s = registry.get(sub["block_id"])
            if s is None:
                err("V03", f"beat {b['id']}: substitute '{sub['block_id']}' not in the registry/catalogue"); continue
            if req["status"] in registry.runnable:
                warn("V04", f"beat {b['id']}: substitute given for a runnable block '{b['block_id']}' ({req['status']})")
            run, label = s, sub["label"]
        if req["status"] not in registry.runnable and not sub:
            err("V04", f"beat {b['id']}: '{b['block_id']}' is {req['status'].upper()} and has no substitute "
                       f"(nearest: {', '.join(req.get('nearest', [])) or 'none'})")
        if sub and run["status"] not in registry.runnable:
            err("V04", f"beat {b['id']}: substitute '{sub['block_id']}' is itself {run['status']}")
        params = dict(b.get("params", {})); params.update((sub or {}).get("params", {}) if sub else {})
        for p in run["params"]["required"]:
            if p not in params and not (p == "contact_event" and b.get("after")):
                err("V05", f"beat {b['id']}: '{run['id']}' needs param '{p}'")
        oc = b.get("outcome", "none")
        if oc not in req["outcomes"]:
            err("V07", f"beat {b['id']}: outcome '{oc}' not allowed for '{req['id']}' ({req['outcomes']})")
        n_act = len(_actors_of(b))
        if req.get("actors", 1) == 2 and n_act != 2: err("V09", f"beat {b['id']}: pair block '{req['id']}' needs 'X+Y'")
        if req.get("actors", 1) == 1 and n_act != 1: err("V09", f"beat {b['id']}: single-actor block '{req['id']}' given {n_act} actors")
        as_ov = (sub or {}).get("as_overlay", b.get("as_overlay", False)) if sub else b.get("as_overlay", False)
        if as_ov and not run.get("overlay_parts"):
            err("V15", f"beat {b['id']}: as_overlay but '{run['id']}' has no overlay_parts")
        elif as_ov and not run.get("overlay_verified", False):
            warn("V15", f"beat {b['id']}: '{run['id']}' as an arms-only overlay is UNVERIFIED (the adapter must implement and test the decomposition)")
        elif as_ov and run.get("overlay_contact") == "unsolved" and b.get("outcome") in ("land", "block", "clash"):
            warn("V15", f"beat {b['id']}: outcome '{b.get('outcome')}' on an overlay whose contact is NOT solved (rotations copied onto the base pose): the hit is unverified; label it")
        owns, mode = (run.get("overlay_parts", []), "overlay") if as_ov else (run["owns"], run["mode"])
        resolved[b["id"]] = {"run": run, "req": req, "owns": owns, "mode": mode, "label": label}
        table.append({"beat": b["id"], "block": b["block_id"], "status": req["status"],
                      "runs_as": run["id"] if sub else b["block_id"], "runs_status": run["status"],
                      "label": label or ("PROTOTYPE" if req["status"] == "prototype" else ""), "adapter": run["adapter"]})

    # V06 frames
    for b in beats:
        if b["t0"] + b["frames"] > N: err("V06", f"beat {b['id']}: ends at {b['t0'] + b['frames']} > duration {N}")
    for e in sheet.get("events", []):
        if not 0 <= e["at"] < N: err("V06", f"event {e['id']}: at {e['at']} outside 0..{N}")
    for s in sheet.get("camera", []):
        if s["t1"] > N or s["t0"] >= s["t1"]: err("V06", f"shot {s['id']}: bad range {s['t0']}-{s['t1']}")
    for p in sheet.get("pace", []):
        lo, hi = (_frame(p["at"]), _frame(p["at"]) + 1) if p["kind"] == "hold" else (p.get("t0", 0), p.get("t1", 0))
        if p["kind"] != "hold" and ("t0" not in p or "t1" not in p): err("V06", f"pace {p['kind']}: needs t0/t1")
        elif not (0 <= lo < hi <= N): err("V06", f"pace {p['kind']} {lo}-{hi}: outside 0..{N}")
        if p["kind"] == "remap" and not ("speed" in p or ("speed_from" in p and "speed_to" in p)):
            err("V06", f"pace remap {p.get('t0')}-{p.get('t1')}: needs speed or speed_from+speed_to")
        if p["kind"] == "timing" and "on" not in p: err("V06", f"pace timing {p.get('t0')}-{p.get('t1')}: needs 'on'")
        if p["kind"] == "hold" and "frames" not in p: err("V06", f"pace hold @{lo}: needs 'frames'")
    for g in sheet.get("grade", []):
        if not 0 <= _frame(g["at"]) < N: err("V06", f"grade @{_frame(g['at'])}: outside scene")
    for x in sheet.get("fx", []):
        if not 0 <= _frame(x["at"]) < N: err("V06", f"fx {x['kind']} @{_frame(x['at'])}: outside scene")

    # V08 layers
    by_actor = {}
    for b in beats:
        if b["id"] not in resolved: continue
        for a in _actors_of(b): by_actor.setdefault(a, []).append(b)
    for a, bl in by_actor.items():
        for i in range(len(bl)):
            for j in range(i + 1, len(bl)):
                x, y = bl[i], bl[j]
                if x["t0"] < y["t0"] + y["frames"] and y["t0"] < x["t0"] + x["frames"]:
                    rx, ry = resolved[x["id"]], resolved[y["id"]]
                    if rx["mode"] == "base" and ry["mode"] == "base" and rx["owns"] and ry["owns"]:
                        err("V08", f"actor {a}: base beats '{x['id']}' and '{y['id']}' overlap in time")
                    elif rx["mode"] == ry["mode"] == "overlay":
                        common = set(rx["owns"]) & set(ry["owns"])
                        if common: err("V08", f"actor {a}: overlays '{x['id']}' and '{y['id']}' both own {sorted(common)}")

    # V12 dependencies (after + event refs), cycle check
    for b in beats:
        af = b.get("after")
        if af:
            if af["beat"] not in bmap: err("V12", f"beat {b['id']}: after unknown beat '{af['beat']}'")
            elif af["at"] == "contact" and bmap[af["beat"]].get("outcome", "none") not in ("land", "block", "clash"):
                err("V12", f"beat {b['id']}: after contact of '{af['beat']}', which has no contact outcome")
            else:
                ref = bmap[af["beat"]]
                if af["at"] == "contact":
                    cands = [e["at"] for e in sheet.get("events", []) if e.get("beat") == ref["id"] and e["kind"] in ("contact", "anchor")]
                else:
                    cands = [ref["t0"] if af["at"] == "start" else ref["t0"] + ref["frames"]]
                starts = [c + af.get("offset", 0) for c in cands]
                if af["at"] == "contact" and not cands:
                    err("V12", f"beat {b['id']}: after contact of '{ref['id']}', which has no contact event")
                elif starts and not any(b["t0"] <= x < b["t0"] + b["frames"] for x in starts):
                    err("V12", f"beat {b['id']}: its dependent start {starts} is outside its window {b['t0']}-{b['t0'] + b['frames']} (e.g. a roll before its contact)")
    seen, stack = set(), set()
    def visit(k):
        if k in stack: err("V12", f"dependency cycle through '{k}'"); return
        if k in seen or k not in bmap: return
        stack.add(k); af = bmap[k].get("after")
        if af: visit(af["beat"])
        stack.discard(k); seen.add(k)
    for k in bmap: visit(k)
    refs = [("grade", g["at"]) for g in sheet.get("grade", [])] + [("fx", x["at"]) for x in sheet.get("fx", [])] + \
           [("pace", p["at"]) for p in sheet.get("pace", []) if p["kind"] == "hold"]
    for kind, at in refs:
        if isinstance(at, dict) and at["event"] not in events:
            err("V12", f"{kind} refers to unknown event '{at['event']}'")
    for e in sheet.get("events", []):
        if e.get("beat"):
            if e["beat"] not in bmap: err("V12", f"event {e['id']}: unknown beat '{e['beat']}'")
            else:
                b = bmap[e["beat"]]
                if not b["t0"] <= e["at"] < b["t0"] + b["frames"]:
                    warn("V12", f"event {e['id']} @{e['at']} lies outside its beat '{b['id']}' {b['t0']}-{b['t0'] + b['frames']}")

    # V10 camera
    shots = sorted(sheet.get("camera", []), key=lambda s: s["t0"])
    cuts = []
    if shots:
        if shots[0]["t0"] != 0: err("V10", f"camera starts at {shots[0]['t0']}, not 0")
        if shots[-1]["t1"] != N: err("V10", f"camera ends at {shots[-1]['t1']}, not {N}")
        for s, t in zip(shots, shots[1:]):
            if s["t1"] != t["t0"]: err("V10", f"camera gap/overlap between {s['id']} ({s['t1']}) and {t['id']} ({t['t0']})")
            cuts.append(t["t0"])
        for c in cuts:
            for b in beats:
                r = resolved.get(b["id"])
                if r and r["req"].get("phrase") and b["t0"] < c < b["t0"] + b["frames"]:
                    err("V10", f"cut at f{c} lies inside phrase beat '{b['id']}' ({b['t0']}-{b['t0'] + b['frames']})")

    # V13 pace + screen length
    rm = sorted([p for p in sheet.get("pace", []) if p["kind"] == "remap"], key=lambda p: p["t0"])
    for p, q in zip(rm, rm[1:]):
        if q["t0"] < p["t1"]: err("V13", f"remaps {p['t0']}-{p['t1']} and {q['t0']}-{q['t1']} overlap")
    tm = sorted([p for p in sheet.get("pace", []) if p["kind"] == "timing"], key=lambda p: p["t0"])
    for p, q in zip(tm, tm[1:]):
        if q["t0"] < p["t1"]: err("V13", f"timings {p['t0']}-{p['t1']} and {q['t0']}-{q['t1']} overlap")
    d, cum, holds = screen_map(sheet)
    screen = round(cum[N])
    if "screen_frames" in sc and abs(sc["screen_frames"] - screen) > 2:
        err("V13", f"declared screen_frames {sc['screen_frames']} != computed {screen}")

    # V13b timing coverage: timing spans tile [0, N)
    if tm:
        pos = 0
        for p in tm:
            if p["t0"] != pos: err("V13", f"timing spans leave a gap/overlap at f{pos} (next starts f{p['t0']})")
            pos = max(pos, p["t1"])
        if pos != N: err("V13", f"timing spans end at f{pos}, not {N}")

    # V16 drawing clock
    for c in cuts:
        for p in tm:
            if p["t0"] < c < p["t1"] and (c - p["t0"]) % p["on"]:
                err("V16", f"cut at f{c} splits a drawing (timing on {p['on']}s from f{p['t0']})")

    # V17 environment causality
    frac = {}
    for b in beats:
        if b["block_id"] == "environment.rock_fracture_v1":
            frac.setdefault(b["actor"], []).append(b["id"])
    for a, ids in frac.items():
        if len(ids) > 1: err("V17", f"set piece '{a}' has {len(ids)} fracture beats {ids} (one collision, one trigger)")
    seen_fx = {}
    for x in sheet.get("fx", []):
        if x["kind"] in ("crack",) and isinstance(x["at"], dict):
            k = (x["kind"], x["at"]["event"]); seen_fx[k] = seen_fx.get(k, 0) + 1
    for (k, ev), n in seen_fx.items():
        if n > 1: err("V17", f"fx '{k}' bound {n} times to event '{ev}' (fires once per contact)")

    # V18 unique ids
    for kind, lst in (("event", sheet.get("events", [])), ("shot", sheet.get("camera", []))):
        ids = [x["id"] for x in lst]
        for d_ in sorted({i for i in ids if ids.count(i) > 1}): err("V18", f"duplicate {kind} id '{d_}'")
    if len(bmap) != len(beats):
        ids = [b["id"] for b in beats]
        for d_ in sorted({i for i in ids if ids.count(i) > 1}): err("V18", f"duplicate beat id '{d_}'")

    # V11 grade
    for g in sheet.get("grade", []):
        f = _frame(g["at"])
        if g["param"] == "saturation":
            if g.get("value", 1) < 0.4: err("V11", f"grade @{f}: saturation {g['value']} below 0.4 (max 60 % desat)")
            if g.get("instant_in") is not True: err("V11", f"grade @{f}: must be instant_in (trio decision)")
            eo = g.get("ease_out", 0)
            if not 6 <= eo <= 8: err("V11", f"grade @{f}: ease_out {eo} not in 6-8 screen frames")
            if g.get("reset_at_cut") is not True: err("V11", f"grade @{f}: reset_at_cut must be true")
            nxt = [c for c in cuts if c > f]
            if nxt:
                end = cum[f] + 1 + max(g.get("hold", 0), holds.get(f, 0)) + eo
                if end > cum[nxt[0]] + 1e-6:
                    err("V11", f"grade @{f}: ends at screen {end:.1f} after the cut f{nxt[0]} (screen {cum[nxt[0]]:.1f})")

    # V19 (info) v0 compiler absorption, so the sheet author knows which beats will not render as written
    for b in beats:
        if b["block_id"].startswith(("face.reaction", "react.roll")):
            for y in beats:
                is_ov = y.get("as_overlay") or (y.get("substitute") or {}).get("as_overlay")
                if y is not b and not is_ov and y["block_id"].startswith(("punch.", "combo.", "kick.", "strike.", "slap.")) and y.get("outcome") in ("land", "block") \
                        and y["t0"] < b["t0"] + b["frames"] and b["t0"] < y["t0"] + y["frames"] and (y.get("target") or {}).get("actor") in _actors_of(b):
                    warn("V19", f"beat {b['id']}: absorbed by strike '{y['id']}' in v0 (strikegen builds the reaction)"); break
            else:
                warn("V19", f"beat {b['id']}: standalone reaction, HELD + labelled in v0")
        if b["block_id"].startswith("react.driven_back"):
            if any(y["block_id"].startswith("environment.rock") and y["t0"] < b["t0"] + b["frames"] and b["t0"] < y["t0"] + y["frames"] for y in beats):
                warn("V19", f"beat {b['id']}: absorbed by the rock segment in v0 (the fight segment does the push)")

    # V14 pairing (warnings)
    for b in beats:
        r = resolved.get(b["id"])
        if not r or not b["block_id"].startswith(("punch.", "kick.", "slap.", "combo.", "strike.")): continue
        tgt = (b.get("target") or {}).get("actor"); oc = b.get("outcome")
        if not tgt: continue
        win = lambda y: y["t0"] < b["t0"] + b["frames"] + 6 and b["t0"] <= y["t0"] + y["frames"]
        others = [y for y in beats if tgt in _actors_of(y) and y["id"] != b["id"] and win(y)]
        if oc == "land" and not any(y["block_id"].startswith(("face.reaction", "react.", "posture.downed", "pose.")) for y in others):
            warn("V14", f"beat {b['id']}: lands on {tgt} with no reaction beat")
        if oc == "miss" and not any(y["block_id"].startswith(("head.", "dodge.")) for y in others):
            warn("V14", f"beat {b['id']}: misses {tgt} with no evasion beat (a miss must be earned by clearance)")

    return {"ok": not E, "errors": E, "warnings": W, "table": table, "screen_frames": screen}


# ---------- canaries: one planted fault per check; the check must fire ----------
def _first(sheet, pred):
    return next(b for b in sheet["beats"] if pred(b))


def canaries(sheet):
    def c01(s): s["scene"]["fps"] = 25
    def c02(s): s["beats"][0]["actor"] = "Nobody"
    def c03(s): s["beats"][0]["block_id"] = "punch.does_not_exist_v9"
    def c04(s):
        b = _first(s, lambda b: b.get("substitute")); b.pop("substitute")
    def c05(s):
        b = _first(s, lambda b: b["block_id"].startswith("combo.")); b.get("params", {}).pop("pattern", None)
    def c06(s): s["beats"][-1]["frames"] = s["scene"]["duration"]
    def c07(s):
        b = _first(s, lambda b: b["block_id"].startswith("locomotion.")); b["outcome"] = "land"
    def c08(s):
        b = _first(s, lambda b: b["block_id"].startswith("punch.") and not b.get("substitute"))
        s["beats"].append({"id": "canary_overlap", "block_id": "locomotion.walk_v1", "actor": b["actor"], "t0": b["t0"], "frames": b["frames"]})
    def c09(s):
        b = _first(s, lambda b: "+" in b["actor"]); b["actor"] = b["actor"].split("+")[0]
    def c10(s):
        b = _first(s, lambda b: b["block_id"].startswith("punch.") and b["frames"] >= 4)
        cut = b["t0"] + b["frames"] // 2
        sh = _first_shot(s, cut); new = dict(sh); sh["t1"] = cut; new["id"] = sh["id"] + "_canary"; new["t0"] = cut
        s["camera"].append(new)
    def c11(s): s["grade"][0]["ease_out"] = 24
    def c12(s): s["beats"][1]["after"] = {"beat": s["beats"][1]["id"], "at": "start"}
    def c13(s): s["scene"]["screen_frames"] = s["scene"].get("screen_frames", 0) + 50
    def c14(s):
        b = _first(s, lambda b: b.get("outcome") == "miss"); tgt = b["target"]["actor"]
        s["beats"] = [y for y in s["beats"] if not (tgt in y["actor"].split("+") and y["block_id"].startswith(("head.", "dodge.")))
                      and not (tgt in y["actor"].split("+") and (y.get("substitute") or {}).get("block_id", "").startswith("clip:kimodo_dodge"))]
    def c15(s):
        b = _first(s, lambda b: b["block_id"].startswith("locomotion.")); b["as_overlay"] = True
    def c12b(s):
        b = _first(s, lambda b: (b.get("after") or {}).get("at") == "contact")
        ev = [e for e in s["events"] if e.get("beat") == b["after"]["beat"]]
        b["frames"] = max(1, ev[0]["at"] - b["t0"])  # the window now ends before the contact: the roll would start early
    def c16(s):
        p = _first(s, lambda p: p["kind"] == "timing" and p["on"] >= 2 and p["t1"] - p["t0"] > p["on"] + 1) if False else \
            next(p for p in s["pace"] if p["kind"] == "timing" and p["on"] >= 2 and p["t1"] - p["t0"] > p["on"] + 1)
        cut = p["t0"] + 1
        for b in s["beats"]:
            if b["t0"] < cut < b["t0"] + b["frames"] and b["block_id"].startswith(("punch", "combo", "kick", "face", "react", "head", "dodge", "pair", "environment")):
                raise KeyError("site is a phrase")
        sh = _first_shot(s, cut); new = dict(sh); sh["t1"] = cut; new["id"] = sh["id"] + "_c16"; new["t0"] = cut; s["camera"].append(new)
    def c17(s):
        b = _first(s, lambda b: b["block_id"] == "environment.rock_fracture_v1"); nb = dict(b); nb["id"] = b["id"] + "_twice"
        nb["t0"] = b["t0"] + b["frames"]; nb["frames"] = 4; s["beats"].append(nb)
    def c18(s): s["camera"][1]["id"] = s["camera"][0]["id"]
    plant = {"V01": c01, "V02": c02, "V03": c03, "V04": c04, "V05": c05, "V06": c06, "V07": c07, "V08": c08, "V09": c09,
             "V10": c10, "V11": c11, "V12": c12, "V13": c13, "V14": c14, "V15": c15, "V16": c16, "V17": c17, "V18": c18, "V12b": c12b}
    out = {}
    for cid, fn in plant.items():
        s = copy.deepcopy(sheet)
        try:
            fn(s)
        except (StopIteration, IndexError, KeyError) as e:
            out[cid] = f"NOT RUN (no site for the canary in this sheet: {type(e).__name__})"; continue
        r = validate(s)
        hits = [x for x in r["errors"] + r["warnings"] if x["check"] == cid.rstrip("b")]
        out[cid] = "FIRES" if hits else "BROKEN (canary not caught)"
    return out


def _first_shot(s, f):
    return next(sh for sh in s["camera"] if sh["t0"] < f < sh["t1"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sheet")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--canaries", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    sheet = _load(a.sheet)
    r = validate(sheet)
    print(f"beat sheet {sheet.get('scene', {}).get('id')}: {'PASS' if r['ok'] else 'FAIL'}  "
          f"errors {len(r['errors'])}  warnings {len(r['warnings'])}  screen_frames {r['screen_frames']}")
    for e in r["errors"]: print(f"  ERROR {e['check']} {e['msg']}")
    for w in r["warnings"]: print(f"  warn  {w['check']} {w['msg']}")
    if a.table:
        print("\nComponent-existence table:")
        print(f"  {'beat':<22} {'requested block':<34} {'status':<10} {'runs as':<34} {'label'}")
        for t in r["table"]:
            print(f"  {t['beat']:<22} {t['block']:<34} {t['status']:<10} {t['runs_as']:<34} {t['label']}")
    can = None
    if a.canaries:
        can = canaries(sheet)
        print("\nCanaries (each check must fire on its planted fault):")
        for cid, v in can.items(): print(f"  {cid:<4} {v:<40} {CHECKS[cid.rstrip('b')]}")
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({**r, "canaries": can, "checks": CHECKS}, f, indent=1, ensure_ascii=False)
    broken = can and any(not v.startswith("FIRES") for v in can.values())
    sys.exit(0 if r["ok"] and not broken else 1)


if __name__ == "__main__":
    main()
