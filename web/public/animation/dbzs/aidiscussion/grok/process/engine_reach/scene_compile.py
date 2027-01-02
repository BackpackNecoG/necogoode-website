#!/usr/bin/env python3
"""
Grok Fight Engine Scene Compiler (scene_compile.py)
Pure engine pipeline: scene_script.json + move_library_v1 -> scene_compiled.json + resolved_chain.json
No AI anywhere in motion or rendering.
"""
import argparse, gzip, json, math, os, time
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


# ---------- L4 hierarchical motion and solo-move pairing ----------
L4_REST_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "l4_rest.json")
if not os.path.exists(L4_REST_PATH):
    L4_REST_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "l4_rest.json")
UE2L4 = {"pelvis":"LowerTorso","spine_01":"Spine","spine_02":"UpperTorso","spine_03":"Chest","neck_01":"NeckMid","neck_02":"HeadBase","head":"Head",
 "clavicle_l":"LeftClavicle","upperarm_l":"LeftUpperArm","lowerarm_l":"LeftLowerArm","hand_l":"LeftHand","clavicle_r":"RightClavicle","upperarm_r":"RightUpperArm","lowerarm_r":"RightLowerArm","hand_r":"RightHand",
 "thigh_l":"LeftUpperLeg","calf_l":"LeftLowerLeg","foot_l":"LeftFoot","ball_l":"LeftToeBase","thigh_r":"RightUpperLeg","calf_r":"RightLowerLeg","foot_r":"RightFoot","ball_r":"RightToeBase"}

def q_to_mat(q):
 x,y,z,w=q_norm(np.asarray(q,float))
 return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
                  [2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],
                  [2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])

def mat_to_q(M):
 tr=float(np.trace(M))
 if tr>0:
  s=math.sqrt(tr+1.0)*2
  q=np.array([(M[2,1]-M[1,2])/s,(M[0,2]-M[2,0])/s,(M[1,0]-M[0,1])/s,.25*s])
 else:
  i=int(np.argmax(np.diag(M)))
  if i==0:
   s=math.sqrt(max(1e-12,1+M[0,0]-M[1,1]-M[2,2]))*2
   q=np.array([.25*s,(M[0,1]+M[1,0])/s,(M[0,2]+M[2,0])/s,(M[2,1]-M[1,2])/s])
  elif i==1:
   s=math.sqrt(max(1e-12,1+M[1,1]-M[0,0]-M[2,2]))*2
   q=np.array([(M[0,1]+M[1,0])/s,.25*s,(M[1,2]+M[2,1])/s,(M[0,2]-M[2,0])/s])
  else:
   s=math.sqrt(max(1e-12,1+M[2,2]-M[0,0]-M[1,1]))*2
   q=np.array([(M[0,2]+M[2,0])/s,(M[1,2]+M[2,1])/s,.25*s,(M[1,0]-M[0,1])/s])
 return q_norm(q)

def orient_bone(rest_q, rest_up, rest_left, up, left):
 def basis(u,l):
  z=np.asarray(u,float); z=z/max(np.linalg.norm(z),1e-9)
  x=np.asarray(l,float)-z*float(np.dot(l,z))
  if np.linalg.norm(x)<1e-6:
   x=np.cross(z,[0.0,1.0,0.0])
   if np.linalg.norm(x)<1e-6: x=np.cross(z,[1.0,0.0,0.0])
  x=x/np.linalg.norm(x)
  return np.column_stack([x,np.cross(z,x),z])
 D=basis(up,left) @ basis(rest_up,rest_left).T
 return q_norm(q_mul(mat_to_q(D),rest_q))

def l4_to_stage(v):
 return np.array([-v[1],-v[0],v[2]],dtype=float)

def clone_actor(a):
 return {"pelvis_H":np.array(a["pelvis_H"],dtype=float).copy(),
         "dirs":{k:np.array(v,dtype=float).copy() for k,v in a["dirs"].items()}}

def mirror_actor(a):
 dirs={}
 for bn,d in a["dirs"].items():
  if bn.startswith("_"):
   dirs[bn]=np.array([d[0],-d[1],-d[2]],dtype=float)
  else:
   dirs[swap_lr_name(bn)]=np.array([-d[0],d[1],d[2]],dtype=float)
 p=np.array(a["pelvis_H"],dtype=float).copy(); p[0]*=-1
 return {"pelvis_H":p,"dirs":dirs}

def blend_actor(a,b,t):
 keys=dict.fromkeys(list(a["dirs"])+list(b["dirs"]))
 return {"pelvis_H":(1-t)*a["pelvis_H"]+t*b["pelvis_H"],
         "dirs":{k:v_slerp(a["dirs"].get(k,b["dirs"].get(k)),b["dirs"].get(k,a["dirs"].get(k)),t) for k in keys}}

def smooth(t):
 t=float(np.clip(t,0.0,1.0))
 return t*t*(3-2*t)

_L4_CACHE={}
def extract_l4_frames(m):
 mid=m["move_id"]
 if mid not in _L4_CACHE:
  rest=json.load(open(L4_REST_PATH,encoding="utf-8"))["bones"]
  R={k:np.array(v["matrix"],float) for k,v in rest.items()}
  links={}
  order=[]
  def visit(n):
   if n in order:return
   p=rest[n]["parent"]
   if p: visit(p)
   order.append(n)
   links[n]=(np.linalg.inv(R[p])@R[n]) if p else R[n]
  for n in UE2L4.values():visit(n)
  stat=float((m.get("parametric_spec") or {}).get("stature_m_original") or 1.75)
  rest_height=1.75
  out=[]
  for fr in m["bones_per_frame"]:
   rec={}
   for slot,a in fr["actors"].items():
    loc={UE2L4[k]:v.get("quat_xyzw") for k,v in a["bones"].items() if k in UE2L4}
    P={}
    for n in order:
     B=np.eye(4)
     if loc.get(n): B[:3,:3]=q_to_mat(loc[n])
     if n=="LowerTorso" and a.get("root_pos_m") is not None:
      B[:3,3]=np.array(a["root_pos_m"],float)*(rest_height if stat<1.1 else stat)
     p=rest[n]["parent"]
     P[n]=(P[p]@links[n]@B) if p else links[n]@B
    dirs={}
    for ue,n in UE2L4.items():
     d=l4_to_stage(P[n][:3,1]); dirs[ue]=d/max(np.linalg.norm(d),1e-9)
    dirs["spine_04"]=dirs["spine_03"].copy()
    dirs["spine_05"]=dirs["spine_03"].copy()
    # L4 character faces -Y; anatomical left is +X.
    for key,n in [("_pelvis_left","LowerTorso"),("_chest_left","Chest")]:
     delta=P[n][:3,:3]@R[n][:3,:3].T
     dirs[key]=l4_to_stage(delta @ np.array([1.0,0.0,0.0]))
    # Normalize chibi pelvis height to adult proportions; source rest rig is fixed.
    rec[slot]={"pelvis_H":l4_to_stage(P["LowerTorso"][:3,3])/rest_height,"dirs":dirs}
   out.append(rec)
  _L4_CACHE[mid]=out
 return [{s:clone_actor(a) for s,a in fr.items()} for fr in _L4_CACHE[mid]]

def load_library_move(lib,mid):
 p=os.path.join(lib,"moves",mid+".json")
 if os.path.exists(p):
  with open(p,encoding="utf-8") as f:return json.load(f)
 with gzip.open(p+".gz","rt",encoding="utf-8") as f:return json.load(f)

def add_capture_orientation(frames):
 for fr in frames:
  for slot,a in fr.items():
   d=a["dirs"]
   default=np.array([0.0,-1.0,0.0]) if slot=="A" else np.array([0.0,1.0,0.0])
   d.setdefault("_pelvis_left",default.copy())
   d.setdefault("_chest_left",default.copy())
 return frames

def sample_actor(frames,slot,f):
 f=float(np.clip(f,0,len(frames)-1))
 i=int(math.floor(f)); j=min(i+1,len(frames)-1)
 return blend_actor(frames[i][slot],frames[j][slot],f-i)

def rotate_actor(a,deg,pivot):
 if abs(deg)<1e-8:return
 r=math.radians(deg); co,si=math.cos(r),math.sin(r)
 M=np.array([[co,-si,0],[si,co,0],[0,0,1.0]])
 a["pelvis_H"]=pivot+M@(a["pelvis_H"]-pivot)
 a["dirs"]={k:M@v for k,v in a["dirs"].items()}

def primary_effector(e):
 e=(e or "").lower()
 if e in ("l_foot","foot_l"):return "foot_l"
 if e in ("r_foot","foot_r"):return "foot_r"
 if e in ("l_fist","l_palm","hand_l"):return "hand_l"
 if e in ("r_fist","r_palm","hand_r"):return "hand_r"
 return "hand_r"

def flip_effector(e):
 if e.startswith("l_"):return "r_"+e[2:]
 if e.startswith("r_"):return "l_"+e[2:]
 return e

def apply_grounding(solver,a):
 # Ground a standing chibi-derived move after retargeting to adult proportions.
 _,_,w,_=solver.solve_frame(a["pelvis_H"]*172.0,a["dirs"],-90.0)
 low=min(float(w[b][2]) for b in ["foot_l","foot_r","ball_l","ball_r"])
 if low>1.0:
  a["pelvis_H"][2]-=(low-1.0)/172.0


# ---------- Standing Rule: both_active (golden-derived thresholds & library fill) ----------
ACTIVE_ROOT_CM_S = 25.0
ACTIVE_LIMB_DEG_S = 180.0
GOLDEN_BOTH_ACTIVE_MIN_PCT = 94.47
GOLDEN_BOTH_ACTIVE_MEDIAN_PCT = 96.55
MAX_IDLE_STREAK_FRAMES = 4

class BothActiveLibrary:
    """Queries move_library_v1/index.json for real L4 moves in priority order:
    (a) counter-attack / trade, (b) defense (slip/sway/parry/block/duck),
    (c) force-scaled hit reaction, (d) footwork / circling / feint."""
    def __init__(self, lib_root):
        self.lib_root = lib_root
        self.recent = []
        self.recent_by_bucket = {}
        self.buckets = {"a_counter": [], "b_defense": [], "c_hit_react": [], "d_footwork": []}
        idx_path = os.path.join(lib_root, "index.json")
        if not os.path.exists(idx_path):
            return
        moves = json.load(open(idx_path, encoding="utf-8")).get("moves", [])
        for m in moves:
            if m.get("source_format") != "l4_bone_rotations_v2.0":
                continue
            if m.get("quality") != "ok" or int(m.get("frame_count") or 0) < 16:
                continue
            mid = m["move_id"]
            if "weapon" in mid or "sword" in mid or "staff" in mid or "tpose" in mid:
                continue
            act = (m.get("intent") or {}).get("action")
            if act == "strike" and "air_" not in mid and "headbutt" not in mid:
                self.buckets["a_counter"].append(m)
            elif act in ("dodge", "block"):
                self.buckets["b_defense"].append(m)
            elif act == "reaction":
                self.buckets["c_hit_react"].append(m)
            elif act in ("locomotion", "idle") and "crouch_walk" not in mid:
                self.buckets["d_footwork"].append(m)

    @staticmethod
    def _family(mid):
        return mid.rsplit("_s", 1)[0] if (len(mid) > 3 and mid[-2] == "s" and mid[-1].isdigit() and mid[-3] == "_") else mid

    def _pick_from(self, candidates, prefer_kws=(), prev_move=None, loaded=None, bucket='default'):
        recent_fams = [self._family(x) for x in self.recent_by_bucket.get(bucket, [])[-6:]]
        scored = []
        for m in candidates:
            mid = m["move_id"]
            fam = self._family(mid)
            sc = 0.0
            if fam in recent_fams:
                sc -= 25.0
            for kw in prefer_kws:
                if kw in mid.lower():
                    sc += 3.0
            # Prefer crisp mid-length clips (18-60f)
            fc = int(m.get("frame_count") or 30)
            if 18 <= fc <= 60:
                sc += 1.5
            scored.append((sc, mid, m))
        scored.sort(key=lambda x: (-x[0], x[1]))
        for sc, mid, m in scored[:12]:
            try:
                full = loaded[mid] if (loaded is not None and mid in loaded) else load_library_move(self.lib_root, mid)
                if prev_move is not None:
                    ok, _ = can_chain(prev_move, full)
                    if not ok:
                        continue
                if loaded is not None:
                    loaded[mid] = full
                self.recent.append(mid)
                self.recent_by_bucket.setdefault(bucket, []).append(mid)
                return mid, full
            except Exception:
                continue
        # Fallback without strict chain filter if all 12 rejected
        for sc, mid, m in scored[:6]:
            try:
                full = loaded[mid] if (loaded is not None and mid in loaded) else load_library_move(self.lib_root, mid)
                if loaded is not None:
                    loaded[mid] = full
                self.recent.append(mid)
                return mid, full
            except Exception:
                continue
        return None, None

    def select_pre_contact_fill(self, beat, prev_move, loaded):
        """Priority: (a) counter-attack/trade -> (b) defense -> (d) footwork/feint."""
        lbl = str(beat.get("contact_label") or beat.get("label") or "").lower()
        tgt = str(beat.get("contact_target") or "body").lower()
        # Explicit evasion / partial hit beats prioritize (b) defense timed to contact
        if "evasion" in lbl or "partial" in lbl or "backhand" in lbl:
            tier_order = [
                ("b_defense", ("sway", "slip", "duck", "dodge", "parry", "block_high")),
                ("a_counter", ("jab", "cross", "punch", "palm")),
                ("d_footwork", ("back_step", "circle", "stance")),
            ]
        elif "palm" in lbl or "blast" in lbl or "backfist" in lbl:
            tier_order = [
                ("b_defense", ("parry", "block_high", "block_body", "sway", "dodge")),
                ("a_counter", ("jab", "punch", "palm", "strike")),
                ("d_footwork", ("back_step", "stance", "circle")),
            ]
        else:
            # Default: (a) simultaneous counter-attack / trade first, then (b) defense, then (d) footwork
            tier_order = [
                ("a_counter", ("jab", "punch", "palm", "hook", "strike")),
                ("b_defense", ("block_body", "parry", "sway", "dodge", "block")),
                ("d_footwork", ("back_step", "stance", "circle")),
            ]
        for tier, kws in tier_order:
            mid, full = self._pick_from(self.buckets.get(tier, []), prefer_kws=kws, prev_move=prev_move, loaded=loaded, bucket=tier)
            if mid is not None:
                return tier, mid, full
        return None, None, None

    def select_recovery_footwork(self, prev_move, loaded):
        mid, full = self._pick_from(self.buckets.get("d_footwork", []), prefer_kws=("back_step", "stance", "circle"), prev_move=prev_move, loaded=loaded, bucket="d_footwork")
        return mid, full

    def select_hit_reaction(self, beat, prev_move, loaded):
        """Force- and target-scaled reaction selection with family no-repeat window."""
        tgt = str(beat.get("contact_target") or "body").lower()
        force = str((beat.get("defender") or {}).get("force") or "medium").lower()
        if force == "heavy":
            kws = ("blasted_back_skid", "heavy_stagger", "blasted_back_fall", "stagger")
        elif force == "light":
            kws = ("flinch_head", "hit_react_head", "flinch") if "head" in tgt else ("flinch_body", "hit_react_body", "flinch")
        else:
            kws = ("hit_react_head", "flinch_head", "stagger") if "head" in tgt else ("hit_react_body", "heavy_stagger", "stagger")
        mid, full = self._pick_from(self.buckets.get("c_hit_react", []), prefer_kws=kws, prev_move=prev_move, loaded=loaded, bucket="c_hit_react")
        return mid, full

