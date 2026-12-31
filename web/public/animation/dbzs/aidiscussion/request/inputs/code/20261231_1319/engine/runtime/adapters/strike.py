"""engine/runtime/adapters/strike.py - runtime v0 adapter: punch.* / combo.* / kick.front_push_v1 -> Block (SCHEMA.md).

Source (imported in-process, read-only): pose_solver/proto_strikes run_proto.build -> strikegen.generate (closed-form IK + FK on
the measured rigs). Label "PROTOTYPE strikegen".

  resolve(block_id, params, bodies, start_marks) -> Block

params:
  attacker      "A" (default) | "B"   who throws. B attacks = built with the bodies swapped, actors relabelled back to the scene ids.
  fast          True (default): ONE closed-form pass (spec no_aim_refine) + ONE place_check strike_gap measurement per strike.
                False: run_proto's aim refinement (up to CFG impact_refine_iters re-assemblies, each with a place_check world).
                Neither mode runs the subprocess gates (joint law, exact-skin hit_contact, motion_packet): the compiler gates once.
  spec          dict, deep-merged over the library spec (e.g. {"strikes": {"0": {"t0": 8}}} or any top-level key)
  distance, tail, fps, stance, defender_stance   top-level spec overrides (shorthand for spec={...})
  spec_path     use this spec file instead of the table

The block is built in strikegen's own frame (attacker at the origin facing +X); start_marks are NOT applied here: the compiler
moves the block rigidly onto them (SCHEMA.md section 2). report['start_marks_applied'] = False says so.
"""
import copy, json, math, os, sys, time

AS = "C:/AI/Tools/anim-studio"
PROTO = AS + "/pose_solver/proto_strikes"
for _p in (PROTO, AS + "/physics_check", AS + "/pose_solver", AS + "/engine"):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import numpy as np          # noqa: E402
import run_proto as RP      # noqa: E402
import strikegen as SG      # noqa: E402
import choreo_fk as CF      # noqa: E402

LABEL = "PROTOTYPE strikegen"
SPECS = PROTO + "/specs"
# block id -> spec file (library table; ids not listed may also be given as a bare spec move name, e.g. "jab_lead")
SPEC_TABLE = {
    "punch.lead_straight.jab_v1": "merged_v50/jab_lead.json",
    "punch.rear_jab_v1": "merged_v50/jab_rear.json",
    "punch.rear_jab": "merged_v50/jab_rear.json",
    "punch.rear_straight.cross_v1": "merged_v50/cross_grok.json",
    "punch.lead_hook_v1": "merged_v50/hook_lead.json",
    "punch.rear_uppercut_v1": "merged_v50/uppercut_rear.json",
    "uppercut": "merged_v50/uppercut_rear.json",
    "punch.rear_overhand_v1": "merged_v50/overhand_rear.json",
    "combo.jab_alternating": "merged_v50/combo_jab_LRLRL.json",
    "kick.front_push_v1": "kicks_v51/front_kick.json",
    "combo.neco6": "neco_combo/combo6_partial.json",
}
SPEC_KEYS = ("distance", "tail", "fps", "stance", "defender_stance")
RESERVED = {"attacker", "fast", "spec", "spec_path"}


def spec_path_for(block_id, params=None):
    if params and params.get("spec_path"):
        return params["spec_path"]
    rel = SPEC_TABLE.get(block_id)
    if rel is None:
        for sub in ("merged_v50", "kicks_v51", "neco_combo"):
            p = os.path.join(SPECS, sub, block_id + ".json")
            if os.path.exists(p):
                return p
        raise KeyError("strike adapter: no spec for block id %r (table: %s)" % (block_id, sorted(SPEC_TABLE)))
    return os.path.join(SPECS, rel)


def _merge(base, over):
    """deep merge; a dict over a list addresses list items by index ("0", "1", ...)"""
    if isinstance(base, dict) and isinstance(over, dict):
        out = dict(base)
        for k, v in over.items():
            out[k] = _merge(base[k], v) if k in base else copy.deepcopy(v)
        return out
    if isinstance(base, list) and isinstance(over, dict):
        out = list(base)
        for k, v in over.items():
            i = int(k)
            out[i] = _merge(out[i], v)
        return out
    return copy.deepcopy(over)


def load_spec(block_id, params):
    sp = spec_path_for(block_id, params)
    spec = json.load(open(sp, encoding="utf-8"))
    over = {k: params[k] for k in SPEC_KEYS if k in params}
    if params.get("spec"):
        over = _merge(over, params["spec"])
    if over:
        spec = _merge(spec, over)
    return spec, sp, over


