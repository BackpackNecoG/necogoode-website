#!/usr/bin/env python3
"""Fill defender.reaction_move_id in interaction events by target region + force class, and write the reaction lookup table."""
import json, gzip, glob, os
LIB = "/workspace/ga64/lib"
def load(p):
    return json.load(gzip.open(p, "rt", encoding="utf-8")) if p.endswith(".gz") else json.load(open(p, encoding="utf-8"))
def dump(d, p):
    data = json.dumps(d, separators=(",", ":")).encode()
    if p.endswith(".gz"):
        with gzip.GzipFile(p, "wb", compresslevel=9, mtime=0) as f: f.write(data)
    else: open(p, "wb").write(data)
paths = {}
moves = {}
for p in glob.glob(f"{LIB}/moves/*"):
    m = load(p); moves[m["move_id"]] = m; paths[m["move_id"]] = p

TABLE = {
  "head": {"light": "move.mocap.kimodo_flinch_head_s1", "medium": "move.mocap.kimodo_hit_react_head_s1", "heavy": "move.mocap.kimodo_heavy_stagger_s1"},
  "body": {"light": "move.mocap.kimodo_flinch_body_s1", "medium": "move.mocap.kimodo_hit_react_body_s1", "heavy": "move.mocap.kimodo_stagger_s1"},
  "legs": {"light": "move.mocap.kimodo_hit_react_legs_s3", "medium": "move.mocap.kimodo_hit_react_legs_s3", "heavy": "move.mocap.keyframes_proc_react_fall_swept_down"},
  "block": {"light": "move.mocap.kimodo_block_high_s1", "medium": "move.mocap.kimodo_block_high_s1", "heavy": "move.mocap.kimodo_block_high_s2"},
}
for grp in TABLE.values():
    for k, v in grp.items(): assert v in moves, v

def region_group(tr):
    t = str(tr or "").lower()
    if any(k in t for k in ("head", "nose", "face", "jaw", "chin", "temple")): return "head"
    if any(k in t for k in ("leg", "shin", "knee", "thigh", "foot")): return "legs"
    return "body"

n = 0
for mid, m in moves.items():
    if mid.startswith("move.capture.react_get_up"):
        m["scene_role"] = "transition"; m["intent"]["action"] = "getup"
    if mid.startswith("move.capture.guard_block"):
        m["scene_role"] = "reaction"  # a block is a defensive reaction, not idle filler
    changed = mid.startswith("move.capture.react_get_up")
    for ev in m.get("interaction_events", []):
        sel = ev["defender"]["reaction_selector"]
        if sel.get("outcome") in ("miss", "evaded"):
            ev["defender"]["reaction_move_id"] = None
            ev["defender"]["reaction_group"] = "none_evaded"
            n += 1; changed = True
            continue
        grp = "block" if sel.get("outcome") == "block" else region_group(sel.get("target_region"))
        fc = sel.get("force_class") or "medium"
        ev["defender"]["reaction_move_id"] = TABLE[grp][fc]
        ev["defender"]["reaction_group"] = grp
        n += 1; changed = True
    if changed: dump(m, paths[mid])
json.dump({"description": "Defender reaction chosen by target region group and force class; the reaction starts on the attacker's contact frame.",
           "force_classes": {"light": "effector speed < 2.0 H/s at contact", "medium": "2.0-4.0 H/s", "heavy": ">= 4.0 H/s", "unknown_speed": "medium"},
           "table": TABLE}, open(f"{LIB}/scene_authoring/reaction_table.json", "w"), indent=1)
print("events assigned", n)