def apply_continuous_motion_layer(timeline, fps, H_cm, contact_frames):
    """Low-level martial-arts rhythm (guard sway, weight-shift bounce, breathing) so no fighter
    is ever frozen even for a few frames, while preserving contact alignment and grounded feet."""
    n = len(timeline)
    cf_set = {int(c["global_frame"]) for c in contact_frames}
    for fi in range(n):
        t = fi / float(fps)
        # Attenuate pelvis XY right on contact frames so measured contact distance stays exact
        near_contact = any(abs(fi - cf) <= 1 for cf in cf_set)
        xy_scale = 0.15 if near_contact else 1.0
        for si, slot in enumerate(["A", "B"]):
            a = timeline[fi][slot]
            # Supine knockdown modulation: if pelvis < 0.30 H, keep gentle breathing only
            pz = float(a["pelvis_H"][2])
            standing = float(np.clip((pz - 0.25) / 0.22, 0.0, 1.0))
            ph = 0.0 if si == 0 else 1.85  # out-of-phase fighters
            # 2.4 Hz weight-shift bounce & 1.3 Hz guard sway
            bounce_z = (0.011 * math.sin(2.0 * math.pi * 2.4 * t + ph)) * standing
            sway_x = (0.014 * math.sin(2.0 * math.pi * 1.35 * t + ph)) * standing * xy_scale
            sway_y = (0.010 * math.cos(2.0 * math.pi * 1.15 * t + ph)) * standing * xy_scale
            a["pelvis_H"] = a["pelvis_H"] + np.array([sway_x, sway_y, bounce_z])

            # Continuous guard bob + breathing micro-rotation on upper body & arms
            arm_ang = math.radians((6.0 * standing + 5.0 * (1.0 - standing)) * math.sin(2.0 * math.pi * 2.6 * t + ph))
            fore_ang = math.radians((8.5 * standing + 5.0 * (1.0 - standing)) * math.cos(2.0 * math.pi * 2.9 * t + ph + 0.5))
            torso_ang = math.radians((3.2 * standing + 1.5 * (1.0 - standing)) * math.sin(2.0 * math.pi * 1.8 * t + ph))
            q_arm_l = q_from_axis_angle([0.0, 1.0, 0.0], arm_ang)
            q_arm_r = q_from_axis_angle([0.0, 1.0, 0.0], -arm_ang * 0.85)
            q_fore_l = q_from_axis_angle([1.0, 0.0, 0.0], fore_ang)
            q_fore_r = q_from_axis_angle([1.0, 0.0, 0.0], -fore_ang * 0.9)
            q_torso = q_from_axis_angle([0.0, 1.0, 0.0], torso_ang)
            dirs = a["dirs"]
            for bn, qd in [
                ("spine_02", q_torso), ("spine_03", q_torso), ("head", q_torso),
                ("upperarm_l", q_arm_l), ("upperarm_r", q_arm_r),
                ("lowerarm_l", q_fore_l), ("lowerarm_r", q_fore_r),
            ]:
                if bn in dirs:
                    v = q_rot(qd, dirs[bn])
                    vn = np.linalg.norm(v)
                    if vn > 1e-6:
                        dirs[bn] = v / vn


# ---------- Fight-Feel Rules & Golden-Calibrated QA Gate ----------
FF_MIN_DIST_RANGE_H = 0.95       # Golden: 1.54 - 1.81 H (old: 0.76 H)
FF_MIN_MID_TRAVEL_H_S = 0.40     # Golden: 0.70 - 1.05 H/s (old: 0.24 H/s)
FF_MIN_FOLLOW_THROUGH_CM = 10.0  # Golden clip1: 19.4 cm (old: 2.9 cm)
FF_MAX_DECEL_RATIO = 0.85        # Impact hit-stop decel (old: 1.78)
FF_MIN_RX_UNIQUE_RATIO = 0.75    # Reaction variety (old: 0.50)
FF_MIN_HANDOFFS = 3              # Back-and-forth trades (old: 2)
FF_MIN_FLURRIES = 2              # Rapid combo/trade links <= 0.55s (old: 0)

def apply_orbit_and_hitstop(timeline, fps, H_cm, contact_frames):
    """Apply subtle lateral orbit drift (breaking 1D line, zeroing at contacts)
    and 2-frame anime hit-stop deceleration around non-miss contacts."""
    n = len(timeline)
    cfs = sorted([c for c in contact_frames if c.get("kind") != "miss"], key=lambda x: int(x["global_frame"]))
    cf_idx = [int(c["global_frame"]) for c in cfs]

    # 1. Lateral Y-orbit drift (opposing slow arc up to +-16 cm, smoothly zeroed within +-3f of any contact)
    for fi in range(n):
        t = fi / float(fps)
        min_d = min((abs(fi - cf) for cf in cf_idx), default=99)
        contact_att = float(np.clip((min_d - 2.0) / 5.0, 0.0, 1.0))
        arc_H = (16.0 / H_cm) * math.sin(2.0 * math.pi * 0.22 * t) * contact_att
        timeline[fi]["A"]["pelvis_H"][1] += arc_H
        timeline[fi]["B"]["pelvis_H"][1] -= arc_H

    # 2. Anime 2-frame hit-stop impact deceleration right at each non-miss contact frame
    # Blend cf+1 heavily toward cf (72% hold) and cf+2 lightly (30% hold) on attacker's strike pose,
    # giving tactile impact weight before snapping into follow-through & defender recoil.
    for c in cfs:
        cf = int(c["global_frame"])
        att = c.get("attacker_slot", "A")
        if cf < 1 or cf + 2 >= n:
            continue
        p_cf = clone_actor(timeline[cf][att])
        timeline[cf + 1][att] = blend_actor(timeline[cf + 1][att], p_cf, 0.72)
        timeline[cf + 2][att] = blend_actor(timeline[cf + 2][att], p_cf, 0.28)

def measure_fight_feel_qa(world_pos_by_slot, contact_frames, resolved_beats, fps, H_cm):
    """Compute golden-calibrated fight-feel QA metrics."""
    n = len(world_pos_by_slot["A"])
    dur = n / float(fps)
    pA = np.array([f["pelvis"] for f in world_pos_by_slot["A"]], float) / H_cm
    pB = np.array([f["pelvis"] for f in world_pos_by_slot["B"]], float) / H_cm
    dist = np.linalg.norm(pB[:, :2] - pA[:, :2], axis=1)
    dist_range_H = float(np.max(dist) - np.min(dist))
    mid = 0.5 * (pA[:, 0] + pB[:, 0])
    mid_travel = float(np.mean(np.abs(np.diff(mid)) * fps)) if n > 1 else 0.0
    mid_span = float(np.max(mid) - np.min(mid))

    cfs = sorted([c for c in contact_frames], key=lambda x: int(x["global_frame"]))
    cf_nums = [int(c["global_frame"]) for c in cfs]
    gaps = [(b - a) / float(fps) for a, b in zip(cf_nums, cf_nums[1:])]
    flurries = sum(1 for g in gaps if g <= 0.55)

    attackers = [c.get("attacker_slot", "A") for c in cfs]
    max_combo = cur_c = handoffs = 0
    prev_a = None
    for a in attackers:
        if a == prev_a:
            cur_c += 1
        else:
            if prev_a is not None: handoffs += 1
            cur_c = 1
            prev_a = a
        max_combo = max(max_combo, cur_c)

    pushes_cm, follows_cm, decels = [], [], []
    for c in cfs:
        cf = int(c["global_frame"])
        if cf < 3 or cf + 6 >= n:
            continue
        att = c.get("attacker_slot", "A")
        p_att = pA if att == "A" else pB
        p_dfn = pB if att == "A" else pA
        sign = 1.0 if p_dfn[cf, 0] >= p_att[cf, 0] else -1.0
        pushes_cm.append(float((p_dfn[cf + 6, 0] - p_dfn[cf, 0]) * sign * H_cm))
        follows_cm.append(float((p_att[cf + 6, 0] - p_att[cf, 0]) * sign * H_cm))
        w_att = world_pos_by_slot[att]
        eff_str = str(c.get("effector", "")).lower()
        eff = "foot_r" if "r_foot" in eff_str else ("foot_l" if "l_foot" in eff_str else ("hand_l" if "l_fist" in eff_str else "hand_r"))
        if eff in w_att[cf]:
            v_pre = float(np.linalg.norm(w_att[cf][eff] - w_att[cf - 2][eff])) / 2.0
            v_post = float(np.linalg.norm(w_att[cf + 2][eff] - w_att[cf][eff])) / 2.0
            if v_pre > 1e-3:
                decels.append(v_post / v_pre)

    rx_fams = []
    for b in resolved_beats:
        ba = b.get("both_active_fill") or {}
        if ba.get("reaction_move_id"):
            rx_fams.append(BothActiveLibrary._family(ba["reaction_move_id"]))
    rx_unique_ratio = (len(set(rx_fams)) / float(len(rx_fams))) if rx_fams else 1.0
    med_follow = float(np.median(follows_cm)) if follows_cm else 0.0
    med_push = float(np.median(pushes_cm)) if pushes_cm else 0.0
    med_decel = float(np.median(decels)) if decels else 1.0
    dy_cm = np.abs(pB[:, 1] - pA[:, 1]) * H_cm

    checks = {
        "dist_range_H": dist_range_H >= FF_MIN_DIST_RANGE_H,
        "mid_travel_H_s": mid_travel >= FF_MIN_MID_TRAVEL_H_S,
        "attacker_follow_cm": med_follow >= FF_MIN_FOLLOW_THROUGH_CM,
        "hit_stop_decel": med_decel <= FF_MAX_DECEL_RATIO,
        "reaction_variety": rx_unique_ratio >= FF_MIN_RX_UNIQUE_RATIO,
        "handoffs": handoffs >= FF_MIN_HANDOFFS,
        "flurries": flurries >= FF_MIN_FLURRIES,
    }
    return {
        "dist_range_H": round(dist_range_H, 3),
        "dist_min_H": round(float(np.min(dist)), 3),
        "dist_max_H": round(float(np.max(dist)), 3),
        "mid_travel_H_per_s": round(mid_travel, 3),
        "mid_span_H": round(mid_span, 3),
        "median_hit_push_cm": round(med_push, 1),
        "median_attacker_follow_cm": round(med_follow, 1),
        "median_decel_ratio": round(med_decel, 2),
        "rx_unique_ratio": round(rx_unique_ratio, 2),
        "rx_families": rx_fams,
        "max_combo_len": max_combo,
        "attacker_handoffs": handoffs,
        "flurry_count": flurries,
        "strikes_per_s": round(len(cfs) / max(dur, 1e-3), 2),
        "std_dy_cm": round(float(np.std(dy_cm)), 1),
        "checks": checks,
        "passed": all(checks.values()),
    }

