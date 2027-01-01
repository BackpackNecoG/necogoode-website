#!/usr/bin/env python3
"""
Grok Fight Engine Scene Compiler (scene_compile.py)
Pure engine pipeline: scene_script.json + move_library_v1 -> scene_compiled.json + resolved_chain.json
No AI anywhere in motion or rendering.
"""
import argparse, json, math, os, time
import numpy as np

# Default paths (overridable via CLI flags)
DEFAULT_LIB = "/workspace/goodolgaming/necogoode-website/web/public/animation/dbzs/aidiscussion/grok/process/move_library_v1"
DEFAULT_RT1_FRAMES = "/workspace/roundtrip-test1/data/roundtrip_test1_frames.json"
DEFAULT_SKEL_INFO = "/workspace/engine-scene-test1/out/skeleton_info.json"

REST_DIRS = {
    "pelvis": np.array([0.0, 0.0, 1.0]),
    "spine_01": np.array([0.0, 0.0, 1.0]),
    "spine_02": np.array([0.0, 0.0, 1.0]),
    "spine_03": np.array([0.0, 0.0, 1.0]),
    "neck_01": np.array([0.0, 0.0, 1.0]),
    "neck_02": np.array([0.0, 0.0, 1.0]),
    "head": np.array([0.0, 0.0, 1.0]),
    "clavicle_l": np.array([0.0, 1.0, 0.0]),
    "upperarm_l": np.array([0.0, 1.0, 0.0]),
    "lowerarm_l": np.array([0.0, 1.0, 0.0]),
    "hand_l": np.array([0.0, 1.0, 0.0]),
    "clavicle_r": np.array([0.0, -1.0, 0.0]),
    "upperarm_r": np.array([0.0, -1.0, 0.0]),
    "lowerarm_r": np.array([0.0, -1.0, 0.0]),
    "hand_r": np.array([0.0, -1.0, 0.0]),
    "thigh_l": np.array([0.0, 0.0, -1.0]),
    "calf_l": np.array([0.0, 0.0, -1.0]),
    "foot_l": np.array([1.0, 0.0, 0.0]),
    "ball_l": np.array([1.0, 0.0, 0.0]),
    "thigh_r": np.array([0.0, 0.0, -1.0]),
    "calf_r": np.array([0.0, 0.0, -1.0]),
    "foot_r": np.array([1.0, 0.0, 0.0]),
    "ball_r": np.array([1.0, 0.0, 0.0]),
}

# Which child bone defines the primary aim direction of each UE5 Mannequin bone
AIM_CHILD = {
    "pelvis": "spine_01",
    "spine_01": "spine_02",
    "spine_02": "spine_03",
    "spine_03": "spine_04",
    "spine_04": "spine_05",
    "spine_05": "neck_01",
    "neck_01": "neck_02",
    "neck_02": "head",
    "clavicle_l": "upperarm_l",
    "upperarm_l": "lowerarm_l",
    "lowerarm_l": "hand_l",
    "clavicle_r": "upperarm_r",
    "upperarm_r": "lowerarm_r",
    "lowerarm_r": "hand_r",
    "thigh_l": "calf_l",
    "calf_l": "foot_l",
    "foot_l": "ball_l",
    "thigh_r": "calf_r",
    "calf_r": "foot_r",
    "foot_r": "ball_r",
}

SOLVE_ORDER = [
    "pelvis",
    "spine_01", "spine_02", "spine_03", "spine_04", "spine_05",
    "neck_01", "neck_02", "head",
    "clavicle_l", "upperarm_l", "lowerarm_l", "hand_l",
    "clavicle_r", "upperarm_r", "lowerarm_r", "hand_r",
    "thigh_l", "calf_l", "foot_l", "ball_l",
    "thigh_r", "calf_r", "foot_r", "ball_r",
]

# ---------- Quaternion math (xyzw, right-handed / UE standard q*v*q^-1) ----------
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

