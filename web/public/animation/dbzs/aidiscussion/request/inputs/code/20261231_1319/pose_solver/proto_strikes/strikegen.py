"""proto_strikes/strikegen.py - DEV PROTOTYPE (strategy / Neco priority 2026-12-31), PROTOTYPE, not counted.

A coordinate SPEC (proto-strike-spec/0, see SPEC_FORMAT.md) -> full-body strike motion for a MEASURED attacker body against a
MEASURED target body, by IK + FK on the real skeletons (engine/joint_law.py Pose + _ik2_core: hinge-only elbows / knees, legal
range), fist shape from pose_solver/hand_shapes.json written as finger channels. Output = a goode-choreo/1 choreo (the engine
run format: actors[].rot local quats wxyz, loc, joints) + strikes[] so hit_contact / joint_law / place_check / motion_packet
read it unchanged.

Outside the fight release scope: imports live engine / physics_check / pose_solver modules READ-ONLY, writes only under
pose_solver/proto_strikes/. Everything changeable is in config/*.json or the spec (no per-body numbers in code: stance and
landmarks are fractions of the measured height / measured skin).
"""
import copy, datetime, hashlib, json, math, os, sys
import numpy as np

AS = "C:/AI/Tools/anim-studio"
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (AS + "/engine", AS + "/physics_check", AS + "/pose_solver"):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import joint_law as JL      # noqa: E402
import profiles as PR       # noqa: E402
import hand_shapes as HS    # noqa: E402

CFG = json.load(open(os.path.join(HERE, "config", "proto_strikes.json"), encoding="utf-8"))
Z = np.array([0, 0, 1.0])
BODY_BONES = ["Chest", "Head", "HeadBase", "LeftClavicle", "LeftFoot", "LeftHand", "LeftLowerArm", "LeftLowerLeg", "LeftToeBase",
              "LeftUpperArm", "LeftUpperLeg", "LowerTorso", "NeckMid", "RightClavicle", "RightFoot", "RightHand", "RightLowerArm",
              "RightLowerLeg", "RightToeBase", "RightUpperArm", "RightUpperLeg", "Root", "Spine", "UpperTorso"]
SIDE = {"L": "Left", "R": "Right"}


def unit(v):
    v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-12)


def Rz(deg):
    return JL.axang(Z, deg)


def ease(u, kind="smooth"):
    u = float(min(1.0, max(0.0, u)))
    if kind == "linear":
        return u
    if kind == "accel":                     # strike launch: slow start, fastest INTO the contact (no zero-velocity arrival)
        return u ** CFG["launch_accel_pow"]
    if isinstance(kind, str) and kind.startswith("accel:"):
        return u ** float(kind.split(":")[1])
    if kind == "decel":
        return 1 - (1 - u) ** 2
    return u * u * (3 - 2 * u)


def ramp(t, a, b, kind="smooth"):
    if b <= a:
        return 1.0 if t >= b else 0.0
    return ease((t - a) / (b - a), kind)


# ------------------------------------------------------------------ body
class Body:
    """one measured body: rest rig (joint_law JRig), height, hand frames, knuckle point, choreo profile block"""
    def __init__(self, name):
        self.name = name
        self.pid = PR.resolve(name)
        self.prof = PR.get(self.pid)
        self.rig_json = self.prof["rig_json"]
        self.rig = JL.get_rig(self.rig_json)
        B = self.rig.B
        self.H = float(self.prof.get("height_m") or max(max(b["head"][2], b["tail"][2]) for b in B.values()))
        self.hf = {s: HS.hand_frame(self.rig_json, s) for s in ("L", "R")}
        self.knuck = {}
        for s in ("L", "R"):
            S = SIDE[s]; A = B[S + "Hand"]["A"]
            k = 0.5 * (B[S + "HandIndex1"]["head"] + B[S + "HandMiddle1"]["head"])
            self.knuck[s] = A.T @ (k - B[S + "Hand"]["head"])            # hand-local knuckle point (fixed: metacarpals unflexed)
        self.fingers = {s: [n for n in self.rig.order if n.startswith(SIDE[s] + "Hand") and n != SIDE[s] + "Hand"] for s in ("L", "R")}
        self.ball_rest = {s: B[SIDE[s] + "ToeBase"]["head"].copy() for s in ("L", "R")}
        self.ankle_rest = {s: B[SIDE[s] + "Foot"]["head"].copy() for s in ("L", "R")}
        self.floor_lift = 0.0                                   # set by measure_floor(): soles on z = 0 (the contact law's floor)
        import place_check as PCK
        C, nh = PCK.law_proxy(self.pid)
        bn = np.asarray(C.names)[np.asarray(C.bone)[:nh]]; Vr = np.asarray(C.V)[:nh]
        self.sole_under_ball = {}
        for s in ("L", "R"):
            m = np.isin(bn, [SIDE[s] + "Foot", SIDE[s] + "ToeBase"]) & (np.linalg.norm(Vr[:, :2] - self.ball_rest[s][:2], axis=1) < 0.04)
            self.sole_under_ball[s] = float(self.ball_rest[s][2] - Vr[m, 2].min()) if m.any() else 0.0

    def new_pose(self):
        return JL.Pose(self.rig, {}, {}, {})

    def choreo_profile(self):
        p = {"name": self.pid.replace("-p2", ""), "capsules": self.pid if self.pid.endswith("-p2") else self.pid + "-p2",
             "rest_json": self.rig_json}
        src = CFG.get("render_profiles", {}).get(p["name"])
        if src:
            p = dict(json.load(open(src[0], encoding="utf-8"))["actors"][src[1]]["profile"])
        return p


# ------------------------------------------------------------------ pose helpers (joint_law Pose: R local, G world 4x4)
def _parent_frame(P, n):
    p = P.rig.parent[n]
    Mr = P.rig.Mrel[n][:3, :3] if p else P.rig.B[n]["M"][:3, :3]
    return (P.G[p][:3, :3] @ Mr) if p else Mr


def rot_world(P, n, Rw):
    """pre-multiply bone n's world rotation by Rw (about its head); children follow"""
    P.fk()
    P.R[n] = JL.orth(_parent_frame(P, n).T @ Rw @ P.G[n][:3, :3])
    P.fk()


def set_world(P, n, Gdes):
    P.fk()
    P.R[n] = JL.orth(_parent_frame(P, n).T @ Gdes)
    P.fk()


def hand_world(body, s, f_des, n_des):
    """hand bone world rotation that puts the hand's measured finger axis on f_des and palm normal on n_des"""
    hf = body.hf[s]; A = body.rig.B[SIDE[s] + "Hand"]["A"]
    fl, nl = A.T @ hf["f"], A.T @ hf["n"]
    f = unit(f_des); n = unit(np.asarray(n_des, float) - f * float(np.dot(n_des, f)))
    return np.column_stack([f, n, np.cross(f, n)]) @ np.column_stack([fl, nl, np.cross(fl, nl)]).T @ A


