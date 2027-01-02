#!/usr/bin/env python3
"""
Rebuilds Golden Clip 1 (clinch_knee_clip1) directly from its own measured 217-frame
pelvis_world_H + joints_rel_H trajectories through our engine's UESkeletonSolver +
reach/15-capsule collision/2-bone contact IK solver (24 fps, exact 1:1 sync).
"""
import json, math, os, sys
import numpy as np

KP_PATH = "/workspace/aidiscussion-golden/keypoints/clinch_knee_clip1_fullbody_tracks.json"
SKEL_PATH = "/workspace/engine-scene-test1/out/skeleton_info.json"
sys.path.insert(0, "/workspace/engine-reach")
import scene_compile as sc

kp = json.load(open(KP_PATH))
fps = int(round(kp.get("fps", 24)))
n_frames = len(kp["frames"])
H_cm = 177.7
h_raw = kp.get("H_stable_px", 299.9)
H_px = float(np.mean(list(h_raw.values()))) if isinstance(h_raw, dict) else float(h_raw)
golden_fill = H_px / 400.0

kp_names = kp["keypoint_names"]
name_idx = {n: i for i, n in enumerate(kp_names)}
f0 = kp["frames"][0]["fighters"]["Dark"]
print("Dark f0 pelvis_world_H:", f0["pelvis_world_H"], "kp_names:", kp_names[:8])
sample_j = f0["joints_rel_H"]
head_y = sample_j[name_idx["nose"]][1]
ank_y = sample_j[name_idx["left_ankle"]][1]
y_up_sign = -1.0 if head_y < ank_y else 1.0
print(f"Detected y_up_sign={y_up_sign} (head_y={head_y:.3f}, ank_y={ank_y:.3f}), golden_fill={golden_fill:.3f}")

def build_3d(fname, slot):
    side_sign = 1.0 if slot == "A" else -1.0
    depth = {
        "nose": 0.0, "left_shoulder": 15.0*side_sign, "right_shoulder": -15.0*side_sign,
        "left_elbow": 18.0*side_sign, "right_elbow": -18.0*side_sign,
        "left_wrist": 14.0*side_sign, "right_wrist": -14.0*side_sign,
        "left_hip": 10.0*side_sign, "right_hip": -10.0*side_sign,
        "left_knee": 12.0*side_sign, "right_knee": -12.0*side_sign,
        "left_ankle": 11.0*side_sign, "right_ankle": -11.0*side_sign,
    }
    jnames = list(depth.keys())
    pel = np.zeros((n_frames, 3), dtype=float)
    J = {j: np.zeros((n_frames, 3), dtype=float) for j in jnames}
    for fi, fr in enumerate(kp["frames"]):
        fd = fr["fighters"][fname]
        pw = fd["pelvis_world_H"]
        px_cm = float(pw[0]) * H_cm
        # Map pelvis vertical coordinate so floor is z=0 and standing pelvis ~95cm
        pz_raw = float(pw[1]) * y_up_sign * H_cm
        pel[fi] = [px_cm, 0.0, pz_raw]
        jrel = fd["joints_rel_H"]
        for j in jnames:
            v = jrel[name_idx[j]] if j in name_idx and name_idx[j] < len(jrel) else [0.0, 0.0]
            J[j][fi] = [px_cm + float(v[0]) * H_cm, depth[j], pz_raw + float(v[1]) * y_up_sign * H_cm]
    # Shift vertical baseline so 15th-percentile lowest ankle sits cleanly on floor (z = 8.5 cm)
    min_anks = np.minimum(J["left_ankle"][:, 2], J["right_ankle"][:, 2])
    floor_shift = 8.5 - float(np.percentile(min_anks, 15))
    pel[:, 2] += floor_shift
    for j in jnames:
        J[j][:, 2] += floor_shift
        # Light 3-frame smoothing to eliminate 2D tracker micro-jitter while keeping crisp motion arcs
        sm = J[j].copy()
        sm[1:-1] = 0.2 * J[j][:-2] + 0.6 * J[j][1:-1] + 0.2 * J[j][2:]
        J[j] = sm
    sm_p = pel.copy()
    sm_p[1:-1] = 0.2 * pel[:-2] + 0.6 * pel[1:-1] + 0.2 * pel[2:]
    return sm_p, J

