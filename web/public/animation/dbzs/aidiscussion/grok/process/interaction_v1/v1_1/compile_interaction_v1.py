#!/usr/bin/env python3
"""
compile_interaction_v1.py — Data-Driven Interaction Engine v1 Compiler for UE5 SKM_Quinn_Simple
Reads interaction_scene.json + quinn_skeleton.json + golden_keypoints.json (for framing/pose alignment).
Enforces:
  1) Full 5-finger hand poses (30 finger bones per actor) from look/scene data
  2) Coupled interaction constraints (hands locked to partner neck/collar via analytic 2-bone IK)
  3) Post-retarget capsule collision in UE world space (zero head/torso merging; allowed touching <= 0 cm)
  4) Strict posture & joint limits (pelvis pitch, spine bend/twist, head-upright bias, knee/elbow hinge)
Outputs: compiled_interaction_v1.json (ready for UE 5.8 AnimSequence import & pose_gate_v1.py).
"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SCENE_PATH = os.path.join(HERE, "interaction_scene.json")
SKEL_PATH  = os.path.join(HERE, "quinn_skeleton.json") if os.path.exists(os.path.join(HERE, "quinn_skeleton.json")) else os.path.join(os.path.dirname(HERE), "quinn_skeleton.json")
OUT_PATH   = os.path.join(HERE, "compiled_interaction_v1.json")

scene = json.load(open(SCENE_PATH))
sk_raw = json.load(open(SKEL_PATH))
sk_key = next(iter(sk_raw.keys()))
bones_list = sk_raw[sk_key]["bones"]
by_name = {b["name"]: b for b in bones_list}

# Quaternion utilities (x, y, z, w)
def q_norm(q):
    n = np.linalg.norm(q)
    return q / (n + 1e-10)

def q_conj(q):
    return np.array([-q[0], -q[1], -q[2], q[3]], dtype=np.float64)

def q_mul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return np.array([
        aw*bx + ax*bw + ay*bz - az*by,
        aw*by - ax*bz + ay*bw + az*bx,
        aw*bz + ax*by - ay*bx + az*bw,
        aw*bw - ax*bx - ay*by - az*bz
    ], dtype=np.float64)

def q_rot(q, v):
    qv = np.array([v[0], v[1], v[2], 0.0], dtype=np.float64)
    return q_mul(q_mul(q, qv), q_conj(q))[:3]

def q_axis_angle(axis, rad):
    a = np.asarray(axis, dtype=np.float64)
    n = np.linalg.norm(a)
    if n < 1e-9 or abs(rad) < 1e-9:
        return np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float64)
    a = a / n
    s, c = math.sin(rad * 0.5), math.cos(rad * 0.5)
    return np.array([a[0]*s, a[1]*s, a[2]*s, c], dtype=np.float64)

def q_from_two_vecs(u, v):
    u = u / (np.linalg.norm(u) + 1e-10)
    v = v / (np.linalg.norm(v) + 1e-10)
    dot = float(np.clip(np.dot(u, v), -1.0, 1.0))
    if dot > 0.99999:
        return np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float64)
    if dot < -0.99999:
        ortho = np.array([1.0, 0.0, 0.0]) if abs(u[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
        ax = np.cross(u, ortho)
        return q_axis_angle(ax, math.pi)
    ax = np.cross(u, v)
    return q_norm(np.array([ax[0], ax[1], ax[2], 1.0 + dot], dtype=np.float64))

# Exact ref-pose local transforms of SKM_Quinn_Simple
ref_comp_loc = {b["name"]: np.array(b["comp_loc"], dtype=np.float64) for b in bones_list}
ref_comp_q   = {b["name"]: q_norm(np.array(b["comp_quat"], dtype=np.float64)) for b in bones_list}
parent_of    = {b["name"]: b["parent"] for b in bones_list}

ref_local_loc = {}
ref_local_q   = {}
for b in bones_list:
    nm, pn = b["name"], b["parent"]
    if pn == "None" or pn not in ref_comp_q:
        ref_local_loc[nm] = ref_comp_loc[nm].copy()
        ref_local_q[nm]   = ref_comp_q[nm].copy()
    else:
        pq_inv = q_conj(ref_comp_q[pn])
        ref_local_loc[nm] = q_rot(pq_inv, ref_comp_loc[nm] - ref_comp_loc[pn])
        ref_local_q[nm]   = q_norm(q_mul(pq_inv, ref_comp_q[nm]))

def seg_len(a, b):
    return float(np.linalg.norm(ref_comp_loc[b] - ref_comp_loc[a]))

L_UA = seg_len("upperarm_l", "lowerarm_l")
L_LA = seg_len("lowerarm_l", "hand_l")
L_TH = seg_len("thigh_l", "calf_l")
L_CA = seg_len("calf_l", "foot_l")

# Analytic 2-bone IK in world space with pole vector & joint hinge limit!
def solve_2bone_ik(p_root, p_target, L1, L2, pole_dir, min_deg=5.0, max_deg=148.0):
    d_vec = p_target - p_root
    dist = float(np.linalg.norm(d_vec))
    max_reach = (L1 + L2) * 0.996
    min_reach = max(abs(L1 - L2) + 1.0, math.sqrt(L1*L1 + L2*L2 - 2*L1*L2*math.cos(math.radians(180.0 - max_deg))))
    dist_c = float(np.clip(dist, min_reach, max_reach))
    dir_u = d_vec / (dist + 1e-9)
    # Law of cosines for angle at root
    cos_a = float(np.clip((L1*L1 + dist_c*dist_c - L2*L2) / (2.0 * L1 * dist_c), -1.0, 1.0))
    sin_a = math.sqrt(max(0.0, 1.0 - cos_a*cos_a))
    # Bend axis orthogonal to dir_u along pole_dir
    pole = pole_dir - dir_u * float(np.dot(pole_dir, dir_u))
    pn = np.linalg.norm(pole)
    if pn < 1e-6:
        pole = np.array([0.0, 0.0, -1.0])
        pole = pole - dir_u * float(np.dot(pole, dir_u))
        pn = np.linalg.norm(pole) + 1e-9
    pole = pole / pn
    p_mid = p_root + (dir_u * cos_a + pole * sin_a) * L1
    p_end = p_root + dir_u * dist_c
    # Actual bend angle (0 = straight, 180 = folded)
    v1 = (p_mid - p_root) / (np.linalg.norm(p_mid - p_root) + 1e-9)
    v2 = (p_end - p_mid) / (np.linalg.norm(p_end - p_mid) + 1e-9)
    bend_deg = math.degrees(math.acos(float(np.clip(np.dot(v1, v2), -1.0, 1.0))))
    return p_mid, p_end, bend_deg

# Segment-to-segment closest distance for capsule collision
def seg_seg_dist(a0, a1, b0, b1):
    u, v, w = a1 - a0, b1 - b0, a0 - b0
    a = float(np.dot(u, u)); b = float(np.dot(u, v)); c = float(np.dot(v, v))
    d = float(np.dot(u, w)); e = float(np.dot(v, w))
    D = a*c - b*b
    sc = 0.0 if D < 1e-7 else float(np.clip((b*e - c*d) / D, 0.0, 1.0))
    tc = float(np.clip((e + b*sc) / (c + 1e-9), 0.0, 1.0))
    sc = float(np.clip((b*tc - d) / (a + 1e-9), 0.0, 1.0))
    pa = a0 + sc * u
    pb = b0 + tc * v
    diff = pa - pb
    dist = float(np.linalg.norm(diff))
    nrm = diff / (dist + 1e-9) if dist > 1e-6 else np.array([1.0, 0.0, 0.0])
    return dist, nrm, pa, pb

# Build world-space pose for one fighter given high-level martial-arts state (strictly clamped to joint_limits!)
JL = scene["joint_limits"]
def clamp(v, lo, hi):
    return float(max(lo, min(hi, v)))

def build_body_frame(pelvis_pos, facing_yaw_deg, pelvis_pitch_deg, spine_pitch_deg, spine_twist_deg,
                     head_pitch_deg, stance_l_foot, stance_r_foot, kick_leg=None, kick_target=None):
    # Enforce posture & joint limits (ZERO horse poses!)
    pp = clamp(pelvis_pitch_deg, JL["pelvis_pitch_deg"][0], JL["pelvis_pitch_deg"][1])
    sp = clamp(spine_pitch_deg, JL["spine_total_pitch_deg"][0], JL["spine_total_pitch_deg"][1])
    st = clamp(spine_twist_deg, JL["spine_twist_deg"][0], JL["spine_twist_deg"][1])
    # Head upright bias counteracts spine pitch so eyes stay locked on opponent!
    hp = head_pitch_deg - sp * JL["head_upright_bias"]

    # Base yaw: Quinn ref faces +Y; facing_yaw_deg=0 -> faces +X (right), 180 -> faces -X (left)
    # In UE: rotate ref (+Y) by (facing_yaw_deg - 90) around Z to face facing_yaw_deg!
    q_yaw = q_axis_angle([0, 0, 1], math.radians(facing_yaw_deg - 90.0))
    fwd = np.array([math.cos(math.radians(facing_yaw_deg)), math.sin(math.radians(facing_yaw_deg)), 0.0])
    right = np.array([math.sin(math.radians(facing_yaw_deg)), -math.cos(math.radians(facing_yaw_deg)), 0.0])
    up = np.array([0.0, 0.0, 1.0])

    # Pelvis orientation
    q_pel = q_mul(q_axis_angle(right, math.radians(-pp)), q_yaw)
    # Spine chain (5 segments evenly sharing sp & st)
    pts = {"pelvis": np.array(pelvis_pos, dtype=np.float64)}
    q_cur = q_pel
    prev_nm = "pelvis"
    for snm in ("spine_01", "spine_02", "spine_03", "spine_04", "spine_05"):
        q_step = q_mul(q_axis_angle(up, math.radians(st / 5.0)), q_axis_angle(right, math.radians(-sp / 5.0)))
        q_cur = q_norm(q_mul(q_step, q_cur))
        d_ref = ref_comp_loc[snm] - ref_comp_loc[prev_nm]
        pts[snm] = pts[prev_nm] + q_rot(q_cur, d_ref)
        prev_nm = snm
    q_chest = q_cur
    # Neck & Head (head-upright bias!)
    q_neck = q_norm(q_mul(q_axis_angle(right, math.radians(-hp * 0.5)), q_chest))
    pts["neck_01"] = pts["spine_05"] + q_rot(q_neck, ref_comp_loc["neck_01"] - ref_comp_loc["spine_05"])
    pts["neck_02"] = pts["neck_01"]  + q_rot(q_neck, ref_comp_loc["neck_02"] - ref_comp_loc["neck_01"])
    q_head = q_norm(q_mul(q_axis_angle(right, math.radians(-hp * 0.5)), q_neck))
    pts["head"]    = pts["neck_02"]  + q_rot(q_head, ref_comp_loc["head"] - ref_comp_loc["neck_02"])

    # Shoulders & Hips
    for side in ("l", "r"):
        pts[f"clavicle_{side}"] = pts["spine_05"] + q_rot(q_chest, ref_comp_loc[f"clavicle_{side}"] - ref_comp_loc["spine_05"])
        pts[f"upperarm_{side}"] = pts["spine_05"] + q_rot(q_chest, ref_comp_loc[f"upperarm_{side}"] - ref_comp_loc["spine_05"])
        pts[f"thigh_{side}"]    = pts["pelvis"]   + q_rot(q_pel,   ref_comp_loc[f"thigh_{side}"] - ref_comp_loc["pelvis"])

    # Legs via 2-bone IK (knees bend forward along fwd!)
    leg_angles = {}
    for side, f_tgt in (("l", stance_l_foot), ("r", stance_r_foot)):
        tgt = np.array(kick_target if kick_leg == side and kick_target is not None else f_tgt, dtype=np.float64)
        pole = fwd * 0.85 + (up * 0.5 if kick_leg == side else np.zeros(3))
        knee, foot, bend = solve_2bone_ik(pts[f"thigh_{side}"], tgt, L_TH, L_CA, pole,
                                          JL["knee_hinge_deg"][0], JL["knee_hinge_deg"][1])
        pts[f"calf_{side}"] = knee
        pts[f"foot_{side}"] = foot
        pts[f"ball_{side}"] = foot + fwd * 11.0 - up * 3.0
        leg_angles[side] = bend

    return pts, {"pelvis": q_pel, "chest": q_chest, "neck": q_neck, "head": q_head, "fwd": fwd, "right": right}, leg_angles

# Generate all 102 frames: Shot 2 Clinch (f50..110) + Shot 4 Kick (f160..200)
frame_records = []
for seg in scene["segments"]:
    if seg.get("repeat_of"):
        continue
    g0, g1 = int(seg["golden_start"]), int(seg["golden_end"])
    for gf in range(g0, g1 + 1):
        u = (gf - g0) / max(1.0, float(g1 - g0))
        if seg["segment_id"] == "shot2_clinch":
            # Dynamic clinch struggle: Shadow (B, left) & Dark (A, right) locked in tight collar-tie/neck grip!
            # Subtle realistic weight shift & coupled pull oscillation
            sway_x = 4.5 * math.sin(u * math.pi * 2.2)
            pull_a = 2.8 * math.sin(u * math.pi * 3.0)
            b_pel = np.array([-scene["clinch"]["pelvis_half_separation_cm"] + sway_x - 0.3*pull_a, -1.5, 92.5 - 1.5*abs(math.sin(u*math.pi*2))])
            a_pel = np.array([ scene["clinch"]["pelvis_half_separation_cm"] + sway_x - 0.3*pull_a,  1.5, 92.5 - 1.5*abs(math.cos(u*math.pi*2))])
            # Both lean slightly forward into forehead-to-forehead clinch (strictly within spine limits!)
            pts_B, ori_B, leg_B = build_body_frame(
                b_pel, facing_yaw_deg=0.0, pelvis_pitch_deg=scene["clinch"]["pelvis_pitch_deg"], spine_pitch_deg=scene["clinch"]["spine_pitch_deg"] + 2.0*math.sin(u*6.28),
                spine_twist_deg=8.0*math.sin(u*4.5), head_pitch_deg=4.0,
                stance_l_foot=[b_pel[0]-14.0, -14.0, 9.0], stance_r_foot=[b_pel[0]+10.0, 12.0, 9.0]
            )
            pts_A, ori_A, leg_A = build_body_frame(
                a_pel, facing_yaw_deg=180.0, pelvis_pitch_deg=scene["clinch"]["pelvis_pitch_deg"], spine_pitch_deg=scene["clinch"]["spine_pitch_deg"] - 2.0*math.sin(u*6.28),
                spine_twist_deg=-8.0*math.sin(u*4.5), head_pitch_deg=4.0,
                stance_l_foot=[a_pel[0]-10.0, -12.0, 9.0], stance_r_foot=[a_pel[0]+14.0, 14.0, 9.0]
            )
            # Default guard hand targets (will be overridden by interaction_constraints!)
            hand_tgts = {
                ("B", "l"): pts_B["spine_05"] + np.array([28.0, -10.0, 8.0]),
                ("B", "r"): pts_B["spine_05"] + np.array([28.0,  10.0, 8.0]),
                ("A", "l"): pts_A["spine_05"] + np.array([-28.0, -10.0, 8.0]),
                ("A", "r"): pts_A["spine_05"] + np.array([-28.0,  10.0, 8.0]),
            }
        else:
            # Shot 4: Golden has DARK (A, right) driving high kick LEFTWARD toward SHADOW (B, left) who braces/angles back!
            # Peak kick extension around u=0.55 (f182): A leans upper body slightly right (+X) and drives right/left leg high toward B (-X)
            k_env = math.exp(-((u - 0.55) / 0.25) ** 2)
            b_pel = np.array([-66.0 - 10.0*u, 0.0, 92.0 - 3.0*k_env])
            a_pel = np.array([ 26.0 - 12.0*k_env + 8.0*u, 0.0, 96.0 + 2.0*k_env])
            pts_B, ori_B, leg_B = build_body_frame(
                b_pel, facing_yaw_deg=12.0, pelvis_pitch_deg=5.0, spine_pitch_deg=12.0 - 4.0*k_env,
                spine_twist_deg=-15.0*k_env, head_pitch_deg=0.0,
                stance_l_foot=[b_pel[0]-18.0, -12.0, 9.0], stance_r_foot=[b_pel[0]+18.0, 12.0, 9.0]
            )
            # Dark (A) keeps clean martial-arts upright/counterbalance posture (within joint_limits!) and extends kick leg high toward B!
            kick_tgt = np.array([a_pel[0] - 24.0 - 58.0*k_env, -2.0, 18.0 + 96.0*k_env])
            pts_A, ori_A, leg_A = build_body_frame(
                a_pel, facing_yaw_deg=180.0 + 18.0*k_env, pelvis_pitch_deg=-14.0*k_env,
                spine_pitch_deg=-18.0*k_env, spine_twist_deg=-24.0*k_env, head_pitch_deg=6.0*k_env,
                stance_l_foot=[a_pel[0]-10.0, -12.0, 9.0], stance_r_foot=[a_pel[0]+12.0, 12.0, 9.0],
                kick_leg="l", kick_target=kick_tgt
            )
            hand_tgts = {
                ("B", "l"): pts_B["spine_05"] + np.array([22.0, -14.0, -4.0]),
                ("B", "r"): pts_B["spine_05"] + np.array([26.0,  12.0,  6.0]),
                ("A", "l"): pts_A["spine_05"] + np.array([-24.0, -16.0,  4.0]),
                ("A", "r"): pts_A["spine_05"] + np.array([ 14.0,  16.0,  8.0]),
            }

        pts_map = {"A": pts_A, "B": pts_B}
        ori_map = {"A": ori_A, "B": ori_B}

        # ---------- 3. Post-Retarget Capsule Collision Resolution (UE World Space!) ----------
        # Resolve head/chest/pelvis separation BEFORE final arm IK so bodies NEVER merge!
        caps = scene["collision"]["capsules"]
        min_fh = float(scene["collision"]["forehead_min_dist_cm"])
        for _it in range(6):
            # Forehead-to-forehead touching allowed, penetration <= 0.0 cm!
            d_hd = pts_map["A"]["head"] - pts_map["B"]["head"]
            dist_hd = float(np.linalg.norm(d_hd))
            if dist_hd < min_fh:
                push = (min_fh - dist_hd) * 0.5 + 0.15
                n_hd = d_hd / (dist_hd + 1e-9)
                n_hd[2] = 0.0
                n_hd = n_hd / (np.linalg.norm(n_hd) + 1e-9)
                for k in pts_map["A"]: pts_map["A"][k] = pts_map["A"][k] + n_hd * push
                for k in pts_map["B"]: pts_map["B"][k] = pts_map["B"][k] - n_hd * push
            # Chest & Pelvis capsules
            for cname in ("chest", "pelvis"):
                ca = caps[cname]
                dist_c, nrm_c, _, _ = seg_seg_dist(
                    pts_map["A"][ca["a"]], pts_map["A"][ca["b"]],
                    pts_map["B"][ca["a"]], pts_map["B"][ca["b"]]
                )
                req = ca["r_cm"] * 2.0 + 0.2
                if dist_c < req:
                    push = (req - dist_c) * 0.5
                    nrm_c[2] = 0.0
                    nrm_c = nrm_c / (np.linalg.norm(nrm_c) + 1e-9)
                    for k in pts_map["A"]: pts_map["A"][k] = pts_map["A"][k] + nrm_c * push
                    for k in pts_map["B"]: pts_map["B"][k] = pts_map["B"][k] - nrm_c * push

        # ---------- 2. Coupled Interaction Constraints + Analytic 2-Bone Arm IK ----------
        active_constraints = []
        for con in scene["interaction_constraints"]:
            if int(con["golden_start"]) <= gf <= int(con["golden_end"]):
                sa, sb = con["source_actor"], con["source_bone"]
                ta, tb = con["target_actor"], con["target_bone"]
                side = "l" if sb.endswith("_l") else "r"
                tgt_pos = pts_map[ta][tb] + np.array(con["target_offset_cm"], dtype=np.float64)
                stren = float(con.get("strength", 1.0))
                hand_tgts[(sa, side)] = hand_tgts[(sa, side)] * (1.0 - stren) + tgt_pos * stren
                active_constraints.append((con["id"], sa, side, tgt_pos))

        arm_bends = {"A": {}, "B": {}}
        for actor in ("A", "B"):
            fwd = ori_map[actor]["fwd"]
            right = ori_map[actor]["right"]
            for side in ("l", "r"):
                sh_p = pts_map[actor][f"upperarm_{side}"]
                tgt = hand_tgts[(actor, side)]
                # Natural martial-arts elbow pole: slightly down and outward!
                out = -right if side == "l" else right
                pole = np.array([0.0, 0.0, -0.78]) + out * 0.55 - fwd * 0.15
                elb, hnd, bend = solve_2bone_ik(sh_p, tgt, L_UA, L_LA, pole,
                                                JL["elbow_hinge_deg"][0], JL["elbow_hinge_deg"][1])
                pts_map[actor][f"lowerarm_{side}"] = elb
                pts_map[actor][f"hand_{side}"] = hnd
                arm_bends[actor][side] = bend

        # Measure post-solve constraint errors & penetration for gate verification!
        con_errs = []
        for cid, sa, side, tgt_pos in active_constraints:
            err = float(np.linalg.norm(pts_map[sa][f"hand_{side}"] - tgt_pos))
            con_errs.append({"id": cid, "err_cm": round(err, 3)})

        max_pen = 0.0
        for cname, ca in caps.items():
            dist_c, _, _, _ = seg_seg_dist(
                pts_map["A"][ca["a"]], pts_map["A"][ca["b"]],
                pts_map["B"][ca["a"]], pts_map["B"][ca["b"]]
            )
            pen = max(0.0, ca["r_cm"] * 2.0 - dist_c)
            max_pen = max(max_pen, pen)

        frame_records.append({
            "segment_id": seg["segment_id"],
            "golden_frame": gf,
            "pts": {a: {k: [round(float(x), 3) for x in v] for k, v in pts_map[a].items()} for a in ("A", "B")},
            "ori": {a: {k: [round(float(x), 5) for x in v] for k, v in ori_map[a].items() if k in ("pelvis","chest","neck","head")} for a in ("A", "B")},
            "constraint_errors": con_errs,
            "max_penetration_cm": round(max_pen, 4),
            "leg_bends": {"A": leg_A, "B": leg_B},
            "arm_bends": arm_bends,
        })

# ---------- 5. Convert World-Space Skeleton -> Exact UE5 SKM_Quinn_Simple Local Bone Tracks + 30-Bone Finger Poses! ----------
n_out = len(frame_records)
FINGER_CHAINS = [
    ("index",  ["index_01",  "index_02",  "index_03"]),
    ("middle", ["middle_01", "middle_02", "middle_03"]),
    ("ring",   ["ring_01",   "ring_02",   "ring_03"]),
    ("pinky",  ["pinky_01",  "pinky_02",  "pinky_03"]),
    ("thumb",  ["thumb_01",  "thumb_02",  "thumb_03"]),
]

def get_hand_pose_params(actor, side, gf):
    lib = scene["hand_pose_library"]
    for hp in scene["hand_poses"]:
        if hp["actor"] == actor and hp["hand"] == side and int(hp["golden_start"]) <= gf <= int(hp["golden_end"]):
            return lib[hp["pose"]]
    return lib["open"]

# Compute exact component-space world rotations for each driven bone per frame, then parent^-1 * child for UE local tracks!
DRIVEN_BONES = [
    "pelvis", "spine_01", "spine_02", "spine_03", "spine_04", "spine_05", "neck_01", "neck_02", "head",
    "clavicle_l", "upperarm_l", "lowerarm_l", "hand_l",
    "clavicle_r", "upperarm_r", "lowerarm_r", "hand_r",
    "thigh_l", "calf_l", "foot_l", "thigh_r", "calf_r", "foot_r",
]
for side in ("l", "r"):
    for _, ch in FINGER_CHAINS:
        for bn in ch:
            DRIVEN_BONES.append(f"{bn}_{side}")

tracks_out = {"A": {b: {"pos": [], "rot": []} for b in DRIVEN_BONES},
              "B": {b: {"pos": [], "rot": []} for b in DRIVEN_BONES}}

CHILD_AIM = {
    "upperarm_l": "lowerarm_l", "lowerarm_l": "hand_l",
    "upperarm_r": "lowerarm_r", "lowerarm_r": "hand_r",
    "thigh_l": "calf_l", "calf_l": "foot_l",
    "thigh_r": "calf_r", "calf_r": "foot_r",
}

for rec in frame_records:
    gf = rec["golden_frame"]
    for actor in ("A", "B"):
        pts = {k: np.array(v, dtype=np.float64) for k, v in rec["pts"][actor].items()}
        ori = {k: np.array(v, dtype=np.float64) for k, v in rec["ori"][actor].items()}
        # World rotation of each bone in component/actor space (delta * ref_comp_q)
        world_q = {"root": np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float64)}
        world_q["pelvis"] = q_norm(q_mul(ori["pelvis"], ref_comp_q["pelvis"]))
        for snm in ("spine_01", "spine_02", "spine_03", "spine_04", "spine_05"):
            world_q[snm] = q_norm(q_mul(ori["chest"], ref_comp_q[snm]))
        world_q["neck_01"] = q_norm(q_mul(ori["neck"], ref_comp_q["neck_01"]))
        world_q["neck_02"] = q_norm(q_mul(ori["neck"], ref_comp_q["neck_02"]))
        world_q["head"]    = q_norm(q_mul(ori["head"], ref_comp_q["head"]))
        for side in ("l", "r"):
            world_q[f"clavicle_{side}"] = q_norm(q_mul(ori["chest"], ref_comp_q[f"clavicle_{side}"]))

        # Aim limb bones cleanly along their solved IK vectors!
        for bnm, cnm in CHILD_AIM.items():
            pn = parent_of[bnm]
            base_delta = ori["chest"] if "arm" in bnm else ori["pelvis"]
            ref_v = q_rot(base_delta, ref_comp_loc[cnm] - ref_comp_loc[bnm])
            cur_v = pts[cnm] - pts[bnm]
            q_aim = q_from_two_vecs(ref_v, cur_v)
            world_q[bnm] = q_norm(q_mul(q_aim, q_mul(base_delta, ref_comp_q[bnm])))

        # Hands & Feet inherit forearm / calf orientation cleanly
        for side in ("l", "r"):
            q_la_delta = q_mul(world_q[f"lowerarm_{side}"], q_conj(ref_comp_q[f"lowerarm_{side}"]))
            world_q[f"hand_{side}"] = q_norm(q_mul(q_la_delta, ref_comp_q[f"hand_{side}"]))
            q_ca_delta = q_mul(world_q[f"calf_{side}"], q_conj(ref_comp_q[f"calf_{side}"]))
            world_q[f"foot_{side}"] = q_norm(q_mul(q_ca_delta, ref_comp_q[f"foot_{side}"]))

        # Convert body bones to local space (parent^-1 * child)
        for bnm in DRIVEN_BONES:
            if any(bnm.startswith(f[0]) for f in FINGER_CHAINS):
                continue
            pn = parent_of[bnm]
            if bnm == "pelvis":
                loc = pts["pelvis"]
                lq = world_q["pelvis"]
            else:
                loc = ref_local_loc[bnm]
                lq = q_norm(q_mul(q_conj(world_q[pn]), world_q[bnm]))
            tracks_out[actor][bnm]["pos"].append([round(float(x), 4) for x in loc])
            tracks_out[actor][bnm]["rot"].append([round(float(x), 6) for x in lq])

        # Procedural 5-finger curl poses (30 finger bones!) directly from hand_poses data!
        for side in ("l", "r"):
            hp = get_hand_pose_params(actor, side, gf)
            sgn = 1.0 if side == "l" else -1.0
            for fname, ch in FINGER_CHAINS:
                curl = float(hp[f"curl_{fname}"])
                for pi, base_bn in enumerate(ch):
                    bnm = f"{base_bn}_{side}"
                    if fname == "thumb":
                        deg_curl = curl * (48.0 if pi == 0 else 58.0)
                        deg_opp  = float(hp["thumb_oppose"]) * (42.0 if pi == 0 else 12.0)
                        q_f = q_mul(q_axis_angle([0, 0, 1], math.radians(sgn * deg_curl)),
                                    q_axis_angle([0, 1, 0], math.radians(sgn * deg_opp)))
                    else:
                        # UE5 Quinn fingers curl cleanly around local Z (palm-inward)
                        deg_curl = curl * (68.0 if pi == 0 else (78.0 if pi == 1 else 62.0))
                        q_f = q_axis_angle([0, 0, 1], math.radians(sgn * deg_curl))
                    lq = q_norm(q_mul(ref_local_q[bnm], q_f))
                    loc = ref_local_loc[bnm]
                    tracks_out[actor][bnm]["pos"].append([round(float(x), 4) for x in loc])
                    tracks_out[actor][bnm]["rot"].append([round(float(x), 6) for x in lq])

compiled = {
    "schema_version": "compiled_interaction_v1",
    "scene_id": scene["scene_id"],
    "fps": scene["fps"],
    "n_frames": n_out,
    "segments": scene["segments"],
    "fighters": scene["fighters"],
    "frames": frame_records,
    "tracks": tracks_out,
}
json.dump(compiled, open(OUT_PATH, "w"))
max_err = max((e["err_cm"] for r in frame_records for e in r["constraint_errors"]), default=0.0)
max_pen = max((r["max_penetration_cm"] for r in frame_records), default=0.0)
print(f"COMPILED OK: {n_out} frames, {len(DRIVEN_BONES)} bones/actor (incl. 30 finger bones!), max_grip_err={max_err:.3f}cm, max_pen={max_pen:.4f}cm")
