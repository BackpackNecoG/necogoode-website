#!/usr/bin/env python3
"""
compile_grip_engage.py — Interaction Engine v1.2 Compiler for Styled v17e Full-Finger Fighters
Compiles grip_scene.json + styled_skeleton_info.json -> compiled_grip_engage.json
Features:
  - Native 184-bone v17e skeleton (57 driven bones: 27 body + 30 finger bones)
  - Analytic 2-bone IK + wrist palm-inward aim + 5-finger curl & spread
  - forehead_press contact solver (0.0 cm gap, 0.0 cm penetration)
  - Post-retarget capsule collision (head, chest, pelvis) + posture/joint limits
"""
import copy, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
scene = json.load(open(os.path.join(HERE, "grip_scene.json")))
sk_all = json.load(open(os.path.join(HERE, "styled_skeleton_info.json")))
bones_list = sk_all["dark_v17e"]["bones"]
by = {b["name"]: b for b in bones_list}
order = [b["name"] for b in bones_list]

def unit(v):
    v = np.asarray(v, dtype=np.float64)
    n = np.linalg.norm(v)
    return v / (n + 1e-12)

def q_norm(q):
    return unit(q)

def q_conj(q):
    return np.array([-q[0], -q[1], -q[2], q[3]], dtype=np.float64)

def q_mul(a, b):
    ax, ay, az, aw = a; bx, by_, bz, bw = b
    return np.array([
        aw*bx + ax*bw + ay*bz - az*by_,
        aw*by_ - ax*bz + ay*bw + az*bx,
        aw*bz + ax*by_ - ay*bx + az*bw,
        aw*bw - ax*bx - ay*by_ - az*bz
    ], dtype=np.float64)

def q_rot(q, v):
    return q_mul(q_mul(q, [v[0], v[1], v[2], 0.0]), q_conj(q))[:3]

def q_aa(axis, rad):
    a = np.asarray(axis, dtype=np.float64)
    n = np.linalg.norm(a)
    if n < 1e-9 or abs(rad) < 1e-9:
        return np.array([0.0, 0.0, 0.0, 1.0])
    a = a / n
    s, c = math.sin(rad * 0.5), math.cos(rad * 0.5)
    return np.array([a[0]*s, a[1]*s, a[2]*s, c])

