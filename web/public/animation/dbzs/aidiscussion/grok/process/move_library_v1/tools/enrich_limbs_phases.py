#!/usr/bin/env python3
"""move_clip_v1.1 additions: per-limb entry/exit states (FK), phase markers, cancel windows, interaction events."""
import json, gzip, glob, os, math, collections, sys
LIB = "/workspace/ga64/lib"; FK = "/workspace/ga64/fk/out"; SRC = "/workspace/ga64/src"
def load(p):
    return json.load(gzip.open(p, "rt", encoding="utf-8")) if p.endswith(".gz") else json.load(open(p, encoding="utf-8"))
def dump(d, p):
    data = json.dumps(d, separators=(",", ":")).encode()
    if p.endswith(".gz"):
        with gzip.GzipFile(p, "wb", compresslevel=9, mtime=0) as f: f.write(data)
    else: open(p, "wb").write(data)

# L4 foot contacts for mocap (weight side)
contacts = {}
for dd in ["pose_motion", "move_player_cache", "gen_cache", "clean_cache", "per_body_base"]:
    for f in glob.glob(f"{SRC}/{dd}/*.l4.json"):
        cid = os.path.basename(f)[:-9].replace("__clean", "")
        contacts.setdefault(cid, json.load(open(f)).get("contacts") or {})
for f in glob.glob("/workspace/move-library-v1/l4_128/*.l4.json"):
    contacts.setdefault(os.path.basename(f)[:-9], json.load(open(f)).get("contacts") or {})

LIMBS = ["hand_l", "hand_r", "elbow_l", "elbow_r", "foot_l", "foot_r", "knee_l", "knee_r"]

def sub(a, b): return [a[i] - b[i] for i in range(3)]
def norm(v): return math.sqrt(sum(x * x for x in v))

def limb_frames(fkslot, H):
    out = []
    for pts in fkslot["frames"]:
        pel = pts.get("pelvis")
        if pel is None: out.append(None); continue
        row = {}
        for k in LIMBS + ["head"]:
            p = pts.get(k)
            row[k] = [c / H for c in sub(p, pel)] if p is not None else None
        row["_feet_world"] = {s: pts.get("foot_" + s) for s in "lr"}
        row["_pelvis_world"] = pel
        out.append(row)
    return out

def vel(rows, i, k, fps):
    n = len(rows)
    if n < 2: return None
    i0, i1 = (i, min(n - 1, i + 2)) if i < n - 1 else (max(0, i - 2), i)
    if i == n - 1: i0, i1 = max(0, n - 3), n - 1
    a, b = rows[i0], rows[i1]
    if a is None or b is None or a.get(k) is None or b.get(k) is None or i1 == i0: return None
    dt = (i1 - i0) / fps
    return [round((b[k][j] - a[k][j]) / dt, 4) for j in range(3)]

def weight_side(rows, i, cid):
    c = contacts.get(cid) if cid else None
    if c and c.get("left_foot") and c.get("right_foot") and i < len(c["left_foot"]) and i < len(c["right_foot"]):
        l, r = c["left_foot"][i], c["right_foot"][i]
        src = "l4_foot_contacts"
        if l and r: return "both", src
        if l: return "left", src
        if r: return "right", src
        return "none_airborne", src
    row = rows[i]
    if row is None: return "unknown", "unavailable"
    fl, fr = row["_feet_world"].get("l"), row["_feet_world"].get("r")
    if fl is None or fr is None: return "unknown", "unavailable"
    zl, zr = fl[2], fr[2]
    src = "inferred_from_foot_heights"
    if zl > zr + 0.06 * 1.75: return "right", src
    if zr > zl + 0.06 * 1.75: return "left", src
    return "both", src

def limb_state(rows, i, fps, cid):
    row = rows[i]
    if row is None: return None
    limbs = {}
    for k in LIMBS:
        if row.get(k) is None: continue
        v = vel(rows, i, k, fps)
        limbs[k] = {"pos_rel_pelvis_H": [round(c, 4) for c in row[k]], "vel_H_s": v, "speed_H_s": round(norm(v), 4) if v else None}
    ws, src = weight_side(rows, i, cid)
    return {"frame": i, "limbs": limbs, "weight_side": ws, "weight_side_source": src,
            "axes": "clip world axes, origin at pelvis, H units (character heights)"}

