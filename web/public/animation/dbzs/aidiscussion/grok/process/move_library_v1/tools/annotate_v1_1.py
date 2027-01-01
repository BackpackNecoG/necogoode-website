#!/usr/bin/env python3
"""Strip licence fields, add neutral source, and add move_clip_v1.1 scene-authoring fields to every clip in the library."""
import json, gzip, glob, os, math, re, sys, collections
LIB = sys.argv[1] if len(sys.argv) > 1 else "/workspace/ga64/lib"
SRC = "/workspace/ga64/src"
M = f"{LIB}/moves"

def load(p):
    return json.load(gzip.open(p, "rt", encoding="utf-8")) if p.endswith(".gz") else json.load(open(p, encoding="utf-8"))
def dump(d, p):
    data = json.dumps(d, separators=(",", ":")).encode()
    if p.endswith(".gz"):
        with gzip.GzipFile(p, "wb", compresslevel=9, mtime=0) as f: f.write(data)
    else:
        open(p, "wb").write(data)

cat = json.load(open(f"{SRC}/library_catalogue.json"))
cat_by_id = {m["id"]: m for m in cat["moves"]}
for reason, lst in cat["rejected_ids"].items():
    for it in lst:
        cat_by_id.setdefault(it[0], {"id": it[0], "move": it[1], "src": it[0].split("_")[0]})

# foot contacts from L4 sources (for lead foot)
contacts_by_id = {}
def l4_contacts(path):
    try:
        d = json.load(open(path))
        return d.get("contacts") or {}
    except Exception:
        return {}

LIC_RE = re.compile(r"licen[cs]e|commercial|private[_ ]only", re.I)

def strip_licence(d):
    d["tags"] = [t for t in d.get("tags", []) if t not in ("commercial_ok", "private_only")]
    if isinstance(d.get("lookup_phrase"), str):
        d["lookup_phrase"] = re.sub(r"\s*\[[^\]]*commercial[-_ ]ok\]", lambda m: " [" + m.group(0).split("[")[1].split()[0] + "]", d["lookup_phrase"])
        d["lookup_phrase"] = d["lookup_phrase"].replace(" commercial-ok", "")
    if isinstance(d.get("migration_notes"), str):
        d["migration_notes"] = d["migration_notes"].replace("commercial_ok ", "").replace("commercial-ok ", "")
    d.get("provenance", {}).pop("source_license", None)

def dataset_of(d):
    mid = d["move_id"]
    if mid.startswith("move.mocap."):
        cid = mid[len("move.mocap."):]
        return (cat_by_id.get(cid) or {}).get("src") or cid.split("_")[0]
    return {"choreo": "choreographer", "clinch": "grok_roundtrip_test1", "grok_v51": "grok_library_proposals", "proc": "procedural_moves",
            "reg": "block_registry", "strike": "strike_layers", "template": "interaction_templates"}.get(mid.split(".")[1], "studio")

def root_vel(bpf, slot, at_start, fps):
    n = len(bpf)
    if n < 2: return None
    k = min(3, n - 1)
    idx = list(range(0, k + 1)) if at_start else list(range(n - 1 - k, n))
    pts = []
    for i in idx:
        a = bpf[i]["actors"].get(slot) or {}
        r = a.get("root_pos_m")
        if r is None or any(x is None for x in r): return None
        pts.append((bpf[i]["frame"], r))
    (f0, r0), (f1, r1) = pts[0], pts[-1]
    dt = (f1 - f0) / fps if f1 != f0 else None
    if not dt: return None
    return [round((r1[j] - r0[j]) / dt, 4) for j in range(3)]

def lead_foot(d, stance, posture):
    if posture in ("supine", "prone", "airborne"): return "unknown"
    cid = d["move_id"][len("move.mocap."):] if d["move_id"].startswith("move.mocap.") else None
    c = contacts_by_id.get(cid) if cid else None
    if c:
        lf, rf = c.get("left_foot") or [], c.get("right_foot") or []
        # not a position cue; fall through to stance
    if stance == "orthodox": return "left"
    if stance == "southpaw": return "right"
    if stance == "neutral": return "even"
    return "unknown"

def range_band(x, posture):
    if posture == "clinch": return "clinch"
    if x is None: return "unknown"
    if x < 0.40: return "clinch"
    if x < 0.70: return "close"
    if x < 1.10: return "mid"
    return "long"

def facing_label(yaw):
    a = abs(yaw)
    if a <= 30: return "toward_opponent"
    if a >= 135: return "away"
    return "angled"