# ------------------------------------------------------------------ skin landmarks (physics_check proxy, the gates' skin)
def skin_landmarks(body, P):
    """face-front landmarks on the posed HARD skin (place_check.law_proxy = what the gates measure): world point + outward
    normal, plus a HeadBase-local anchor so they ride with the head. Axes from the head: fwd = face direction, left = body left."""
    import place_check as PCK, choreo_fk as CF, hit_contact as HC
    C, nh = PCK.law_proxy(body.pid)
    act = actor_from_poses(body, [P], fingers=True)
    D, H, _ = CF.pose_frames(act, body.rig_json, [0])[0]
    V, N = C.pose(D, H)
    V, N = np.asarray(V)[:nh], np.asarray(N)[:nh]
    hb = HC.effector_bones("head", C.rig) or []
    ids = [C.names.index(b) for b in hb if b in C.names]
    m = np.isin(np.asarray(C.bone)[:nh], ids)
    Vh, Nh = V[m], N[m]
    Gh = P.G["HeadBase"]
    face = unit(Gh[:3, :3] @ body.rig.B["HeadBase"]["A"].T @ np.array([0, -1.0, 0]))     # rest faces -Y
    fwd = unit(face - Z * face[2]); left = np.cross(Z, fwd)
    nose_z = float(P.G["NoseTip"][2, 3]) if "NoseTip" in P.G else float(Vh[np.argmax(Vh @ fwd), 2])
    c = Vh.mean(0)
    fw, lf, up = (Vh - c) @ fwd, (Vh - c) @ left, Vh[:, 2]
    L = {}

    def pick(mask, score, name):
        idx = np.where(mask)[0]
        if not len(idx):
            return
        i = idx[int(np.argmax(score[idx]))]
        L[name] = {"p": Vh[i].copy(), "n": unit(Nh[i])}
    band = CFG["landmark_bands_H"]; hH = body.H
    pick(np.abs(up - nose_z) < band["nose_z"] * hH, fw, "nose")
    fr = fw > fw.max() - band["chin_front"] * hH
    pick(fr & (np.abs(lf) < band["center"] * hH), -up, "under_chin")
    chin_z = float(L["under_chin"]["p"][2]) if "under_chin" in L else nose_z - 0.06
    pick((up > chin_z) & (up < chin_z + band["chin_point_hi"] * hH) & (np.abs(lf) < band["center"] * hH), fw, "chin_point")
    if "chin_point" in L:                                 # mouth: the face front midway between the chin point and the nose
        zc_ = float(L["chin_point"]["p"][2]); zm_ = 0.5 * (zc_ + nose_z); hb_ = 0.25 * (nose_z - zc_)
        pick((np.abs(up - zm_) < hb_) & (np.abs(lf) < band["center"] * hH), fw, "mouth")
    if "chin_point" in L:
        L["chin"] = dict(L["chin_point"])
    jaw = (up > chin_z + band["jaw_lo"] * hH) & (up < nose_z - band["jaw_hi"] * hH) & (fw > fw.max() - band["jaw_front"] * hH)
    pick(jaw, lf, "jaw_L"); pick(jaw, -lf, "jaw_R")
    tmp = (up > nose_z + band["temple_lo"] * hH) & (up < nose_z + band["temple_hi"] * hH)
    pick(tmp, lf + 0.3 * fw, "temple_L"); pick(tmp, -lf + 0.3 * fw, "temple_R")
    pick((up > nose_z + band["forehead_lo"] * hH) & (up < nose_z + band["forehead_hi"] * hH) & (np.abs(lf) < band["center"] * hH), fw, "forehead")
    for s, sg in (("L", 1), ("R", -1)):
        pick((np.abs(up - nose_z) < band["nose_z"] * hH) & (np.abs(lf - sg * band["cheek_side"] * hH) < band["center"] * hH), fw, "cheek_" + s)
    ear = (up > nose_z - band["ear_lo"] * hH) & (up < nose_z + band["ear_hi"] * hH)
    pick(ear, lf, "ear_L"); pick(ear, -lf, "ear_R")
    Ginv = np.linalg.inv(Gh)
    for k, v in L.items():
        v["bone"] = "HeadBase"; v["anchor"] = (Ginv @ np.append(v["p"], 1.0))[:3]
    # torso landmarks on the front skin (merged v50: St sternum, N navel), anchored to their bones
    tb = [n for n in ("LowerTorso", "Spine", "UpperTorso", "Chest") if n in C.names]
    mt = np.isin(np.asarray(C.bone)[:nh], [C.names.index(n) for n in tb])
    Vt, Nt = V[mt], N[mt]
    tf = unit(P.G["Chest"][:3, :3] @ body.rig.B["Chest"]["A"].T @ np.array([0, -1.0, 0])); tf = unit(tf - Z * tf[2]); tl = np.cross(Z, tf)
    zs = float(P.G["Chest"][2, 3]) - band.get("rib_dz", 0.07) * hH; ct_ = P.G["Spine"][:3, 3]
    mr = np.abs(Vt[:, 2] - zs) < band["torso_z"] * hH
    for nm, sg in (("rib_L", 1.0), ("rib_R", -1.0)):
        if mr.any():
            i = np.where(mr)[0][int(np.argmax(sg * ((Vt[mr] - ct_) @ tl)))]
            L[nm] = {"p": Vt[i].copy(), "n": unit(Nt[i]), "bone": "Spine", "anchor": (np.linalg.inv(P.G["Spine"]) @ np.append(Vt[i], 1.0))[:3]}
    for nm, bone in (("navel", "Spine"), ("sternum", "Chest")):
        zc = float(P.G[bone][2, 3]); ct = P.G[bone][:3, 3]
        mm = (np.abs(Vt[:, 2] - zc) < band["torso_z"] * hH) & (np.abs((Vt - ct) @ tl) < band["center"] * hH)
        if mm.any():
            i = np.where(mm)[0][int(np.argmax((Vt[mm] - ct) @ tf))]
            L[nm] = {"p": Vt[i].copy(), "n": unit(Nt[i]), "bone": bone, "anchor": (np.linalg.inv(P.G[bone]) @ np.append(Vt[i], 1.0))[:3]}
    return L


def measure_floor(body, fighter):
    """lowest HARD skin point of the stance (rear heel lifted, toes on the floor) -> body.floor_lift so it sits on z = 0 + clear"""
    import place_check as PCK, choreo_fk as CF
    C, nh = PCK.law_proxy(body.pid)
    body.floor_lift = 0.0
    P = fighter.pose({}, {}, None)
    act = actor_from_poses(body, [P], fingers=False)
    D, H, _ = CF.pose_frames(act, body.rig_json, [0])[0]
    V, _ = C.pose(D, H)
    zmin = float(np.asarray(V)[:nh, 2].min())
    body.floor_lift = -zmin + CFG.get("floor_clear_m", 0.002)
    return zmin


def landmark_now(P, lm):
    return (P.G[lm.get("bone", "HeadBase")] @ np.append(lm["anchor"], 1.0))[:3]


def convert_units(obj, L, H):
    """keys ending _L / _H (merged v50: fractions of the measured arm length L / height H) -> the same key ending _m, metres"""
    def sc(v, k):
        return [sc(x, k) for x in v] if isinstance(v, list) else (v * k if isinstance(v, (int, float)) and not isinstance(v, bool) else v)
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if isinstance(k, str) and k.endswith("_L"):
                out[k[:-2] + "_m"] = sc(v, L)
            elif isinstance(k, str) and k.endswith("_H") and k not in ("pelvis_drop_H",):
                out[k[:-2] + "_m"] = sc(v, H)
            else:
                out[k] = convert_units(v, L, H)
        return out
    if isinstance(obj, list):
        return [convert_units(x, L, H) for x in obj]
    return obj


def arm_L(body, side="R"):
    """merged v50 L = shoulder joint centre -> wrist joint centre (UpperArm + LowerArm bone lengths)"""
    B = body.rig.B; S = SIDE[side]
    return float(np.linalg.norm(B[S + "LowerArm"]["head"] - B[S + "UpperArm"]["head"]) + np.linalg.norm(B[S + "Hand"]["head"] - B[S + "LowerArm"]["head"]))