def speed_series(rows, k, fps):
    out = []
    for i in range(len(rows)):
        if i == 0 or rows[i] is None or rows[i-1] is None or rows[i].get(k) is None or rows[i-1].get(k) is None:
            out.append(0.0); continue
        out.append(norm(sub(rows[i][k], rows[i-1][k])) * fps)
    return out

EFF_LIMB = {"fist": "hand", "hand": "hand", "palm": "hand", "elbow": "elbow", "forearm": "elbow", "foot": "foot", "ankle": "foot", "knee": "knee", "shin": "foot", "head": None}
def effector_limb(eff, side_hint=""):
    e = (eff or "").lower()
    side = "l" if (e.startswith("l_") or "left" in e or e.startswith("l ")) else ("r" if (e.startswith("r_") or "right" in e or e.startswith("r ")) else None)
    base = None
    for key, limb in EFF_LIMB.items():
        if key in e: base = limb; break
    if base is None: return None
    return f"{base}_{side or 'r'}"

def phases_for(d, rows, fps):
    n = d["frame_count"]
    last = max(0, n - 1)
    c = d.get("contact")
    role = d["scene_role"]
    if rows and len(rows) >= 3:
        if c:
            limb = effector_limb(c.get("effector"))
            if limb and rows[0] and rows[0].get(limb) is None: limb = None
        else:
            limb = None
        if limb is None:
            # fastest limb overall
            best = None
            for k in LIMBS:
                s = speed_series(rows, k, fps)
                mx = max(s) if s else 0
                if best is None or mx > best[0]: best = (mx, k)
            limb = best[1] if best else "hand_r"
        sp = speed_series(rows, limb, fps)
        if c:
            cf = max(0, min(len(sp) - 1, int(c["frame"])))
        else:
            cf = max(range(len(sp)), key=lambda i: sp[i])
        peak = sp[cf] if sp else 0
        # windup ends where speed rises past 20% of peak before contact
        w_end = 0
        for i in range(cf, 0, -1):
            if sp[i] < 0.2 * peak: w_end = i; break
        # follow-through ends where speed drops below 25% of peak after contact
        ft_end = len(sp) - 1
        for i in range(cf + 1, len(sp)):
            if sp[i] < 0.25 * peak: ft_end = i; break
        src = "limb_speed_profile"
    else:
        limb = effector_limb(c.get("effector")) if c else None
        if c: cf = int(c["frame"])
        else: cf = None
        if cf is None:
            w_end, ft_end = int(last * 0.25), int(last * 0.75)
        else:
            w_end, ft_end = max(0, cf - 4), min(last, cf + 4)
        src = "estimated_from_contact_or_duration (no dense limb data)"
    has_contact = c is not None
    ph = {}
    if has_contact:
        cf = max(0, min(last, int(c["frame"])))
        w_end = min(w_end, cf)
        ft_end = max(ft_end, cf)
        ph["windup"] = [0, w_end]
        ph["travel"] = [min(w_end + 1, cf), max(w_end, cf - 1)] if cf > w_end else [cf, cf]
        ph["contact"] = {"frames": [max(0, c.get("window", [cf, cf])[0]), min(last, c.get("window", [cf, cf])[1])], "frame": cf,
                         "effector": c.get("effector"), "target_region": c.get("target_region"), "kind": c.get("kind")}
        ph["follow_through"] = [min(last, cf + 1), ft_end]
        ph["recovery"] = [min(last, ft_end + 1), last] if ft_end < last else [last, last]
    else:
        # non-contact moves: action phase instead of contact
        w_end = min(w_end, last)
        ft_end = max(min(ft_end, last), w_end)
        ph["windup"] = [0, w_end]
        ph["travel"] = [min(w_end + 1, last), ft_end]
        ph["contact"] = None
        ph["follow_through"] = [ft_end, ft_end]
        ph["recovery"] = [min(last, ft_end + 1), last] if ft_end < last else [last, last]
    ph["primary_limb"] = limb
    ph["source"] = src
    return ph