def state(d, which):
    rp = d["start_relative_pose"] if which == "entry" else d["end_relative_pose"]
    bpf = d["bones_per_frame"]
    slot = (d.get("attacker_role") or {}).get("actor_slot") or "A"
    if bpf and slot not in bpf[0]["actors"]:
        slot = sorted(bpf[0]["actors"])[0]
    v = root_vel(bpf, slot, which == "entry", float(d["fps"])) if bpf else None
    yaw = float(rp.get("torso_yaw_deg") or 0.0)
    return {
        "posture": rp["posture"], "stance": rp["stance"], "guard": rp["guard_height"],
        "facing_deg": yaw, "facing": facing_label(yaw),
        "range_H": rp.get("opponent_distance_H"), "range": range_band(rp.get("opponent_distance_H"), rp["posture"]),
        "lead_foot": lead_foot(d, rp["stance"], rp["posture"]),
        "root_velocity_H_s": v, "root_speed_H_s": round(math.sqrt(sum(x*x for x in v)), 4) if v else None,
        "pelvis_height_H": rp.get("pelvis_height_H"),
        "derived_from": "relative_pose + root track (lead_foot from stance convention)",
    }

TYPES = ("strike", "kick", "stance", "block", "dodge", "getup", "react", "knockdown", "dash", "energy", "victory", "acrobatic", "weapon")
def text_of(d):
    lp = d.get("lookup_phrase")
    return " ".join([d["move_id"], lp if isinstance(lp, str) else "", " ".join(d.get("tags", []))]).lower().replace("_", " ")

def scene_role(d):
    mid = d["move_id"]; t = text_of(d); tags = set(d.get("tags", []))
    typ = next((x for x in TYPES if x in tags), None)
    if typ in ("react", "knockdown") or re.search(r"\breact|stagger|knock ?down|knockback|flinch|hit reaction|driven back|launch|roll with punch|face reaction|lying face up", t):
        return "reaction"
    if typ == "getup" or re.search(r"get ?up|getup|kipup|dash|locomotion|walk|step|sidestep|shuffle step|land recover|air land|turn back|half turn|push off|recover", t) and not re.search(r"punch|kick", mid.lower()):
        return "transition"
    if d.get("layer_mode") in ("overlay", "additive") and re.search(r"jab|cross|hook|uppercut|punch|strike", mid.lower()):
        return "beat"
    if "dash_in_punch" in mid.lower():
        return "beat"
    if typ in ("stance", "victory") or re.search(r"guard|stance|idle|footwork|circle|taunt|breath|posture|pose hold|crouch|power up|hand signs|feint|bob|weave|hands on knees|one knee|victory", t):
        if re.search(r"punch|kick|knee|sweep|throw", mid.lower()) and typ not in ("stance",): return "beat"
        return "filler"
    if typ == "dodge" or re.search(r"dodge|slip|sway|duck|lean back", t):
        return "filler"
    if typ == "dash":
        return "transition"
    return "beat"

def target_of(d):
    tr = d.get("target_region")
    if isinstance(tr, dict): tr = tr.get("zone") or ""
    tr = str(tr or "").lower()
    t = text_of(d)
    if tr in ("none", ""):
        if re.search(r"punch|kick|knee|strike|hook|uppercut|elbow|sweep", t) and scene_role(d) == "beat":
            pass
        else:
            return "none"
    if any(k in tr for k in ("head", "nose", "face", "jaw", "chin", "temple")): return "head"
    if any(k in tr for k in ("leg", "shin", "knee", "thigh", "foot")): return "legs"
    if any(k in tr for k in ("body", "torso", "chest", "stomach", "rib", "gut")): return "body"
    return "body" if tr not in ("none", "") else "none"

STRIKES = [("uppercut", "uppercut"), ("hook", "hook"), ("jab", "jab"), ("cross", "cross"), ("elbow", "elbow"), ("backfist", "backfist"), ("hammer fist", "hammer_fist"),
           ("palm", "palm_strike"), ("headbutt", "headbutt"), ("knee", "knee"), ("sweep", "sweep"), ("roundhouse", "roundhouse"), ("side kick", "side_kick"), ("axe kick", "axe_kick"),
           ("drop kick", "drop_kick"), ("jump kick", "jump_kick"), ("flying", "flying_kick"), ("spinning back kick", "spinning_back_kick"), ("spinning kick", "spinning_kick"), ("tornado", "tornado_kick"),
           ("low kick", "low_kick"), ("front kick", "front_kick"), ("high kick", "high_kick"), ("kick", "kick"), ("punch", "punch"), ("slap", "slap"), ("backhand", "backhand"),
           ("throw", "throw"), ("grab", "grab"), ("sword", "sword"), ("staff", "staff"), ("shield", "shield"), ("ki blast", "ki_blast"), ("energy", "energy")]