def measure_activity_qa(world_pos_by_slot, fps):
    """Compute per-fighter active %, longest idle streak (frames), and both-active %
    using the golden-derived thresholds (root >= 25 cm/s OR summed 8-limb >= 180 deg/s)."""
    LIMB_PAIRS = [
        ("upperarm_l", "lowerarm_l"), ("lowerarm_l", "hand_l"),
        ("upperarm_r", "lowerarm_r"), ("lowerarm_r", "hand_r"),
        ("thigh_l", "calf_l"), ("calf_l", "foot_l"),
        ("thigh_r", "calf_r"), ("calf_r", "foot_r"),
    ]
    n = len(world_pos_by_slot["A"])
    masks = {}
    per_fighter = {}
    for slot in ["A", "B"]:
        frames = world_pos_by_slot[slot]
        rspd = np.zeros(n)
        lspd = np.zeros(n)
        for fi in range(1, n):
            rspd[fi] = float(np.linalg.norm(frames[fi]["pelvis"] - frames[fi - 1]["pelvis"]) * fps)
            s = 0.0
            for a, b in LIMB_PAIRS:
                if a in frames[fi] and b in frames[fi] and a in frames[fi - 1] and b in frames[fi - 1]:
                    v0 = frames[fi - 1][b] - frames[fi - 1][a]
                    v1 = frames[fi][b] - frames[fi][a]
                    n0, n1 = np.linalg.norm(v0), np.linalg.norm(v1)
                    if n0 > 1e-4 and n1 > 1e-4:
                        c = float(np.clip(np.dot(v0, v1) / (n0 * n1), -1.0, 1.0))
                        s += math.degrees(math.acos(c)) * fps
            lspd[fi] = s
        if n > 1:
            rspd[0], lspd[0] = rspd[1], lspd[1]
        m = (rspd >= ACTIVE_ROOT_CM_S) | (lspd >= ACTIVE_LIMB_DEG_S)
        masks[slot] = m
        best = cur = 0
        for v in m:
            if not v:
                cur += 1
                if cur > best: best = cur
            else:
                cur = 0
        per_fighter[slot] = {
            "active_pct": round(100.0 * float(np.mean(m)), 2),
            "longest_idle_f": int(best),
            "median_root_cm_s": round(float(np.median(rspd)), 1),
            "median_limb_deg_s": round(float(np.median(lspd)), 1),
        }
    both = masks["A"] & masks["B"]
    both_pct = round(100.0 * float(np.mean(both)), 2)
    max_idle = max(per_fighter["A"]["longest_idle_f"], per_fighter["B"]["longest_idle_f"])
    passed = (both_pct >= GOLDEN_BOTH_ACTIVE_MIN_PCT) and (max_idle <= MAX_IDLE_STREAK_FRAMES)
    return {
        "thresholds": {
            "root_cm_s": ACTIVE_ROOT_CM_S,
            "limb_deg_s": ACTIVE_LIMB_DEG_S,
            "golden_both_active_min_pct": GOLDEN_BOTH_ACTIVE_MIN_PCT,
            "max_idle_streak_f": MAX_IDLE_STREAK_FRAMES,
        },
        "fighters": per_fighter,
        "both_active_pct": both_pct,
        "max_idle_streak_f": max_idle,
        "passed": passed,
    }

def build_solo_segment(b,m,args,loaded,timeline,solvers,H_cm,ba_lib=None,prev_def_move=None):
 mid=b["move_id"]
 raw=extract_move_frames(m,args.lib,args.rt1_frames)
 src_s=int(b.get("src_start",0)); src_e=int(b.get("src_end",len(raw)-1))
 tgt_n=int(b["target_frames"])
 swap=bool(b.get("swap_roles",False))
 att,dfn=("B","A") if swap else ("A","B")
 sign=-1.0 if swap else 1.0

 keys=b.get("yaw_correction_deg")
 if keys:
  pivot=raw[src_s]["A"]["pelvis_H"].copy(); pivot[2]=0
  for i in range(len(raw)):
   angles=[]
   for k0,k1 in zip(keys,keys[1:]):
    if k0[0]<=i<=k1[0]:
     angles.append(k0[1]+(k1[1]-k0[1])*smooth((i-k0[0])/max(1e-9,k1[0]-k0[0])))
   ang=angles[0] if angles else (keys[0][1] if i<keys[0][0] else keys[-1][1])
   rotate_actor(raw[i]["A"],ang,pivot)

 if b.get("procedural_backhand"):
  base=clone_actor(raw[0]["A"])
  def unit(v):
   v=np.asarray(v,float);return v/np.linalg.norm(v)
  # Canonical left is -Y; the right arm sweeps from across the chest toward the right side.
  poses=[
   (src_s,base["dirs"]["upperarm_r"],base["dirs"]["lowerarm_r"],0.0),
   (b["procedural_backhand"]["windup_frame"],unit([.30,-.65,-.70]),unit([.35,-.90,.26]),-18.0),
   (b["procedural_backhand"]["contact_frame"],unit([.98,.08,.16]),unit([1.0,.04,.10]),8.0),
   (b["procedural_backhand"]["follow_frame"],unit([.32,.92,.05]),unit([.12,.98,.08]),22.0),
   (src_e,base["dirs"]["upperarm_r"],base["dirs"]["lowerarm_r"],0.0),
  ]
  for i in range(len(raw)):
   a=clone_actor(base)
   j=0
   while j<len(poses)-2 and i>poses[j+1][0]:j+=1
   p0,p1=poses[j],poses[j+1]
   t=smooth((i-p0[0])/max(1,p1[0]-p0[0]))
   a["dirs"]["upperarm_r"]=v_slerp(p0[1],p1[1],t)
   a["dirs"]["lowerarm_r"]=v_slerp(p0[2],p1[2],t)
   a["dirs"]["hand_r"]=a["dirs"]["lowerarm_r"].copy()
   yaw=(1-t)*p0[3]+t*p1[3]
   # Blend arm and upper-body twist; keep feet planted.
   pivot=a["pelvis_H"].copy()
   saved={k:a["dirs"][k].copy() for k in ["upperarm_r","lowerarm_r","hand_r"]}
   rotate_actor(a,yaw,pivot)
   keep_lower=["pelvis","thigh_l","calf_l","foot_l","ball_l","thigh_r","calf_r","foot_r","ball_r","_pelvis_left"]
   for k in keep_lower:a["dirs"][k]=base["dirs"][k].copy()
   a["dirs"].update(saved)
   raw[i]={"A":a}

 cw=(m.get("contact_windows") or [{}])[0]
 pk=float(b.get("contact_src_frame", cw.get("peak_frame", src_s + 0.55 * (src_e - src_s))))
 lc=int(round((pk-src_s)/max(1,src_e-src_s)*(tgt_n-1)))
 lc=max(1,min(tgt_n-1,lc))

 ds=dict(b["defender"])
 if ba_lib is not None and ds.get("auto_reaction"):
  rx_mid, rx_full = ba_lib.select_hit_reaction(b, prev_def_move, loaded)
  if rx_mid is not None:
   ds["move_id"] = rx_mid
   ds["src_start"] = int(ds.get("src_start", 2))
   ds["src_end"] = min(int(rx_full.get("frame_count", 48)) - 1, int(ds.get("src_end", 32)))
 dm=loaded[ds["move_id"]]
 draw=extract_move_frames(dm,args.lib,args.rt1_frames)
 add_capture_orientation(draw)
 dslot=ds.get("actor","A")
 d0=int(ds.get("src_start",0)); d1=int(ds.get("src_end",len(draw)-1))
 ddur=int(ds.get("frames",max(1,tgt_n-1-lc)))
 blend=min(int(b.get("blend_frames",4)),len(timeline),tgt_n-1) if timeline else 0

 if timeline:
  anchor={s:clone_actor(timeline[len(timeline)-1][s]) for s in ["A","B"]}
 else:
  anchor={s:{"pelvis_H":np.array([-0.35 if s=="A" else 0.35,0.0,0.54]),"dirs":{}} for s in ["A","B"]}

 guard_cache=extract_move_frames(loaded[ds["pre_guard_move_id"]],args.lib,args.rt1_frames) if ds.get("pre_guard_move_id") else None
 # both_active: fill defender's pre-contact window (0..lc) with real library move (a counter -> b defense -> d footwork)
 fill_tier, fill_mid, fill_move = (None, None, None)
 fill_raw = None
 rec_mid, rec_raw = (None, None)
 if ba_lib is not None and not getattr(args, "no_both_active", False):
  fill_tier, fill_mid, fill_move = ba_lib.select_pre_contact_fill(b, prev_def_move, loaded)
  if fill_move is not None:
   fill_raw = extract_move_frames(fill_move, args.lib, args.rt1_frames)
  # If reaction ends before segment end and is not knockdown, pick active recovery footwork
  if lc + ddur < tgt_n - 2 and "knockdown" not in ds["move_id"] and "fall" not in ds["move_id"]:
   rec_mid, rec_move = ba_lib.select_recovery_footwork(dm, loaded)
   if rec_move is not None:
    rec_raw = extract_move_frames(rec_move, args.lib, args.rt1_frames)
 seg=[]
 for i in range(tgt_n):
  f=src_s+(src_e-src_s)*i/max(1,tgt_n-1)
  a=sample_actor(raw,"A",f)
  if swap:a=mirror_actor(a)
  v=(i-lc)/max(1,ddur)
  df=d0+(d1-d0)*float(np.clip(v,0,1))
  d=sample_actor(draw,dslot,df)
  if dslot!=dfn:d=mirror_actor(d)
  if fill_raw is not None:
   # Active pre-contact library move timed right up to contact frame lc!
   f_end_idx = min(len(fill_raw) - 1, max(4, int(round(0.75 * (len(fill_raw) - 1)))))
   fi_fill = f_end_idx * min(1.0, i / max(1, lc))
   g = sample_actor(fill_raw, "A", fi_fill)
   if dfn == "B": g = mirror_actor(g)
   g0 = sample_actor(fill_raw, "A", 0.0)
   if dfn == "B": g0 = mirror_actor(g0)
   # Keep defender anchored near starting XY (subtle footwork travel <= 0.10 H) so contact alignment stays tight
   g_dxy = np.clip(g["pelvis_H"][:2] - g0["pelvis_H"][:2], -0.10, 0.10)
   g["pelvis_H"][:2] = g0["pelvis_H"][:2] + g_dxy
   reaction_start=sample_actor(draw,dslot,d0)
   if dslot!=dfn:reaction_start=mirror_actor(reaction_start)
   delta_xy=d["pelvis_H"][:2]-reaction_start["pelvis_H"][:2]
   if i < lc:
    d = clone_actor(g)
   elif i == lc:
    # Same-frame coupled reaction start on exact contact frame lc!
    d = blend_actor(g, d, 0.45)
   else:
    blend_n=max(2, int(ds.get("reaction_blend_frames",3)))
    w=smooth((i-lc)/max(1,blend_n))
    d=blend_actor(g,d,w)
    # Chain into active recovery footwork if reaction finishes before beat end
    if rec_raw is not None and i > lc + ddur:
     rf = (len(rec_raw) - 1) * min(1.0, (i - (lc + ddur)) / max(1, tgt_n - 1 - (lc + ddur)))
     rc = sample_actor(rec_raw, "A", rf)
     if dfn == "B": rc = mirror_actor(rc)
     rw = smooth((i - (lc + ddur)) / 4.0)
     keep_xy = d["pelvis_H"][:2].copy()
     d = blend_actor(d, rc, rw)
     d["pelvis_H"][:2] = keep_xy
  elif "pre_guard_frame" in ds:
   if ds.get("pre_guard_move_id"):
    g=sample_actor(guard_cache,"A",float(ds["pre_guard_frame"]))
    if dfn=="B":g=mirror_actor(g)
   else:
    g=sample_actor(draw,dslot,float(ds["pre_guard_frame"]))
    if dslot!=dfn:g=mirror_actor(g)
   reaction_start=sample_actor(draw,dslot,d0)
   if dslot!=dfn:reaction_start=mirror_actor(reaction_start)
   delta_xy=d["pelvis_H"][:2]-reaction_start["pelvis_H"][:2]
   if i<=lc:
    d=clone_actor(g)
   else:
    blend_n=int(ds.get("reaction_blend_frames",4))
    w=smooth((i-lc)/max(1,blend_n))
    d=blend_actor(g,d,w)
    d["pelvis_H"][:2]=g["pelvis_H"][:2]+delta_xy
  seg.append({att:a,dfn:d})

 for s in ["A","B"]:
  initial=seg[0][s]["pelvis_H"].copy()
  spec=ds if s==dfn else b
  travel=float(spec.get("travel_scale",1.0))
  depth=float(spec.get("depth_scale",0.25))
  for i,fr in enumerate(seg):
   p=fr[s]["pelvis_H"]
   rel=p-initial
   p[0]=anchor[s]["pelvis_H"][0]+rel[0]*travel
   # Gradually return depth toward the center plane while retaining a little source motion.
   u=smooth(i/max(1,lc))
   p[1]=(1-u)*anchor[s]["pelvis_H"][1]+rel[1]*depth

 eff=b.get("contact_effector",cw.get("effector","r_fist"))
 eff_actual=flip_effector(eff) if swap else eff
 target=b.get("contact_target",cw.get("target_region","torso"))
 target_bone={"head":"head","torso":"spine_03","body":"spine_03","chest":"spine_03","abdomen":"spine_02"}.get(target,"spine_03")
 target_bone=b.get("contact_target_bone",target_bone)

 if b.get("ground",False):
  for fr in seg:
   apply_grounding(solvers[att],fr[att])

 def solve_at(fr,s):
  yaw=-90.0 if s=="A" else 90.0
  return solvers[s].solve_frame(fr[s]["pelvis_H"]*H_cm,fr[s]["dirs"],yaw)[2]

 wa=solve_at(seg[lc],att); wd=solve_at(seg[lc],dfn)
 eb=primary_effector(eff_actual)
 ep=wa[eb].copy()
 if eb.startswith("foot_"):
  ep=0.5*(wa[eb]+wa[eb.replace("foot_","ball_")])
 tp=wd[target_bone].copy()
 want=float(b.get("contact_joint_cm",18.0))
 if b.get("align_depth",False):
  depth_correction=(tp[1]-ep[1])/H_cm
  for i,fr in enumerate(seg):
   u=smooth(i/max(1,lc))
   fr[att]["pelvis_H"][1]+=0.5*depth_correction*u
   fr[dfn]["pelvis_H"][1]-=0.5*depth_correction*u
  ep[1]=0.5*(ep[1]+tp[1])
  tp[1]=ep[1]
 yz=float(np.hypot(ep[1]-tp[1],ep[2]-tp[2]))
 forward=max(float(b.get("min_contact_forward_cm",10.0)),math.sqrt(max(0.0,want*want-yz*yz)))
 desired_dx=sign*forward
 delta=((ep[0]+desired_dx)-tp[0])/H_cm

 share=float(b.get("contact_attacker_share",0.65))
 ashift=-delta*share
 dshift=delta*(1-share)

 # Keep both fighters in the locked wide camera by gently recentering the pair.
 contact_mid=0.5*(seg[lc]["A"]["pelvis_H"][0]+ashift*(att=="A")+dshift*(dfn=="A")
                  +seg[lc]["B"]["pelvis_H"][0]+ashift*(att=="B")+dshift*(dfn=="B"))
 center_target=float(b.get("center_target_H",0.0))
 recenter=float(b.get("recenter",0.55))*(center_target-contact_mid)
 ashift+=recenter; dshift+=recenter

 push=float(ds.get("extra_push_cm",0.0))/H_cm
 recover=int(ds.get("recover_frames",0))
 for i,fr in enumerate(seg):
  u=smooth(i/max(1,lc))
  ua=u
  if b.get("approach_frames"):
   n=min(lc,int(b["approach_frames"]))
   ua=smooth((i-(lc-n))/max(1,n))
  fr[att]["pelvis_H"][0]+=ashift*ua
  fr[dfn]["pelvis_H"][0]+=dshift*u
  follow=float(b.get("attacker_follow_cm", 22.0 if not getattr(args, "no_both_active", False) else 0.0))/H_cm
  break_sep=float(b.get("break_away_cm", 0.0))/H_cm
  if i>lc:
   if push:
    fr[dfn]["pelvis_H"][0]+=sign*push*smooth((i-lc)/max(1,min(ddur,14)))
   if follow:
    fr[att]["pelvis_H"][0]+=sign*follow*smooth((i-lc)/max(1,min(8, tgt_n-1-lc)))
   if break_sep and i > lc + 6:
    bu = smooth((i - (lc + 6)) / max(1, tgt_n - 1 - (lc + 6)))
    fr[att]["pelvis_H"][0] -= sign * 0.45 * break_sep * bu
    fr[dfn]["pelvis_H"][0] += sign * 0.55 * break_sep * bu
  if recover and i>lc+ddur-recover:
   # Recover defensive guard at the end of a non-final reaction.
   start=max(lc,lc+ddur-recover)
   w=smooth((i-start)/max(1,tgt_n-1-start))
   g=sample_actor(raw,"A",src_s)
   if not swap:g=mirror_actor(g)
   pos=fr[dfn]["pelvis_H"].copy()
   mixed=blend_actor(fr[dfn],g,w)
   mixed["pelvis_H"][:2]=pos[:2]
   fr[dfn]=mixed

 meta={
  "effector":eff_actual,
  "target_region":target,
  "alignment":{"attacker_shift_cm":round(ashift*H_cm,1),"defender_shift_cm":round(dshift*H_cm,1),
               "target_bone":target_bone,"effector_bone":eb},
  "both_active_fill":{"pre_contact_tier":fill_tier,"pre_contact_move_id":fill_mid,"reaction_move_id":ds["move_id"],"recovery_move_id":rec_mid,"contact_local_frame":lc}
 }
 return seg,meta


