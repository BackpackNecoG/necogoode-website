#!/usr/bin/env python3
"""Build filler pools, named sequences, the example scene_script, and resolve it into per-actor move chains."""
import json, gzip, glob, os, sys, collections
LIB = "/workspace/ga64/lib"
M = f"{LIB}/moves"
def load(p):
    return json.load(gzip.open(p, "rt", encoding="utf-8")) if p.endswith(".gz") else json.load(open(p, encoding="utf-8"))
files = sorted(glob.glob(f"{M}/*"))
moves, path_of = {}, {}
for f in files:
    m = load(f); moves[m["move_id"]] = m; path_of[m["move_id"]] = "moves/" + os.path.basename(f)

def can_chain(a, b):
    ep, sp, ec = a["end_relative_pose"], b["start_relative_pose"], b["entry_conditions"]
    reasons = []
    if ep["posture"] not in ec["postures"] and b["layer_mode"] == "base":
        reasons.append(f"posture {ep['posture']} not in {ec['postures']}")
    if ep["stance"] not in ec["stances"] and "any" not in ec["stances"]:
        reasons.append(f"stance {ep['stance']} not in {ec['stances']}")
    pmin, pmax = ec["pelvis_height_range_H"]
    if not (pmin - 0.05 <= ep["pelvis_height_H"] <= pmax + 0.05) and abs(ep["pelvis_height_H"] - sp["pelvis_height_H"]) > 0.15:
        reasons.append(f"pelvis {ep['pelvis_height_H']}H vs [{pmin},{pmax}]H")
    yaw_d = abs(ep["torso_yaw_deg"] - sp["torso_yaw_deg"])
    if yaw_d > ec["max_yaw_delta_deg"]:
        reasons.append(f"yaw delta {yaw_d:.1f}deg > {ec['max_yaw_delta_deg']}deg")
    if ep["opponent_distance_H"] is not None and sp["opponent_distance_H"] is not None:
        dmin, dmax = ec["distance_range_H"]
        if not (dmin - 0.15 <= ep["opponent_distance_H"] <= dmax + 0.15):
            reasons.append(f"dist {ep['opponent_distance_H']}H outside [{dmin},{dmax}]H")
    return (len(reasons) == 0, reasons)

def blend_frames(a, b):
    """Blend window grows with the pose gap between a's exit and b's entry (2..8 frames at 24 fps)."""
    gap = abs(a["end_relative_pose"]["pelvis_height_H"] - b["start_relative_pose"]["pelvis_height_H"])
    va, vb = a["exit_state"].get("root_speed_H_s") or 0.0, b["entry_state"].get("root_speed_H_s") or 0.0
    return int(max(2, min(8, round(3 + gap * 10 + abs(va - vb) * 2))))

def dense(m):
    return m["quality_class"] == "A" and m["bones_per_frame"] and m["bones_per_frame"][0]["sample_kind"] == "dense_frame" and len(m["bones_per_frame"][0]["actors"][sorted(m["bones_per_frame"][0]["actors"])[0]]["bones"]) > 0


import numpy as _np
LIMBS = ["hand_l", "hand_r", "elbow_l", "elbow_r", "foot_l", "foot_r", "knee_l", "knee_r"]
LIMB_THRESH = 0.25
def _body_frame(ls):
    L = ls["limbs"]
    if "foot_l" in L and "foot_r" in L:
        v = _np.array(L["foot_l"]["pos_rel_pelvis_H"]) - _np.array(L["foot_r"]["pos_rel_pelvis_H"])
        v[2] = 0
        if _np.linalg.norm(v) > 0.05:
            left = v / _np.linalg.norm(v); up = _np.array([0, 0, 1.0]); fwd = _np.cross(left, up)
            return _np.stack([left, fwd, up], axis=1)
    return _np.eye(3)
def limb_gap(a, b):
    xa, eb = a["exit_state"].get("limb_state"), b["entry_state"].get("limb_state")
    if not xa or not eb: return None
    Ra, Rb = _body_frame(xa), _body_frame(eb)
    ds = [float(_np.linalg.norm(Ra.T @ _np.array(xa["limbs"][k]["pos_rel_pelvis_H"]) - Rb.T @ _np.array(eb["limbs"][k]["pos_rel_pelvis_H"]))) for k in LIMBS if k in xa["limbs"] and k in eb["limbs"]]
    return sum(ds) / len(ds) if len(ds) >= 4 else None
def limb_ok(a, b):
    g = limb_gap(a, b)
    return g is None or g <= LIMB_THRESH