# ------------------------------------------------------------------ the generator
class Fighter:
    """per-frame pose builder for one body: stance (config, fractions of H) + additive per-segment offsets + limb drivers"""
    def __init__(self, body, origin, yaw_deg, stance):
        self.b, self.o, self.yaw = body, np.asarray(origin, float), float(yaw_deg)
        self.L = arm_L(body)
        st = convert_units(copy.deepcopy(stance), self.L, body.H)
        if "feet_m" not in st and "feet_ankle_m" not in st:
            st["feet_m"] = {k: [x * body.H for x in v] for k, v in st["feet_H"].items()}
        if "hands_m" not in st:
            st["hands_m"] = {k: [x * body.H for x in v] for k, v in st["hands_H"].items()}
        self.st = st
        self.lead = stance.get("lead", "L")
        self.mir = 1.0 if self.lead == "L" else -1.0             # southpaw = mirror of the orthodox numbers
        self.lm = None

    def axes(self, extra_yaw=0.0):
        f = Rz(self.yaw + extra_yaw) @ np.array([0, -1.0, 0])     # rest faces -Y
        return f, np.cross(Z, f)

    def to_world(self, v_body, extra_yaw=0.0, origin=None):
        f, l = self.axes(extra_yaw)
        v = np.asarray(v_body, float)
        return (self.o if origin is None else origin) + f * v[0] + l * v[1] + Z * v[2]

    def foot_targets(self, seg, spin, pivot):
        """per foot: (ball world, yaw deg, heel lift deg, swing height)"""
        st, H, mir = self.st, self.b.H, self.mir
        out = {}
        for role, s in (("lead", self.lead), ("rear", "R" if self.lead == "L" else "L")):
            fyaw = self.yaw + mir * st["foot_yaw_deg"][role] + seg.get("foot_yaw_" + role, 0.0) * mir
            if "feet_ankle_m" in st:                       # v50.1: ankles placed (H), the ball follows the foot's own yaw
                xy = np.array(st["feet_ankle_m"][role], float); xy[1] *= mir
                ank = self.to_world([xy[0], xy[1], 0.0])
                fyaw0 = self.yaw + mir * st["foot_yaw_deg"][role]
                off = Rz(fyaw0) @ (self.b.ball_rest[s] - self.b.ankle_rest[s]); off[2] = 0.0
                ball = ank + off
            else:
                xy = np.array(st["feet_m"][role], float); xy[1] *= mir
                ball = self.to_world([xy[0], xy[1], 0.0])
            fs = seg.get("foot_shift_" + role)
            if fs is not None:                             # a foot step (body frame [x, y] m, y mirrored), e.g. the spin's step-across
                f_, l_ = self.axes(0.0); ball = ball + f_ * fs[0] + l_ * fs[1] * mir
            ball[2] = self.b.ball_rest[s][2] + self.b.floor_lift
            lift = st.get("heel_lift_deg", {}).get(role, 0.0) + seg.get("heel_lift_" + role, 0.0)
            sw = 0.0
            if spin and pivot is not None:
                if s != pivot["side"]:
                    ball = pivot["p"] + Rz(spin) @ (ball - pivot["p"]); ball[2] = self.b.ball_rest[s][2] + self.b.floor_lift
                    sw = pivot["swing"]
                fyaw += spin
            out[s] = (ball, fyaw, lift, sw)
        return out

    def pose(self, seg, arms, look_at, spin=0.0, pivot=None, shapes=None, head_resp=None, legs=None, body_resp=None):
        """seg: summed segment values; arms: {side: dict(K=world goal, kind='fist'|'elbow'|'guard', f=, n=, pole=, flex=)};
        look_at: world point; spin: whole-body yaw (deg) about pivot['p'] (spinning strikes) -> joint_law Pose"""
        b, st, H, mir = self.b, self.st, self.b.H, self.mir
        P = b.new_pose()
        root = self.o.copy()
        if spin and pivot is not None:
            root = pivot["p"] + Rz(spin) @ (root - pivot["p"]); root[2] = self.o[2]
        sh = np.asarray(seg.get("shift", [0, 0, 0]), float) * np.array([1, mir, 1])
        f, l = self.axes(spin)
        root = root + f * sh[0] + l * sh[1] + Z * (sh[2] - st["pelvis_drop_H"] * H)
        P.R["Root"] = Rz(self.yaw + spin); P.Lc["Root"] = root; P.fk()
        rot_world(P, "LowerTorso", Rz(mir * st["hips_yaw_deg"] + seg.get("hip_yaw", 0.0) * mir))
        tw = mir * st["torso_twist_deg"] + seg.get("torso_twist", 0.0) * mir
        for n, w in CFG["twist_split"].items():
            rot_world(P, n, Rz(tw * w))
        lat = np.cross(Z, unit(P.G["Chest"][:3, :3] @ b.rig.B["Chest"]["A"].T @ np.array([0, -1.0, 0])))
        lean, side_lean = st["lean_deg"] + seg.get("lean", 0.0), seg.get("side_lean", 0.0) * mir
        for n, w in CFG["lean_split"].items():
            P.fk(); fwd_n = np.cross(lat, Z)
            rot_world(P, n, JL.axang(lat, lean * w) @ JL.axang(fwd_n, -side_lean * w))
        for s in ("L", "R"):
            pr = seg.get("protract_" + ("lead" if s == self.lead else "rear"), 0.0) + st.get("protract_deg", 0.0)
            if pr:
                rot_world(P, SIDE[s] + "Clavicle", Rz((-1 if s == "L" else 1) * pr))
        # head: eyes on the target (neck + head share the turn), chin tuck from the stance
        if look_at is not None:
            for n, w in (("NeckMid", 0.5), ("Head", 1.0)):
                P.fk()
                Gh = P.G["HeadBase"]
                face = unit(Gh[:3, :3] @ b.rig.B["HeadBase"]["A"].T @ np.array([0, -1.0, 0]))
                want = unit(np.asarray(look_at, float) - Gh[:3, 3])
                want = unit(want - Z * want[2] * (1 - CFG["look_pitch_frac"]))
                ax = np.cross(face, want); ang = math.degrees(math.atan2(np.linalg.norm(ax), float(face @ want)))
                if ang > 1e-3:
                    rot_world(P, n, JL.axang(ax, min(ang * w, CFG["look_max_deg"])))
        if body_resp:                                      # contact-driven reaction: world rotation vectors (deg) per bone, trunk first
            for n in ("Spine", "Chest", "NeckMid", "Head"):
                rv = np.asarray(body_resp.get(n, (0, 0, 0)), float)
                if np.linalg.norm(rv) > 1e-6:
                    rot_world(P, n, JL.from_rotvec(rv))
        if head_resp:                                      # post-contact head response: extension (+ = face up) and yaw (+ = to the left)
            ext, yw = head_resp
            for n, w in (("NeckMid", 0.4), ("Head", 0.6)):
                P.fk(); Gh = P.G["HeadBase"]
                face = unit(Gh[:3, :3] @ b.rig.B["HeadBase"]["A"].T @ np.array([0, -1.0, 0])); latn = unit(np.cross(Z, face))
                rot_world(P, n, Rz(yw * w) @ JL.axang(latn, -ext * w))
        # legs: feet planted on their balls (yaw / heel lift), knees by the law's own IK
        kick_legs = set((legs or {}).keys()) if not callable(legs) else set(getattr(legs, "sides", ()))
        for s, (ball, fyaw, lift, sw) in self.foot_targets(seg, spin, pivot).items():
            if s in kick_legs:
                continue
            S = SIDE[s]; A = b.rig.B[S + "Foot"]["A"]; At = b.rig.B[S + "ToeBase"]["A"]
            lat_f = Rz(fyaw) @ np.array([1.0, 0, 0])
            Rf = JL.axang(lat_f, lift) @ Rz(fyaw)          # + about the foot's left axis = heel up, toes down
            if st.get("heel_pivot") == "sole":            # the golden jab's build (pivot on the sole under the ball)
                piv_r = b.ball_rest[s] - Z * b.sole_under_ball[s]
                ankle = ball - Z * b.sole_under_ball[s] + Rf @ (b.ankle_rest[s] - piv_r) + Z * sw
            else:
                ankle = ball + Rf @ (b.ankle_rest[s] - b.ball_rest[s]) + Z * sw    # heel lift about the ball (MTP) joint: toes stay flat
            set_world(P, S + "Foot", Rf @ A)
            pole = Rz(fyaw) @ np.array([0, -1.0, 0]) + 0.15 * (lat_f if s == "L" else -lat_f)
            JL._ik2_core(b.rig, P, "leg_" + s, ankle, pole_w=pole, search=False)
            # a near-straight knee gets no roll from the pole: roll the leg about hip->ankle so the shin faces the toes (an
            # ankle cannot yaw: a shin / foot yaw mismatch reads as inversion in the joint law)
            hip_, ank_ = P.head(S + "UpperLeg"), P.head(S + "Foot"); u_ = unit(ank_ - hip_)
            sf_ = P.D[S + "LowerLeg"] @ np.array([0, -1.0, 0]); toe_ = Rz(fyaw) @ np.array([0, -1.0, 0])
            cur_, want_ = sf_ - u_ * (sf_ @ u_), toe_ - u_ * (toe_ @ u_)
            if np.linalg.norm(cur_) > 1e-6 and np.linalg.norm(want_) > 1e-6:
                rot_world(P, S + "UpperLeg", JL.axang(u_, JL.signed_angle(cur_, want_, u_)))
            set_world(P, S + "Foot", Rf @ A)
            set_world(P, S + "ToeBase", Rz(fyaw) @ At)
        # kicking leg(s): proto_strikes/kickgen.leg_driver (chamber / extend), after the support leg is planted
        self.last_legs = {}
        if legs:
            import kickgen as KG
            lg = legs(P) if callable(legs) else legs
            for s, a in lg.items():
                self.last_legs[s] = KG.leg_driver(b, P, s, a)
        # arms (a callable gets the posed trunk / head first: guard goals ride on the chin)
        arms = arms(P) if callable(arms) else (arms or {})
        self.last_arms = arms
        for s, a in arms.items():
            S = SIDE[s]
            if a["kind"] == "elbow":
                self._elbow(P, s, a)
                continue
            Gh = hand_world(b, s, a["f"], a["n"])
            for it_ in range(3):
                wrist = np.asarray(a["K"], float) - Gh @ b.knuck[s]
                set_world(P, S + "Hand", Gh)
                a["ik"] = JL._ik2_core(b.rig, P, "arm_" + s, wrist, pole_w=unit(a["pole"]), search=a.get("search", True))
                if a.get("wrist", "neutral") != "neutral":
                    set_world(P, S + "Hand", Gh)
                    break
                # neutral wrist (a punch keeps it straight): no swing against the forearm, the palm turned by twist only
                P.R[S + "Hand"] = np.eye(3); P.fk()
                ax_ = unit(P.D[S + "Hand"] @ b.rig.axis[S + "Hand"])
                pn_ = P.D[S + "Hand"] @ b.hf[s]["n"]; nd_ = np.asarray(a["n"], float)
                c_, w_ = pn_ - ax_ * (pn_ @ ax_), nd_ - ax_ * (nd_ @ ax_)
                if np.linalg.norm(c_) > 1e-6 and np.linalg.norm(w_) > 1e-6:
                    rot_world(P, S + "Hand", JL.axang(ax_, JL.signed_angle(c_, w_, ax_)))
                Gh = P.G[S + "Hand"][:3, :3].copy()
        for s in ("L", "R"):                                   # fingers: hand_shapes (measured per rig), weight w
            shp, w = (shapes or {}).get(s, (CFG["default_shape"], 1.0))
            for n, q in HS.rotations(b.rig_json, s, shp, w).items():
                P.R[n] = JL.q2m(q)
        P.fk()
        return P

    def _elbow(self, P, s, a):
        """elbow strike: upper arm aimed so the elbow point (lower-arm head) lands on K, forearm folded to flex, fist neutral"""
        b = self.b; S = SIDE[s]; hg = b.rig.hinge["arm_" + s]
        P.fk()
        sh = P.head(S + "UpperArm"); el = P.head(S + "LowerArm")
        rot_world(P, S + "UpperArm", JL.rot_between(el - sh, np.asarray(a["K"], float) - sh))
        P.R[S + "LowerArm"] = JL.axang(hg["h"], a.get("flex", 130.0)); P.fk()
        # roll the upper arm about its own axis so the folded forearm points along a['fold'] (across the chest)
        sh = P.head(S + "UpperArm"); el = P.head(S + "LowerArm"); u = unit(el - sh)
        fa = P.head(S + "Hand") - el
        cur, want = fa - u * (fa @ u), np.asarray(a["fold"], float) - u * (np.asarray(a["fold"], float) @ u)
        if np.linalg.norm(cur) > 1e-6 and np.linalg.norm(want) > 1e-6:
            rot_world(P, S + "UpperArm", JL.axang(u, JL.signed_angle(cur, want, u)))
        P.R[S + "Hand"] = np.eye(3); P.fk()