def intent_of(d, role):
    mid = d["move_id"].lower().replace("_", " ").replace(".", " ")
    t = text_of(d); tags = set(d.get("tags", []))
    typ = next((x for x in TYPES if x in tags), None)
    st = next((v for k, v in STRIKES if re.search(r"\b" + k, mid)), None) or next((v for k, v in STRIKES if re.search(r"\b" + k, t)), None)
    if role == "reaction": action = "reaction"
    elif "getup" in t or "get up" in t or "kipup" in t: action = "getup"
    elif typ == "block" or "block" in mid or "parry" in mid: action = "block"
    elif typ == "dodge" or re.search(r"dodge|slip|sway|duck|lean back|weave", mid): action = "dodge"
    elif typ == "weapon" or re.search(r"sword|staff|bat swing", mid): action = "weapon"
    elif typ == "energy" or re.search(r"ki blast|energy|beam", mid): action = "energy"
    elif re.search(r"grab|throw|grapple|headlock|clinch|collar|toss|clash", mid): action = "grapple"
    elif (st in ("knee",) or "knee strike" in mid) and not re.search(r"hands on knees|one knee|on knees", mid): action = "knee"
    elif typ == "kick" or (st and "kick" in st) or st in ("sweep",): action = "kick"
    elif typ == "strike" or st: action = "strike"
    elif typ == "acrobatic": action = "acrobatic"
    elif role == "transition": action = "locomotion"
    elif role == "filler": action = "idle" if re.search(r"stance|guard|idle|taunt|breath", t) else "locomotion"
    else: action = "other"
    if "punch" in mid and st == "punch":
        st = "punch"
    direction = "none"
    if re.search(r"spin|tornado|turn", mid): direction = "spinning"
    elif st == "uppercut" or re.search(r"rising|jump", mid): direction = "rising"
    elif re.search(r"axe|overhead|down|slam", mid): direction = "downward"
    elif st in ("hook", "backfist", "backhand", "slap", "sweep") or "roundhouse" in mid: direction = "horizontal"
    elif re.search(r"side ?step|circle|lateral", mid): direction = "lateral"
    elif re.search(r"back|retreat|driven", mid): direction = "backward"
    elif re.search(r"dash|step forward|lunge|forward", mid): direction = "forward"
    elif st in ("jab", "cross", "punch", "palm_strike", "front_kick", "elbow") or action in ("strike", "kick", "knee"): direction = "straight"
    side = "none"
    if role == "filler" and action in ("strike", "knee", "kick") and not re.search(r"punch|kick|strike|feint", mid): action = "idle"; st = None
    eff = ""
    if d.get("contact_windows"):
        eff = str(d["contact_windows"][0].get("effector") or "")
    eff_all = eff + " " + " ".join(tags)
    if "lead" in mid: side = "lead"
    elif "rear" in mid: side = "rear"
    elif re.search(r"\bl fist|\bl foot|\bl knee|\bl elbow|left", eff_all): side = "left"
    elif re.search(r"\br fist|\br foot|\br knee|\br elbow|right", eff_all): side = "right"
    tgt = target_of(d) if action in ("strike", "kick", "knee", "weapon", "energy", "grapple", "block") else "none"
    kws = sorted({w for w in re.split(r"[^a-z0-9]+", mid) if w and w not in ("move", "mocap", "v1", "s1", "s2", "s3") and not w.isdigit()})
    return {"action": action, "target": tgt, "strike_type": st if action in ("strike", "kick", "knee", "weapon", "energy", "grapple") else None,
            "direction": direction, "side": side, "keywords": kws[:12]}

def contact_of(d):
    cws = d.get("contact_windows") or []
    if not cws: return None
    w = cws[0]
    eff = w.get("effector")
    if isinstance(eff, str) and eff.startswith("{"):
        mm = re.search(r"'bone': '([^']+)'", eff); eff = mm.group(1) if mm else eff
    tr = w.get("target_region")
    if isinstance(tr, dict): tr = tr.get("zone")
    return {"frame": int(w["peak_frame"]), "effector": str(eff), "target_region": tr if isinstance(tr, str) or tr is None else str(tr),
            "kind": w.get("kind"), "window": [int(w["start_frame"]), int(w["end_frame"])], "source": str(w.get("measure") or "contact_windows[0]")}

stats = collections.Counter()
for p in sorted(glob.glob(f"{M}/*")):
    d = load(p)
    strip_licence(d)
    if "source" not in d:
        d["source"] = {"dataset": dataset_of(d), "path": (d.get("source_path") or "").replace("\\", "/")}
    d["schema_version"] = "move_clip_v1.1"
    role = scene_role(d)
    d["scene_role"] = role
    d["intent"] = intent_of(d, role)
    d["contact"] = contact_of(d)
    d["entry_state"] = state(d, "entry")
    d["exit_state"] = state(d, "exit")
    d.setdefault("blend_in_frames", 4 if d["layer_mode"] == "base" else 2)
    d.setdefault("blend_out_frames", 4 if d["layer_mode"] == "base" else 2)
    dump(d, p)
    stats[(role, d["intent"]["action"])] += 1
for k, v in sorted(stats.items()): print(v, k)