_base_can_chain = can_chain
def can_chain(a, b):
    ok, rs = _base_can_chain(a, b)
    if ok and not limb_ok(a, b):
        return False, [f"limb gap {limb_gap(a, b):.3f}H > {LIMB_THRESH}H"]
    return ok, rs

# ---------- filler pool ----------
members = []
for mid, m in sorted(moves.items()):
    if m["scene_role"] != "filler": continue
    t = (mid + " " + " ".join(m["tags"])).lower()
    if m["intent"]["action"] == "dodge": cat = "dodge_evade"
    elif "circle" in t or "footwork" in t or "shuffle" in t: cat = "footwork"
    elif "taunt" in t or "beckon" in t: cat = "taunt"
    elif "crouch" in t: cat = "crouch"
    elif "guard" in t or "stance" in t or "idle" in t: cat = "guard_idle"
    else: cat = "misc_filler"
    members.append({"move_id": mid, "category": cat, "weight": 1.0 if m.get("quality") != "catalogue_rejected" else 0.5,
                     "dense_motion": dense(m), "quality": m.get("quality", "ok"),
                     "entry_state": m["entry_state"], "exit_state": m["exit_state"]})
pool = {"schema_version": "filler_pool_v0.1", "pool_id": "filler.fight_default",
        "description": "In-between activity for fight scenes: guard idles, circling/footwork, stance shifts, taunts, slips and sways. The planner fills gaps between scripted beats from this pool, choosing members whose entry matches the previous exit and whose exit matches the next entry, and avoids repeating a member within the no-repeat window.",
        "selection": {"max_fillers_per_gap": 2, "no_repeat_window": 3, "prefer_dense_motion": True, "must_chain_from_previous": True, "must_chain_into_next": True,
                       "category_weights": {"guard_idle": 1.0, "footwork": 0.9, "dodge_evade": 0.6, "taunt": 0.3, "crouch": 0.2, "misc_filler": 0.3}},
        "members": members}
os.makedirs(f"{LIB}/scene_authoring", exist_ok=True)
json.dump(pool, open(f"{LIB}/scene_authoring/filler_pool_fight_default.json", "w"), indent=1)

# ---------- named sequence (saved combo) ----------
seq_steps_ids = ["move.strike.lead_jab_layer_v1", "move.strike.rear_cross_layer_v1", "move.clinch.rising_knee_roundtrip_v1"]
seq = {"schema_version": "named_sequence_v0.1", "sequence_id": "seq.jab_cross_clinch_knee",
       "names": ["jab cross clinch knee", "the clinch combo", "clinch combo from the left"],
       "description": "Saved combo: lead jab, rear cross, then the clinch rising knee proven in the UE 5.8 round-trip test.",
       "steps": []}
for i, mid in enumerate(seq_steps_ids):
    st = {"move_id": mid, "actor": "attacker", "partner_move_id": None, "start_offset_frames": 0}
    st["blend_in_frames"] = 0 if i == 0 else blend_frames(moves[seq_steps_ids[i-1]], moves[mid])
    st["blend_out_frames"] = 4
    seq["steps"].append(st)
json.dump(seq, open(f"{LIB}/scene_authoring/named_sequence_jab_cross_clinch_knee.json", "w"), indent=1)

# ---------- example scene script ----------
scene = {"schema_version": "scene_script_v0.1", "scene_id": "scene.dark_shadow_trade_punches_cross_face_stagger",
         "description": "Dark and Shadow trade punches, Shadow lands a cross to the face, Dark staggers. Filler action is inserted between beats by the planner.",
         "fps": 24, "cast": {"Dark": {"side": "left", "start": "guard"}, "Shadow": {"side": "right", "start": "guard"}},
         "filler_policy": {"pool_id": "filler.fight_default", "max_fillers_per_gap": 2, "no_repeat_window": 3},
         "beats": [
             {"beat_id": "b0", "text": "Dark and Shadow face off in guard", "actor": "both", "kind": "filler", "intent": {"action": "idle"}},
             {"beat_id": "b1", "text": "They trade punches", "actor": "both", "kind": "exchange", "intent": {"action": "strike", "strike_type": "punch"}, "outcome": "mixed", "filler_before": 1},
             {"beat_id": "b2", "text": "Shadow lands a cross to the face", "actor": "Shadow", "target_actor": "Dark", "kind": "beat", "intent": {"action": "strike", "strike_type": "cross", "target": "head", "direction": "straight"}, "outcome": "hit", "filler_before": 1},
             {"beat_id": "b3", "text": "Dark staggers", "actor": "Dark", "kind": "reaction", "intent": {"action": "reaction", "direction": "backward"}, "filler_before": 0},
             {"beat_id": "b4", "text": "Both reset to guard", "actor": "both", "kind": "filler", "intent": {"action": "idle"}, "filler_before": 1}
         ]}
