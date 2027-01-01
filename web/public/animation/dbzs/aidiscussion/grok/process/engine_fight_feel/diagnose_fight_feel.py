#!/usr/bin/env python3
"""Diagnose fight-feel gaps quantitatively: Golden clips vs engine_both_active (and any compiled scene)."""
import json, math, sys
import numpy as np

H_CM = 172.0
GOLDEN_FILES = [
    "/workspace/aidiscussion-golden/keypoints/clinch_knee_clip1_fullbody_tracks.json",
    "/workspace/aidiscussion-golden/keypoints/sweep_throw_clip2_fullbody_tracks.json",
]

def count_range_transitions(dist_H):
    # States: 0 = clinch (<0.48H), 1 = mid (0.48..0.85H), 2 = far (>0.85H)
    states = [0 if d < 0.48 else (1 if d <= 0.85 else 2) for d in dist_H]
    # Hysteresis: require 4+ consecutive frames to count as a real state change
    cur = states[0]
    trans = 0
    run_s, run_n = cur, 0
    for s in states[1:]:
        if s != cur:
            if s == run_s:
                run_n += 1
            else:
                run_s, run_n = s, 1
            if run_n >= 4:
                cur = s
                trans += 1
                run_n = 0
        else:
            run_n = 0
    return trans

def analyze_golden(path):
    d = json.load(open(path))
    fps = float(d["fps"])
    frames = d["frames"]
    n = len(frames)
    dur = n / fps
    pA = np.array([fr["fighters"]["Dark"]["pelvis_world_H"] for fr in frames], float)
    pB = np.array([fr["fighters"]["Shadow"]["pelvis_world_H"] for fr in frames], float)
    dist = np.abs(pB[:, 0] - pA[:, 0])
    mid = 0.5 * (pA[:, 0] + pB[:, 0])
    mid_spd = np.abs(np.diff(mid)) * fps  # H/s

    skills = d.get("skills", [])
    cfs = sorted([int(s["contact_f"]) for s in skills if s.get("contact_f") is not None])
    gaps = [round((b - a) / fps, 3) for a, b in zip(cfs, cfs[1:])]
    flurry_gaps = sum(1 for g in gaps if g <= 0.55)
    attackers = [s.get("attacker") for s in skills if s.get("contact_f") is not None]
    # Max consecutive strikes by same attacker & trades (handoffs)
    max_combo = cur_c = 0
    prev_a = None
    handoffs = 0
    for a in attackers:
        if a == prev_a:
            cur_c += 1
        else:
            if prev_a is not None: handoffs += 1
            cur_c = 1
            prev_a = a
        max_combo = max(max_combo, cur_c)

    # Hit push & attacker follow-through (over 6 frames after contact)
    pushes_cm, follows_cm = [], []
    for s in skills:
        cf = s.get("contact_f")
        if cf is None or cf + 6 >= n: continue
        att = s.get("attacker", "Dark")
        dfn = "Shadow" if att == "Dark" else "Dark"
        p_att = pA if att == "Dark" else pB
        p_dfn = pB if att == "Dark" else pA
        sign = 1.0 if p_dfn[cf, 0] >= p_att[cf, 0] else -1.0
        pushes_cm.append(float((p_dfn[cf + 6, 0] - p_dfn[cf, 0]) * sign * H_CM))
        follows_cm.append(float((p_att[cf + 6, 0] - p_att[cf, 0]) * sign * H_CM))

    return {
        "id": d["clip_id"],
        "n_frames": n, "fps": fps, "duration_s": round(dur, 2),
        "dist_H": {
            "min": round(float(np.min(dist)), 3),
            "median": round(float(np.median(dist)), 3),
            "max": round(float(np.max(dist)), 3),
            "range": round(float(np.max(dist) - np.min(dist)), 3),
            "std": round(float(np.std(dist)), 3),
            "transitions": count_range_transitions(dist),
        },
        "tempo": {
            "n_contacts": len(cfs),
            "strikes_per_s": round(len(cfs) / dur, 2),
            "gaps_s": gaps,
            "median_gap_s": round(float(np.median(gaps)), 2) if gaps else 0.0,
            "flurry_count_le_0_55s": flurry_gaps,
        },
        "combos_trades": {
            "attackers": attackers,
            "max_combo_len": max_combo,
            "attacker_handoffs": handoffs,
        },
        "travel_momentum": {
            "mid_travel_H_per_s": round(float(np.mean(mid_spd)), 3),
            "mid_span_H": round(float(np.max(mid) - np.min(mid)), 3),
            "median_hit_push_cm": round(float(np.median(pushes_cm)), 1) if pushes_cm else 0.0,
            "median_attacker_follow_cm": round(float(np.median(follows_cm)), 1) if follows_cm else 0.0,
        },
    }