# ------------------------------------------------------------------ choreo writing
def actor_from_poses(body, poses, fingers=True):
    rot = {}
    names = [n for n in BODY_BONES if n in body.rig.B] + ((body.fingers["L"] + body.fingers["R"]) if fingers else [])
    for n in names:
        rot[n] = [[round(float(x), 6) for x in JL.m2q(P.R.get(n, np.eye(3)))] for P in poses]
    loc = {"Root": [[round(float(x), 5) for x in P.Lc.get("Root", np.zeros(3))] for P in poses]}
    return {"rot": rot, "loc": loc, "scale": {}, "profile": body.choreo_profile()}


def path_point(K0, K1, t, path, fwd, left):
    """point at eased fraction t of the launch path. path.type: line | bezier (ctrl = [[along, left_m, up_m], ...] in the
    attacker body frame at launch) | waypoints (absolute body-frame points, Catmull-Rom through them)"""
    typ = (path or {}).get("type", "line")
    if typ == "line":
        return K0 + (K1 - K0) * t
    if typ == "bezier":
        pts = [K0] + [K0 + (K1 - K0) * c[0] + left * c[1] + Z * c[2] + fwd * (c[3] if len(c) > 3 else 0.0) for c in path["ctrl"]] + [K1]
        while len(pts) > 1:
            pts = [pts[i] + (pts[i + 1] - pts[i]) * t for i in range(len(pts) - 1)]
        return pts[0]
    raise ValueError("path type %r" % typ)


# ------------------------------------------------------------------ spec -> motion
def knuckle_world(body, P, s):
    return (P.G[SIDE[s] + "Hand"] @ np.append(body.knuck[s], 1.0))[:3]


def palm_vec(palm, s, fwd, left, d=None):
    """palm normal from a spec word (attacker body frame) or an explicit [fwd, left, up] vector"""
    med = -left if s == "L" else left                     # toward the body's midline
    if isinstance(palm, (list, tuple)):
        return fwd * palm[0] + left * palm[1] + Z * palm[2]
    return {"down": -Z, "in": med, "up": Z, "self": -fwd, "out": -med, "out_down": unit(-Z - med),
            "face": -fwd + 0.6 * med, "up_self": unit(Z - fwd)}[palm]


def side_vec(v, s, fwd, left):
    """[fwd, out, up] (out = away from the midline, so one spec serves both hands) -> world"""
    out = left if s == "L" else -left
    return fwd * v[0] + out * v[1] + Z * v[2]


def f_vec(v, fwd, left):
    """[x, y, z] in frame F (x toward the target, y = the attacker's LEFT, z up) -> world"""
    return fwd * v[0] + left * v[1] + Z * v[2]


class Strike:
    def __init__(self, d, i):
        self.d, self.i = d, i
        self.side = d.get("hand", d.get("leg")); self.t0 = int(d["t0"]); ph = d.get("phases") or {"launch": [0, 1], "retract": [1, 2]}
        self.ch = [self.t0 + x for x in ph.get("chamber", [0, 0])]
        self.la = [self.t0 + x for x in ph["launch"]]
        self.imp = self.la[1]; self.hold = int(ph.get("impact_hold", 1))
        self.re = [self.t0 + x for x in ph["retract"]]
        self.kind = d.get("effector", "fist")
        self.K_imp = None; self.K_start = None; self.aim_cm = 0.0; self.ctrl = None; self.Gc_imp = None
        if self.kind == "kick":                              # load / chamber / extend / impact+hold / re-chamber / set-down
            kp = d["kick_phases"]; t = self.t0
            self.load_end = t + kp["load"]; self.ch = [t, self.load_end + kp["chamber"]]
            self.la = [self.ch[1], self.ch[1] + kp["extend"]]; self.imp = self.la[1]; self.hold = int(kp.get("hold", 1))
            self.rech_end = self.imp + self.hold + kp["retract"]; self.re = [self.imp + self.hold, self.rech_end + kp["set_down"]]
            self.side = d["leg"]; self.eff = d.get("kick_effector", "ball")

    def active(self, t):
        return self.ch[0] <= t <= self.re[1]

    def seg(self, t):
        """this strike's additive segment values at frame t (value * rise over frames, held, back over 'return')"""
        out = {}
        for k, v in (self.d.get("segments") or {}).items():
            a, b = [self.t0 + x for x in v["frames"]]
            c, e = [self.t0 + x for x in v.get("return", [self.re[0] - self.t0, self.re[1] - self.t0])]
            w = ramp(t, a, b, v.get("ease", "smooth")) * (1 - ramp(t, c, e, "smooth"))
            val = v.get("value", v.get("value_m"))
            k = k.split("#")[0]
            add = (np.asarray(val, float) * w).tolist() if isinstance(val, list) else val * w
            out[k] = ((np.asarray(out[k], float) + np.asarray(add, float)).tolist() if isinstance(add, list) else out[k] + add) if k in out else add
        return out


def _add(acc, s):
    for k, v in s.items():
        if isinstance(v, list):
            acc[k] = (np.asarray(acc.get(k, [0.0] * len(v)), float) + np.asarray(v, float)).tolist()
        else:
            acc[k] = acc.get(k, 0.0) + v
    return acc


def bez_through(K0, M, K1, t):
    """quadratic Bezier from K0 to K1 that passes through M at t = 0.5"""
    c = 2 * M - 0.5 * (K0 + K1)
    return (1 - t) ** 2 * K0 + 2 * (1 - t) * t * c + t * t * K1


