#!/usr/bin/env python3
"""
Direct engine bone-track retargeter: Quinn scene_compiled.json -> Styled L4 (A_dark_v17e / B_shadow_v17e)
Pure deterministic math, zero AI, zero FBX. Solves exact UE5 local bone transforms for
library_showcase_A_Skeleton / library_showcase_B_Skeleton so AnimationDataController can write
them directly into AnimSequences.
"""
import argparse, json, math, os, time
import numpy as np

def q_norm(q):
    n = np.linalg.norm(q)
    return q / n if n > 1e-9 else np.array([0.0, 0.0, 0.0, 1.0])

def q_conj(q):
    return np.array([-q[0], -q[1], -q[2], q[3]])

def q_mul(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return np.array([
        aw*bx + ax*bw + ay*bz - az*by,
        aw*by - ax*bz + ay*bw + az*bx,
        aw*bz + ax*by - ay*bx + az*bw,
        aw*bw - ax*bx - ay*by - az*bz,
    ])

def q_rot(q, v):
    qv = np.array([v[0], v[1], v[2], 0.0])
    return q_mul(q_mul(q, qv), q_conj(q))[:3]

def q_from_vecs(u, v):
    un = np.linalg.norm(u); vn = np.linalg.norm(v)
    if un < 1e-7 or vn < 1e-7:
        return np.array([0.0, 0.0, 0.0, 1.0])
    u = u / un; v = v / vn
    d = float(np.clip(np.dot(u, v), -1.0, 1.0))
    if d > 0.99999:
        return np.array([0.0, 0.0, 0.0, 1.0])
    if d < -0.99999:
        ax = np.cross(np.array([1.0, 0.0, 0.0]), u)
        if np.linalg.norm(ax) < 1e-4:
            ax = np.cross(np.array([0.0, 1.0, 0.0]), u)
        ax = ax / np.linalg.norm(ax)
        return np.array([ax[0], ax[1], ax[2], 0.0])
    c = np.cross(u, v)
    return q_norm(np.array([c[0], c[1], c[2], 1.0 + d]))

def mat_to_q(M):
    tr = float(np.trace(M))
    if tr > 0.0:
        s = math.sqrt(tr + 1.0) * 2.0
        q = np.array([(M[2,1]-M[1,2])/s, (M[0,2]-M[2,0])/s, (M[1,0]-M[0,1])/s, 0.25*s])
    else:
        i = int(np.argmax(np.diag(M)))
        if i == 0:
            s = math.sqrt(max(1e-12, 1.0 + M[0,0] - M[1,1] - M[2,2])) * 2.0
            q = np.array([0.25*s, (M[0,1]+M[1,0])/s, (M[0,2]+M[2,0])/s, (M[2,1]-M[1,2])/s])
        elif i == 1:
            s = math.sqrt(max(1e-12, 1.0 + M[1,1] - M[0,0] - M[2,2])) * 2.0
            q = np.array([(M[0,1]+M[1,0])/s, 0.25*s, (M[1,2]+M[2,1])/s, (M[0,2]-M[2,0])/s])
        else:
            s = math.sqrt(max(1e-12, 1.0 + M[2,2] - M[0,0] - M[1,1])) * 2.0
            q = np.array([(M[0,2]+M[2,0])/s, (M[1,2]+M[2,1])/s, 0.25*s, (M[1,0]-M[0,1])/s])
    return q_norm(q)

def orient_bone(rest_q, rest_up, rest_left, up, left):
    def basis(u, l):
        z = np.asarray(u, float); z = z / max(np.linalg.norm(z), 1e-9)
        x = np.asarray(l, float) - z * float(np.dot(l, z))
        if np.linalg.norm(x) < 1e-6:
            x = np.cross(z, [0.0, 1.0, 0.0])
            if np.linalg.norm(x) < 1e-6:
                x = np.cross(z, [1.0, 0.0, 0.0])
        x = x / np.linalg.norm(x)
        return np.column_stack([x, np.cross(z, x), z])
    D = basis(up, left) @ basis(rest_up, rest_left).T
    return q_norm(q_mul(mat_to_q(D), rest_q))

def q_from_axis_angle(axis, rad):
    a = np.asarray(axis, float)
    a = a / max(np.linalg.norm(a), 1e-9)
    s = math.sin(0.5 * rad)
    return np.array([a[0]*s, a[1]*s, a[2]*s, math.cos(0.5 * rad)])

class RefSkeleton:
    def __init__(self, skel_dict):
        self.order = [b["name"] for b in skel_dict["bones"]]
        self.parent = {b["name"]: b["parent"] for b in skel_dict["bones"]}
        self.rest_cs_pos = {b["name"]: np.array(b["cs_pos_cm"], float) for b in skel_dict["bones"]}
        self.rest_cs_q = {b["name"]: q_norm(np.array(b["cs_quat_xyzw"], float)) for b in skel_dict["bones"]}
        self.rest_local_pos = {}
        self.rest_local_q = {}
        for bn in self.order:
            p = self.parent[bn]
            if p == "None" or p not in self.rest_cs_pos:
                self.rest_local_pos[bn] = self.rest_cs_pos[bn].copy()
                self.rest_local_q[bn] = self.rest_cs_q[bn].copy()
            else:
                qp_inv = q_conj(self.rest_cs_q[p])
                self.rest_local_pos[bn] = q_rot(qp_inv, self.rest_cs_pos[bn] - self.rest_cs_pos[p])
                self.rest_local_q[bn] = q_norm(q_mul(qp_inv, self.rest_cs_q[bn]))

    def fk_from_tracks(self, tracks, fi):
        pos = {}; qs = {}
        for bn in self.order:
            p = self.parent[bn]
            if bn in tracks:
                lp = np.array(tracks[bn]["pos"][fi], float)
                lq = q_norm(np.array(tracks[bn]["rot"][fi], float))
            else:
                lp = self.rest_local_pos[bn]
                lq = self.rest_local_q[bn]
            if p == "None" or p not in pos:
                pos[bn] = lp; qs[bn] = lq
            else:
                pos[bn] = pos[p] + q_rot(qs[p], lp)
                qs[bn] = q_norm(q_mul(qs[p], lq))
        return pos, qs

# Aim child for each driven bone on the styled L4 skeleton
L4_AIM_CHILD = {
    "LowerTorso": "UpperTorso",
    "UpperTorso": "Spine",
    "Spine": "Chest",
    "Chest": "Head",
    "Head": "NeckMid",
    "NeckMid": "HeadBase",
    "HeadBase": "DynamicHead",
    "LeftClavicle": "LeftUpperArm",
    "LeftUpperArm": "LeftLowerArm",
    "LeftLowerArm": "LeftHand",
    "RightClavicle": "RightUpperArm",
    "RightUpperArm": "RightLowerArm",
    "RightLowerArm": "RightHand",
    "LeftUpperLeg": "LeftLowerLeg",
    "LeftLowerLeg": "LeftFoot",
    "LeftFoot": "LeftToeBase",
    "RightUpperLeg": "RightLowerLeg",
    "RightLowerLeg": "RightFoot",
    "RightFoot": "RightToeBase",
}

# Mapping: L4 bone -> (Quinn parent bone, Quinn child bone) to extract world aim direction
L4_FROM_QUINN_AIM = {
    "LowerTorso": ("pelvis", "spine_01"),
    "UpperTorso": ("spine_01", "spine_02"),
    "Spine": ("spine_02", "spine_03"),
    "Chest": ("spine_03", "spine_05"),
    "Head": ("neck_01", "neck_02"),
    "NeckMid": ("neck_02", "head"),
    "HeadBase": ("neck_02", "head"),
    "LeftClavicle": ("clavicle_l", "upperarm_l"),
    "LeftUpperArm": ("upperarm_l", "lowerarm_l"),
    "LeftLowerArm": ("lowerarm_l", "hand_l"),
    "RightClavicle": ("clavicle_r", "upperarm_r"),
    "RightUpperArm": ("upperarm_r", "lowerarm_r"),
    "RightLowerArm": ("lowerarm_r", "hand_r"),
    "LeftUpperLeg": ("thigh_l", "calf_l"),
    "LeftLowerLeg": ("calf_l", "foot_l"),
    "LeftFoot": ("foot_l", "ball_l"),
    "RightUpperLeg": ("thigh_r", "calf_r"),
    "RightLowerLeg": ("calf_r", "foot_r"),
    "RightFoot": ("foot_r", "ball_r"),
}

DRIVEN_L4_BONES = [
    "Darkness", "Root", "HumanoidRootNode",
    "LowerTorso", "UpperTorso", "Spine", "Chest",
    "Head", "NeckMid", "HeadBase", "DynamicHead",
    "LeftClavicle", "LeftUpperArm", "LeftLowerArm", "LeftHand",
    "RightClavicle", "RightUpperArm", "RightLowerArm", "RightHand",
    "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "LeftToeBase",
    "RightUpperLeg", "RightLowerLeg", "RightFoot", "RightToeBase",
]

def solve_l4_frame(l4_skel, q_skel, q_pos, q_qs, facing_yaw_deg):
    q_face = q_from_axis_angle([0.0, 0.0, 1.0], math.radians(facing_yaw_deg))

    # Extract anatomical left (+X in rest pose) from Quinn pelvis, chest, and head
    def quinn_left(bn):
        loc_left = q_rot(q_conj(q_skel.rest_cs_q[bn]), np.array([1.0, 0.0, 0.0]))
        return q_rot(q_qs[bn], loc_left)

    pel_left = quinn_left("pelvis")
    chest_left = quinn_left("spine_03")
    head_left = quinn_left("head")

    # Rest aim directions in component space for L4
    rest_aim = {}
    for bn, ch in L4_AIM_CHILD.items():
        v = l4_skel.rest_cs_pos[ch] - l4_skel.rest_cs_pos[bn]
        rest_aim[bn] = v / max(np.linalg.norm(v), 1e-9)

    # Compute target world directions from Quinn pose
    target_dirs = {}
    for l4_b, (qa, qb) in L4_FROM_QUINN_AIM.items():
        v = q_pos[qb] - q_pos[qa]
        n = np.linalg.norm(v)
        target_dirs[l4_b] = v / n if n > 1e-6 else np.array([0.0, 0.0, 1.0])

    # Special handling for feet: preserve flat-shoe pitch by transferring delta from Quinn rest foot
    for l4_f, (qa, qb) in [("LeftFoot", ("foot_l", "ball_l")), ("RightFoot", ("foot_r", "ball_r"))]:
        q_rest_v = q_skel.rest_cs_pos[qb] - q_skel.rest_cs_pos[qa]
        q_rest_w = q_rot(q_face, q_rest_v / np.linalg.norm(q_rest_v))
        q_cur_v = q_pos[qb] - q_pos[qa]
        q_cur_w = q_cur_v / max(np.linalg.norm(q_cur_v), 1e-6)
        q_delta = q_from_vecs(q_rest_w, q_cur_w)
        target_dirs[l4_f] = q_rot(q_delta, q_rot(q_face, rest_aim[l4_f]))

    cs_pos = {}; cs_q = {}
    local_pos = {}; local_q = {}

    # Root chain: Darkness & Root stay at origin identity
    for rbn in ("Darkness", "Root"):
        cs_pos[rbn] = np.array([0.0, 0.0, 0.0])
        cs_q[rbn] = l4_skel.rest_cs_q[rbn].copy()
        local_pos[rbn] = l4_skel.rest_local_pos[rbn].copy()
        local_q[rbn] = l4_skel.rest_local_q[rbn].copy()

    # Pelvis position: place HumanoidRootNode at Quinn pelvis_pos_cm (with +4.2cm height ratio adjustment for L4's taller pelvis)
    pel_cm = q_pos["pelvis"].copy()
    pel_cm[2] += (l4_skel.rest_cs_pos["LowerTorso"][2] - q_skel.rest_cs_pos["pelvis"][2])

    # HumanoidRootNode carries translation and keeps rest orientation
    p_hrn = l4_skel.parent["HumanoidRootNode"]
    cs_pos["HumanoidRootNode"] = pel_cm.copy()
    cs_q["HumanoidRootNode"] = l4_skel.rest_cs_q["HumanoidRootNode"].copy()
    local_pos["HumanoidRootNode"] = q_rot(q_conj(cs_q[p_hrn]), pel_cm - cs_pos[p_hrn])
    local_q["HumanoidRootNode"] = q_norm(q_mul(q_conj(cs_q[p_hrn]), cs_q["HumanoidRootNode"]))

    # LowerTorso carries pelvis world orientation (aim + anatomical left)
    cs_pos["LowerTorso"] = pel_cm.copy()
    cs_q["LowerTorso"] = orient_bone(
        l4_skel.rest_cs_q["LowerTorso"], rest_aim["LowerTorso"], np.array([1.0, 0.0, 0.0]),
        target_dirs["LowerTorso"], pel_left
    )
    local_pos["LowerTorso"] = np.array([0.0, 0.0, 0.0])
    local_q["LowerTorso"] = q_norm(q_mul(q_conj(cs_q["HumanoidRootNode"]), cs_q["LowerTorso"]))

    # Walk remaining driven bones top-down
    driven_set = set(DRIVEN_L4_BONES)
    for bn in l4_skel.order:
        if bn in ("Darkness", "Root", "HumanoidRootNode", "LowerTorso"):
            continue
        if bn not in driven_set:
            continue
        p = l4_skel.parent[bn]
        pos_b = cs_pos[p] + q_rot(cs_q[p], l4_skel.rest_local_pos[bn])
        q_def = q_norm(q_mul(cs_q[p], l4_skel.rest_local_q[bn]))

        if bn in ("UpperTorso", "Spine", "Chest", "Head", "NeckMid", "HeadBase"):
            w_ch = {"UpperTorso": 0.35, "Spine": 0.70, "Chest": 1.0}.get(bn, 1.0)
            lat = head_left if bn in ("Head", "NeckMid", "HeadBase") else ((1.0 - w_ch) * pel_left + w_ch * chest_left)
            if np.linalg.norm(lat) < 1e-5:
                lat = chest_left
            q_b = orient_bone(l4_skel.rest_cs_q[bn], rest_aim[bn], np.array([1.0, 0.0, 0.0]), target_dirs[bn], lat)
        elif bn in L4_AIM_CHILD:
            aim_local = q_rot(q_conj(l4_skel.rest_cs_q[bn]), rest_aim[bn])
            cur_aim_w = q_rot(q_def, aim_local)
            q_swing = q_from_vecs(cur_aim_w, target_dirs[bn])
            q_b = q_norm(q_mul(q_swing, q_def))
        else:
            q_b = q_def

        cs_pos[bn] = pos_b
        cs_q[bn] = q_b
        local_pos[bn] = l4_skel.rest_local_pos[bn].copy()
        local_q[bn] = q_norm(q_mul(q_conj(cs_q[p]), q_b))

    # Ground contact clamp: L4 shoes touch z=0 when ToeBase z = 8.185 cm
    toe_rest_z = float(l4_skel.rest_cs_pos["LeftToeBase"][2])  # ~8.185 cm
    min_toe_z = min(cs_pos["LeftToeBase"][2], cs_pos["RightToeBase"][2], cs_pos["LeftFoot"][2] - 7.0, cs_pos["RightFoot"][2] - 7.0)
    min_body_z = min(cs_pos["LowerTorso"][2], cs_pos["DynamicHead"][2])
    dz = 0.0
    if cs_pos["LowerTorso"][2] > 55.0:
        # Standing / airborne
        if min_toe_z < toe_rest_z:
            dz = toe_rest_z - min_toe_z
        elif min_toe_z < toe_rest_z + 11.0:
            dz = toe_rest_z - min_toe_z
    else:
        # Knockdown / supine on ground
        if min_body_z < 12.0:
            dz = 12.0 - min_body_z
        if min_toe_z + dz < toe_rest_z - 2.0:
            dz = max(dz, (toe_rest_z - 2.0) - min_toe_z)

    if abs(dz) > 1e-4:
        for bn in cs_pos:
            if bn not in ("Darkness", "Root"):
                cs_pos[bn] = cs_pos[bn] + np.array([0.0, 0.0, dz])
        local_pos["HumanoidRootNode"] = q_rot(q_conj(cs_q[p_hrn]), cs_pos["HumanoidRootNode"] - cs_pos[p_hrn])

    return local_pos, local_q, cs_pos

def main():
    t0 = time.time()
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-compiled", required=True)
    ap.add_argument("--quinn-skel", required=True)
    ap.add_argument("--styled-skel", required=True)
    ap.add_argument("--out-compiled", required=True)
    args = ap.parse_args()

    src = json.load(open(args.in_compiled, encoding="utf-8"))
    q_skel = RefSkeleton(json.load(open(args.quinn_skel, encoding="utf-8"))["quinn"])
    st_all = json.load(open(args.styled_skel, encoding="utf-8"))
    st_skels = {
        "A": RefSkeleton(st_all["dark_v17e"]),
        "B": RefSkeleton(st_all["shadow_v17e"]),
    }

    n_frames = int(src["n_frames"])
    out_actors = {}
    world_by_slot = {"A": [], "B": []}

    for slot, cid, st_key, yaw in [
        ("A", "dark", "dark_v17e", -90.0),
        ("B", "shadow", "shadow_v17e", 90.0),
    ]:
        q_tracks = src["actors"][slot]["tracks"]
        l4_skel = st_skels[slot]
        tracks = {bn: {"pos": [], "rot": []} for bn in DRIVEN_L4_BONES}
        key_wb = ["LowerTorso", "Chest", "DynamicHead", "LeftHand", "RightHand", "LeftLowerLeg", "RightLowerLeg", "LeftFoot", "RightFoot", "LeftToeBase", "RightToeBase"]
        w_compact = []

        for fi in range(n_frames):
            q_pos, q_qs = q_skel.fk_from_tracks(q_tracks, fi)
            lpos, lq, wpos = solve_l4_frame(l4_skel, q_skel, q_pos, q_qs, yaw)
            world_by_slot[slot].append(wpos)
            for bn in DRIVEN_L4_BONES:
                p = lpos[bn]; q = lq[bn]
                tracks[bn]["pos"].append([round(float(p[0]) / 100.0, 5), round(float(p[1]) / 100.0, 5), round(float(p[2]) / 100.0, 5)])
                tracks[bn]["rot"].append([round(float(q[0]), 5), round(float(q[1]), 5), round(float(q[2]), 5), round(float(q[3]), 5)])
            w_compact.append({bn: [round(float(wpos[bn][0]), 2), round(float(wpos[bn][1]), 2), round(float(wpos[bn][2]), 2)] for bn in key_wb})

        out_actors[slot] = {
            "id": cid,
            "slot": slot,
            "body": st_key,
            "mesh": st_all[st_key]["mesh"],
            "skeleton": st_all[st_key]["skeleton"],
            "tracks": tracks,
            "world_bones_cm": w_compact,
        }

    elapsed_s = round(time.time() - t0, 3)

    # Compute FX anchor positions for palm blast (contact frame 186, window 180..196)
    fx_events = []
    for cw in src.get("contact_frames", []):
        if cw.get("beat_id") == "b6_palm_blast":
            cf = int(cw["global_frame"])
            frames_fx = []
            for fi in range(max(0, cf - 6), min(n_frames, cf + 11)):
                hp = world_by_slot["A"][fi]["LeftHand"]
                tp = world_by_slot["B"][fi]["Chest"]
                frames_fx.append({
                    "frame": fi,
                    "palm_cm": [round(float(hp[0]), 2), round(float(hp[1]), 2), round(float(hp[2]), 2)],
                    "target_cm": [round(float(tp[0]), 2), round(float(tp[1]), 2), round(float(tp[2]), 2)],
                })
            fx_events.append({
                "type": "palm_blast",
                "beat_id": cw["beat_id"],
                "contact_frame": cf,
                "frames": frames_fx,
            })

    out = {
        "schema_version": "grok_engine_compiled_styled_v1.0",
        "scene_id": src["scene_id"] + "_styled",
        "source_scene_id": src["scene_id"],
        "fps": src["fps"],
        "n_frames": n_frames,
        "duration_s": src["duration_s"],
        "H_cm": src.get("H_cm", 172.0),
        "retarget_time_s": elapsed_s,
        "cast": [
            {"id": "dark", "slot": "A", "body": "dark_v17e", "actor_label": "Fighter_A", "hull_label": "Hull_A_dark_v17e"},
            {"id": "shadow", "slot": "B", "body": "shadow_v17e", "actor_label": "Fighter_B", "hull_label": "Hull_B_shadow_v17e"},
        ],
        "beats": src["beats"],
        "contact_frames": src["contact_frames"],
        "fx_events": fx_events,
        "actors": out_actors,
    }

    os.makedirs(os.path.dirname(os.path.abspath(args.out_compiled)), exist_ok=True)
    with open(args.out_compiled, "w", encoding="utf-8") as fh:
        json.dump(out, fh, separators=(",", ":"))

    # Print quick sanity metrics
    print(f"Retargeted {src['scene_id']} -> styled L4 ({n_frames}f, {len(DRIVEN_L4_BONES)} bones/actor) in {elapsed_s}s")
    for fi in [0, 34, 54, 82, 135, 158, 186, 245, 277]:
        if fi >= n_frames:
            continue
        pa = world_by_slot["A"][fi]["LowerTorso"]; pb = world_by_slot["B"][fi]["LowerTorso"]
        ta = min(world_by_slot["A"][fi]["LeftToeBase"][2], world_by_slot["A"][fi]["RightToeBase"][2])
        tb = min(world_by_slot["B"][fi]["LeftToeBase"][2], world_by_slot["B"][fi]["RightToeBase"][2])
        print(f"  f{fi:3d}  A_pel={np.round(pa,1).tolist()} A_toeZ={ta:.1f}  B_pel={np.round(pb,1).tolist()} B_toeZ={tb:.1f}")
    if fx_events:
        print("  FX palm_blast @ contact:", [x for x in fx_events[0]["frames"] if x["frame"] == 186])

if __name__ == "__main__":
    main()