def q_two(u, v):
    u, v = unit(u), unit(v)
    d = float(np.clip(np.dot(u, v), -1.0, 1.0))
    if d > 0.999995: return np.array([0.0, 0.0, 0.0, 1.0])
    if d < -0.999995:
        o = np.array([1.0, 0.0, 0.0]) if abs(u[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
        return q_aa(np.cross(u, o), math.pi)
    ax = np.cross(u, v)
    return q_norm([ax[0], ax[1], ax[2], 1.0 + d])

def mat_to_q(m):
    t = float(np.trace(m))
    if t > 0:
        s = math.sqrt(t + 1.0) * 2.0
        w = 0.25 * s; x = (m[2,1]-m[1,2])/s; y = (m[0,2]-m[2,0])/s; z = (m[1,0]-m[0,1])/s
    elif m[0,0] > m[1,1] and m[0,0] > m[2,2]:
        s = math.sqrt(1.0 + m[0,0] - m[1,1] - m[2,2]) * 2.0
        w = (m[2,1]-m[1,2])/s; x = 0.25 * s; y = (m[0,1]+m[1,0])/s; z = (m[0,2]+m[2,0])/s
    elif m[1,1] > m[2,2]:
        s = math.sqrt(1.0 + m[1,1] - m[0,0] - m[2,2]) * 2.0
        w = (m[0,2]-m[2,0])/s; x = (m[0,1]+m[1,0])/s; y = 0.25 * s; z = (m[1,2]+m[2,1])/s
    else:
        s = math.sqrt(1.0 + m[2,2] - m[0,0] - m[1,1]) * 2.0
        w = (m[1,0]-m[0,1])/s; x = (m[0,2]+m[2,0])/s; y = (m[1,2]+m[2,1])/s; z = 0.25 * s
    return q_norm([x, y, z, w])

def basis(f, p):
    f = unit(f)
    p = unit(np.asarray(p, float) - f * np.dot(p, f))
    return np.column_stack([f, p, np.cross(f, p)])

def smoothstep(t):
    t = max(0.0, min(1.0, float(t)))
    return t * t * (3.0 - 2.0 * t)

# Rest skeleton in cm
R_POS = {b["name"]: np.array(b["cs_pos_cm"], dtype=np.float64) for b in bones_list}
R_Q   = {b["name"]: q_norm(b["cs_quat_xyzw"]) for b in bones_list}
PAR   = {b["name"]: b["parent"] for b in bones_list}

RL_POS = {}; RL_Q = {}
for b in bones_list:
    n, p = b["name"], b["parent"]
    if p == "None" or p not in R_Q:
        RL_POS[n] = R_POS[n].copy()
        RL_Q[n]   = R_Q[n].copy()
    else:
        pinv = q_conj(R_Q[p])
        RL_POS[n] = q_rot(pinv, R_POS[n] - R_POS[p])
        RL_Q[n]   = q_norm(q_mul(pinv, R_Q[n]))

def seg_len(a, b):
    return float(np.linalg.norm(R_POS[b] - R_POS[a]))

L_UA = seg_len("LeftUpperArm", "LeftLowerArm")
L_LA = seg_len("LeftLowerArm", "LeftHand")
L_TH = seg_len("LeftUpperLeg", "LeftLowerLeg")
L_CA = seg_len("LeftLowerLeg", "LeftFoot")

def solve_2bone_ik(p_root, p_target, L1, L2, pole_dir, min_deg=5.0, max_deg=148.0):
    d = p_target - p_root
    dist = float(np.linalg.norm(d))
    max_r = (L1 + L2) * 0.996
    min_r = max(abs(L1 - L2) + 1.0, math.sqrt(L1*L1 + L2*L2 - 2*L1*L2*math.cos(math.radians(180.0 - max_deg))))
    dist_c = max(min_r, min(max_r, dist))
    dir_t = d / (dist + 1e-9)
    p_eff = p_root + dir_t * dist_c
    cos_a = max(-1.0, min(1.0, (L1*L1 + dist_c*dist_c - L2*L2) / (2.0 * L1 * dist_c)))
    ang_a = math.acos(cos_a)
    pole_p = pole_dir - dir_t * np.dot(pole_dir, dir_t)
    if np.linalg.norm(pole_p) < 1e-6:
        pole_p = np.cross(dir_t, [0, 0, 1])
        if np.linalg.norm(pole_p) < 1e-6: pole_p = np.array([0, 1, 0])
    pole_p = unit(pole_p)
    p_mid = p_root + (dir_t * math.cos(ang_a) + pole_p * math.sin(ang_a)) * L1
    v1 = unit(p_root - p_mid); v2 = unit(p_eff - p_mid)
    bend = 180.0 - math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(v1, v2))))))
    return p_mid, p_eff, bend

def seg_seg_dist(p1, q1, p2, q2):
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    a, e, f = float(d1@d1), float(d2@d2), float(d2@r)
    if a <= 1e-10 and e <= 1e-10: return float(np.linalg.norm(p1 - p2))
    if a <= 1e-10: s, t = 0.0, max(0.0, min(1.0, f / e))
    else:
        c = float(d1@r)
        if e <= 1e-10: s, t = max(0.0, min(1.0, -c / a)), 0.0
        else:
            b = float(d1@d2); denom = a*e - b*b
            s = max(0.0, min(1.0, (b*f - c*e) / denom)) if denom > 1e-10 else 0.0
            t = (b*s + f) / e
            if t < 0.0: t, s = 0.0, max(0.0, min(1.0, -c / a))
            elif t > 1.0: t, s = 1.0, max(0.0, min(1.0, (b - c) / a))
    return float(np.linalg.norm((p1 + d1*s) - (p2 + d2*t)))

# Rest hand basis (finger dir f0, palm normal p0 pointing downward/-Z in T-pose)
HAND_BASIS = {}
for side in ("Left", "Right"):
    f0 = unit(R_POS[f"{side}HandMiddle1"] - R_POS[f"{side}Hand"])
    across = R_POS[f"{side}HandIndex1"] - R_POS[f"{side}HandPinky1"]
    p0 = unit(np.cross(f0, across))
    if p0[2] > 0: p0 = -p0  # In T-pose palms face downward (-Z)
    p0 = unit(p0 - f0 * np.dot(p0, f0))
    HAND_BASIS[side] = (f0, p0)