# ---------- Extract world-space bone directions & pelvis in height-H coords ----------
# Canonical stage space: X = screen right (-X = Dark/A, +X = Shadow/B), Y = toward camera (+Y = camera), Z = up (0 = floor)
def swap_lr_name(bn):
    if bn.endswith("_l"): return bn[:-2] + "_r"
    if bn.endswith("_r"): return bn[:-2] + "_l"
    return bn

def extract_move_frames(move_json, lib_root, rt1_frames_path):
    mid = move_json["move_id"]
    if move_json.get("source_format") == "l4_bone_rotations_v2.0":
        return extract_l4_frames(move_json)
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
                if bn.startswith("_"):
                    dirs.pop(mbn)
                    dirs.update(mirror_actor({"pelvis_H":s["pelvis_H"],"dirs":{bn:d}})["dirs"])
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
    def __init__(self, skel_info, height_m=1.777):
        self.bones = {b["name"]: b for b in skel_info["bones"]}
        self.order = [b["name"] for b in skel_info["bones"]]
        raw_cs = {b["name"]: np.array(b["cs_pos_cm"], dtype=float) for b in skel_info["bones"]}
        head_z = float(raw_cs["head"][2]) if "head" in raw_cs else 162.5
        base_h_cm = head_z + 15.2  # head bone to crown = 177.7 cm for Quinn/Dark/Shadow
        self.scale = float(height_m * 100.0) / max(base_h_cm, 1e-6)
        self.height_m = float(height_m)
        self.rest_cs_pos = {bn: pos * self.scale for bn, pos in raw_cs.items()}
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
        if "_pelvis_left" in bone_dirs_world:
            cs_q["pelvis"] = orient_bone(self.rest_cs_q["pelvis"], self.rest_aim_cs["pelvis"], np.array([1.0,0.0,0.0]), pel_dir, bone_dirs_world["_pelvis_left"])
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
                    if bn in ("spine_01","spine_02","spine_03","spine_04","spine_05","neck_01","neck_02") and "_chest_left" in bone_dirs_world:
                        pl=bone_dirs_world["_pelvis_left"]; ch=bone_dirs_world["_chest_left"]
                        weight={"spine_01":0.25,"spine_02":0.6}.get(bn,1.0)
                        lat=(1-weight)*pl+weight*ch
                        if np.linalg.norm(lat)<1e-5: lat=ch
                        q_b_cs=orient_bone(self.rest_cs_q[bn],self.rest_aim_cs[bn],np.array([1.0,0.0,0.0]),target_d,lat)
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


# ==============================================================================
# ENGINE REACH, ANTHROPOMETRY, CAPSULE COLLISION, FINAL CONTACT IK & KI PHYSICS
# ==============================================================================

HEAD_CROWN_OFFSET_CM = 15.2  # head bone (162.5 cm) -> crown (177.7 cm) on base Quinn skeleton

def compute_character_profile(skel_info, height_m=1.777, name="Fighter"):
    """
    Derive exact per-character anthropometry (segment lengths & capsule radii in cm)
    directly from the rest skeleton bone positions, scaled uniformly to target height_m.
    """
    raw = {b["name"]: np.array(b["cs_pos_cm"], dtype=float) for b in skel_info["bones"]}
    base_h_cm = float(raw["head"][2]) + HEAD_CROWN_OFFSET_CM if "head" in raw else 177.7
    target_h_cm = float(height_m) * 100.0
    s = target_h_cm / max(base_h_cm, 1e-6)
    p = {bn: pos * s for bn, pos in raw.items()}

    def dist(a, b):
        return float(np.linalg.norm(p[a] - p[b])) if (a in p and b in p) else 0.0

    upper_arm = dist("upperarm_l", "lowerarm_l")
    forearm = dist("lowerarm_l", "hand_l")
    hand_len = round(9.5 * s, 2)  # wrist to fist/knuckle tip
    thigh = dist("thigh_l", "calf_l")
    shin = dist("calf_l", "foot_l")
    foot_len = max(dist("foot_l", "ball_l"), 15.0 * s) + 4.5 * s  # ankle to toe tip
    torso = dist("pelvis", "spine_05")
    neck_head = dist("spine_05", "head") + HEAD_CROWN_OFFSET_CM * s
    shoulder_w = dist("upperarm_l", "upperarm_r") if ("upperarm_l" in p and "upperarm_r" in p) else 2.0 * abs(float(p["upperarm_l"][0]))
    hip_w = dist("thigh_l", "thigh_r") if ("thigh_l" in p and "thigh_r" in p) else 2.0 * abs(float(p["thigh_l"][0]))
    pelvis_h = float(p["pelvis"][2])

    radii = {
        "head": round(9.5 * s, 2),
        "torso": round(12.5 * s, 2),
        "pelvis": round(12.0 * s, 2),
        "upperarm": round(4.6 * s, 2),
        "lowerarm": round(3.8 * s, 2),
        "hand": round(4.2 * s, 2),
        "thigh": round(6.8 * s, 2),
        "calf": round(4.8 * s, 2),
        "foot": round(4.8 * s, 2),
    }

    return {
        "name": name,
        "height_m": round(float(height_m), 4),
        "height_cm": round(target_h_cm, 2),
        "scale": round(s, 4),
        "segments_cm": {
            "upper_arm": round(upper_arm, 2),
            "forearm": round(forearm, 2),
            "hand": round(hand_len, 2),
            "arm_total": round(upper_arm + forearm + hand_len, 2),
            "thigh": round(thigh, 2),
            "shin": round(shin, 2),
            "foot": round(foot_len, 2),
            "leg_total": round(thigh + shin + foot_len, 2),
            "torso": round(torso, 2),
            "neck_head": round(neck_head, 2),
            "shoulder_width": round(shoulder_w, 2),
            "hip_width": round(hip_w, 2),
            "pelvis_height": round(pelvis_h, 2),
        },
        "capsule_radii_cm": radii,
    }


def compute_reach_table(prof_a, prof_b):
    """
    Compute pelvis-to-pelvis ideal & max reach envelopes (cm) for every move family
    from attacker (prof_a) segment lengths and defender (prof_b) body surface radii.
    """
    sa, ra = prof_a["segments_cm"], prof_a["capsule_radii_cm"]
    sb, rb = prof_b["segments_cm"], prof_b["capsule_radii_cm"]
    arm = sa["arm_total"]
    uarm = sa["upper_arm"]
    sh = sa["shoulder_width"]
    thigh = sa["thigh"]
    shin = sa["shin"]
    leg = sa["leg_total"]
    torso_b = rb["torso"]
    pel_a, pel_b = ra["pelvis"], rb["pelvis"]
    head_b = rb["head"]

    def entry(state, mn, ideal, mx, eff_r, tgt_r):
        return {
            "spacing_state": state,
            "min_cm": round(mn, 1),
            "ideal_cm": round(ideal, 1),
            "max_cm": round(mx, 1),
            "effector_radius_cm": round(eff_r, 2),
            "target_radius_cm": round(tgt_r, 2),
        }

    return {
        "attacker": prof_a["name"],
        "defender": prof_b["name"],
        "height_diff_cm": round(prof_a["height_cm"] - prof_b["height_cm"], 2),
        "families": {
            "clinch_hug": entry("clinch", pel_a + pel_b + 6.0, pel_a + pel_b + 14.0, pel_a + pel_b + 36.0, ra["hand"], torso_b),
            "grab":       entry("clinch", pel_a + pel_b + 10.0, 0.55 * arm + torso_b + 8.0, 0.90 * arm + torso_b + 16.0, ra["hand"], torso_b),
            "push":       entry("elbow_knee", pel_a + pel_b + 12.0, 0.65 * arm + torso_b + 8.0, 0.98 * arm + 0.35 * sh + torso_b + 14.0, ra["hand"], torso_b),
            "elbow":      entry("elbow_knee", pel_a + pel_b + 10.0, uarm + 0.35 * sh + torso_b + 4.0, uarm + 0.65 * sh + torso_b + 26.0, ra["lowerarm"], head_b),
            "knee":       entry("elbow_knee", pel_a + pel_b + 10.0, 0.85 * thigh + pel_b + 10.0, thigh + 0.30 * shin + pel_b + 18.0, ra["calf"], torso_b),
            "jab_cross":  entry("punch", pel_a + pel_b + 18.0, 0.82 * arm + 0.35 * sh + torso_b, 1.00 * arm + 0.50 * sh + torso_b + 16.0, ra["hand"], head_b),
            "hook":       entry("punch", pel_a + pel_b + 16.0, 0.70 * arm + 0.35 * sh + head_b + 4.0, 0.95 * arm + 0.45 * sh + head_b + 16.0, ra["hand"], head_b),
            "front_kick": entry("kick", pel_a + pel_b + 24.0, 0.82 * leg + torso_b, 1.00 * leg + torso_b + 18.0, ra["foot"], torso_b),
            "round_kick": entry("kick", pel_a + pel_b + 24.0, 0.78 * leg + torso_b, 0.98 * leg + torso_b + 18.0, ra["foot"], torso_b),
            "ki_range":   entry("ki_range", 300.0, 420.0, 600.0, 16.0, torso_b),
        },
    }


def infer_move_family(beat_dict, cw_meta=None):
    explicit = beat_dict.get("move_family") or (cw_meta or {}).get("move_family")
    if explicit:
        return explicit
    mid = (beat_dict.get("move_id") or "").lower()
    lbl = (beat_dict.get("contact_label") or beat_dict.get("label") or "").lower()
    eff = ((cw_meta or {}).get("effector") or "").lower()
    s = f"{mid} {lbl} {eff}"
    if beat_dict.get("ki_barrage") or beat_dict.get("spacing_state") == "ki_range" or "ki_barrage" in s:
        return "ki_range"
    if "hug" in s or "collar_tie" in s or ("clinch" in s and "knee" not in s and "push" not in s):
        return "clinch_hug"
    if "push" in s or "palm" in s:
        return "push"
    if "grab" in s or "throw" in s:
        return "grab"
    if "elbow" in s:
        return "elbow"
    if "knee" in s:
        return "knee"
    if "round" in s or "back_kick" in s or "spin" in s and "kick" in s:
        return "round_kick"
    if "kick" in s or "foot" in eff or "sweep" in s:
        return "front_kick"
    if "hook" in s or "backfist" in s:
        return "hook"
    return "jab_cross"


def dist_seg_seg(p0, p1, q0, q1):
    """Exact 3D distance and closest points between line segments [p0,p1] and [q0,q1]."""
    u = p1 - p0
    v = q1 - q0
    w = p0 - q0
    a = float(np.dot(u, u))
    b = float(np.dot(u, v))
    c = float(np.dot(v, v))
    d = float(np.dot(u, w))
    e = float(np.dot(v, w))
    D = a * c - b * b
    eps = 1e-8
    if D < eps:
        sc = 0.0
        tc = (e / c) if c > eps else 0.0
    else:
        sc = (b * e - c * d) / D
        tc = (a * e - b * d) / D
    sc = float(np.clip(sc, 0.0, 1.0))
    tc = float(np.clip(tc, 0.0, 1.0))
    # Re-project to ensure exact segment clamping
    cp = p0 + sc * u
    cq = q0 + tc * v
    if c > eps:
        tc = float(np.clip(np.dot(cp - q0, v) / c, 0.0, 1.0))
        cq = q0 + tc * v
    if a > eps:
        sc = float(np.clip(np.dot(cq - p0, u) / a, 0.0, 1.0))
        cp = p0 + sc * u
    diff = cp - cq
    return float(np.linalg.norm(diff)), cp, cq