pelA, JA = build_3d("Dark", "A")
pelB, JB = build_3d("Shadow", "B")
# Center the pair around X=0
mx0 = 0.5 * (float(np.median(pelA[:, 0])) + float(np.median(pelB[:, 0])))
pelA[:, 0] -= mx0; pelB[:, 0] -= mx0
for j in JA: JA[j][:, 0] -= mx0; JB[j][:, 0] -= mx0

# Measure Golden Clip 1 true kinematics
g_bob_H = float(np.std(pelA[:, 2]) / H_cm)
hw = JA["right_wrist"]
hv = np.diff(hw, axis=0) * fps
ha = np.diff(hv, axis=0) * fps
g_jerk = float(np.median(np.linalg.norm(np.diff(ha, axis=0) * fps, axis=1))) / 100.0
print(f"Golden Clip 1 true kinematics: pelvis_bob_std={g_bob_H:.4f}H, median_hand_jerk={g_jerk:.1f} m/s^3, sep_range={(np.max(pelB[:,0]-pelA[:,0])-np.min(pelB[:,0]-pelA[:,0]))/H_cm:.2f}H")

def uvec(a, b, fb):
    v = b - a
    n = float(np.linalg.norm(v))
    return (v / n) if n > 1e-4 else np.array(fb, dtype=float)

timeline = []
for fi in range(n_frames):
    fr = {}
    for slot, pel, J in (("A", pelA, JA), ("B", pelB, JB)):
        fwd = np.array([1.0, 0.0, 0.0]) if slot == "A" else np.array([-1.0, 0.0, 0.0])
        p_cm = pel[fi].copy()
        # Anchor standing pelvis to Quinn rest height (~94cm) + tracked vertical bob (clamped so boots stay grounded on floor)
        p_cm[2] = float(np.clip(93.5 + 0.35 * (p_cm[2] - float(np.median(pel[:, 2]))), 78.0, 102.0))
        sh = 0.5 * (J["left_shoulder"][fi] + J["right_shoulder"][fi])
        torso_d = uvec(pel[fi], sh, [0.0, 0.0, 1.0])
        # Keep head upright and locked onto opponent's eyes (not looking at floor!)
        head_d = uvec(sh, J["nose"][fi], [0.2*fwd[0], 0.0, 0.98])
        head_d = 0.55 * head_d + 0.45 * np.array([0.22 * fwd[0], 0.0, 0.97])
        head_d = head_d / np.linalg.norm(head_d)
        dirs = {
            "pelvis": torso_d,
            "spine_01": torso_d, "spine_02": torso_d, "spine_03": torso_d,
            "spine_04": torso_d, "spine_05": torso_d,
            "neck_01": head_d, "neck_02": head_d, "head": head_d,
            "upperarm_l": uvec(J["left_shoulder"][fi], J["left_elbow"][fi], [0.3*fwd[0], 0.4, -0.8]),
            "lowerarm_l": uvec(J["left_elbow"][fi], J["left_wrist"][fi], [0.8*fwd[0], 0.2, 0.2]),
            "upperarm_r": uvec(J["right_shoulder"][fi], J["right_elbow"][fi], [0.3*fwd[0], -0.4, -0.8]),
            "lowerarm_r": uvec(J["right_elbow"][fi], J["right_wrist"][fi], [0.8*fwd[0], -0.2, 0.2]),
            "thigh_l": uvec(J["left_hip"][fi], J["left_knee"][fi], [0.2*fwd[0], 0.1, -0.95]),
            "calf_l": uvec(J["left_knee"][fi], J["left_ankle"][fi], [-0.1*fwd[0], 0.1, -0.98]),
            "thigh_r": uvec(J["right_hip"][fi], J["right_knee"][fi], [-0.2*fwd[0], -0.1, -0.95]),
            "calf_r": uvec(J["right_knee"][fi], J["right_ankle"][fi], [-0.1*fwd[0], -0.1, -0.98]),
            "foot_l": fwd.copy(), "foot_r": fwd.copy(),
        }
        fr[slot] = {"pelvis_H": p_cm / H_cm, "dirs": dirs}
    # Preserve A < B non-crossing
    if fr["B"]["pelvis_H"][0] - fr["A"]["pelvis_H"][0] < 0.22:
        mx = 0.5 * (fr["A"]["pelvis_H"][0] + fr["B"]["pelvis_H"][0])
        fr["A"]["pelvis_H"][0] = mx - 0.115
        fr["B"]["pelvis_H"][0] = mx + 0.115
    timeline.append(fr)