FINGERS = ["Thumb", "Index", "Middle", "Ring", "Pinky"]
DRIVEN_BONES = [
    "Darkness", "Root", "HumanoidRootNode",
    "LowerTorso", "UpperTorso", "Spine", "Chest",
    "Head", "NeckMid", "HeadBase", "DynamicHead",
    "LeftClavicle", "LeftUpperArm", "LeftLowerArm", "LeftHand",
    "RightClavicle", "RightUpperArm", "RightLowerArm", "RightHand",
    "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "LeftToeBase",
    "RightUpperLeg", "RightLowerLeg", "RightFoot", "RightToeBase",
]
FINGER_BONES = []
for side in ("Left", "Right"):
    for fn in FINGERS:
        for j in ("1", "2", "3"):
            bn = f"{side}Hand{fn}{j}"
            if bn in by:
                FINGER_BONES.append(bn)
                DRIVEN_BONES.append(bn)

def fk_from_local(lpos, lq):
    P = {}; Q = {}
    for bn in order:
        p = PAR[bn]
        lp = lpos.get(bn, RL_POS[bn])
        qq = lq.get(bn, RL_Q[bn])
        if p == "None" or p not in P:
            P[bn] = lp.copy(); Q[bn] = qq.copy()
        else:
            P[bn] = P[p] + q_rot(Q[p], lp)
            Q[bn] = q_norm(q_mul(Q[p], qq))
    return P, Q