json.dump(scene, open(f"{LIB}/scene_authoring/scene_script_example_trade_punches.json", "w"), indent=1)

# ---------- planner ----------
def score(m, intent):
    s = 0
    it = m["intent"]
    if intent.get("strike_type") and it.get("strike_type") == intent["strike_type"]: s += 5
    if intent.get("strike_type") == "punch" and it.get("action") == "strike" and it.get("strike_type") in ("punch", "jab", "cross"): s += 3
    if intent.get("action") and it.get("action") == intent["action"]: s += 2
    if intent.get("target") and it.get("target") == intent["target"]: s += 2
    if intent.get("direction") and it.get("direction") == intent["direction"]: s += 1
    if dense(m): s += 2
    if m.get("quality") == "catalogue_rejected": s -= 3
    if m["layer_mode"] != "base": s -= 1
    if m["contact"] is None and intent.get("action") == "strike": s -= 2
    return s

def pick(intent, role_ok, prev, nxt=None, exclude=()):
    best = None
    for mid, m in sorted(moves.items()):
        if mid in exclude or m["scene_role"] not in role_ok: continue
        if prev is not None and not can_chain(prev, m)[0]: continue
        if nxt is not None and not can_chain(m, nxt)[0]: continue
        sc = score(m, intent)
        if best is None or sc > best[0]: best = (sc, mid)
    return best[1] if best else None

def pick_beat_pair(intent, role_ok, prevs):
    """Pick a beat that both actors can enter from their previous move."""
    best = None
    for mid, m in sorted(moves.items()):
        if m["scene_role"] not in role_ok: continue
        if any(p is not None and not can_chain(p, m)[0] for p in prevs): continue
        sc = score(m, intent)
        if best is None or sc > best[0]: best = (sc, mid)
    return best[1] if best else None

tracks = {"Dark": [], "Shadow": []}
last = {"Dark": None, "Shadow": None}
used_fillers = []
log = []
def add(actor, mid, role, beat_id):
    tracks[actor].append({"move_id": mid, "role": role, "beat_id": beat_id})
    last[actor] = moves[mid]

def add_filler(actor, nxt_move, beat_id):
    cands = []
    for mem in members:
        m = moves[mem["move_id"]]
        if mem["move_id"] in used_fillers[-3:]: continue
        if last[actor] is not None and not can_chain(last[actor], m)[0]: continue
        if nxt_move is not None and not can_chain(m, nxt_move)[0]: continue
        w = pool["selection"]["category_weights"].get(mem["category"], 0.3) * mem["weight"] + (1.0 if mem["dense_motion"] else 0.0)
        if m["frame_count"] > 36: w -= 2.0   # keep filler short so beats stay readable
        if m["frame_count"] > 60: w -= 2.0
        cands.append((w, mem["move_id"]))
    if not cands: return None
    cands.sort(key=lambda x: (-x[0], x[1]))
    mid = cands[0][1]
    used_fillers.append(mid)
    add(actor, mid, "filler", beat_id)
    return mid

ok = True
for beat in scene["beats"]:
    bid, kind = beat["beat_id"], beat["kind"]
    if kind == "filler":
        for a in ("Dark", "Shadow"):
            if last[a] is None:
                mid = pick({"action": "idle"}, {"filler"}, None)
                # prefer a guard
                guards = [mm["move_id"] for mm in members if mm["category"] == "guard_idle" and mm["dense_motion"] and mm["quality"] == "ok"]
                mid = sorted(guards)[0]
                add(a, mid, "filler", bid); used_fillers.append(mid)
            else:
                if beat.get("filler_before"):
                    pass
                add_filler(a, None, bid)
        continue
    if kind == "exchange":
        # trade: Dark punches, Shadow punches (alternating), each preceded by filler
        for a, b in (("Dark", "Shadow"), ("Shadow", "Dark")):
            nxt = None
            for x in (a, b):
                if beat.get("filler_before"):
                    add_filler(x, None, bid)
            pa = pick_beat_pair({"action": "strike", "strike_type": "jab" if a == "Dark" else "punch"}, {"beat"}, [last[a]])
            add(a, pa, "beat", bid)
            # partner reacts/defends with filler guard
            add_filler(b, None, bid)
        continue
    if kind == "beat":
        a, b = beat["actor"], beat["target_actor"]
        for x in (a, b):
            if beat.get("filler_before"):
                add_filler(x, None, bid)
        mid = pick(beat["intent"], {"beat"}, last[a])
        add(a, mid, "beat", bid)
        continue
    if kind == "reaction":
        a = beat["actor"]
        mid = pick(beat["intent"], {"reaction"}, last[a])
        add(a, mid, "reaction", bid)
        other = "Shadow" if a == "Dark" else "Dark"
        add_filler(other, None, bid)
        continue