def q_from_axis_angle(axis, rad):
    a = np.asarray(axis, dtype=float)
    n = np.linalg.norm(a)
    if n < 1e-9:
        return np.array([0.0, 0.0, 0.0, 1.0])
    a = a / n
    s = math.sin(0.5 * rad)
    return np.array([a[0]*s, a[1]*s, a[2]*s, math.cos(0.5 * rad)])

def q_slerp(q0, q1, t):
    q0 = q_norm(q0); q1 = q_norm(q1)
    d = float(np.dot(q0, q1))
    if d < 0.0:
        q1 = -q1; d = -d
    if d > 0.9995:
        return q_norm((1.0 - t) * q0 + t * q1)
    th0 = math.acos(min(1.0, d))
    th = th0 * t
    s0 = math.sin(th0 - th) / math.sin(th0)
    s1 = math.sin(th) / math.sin(th0)
    return q_norm(s0 * q0 + s1 * q1)

def v_slerp(u, v, t):
    un = np.linalg.norm(u); vn = np.linalg.norm(v)
    if un < 1e-7: return v / max(vn, 1e-7)
    if vn < 1e-7: return u / max(un, 1e-7)
    u = u / un; v = v / vn
    d = float(np.clip(np.dot(u, v), -1.0, 1.0))
    if d > 0.9995:
        res = (1.0 - t) * u + t * v
        return res / max(np.linalg.norm(res), 1e-7)
    th = math.acos(d)
    s = math.sin(th)
    res = (math.sin((1.0 - t) * th) / s) * u + (math.sin(t * th) / s) * v
    return res / max(np.linalg.norm(res), 1e-7)

# ---------- Library chaining check ----------
def can_chain(a, b):
    ep, sp, ec = a["end_relative_pose"], b["start_relative_pose"], b["entry_conditions"]
    reasons = []
    if ep["posture"] not in ec["postures"] and b["layer_mode"] == "base":
        reasons.append(f"posture:{ep['posture']}!={ec['postures']}")
    if ep["stance"] not in ec["stances"] and "any" not in ec["stances"]:
        reasons.append(f"stance:{ep['stance']}!={ec['stances']}")
    pmin, pmax = ec["pelvis_height_range_H"]
    if not (pmin - 0.05 <= ep["pelvis_height_H"] <= pmax + 0.05) and abs(ep["pelvis_height_H"] - sp["pelvis_height_H"]) > 0.15:
        reasons.append("pelvis_height")
    if abs(ep["torso_yaw_deg"] - sp["torso_yaw_deg"]) > ec["max_yaw_delta_deg"]:
        reasons.append("yaw")
    if ep.get("opponent_distance_H") is not None and sp.get("opponent_distance_H") is not None:
        dmin, dmax = ec["distance_range_H"]
        if not (dmin - 0.15 <= ep["opponent_distance_H"] <= dmax + 0.15):
            reasons.append("distance")
    return (len(reasons) == 0), reasons

# ---------- Extract world-space bone directions & pelvis in height-H coords ----------
# Canonical stage space: X = screen right (-X = Dark/A, +X = Shadow/B), Y = toward camera (+Y = camera), Z = up (0 = floor)
def swap_lr_name(bn):
    if bn.endswith("_l"): return bn[:-2] + "_r"
    if bn.endswith("_r"): return bn[:-2] + "_l"
    return bn