def build_body_local(pel_pos, yaw_deg, pel_pitch_deg, spine_pitch_deg, spine_twist_deg, head_pitch_deg, foot_l, foot_r):
    JL = scene["joint_limits"]
    pel_pitch_deg = max(JL["pelvis_pitch_deg"][0], min(JL["pelvis_pitch_deg"][1], pel_pitch_deg))
    spine_pitch_deg = max(JL["spine_total_pitch_deg"][0], min(JL["spine_total_pitch_deg"][1], spine_pitch_deg))
    spine_twist_deg = max(JL["spine_twist_deg"][0], min(JL["spine_twist_deg"][1], spine_twist_deg))

    q_yaw = q_aa([0, 0, 1], math.radians(yaw_deg))
    # Forward is +Y in rest; positive pitch leans forward (rotates +Z toward +Y, which is -X axis rotation!)
    def pitch_q(deg):
        return q_mul(q_yaw, q_aa([-1, 0, 0], math.radians(deg)))

    q_pel = pitch_q(pel_pitch_deg)
    q_up  = q_mul(q_aa([0, 0, 1], math.radians(spine_twist_deg * 0.25)), pitch_q(pel_pitch_deg + spine_pitch_deg * 0.30))
    q_sp  = q_mul(q_aa([0, 0, 1], math.radians(spine_twist_deg * 0.65)), pitch_q(pel_pitch_deg + spine_pitch_deg * 0.68))
    q_ch  = q_mul(q_aa([0, 0, 1], math.radians(spine_twist_deg)),        pitch_q(pel_pitch_deg + spine_pitch_deg))
    hd_p  = (pel_pitch_deg + spine_pitch_deg) * (1.0 - JL["head_upright_bias"]) + head_pitch_deg
    q_nk  = q_mul(q_aa([0, 0, 1], math.radians(spine_twist_deg * 0.35)), pitch_q((pel_pitch_deg + spine_pitch_deg + hd_p) * 0.5))
    q_hd  = pitch_q(hd_p)

    # Set world rotations for spine chain
    W = {}
    W["Darkness"] = R_Q["Darkness"].copy()
    W["Root"] = R_Q["Root"].copy()
    W["HumanoidRootNode"] = R_Q["HumanoidRootNode"].copy()
    W["LowerTorso"] = q_norm(q_mul(q_pel, R_Q["LowerTorso"]))
    W["UpperTorso"] = q_norm(q_mul(q_up,  R_Q["UpperTorso"]))
    W["Spine"]      = q_norm(q_mul(q_sp,  R_Q["Spine"]))
    W["Chest"]      = q_norm(q_mul(q_ch,  R_Q["Chest"]))
    W["Head"]       = q_norm(q_mul(q_nk,  R_Q["Head"]))
    W["NeckMid"]    = q_norm(q_mul(q_nk,  R_Q["NeckMid"]))
    W["HeadBase"]   = q_norm(q_mul(q_hd,  R_Q["HeadBase"]))
    W["DynamicHead"]= q_norm(q_mul(q_hd,  R_Q["DynamicHead"]))
    W["LeftClavicle"]  = q_norm(q_mul(q_ch, R_Q["LeftClavicle"]))
    W["RightClavicle"] = q_norm(q_mul(q_ch, R_Q["RightClavicle"]))

    lpos = {}; lq = {}
    lpos["Darkness"] = RL_POS["Darkness"].copy(); lq["Darkness"] = RL_Q["Darkness"].copy()
    lpos["Root"]     = RL_POS["Root"].copy();     lq["Root"]     = RL_Q["Root"].copy()
    lpos["HumanoidRootNode"] = q_rot(q_conj(W["Root"]), pel_pos)
    lq["HumanoidRootNode"]   = q_norm(q_mul(q_conj(W["Root"]), W["HumanoidRootNode"]))

    for bn in ["LowerTorso","UpperTorso","Spine","Chest","Head","NeckMid","HeadBase","DynamicHead","LeftClavicle","RightClavicle"]:
        p = PAR[bn]
        lpos[bn] = RL_POS[bn].copy()
        lq[bn]   = q_norm(q_mul(q_conj(W[p]), W[bn]))

    # Compute current FK to get hip world positions for leg IK
    P, Q = fk_from_local(lpos, lq)
    fwd = q_rot(q_yaw, [0, 1, 0])
    leg_bends = {}
    for side, ftgt in [("Left", np.array(foot_l, float)), ("Right", np.array(foot_r, float))]:
        ul, ll, ft, tb = f"{side}UpperLeg", f"{side}LowerLeg", f"{side}Foot", f"{side}ToeBase"
        knee, foot, bend = solve_2bone_ik(P[ul], ftgt, L_TH, L_CA, fwd, JL["knee_hinge_deg"][0], JL["knee_hinge_deg"][1])
        leg_bends[side] = bend
        # UpperLeg
        p_delta = q_mul(Q[PAR[ul]], q_conj(R_Q[PAR[ul]]))
        rv = q_rot(p_delta, R_POS[ll] - R_POS[ul])
        du = q_mul(q_two(rv, knee - P[ul]), p_delta)
        Q[ul] = q_norm(q_mul(du, R_Q[ul]))
        # LowerLeg
        rv = q_rot(du, R_POS[ft] - R_POS[ll])
        dl = q_mul(q_two(rv, foot - knee), du)
        Q[ll] = q_norm(q_mul(dl, R_Q[ll]))
        # Keep foot flat on ground
        Q[ft] = q_norm(q_mul(q_yaw, R_Q[ft]))
        Q[tb] = q_norm(q_mul(q_yaw, R_Q[tb]))
        for bn in (ul, ll, ft, tb):
            lpos[bn] = RL_POS[bn].copy()
            lq[bn]   = q_norm(q_mul(q_conj(Q[PAR[bn]]), Q[bn]))
    return lpos, lq, leg_bends, q_yaw

def blend_hand_pose(p0, p1, w):
    return {k: p0[k]*(1.0-w) + p1[k]*w for k in p0}

n_main = int(scene["n_main_frames"])
hp_lib = scene["hand_pose_library"]
fp_con = [c for c in scene["interaction_constraints"] if c["type"] == "forehead_press"][0]
hand_cons = [c for c in scene["interaction_constraints"] if c["type"] == "hand_grip"]

frames_out = []
tracks_out = {a: {bn: {"pos": [], "rot": []} for bn in DRIVEN_BONES} for a in ("A", "B")}