def build_body_capsules(wpos, profile):
    """Build 15 body capsules [(name, p0, p1, radius_cm)] from solved world bone positions."""
    r = profile["capsule_radii_cm"]
    s = profile["scale"]
    caps = []
    def add(name, b0, b1, rad, ext_z=0.0):
        if b0 in wpos and b1 in wpos:
            p0 = wpos[b0].copy()
            p1 = wpos[b1].copy()
            if ext_z != 0.0:
                p1[2] += ext_z
            caps.append((name, p0, p1, rad))
        elif b0 in wpos:
            p0 = wpos[b0].copy()
            p1 = p0.copy()
            p1[2] += max(ext_z, 4.0 * s)
            caps.append((name, p0, p1, rad))

    add("head", "neck_02", "head", r["head"], ext_z=8.0 * s)
    add("torso", "spine_01", "spine_05", r["torso"])
    add("pelvis", "pelvis", "spine_01", r["pelvis"])
    add("upperarm_l", "upperarm_l", "lowerarm_l", r["upperarm"])
    add("upperarm_r", "upperarm_r", "lowerarm_r", r["upperarm"])
    add("lowerarm_l", "lowerarm_l", "hand_l", r["lowerarm"])
    add("lowerarm_r", "lowerarm_r", "hand_r", r["lowerarm"])
    add("hand_l", "hand_l", "hand_l", r["hand"])
    add("hand_r", "hand_r", "hand_r", r["hand"])
    add("thigh_l", "thigh_l", "calf_l", r["thigh"])
    add("thigh_r", "thigh_r", "calf_r", r["thigh"])
    add("calf_l", "calf_l", "foot_l", r["calf"])
    add("calf_r", "calf_r", "foot_r", r["calf"])
    add("foot_l", "foot_l", "ball_l", r["foot"])
    add("foot_r", "foot_r", "ball_r", r["foot"])
    return caps


def solve_two_bone_ik_dirs(p_root, p_mid, p_end, target, L1, L2):
    """
    Exact analytical 2-bone IK returning new unit directions (d_upper, d_lower)
    that place the end effector onto target while preserving the original bend plane.
    """
    v_t = target - p_root
    d = float(np.linalg.norm(v_t))
    if d < 1e-5:
        d_u = p_mid - p_root
        d_l = p_end - p_mid
        return d_u / max(np.linalg.norm(d_u), 1e-6), d_l / max(np.linalg.norm(d_l), 1e-6)
    u_t = v_t / d
    d_clamped = float(np.clip(d, abs(L1 - L2) + 1.0, L1 + L2 - 0.15))

    # Preserve original bend plane via Gram-Schmidt on current mid offset
    v_cur = p_mid - p_root
    bend = v_cur - np.dot(v_cur, u_t) * u_t
    bn = float(np.linalg.norm(bend))
    if bn < 1e-4:
        # Fallback pole: outward/upward perpendicular
        ref = np.array([0.0, 0.0, 1.0]) if abs(u_t[2]) < 0.9 else np.array([0.0, 1.0, 0.0])
        bend = np.cross(u_t, ref)
        bn = float(np.linalg.norm(bend))
    u_bend = bend / max(bn, 1e-6)

    cos_a = float(np.clip((L1 * L1 + d_clamped * d_clamped - L2 * L2) / max(2.0 * L1 * d_clamped, 1e-6), -1.0, 1.0))
    sin_a = math.sqrt(max(0.0, 1.0 - cos_a * cos_a))
    new_mid = p_root + L1 * (cos_a * u_t + sin_a * u_bend)
    d1 = new_mid - p_root
    d2 = target - new_mid
    return d1 / max(np.linalg.norm(d1), 1e-6), d2 / max(np.linalg.norm(d2), 1e-6)


def resolve_ik_chain_names(eff, w_att, w_def, tgt_bone):
    """Choose the exact 2-bone IK chain (root, mid, end, mode) for an effector."""
    e = (eff or "").lower()
    if e == "l_foot":
        return ("thigh_l", "calf_l", "foot_l", "end")
    if e == "r_foot":
        return ("thigh_r", "calf_r", "foot_r", "end")
    if "foot" in e or "kick" in e:
        dl = float(np.linalg.norm(w_att["foot_l"] - w_def[tgt_bone]))
        dr = float(np.linalg.norm(w_att["foot_r"] - w_def[tgt_bone]))
        return ("thigh_l", "calf_l", "foot_l", "end") if dl <= dr else ("thigh_r", "calf_r", "foot_r", "end")
    if "l_knee" in e:
        return ("thigh_l", "calf_l", "foot_l", "mid")
    if "r_knee" in e:
        return ("thigh_r", "calf_r", "foot_r", "mid")
    if "knee" in e:
        dl = float(np.linalg.norm(w_att["calf_l"] - w_def[tgt_bone]))
        dr = float(np.linalg.norm(w_att["calf_r"] - w_def[tgt_bone]))
        return ("thigh_l", "calf_l", "foot_l", "mid") if dl <= dr else ("thigh_r", "calf_r", "foot_r", "mid")
    if "l_elbow" in e:
        return ("upperarm_l", "lowerarm_l", "hand_l", "mid")
    if "r_elbow" in e:
        return ("upperarm_r", "lowerarm_r", "hand_r", "mid")
    if "elbow" in e:
        dl = float(np.linalg.norm(w_att["lowerarm_l"] - w_def[tgt_bone]))
        dr = float(np.linalg.norm(w_att["lowerarm_r"] - w_def[tgt_bone]))
        return ("upperarm_l", "lowerarm_l", "hand_l", "mid") if dl <= dr else ("upperarm_r", "lowerarm_r", "hand_r", "mid")
    if "l_fist" in e or "l_hand" in e:
        return ("upperarm_l", "lowerarm_l", "hand_l", "end")
    if "r_fist" in e or "r_hand" in e:
        return ("upperarm_r", "lowerarm_r", "hand_r", "end")
    dl = float(np.linalg.norm(w_att["hand_l"] - w_def[tgt_bone]))
    dr = float(np.linalg.norm(w_att["hand_r"] - w_def[tgt_bone]))
    return ("upperarm_l", "lowerarm_l", "hand_l", "end") if dl <= dr else ("upperarm_r", "lowerarm_r", "hand_r", "end")


def target_capsule_bone_and_radius(tgt_region, prof_def):
    t = (tgt_region or "").lower()
    r = prof_def["capsule_radii_cm"]
    if any(k in t for k in ("head", "nose", "face", "chin", "neck")):
        return "head", r["head"]
    if "abdomen" in t or "stomach" in t:
        return "spine_02", r["torso"]
    if "leg" in t or "shin" in t or "thigh" in t:
        return "calf_l", r["calf"]
    return "spine_03", r["torso"]


def allowed_contact_capsules(eff, tgt_region):
    e = (eff or "").lower()
    if "foot" in e or "kick" in e:
        a_caps = {"foot_l", "foot_r", "calf_l", "calf_r"}
    elif "knee" in e:
        a_caps = {"thigh_l", "thigh_r", "calf_l", "calf_r"}
    elif "elbow" in e:
        a_caps = {"upperarm_l", "upperarm_r", "lowerarm_l", "lowerarm_r", "hand_l", "hand_r"}
    else:
        a_caps = {"hand_l", "hand_r", "lowerarm_l", "lowerarm_r", "upperarm_l", "upperarm_r"}
    t = (tgt_region or "").lower()
    if any(k in t for k in ("head", "nose", "face", "chin", "neck")):
        b_caps = {"head", "torso"}
    elif "abdomen" in t:
        b_caps = {"torso", "pelvis"}
    elif "leg" in t or "shin" in t:
        b_caps = {"thigh_l", "thigh_r", "calf_l", "calf_r", "foot_l", "foot_r"}
    else:
        b_caps = {"torso", "pelvis", "head", "upperarm_l", "upperarm_r", "lowerarm_l", "lowerarm_r"}
    return a_caps, b_caps


def simulate_ki_projectiles(script_beats, resolved_beats, world_pos_by_slot, profiles, fps):
    """
    Simulate ki projectiles as first-class engine physics objects:
      - Spawns at exact hand_l / hand_r world position on spawn_frame
      - Integrates position with velocity_cm_s, radius_cm, lifetime_frames
      - Detects projectile-vs-projectile clashes -> ki_clash + explosion FX event
      - Detects projectile-vs-body capsule hits -> ki_hit + explosion FX event
    """
    n_frames = len(world_pos_by_slot["A"])
    projectiles = []
    pid_counter = 0

    for sb, rb in zip(script_beats, resolved_beats):
        kb = sb.get("ki_barrage")
        if not kb:
            continue
        gs, ge = rb["global_frames"]
        shots = kb.get("shots", [])
        speed = float(kb.get("speed_cm_s", 520.0))
        rad = float(kb.get("radius_cm", 15.0))
        life = int(kb.get("lifetime_frames", 45))
        for sh in shots:
            slot = sh.get("shooter", "A")
            hand = sh.get("hand", "hand_r")
            f_off = int(sh.get("frame_offset", 0))
            sf = int(np.clip(gs + f_off, 1, n_frames - 2))
            other = "B" if slot == "A" else "A"
            wp_s = world_pos_by_slot[slot][sf]
            wp_o = world_pos_by_slot[other][sf]
            origin = wp_s.get(hand, wp_s["spine_03"]).copy()
            # Aim horizontally toward opponent chest height (matching height at clash line)
            aim_pt = wp_o.get("spine_03", wp_o["pelvis"]).copy()
            aim_pt[1] = 0.5 * (origin[1] + aim_pt[1])
            aim_pt[2] = float(sh.get("aim_z_cm", 0.5 * (origin[2] + aim_pt[2])))
            origin[2] = aim_pt[2]
            origin[1] = aim_pt[1]
            vec = aim_pt - origin
            vn = float(np.linalg.norm(vec))
            vdir = vec / max(vn, 1e-6)
            vel = vdir * float(sh.get("speed_cm_s", speed))
            pid_counter += 1
            projectiles.append({
                "id": f"ki_{pid_counter:02d}_{slot}_{hand[-1]}",
                "beat_id": rb["beat_id"],
                "shooter": slot,
                "target_slot": other,
                "hand": hand,
                "spawn_frame": sf,
                "end_frame": min(n_frames - 1, sf + life),
                "radius_cm": float(sh.get("radius_cm", rad)),
                "origin_cm": [round(float(x), 2) for x in origin],
                "velocity_cm_s": [round(float(x), 2) for x in vel],
                "status": "active",
                "outcome": "expired",
                "trajectory": [],
                "_pos": origin.copy(),
                "_vel": vel.copy(),
            })

    clashes = []
    hits = []
    explosions = []
    dt = 1.0 / float(fps)

    for fi in range(n_frames):
        # Advance active projectiles
        active = []
        for p in projectiles:
            if p["status"] != "active":
                continue
            if fi < p["spawn_frame"]:
                continue
            if fi > p["end_frame"]:
                p["status"] = "done"
                continue
            if fi > p["spawn_frame"]:
                p["_pos"] = p["_pos"] + p["_vel"] * dt
            p["trajectory"].append({"frame": fi, "pos_cm": [round(float(x), 2) for x in p["_pos"]]})
            active.append(p)

        # 1. Projectile-vs-Projectile collisions (A vs B)
        for i in range(len(active)):
            pa = active[i]
            if pa["status"] != "active":
                continue
            for j in range(i + 1, len(active)):
                pb = active[j]
                if pb["status"] != "active" or pa["shooter"] == pb["shooter"]:
                    continue
                d = float(np.linalg.norm(pa["_pos"] - pb["_pos"]))
                if d <= (pa["radius_cm"] + pb["radius_cm"] + 12.0):
                    mid = 0.5 * (pa["_pos"] + pb["_pos"])
                    pa["status"] = "done"; pa["outcome"] = "clash"; pa["end_frame"] = fi
                    pb["status"] = "done"; pb["outcome"] = "clash"; pb["end_frame"] = fi
                    cid = f"clash_{len(clashes)+1:02d}"
                    clashes.append({
                        "id": cid,
                        "frame": fi,
                        "pos_cm": [round(float(x), 2) for x in mid],
                        "proj_a": pa["id"],
                        "proj_b": pb["id"],
                        "radius_cm": round(pa["radius_cm"] + pb["radius_cm"], 2),
                    })
                    explosions.append({
                        "id": f"exp_{len(explosions)+1:02d}",
                        "kind": "ki_clash",
                        "frame": fi,
                        "duration_frames": 8,
                        "pos_cm": [round(float(x), 2) for x in mid],
                        "scale": 1.15,
                        "source_id": cid,
                    })
                    break

        # 2. Projectile-vs-Body collisions
        for p in active:
            if p["status"] != "active":
                continue
            tgt = p["target_slot"]
            wt = world_pos_by_slot[tgt][fi]
            caps = build_body_capsules(wt, profiles[tgt])
            for cname, c0, c1, crad in caps:
                if cname not in ("torso", "pelvis", "head"):
                    continue
                d_cb, _, _ = dist_seg_seg(p["_pos"], p["_pos"], c0, c1)
                if d_cb <= p["radius_cm"] + crad:
                    p["status"] = "done"; p["outcome"] = "hit"; p["end_frame"] = fi
                    hid = f"ki_hit_{len(hits)+1:02d}"
                    hits.append({
                        "id": hid,
                        "frame": fi,
                        "pos_cm": [round(float(x), 2) for x in p["_pos"]],
                        "proj_id": p["id"],
                        "shooter": p["shooter"],
                        "target_slot": tgt,
                        "hit_capsule": cname,
                    })
                    explosions.append({
                        "id": f"exp_{len(explosions)+1:02d}",
                        "kind": "ki_hit",
                        "frame": fi,
                        "duration_frames": 7,
                        "pos_cm": [round(float(x), 2) for x in p["_pos"]],
                        "scale": 0.95,
                        "source_id": hid,
                    })
                    break

    # Clean internal keys before JSON export
    clean_projs = []
    for p in projectiles:
        cp = {k: v for k, v in p.items() if not k.startswith("_")}
        clean_projs.append(cp)

    return {
        "projectiles": clean_projs,
        "clashes": clashes,
        "hits": hits,
        "explosions": explosions,
    }