def extract_move_frames(move_json, lib_root, rt1_frames_path):
    mid = move_json["move_id"]
    if mid == "move.clinch.rising_knee_roundtrip_v1":
        # Load full 24-bone data from roundtrip_test1_frames.json
        p = rt1_frames_path
        if not os.path.exists(p):
            p = os.path.join(os.path.dirname(lib_root), "roundtrip_test1", "roundtrip_test1_frames.json")
        rt = json.load(open(p, encoding="utf-8"))
        out = []
        for fr in rt["frames"]:
            rec = {}
            for slot, cname in [("A", "Dark"), ("B", "Shadow")]:
                sk = fr["characters"][cname]["skeleton"]
                pel = np.array(sk["pelvis_world_pos_H"], dtype=float)
                # Map capture (x, y_away, z_up) -> stage (x, -y_away, z_up)
                pel_st = np.array([pel[0], -pel[1], pel[2]])
                bdirs = {}
                for bn, bdata in sk["bones"].items():
                    if bn not in REST_DIRS:
                        continue
                    q = np.array(bdata["rot_quat_xyzw"], dtype=float)
                    d = q_rot(q, REST_DIRS[bn])
                    bdirs[bn] = np.array([d[0], -d[1], d[2]])
                # Fill spine_04/05 from spine_03
                bdirs.setdefault("spine_04", bdirs.get("spine_03", np.array([0.0, 0.0, 1.0])))
                bdirs.setdefault("spine_05", bdirs.get("spine_03", np.array([0.0, 0.0, 1.0])))
                rec[slot] = {"pelvis_H": pel_st, "dirs": bdirs}
            out.append(rec)
        return out

    # Standard move_clip_v1.0 (e.g., move.capture.*)
    out = []
    for fr in move_json["bones_per_frame"]:
        rec = {}
        for slot in ["A", "B"]:
            if slot not in fr["actors"]:
                continue
            ad = fr["actors"][slot]
            pel = np.array(ad["root_pos_m"], dtype=float)
            pel_st = np.array([pel[0], -pel[1], pel[2]])
            bdirs = {}
            for bn, bdata in ad["bones"].items():
                if bn not in REST_DIRS or not bdata.get("quat_xyzw"):
                    continue
                q = np.array(bdata["quat_xyzw"], dtype=float)
                d = q_rot(q, REST_DIRS[bn])
                bdirs[bn] = np.array([d[0], -d[1], d[2]])
            bdirs.setdefault("spine_04", bdirs.get("spine_03", np.array([0.0, 0.0, 1.0])))
            bdirs.setdefault("spine_05", bdirs.get("spine_03", np.array([0.0, 0.0, 1.0])))
            rec[slot] = {"pelvis_H": pel_st, "dirs": bdirs}
        out.append(rec)
    return out

def mirror_x_and_swap_roles(frames):
    """Mirror across X=0 and swap A<->B + _l<->_r so the right-side fighter (B) becomes the attacker."""
    out = []
    for fr in frames:
        new_fr = {}
        for dst_slot, src_slot in [("A", "B"), ("B", "A")]:
            s = fr[src_slot]
            pel = np.array([-s["pelvis_H"][0], s["pelvis_H"][1], s["pelvis_H"][2]])
            dirs = {}
            for bn, d in s["dirs"].items():
                mbn = swap_lr_name(bn)
                dirs[mbn] = np.array([-d[0], d[1], d[2]])
            new_fr[dst_slot] = {"pelvis_H": pel, "dirs": dirs}
        out.append(new_fr)
    return out

def resample_frames(frames, src_start, src_end, target_frames):
    src_start = max(0, int(src_start))
    src_end = min(len(frames) - 1, int(src_end))
    out = []
    for i in range(target_frames):
        u = i / max(1, target_frames - 1)
        f = src_start + u * (src_end - src_start)
        i0 = int(math.floor(f))
        i1 = min(src_end, i0 + 1)
        alpha = f - i0
        fr = {}
        for slot in ["A", "B"]:
            p = (1.0 - alpha) * frames[i0][slot]["pelvis_H"] + alpha * frames[i1][slot]["pelvis_H"]
            dirs = {}
            for bn in frames[i0][slot]["dirs"]:
                dirs[bn] = v_slerp(frames[i0][slot]["dirs"][bn], frames[i1][slot]["dirs"].get(bn, frames[i0][slot]["dirs"][bn]), alpha)
            fr[slot] = {"pelvis_H": p, "dirs": dirs}
        out.append(fr)
    return out