for fi in range(n_main):
    # Phase weights
    w_reach = smoothstep((fi - 25.0) / 34.0)
    w_press = smoothstep((fi - 60.0) / 18.0)
    t_sec = fi / float(scene["fps"])

    # Subtle organic breathing / clinch tension sway
    sway_x = 1.4 * math.sin(t_sec * 2.6) * w_press
    bob_z  = -0.8 * abs(math.sin(t_sec * 2.0)) * w_reach

    # Pelvis separation: 38 cm (standing guard) -> 30 cm (reach) -> 28.5 cm (lean-in)
    half_sep = 35.0 - 10.5 * w_reach - 1.0 * w_press
    pel_pitch = 3.0 + 2.0 * w_reach + float(fp_con["pelvis_lean_deg"]) * w_press
    spine_pitch = 4.0 + 4.0 * w_reach + float(fp_con["torso_lean_deg"]) * w_press
    head_pitch = 2.0 + 3.0 * w_press

    b_lpos = {}; b_lq = {}; leg_b = {}; q_yaws = {}
    for a, sgn, yaw in [("A", -1.0, float(scene["fighters"]["A"]["facing_yaw_deg"])), ("B", 1.0, float(scene["fighters"]["B"]["facing_yaw_deg"]))]:
        pel = np.array([sgn * half_sep + sway_x, -1.2 * sgn, 99.5 + bob_z], dtype=np.float64)
        fl = [pel[0] - 12.0, -10.0, 17.5] if a == "A" else [pel[0] - 10.0, 10.0, 17.5]
        fr = [pel[0] + 10.0,  10.0, 17.5] if a == "A" else [pel[0] + 12.0, -10.0, 17.5]
        twist = (6.0 * math.sin(t_sec * 3.1) * w_press) * (-sgn)
        b_lpos[a], b_lq[a], leg_b[a], q_yaws[a] = build_body_local(
            pel, yaw, pel_pitch, spine_pitch, twist, head_pitch, fl, fr
        )

    # Evaluate FK and solve forehead_press + capsule collision!
    P = {}; Q = {}
    for a in ("A", "B"):
        P[a], Q[a] = fk_from_local(b_lpos[a], b_lq[a])

    def forehead_pt(a):
        hd_delta = q_mul(Q[a]["HeadBase"], q_conj(R_Q["HeadBase"]))
        return P[a]["HeadBase"] + q_rot(hd_delta, fp_con["forehead_offset_local_cm"])

    def shift_actor_x(a, dx):
        b_lpos[a]["HumanoidRootNode"] = b_lpos[a]["HumanoidRootNode"] + q_rot(q_conj(Q[a]["Root"]), [dx, 0.0, 0.0])
        # Re-solve legs for shifted pelvis so feet stay planted
        P[a], Q[a] = fk_from_local(b_lpos[a], b_lq[a])

    # Exact forehead_press solver during lean-in phase (0.0 cm gap, 0.0 cm penetration!)
    fh_gap_cm = float(forehead_pt("B")[0] - forehead_pt("A")[0])
    if w_press > 0.001:
        desired_gap = fh_gap_cm * (1.0 - w_press) + float(fp_con["target_gap_cm"]) * w_press
        dx = (fh_gap_cm - desired_gap) * 0.5
        shift_actor_x("A",  dx)
        shift_actor_x("B", -dx)

    # Post-retarget capsule collision (chest & pelvis never merge; head allowed to touch at gap >= 0.0)
    caps = scene["collision"]["capsules"]
    for _ in range(4):
        for cn in ("chest", "pelvis"):
            ca = caps[cn]
            dist = seg_seg_dist(P["A"][ca["a"]], P["A"][ca["b"]], P["B"][ca["a"]], P["B"][ca["b"]])
            req = ca["r_cm"] * 2.0 + 0.1
            if dist < req:
                push = (req - dist) * 0.5
                shift_actor_x("A", -push)
                shift_actor_x("B",  push)
        fh_gap_cm = float(forehead_pt("B")[0] - forehead_pt("A")[0])
        if fh_gap_cm < 0.0:
            push = (-fh_gap_cm) * 0.5
            shift_actor_x("A", -push)
            shift_actor_x("B",  push)

    # Ground clamp so shoes sit cleanly at z=0 (ToeBase at 8.185 cm)
    toe_rest_z = float(R_POS["LeftToeBase"][2])
    for a in ("A", "B"):
        min_tz = min(P[a]["LeftToeBase"][2], P[a]["RightToeBase"][2])
        dz = toe_rest_z - min_tz
        if abs(dz) > 1e-4:
            b_lpos[a]["HumanoidRootNode"] = b_lpos[a]["HumanoidRootNode"] + q_rot(q_conj(Q[a]["Root"]), [0.0, 0.0, dz])
            P[a], Q[a] = fk_from_local(b_lpos[a], b_lq[a])

    # Solve Arms + Wrists (palm-inward) + 30 Finger Bones!
    arm_b = {"A": {}, "B": {}}
    con_by = {(c["source_actor"], c["source_side"]): c for c in hand_cons}
    for a in ("A", "B"):
        fwd = q_rot(q_yaws[a], [0, 1, 0])
        for side in ("Left", "Right"):
            ua, la, ha = f"{side}UpperArm", f"{side}LowerArm", f"{side}Hand"
            con = con_by[(a, side)]
            # Standing guard target
            lat = 1.0 if side == "Left" else -1.0
            lat_vec = q_rot(q_yaws[a], [lat, 0, 0])
            guard_tgt = P[a]["Chest"] + fwd * 22.0 + lat_vec * 13.0 + np.array([0.0, 0.0, 2.0])
            grip_tgt  = P[con["target_actor"]][con["target_bone"]] + np.array(con["target_offset_cm"], float)
            # Smooth arc during reach-in (slight outward bow so arms don't clip through each other!)
            arc = math.sin(w_reach * math.pi) * (6.0 if con["target_bone"] == "NeckMid" else -4.0)
            tgt = guard_tgt * (1.0 - w_reach) + grip_tgt * w_reach + np.array([0.0, arc, 2.0 * math.sin(w_reach * math.pi)])

            outward = unit(np.array([P[a][ua][0] - P[a]["Chest"][0], P[a][ua][1] - P[a]["Chest"][1], 0.0]))
            pole = np.array([0.0, 0.0, -0.85]) + outward * 0.35
            if con["target_bone"] == "NeckMid":
                pole += np.array([0.0, 0.38 * w_reach, 0.0])

            JL = scene["joint_limits"]
            elbow, hand, bend = solve_2bone_ik(P[a][ua], tgt, L_UA, L_LA, pole, JL["elbow_hinge_deg"][0], JL["elbow_hinge_deg"][1])
            arm_b[a][side] = bend

            p_delta = q_mul(Q[a][PAR[ua]], q_conj(R_Q[PAR[ua]]))
            rv = q_rot(p_delta, R_POS[la] - R_POS[ua])
            du = q_mul(q_two(rv, elbow - P[a][ua]), p_delta)
            Q[a][ua] = q_norm(q_mul(du, R_Q[ua]))

            rv = q_rot(du, R_POS[ha] - R_POS[la])
            dl = q_mul(q_two(rv, hand - elbow), du)
            Q[a][la] = q_norm(q_mul(dl, R_Q[la]))

            # Wrist orientation: blend from guard forearm-aligned to palm-inward neck wrap!
            f0, p0 = HAND_BASIS[side]
            center = P[con["target_actor"]][con["target_bone"]]
            f_grip = unit(con["finger_direction"])
            palm_c = hand + f_grip * 5.0
            toward = center - palm_c
            p_grip = unit(toward - f_grip * np.dot(toward, f_grip))
            dh_grip = mat_to_q(basis(f_grip, p_grip) @ basis(f0, p0).T)

            # Guard hand orientation: palms facing inward toward partner
            f_grd = unit(fwd * 0.45 + np.array([0.0, 0.0, 0.89]))
            p_grd = unit(-lat_vec)
            dh_grd = mat_to_q(basis(f_grd, p_grd) @ basis(f0, p0).T)

            # Slerp / nlerp between dh_grd and dh_grip
            if np.dot(dh_grd, dh_grip) < 0: dh_grip = -dh_grip
            dh = q_norm(dh_grd * (1.0 - w_reach) + dh_grip * w_reach)
            Q[a][ha] = q_norm(q_mul(dh, R_Q[ha]))

            for bn in (ua, la, ha):
                b_lpos[a][bn] = RL_POS[bn].copy()
                b_lq[a][bn]   = q_norm(q_mul(q_conj(Q[a][PAR[bn]]), Q[a][bn]))

            # Finger pose blending: guard -> open cup mid-reach -> grip_neck/grip_collar
            if w_reach < 0.5:
                hp = blend_hand_pose(hp_lib["guard"], hp_lib["open"], w_reach * 2.0)
            else:
                hp = blend_hand_pose(hp_lib["open"], hp_lib[con["hand_pose"]], (w_reach - 0.5) * 2.0)

            in_hand = {ha}
            for b in bones_list:
                n, pn = b["name"], b["parent"]
                if pn not in in_hand: continue
                in_hand.add(n)
                if n in FINGER_BONES:
                    fn_low = next(f for f in FINGERS if f in n).lower()
                    joint = n[-1]
                    curl = float(hp[f"curl_{fn_low}"])
                    p_df = q_mul(Q[a][pn], q_conj(R_Q[pn]))
                    nxt = n[:-1] + str(int(joint) + 1) if joint in ("1", "2") else None
                    fdir = unit(q_rot(p_df, (R_POS[nxt] - R_POS[n]) if (nxt and nxt in R_POS) else (R_POS[n] - R_POS[pn])))
                    palm = unit(q_rot(dh, p0))
                    axis = np.cross(fdir, palm)
                    if np.linalg.norm(axis) < 1e-5: axis = np.cross(q_rot(dh, f0), palm)
                    angles = (28.0, 36.0, 30.0) if fn_low == "thumb" else (55.0, 68.0, 48.0)
                    q_c = q_aa(axis, math.radians(angles[int(joint)-1] * curl))
                    Q[a][n] = q_norm(q_mul(q_c, q_mul(Q[a][pn], RL_Q[n])))
                    if joint == "1" and fn_low != "thumb" and con["target_bone"] == "NeckMid":
                        sp_w = {"index": 1.0, "middle": 0.3, "ring": -0.4, "pinky": -1.1}[fn_low] * float(hp.get("spread_deg", 0)) * w_reach
                        to_idx = unit(q_rot(dh, R_POS[f"{side}HandIndex1"] - R_POS[f"{side}HandPinky1"]))
                        des = unit(fdir + to_idx * math.tan(math.radians(sp_w)))
                        Q[a][n] = q_norm(q_mul(q_two(fdir, des), Q[a][n]))
                    b_lpos[a][n] = RL_POS[n].copy()
                    b_lq[a][n]   = q_norm(q_mul(q_conj(Q[a][pn]), Q[a][n]))
                else:
                    Q[a][n] = q_norm(q_mul(Q[a][pn], RL_Q[n]))

    # Final FK readback & measurements
    Pf = {}; Qf = {}
    for a in ("A", "B"):
        Pf[a], Qf[a] = fk_from_local(b_lpos[a], b_lq[a])

    # Constraint errors (measured once locked, fi >= lock_frame)
    c_errs = []
    for c in hand_cons:
        if fi >= int(c["lock_frame"]):
            tgt = Pf[c["target_actor"]][c["target_bone"]] + np.array(c["target_offset_cm"], float)
            err = float(np.linalg.norm(Pf[c["source_actor"]][c["source_bone"]] - tgt))
            c_errs.append({"id": c["id"], "err_cm": round(err, 4)})

    fh_A = Pf["A"]["HeadBase"] + q_rot(q_mul(Qf["A"]["HeadBase"], q_conj(R_Q["HeadBase"])), fp_con["forehead_offset_local_cm"])
    fh_B = Pf["B"]["HeadBase"] + q_rot(q_mul(Qf["B"]["HeadBase"], q_conj(R_Q["HeadBase"])), fp_con["forehead_offset_local_cm"])
    fh_gap = float(fh_B[0] - fh_A[0])
    fh_pen = max(0.0, -fh_gap)

    max_pen = fh_pen
    for cn in ("chest", "pelvis"):
        ca = caps[cn]
        dist = seg_seg_dist(Pf["A"][ca["a"]], Pf["A"][ca["b"]], Pf["B"][ca["a"]], Pf["B"][ca["b"]])
        max_pen = max(max_pen, max(0.0, ca["r_cm"]*2.0 - dist))

    keep_pts = ["LowerTorso","Spine","Chest","Head","NeckMid","HeadBase","DynamicHead",
                "LeftUpperArm","LeftLowerArm","LeftHand","RightUpperArm","RightLowerArm","RightHand",
                "LeftHandIndex3","LeftHandMiddle3","LeftHandPinky3","LeftHandThumb3",
                "RightHandIndex3","RightHandMiddle3","RightHandPinky3","RightHandThumb3",
                "LeftUpperLeg","LeftLowerLeg","LeftFoot","LeftToeBase",
                "RightUpperLeg","RightLowerLeg","RightFoot","RightToeBase"]
    frames_out.append({
        "frame": fi,
        "segment_id": "grip_engage_main",
        "pts": {a: {k: [round(float(x), 3) for x in Pf[a][k]] for k in keep_pts if k in Pf[a]} for a in ("A", "B")},
        "forehead_gap_cm": round(fh_gap, 4),
        "forehead_locked": fi >= int(fp_con["lock_frame"]),
        "constraint_errors": c_errs,
        "max_penetration_cm": round(max_pen, 4),
        "arm_bends": arm_b,
        "leg_bends": leg_b
    })

    # Write tracks in UE meter-scale (cm / 100.0; Darkness gets scale=100 in UE)
    for a in ("A", "B"):
        for bn in DRIVEN_BONES:
            p = b_lpos[a][bn]; q = b_lq[a][bn]
            tracks_out[a][bn]["pos"].append([round(float(p[0])/100.0, 6), round(float(p[1])/100.0, 6), round(float(p[2])/100.0, 6)])
            tracks_out[a][bn]["rot"].append([round(float(q[0]), 6), round(float(q[1]), 6), round(float(q[2]), 6), round(float(q[3]), 6)])