def _yaw_deg(fwd):
    """forward(yaw) = (sin yaw, -cos yaw)"""
    return round(math.degrees(math.atan2(float(fwd[0]), -float(fwd[1]))), 2)


def end_mark(actor):
    """world xy of Root, pelvis (LowerTorso head) and yaw from the pelvis forward (LowerTorso rest -Y), last frame, by FK"""
    rj = actor["profile"].get("rest_json") or SG.Body(actor["profile"]["name"]).rig_json
    N = len(actor["rot"]["Root"]) if "Root" in actor["rot"] else len(actor["loc"]["Root"])
    D, H, _ = CF.pose_frames(actor, rj, [N - 1])[0]
    fwd = D["LowerTorso"] @ np.array([0.0, -1.0, 0.0])
    return {"xy": [round(float(H["Root"][0]), 4), round(float(H["Root"][1]), 4)], "yaw_deg": _yaw_deg(fwd),
            "pelvis": [round(float(x), 4) for x in H["LowerTorso"]]}


def resolve(block_id, params, bodies, start_marks=None):
    params = dict(params or {})
    t0 = time.time()
    fast = bool(params.get("fast", True))
    att = params.get("attacker", "A")
    if att not in ("A", "B"):
        raise ValueError("attacker must be 'A' or 'B', got %r" % att)
    dfn = "B" if att == "A" else "A"
    spec, sp, over = load_spec(block_id, params)
    if fast:
        spec["no_aim_refine"] = True                 # run_proto.build: iters = 0 -> one assemble + one strike_gap per strike
    logs = []
    tb = time.time()
    ch, rep = RP.build(spec, bodies[att], bodies[dfn], log=logs.append)
    build_s = time.time() - tb
    # relabel: proto builds attacker = "A", target = "B"; the block keeps the scene's actor ids
    relabel = {"A": att, "B": dfn}
    actors = {}
    end_marks = {}
    for a in ch["actors"]:
        sid = relabel[a["id"]]
        actors[sid] = {"profile": bodies[sid], "choreo_profile": a["profile"], "rot": a["rot"], "loc": a["loc"],
                       "role": "attacker" if sid == att else "defender"}
        end_marks[sid] = end_mark(a)
    band = SG.CFG["impact_band_cm"]
    gaps = rep["impact_refine_cm"][-1] if rep.get("impact_refine_cm") else [None] * len(rep["strikes"])
    contacts, fails = [], []
    for s, g, ik in zip(rep["strikes"], gaps, rep.get("ik_status", [])):
        ok = g is not None and band[0] <= g <= band[1]
        contacts.append({"frame": int(s["impact_frame"]), "attacker": att, "defender": dfn, "effector": s["effector"],
                         "target": s["target"], "kind": "hit" if ok else "miss", "gap_cm": g, "measure": "place_check"})
        if not ok:
            fails.append("strike %s gap %s cm outside impact band %s" % (s["id"], g, band))
        if ik != "ok":
            fails.append("strike %s ik %s" % (s["id"], ik))
    rep = dict(rep)
    rep.update({"mode": "fast" if fast else "refine", "build_s": round(build_s, 2), "resolve_s": round(time.time() - t0, 2),
                "spec_path": sp, "spec_overrides": over, "attacker": att, "bodies": dict(bodies),
                "aim_refine_iters_run": max(0, len(rep.get("impact_refine_cm") or []) - 1),
                "impact_band_cm": band, "check_failures": fails, "log": logs,
                "start_marks_applied": False, "start_marks_given": start_marks,
                "gates_not_run": ["joint_law", "hit_contact exact skin", "place_check body overlap", "joints_fk", "motion_packet"],
                "note": "built in strikegen's own frame (attacker at origin facing +X); compiler places it on start_marks"})
    label = LABEL + (" [fast]" if fast else " [refine]") + ((" CHECK FAIL: " + "; ".join(fails)) if fails else "")
    return {"id": block_id, "source": "strikegen", "substitute_for": None, "fps": int(ch["fps"]), "frames": int(ch["frames"]),
            "actors": actors, "contacts": contacts, "events": list(ch.get("fx") or []), "end_marks": end_marks,
            "report": rep, "label": label}


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("block_id"); ap.add_argument("--a", default="darkness_v1.7e"); ap.add_argument("--b", default="shadow_v1.7e")
    ap.add_argument("--attacker", default="A"); ap.add_argument("--refine", action="store_true")
    a = ap.parse_args()
    blk = resolve(a.block_id, {"attacker": a.attacker, "fast": not a.refine}, {"A": a.a, "B": a.b}, None)
    print(json.dumps({k: blk[k] for k in ("id", "frames", "contacts", "end_marks", "label")}, indent=1))
    print("build_s", blk["report"]["build_s"])