# timing
res_tracks = {}
for actor, items in tracks.items():
    t = 0; out = []
    for i, it in enumerate(items):
        m = moves[it["move_id"]]
        blend = 0 if i == 0 else blend_frames(moves[items[i-1]["move_id"]], m)
        start = max(0, t - blend)
        end = start + m["frame_count"] - 1
        cg = start + m["contact"]["frame"] if m.get("contact") else None
        out.append({**it, "file": path_of[it["move_id"]], "start_frame": start, "end_frame": end, "blend_in_frames": blend, "contact_global_frame": cg,
                    "contact": m.get("contact")})
        t = end + 1
    res_tracks[actor] = out

# align b2: Shadow's cross contact should coincide with Dark's reaction start (hit lands, then stagger)
b2 = [x for x in res_tracks["Shadow"] if x["beat_id"] == "b2" and x["role"] == "beat"]
b3 = [x for x in res_tracks["Dark"] if x["beat_id"] == "b3"]
align = None
if b2 and b3 and b2[0]["contact_global_frame"] is not None:
    hit = b2[0]["contact_global_frame"]
    shift = hit - b3[0]["start_frame"]
    align = {"shadow_cross_contact_global_frame": hit, "dark_stagger_start_before": b3[0]["start_frame"], "shift_frames": shift}
    if shift != 0:
        idx = res_tracks["Dark"].index(b3[0])
        for x in res_tracks["Dark"][idx:]:
            x["start_frame"] += shift; x["end_frame"] += shift
            if x["contact_global_frame"] is not None: x["contact_global_frame"] += shift
        align["dark_stagger_start_after"] = b3[0]["start_frame"]

# fill any timeline gap on a track (e.g. the defender waiting for the attacker's contact) with filler
gap_inserts = []
for actor, items in res_tracks.items():
    i = 1
    while i < len(items):
        prev, cur = items[i-1], items[i]
        gap = cur["start_frame"] - (prev["end_frame"] + 1)
        if gap > 2:
            best = None
            for mem in members:
                m = moves[mem["move_id"]]
                if not mem["dense_motion"] or mem["quality"] != "ok": continue
                if not can_chain(moves[prev["move_id"]], m)[0] or not can_chain(m, moves[cur["move_id"]])[0]: continue
                cover = m["frame_count"]
                sc = -abs(cover - gap) - (0 if mem["category"] == "guard_idle" else 5)
                if best is None or sc > best[0]: best = (sc, mem["move_id"])
            if best:
                fm = moves[best[1]]
                ins = {"move_id": best[1], "role": "filler", "beat_id": cur["beat_id"], "file": path_of[best[1]],
                       "start_frame": prev["end_frame"] + 1 - 2, "end_frame": prev["end_frame"] + 1 - 2 + fm["frame_count"] - 1,
                       "blend_in_frames": 2, "contact_global_frame": None, "contact": None, "gap_fill": True}
                items.insert(i, ins)
                gap_inserts.append({"actor": actor, "move_id": best[1], "gap_frames": gap})
        i += 1

# validate chains
chain_checks = []
for actor, items in res_tracks.items():
    for i in range(len(items) - 1):
        okc, rs = can_chain(moves[items[i]["move_id"]], moves[items[i+1]["move_id"]])
        chain_checks.append({"actor": actor, "from": items[i]["move_id"], "to": items[i+1]["move_id"], "compatible": okc, "reasons": rs})
resolution = {"schema_version": "scene_resolution_v0.1", "scene_id": scene["scene_id"], "fps": 24, "tracks": res_tracks,
              "contact_alignment": align, "gap_fill_inserts": gap_inserts, "chain_checks": chain_checks,
              "all_chains_compatible": all(c["compatible"] for c in chain_checks)}
json.dump(resolution, open(f"{LIB}/scene_authoring/scene_resolution_example_trade_punches.json", "w"), indent=1)
for actor, items in res_tracks.items():
    print(actor)
    for x in items:
        print(f"   {x['start_frame']:4d}-{x['end_frame']:4d} {x['role']:8s} {x['beat_id']} {x['move_id']} contact@{x['contact_global_frame']}")
print("align", align)
print("chains", len(chain_checks), "ok", sum(c["compatible"] for c in chain_checks))
for c in chain_checks:
    if not c["compatible"]: print(c)
print("pool members", len(members), collections.Counter(m["category"] for m in members))
