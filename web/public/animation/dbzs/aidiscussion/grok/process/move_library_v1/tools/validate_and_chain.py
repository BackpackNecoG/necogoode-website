#!/usr/bin/env python3
import json, gzip, glob, os, math, collections, sys
import numpy as np
from jsonschema import Draft202012Validator
LIB = "/workspace/ga64/lib"
def load(p):
    return json.load(gzip.open(p, "rt", encoding="utf-8")) if p.endswith(".gz") else json.load(open(p, encoding="utf-8"))
schema = json.load(open(f"{LIB}/fight_frame_schema.json"))
V = Draft202012Validator(schema)
paths = sorted(glob.glob(f"{LIB}/moves/*"))
moves, p_of = [], {}
val = []
for p in paths:
    m = load(p); moves.append(m); p_of[m["move_id"]] = "moves/" + os.path.basename(p)
    errs = [e.message[:200] for e in V.iter_errors(m)]
    val.append({"move_id": m["move_id"], "file": p_of[m["move_id"]], "class": m["quality_class"], "frames": m["frame_count"], "pass": not errs, "errors": errs})

def can_chain(a, b):
    ep, sp, ec = a["end_relative_pose"], b["start_relative_pose"], b["entry_conditions"]
    reasons = []
    if ep["posture"] not in ec["postures"] and b["layer_mode"] == "base":
        reasons.append(f"posture {ep['posture']} not in {ec['postures']}")
    if ep["stance"] not in ec["stances"] and "any" not in ec["stances"]:
        reasons.append(f"stance {ep['stance']} not in {ec['stances']}")
    pmin, pmax = ec["pelvis_height_range_H"]
    if not (pmin - 0.05 <= ep["pelvis_height_H"] <= pmax + 0.05) and abs(ep["pelvis_height_H"] - sp["pelvis_height_H"]) > 0.15:
        reasons.append("pelvis")
    if abs(ep["torso_yaw_deg"] - sp["torso_yaw_deg"]) > ec["max_yaw_delta_deg"]:
        reasons.append("yaw")
    if ep["opponent_distance_H"] is not None and sp["opponent_distance_H"] is not None:
        dmin, dmax = ec["distance_range_H"]
        if not (dmin - 0.15 <= ep["opponent_distance_H"] <= dmax + 0.15):
            reasons.append("dist")
    return not reasons

LIMBS = ["hand_l", "hand_r", "elbow_l", "elbow_r", "foot_l", "foot_r", "knee_l", "knee_r"]
def body_frame(ls):
    """Limb positions expressed in the pelvis body frame: up = pelvis->head is not stored; use feet/hip line.
    left axis = foot_l - foot_r projected horizontally; up = +z; forward = left x up. Falls back to clip axes."""
    L = ls["limbs"]
    if "foot_l" in L and "foot_r" in L:
        v = np.array(L["foot_l"]["pos_rel_pelvis_H"]) - np.array(L["foot_r"]["pos_rel_pelvis_H"])
        v[2] = 0
        if np.linalg.norm(v) > 0.05:
            left = v / np.linalg.norm(v)
            up = np.array([0, 0, 1.0])
            fwd = np.cross(left, up)
            R = np.stack([left, fwd, up], axis=1)  # columns
            return R
    return np.eye(3)

def limb_vec(ls):
    R = body_frame(ls)
    out = []
    for k in LIMBS:
        if k in ls["limbs"]:
            out.append(R.T @ np.array(ls["limbs"][k]["pos_rel_pelvis_H"]))
        else:
            out.append(None)
    return out

N = len(moves)
exit_lv, entry_lv, exit_w, entry_w = [], [], [], []
for m in moves:
    xs, es = m["exit_state"].get("limb_state"), m["entry_state"].get("limb_state")
    exit_lv.append(limb_vec(xs) if xs else None); entry_lv.append(limb_vec(es) if es else None)
    exit_w.append(xs["weight_side"] if xs else None); entry_w.append(es["weight_side"] if es else None)

def limb_gap(i, j):
    a, b = exit_lv[i], entry_lv[j]
    if a is None or b is None: return None
    ds = [float(np.linalg.norm(x - y)) for x, y in zip(a, b) if x is not None and y is not None]
    if len(ds) < 4: return None
    return float(np.mean(ds)), float(np.max(ds)), len(ds)

THRESH_MEAN = float(sys.argv[1]) if len(sys.argv) > 1 else 0.15
base_ok = limb_ok = 0
total = 0
base_only = limb_fail_given_base = 0
limb_pass_base_fail = 0
no_limb_pairs = 0
gaps_base = []
weight_mismatch = 0
mat_base = np.zeros((N, N), bool)
for i in range(N):
    for j in range(N):
        if i == j: continue
        total += 1
        b = can_chain(moves[i], moves[j])
        mat_base[i, j] = b
        g = limb_gap(i, j)
        if b:
            base_ok += 1
            if g is None:
                no_limb_pairs += 1
                limb_ok += 1  # no limb data: keep the base decision
            else:
                gaps_base.append(g[0])
                if g[0] <= THRESH_MEAN:
                    limb_ok += 1
                else:
                    limb_fail_given_base += 1
                if exit_w[i] in ("left", "right") and entry_w[j] in ("left", "right") and exit_w[i] != entry_w[j]:
                    weight_mismatch += 1
        else:
            if g is not None and g[0] <= THRESH_MEAN:
                limb_pass_base_fail += 1
res = {"moves": N, "ordered_pairs": total, "base_compatible": base_ok, "limb_aware_compatible": limb_ok,
       "base_compatible_but_limb_gap_too_large": limb_fail_given_base, "base_compatible_without_limb_data_kept": no_limb_pairs,
       "limb_threshold_mean_H": THRESH_MEAN, "weight_side_mismatch_among_base_compatible": weight_mismatch,
       "limb_gap_mean_percentiles_among_base_compatible": {str(p): round(float(np.percentile(gaps_base, p)), 4) for p in (10, 25, 50, 75, 90)} if gaps_base else {}}
sweep = {}
for t in (0.08, 0.10, 0.12, 0.15, 0.20, 0.25, 0.30):
    c = 0
    for i in range(N):
        for j in range(N):
            if i == j or not mat_base[i, j]: continue
            g = limb_gap(i, j)
            if g is None or g[0] <= t: c += 1
    sweep[str(t)] = c
res["limb_aware_compatible_by_threshold"] = sweep
json.dump(res, open("/workspace/ga64/chain_results.json", "w"), indent=1)
json.dump(val, open("/workspace/ga64/validation_rows.json", "w"))
print(json.dumps(res, indent=1))
print("validation", sum(v["pass"] for v in val), "/", len(val))
for v in val:
    if not v["pass"]: print("FAIL", v["move_id"], v["errors"][:2])