skel_all = json.load(open(SKEL_PATH))
cast = [
    {"id": "Dark", "slot": "A", "body": "quinn", "skin": "dark_v1", "height_m": 1.777},
    {"id": "Shadow", "slot": "B", "body": "quinn", "skin": "shadow_v1", "height_m": 1.777},
]
solvers = {c["slot"]: sc.UESkeletonSolver(skel_all["quinn"], height_m=1.777) for c in cast}
profiles = {c["slot"]: sc.compute_character_profile(skel_all["quinn"], height_m=1.777, name=c["id"]) for c in cast}
reach_ab = sc.compute_reach_table(profiles["A"], profiles["B"])
reach_ba = sc.compute_reach_table(profiles["B"], profiles["A"])

script_beats = [
    {"beat_id": "g01_approach_clash", "label": "1. Golden Approach & Guard Clash", "move_family": "jab_cross", "spacing_state": "punch"},
    {"beat_id": "g02_collar_clinch", "label": "2. Golden Collar-Tie Clinch", "move_family": "clinch_hug", "spacing_state": "clinch"},
    {"beat_id": "g03_rising_knee", "label": "3. Golden Clinch Rising Knee", "move_family": "knee", "spacing_state": "elbow_knee"},
    {"beat_id": "g04_break_push", "label": "4. Golden Clinch Break & Counter", "move_family": "push", "spacing_state": "elbow_knee"},
]
resolved_beats = [
    {"beat_index": 0, "beat_id": "g01_approach_clash", "label": "1. Golden Approach & Guard Clash", "global_frames": [0, 58], "contact_frame": 42},
    {"beat_index": 1, "beat_id": "g02_collar_clinch", "label": "2. Golden Collar-Tie Clinch", "global_frames": [59, 105], "contact_frame": 82},
    {"beat_index": 2, "beat_id": "g03_rising_knee", "label": "3. Golden Clinch Rising Knee", "global_frames": [106, 165], "contact_frame": 124},
    {"beat_index": 3, "beat_id": "g04_break_push", "label": "4. Golden Clinch Break & Counter", "global_frames": [166, n_frames - 1], "contact_frame": 182},
]
contact_frames = [
    {"global_frame": 42, "beat_id": "g01_approach_clash", "label": "CONTACT: GUARD CLASH", "attacker_slot": "A", "defender_slot": "B", "effector": "r_fist", "target_region": "chest", "kind": "hit"},
    {"global_frame": 82, "beat_id": "g02_collar_clinch", "label": "CONTACT: COLLAR CLINCH", "attacker_slot": "A", "defender_slot": "B", "effector": "r_hand", "target_region": "neck", "kind": "grab"},
    {"global_frame": 124, "beat_id": "g03_rising_knee", "label": "CONTACT: RISING KNEE", "attacker_slot": "A", "defender_slot": "B", "effector": "r_knee", "target_region": "abdomen", "kind": "hit"},
    {"global_frame": 182, "beat_id": "g04_break_push", "label": "CONTACT: BREAK PUSH", "attacker_slot": "B", "defender_slot": "A", "effector": "r_hand", "target_region": "chest", "kind": "hit"},
]