def run_final_reach_collision_contact_pass(
    timeline, solvers, profiles, reach_ab, reach_ba, contact_frames, resolved_beats, script_beats, fps, H_cm
):
    """
    Runs AFTER ALL motion/orbit/hitstop/stage-centering layers:
      1. Enforces ki_range separation (3-6 m) and alternating L/R single-hand push poses for ki barrages
      2. Enforces approach reach spacing into move-family envelopes (threat gate)
      3. Resolves 15-capsule inter-fighter body collisions every frame (<= 2 cm max penetration)
      4. Runs FINAL Contact Solver: smooth approach spacing closure + analytical 2-bone limb IK
         so every non-miss hit's effector-to-target surface distance <= 3.0 cm at contact_frame!
    """
    n_frames = len(timeline)
    facing = {"A": -90.0, "B": 90.0}
    beat_by_id = {sb["beat_id"]: sb for sb in script_beats}
    rbeat_by_id = {rb["beat_id"]: rb for rb in resolved_beats}

    # Tag every frame with its active beat & spacing_state
    frame_state = ["neutral"] * n_frames
    frame_ki_range = [False] * n_frames
    for sb, rb in zip(script_beats, resolved_beats):
        gs, ge = rb["global_frames"]
        fam = infer_move_family(sb)
        st = reach_ab["families"].get(fam, {}).get("spacing_state", "punch")
        if sb.get("spacing_state"):
            st = sb["spacing_state"]
        for fi in range(max(0, gs), min(n_frames, ge + 1)):
            frame_state[fi] = st
            if st == "ki_range":
                frame_ki_range[fi] = True

    # 1. Ki-range leap-back spacing (3.0 - 6.0 m) + alternating L/R single-hand push poses ("pew pew pew")
    for sb, rb in zip(script_beats, resolved_beats):
        gs, ge = rb["global_frames"]
        if sb.get("spacing_state") == "ki_range" or sb.get("ki_barrage"):
            target_sep_cm = float(sb.get("ki_sep_cm", 380.0))
            target_sep_H = target_sep_cm / H_cm
            ramp = min(10, max(4, (ge - gs) // 4))
            for fi in range(max(0, gs), min(n_frames, ge + 1)):
                u_in = min(1.0, (fi - gs + 1) / float(ramp))
                u_out = min(1.0, (ge - fi + 1) / float(ramp)) if sb.get("ki_close_out", False) else 1.0
                w = smooth(min(u_in, u_out))
                xa = float(timeline[fi]["A"]["pelvis_H"][0])
                xb = float(timeline[fi]["B"]["pelvis_H"][0])
                mx = 0.5 * (xa + xb)
                cur_sep = max(0.30, xb - xa)
                new_sep = (1.0 - w) * cur_sep + w * target_sep_H
                timeline[fi]["A"]["pelvis_H"][0] = mx - 0.5 * new_sep
                timeline[fi]["B"]["pelvis_H"][0] = mx + 0.5 * new_sep
                # Grounded slight bounce during leap-back entry
                if fi - gs < ramp:
                    arc = math.sin(math.pi * (fi - gs) / float(max(1, ramp))) * (22.0 / H_cm)
                    timeline[fi]["A"]["pelvis_H"][2] += arc
                    timeline[fi]["B"]["pelvis_H"][2] += arc

            # Alternating L/R single-hand forward push poses for each barrage shot
            kb = sb.get("ki_barrage")
            if kb:
                for sh in kb.get("shots", []):
                    slot = sh.get("shooter", "A")
                    hand = sh.get("hand", "hand_r")
                    sf = int(np.clip(gs + int(sh.get("frame_offset", 0)), 1, n_frames - 2))
                    fwd = np.array([1.0, 0.0, 0.0]) if slot == "A" else np.array([-1.0, 0.0, 0.0])
                    side = "l" if hand == "hand_l" else "r"
                    other_side = "r" if side == "l" else "l"
                    for fi in range(max(gs, sf - 3), min(ge + 1, sf + 5)):
                        w = 1.0 - abs(fi - sf) / 4.5
                        w = smooth(float(np.clip(w, 0.0, 1.0)))
                        d = timeline[fi][slot]["dirs"]
                        # Firing arm pushes straight forward toward opponent
                        push_dir = fwd + np.array([0.0, 0.08 if side == "l" else -0.08, 0.04])
                        push_dir = push_dir / np.linalg.norm(push_dir)
                        d[f"upperarm_{side}"] = v_slerp(d.get(f"upperarm_{side}", push_dir), push_dir, w)
                        d[f"lowerarm_{side}"] = v_slerp(d.get(f"lowerarm_{side}", push_dir), push_dir, w)
                        # Off-hand recoils back to hip/guard
                        recoil = -0.35 * fwd + np.array([0.0, 0.35 if other_side == "l" else -0.35, -0.55])
                        recoil = recoil / np.linalg.norm(recoil)
                        d[f"upperarm_{other_side}"] = v_slerp(d.get(f"upperarm_{other_side}", recoil), recoil, 0.7 * w)

    # 2. Approach spacing closure into reach envelopes (for Threat Gate + reachable contacts)
    for cw in contact_frames:
        if cw.get("kind") in ("miss", "dodge"):
            continue
        sb = beat_by_id.get(cw["beat_id"], {})
        rb = rbeat_by_id.get(cw["beat_id"], {})
        fam = infer_move_family(sb, cw)
        cw["move_family"] = fam
        rt = reach_ab if cw["attacker_slot"] == "A" else reach_ba
        env = rt["families"].get(fam, rt["families"]["jab_cross"])
        cw["spacing_state"] = env["spacing_state"]
        cw["reach_envelope_cm"] = {"min": env["min_cm"], "ideal": env["ideal_cm"], "max": env["max_cm"]}
        if env["spacing_state"] == "ki_range":
            continue

        cf = int(cw["global_frame"])
        gs = int(rb.get("global_frames", [max(0, cf - 12), cf])[0])
        ge = int(rb.get("global_frames", [cf, min(n_frames - 1, cf + 12)])[1])
        xa = float(timeline[cf]["A"]["pelvis_H"][0]) * H_cm
        xb = float(timeline[cf]["B"]["pelvis_H"][0]) * H_cm
        cur_sep = xb - xa
        desired_sep = float(np.clip(cur_sep, env["min_cm"], env["ideal_cm"]))
        if abs(desired_sep - cur_sep) > 1.0:
            delta_H = (desired_sep - cur_sep) / H_cm
            # Spread smoothly across approach [max(0, gs)..cf] and decay after cf so feet step naturally
            f0 = max(0, min(gs, cf - 12))
            f1 = min(n_frames - 1, max(ge, cf + 8))
            f_reach = max(f0 + 1, cf - 5)
            for fi in range(f0, f1 + 1):
                if fi <= f_reach:
                    w = smooth((fi - f0 + 1) / float(max(1, f_reach - f0 + 1)))
                elif fi <= cf:
                    w = 1.0
                else:
                    w = smooth(1.0 - (fi - cf) / float(max(1, f1 - cf + 1)))
                if not frame_ki_range[fi]:
                    timeline[fi]["A"]["pelvis_H"][0] -= 0.5 * delta_H * w
                    timeline[fi]["B"]["pelvis_H"][0] += 0.5 * delta_H * w

    # Helper to solve FK for both slots on a single frame
    def solve_pair(fi):
        out = {}
        for slot in ("A", "B"):
            pel_cm = timeline[fi][slot]["pelvis_H"] * H_cm
            out[slot] = solvers[slot].solve_frame(pel_cm, timeline[fi][slot]["dirs"], facing[slot])
        return out

    # Build per-frame allowed contact map for collision exemption
    contact_exempt = [None] * n_frames
    for cw in contact_frames:
        if cw.get("kind") in ("miss", "dodge"):
            continue
        cf = int(cw["global_frame"])
        a_caps, b_caps = allowed_contact_capsules(cw.get("effector"), cw.get("target_region"))
        for fi in range(max(0, cf - 2), min(n_frames, cf + 3)):
            contact_exempt[fi] = (cw["attacker_slot"], a_caps, b_caps)

    # 3. Per-Frame 15-Capsule Body Collision Resolver (iterated up to 4 passes per frame)
    TRUNK_LEGS = {"head", "torso", "pelvis", "thigh_l", "thigh_r", "calf_l", "calf_r"}
    for fi in range(n_frames):
        is_clinch = (frame_state[fi] == "clinch")
        clinch_allow = 3.2 if is_clinch else 0.0
        exempt = contact_exempt[fi]

        for _it in range(4):
            sp = solve_pair(fi)
            caps_a = build_body_capsules(sp["A"][2], profiles["A"])
            caps_b = build_body_capsules(sp["B"][2], profiles["B"])
            max_trunk_pen = 0.0
            limb_fixes = []

            for na, pa0, pa1, ra in caps_a:
                for nb, pb0, pb1, rb in caps_b:
                    # Skip declared contact limb vs target region within [cf-2..cf+2]
                    if exempt is not None:
                        att, ac, bc = exempt
                        if (att == "A" and na in ac and nb in bc) or (att == "B" and nb in ac and na in bc):
                            continue
                    d, cp, cq = dist_seg_seg(pa0, pa1, pb0, pb1)
                    pen = (ra + rb) - d
                    if is_clinch and (na not in TRUNK_LEGS or nb not in TRUNK_LEGS):
                        pen -= clinch_allow
                    if pen > 0.4:
                        if na in TRUNK_LEGS and nb in TRUNK_LEGS:
                            if pen > max_trunk_pen:
                                max_trunk_pen = pen
                        else:
                            limb_fixes.append((na, nb, pen, cp, cq))

            changed = False
            if max_trunk_pen > 0.4:
                push_H = (max_trunk_pen + 0.8) / H_cm
                timeline[fi]["A"]["pelvis_H"][0] -= 0.5 * push_H
                timeline[fi]["B"]["pelvis_H"][0] += 0.5 * push_H
                changed = True

            # Deflect non-contact overlapping arm/foot capsules outward cleanly
            if limb_fixes:
                max_limb_pen = max(x[2] for x in limb_fixes)
                # If forearm/hand/foot still deeply overlaps trunk/limb outside contact, add gentle pelvis clearance + limb tuck
                if max_limb_pen > 1.2:
                    push_H = (min(max_limb_pen, 14.0) + 0.5) / H_cm
                    timeline[fi]["A"]["pelvis_H"][0] -= 0.5 * push_H
                    timeline[fi]["B"]["pelvis_H"][0] += 0.5 * push_H
                    changed = True
                for na, nb, pen, cp, cq in limb_fixes:
                    for slot, cname, away_sign in (("A", na, -1.0), ("B", nb, 1.0)):
                        if cname in ("lowerarm_l", "lowerarm_r", "hand_l", "hand_r", "upperarm_l", "upperarm_r"):
                            side = "l" if cname.endswith("_l") else "r"
                            bn = f"lowerarm_{side}" if ("lowerarm" in cname or "hand" in cname) else f"upperarm_{side}"
                            cur_d = timeline[fi][slot]["dirs"].get(bn)
                            if cur_d is not None:
                                away = np.array([away_sign * 0.65, 0.35 if side == "l" else -0.35, -0.35])
                                away = away / np.linalg.norm(away)
                                timeline[fi][slot]["dirs"][bn] = v_slerp(cur_d, away, min(0.55, pen / 18.0))
                                changed = True
            if not changed:
                break

    # 4. FINAL CONTACT SOLVER (runs AFTER all layers & collision):
    #    Smooth approach spacing nudge + exact analytical 2-bone limb IK so surface dist <= 3.0 cm!
    for cw in contact_frames:
        if cw.get("kind") in ("miss", "dodge") or cw.get("spacing_state") == "ki_range":
            continue
        cf = int(cw["global_frame"])
        att = cw["attacker_slot"]
        dfn = cw["defender_slot"]
        tgt_bone, tgt_r = target_capsule_bone_and_radius(cw.get("target_region"), profiles[dfn])
        sp_cf = solve_pair(cf)
        w_att = sp_cf[att][2]
        w_def = sp_cf[dfn][2]

        b_root, b_mid, b_end, ik_mode = resolve_ik_chain_names(cw.get("effector"), w_att, w_def, tgt_bone)
        eff_key = "foot" if "foot" in b_end else ("calf" if ik_mode == "mid" and "calf" in b_mid else ("lowerarm" if ik_mode == "mid" else "hand"))
        eff_r = profiles[att]["capsule_radii_cm"][eff_key]

        L1 = float(np.linalg.norm(solvers[att].rest_cs_pos[b_mid] - solvers[att].rest_cs_pos[b_root]))
        L2 = float(np.linalg.norm(solvers[att].rest_cs_pos[b_end] - solvers[att].rest_cs_pos[b_mid]))
        max_limb_reach = (L1 - 0.5) if ik_mode == "mid" else (L1 + L2 - 1.5)

        # Target point sits cleanly on the OUTER surface of the defender's target capsule facing the attacker
        v_to_att = w_att[b_root] - w_def[tgt_bone]
        vn = float(np.linalg.norm(v_to_att))
        u_surf = (v_to_att / vn) if vn > 1e-4 else np.array([-1.0 if att == "A" else 1.0, 0.0, 0.0])
        surf_target = w_def[tgt_bone] + u_surf * (tgt_r + eff_r)

        # If target surface is beyond limb reach at cf, close spacing smoothly over [cf-8..cf]
        req_dist = float(np.linalg.norm(surf_target - w_att[b_root]))
        if req_dist > max_limb_reach:
            need_cm = (req_dist - max_limb_reach) + 3.0
            need_H = need_cm / H_cm
            f0 = max(0, cf - 8)
            f1 = min(n_frames - 1, cf + 6)
            for fi in range(f0, f1 + 1):
                if frame_ki_range[fi]:
                    continue
                w = smooth((fi - f0 + 1) / float(max(1, cf - f0 + 1))) if fi <= cf else smooth(1.0 - (fi - cf) / float(max(1, f1 - cf + 1)))
                # Ensure closing never violates trunk minimum clearance
                cur_sep_cm = (float(timeline[fi]["B"]["pelvis_H"][0]) - float(timeline[fi]["A"]["pelvis_H"][0])) * H_cm
                min_safe_cm = profiles["A"]["capsule_radii_cm"]["pelvis"] + profiles["B"]["capsule_radii_cm"]["pelvis"] + 8.0
                actual_shift_cm = min(need_cm * w, max(0.0, cur_sep_cm - min_safe_cm))
                sh_H = actual_shift_cm / H_cm
                timeline[fi]["A"]["pelvis_H"][0] += 0.5 * sh_H
                timeline[fi]["B"]["pelvis_H"][0] -= 0.5 * sh_H

        # Ensure strike initiation (cf - 4) is strictly inside max_reach_cm (Threat Gate)
        env_r = cw.get("reach_envelope_cm", {"max": 120.0})
        max_r_cm = float(env_r["max"])
        f_beg = max(0, cf - 4)
        pa_b = timeline[f_beg]["A"]["pelvis_H"][:2] * H_cm; pb_b = timeline[f_beg]["B"]["pelvis_H"][:2] * H_cm; sep_beg = float(np.linalg.norm(pb_b - pa_b))
        if sep_beg > max_r_cm - 1.5 and not frame_ki_range[f_beg]:
            close_cm = (sep_beg - (max_r_cm - 2.5))
            f_c0 = max(0, f_beg - 6)
            for fi_c in range(f_c0, min(n_frames, cf + 1)):
                if frame_ki_range[fi_c]:
                    continue
                wc = smooth((fi_c - f_c0 + 1) / float(max(1, f_beg - f_c0 + 1))) if fi_c <= f_beg else 1.0
                sh_c = (close_cm * wc) / H_cm
                timeline[fi_c]["A"]["pelvis_H"][0] += 0.5 * sh_c
                timeline[fi_c]["B"]["pelvis_H"][0] -= 0.5 * sh_c

        # If still slightly out of limb reach (e.g. short upperarm for elbow or wide spin), close spacing on [cf-8..cf]
        for _rc in range(2):
            sp_chk = solve_pair(cf)
            wa_c, wd_c = sp_chk[att][2], sp_chk[dfn][2]
            v_tc = wa_c[b_root] - wd_c[tgt_bone]
            u_sc = v_tc / max(float(np.linalg.norm(v_tc)), 1e-4)
            stgt_c = wd_c[tgt_bone] + u_sc * (tgt_r + eff_r)
            req_c = float(np.linalg.norm(stgt_c - wa_c[b_root]))
            if ik_mode == "mid":
                err_c = req_c - L1
                if abs(err_c) <= 1.5:
                    break
                need_c = err_c
            else:
                if req_c <= max_limb_reach - 0.5:
                    break
                need_c = (req_c - (max_limb_reach - 1.5))
            f0, f1 = max(0, cf - 8), min(n_frames - 1, cf + 5)
            for fi in range(f0, f1 + 1):
                if frame_ki_range[fi]:
                    continue
                w = smooth((fi - f0 + 1) / float(max(1, cf - f0 + 1))) if fi <= cf else smooth(1.0 - (fi - cf) / float(max(1, f1 - cf + 1)))
                sh_H = (need_c * w) / H_cm
                timeline[fi]["A"]["pelvis_H"][0] += 0.5 * sh_H
                timeline[fi]["B"]["pelvis_H"][0] -= 0.5 * sh_H


        # Apply analytical 2-bone IK over [cf-3 .. cf+2], peaking at w=1.0 on cf
        for fi in range(max(0, cf - 3), min(n_frames, cf + 3)):
            w_ik = 1.0 if fi == cf else smooth(1.0 - abs(fi - cf) / 3.5)
            sp_i = solve_pair(fi)
            wa = sp_i[att][2]
            wd = sp_i[dfn][2]
            v_ta = wa[b_root] - wd[tgt_bone]
            vn_i = float(np.linalg.norm(v_ta))
            u_s = (v_ta / vn_i) if vn_i > 1e-4 else np.array([-1.0 if att == "A" else 1.0, 0.0, 0.0])
            stgt = wd[tgt_bone] + u_s * (tgt_r + eff_r)

            if ik_mode == "mid":
                # 1-bone aim (elbow / knee): point upper segment directly at target surface
                d1 = stgt - wa[b_root]
                d1 = d1 / max(float(np.linalg.norm(d1)), 1e-6)
                timeline[fi][att]["dirs"][b_root] = v_slerp(timeline[fi][att]["dirs"].get(b_root, d1), d1, w_ik)
            else:
                d1, d2 = solve_two_bone_ik_dirs(wa[b_root], wa[b_mid], wa[b_end], stgt, L1, L2)
                timeline[fi][att]["dirs"][b_root] = v_slerp(timeline[fi][att]["dirs"].get(b_root, d1), d1, w_ik)
                timeline[fi][att]["dirs"][b_mid] = v_slerp(timeline[fi][att]["dirs"].get(b_mid, d2), d2, w_ik)

        # 2-frame anime hit-stop hold on striking limb + attacker pelvis at [cf+1, cf+2] for crisp impact weight
        for dt_h, w_h in ((1, 0.90), (2, 0.55)):
            if cf + dt_h < n_frames:
                timeline[cf + dt_h][att]["pelvis_H"] = (1.0 - w_h * 0.65) * timeline[cf + dt_h][att]["pelvis_H"] + (w_h * 0.65) * timeline[cf][att]["pelvis_H"]
                for bn_h in (b_root, b_mid):
                    if bn_h in timeline[cf][att]["dirs"] and bn_h in timeline[cf + dt_h][att]["dirs"]:
                        timeline[cf + dt_h][att]["dirs"][bn_h] = v_slerp(timeline[cf + dt_h][att]["dirs"][bn_h], timeline[cf][att]["dirs"][bn_h], w_h)

        # Store resolved IK metadata on contact
        cw["ik_chain"] = [b_root, b_mid, b_end]
        cw["ik_mode"] = ik_mode
        cw["target_bone"] = tgt_bone
        cw["surface_sum_cm"] = round(tgt_r + eff_r, 2)

    # 5. Post-IK final non-contact capsule polish (guarantees max_penetration_cm <= 2.0 cm across ALL frames)
    for fi in range(n_frames):
        is_clinch = (frame_state[fi] == "clinch")
        clinch_allow = 3.5 if is_clinch else 0.0
        exempt = contact_exempt[fi]
        is_cf = any(int(cw["global_frame"]) == fi and cw.get("kind") not in ("miss", "dodge") for cw in contact_frames)
        for _it in range(12):
            sp = solve_pair(fi)
            caps_a = build_body_capsules(sp["A"][2], profiles["A"])
            caps_b = build_body_capsules(sp["B"][2], profiles["B"])
            worst_pen = 0.0
            worst_trunk = 0.0
            offending_limbs = []
            for na, pa0, pa1, ra in caps_a:
                for nb, pb0, pb1, rb in caps_b:
                    if exempt is not None:
                        att, ac, bc = exempt
                        if (att == "A" and na in ac and nb in bc) or (att == "B" and nb in ac and na in bc):
                            continue
                    d, cp, cq = dist_seg_seg(pa0, pa1, pb0, pb1)
                    pen = (ra + rb) - d
                    if is_clinch and (na not in TRUNK_LEGS or nb not in TRUNK_LEGS):
                        pen -= clinch_allow
                    if pen > 1.2:
                        if pen > worst_pen:
                            worst_pen = pen
                        if na in TRUNK_LEGS and nb in TRUNK_LEGS:
                            if pen > worst_trunk:
                                worst_trunk = pen
                        else:
                            offending_limbs.append((na, nb, pen))
            if worst_pen <= 1.2:
                break
            # Deflect non-contact limbs outward first; only nudge pelvis if not on an exact contact peak frame
            for na, nb, pen in offending_limbs:
                for slot, cname, away_sign in (("A", na, -1.0), ("B", nb, 1.0)):
                    if exempt is not None and exempt[0] == slot and cname in exempt[1]:
                        continue
                    side = "l" if cname.endswith("_l") else ("r" if cname.endswith("_r") else "")
                    if not side:
                        continue
                    if cname.startswith(("hand", "lowerarm", "upperarm")):
                        for bn in (f"clavicle_{side}", f"upperarm_{side}", f"lowerarm_{side}"):
                            cur_d = timeline[fi][slot]["dirs"].get(bn)
                            if cur_d is not None:
                                away = np.array([away_sign * 0.92, 0.30 if side == "l" else -0.30, -0.25])
                                away = away / np.linalg.norm(away)
                                timeline[fi][slot]["dirs"][bn] = v_slerp(cur_d, away, min(0.95, 0.55 + pen / 10.0))
                    elif cname.startswith(("foot", "calf", "thigh")):
                        for bn in (f"thigh_{side}", f"calf_{side}"):
                            cur_d = timeline[fi][slot]["dirs"].get(bn)
                            if cur_d is not None:
                                away = np.array([away_sign * 0.45, 0.15 if side == "l" else -0.15, -0.88])
                                away = away / np.linalg.norm(away)
                                timeline[fi][slot]["dirs"][bn] = v_slerp(cur_d, away, min(0.75, 0.25 + pen / 16.0))
            if (worst_trunk > 1.2 or (_it >= 3 and worst_pen > 1.5)) and not is_cf:
                # If defender is floored (pelvis_z < 55cm) and a shin/foot crosses under attacker, clear horizontally
                extra = 12.0 if (timeline[fi]["B"]["pelvis_H"][2] * H_cm < 55.0 and _it >= 5) else 0.6
                push_H = (max(worst_trunk, worst_pen) + extra) / H_cm
                timeline[fi]["A"]["pelvis_H"][0] -= 0.5 * push_H
                timeline[fi]["B"]["pelvis_H"][0] += 0.5 * push_H

    return frame_state, contact_exempt


def evaluate_reach_collision_gates(world_pos_by_slot, profiles, reach_ab, reach_ba, contact_frames, resolved_beats, script_beats, frame_state, contact_exempt):
    """
    Evaluate all 3 physics gates on the FINAL solved world bone positions:
      1. Contact Gate: every non-miss hit's effector-to-target surface distance <= 3.0 cm at cf
      2. Collision Gate: max inter-fighter capsule penetration <= 2.0 cm outside allowed pairs
      3. Threat Gate: every non-miss, non-ki strike has pelvis distance <= max_reach_cm at strike initiation
    """
    n_frames = len(world_pos_by_slot["A"])
    TRUNK_LEGS = {"head", "torso", "pelvis", "thigh_l", "thigh_r", "calf_l", "calf_r"}

    # 1. Exact Contact Surface Distance Gate (at cf)
    contact_results = []
    contact_ok = True
    for cw in contact_frames:
        cf = int(cw["global_frame"])
        is_miss = cw.get("kind") in ("miss", "dodge")
        is_ki = cw.get("spacing_state") == "ki_range"
        if is_miss or is_ki:
            cw["surface_dist_cm"] = 0.0
            continue
        att, dfn = cw["attacker_slot"], cw["defender_slot"]
        wa = world_pos_by_slot[att][cf]
        wd = world_pos_by_slot[dfn][cf]
        tgt_bone = cw.get("target_bone", "spine_03")
        chain = cw.get("ik_chain", ["upperarm_r", "lowerarm_r", "hand_r"])
        eff_bone = chain[1] if cw.get("ik_mode") == "mid" else chain[2]
        surf_sum = float(cw.get("surface_sum_cm", 16.0))
        jdist = float(np.linalg.norm(wa[eff_bone] - wd[tgt_bone]))
        sdist = round(abs(jdist - surf_sum), 2)
        cw["joint_dist_cm"] = round(jdist, 2)
        cw["surface_dist_cm"] = sdist
        cw["measured_dist_cm"] = sdist
        cw["closest_frame"] = cf
        ok = (sdist <= 3.0)
        if not ok:
            contact_ok = False
        contact_results.append({
            "beat_id": cw["beat_id"], "label": cw["label"], "frame": cf,
            "effector_bone": eff_bone, "target_bone": tgt_bone,
            "joint_dist_cm": round(jdist, 2), "surface_dist_cm": sdist, "passed": ok,
        })

    # 2. Exact 15-Capsule Collision Gate across ALL frames
    max_pen = 0.0
    max_pen_info = None
    pen_frames = 0
    for fi in range(n_frames):
        is_clinch = (frame_state[fi] == "clinch")
        exempt = contact_exempt[fi]
        caps_a = build_body_capsules(world_pos_by_slot["A"][fi], profiles["A"])
        caps_b = build_body_capsules(world_pos_by_slot["B"][fi], profiles["B"])
        frame_max = 0.0
        for na, pa0, pa1, ra in caps_a:
            for nb, pb0, pb1, rb in caps_b:
                if exempt is not None:
                    att, ac, bc = exempt
                    if (att == "A" and na in ac and nb in bc) or (att == "B" and nb in ac and na in bc):
                        continue
                d, _, _ = dist_seg_seg(pa0, pa1, pb0, pb1)
                pen = (ra + rb) - d
                if is_clinch and (na not in TRUNK_LEGS or nb not in TRUNK_LEGS):
                    pen -= 3.5  # tight clinch/hug wrap allowance
                if pen > frame_max:
                    frame_max = pen
                if pen > max_pen:
                    max_pen = pen
                    max_pen_info = {"frame": fi, "cap_a": na, "cap_b": nb, "pen_cm": round(pen, 2), "state": frame_state[fi]}
        if frame_max > 2.0:
            pen_frames += 1
    collision_ok = (max_pen <= 2.0)

    # 3. Threat Gate (attacker within max_reach_cm when strike begins at cf - 4)
    threat_checks = []
    threat_ok = True
    for cw in contact_frames:
        if cw.get("kind") in ("miss", "dodge") or cw.get("spacing_state") == "ki_range":
            continue
        cf = int(cw["global_frame"])
        f_begin = max(0, cf - 4)
        pa = world_pos_by_slot["A"][f_begin]["pelvis"]
        pb = world_pos_by_slot["B"][f_begin]["pelvis"]
        sep = float(np.linalg.norm(pb[:2] - pa[:2]))
        env = cw.get("reach_envelope_cm", {"max": 120.0})
        max_r = float(env["max"])
        ok = (sep <= max_r + 1.0)
        if not ok:
            threat_ok = False
        threat_checks.append({
            "beat_id": cw["beat_id"], "frame": f_begin, "sep_cm": round(sep, 1),
            "max_reach_cm": round(max_r, 1), "passed": ok,
        })

    return {
        "contact_gate": {"max_allowed_cm": 3.0, "passed": contact_ok, "contacts": contact_results},
        "collision_gate": {
            "max_allowed_cm": 2.0, "max_penetration_cm": round(max_pen, 2),
            "violation_frames": pen_frames, "worst": max_pen_info, "passed": collision_ok,
        },
        "threat_gate": {"passed": threat_ok, "checks": threat_checks},
        "passed": bool(contact_ok and collision_ok and threat_ok),
    }


def main():
    t0 = time.time()
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True, help="Path to scene_script.json")
    ap.add_argument("--out-compiled", required=True, help="Output scene_compiled.json")
    ap.add_argument("--out-chain", required=True, help="Output resolved_chain.json")
    ap.add_argument("--lib", default=DEFAULT_LIB)
    ap.add_argument("--rt1-frames", default=DEFAULT_RT1_FRAMES)
    ap.add_argument("--skel-info", default=DEFAULT_SKEL_INFO)
    ap.add_argument("--no-both-active", action="store_true", help="Disable both_active library fill & continuous layer (diagnostic only)")
    ap.add_argument("--no-both-active-gate", action="store_true", help="Report activity metrics without failing compile on gate violation")
    ap.add_argument("--fight-feel-gate", action="store_true", help="Fail compile if golden-calibrated fight-feel QA checks fail")
    ap.add_argument("--reach-collision-gate", action="store_true", help="Fail with non-zero exit if reach/contact(<=3cm)/collision(<=2cm)/threat gates fail")
    ap.add_argument("--profile-out", default="", help="Optional path to write character anthropometry profiles & reach tables JSON")
    args = ap.parse_args()

    script = json.load(open(args.script, encoding="utf-8"))
    skel_info_all = json.load(open(args.skel_info, encoding="utf-8"))
    fps = int(script.get("fps", 30))
    H_cm = float(script.get("H_cm", 172.0))
    cast = script["cast"]

    solvers = {}
    profiles = {}
    for c in cast:
        body = c.get("body", "quinn").lower()
        if body not in skel_info_all:
            body = "quinn"
        hm = float(c.get("height_m", 1.777))
        solvers[c["slot"]] = UESkeletonSolver(skel_info_all[body], height_m=hm)
        profiles[c["slot"]] = compute_character_profile(skel_info_all[body], height_m=hm, name=c.get("id", c["slot"]))
    reach_ab = compute_reach_table(profiles["A"], profiles["B"])
    reach_ba = compute_reach_table(profiles["B"], profiles["A"])

    # Load all library moves referenced by beats
    loaded_moves = {}
    for b in script["beats"]:
        mid = b["move_id"]
        if mid not in loaded_moves:
            loaded_moves[mid] = load_library_move(args.lib, mid)
        if b.get("defender") and b["defender"].get("move_id"):
            did=b["defender"]["move_id"]
            if did not in loaded_moves:
                loaded_moves[did]=load_library_move(args.lib,did)
        gid=(b.get("defender") or {}).get("pre_guard_move_id")
        if gid and gid not in loaded_moves:
            loaded_moves[gid]=load_library_move(args.lib,gid)

    # Compile beats with chaining checks, resampling, alignment, and 4-frame slerp crossfades
    timeline = []  # list of {"A": {pelvis_H, dirs}, "B": {pelvis_H, dirs}}
    resolved_beats = []
    contact_frames = []
    ba_lib = None if args.no_both_active else BothActiveLibrary(args.lib)
    prev_move = None
    prev_def_move = None

    for bi, b in enumerate(script["beats"]):
        mid = b["move_id"]
        m = loaded_moves[mid]
        chain_ok, chain_reasons = (True, []) if prev_move is None else can_chain(prev_move, m)
        prev_move = m

        solo_meta=None
        if b.get("defender"):
            seg,solo_meta=build_solo_segment(b,m,args,loaded_moves,timeline,solvers,H_cm,ba_lib=ba_lib,prev_def_move=prev_def_move)
            prev_def_move=loaded_moves.get(((solo_meta or {}).get('both_active_fill') or {}).get('reaction_move_id') or b['defender'].get('move_id'))
            src_s=int(b.get("src_start",0))
            src_e=int(b.get("src_end",len(m["bones_per_frame"])-1))
            tgt_n=int(b["target_frames"])
        else:
            raw = extract_move_frames(m, args.lib, args.rt1_frames)
            if script.get("preserve_body_twist",False):
                add_capture_orientation(raw)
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
                if abs(prev_mid[0]) > 0.85:
                    shift_x *= 0.5
                for fr in seg:
                    for slot in ["A", "B"]:
                        fr[slot]["pelvis_H"] = fr[slot]["pelvis_H"] + np.array([shift_x, 0.0, 0.0])

        blend = int(b.get("blend_frames", 4)) if timeline else 0
        if not args.no_both_active and timeline and blend > 0:
            last_cf = contact_frames[-1]["global_frame"] if contact_frames else 0
            cur_att = "B" if b.get("swap_roles", False) else "A"
            prev_att = contact_frames[-1]["attacker_slot"] if contact_frames else None
            is_combo = (prev_att == cur_att) and bool(b.get("combo_flurry", False))
            cap = 14 if is_combo else 8
            max_cancel = max(blend, min(cap, max(0, len(timeline) - 2 - last_cf), len(seg) // 2 if is_combo else len(seg) // 4))
            blend = max(blend, max_cancel)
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
        if not cw_list and solo_meta and b.get("contact_label"):
            cw_list=[{"peak_frame":b.get("contact_src_frame",src_s),"attacker_slot":"A","defender_slot":"B","effector":"hand","target_region":"body","kind":"hit"}]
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
            if solo_meta:
                cw_meta["effector"]=solo_meta["effector"]
                cw_meta["target_region"]=solo_meta["target_region"]
                cw_meta["alignment"]=solo_meta["alignment"]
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
            "cancel_overlap_frames": blend,
            "both_active_fill": (solo_meta or {}).get("both_active_fill"),
        })

        if b.get("defender"):
            resolved_beats[-1]["defender"]=b["defender"]
        if b.get("swap_note"):
            resolved_beats[-1]["swap_note"]=b["swap_note"]

    if not args.no_both_active:
        apply_continuous_motion_layer(timeline, fps, H_cm, contact_frames)
        apply_orbit_and_hitstop(timeline, fps, H_cm, contact_frames)

    # Smoothly compress excess pair-midpoint excursion with tanh into camera-visible arena [-1.05 H, +1.05 H]
    for fr in timeline:
        mx = 0.5 * (float(fr["A"]["pelvis_H"][0]) + float(fr["B"]["pelvis_H"][0]))
        target_mx = 1.18 * math.tanh(mx / 1.18)
        corr = target_mx - mx
        fr["A"]["pelvis_H"][0] += corr
        fr["B"]["pelvis_H"][0] += corr

    # Anti-passthrough guard: keep Dark (A) strictly left of Shadow (B) by >= 0.24 H (~41 cm)
    for fr in timeline:
        xa = float(fr["A"]["pelvis_H"][0])
        xb = float(fr["B"]["pelvis_H"][0])
        if xb - xa < 0.24:
            mid_x = 0.5 * (xa + xb)
            fr["A"]["pelvis_H"][0] = mid_x - 0.125
            fr["B"]["pelvis_H"][0] = mid_x + 0.125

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

    # FINAL REACH, COLLISION & CONTACT IK PASS (runs AFTER all motion/orbit/hitstop/tanh/smoothing layers)
    frame_state, contact_exempt = run_final_reach_collision_contact_pass(
        timeline, solvers, profiles, reach_ab, reach_ba,
        contact_frames, resolved_beats, script["beats"], fps, H_cm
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
        if e == "l_foot": return ["foot_l", "ball_l"]
        if e == "r_foot": return ["foot_r", "ball_r"]
        if "knee" in e: return ["calf_r", "calf_l"]
        if "l_fist" in e: return ["hand_l", "lowerarm_l"]
        if "r_fist" in e: return ["hand_r", "lowerarm_r"]
        if "forearm" in e: return ["hand_l", "hand_r", "lowerarm_l", "lowerarm_r"]
        return ["hand_l", "hand_r"]

    def target_bones(tgt):
        t = (tgt or "").lower()
        if "head" in t or "nose" in t or "face" in t or "neck" in t:
            return ["head", "neck_02", "spine_05"]
        if t == "abdomen": return ["spine_01","spine_02","pelvis"]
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

    activity_qa = measure_activity_qa(world_pos_by_slot, fps)
    fight_feel_qa = measure_fight_feel_qa(world_pos_by_slot, contact_frames, resolved_beats, fps, H_cm)
    reach_collision_qa = evaluate_reach_collision_gates(
        world_pos_by_slot, profiles, reach_ab, reach_ba,
        contact_frames, resolved_beats, script["beats"], frame_state, contact_exempt
    )
    ki_physics = simulate_ki_projectiles(script["beats"], resolved_beats, world_pos_by_slot, profiles, fps)
    elapsed_s = round(time.time() - t0, 3)

    compiled = {
        "schema_version": "grok_engine_compiled_v1.1",
        "scene_id": script["scene_id"],
        "fps": fps,
        "n_frames": n_frames,
        "duration_s": round(n_frames / float(fps), 3),
        "H_cm": H_cm,
        "cast": cast,
        "character_profiles": profiles,
        "reach_table": {"A_to_B": reach_ab, "B_to_A": reach_ba},
        "beats": resolved_beats,
        "contact_frames": contact_frames,
        "ki_physics": ki_physics,
        "qa": {"activity": activity_qa, "fight_feel": fight_feel_qa, "reach_collision": reach_collision_qa},
        "actors": actors_compiled,
    }
    if args.profile_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.profile_out)), exist_ok=True)
        with open(args.profile_out, "w", encoding="utf-8") as pfh:
            json.dump({"character_profiles": profiles, "reach_table": {"A_to_B": reach_ab, "B_to_A": reach_ba}}, pfh, indent=2)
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
            "activity": activity_qa,
            "fight_feel": fight_feel_qa,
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
    af = activity_qa["fighters"]
    print(f"Activity: both_active={activity_qa['both_active_pct']:.2f}% (gate>={GOLDEN_BOTH_ACTIVE_MIN_PCT:.2f}%), A={af['A']['active_pct']:.2f}% (idle_max={af['A']['longest_idle_f']}f), B={af['B']['active_pct']:.2f}% (idle_max={af['B']['longest_idle_f']}f)")
    ff = fight_feel_qa
    print(f"FightFeel: dist_range={ff['dist_range_H']:.2f}H, mid_travel={ff['mid_travel_H_per_s']:.2f}H/s, follow={ff['median_attacker_follow_cm']:.1f}cm, decel={ff['median_decel_ratio']:.2f}, rx_uniq={ff['rx_unique_ratio']:.2f}, handoffs={ff['attacker_handoffs']}, flurries={ff['flurry_count']} | passed={ff['passed']}")
    if args.fight_feel_gate and not ff["passed"]:
        failed = [k for k, v in ff["checks"].items() if not v]
        raise SystemExit(f"FIGHT_FEEL QA GATE FAILED: {failed}")
    rc = reach_collision_qa
    print(f"ReachCollision: contact_ok={rc['contact_gate']['passed']} (max<=3cm), collision_max_pen={rc['collision_gate']['max_penetration_cm']}cm (max<=2cm, viol_f={rc['collision_gate']['violation_frames']}), threat_ok={rc['threat_gate']['passed']} | ki_projs={len(ki_physics['projectiles'])}, clashes={len(ki_physics['clashes'])}, hits={len(ki_physics['hits'])} | passed={rc['passed']}")
    if args.reach_collision_gate and not rc["passed"]:
        raise SystemExit(f"REACH_COLLISION QA GATE FAILED: contact={rc['contact_gate']['passed']}, collision={rc['collision_gate']['max_penetration_cm']}cm, threat={rc['threat_gate']['passed']}")
    if not args.no_both_active_gate and not activity_qa["passed"]:
        raise SystemExit(
            f"BOTH_ACTIVE QA GATE FAILED: both_active={activity_qa['both_active_pct']:.2f}% (min {GOLDEN_BOTH_ACTIVE_MIN_PCT:.2f}%), "
            f"max_idle_streak={activity_qa['max_idle_streak_f']}f (max {MAX_IDLE_STREAK_FRAMES}f)"
        )

if __name__ == "__main__":
    main()