def analyze_compiled(compiled_path, chain_path):
    sc = json.load(open(compiled_path))
    ch = json.load(open(chain_path))
    fps = float(sc["fps"])
    n = int(sc["n_frames"])
    dur = n / fps
    wA = sc["actors"]["A"]["world_bones_cm"]
    wB = sc["actors"]["B"]["world_bones_cm"]
    pA = np.array([f["pelvis"] for f in wA], float) / H_CM
    pB = np.array([f["pelvis"] for f in wB], float) / H_CM
    dist = np.linalg.norm(pB[:, :2] - pA[:, :2], axis=1)
    mid = 0.5 * (pA[:, 0] + pB[:, 0])
    mid_spd = np.abs(np.diff(mid)) * fps
    # Orbit / lateral Y separation excursion
    dy = np.abs(pB[:, 1] - pA[:, 1]) * H_CM

    cfs_meta = ch.get("contact_frames", [])
    cfs = sorted([int(c["global_frame"]) for c in cfs_meta])
    gaps = [round((b - a) / fps, 3) for a, b in zip(cfs, cfs[1:])]
    flurry_gaps = sum(1 for g in gaps if g <= 0.55)
    attackers = [c.get("attacker_slot") for c in cfs_meta]
    max_combo = cur_c = 0
    prev_a = None
    handoffs = 0
    for a in attackers:
        if a == prev_a:
            cur_c += 1
        else:
            if prev_a is not None: handoffs += 1
            cur_c = 1
            prev_a = a
        max_combo = max(max_combo, cur_c)

    pushes_cm, follows_cm, decel_ratios = [], [], []
    for c in cfs_meta:
        cf = int(c["global_frame"])
        if cf < 3 or cf + 6 >= n: continue
        att = c.get("attacker_slot", "A")
        p_att = pA if att == "A" else pB
        p_dfn = pB if att == "A" else pA
        sign = 1.0 if p_dfn[cf, 0] >= p_att[cf, 0] else -1.0
        pushes_cm.append(float((p_dfn[cf + 6, 0] - p_dfn[cf, 0]) * sign * H_CM))
        follows_cm.append(float((p_att[cf + 6, 0] - p_att[cf, 0]) * sign * H_CM))
        # Effector speed pre-contact vs at/post contact (hit-stop decel check)
        w_att = wA if att == "A" else wB
        eff = "hand_r" if "r_" in str(c.get("effector", "")) else ("hand_l" if "l_" in str(c.get("effector", "")) else "hand_r")
        if eff in w_att[cf]:
            v_pre = np.linalg.norm(np.array(w_att[cf][eff]) - np.array(w_att[cf - 2][eff])) / 2.0
            v_post = np.linalg.norm(np.array(w_att[cf + 2][eff]) - np.array(w_att[cf][eff])) / 2.0
            if v_pre > 1e-3:
                decel_ratios.append(round(float(v_post / v_pre), 2))

    # Reaction & defense variety
    rx_moves, def_moves = [], []
    for b in ch.get("beats", []):
        ba = b.get("both_active_fill") or {}
        if ba.get("reaction_move_id"): rx_moves.append(ba["reaction_move_id"])
        if ba.get("pre_contact_move_id"): def_moves.append(ba["pre_contact_move_id"])
    rx_unique = len(set(rx_moves))
    def_unique = len(set(def_moves))

    return {
        "id": sc["scene_id"],
        "n_frames": n, "fps": fps, "duration_s": round(dur, 2),
        "dist_H": {
            "min": round(float(np.min(dist)), 3),
            "median": round(float(np.median(dist)), 3),
            "max": round(float(np.max(dist)), 3),
            "range": round(float(np.max(dist) - np.min(dist)), 3),
            "std": round(float(np.std(dist)), 3),
            "transitions": count_range_transitions(dist),
        },
        "tempo": {
            "n_contacts": len(cfs),
            "strikes_per_s": round(len(cfs) / dur, 2),
            "gaps_s": gaps,
            "median_gap_s": round(float(np.median(gaps)), 2) if gaps else 0.0,
            "flurry_count_le_0_55s": flurry_gaps,
        },
        "combos_trades": {
            "attackers": attackers,
            "max_combo_len": max_combo,
            "attacker_handoffs": handoffs,
        },
        "travel_momentum": {
            "mid_travel_H_per_s": round(float(np.mean(mid_spd)), 3),
            "mid_span_H": round(float(np.max(mid) - np.min(mid)), 3),
            "median_hit_push_cm": round(float(np.median(pushes_cm)), 1) if pushes_cm else 0.0,
            "median_attacker_follow_cm": round(float(np.median(follows_cm)), 1) if follows_cm else 0.0,
        },
        "variety": {
            "rx_total": len(rx_moves), "rx_unique": rx_unique, "rx_moves": rx_moves,
            "pre_total": len(def_moves), "pre_unique": def_unique, "pre_moves": def_moves,
        },
        "hit_weight": {
            "post_to_pre_vel_ratios": decel_ratios,
            "median_decel_ratio": round(float(np.median(decel_ratios)), 2) if decel_ratios else 1.0,
        },
        "orbit_depth": {
            "max_dy_cm": round(float(np.max(dy)), 1),
            "std_dy_cm": round(float(np.std(dy)), 1),
        },
        "activity": ch.get("qa", {}).get("activity", {}),
    }

res = {
    "golden": [analyze_golden(p) for p in GOLDEN_FILES],
    "engine_both_active": analyze_compiled("/workspace/engine-both-active/scene_compiled.json", "/workspace/engine-both-active/resolved_chain.json"),
}
if len(sys.argv) > 2:
    res["new_scene"] = analyze_compiled(sys.argv[1], sys.argv[2])

print(json.dumps(res, indent=2))
json.dump(res, open("/workspace/engine-fight-feel/diagnosis.json", "w"), indent=2)