frame_state, contact_exempt = sc.run_final_reach_collision_contact_pass(
    timeline, solvers, profiles, reach_ab, reach_ba,
    contact_frames, resolved_beats, script_beats, fps, H_cm
)

track_bones = ["root"] + sc.SOLVE_ORDER
actors_compiled = {}
world_pos_by_slot = {"A": [], "B": []}
for c in cast:
    slot = c["slot"]
    facing_yaw = -90.0 if slot == "A" else 90.0
    solver = solvers[slot]
    tracks = {bn: {"pos": [], "rot": []} for bn in track_bones if bn in solver.bones}
    for fi in range(n_frames):
        pel_cm = timeline[fi][slot]["pelvis_H"] * H_cm
        lpos, lq, wpos, wq = solver.solve_frame(pel_cm, timeline[fi][slot]["dirs"], facing_yaw)
        world_pos_by_slot[slot].append(wpos)
        for bn in tracks:
            tracks[bn]["pos"].append([round(float(x), 3) for x in lpos[bn]])
            tracks[bn]["rot"].append([round(float(x), 5) for x in lq[bn]])
    key_wb = ["pelvis", "spine_03", "head", "hand_l", "hand_r", "calf_l", "calf_r", "foot_l", "foot_r"]
    w_compact = [{bn: [round(float(wp[bn][0]), 2), round(float(wp[bn][1]), 2), round(float(wp[bn][2]), 2)] for bn in key_wb if bn in wp} for wp in world_pos_by_slot[slot]]
    actors_compiled[slot] = {"id": c["id"], "slot": slot, "body": "quinn", "skin": c["skin"], "tracks": tracks, "world_bones_cm": w_compact}

rc_qa = sc.evaluate_reach_collision_gates(world_pos_by_slot, profiles, reach_ab, reach_ba, contact_frames, resolved_beats, script_beats, frame_state, contact_exempt)
act_qa = sc.measure_activity_qa(world_pos_by_slot, fps)

compiled = {
    "schema_version": "grok_engine_compiled_v1.1",
    "scene_id": "engine_golden_clip1",
    "fps": fps,
    "n_frames": n_frames,
    "duration_s": round(n_frames / float(fps), 3),
    "H_cm": H_cm,
    "cast": cast,
    "character_profiles": profiles,
    "reach_table": {"A_to_B": reach_ab, "B_to_A": reach_ba},
    "beats": resolved_beats,
    "contact_frames": contact_frames,
    "ki_physics": {"projectiles": [], "clashes": [], "hits": [], "explosions": []},
    "qa": {"activity": act_qa, "reach_collision": rc_qa},
    "actors": actors_compiled,
}
json.dump(compiled, open("/workspace/golden-gap/scene_compiled.json", "w"), separators=(",", ":"))
json.dump({
    "golden_fill_median": round(golden_fill, 3),
    "golden_bob_H": round(g_bob_H, 4),
    "golden_hand_jerk_m_s3": round(g_jerk, 1),
    "rc_qa": rc_qa,
    "act_qa": act_qa,
}, open("/workspace/golden-gap/golden_rebuild_metrics.json", "w"), indent=2)
print("Compiled engine_golden_clip1:", n_frames, "frames @", fps, "fps")
print("Contacts:", [(c["label"], c["frame"], f"{c['surface_dist_cm']}cm") for c in rc_qa["contact_gate"]["contacts"]])
print("Collision max_pen:", rc_qa["collision_gate"]["max_penetration_cm"], "cm, viol_f:", rc_qa["collision_gate"]["violation_frames"], "| Threat:", rc_qa["threat_gate"]["passed"])
print("Activity both_active:", act_qa["both_active_pct"], "%")