# ---------- Exact UE5 Mannequin Reference Skeleton FK + Local Track Solver ----------
class UESkeletonSolver:
    def __init__(self, skel_info):
        self.bones = {b["name"]: b for b in skel_info["bones"]}
        self.order = [b["name"] for b in skel_info["bones"]]
        self.rest_cs_pos = {b["name"]: np.array(b["cs_pos_cm"], dtype=float) for b in skel_info["bones"]}
        self.rest_cs_q = {b["name"]: q_norm(np.array(b["cs_quat_xyzw"], dtype=float)) for b in skel_info["bones"]}
        self.parent = {b["name"]: b["parent"] for b in skel_info["bones"]}
        # Compute exact rest local pos & quat for every bone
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
        # Rest aim direction in component space for each bone in AIM_CHILD
        self.rest_aim_cs = {}
        for bn, ch in AIM_CHILD.items():
            if bn in self.rest_cs_pos and ch in self.rest_cs_pos:
                v = self.rest_cs_pos[ch] - self.rest_cs_pos[bn]
                n = np.linalg.norm(v)
                self.rest_aim_cs[bn] = v / n if n > 1e-6 else np.array([0.0, 0.0, 1.0])

    def solve_frame(self, pelvis_pos_cm, bone_dirs_world, facing_yaw_deg):
        """
        Compute exact UE5 local bone transforms (for AnimationDataController) and world bone positions (cm).
        facing_yaw_deg: -90 for Dark (slot A, facing +X), +90 for Shadow (slot B, facing -X).
        """
        # Base yaw rotation that turns Quinn (+Y front, +X left) to face +X (-90 deg) or -X (+90 deg)
        q_face = q_from_axis_angle([0.0, 0.0, 1.0], math.radians(facing_yaw_deg))

        cs_pos = {}
        cs_q = {}
        local_pos = {}
        local_q = {}

        # Root stays at origin identity (pelvis carries full world position in cm!)
        cs_pos["root"] = np.array([0.0, 0.0, 0.0])
        cs_q["root"] = np.array([0.0, 0.0, 0.0, 1.0])
        local_pos["root"] = np.array([0.0, 0.0, 0.0])
        local_q["root"] = np.array([0.0, 0.0, 0.0, 1.0])

        # Pelvis: placed at pelvis_pos_cm, oriented with q_face * rest_pelvis + swing toward spine direction
        pel_dir = bone_dirs_world.get("pelvis", np.array([0.0, 0.0, 1.0]))
        pel_dir = pel_dir / max(np.linalg.norm(pel_dir), 1e-7)
        q_pel_base = q_norm(q_mul(q_face, self.rest_cs_q["pelvis"]))
        base_up = q_rot(q_face, self.rest_aim_cs["pelvis"])
        q_swing_pel = q_from_vecs(base_up, pel_dir)
        cs_q["pelvis"] = q_norm(q_mul(q_swing_pel, q_pel_base))
        cs_pos["pelvis"] = pelvis_pos_cm.copy()
        local_pos["pelvis"] = pelvis_pos_cm.copy()
        local_q["pelvis"] = cs_q["pelvis"].copy()

        # Walk hierarchy top-down
        for bn in self.order:
            if bn in ("root", "pelvis"):
                continue
            p = self.parent[bn]
            if p not in cs_pos:
                continue
            # Default position & orientation from parent + rest local transform
            pos_b = cs_pos[p] + q_rot(cs_q[p], self.rest_local_pos[bn])
            q_default_cs = q_norm(q_mul(cs_q[p], self.rest_local_q[bn]))

            # If this bone has an aim child and a target world direction, apply minimal swing in world space
            if bn in self.rest_aim_cs and bn in bone_dirs_world:
                target_d = bone_dirs_world[bn]
                tn = np.linalg.norm(target_d)
                if tn > 1e-5:
                    target_d = target_d / tn
                    # Current aim direction in world space if we kept rest local rotation:
                    # Wait: in rest pose, aim vector in bone-local coords is q_rest_cs^-1 * rest_aim_cs
                    aim_local = q_rot(q_conj(self.rest_cs_q[bn]), self.rest_aim_cs[bn])
                    cur_aim_world = q_rot(q_default_cs, aim_local)
                    q_swing = q_from_vecs(cur_aim_world, target_d)
                    q_b_cs = q_norm(q_mul(q_swing, q_default_cs))
                else:
                    q_b_cs = q_default_cs
            else:
                q_b_cs = q_default_cs

            cs_pos[bn] = pos_b
            cs_q[bn] = q_b_cs
            local_pos[bn] = self.rest_local_pos[bn].copy()
            local_q[bn] = q_norm(q_mul(q_conj(cs_q[p]), q_b_cs))

        # Ground contact clamp: ensure lowest foot/ball does not sink below z=0 (and lift if standing)
        min_z = min(cs_pos.get(b, np.array([0, 0, 999]))[2] for b in ["foot_l", "foot_r", "ball_l", "ball_r", "pelvis", "head"])
        dz = 0.0
        if min_z < 0.5:
            dz = 0.5 - min_z
        elif min_z < 12.0 and cs_pos["pelvis"][2] > 55.0:
            # Planted standing frame: gently seat lowest foot on floor (z=1.0 cm)
            dz = 1.0 - min_z
        if abs(dz) > 1e-4:
            for bn in cs_pos:
                if bn != "root":
                    cs_pos[bn] = cs_pos[bn] + np.array([0.0, 0.0, dz])
            local_pos["pelvis"] = cs_pos["pelvis"].copy()

        return local_pos, local_q, cs_pos, cs_q