def generate(spec, att_name, def_name, log=print):
    """-> (A, B, fA, ctl, strikes, N, fps, frame_pose, def_pose, rep). Attacker 'A' at the origin facing +X; defender 'B'
    placed by spec.distance. All spec values ending _L / _H are fractions of the ATTACKER's measured L / H."""
    A, B = Body(att_name), Body(def_name)
    LA = arm_L(A)
    spec = convert_units(copy.deepcopy(spec), LA, A.H)
    stA = copy.deepcopy(CFG["stances"][spec.get("stance", "orthodox")])
    stB = copy.deepcopy(CFG["stances"][spec.get("defender_stance", CFG["defender_stance"])])
    fA = Fighter(A, [0, 0, 0], 90.0, stA)
    strikes = [Strike(d, i) for i, d in enumerate(spec["strikes"])]
    N = max(s.re[1] for s in strikes) + int(spec.get("tail", CFG["tail_frames"])) + 1
    fps = int(spec.get("fps", 24))
    rep = {"spec": spec.get("move"), "attacker": A.pid, "defender": B.pid, "L_attacker_m": round(LA, 4), "H_attacker_m": round(A.H, 4)}
    rep["floor_zmin_before_m"] = {"A": round(measure_floor(A, fA), 4), "B": round(measure_floor(B, Fighter(B, [0, 0, 0], -90.0, stB)), 4)}
    fA.lm = skin_landmarks(A, fA.pose({}, {}, None))
    ctl = {"fB": None}
    LM = {}

    def seg_at(t):
        acc = {}
        for s in strikes:
            _add(acc, s.seg(t))
        return acc

    def spin_at(t):
        tot, piv = 0.0, None
        for s in strikes:
            sp = s.d.get("spin")
            if not sp:
                continue
            a, b = [s.t0 + x for x in sp["frames"]]
            imp_deg, end_deg = sp["deg_at_impact"], sp.get("deg_end", sp["deg_at_impact"])
            tot += imp_deg * ramp(t, a, s.imp, sp.get("ease", "accel")) if t <= s.imp else imp_deg + (end_deg - imp_deg) * ramp(t, s.imp + s.hold, b, "smooth")
            piv = s
        return tot, piv

    def pivot_at(t, sp_s):
        if sp_s is None:
            return None
        ps = sp_s.d["spin"]; side = fA.lead if ps.get("pivot", "lead") == "lead" else ("R" if fA.lead == "L" else "L")
        role_ = "lead" if side == fA.lead else "rear"
        ft = fA.foot_targets(seg_at(t), 0.0, None)[side]
        p = ft[0].copy(); p[2] = 0.0
        a, b = sp_s.t0 + ps["frames"][0], sp_s.t0 + ps["frames"][1]
        return {"side": side, "p": p, "swing": ps.get("swing_m", 0.05) * math.sin(math.pi * ramp(t, a, b, "linear"))}

    def guard_arms(f, extra_yaw=0.0):
        def fn(P):
            fwd, left = f.axes(extra_yaw)
            chin = landmark_now(P, f.lm["chin"])
            out = {}
            for role, s in (("lead", f.lead), ("rear", "R" if f.lead == "L" else "L")):
                o = np.array(f.st["hands_m"][role], float)
                K = chin + fwd * o[0] + (left if s == "L" else -left) * o[1] + Z * o[2]
                g = f.st["guard_fist"]
                out[s] = {"K": K, "kind": "fist", "f": unit(fwd * g["f"][0] + Z * g["f"][1]), "n": palm_vec(g["palm"], s, fwd, left),
                          "pole": side_vec(f.st["guard_pole"], s, fwd, left)}
            return out
        return fn

    def place_defender(xy, yaw=None):
        xy = np.asarray(xy, float)
        if yaw is None:                                     # face the attacker's start position
            d = -xy / (np.linalg.norm(xy) + 1e-9); yaw = math.degrees(math.atan2(d[0], -d[1]))
        fB = Fighter(B, [xy[0], xy[1], 0], yaw, stB)
        if "B" not in LM:
            LM["B"] = skin_landmarks(B, fB.pose({}, {}, None))
        fB.lm = LM["B"]
        fB.Pstat = fB.pose({}, guard_arms(fB), landmark_now(fA.P_rest, fA.lm["nose"]))
        ctl["fB"] = fB
        return fB
    fA.P_rest = fA.pose({}, guard_arms(fA), None)

    def target_of(s):
        """the target point where the defender's head IS at this strike's impact frame (earlier hits' head responses included)"""
        tg = s.d["target"]; fB = ctl["fB"]
        Pd = def_pose(s.imp) if any(o is not s and o.imp < s.imp and o.d.get("response") and getattr(o, "resp_sign", None) is not None
                                    for o in strikes) else fB.Pstat
        p = landmark_now(Pd, fB.lm[tg["landmark"]])
        fwd, left = fA.axes(0.0)
        o = tg.get("offset_m", [0, 0, 0])
        return p + f_vec(o, fwd, left)

    def lm_A(P, name):
        return landmark_now(P, fA.lm[name]) if name in fA.lm else P.head({"S_R": "RightUpperArm", "S_L": "LeftUpperArm"}[name])

    def point_spec(P, ps, fwd, left, s=None):
        """{'landmark': name | 'target', 'offset_m': [x, y, z] frame F} -> world (attacker landmarks posed now; 'target' = the
        strike's own re-aimed target point on the defender)"""
        base = (s.T if s is not None and getattr(s, "T", None) is not None else target_of(s)) if ps["landmark"] == "target" else lm_A(P, ps["landmark"])
        return base + f_vec(ps.get("offset_m", [0, 0, 0]), fwd, left)

    def strike_orient(s, fwd0, left0):
        return s.d_imp, palm_vec(s.d.get("palm", "down"), s.side, fwd0, left0)

    def locked(s, P):
        """hook: the fist rides the chest (arm locked at its impact angle), the trunk's turn makes the arc"""
        return (P.G["Chest"] @ s.Gc_imp_inv @ np.append(s.K_imp, 1.0))[:3]

    def frame_pose(t, only=None):
        seg = seg_at(t); spin, sp_s = spin_at(t); piv = pivot_at(t, sp_s)
        gfn = guard_arms(fA, spin)
        shapes = {}

        def arms(P):
            g = gfn(P); fwd, left = fA.axes(spin); fwd0, left0 = fA.axes(0.0); out = dict(g)
            loose = CFG["fist_loose_w"]
            for sd in ("L", "R"):
                shapes[sd] = (CFG["default_shape"], loose)
            for s in strikes:
                if not s.active(t) or only is False or (only is not None and s is not only) or s.kind == "kick":
                    continue
                gd = g[s.side]
                w_tight = ramp(t, s.imp - 2, s.imp, "smooth") * (1 - ramp(t, s.imp + s.hold, s.re[1], "smooth"))
                shapes[s.side] = (CFG["default_shape"], loose + (1 - loose) * w_tight)
                if s.kind == "elbow":
                    out[s.side] = elbow_driver(s, t, P, fwd, left)
                    continue
                f_s, n_s = strike_orient(s, fwd0, left0)
                pole_s = side_vec(s.d.get("elbow_pole", CFG["strike_pole"]), s.side, fwd, left)
                ptype = (s.d.get("path") or {}).get("type", "line")
                ch = s.d.get("chamber") or {}
                if t < s.la[0]:                       # load: guard -> chamber
                    w = ramp(t, s.ch[0], s.ch[1])
                    if ptype == "chest_locked" and s.Gc_imp is not None:
                        Kc = locked(s, P)
                        Rc = P.G["Chest"][:3, :3] @ s.Gc_imp_inv[:3, :3]
                        f_s, n_s, pole_s = Rc @ f_s, Rc @ n_s, Rc @ pole_s
                    elif "landmark" in ch:
                        Kc = point_spec(P, ch, fwd, left)
                    else:
                        co = ch.get("offset_m", [0, 0, 0]); Kc = gd["K"] + f_vec(co, fwd, left)
                    K = gd["K"] + w * (Kc - gd["K"])
                    wo = w if ptype in ("chest_locked",) or "landmark" in ch else 0.0
                    out[s.side] = {"K": K, "kind": "fist", "f": unit((1 - wo) * gd["f"] + wo * f_s), "n": unit((1 - wo) * gd["n"] + wo * n_s),
                                   "pole": unit((1 - wo) * gd["pole"] + wo * pole_s)}
                    s.K_last = K
                elif t <= s.imp:                      # launch: a per-frame knuckle target along the path
                    if t == s.la[0] or s.K_start is None:
                        s.K_ride = None
                        s.K_start = getattr(s, "K_last", gd["K"])
                        s.Gc_la0_inv = np.linalg.inv(P.G["Chest"])
                        if ptype == "landmark_bezier":
                            s.ctrl = [point_spec(P, c_, fwd, left, s) for c_ in s.d["path"]["through"]]
                    eo = int((s.d.get("path") or {}).get("elbow_onset_f", 0))
                    w = ramp(t, s.la[0] + eo, s.imp, s.d.get("ease", "accel"))
                    if eo and t <= s.la[0] + eo:
                        Kc = (P.G["Chest"] @ s.Gc_la0_inv @ np.append(s.K_start, 1.0))[:3]
                        s.K_ride = Kc
                    if ptype == "chest_locked" and s.Gc_imp is not None:
                        Rc = P.G["Chest"][:3, :3] @ s.Gc_imp_inv[:3, :3]
                        f_s, n_s, pole_s = Rc @ f_s, Rc @ n_s, Rc @ pole_s
                    if eo and ptype == "line":
                        K0 = s.K_ride if getattr(s, "K_ride", None) is not None else s.K_start
                        K = K0 + (s.K_imp - K0) * w
                    elif ptype == "chest_locked" and s.Gc_imp is not None:
                        K = locked(s, P)
                    elif ptype == "landmark_bezier" and s.ctrl:
                        K = bez_through(s.K_start, s.ctrl[0], s.K_imp, w)
                    else:
                        K = s.K_start + (s.K_imp - s.K_start) * w
                    wo = ramp(t, s.la[0], s.imp, "smooth") if ptype == "line" else 1.0
                    out[s.side] = {"K": K, "kind": "fist", "f": unit((1 - wo) * gd["f"] + wo * f_s), "n": unit((1 - wo) * gd["n"] + wo * n_s),
                                   "pole": unit((1 - wo) * gd["pole"] + wo * pole_s)}
                elif t <= s.imp + s.hold:              # hit hold (hitstop): the fist stays ON the contact, following the struck point
                    dK = np.zeros(3)                   # if the target still moves (an earlier hit's recovery), never pressed into it
                    if getattr(s, "T", None) is not None and t > s.imp:
                        dK = landmark_now(def_pose(t), ctl["fB"].lm[s.d["target"]["landmark"]]) - landmark_now(def_pose(s.imp), ctl["fB"].lm[s.d["target"]["landmark"]])
                    out[s.side] = {"K": s.K_imp + dK, "kind": "fist", "f": f_s, "n": n_s, "pole": pole_s}
                else:                                  # retract to the guard (riding on the chin)
                    w = ramp(t, s.imp + s.hold, s.re[1], "smooth")
                    Kr = locked(s, P) if ptype == "chest_locked" and s.Gc_imp is not None else s.K_imp
                    out[s.side] = {"K": Kr + (gd["K"] - Kr) * w, "kind": "fist", "f": unit((1 - w) * f_s + w * gd["f"]),
                                   "n": unit((1 - w) * n_s + w * gd["n"]), "pole": unit((1 - w) * pole_s + w * gd["pole"])}
            return out
        fB = ctl["fB"]
        look = landmark_now(fB.Pstat, fB.lm["nose"])
        kicks = [s for s in strikes if s.kind == "kick" and s.active(t) and only is not False and (only is None or s is only)]
        if not kicks:
            return fA.pose(seg, arms, look, spin=spin, pivot=piv, shapes=shapes)
        import kickgen as KG
        sk = kicks[0]; leg = sk.side; S_ = SIDE[leg]; support = "R" if leg == "L" else "L"
        w_bal = ramp(t, sk.t0, sk.load_end) * (1 - ramp(t, sk.rech_end, sk.re[1]))
        seg = dict(seg)
        for it_ in range(2 if w_bal > 0 else 0):           # CoM over the support ball (de Leva segments), feet re-planted
            Pp = fA.pose(seg, arms, look, spin=spin, pivot=piv, shapes=shapes, legs=kick_legs(sk, t, None, plant_only=True))
            dw = KG.balance_shift(A, Pp, support) * w_bal
            fwd_, left_ = fA.axes(spin)
            sh = np.asarray(seg.get("shift", [0, 0, 0]), float)
            seg["shift"] = (sh + np.array([dw @ fwd_, (dw @ left_) * fA.mir, 0.0])).tolist()
        Pref = fA.pose(seg, arms, look, spin=spin, pivot=piv, shapes=shapes)          # the planted leg this frame (set-down target)
        sk.knee0 = Pref.head(S_ + "LowerLeg"); sk.kint0 = 180.0 - JL._hinge_read(A.rig, Pref, "leg_" + leg)[0]
        sk.toe0 = unit(Pref.head(S_ + "ToeBase") - Pref.head(S_ + "Foot"))
        if t <= sk.load_end or t >= sk.re[1]:
            return Pref
        P = fA.pose(seg, arms, look, spin=spin, pivot=piv, shapes=shapes, legs=kick_legs(sk, t, Pref))
        sk.E_last = KG.effector_point(A, P, leg, sk.eff)
        if t == sk.imp:                                     # the foot's impact orientation, held through hold + re-chamber
            sk.fdir_imp = unit(P.head(S_ + "ToeBase") - P.head(S_ + "Foot"))
        if t in (sk.la[0] - 1, sk.la[0]):                # the chamber end only (other calls are out of order)
            sk.E_ch = sk.E_last.copy()
        return P

    class _Legs:
        def __init__(self, fn, sides):
            self.fn, self.sides = fn, sides

        def __call__(self, P):
            return self.fn(P)

    def kick_legs(sk, t, Pref, plant_only=False):
        """the kicking leg's driver for frame t (None = planted)"""
        if plant_only or t <= sk.load_end or t >= sk.re[1]:
            return None
        leg = sk.side; d = sk.d

        def fn(P):
            fwd, left = fA.axes(spin_at(t)[0]); S_ = SIDE[leg]
            hip = P.head(S_ + "UpperLeg")
            knee_ch = hip + side_vec(d["chamber_knee_m"], leg, fwd, left)
            kint_ch = float(d["chamber_knee_interior"])
            foot_ch = side_vec(d.get("chamber_foot_dir", [0.3, 0.0, -1.0]), leg, fwd, left)
            fi_ = d.get("impact_foot_dir", [1.0, 0.0, 0.3])
            foot_imp = fi_ if isinstance(fi_, str) else side_vec(fi_, leg, fwd, left)
            pole = side_vec(d.get("knee_pole", [1.0, 0.2, 0.3]), leg, fwd, left)
            shin_ch = side_vec(d.get("chamber_shin_dir", [0.2, 0.0, -1.0]), leg, fwd, left)
            if t < sk.la[0]:                                   # chamber: knee up, shin folded
                w = ramp(t, sk.load_end, sk.la[0])
                wf = w * w                                     # the foot stays flat until it is off the floor
                wi = math.sqrt(w)                              # fold the knee first (the foot leaves the floor backwards / up)
                return {leg: {"mode": "chamber", "knee": sk.knee0 + (knee_ch - sk.knee0) * w, "knee_interior": sk.kint0 + (kint_ch - sk.kint0) * wi,
                              "shin_dir": unit((1 - w) * -Z + w * shin_ch), "foot_dir": unit((1 - wf) * sk.toe0 + wf * foot_ch)}}
            if t <= sk.imp:                                    # extend: the effector along its line / pelvis-locked arc
                w = ramp(t, sk.la[0], sk.imp, d.get("ease", "accel"))
                E0 = getattr(sk, "E_ch", None)
                E0 = E0 if E0 is not None else sk.K_imp
                if (d.get("path") or {}).get("type") == "pelvis_locked" and getattr(sk, "Gp_imp_inv", None) is not None:
                    K = (P.G["LowerTorso"] @ sk.Gp_imp_inv @ np.append(sk.K_imp, 1.0))[:3]
                    K = E0 + (K - E0) * ramp(t, sk.la[0], sk.la[0] + 1)
                elif (d.get("path") or {}).get("type") == "bezier_through":
                    M_ = sk.T + f_vec(d["path"]["through_m"], fwd, left)
                    K = bez_through(E0, M_, sk.K_imp, w)
                else:
                    K = E0 + (sk.K_imp - E0) * w
                fd = foot_imp if isinstance(foot_imp, str) else unit((1 - w) * foot_ch + w * foot_imp)
                return {leg: {"mode": "extend", "K": K, "eff": sk.eff, "foot_dir": fd, "pole": pole, "kick_fwd": fwd}}
            fimp = getattr(sk, "fdir_imp", None) if t > sk.imp else None
            if t <= sk.imp + sk.hold:
                return {leg: {"mode": "extend", "K": sk.K_imp, "eff": sk.eff, "foot_dir": fimp if fimp is not None else foot_imp, "pole": pole, "kick_fwd": fwd}}
            if t <= sk.rech_end:                               # re-chamber: back along the line
                w = ramp(t, sk.imp + sk.hold, sk.rech_end)
                E0 = getattr(sk, "E_ch", sk.K_imp)
                fi2 = fimp if fimp is not None else (foot_imp if not isinstance(foot_imp, str) else foot_ch)
                return {leg: {"mode": "extend", "K": sk.K_imp + (E0 - sk.K_imp) * w, "eff": sk.eff, "pole": pole, "kick_fwd": fwd,
                              "foot_dir": unit((1 - w * w) * fi2 + w * w * foot_ch)}}
            w = ramp(t, sk.rech_end, sk.re[1])                  # set down: knee back to the planted leg
            return {leg: {"mode": "chamber", "knee": knee_ch + (sk.knee0 - knee_ch) * w, "knee_interior": kint_ch + (sk.kint0 - kint_ch) * w,
                          "shin_dir": unit((1 - w) * shin_ch + w * -Z), "foot_dir": unit((1 - w) * foot_ch + w * sk.toe0)}}
        return _Legs(fn, (leg,))

    def elbow_driver(s, t, P, fwd, left):
        """elbow strike: the elbow at a body-frame spot beside the shoulder (elbow_body_m [fwd, out, up]), forearm folded; the spin
        carries it round. aim_cm shifts it along the impact tangent (body frame), the same at every frame (no impact-frame pop)"""
        S = SIDE[s.side]; sh = P.head(S + "UpperArm")
        w = ramp(t, s.ch[0], s.la[0]) * (1 - ramp(t, s.imp + s.hold, s.re[1]))
        E_body = sh + side_vec(s.d["elbow_body_m"], s.side, fwd, left)
        if s.aim_cm and getattr(s, "tang_body", None) is not None:
            E_body = E_body + f_vec(s.tang_body, fwd, left) * s.aim_cm / 100.0
        E_guard = P.head(S + "LowerArm")
        return {"K": E_guard + (E_body - E_guard) * w, "kind": "elbow", "flex": s.d.get("flex_deg", 135),
                "fold": side_vec(s.d.get("fold", [0.3, -1.0, 0.1]), s.side, fwd, left)}

    # ---- the defender: static guard, plus the post-contact head response (onset = first frame after the hold)
    def def_pose(t):
        fB = ctl["fB"]
        ext = yw = 0.0
        resp = {}
        for s in strikes:
            r = s.d.get("response")
            if not r:
                continue
            a = s.imp + s.hold + 1
            if "head_deg" in r or "torso_deg" in r:
                # the hit's own geometry: rotation axis = (contact - pivot) x travel, so the struck point moves ALONG the strike line
                if getattr(s, "T", None) is None or getattr(s, "d_imp", None) is None:
                    continue
                rise, hold_, rec = r.get("rise_f", 2), r.get("hold_f", 1), r.get("recover_f", 6)
                w = ramp(t, a - 1, a - 1 + rise, "decel") * (1 - ramp(t, a - 1 + rise + hold_, a - 1 + rise + hold_ + rec))
                if w <= 0:
                    continue
                for bones, pivot, deg in ((("NeckMid", "Head"), "NeckMid", r.get("head_deg", 0.0)), (("Spine", "Chest"), "Spine", r.get("torso_deg", 0.0))):
                    ax = np.cross(s.T - fB.Pstat.head(pivot), s.d_imp)
                    if np.linalg.norm(ax) < 1e-9 or not deg:
                        continue
                    ax = unit(ax)
                    for k_, n in enumerate(bones):
                        resp[n] = np.asarray(resp.get(n, (0, 0, 0)), float) + ax * deg * w * (0.4 if k_ == 0 else 0.6)
                continue
            w = ramp(t, a - 1, a - 1 + r.get("rise_f", 3), "decel") * (1 - ramp(t, a - 1 + r.get("rise_f", 3) + r.get("hold_f", 1),
                                                                               a - 1 + r.get("rise_f", 3) + r.get("hold_f", 1) + r.get("recover_f", 6)))
            lat = getattr(s, "resp_sign", 0.0)
            ext += r.get("extension_deg", 0.0) * w; yw += r.get("yaw_deg", 0.0) * lat * w
        if abs(ext) < 1e-6 and abs(yw) < 1e-6 and not resp:
            return fB.Pstat
        return fB.pose({}, guard_arms(fB), landmark_now(fA.P_rest, fA.lm["nose"]), head_resp=(ext, yw) if (ext or yw) else None,
                       body_resp={k: v.tolist() for k, v in resp.items()} or None)

    # ---- fit: re-aim each strike at its target zone; distance from the reach (elbow at impact) or the elbow strike
    def fit_kick(s):
        import kickgen as KG
        T = target_of(s); s.T = T
        frame_pose(s.la[0] - 1)                              # chamber end -> E_ch
        E0 = getattr(s, "E_ch", None)
        s.d_imp = unit(T - E0) if E0 is not None else fA.axes(0.0)[0]
        if (s.d.get("path") or {}).get("type") == "bezier_through" and E0 is not None:
            fwd0, left0 = fA.axes(0.0); M_ = T + f_vec(s.d["path"]["through_m"], fwd0, left0)
            s.d_imp = unit(T - bez_through(E0, M_, T, 0.85))
        skin = A.sole_under_ball[s.side] if s.eff in ("ball", "sole") else CFG["kick_skin_m"].get(s.eff, 0.04)   # measured shoe sole
        s.K_imp = T - s.d_imp * (skin + s.d.get("impact_gap_m", CFG["impact_aim_gap_m"])) + s.d_imp * s.aim_cm / 100.0
        fB = ctl["fB"]; lB = np.cross(Z, fB.axes(0.0)[0]); s.resp_sign = 1.0 if float(s.d_imp @ lB) > 0 else -1.0
        if (s.d.get("path") or {}).get("type") == "pelvis_locked":
            s.Gp_imp_inv = None
            Pi = frame_pose(s.imp); s.Gp_imp_inv = np.linalg.inv(Pi.G["LowerTorso"])

    def fit_impacts():
        for s in strikes:
            if s.kind == "kick":
                fit_kick(s)
                continue
            if s.kind == "elbow":
                continue
            T = target_of(s)
            ptype = (s.d.get("path") or {}).get("type", "line")
            Pl = frame_pose(s.la[0], only=False)
            fwd0, left0 = fA.axes(0.0)
            if ptype == "landmark_bezier":
                s.T = T
                ctrl = [point_spec(Pl, c_, fwd0, left0, s) for c_ in s.d["path"]["through"]]
                ch = s.d.get("chamber") or {}
                K0 = point_spec(Pl, ch, fwd0, left0) if "landmark" in ch else knuckle_world(A, Pl, s.side)
                d = unit(T - bez_through(K0, ctrl[0], T, 0.9))
            elif ptype == "chest_locked":
                c = Pl.head("Chest"); r = T - c; r[2] = 0
                sg = 1.0 if s.d["path"].get("turn", "cw") == "ccw" else -1.0
                d = unit(np.cross(Z * sg, r))
            else:
                d = unit(T - knuckle_world(A, Pl, s.side))
            s.d_imp = d
            s.K_imp = T - d * (CFG["knuckle_skin_m"] + s.d.get("impact_gap_m", CFG["impact_aim_gap_m"])) + d * s.aim_cm / 100.0
            if s.d.get("speed_k") and ptype == "line":     # merged speed: v_peak = k sqrt(g L) in the last interval -> ease power
                n = max(1, s.imp - s.la[0] - int((s.d.get("path") or {}).get("elbow_onset_f", 0)))
                dist_ = float(np.linalg.norm(s.K_imp - knuckle_world(A, Pl, s.side)))
                want_step = float(s.d["speed_k"]) * math.sqrt(9.81 * LA) / fps
                frac = min(0.95, want_step / max(dist_, 1e-6))
                p_ = math.log(1 - frac) / math.log((n - 1) / n) if n > 1 else 1.0
                s.ease_p = round(min(max(p_, 1.0), 6.0), 2)
                s.d["ease"] = "accel:%s" % s.ease_p
            s.T = T
            fB = ctl["fB"]; lB = np.cross(Z, fB.axes(0.0)[0])
            s.resp_sign = 1.0 if float(d @ lB) > 0 else -1.0
            if ptype == "chest_locked":
                s.Gc_imp = None
                Pi = frame_pose(s.imp, only=None)
                s.Gc_imp = Pi.G["Chest"].copy(); s.Gc_imp_inv = np.linalg.inv(s.Gc_imp)

    def flex_at(s):
        frame_pose(s.imp)
        if s.kind == "kick":
            r_ = fA.last_legs.get(s.side) or {}
            return (None if r_.get("knee_interior") is None else 180.0 - r_["knee_interior"]), r_.get("status")
        a = fA.last_arms.get(s.side, {})
        return (a.get("ik") or {}).get("theta"), (a.get("ik") or {}).get("status")

    dist = spec.get("distance", {"mode": "fixed", "m": CFG["default_distance_m"]})
    LAT = float(dist.get("lateral_m", 0.0))                  # target off the attacker's line (y, m): in-close strikes
    if dist.get("mode") == "elbow_flex":
        s0 = strikes[dist.get("strike", 0)]
        lo, hi = CFG["distance_search_m"]
        want = float(dist["flex_deg"]) if "flex_deg" in dist else 180.0 - float(dist.get("elbow_interior_deg", dist.get("knee_interior_deg")))
        place_defender([0.5 * (lo + hi), LAT]); fit_impacts(); fit_impacts()      # prime T / d_imp so earlier hits' reactions count
        for it in range(14):
            D = 0.5 * (lo + hi)
            place_defender([D, LAT]); fit_impacts(); fit_impacts()
            th, stt = flex_at(s0)
            if stt != "ok" or th is None or th < want:
                hi = D
            else:
                lo = D
        place_defender([0.5 * (lo + hi), LAT]); fit_impacts()
        th, stt = flex_at(s0)
        rep["reach_fit"] = {"elbow_interior_want_deg": round(180 - want, 1), "elbow_interior_got_deg": None if th is None else round(180 - th, 1), "ik": stt}
    elif dist.get("mode") == "elbow_strike":
        s0 = strikes[dist.get("strike", 0)]
        xy = np.array([float(dist.get("m", CFG["default_distance_m"])), 0.0])
        place_defender(xy)
        hist = []
        for it in range(10):
            P = frame_pose(s0.imp)
            E = P.head(SIDE[s0.side] + "LowerArm")
            _, sp_s = spin_at(s0.imp); pv = pivot_at(s0.imp, sp_s)["p"]
            sg = 1.0 if s0.d["spin"]["deg_at_impact"] > 0 else -1.0
            tang = np.cross(Z * sg, E - pv); tang[2] = 0; tang = unit(tang)
            s0.d_imp = tang
            T = target_of(s0)
            want = E + tang * (CFG["elbow_skin_m"] + s0.d.get("impact_gap_m", CFG["impact_aim_gap_m"]))
            sh = want - T; dz = T[2] - E[2]
            hist.append([round(float(np.linalg.norm(sh[:2])), 4), round(float(dz), 4)])
            xy = xy + sh[:2]
            s0.d["elbow_body_m"] = [s0.d["elbow_body_m"][0], s0.d["elbow_body_m"][1], s0.d["elbow_body_m"][2] + dz]
            place_defender(xy)
            if np.linalg.norm(sh[:2]) < 0.003 and abs(dz) < 0.003:
                break
        spin_imp, _ = spin_at(s0.imp); fwd_i, left_i = fA.axes(spin_imp)
        s0.tang_body = [float(tang @ fwd_i), float(tang @ left_i), 0.0]
        s0.T = target_of(s0); fB = ctl["fB"]; lB = np.cross(Z, fB.axes(0.0)[0]); s0.resp_sign = 1.0 if float(tang @ lB) > 0 else -1.0
        rep["elbow_fit"] = {"iters": hist, "elbow_body_m": [round(x, 4) for x in s0.d["elbow_body_m"]]}
        fit_impacts()
    else:
        place_defender([float(dist.get("m", CFG["default_distance_m"])), 0.0]); fit_impacts()
    # ---- distance floor (merged: no body in body): with every strike arm back at the guard, the two bodies must be clear at
    # each impact configuration; if not, the target steps back until they are and the reach decides the elbow (reported)
    import place_check as PCK
    floor_log = []
    for it in range(12):
        fB = ctl["fB"]; worst = 0.0; why = None
        # every 2nd frame of every strike window (load -> set-down), striking arms at the guard (the strike itself is the
        # contact law's business), so trunk turns / pivots / leg swings are checked too, not only the stance and impact
        fr_ = sorted({strikes[0].t0} | {f for s in strikes for f in range(s.ch[0], s.re[1] + 1, 2)} | {s.imp for s in strikes})
        law_ = dict(PCK.load_law()); law_["floor_tol_cm"] = 1e4; law_["cloth_tol_cm"] = 1e4      # skin on skin only
        W = PCK.World({"A": A.pid, "B": B.pid}, law=law_)
        poses_ = []
        for f in fr_:
            kick_ = any(s.kind == "kick" and s.active(f) and not (s.la[0] <= f <= s.rech_end) for s in strikes)   # the strike itself is the contact law's
            poses_.append(frame_pose(f, only=None if kick_ else False))
        W.set_actor("A", actor_from_poses(A, poses_)); W.set_actor("B", actor_from_poses(B, [fB.Pstat] * len(poses_)))
        for r_ in W.check(range(len(poses_))):
            if r_["over_cm"] > worst:
                worst, why = r_["over_cm"], dict(r_["worst"] or {}, frame=fr_[r_["frame"]])
        floor_log.append({"distance_m": round(float(np.linalg.norm(fB.o[:2])), 4), "over_cm": round(worst, 2), "worst": why})
        if worst <= 0:
            break
        u = fB.o[:2] / (np.linalg.norm(fB.o[:2]) + 1e-9)
        place_defender(fB.o[:2] + u * (worst / 100.0 + CFG.get("floor_step_m", 0.01)))
        fit_impacts()
    rep["distance_floor"] = floor_log
    # ---- kicks: contact by moving the TARGET (the kick's impact pose is fixed): bisection on the distance until the effector's
    # skin gap (place_check strike_gap, the contact law's measure) is the band middle; the knee angle stays the fitted one
    kick_fit = []
    for s in strikes:
        if s.kind != "kick" or not s.d.get("contact_by_distance", True):
            continue
        law_ = dict(PCK.load_law())
        PAi = frame_pose(s.imp)
        actA = actor_from_poses(A, [PAi])
        eff_ = ("l_" if s.side == "L" else "r_") + ("shin" if s.eff == "shin" else "foot")
        o0 = ctl["fB"].o[:2].copy(); u_ = o0 / (np.linalg.norm(o0) + 1e-9)
        want_ = float(s.d.get("contact_gap_proxy_cm", 0.5 * sum(CFG["impact_band_cm"])))   # proxy gap that lands mid-band on the exact skin

        def gap_at(dd):
            fB_ = place_defender(o0 + u_ * dd)
            W_ = PCK.World({"A": A.pid, "B": B.pid}, law=law_)
            W_.set_actor("A", actA); W_.set_actor("B", actor_from_poses(B, [fB_.Pstat]))
            return W_.strike_gap("A", 0, eff_, "B")
        lo_, hi_ = -0.25, 0.25
        for it in range(14):
            m_ = 0.5 * (lo_ + hi_); g_ = gap_at(m_)
            kick_fit.append([round(m_, 4), None if g_ is None else round(g_, 2)])
            if g_ is None:
                break
            if g_ < want_:
                lo_ = m_
            else:
                hi_ = m_
        gap_at(0.5 * (lo_ + hi_))
        fB_ = ctl["fB"]
        s.T = target_of(s); s.resp_sign = 1.0
    rep["kick_contact_fit"] = kick_fit
    import kickgen as KG
    rep["hip_rom"] = {}
    for s in strikes:
        if s.kind == "kick":
            Pi = frame_pose(s.imp)
            bad = KG.hip_rom(A, Pi, s.side, exc=tuple(s.d.get("joint_exceptions", ())))
            r_ = fA.last_legs.get(s.side) or {}
            rep["hip_rom"][s.d.get("id")] = {"violations": bad, "leg_ik": r_}
            s.unsupported = bool(bad) or r_.get("status") != "ok"
    fB = ctl["fB"]
    rep["distance_m"] = round(float(np.linalg.norm(fB.o[:2] - fA.o[:2])), 4)
    rep["defender_origin"] = [round(float(x), 4) for x in fB.o]
    rep["defender_yaw_deg"] = round(fB.yaw, 2)
    return A, B, fA, ctl, strikes, N, fps, frame_pose, def_pose, rep
