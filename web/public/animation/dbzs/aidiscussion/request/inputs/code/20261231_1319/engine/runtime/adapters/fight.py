"""runtime adapter: FIGHT-ENGINE library clips + engine segments (engine-lead 2026-12-31; schema engine/runtime/SCHEMA.md).

resolve(block_id, params, bodies, start_marks) -> Block
  - library clips (one actor): the engine's own resolution + posing (choreo_core.clip + Actor, via solo_sweep.pose_cell): reactions,
    knockdowns, get-ups, dodges, dashes. Block ids map to the nearest library clip in CLIPS; a mapped clip that is not the block the
    beat sheet named is returned with substitute_for set (it must be labelled in the render).
  - "segment.choreo": an already built engine choreo (e.g. a fight-engine run with the rock crash + fracture), params {path, f0, f1}.
Placement: blocks come back in their own frame (one actor at the origin, facing the engine's yaw 0); the compiler moves them onto
the scene's marks (SCHEMA.md section 2).
"""
import json, math, os, sys, time
import numpy as np

AS = "C:/AI/Tools/anim-studio"
for p in (AS + "/engine", AS + "/engine/timing", AS + "/choreographer", AS + "/choreographer/tools", AS + "/physics_check", AS + "/engine/moves",
          AS + "/engine/analysis/solo_sweep"):
    if p not in sys.path: sys.path.insert(0, p)

# block id -> (library clip id, is the clip a SUBSTITUTE for the named block?)
# blocks whose meaning IS travel keep the clip's own root travel (solo_sweep root_mode "clip_travel"); the fight engine's choreographer
# owns travel there, the runtime has no choreographer, so without it a dash plays in place
TRAVEL = {"dash", "react.knockback", "react.launched_backwards", "knockdown.fall_back", "knockdown.breakfall"}
CLIPS = {
    "react.hit_head": ("kimodo_hit_react_head_s1", False),
    "react.roll_with_punch_v1": ("kimodo_hit_react_head_s2", True),
    "react.knockback": ("kimodo_launched_backwards_s1", True),
    "react.launched_backwards": ("kimodo_launched_backwards_s1", False),
    "knockdown.fall_back": ("kimodo_knocked_down_s1", False),
    "knockdown.breakfall": ("kimodo_fall_back_breakfall_s1", False),
    "getup": ("kimodo_get_up_s1", False),
    "getup.ground_recovery": ("kimodo_ground_recovery_s1", False),
    "dodge.slip": ("kimodo_dodge_slip_s1", True),
    "dodge.duck": ("kimodo_dodge_duck_s1", True),
    "dodge.lean_back": ("kimodo_dodge_lean_back_s1", True),
    "dash": ("kimodo_dash_forward_s1", False),
}


def _end_marks(ch, aid):
    import choreo_fk, profiles as PR
    A = next(x for x in ch["actors"] if x["id"] == aid); N = int(ch["frames"])
    pr = A.get("profile"); nm = pr.get("name") if isinstance(pr, dict) else pr
    try: rj = PR.get(PR.resolve(nm))["rig_json"]
    except Exception: rj = pr.get("rest_json")
    D, H, T = choreo_fk.pose_frames(A, rj, [N - 1])[0]
    fw = np.asarray(D["LowerTorso"]) @ np.array([0, -1.0, 0]); p = np.asarray(H["LowerTorso"], float)
    return {"xy": [round(float(p[0]), 4), round(float(p[1]), 4)], "pelvis": [round(float(x), 4) for x in p],
            "yaw_deg": round(math.degrees(math.atan2(fw[0], -fw[1])), 2)}       # forward(yaw) = (sin, -cos)


def resolve(block_id, params, bodies, start_marks=None):
    t0 = time.time(); params = dict(params or {}); fps = int(params.get("fps", 24))
    if block_id == "segment.choreo":
        ch = json.load(open(params["path"], encoding="utf-8")); N = int(ch["frames"])
        f0, f1 = int(params.get("f0", 0)), int(params.get("f1", N - 1))
        acts = {}
        for A in ch["actors"]:
            acts[A["id"]] = {"profile": A.get("profile"), "rot": {b: v[f0:f1 + 1] for b, v in A["rot"].items()},
                             "loc": {b: v[f0:f1 + 1] for b, v in A["loc"].items()}}
        contacts = [dict(frame=int(s["screen_frame"]) - f0, attacker=s.get("attacker"), defender=s.get("defender"), effector=s.get("effector"),
                         target=s.get("target"), kind=s.get("kind"), gap_cm=None, measure="none", clip=(s.get("pair") or {}).get("strike"))
                    for s in ch.get("strikes") or [] if f0 <= int(s.get("screen_frame", -1)) <= f1]
        ev = []
        for e in ch.get("fx") or []:
            if isinstance(e.get("frame"), (int, float)) and f0 <= e["frame"] <= f1:
                e2 = dict(e); e2["frame"] = int(e["frame"]) - f0; e2["t"] = float(e2["frame"]); ev.append(e2)
        sub = dict(ch, frames=f1 - f0 + 1)
        sub["actors"] = [dict(A, rot=acts[A["id"]]["rot"], loc=acts[A["id"]]["loc"]) for A in ch["actors"]]
        return {"id": block_id, "source": "fight_engine", "substitute_for": params.get("substitute_for"), "fps": int(ch.get("fps", 24)),
                "frames": f1 - f0 + 1, "actors": acts, "contacts": contacts, "events": ev,
                "end_marks": {a: _end_marks(sub, a) for a in acts}, "report": {"path": params["path"], "frames": [f0, f1], "build_s": round(time.time() - t0, 2),
                "interactions": params.get("interactions")}, "label": params.get("label", "PROTOTYPE fight-engine segment")}
    cid, is_sub = CLIPS.get(block_id, (params.get("clip"), True))
    if not cid: raise KeyError("fight adapter: no clip for block %r (add it to CLIPS or pass params.clip)" % block_id)
    aid = params.get("actor", "A"); body = bodies[aid]
    import solo_sweep as SS
    rm = params.get("root_mode") or ("clip_travel" if block_id in TRAVEL else None)
    ch, c, rig, Aobj, info = SS.pose_cell(cid, body, fps, timing=params.get("timing"), root_mode=rm)
    A = ch["actors"][0]; A["id"] = aid
    blk = {"id": block_id, "source": "fight_clip", "substitute_for": block_id if is_sub else None, "fps": fps, "frames": int(ch["frames"]),
           "actors": {aid: {"profile": A.get("profile"), "rot": A["rot"], "loc": A["loc"]}}, "contacts": [], "events": [],
           "end_marks": {aid: _end_marks(ch, aid)},
           "report": dict(info, clip=cid, build_s=round(time.time() - t0, 2)),
           "label": "PROTOTYPE library clip %s%s" % (cid, " (SUBSTITUTE for %s)" % block_id if is_sub else "")}
    return blk


if __name__ == "__main__":
    b = resolve(sys.argv[1] if len(sys.argv) > 1 else "knockdown.fall_back", {"actor": "B"}, {"A": "darkness_v1.7e", "B": "shadow_v1.7e"})
    print(b["id"], b["source"], b["frames"], b["end_marks"], b["label"], b["report"]["build_s"], "s")