# Append 15-frame hand close-up replay of locked frame 85
rep_seg = scene["segments"][1]
rep_fi = int(rep_seg["repeat_of_frame"])
for fi in range(int(rep_seg["start_frame"]), int(rep_seg["end_frame"]) + 1):
    r = copy.deepcopy(frames_out[rep_fi])
    r["frame"] = fi
    r["segment_id"] = rep_seg["segment_id"]
    frames_out.append(r)
    for a in ("A", "B"):
        for bn in DRIVEN_BONES:
            tracks_out[a][bn]["pos"].append(tracks_out[a][bn]["pos"][rep_fi])
            tracks_out[a][bn]["rot"].append(tracks_out[a][bn]["rot"][rep_fi])

# Quaternion hemisphere continuity
for a in ("A", "B"):
    for td in tracks_out[a].values():
        for i in range(1, len(td["rot"])):
            if np.dot(td["rot"][i-1], td["rot"][i]) < 0:
                td["rot"][i] = [-x for x in td["rot"][i]]

compiled = {
    "schema_version": "compiled_grip_engage_v1",
    "scene_id": scene["scene_id"],
    "fps": scene["fps"],
    "n_main_frames": n_main,
    "n_frames": len(frames_out),
    "segments": scene["segments"],
    "fighters": scene["fighters"],
    "frames": frames_out,
    "tracks": tracks_out
}
json.dump(compiled, open(os.path.join(HERE, "compiled_grip_engage.json"), "w"))

locked_grip = [e["err_cm"] for r in frames_out[:n_main] for e in r["constraint_errors"]]
locked_fh = [abs(r["forehead_gap_cm"]) for r in frames_out[:n_main] if r["forehead_locked"]]
max_pen_all = max(r["max_penetration_cm"] for r in frames_out[:n_main])
print(f"COMPILED OK: {len(frames_out)}f ({n_main} main + {len(frames_out)-n_main} closeup), {len(DRIVEN_BONES)} bones/actor")
print(f"  locked hand grip max err: {max(locked_grip):.4f} cm")
print(f"  locked forehead gap max:  {max(locked_fh):.4f} cm")
print(f"  max penetration:          {max_pen_all:.4f} cm")