def force_class(d, rows, fps, ph):
    c = ph.get("contact")
    if not c: return None, None
    limb = effector_limb(c.get("effector")) or ph.get("primary_limb")
    if rows and limb and rows[0] and rows[0].get(limb) is not None:
        sp = speed_series(rows, limb, fps)
        cf = c["frame"]
        s = max(sp[max(0, cf - 1): min(len(sp), cf + 2)] or [0])
        fc = "light" if s < 2.0 else ("medium" if s < 4.0 else "heavy")
        return fc, round(s, 3)
    return "medium", None

stats = collections.Counter()
for p in sorted(glob.glob(f"{LIB}/moves/*")):
    d = load(p)
    mid = d["move_id"]
    fk = json.load(open(f"{FK}/{mid}.fk.json"))
    fps = float(d["fps"])
    slot = (d.get("attacker_role") or {}).get("actor_slot") or "A"
    if slot not in fk["slots"] and fk["slots"]: slot = sorted(fk["slots"])[0]
    rows = None
    if slot in fk["slots"]:
        fks = fk["slots"][slot]
        H = 1.0 if fks["mode"] in ("fk_from_world_swing_quats_capture", "roundtrip_3d_joint_tracks") else float(fks.get("stature_m") or 1.75)
        rows = limb_frames(fks, H)
        if len(rows) != d["frame_count"]:
            stats["fk_len_mismatch"] += 1
    cid = mid[len("move.mocap."):] if mid.startswith("move.mocap.") else None
    if rows:
        es = limb_state(rows, 0, fps, cid)
        xs = limb_state(rows, len(rows) - 1, fps, cid)
        src = fk["slots"][slot]["mode"]
    else:
        es = xs = None; src = "no_per_frame_limb_data"
    d["entry_state"]["limb_state"] = es
    d["exit_state"]["limb_state"] = xs
    d["entry_state"]["limb_state_source"] = src
    d["exit_state"]["limb_state_source"] = src
    stats["limbs_computed" if es else "limbs_unavailable"] += 1
    # partner limb states for two-actor clips
    if "B" in fk["slots"] and slot != "B":
        fkb = fk["slots"]["B"]
        H = 1.0 if fkb["mode"] in ("fk_from_world_swing_quats_capture", "roundtrip_3d_joint_tracks") else float(fkb.get("stature_m") or 1.75)
        rb = limb_frames(fkb, H)
        d["partner_limb_states"] = {"slot": "B", "entry": limb_state(rb, 0, fps, None), "exit": limb_state(rb, len(rb) - 1, fps, None), "source": fkb["mode"]}
    ph = phases_for(d, rows, fps)
    d["phases"] = ph
    rec = ph["recovery"]
    # cancel window: recovery frames where the next move may start early (after the first recovery frame, until 2 frames before the end)
    if rec[1] - rec[0] >= 3:
        d["cancel_windows"] = [{"start_frame": rec[0] + 1, "end_frame": rec[1] - 2, "kind": "recovery_cancel", "into_roles": ["beat", "filler", "transition", "reaction"]}]
    else:
        d["cancel_windows"] = []
    # interaction events
    evs = []
    if ph.get("contact"):
        fc, spd = force_class(d, rows, fps, ph)
        c = ph["contact"]
        two = "B" in (d["bones_per_frame"][0]["actors"] if d["bones_per_frame"] else {}) or d.get("defender_role") is not None
        evs.append({
            "event_id": f"{mid}#contact",
            "contact_frame": c["frame"],
            "attacker": {"slot": slot, "move_id": mid, "effector": c.get("effector")},
            "defender": {"slot": "B" if two else "opponent", "target_region": c.get("target_region"), "reaction_move_id": None,
                          "reaction_selector": {"target_region": c.get("target_region"), "force_class": fc, "outcome": c.get("kind")},
                          "reaction_start_frame": c["frame"]},
            "force_class": fc, "effector_speed_H_s": spd,
            "sync_rule": "defender reaction starts on the contact frame; both characters change on the same frame",
            "source": c.get("kind") and (d.get("contact") or {}).get("source")
        })
    d["interaction_events"] = evs
    dump(d, p)
print(stats)