def main():
    t0 = time.time()
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True, help="Path to scene_script.json")
    ap.add_argument("--out-compiled", required=True, help="Output scene_compiled.json")
    ap.add_argument("--out-chain", required=True, help="Output resolved_chain.json")
    ap.add_argument("--lib", default=DEFAULT_LIB)
    ap.add_argument("--rt1-frames", default=DEFAULT_RT1_FRAMES)
    ap.add_argument("--skel-info", default=DEFAULT_SKEL_INFO)
    args = ap.parse_args()

    script = json.load(open(args.script, encoding="utf-8"))
    skel_info_all = json.load(open(args.skel_info, encoding="utf-8"))
    fps = int(script.get("fps", 30))
    H_cm = float(script.get("H_cm", 172.0))
    cast = script["cast"]

    solvers = {}
    for c in cast:
        body = c.get("body", "quinn").lower()
        if body not in skel_info_all:
            body = "quinn"
        solvers[c["slot"]] = UESkeletonSolver(skel_info_all[body])

    # Load all library moves referenced by beats
    loaded_moves = {}
    for b in script["beats"]:
        mid = b["move_id"]
        if mid not in loaded_moves:
            mp = os.path.join(args.lib, "moves", f"{mid}.json")
            loaded_moves[mid] = json.load(open(mp, encoding="utf-8"))

    # Compile beats with chaining checks, resampling, alignment, and 4-frame slerp crossfades
    timeline = []  # list of {"A": {pelvis_H, dirs}, "B": {pelvis_H, dirs}}
    resolved_beats = []
    contact_frames = []
    prev_move = None

    for bi, b in enumerate(script["beats"]):
        mid = b["move_id"]
        m = loaded_moves[mid]
        chain_ok, chain_reasons = (True, []) if prev_move is None else can_chain(prev_move, m)
        prev_move = m

        raw = extract_move_frames(m, args.lib, args.rt1_frames)
        if b.get("swap_roles", False):
            raw = mirror_x_and_swap_roles(raw)

        src_s = int(b.get("src_start", 0))
        src_e = int(b.get("src_end", len(raw) - 1))
        tgt_n = int(b.get("target_frames", max(8, round((src_e - src_s + 1) * fps / float(m["fps"])))))
        seg = resample_frames(raw, src_s, src_e, tgt_n)
        sep_scale = float(b.get("sep_scale", 1.0))
        if abs(sep_scale - 1.0) > 1e-4:
            for fr in seg:
                mid_x = 0.5 * (fr["A"]["pelvis_H"][0] + fr["B"]["pelvis_H"][0])
                for slot in ["A", "B"]:
                    dx = fr[slot]["pelvis_H"][0] - mid_x
                    fr[slot]["pelvis_H"][0] = mid_x + dx * sep_scale

        # Keep exact relative separation (pos_B - pos_A), align stage midpoint smoothly to previous beat's midpoint
        if timeline:
            prev_mid = 0.5 * (timeline[-1]["A"]["pelvis_H"] + timeline[-1]["B"]["pelvis_H"])
            cur_mid = 0.5 * (seg[0]["A"]["pelvis_H"] + seg[0]["B"]["pelvis_H"])
            shift_x = float(prev_mid[0] - cur_mid[0])
            # Clamp stage drift within [-0.45H, +0.45H] so both fighters stay centered in locked wide frame
            if abs(prev_mid[0]) > 0.35:
                shift_x *= 0.5
            for fr in seg:
                for slot in ["A", "B"]:
                    fr[slot]["pelvis_H"] = fr[slot]["pelvis_H"] + np.array([shift_x, 0.0, 0.0])

        blend = int(b.get("blend_frames", 4)) if timeline else 0
        blend = min(blend, len(timeline), len(seg) - 1) if blend > 0 else 0
        g_start = len(timeline) - blend

        # Apply 4-frame slerp crossfade on overlap
        for k in range(blend):
            w = (k + 1) / float(blend + 1)
            # Smoothstep
            w = w * w * (3.0 - 2.0 * w)
            idx_tl = g_start + k
            for slot in ["A", "B"]:
                p0 = timeline[idx_tl][slot]["pelvis_H"]
                p1 = seg[k][slot]["pelvis_H"]
                timeline[idx_tl][slot]["pelvis_H"] = (1.0 - w) * p0 + w * p1
                d0 = timeline[idx_tl][slot]["dirs"]
                d1 = seg[k][slot]["dirs"]
                for bn in d1:
                    d0[bn] = v_slerp(d0.get(bn, d1[bn]), d1[bn], w)

        # Append remainder of segment
        timeline.extend(seg[blend:])
        g_end = len(timeline) - 1

        # Map peak contact frame from source to global frame
        cw_list = m.get("contact_windows", [])
        g_contact = None
        cw_meta = None
        if cw_list and b.get("contact_label"):
            cw = cw_list[0]
            pk = float(b.get("contact_src_frame", cw["peak_frame"]))
            if src_e > src_s:
                u = np.clip((pk - src_s) / float(src_e - src_s), 0.0, 1.0)
            else:
                u = 0.5
            g_contact = int(round(g_start + u * (tgt_n - 1)))
            atk = cw.get("attacker_slot", "A")
            dfn = cw.get("defender_slot", "B")
            if b.get("swap_roles", False):
                atk, dfn = ("B" if atk == "A" else "A"), ("B" if dfn == "A" else "A")
            cw_meta = {
                "global_frame": g_contact,
                "beat_id": b["beat_id"],
                "label": b["contact_label"],
                "move_id": mid,
                "attacker_slot": atk,
                "defender_slot": dfn,
                "effector": cw.get("effector", "fist"),
                "target_region": cw.get("target_region", "body"),
                "kind": cw.get("kind", "hit"),
            }
            contact_frames.append(cw_meta)

        resolved_beats.append({
            "beat_index": bi,
            "beat_id": b["beat_id"],
            "label": b["label"],
            "move_id": mid,
            "swap_roles": bool(b.get("swap_roles", False)),
            "src_frames": [src_s, src_e],
            "global_frames": [g_start, g_end],
            "blend_in_frames": blend,
            "can_chain_from_prev": chain_ok,
            "can_chain_reasons": chain_reasons,
            "contact_frame": g_contact,
            "contact_label": b.get("contact_label"),
        })

    n_frames = len(timeline)
    # Gentle 3-frame smoothing on pelvis position across beat blend windows to reduce seam foot slide
    for rb in resolved_beats[1:]:
        gs = rb["global_frames"][0]
        for fi in range(max(1, gs - 2), min(n_frames - 1, gs + rb["blend_in_frames"] + 2)):
            for slot in ["A", "B"]:
                timeline[fi][slot]["pelvis_H"] = (
                    0.25 * timeline[fi - 1][slot]["pelvis_H"]
                    + 0.50 * timeline[fi][slot]["pelvis_H"]
                    + 0.25 * timeline[fi + 1][slot]["pelvis_H"]
                )

    # Solve exact UE5 Mannequin local tracks & world bone positions for each cast member
    # Tracked bones we write into AnimationDataController (all 26 key bones)
    track_bones = ["root"] + SOLVE_ORDER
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
                p = lpos[bn]
                q = lq[bn]
                tracks[bn]["pos"].append([round(float(p[0]), 3), round(float(p[1]), 3), round(float(p[2]), 3)])
                tracks[bn]["rot"].append([round(float(q[0]), 5), round(float(q[1]), 5), round(float(q[2]), 5), round(float(q[3]), 5)])

        # Also store compact key world bone positions for diagnostics/engine consumers
        key_wb = ["pelvis", "spine_03", "head", "hand_l", "hand_r", "calf_l", "calf_r", "foot_l", "foot_r"]
        w_compact = []
        for fi in range(n_frames):
            wp = world_pos_by_slot[slot][fi]
            w_compact.append({bn: [round(float(wp[bn][0]), 2), round(float(wp[bn][1]), 2), round(float(wp[bn][2]), 2)] for bn in key_wb if bn in wp})

        actors_compiled[slot] = {
            "id": c["id"],
            "slot": slot,
            "body": c.get("body", "quinn").lower(),
            "skin": c.get("skin", "dark_v1"),
            "tracks": tracks,
            "world_bones_cm": w_compact,
        }

    # Geometric verification: contact distances (cm), limb pass-through, planted foot sliding
    def effector_bones(eff):
        e = (eff or "").lower()
        if "knee" in e: return ["calf_r", "calf_l"]
        if "l_fist" in e: return ["hand_l", "lowerarm_l"]
        if "r_fist" in e: return ["hand_r", "lowerarm_r"]
        if "forearm" in e: return ["hand_l", "hand_r", "lowerarm_l", "lowerarm_r"]
        return ["hand_l", "hand_r"]

    def target_bones(tgt):
        t = (tgt or "").lower()
        if "head" in t or "nose" in t or "face" in t or "neck" in t:
            return ["head", "neck_02", "spine_05"]
        if "forearm" in t:
            return ["lowerarm_l", "lowerarm_r", "hand_l", "hand_r", "head"]
        return ["spine_03", "spine_04", "spine_02", "pelvis"]

    for cw in contact_frames:
        fi = cw["global_frame"]
        # Check +-2 frame window around peak to get closest contact distance
        best_d = 9999.0
        best_f = fi
        eb = effector_bones(cw["effector"])
        tb = target_bones(cw["target_region"])
        for fchk in range(max(0, fi - 2), min(n_frames, fi + 3)):
            wa = world_pos_by_slot[cw["attacker_slot"]][fchk]
            wb = world_pos_by_slot[cw["defender_slot"]][fchk]
            for e in eb:
                for t in tb:
                    if e in wa and t in wb:
                        d = float(np.linalg.norm(wa[e] - wb[t]))
                        if d < best_d:
                            best_d = d
                            best_f = fchk
        # Approximate surface clearance (hand-to-knuckle ~8cm, torso/head radius ~10cm; 0 for miss/evade)
        surf_offset = 0.0 if cw["kind"] == "miss" else (14.0 if "knee" in (cw["effector"] or "").lower() else 16.0)
        cw["joint_dist_cm"] = round(best_d, 1)
        cw["measured_dist_cm"] = round(max(0.0, best_d - surf_offset), 1)
        cw["closest_frame"] = best_f

    # Pass-through check (pelvis X crossing)
    passthrough_frames = []
    for fi in range(n_frames):
        xa = world_pos_by_slot["A"][fi]["pelvis"][0]
        xb = world_pos_by_slot["B"][fi]["pelvis"][0]
        if xa > xb - 10.0:
            passthrough_frames.append(fi)

    # Planted foot sliding check (consecutive frame horizontal displacement while foot z < 4 cm and speed < 2 cm/f? Measure max per-frame & planted-span drift)
    foot_slide = {}
    for slot in ["A", "B"]:
        max_step_cm = 0.0
        planted_steps = []
        for fb in ["foot_l", "foot_r"]:
            for fi in range(1, n_frames):
                p0 = world_pos_by_slot[slot][fi - 1][fb]
                p1 = world_pos_by_slot[slot][fi][fb]
                # Planted = both frames on floor (z < 9.5 cm) and foot stationary/planted (< 5.0 cm/f; faster is an active step)
                if p0[2] < 9.5 and p1[2] < 9.5:
                    dxy = float(np.hypot(p1[0] - p0[0], p1[1] - p0[1]))
                    if dxy < 5.0:
                        planted_steps.append(dxy)
                        if dxy > max_step_cm:
                            max_step_cm = dxy
        foot_slide[slot] = {
            "median_frame_slide_cm": round(float(np.median(planted_steps)), 2) if planted_steps else 0.0,
            "p95_frame_slide_cm": round(float(np.percentile(planted_steps, 95)), 2) if planted_steps else 0.0,
            "max_frame_slide_cm": round(max_step_cm, 2),
        }

    elapsed_s = round(time.time() - t0, 3)

    compiled = {
        "schema_version": "grok_engine_compiled_v1.0",
        "scene_id": script["scene_id"],
        "fps": fps,
        "n_frames": n_frames,
        "duration_s": round(n_frames / float(fps), 3),
        "H_cm": H_cm,
        "cast": cast,
        "beats": resolved_beats,
        "contact_frames": contact_frames,
        "actors": actors_compiled,
    }
    chain_out = {
        "scene_id": script["scene_id"],
        "fps": fps,
        "n_frames": n_frames,
        "duration_s": round(n_frames / float(fps), 3),
        "compile_time_s": elapsed_s,
        "cast": cast,
        "beats": resolved_beats,
        "contact_frames": contact_frames,
        "qa": {
            "passthrough_frames": len(passthrough_frames),
            "foot_slide_planted": foot_slide,
        },
    }

    os.makedirs(os.path.dirname(os.path.abspath(args.out_compiled)), exist_ok=True)
    with open(args.out_compiled, "w", encoding="utf-8") as fh:
        json.dump(compiled, fh, separators=(",", ":"))
    with open(args.out_chain, "w", encoding="utf-8") as fh:
        json.dump(chain_out, fh, indent=2)

    print(f"Compiled {script['scene_id']}: {n_frames} frames ({n_frames/fps:.2f}s @ {fps}fps) in {elapsed_s}s")
    print(f"Contacts: {[(c['label'], c['global_frame'], str(c['measured_dist_cm'])+'cm') for c in contact_frames]}")
    print(f"QA: passthrough={len(passthrough_frames)}, foot_slide={foot_slide}")

if __name__ == "__main__":
    main()
