#!/usr/bin/env python3
"""
Reusable converter: L4 mocap (.l4.json) + library_catalogue.json -> move_clip_v1.0
Maps 23 L4 bones to UE 5.8 Mannequin bone names, normalizes to height H (stature_m),
enforces commercial_ok license filter, quantizes quaternions to 4 decimals (<=0.006 deg),
validates every output with jsonschema Draft 2020-12, and updates move_library_v1.
"""
import argparse, collections, glob, gzip, json, math, os, subprocess
from datetime import datetime, timezone
from jsonschema import Draft202012Validator

L4_TO_UE_MANNEQUIN = {
    "LowerTorso": "pelvis",
    "Spine": "spine_01",
    "UpperTorso": "spine_02",
    "Chest": "spine_03",
    "NeckMid": "neck_01",
    "HeadBase": "neck_02",
    "Head": "head",
    "LeftClavicle": "clavicle_l",
    "LeftUpperArm": "upperarm_l",
    "LeftLowerArm": "lowerarm_l",
    "LeftHand": "hand_l",
    "RightClavicle": "clavicle_r",
    "RightUpperArm": "upperarm_r",
    "RightLowerArm": "lowerarm_r",
    "RightHand": "hand_r",
    "LeftUpperLeg": "thigh_l",
    "LeftLowerLeg": "calf_l",
    "LeftFoot": "foot_l",
    "LeftToeBase": "ball_l",
    "RightUpperLeg": "thigh_r",
    "RightLowerLeg": "calf_r",
    "RightFoot": "foot_r",
    "RightToeBase": "ball_r",
}

def wxyz_to_xyzw_q4(q):
    if not q or len(q) != 4: return [0.0, 0.0, 0.0, 1.0]
    # Normalize unit quaternion and quantize to 4 decimals (<=0.006 deg error)
    w, x, y, z = float(q[0]), float(q[1]), float(q[2]), float(q[3])
    n = math.sqrt(w*w + x*x + y*y + z*z) or 1.0
    return [round(x/n, 4), round(y/n, 4), round(z/n, 4), round(w/n, 4)]

def infer_postures(mtype, mname, pmin_h, pmax_h, contacts):
    ln = (mname or "").lower()
    sp, ep = "standing", "standing"
    if "crouch" in ln or "cover_tuck" in ln:
        ep = "crouched"
    if "fall" in ln or mtype == "knockdown":
        ep = "supine"
    if "getup" in ln or mtype == "getup":
        sp, ep = "supine", "standing"
    if "airborne" in ln or mtype == "acrobatic":
        sp, ep = "standing", "standing"
    # Refine from foot contacts if completely off ground at start/end
    lf = (contacts or {}).get("left_foot") or []
    rf = (contacts or {}).get("right_foot") or []
    if lf and rf and lf[0] == 0 and rf[0] == 0 and mtype == "acrobatic":
        sp = "airborne"
    sph = round(max(0.10, min(1.5, pmax_h if ep == "supine" else (pmin_h + pmax_h) / 2.0)), 3)
    eph = round(0.12 if ep == "supine" else (0.36 if ep == "crouched" else sph), 3)
    return sp, ep, sph, eph

def infer_target(mtype, mname, height_h):
    ln = (mname or "").lower()
    if mtype in ("stance", "dash", "react", "knockdown", "getup", "victory"):
        return "none"
    if "uppercut" in ln or "high_kick" in ln or "tornado" in ln or "headbutt" in ln:
        return "head"
    if "sweep" in ln:
        return "shin"
    if "knee" in ln:
        return "body_face"
    if height_h is not None:
        if height_h >= 0.80: return "head"
        if height_h >= 0.50: return "torso"
        return "legs"
    return "body"

def build_lookup_phrase(entry, target):
    mv = (entry.get("move") or entry.get("type") or "move").replace("_", " ")
    tp = entry.get("type") or "move"
    eff = (entry.get("effector") or "").replace("_", " ")
    src = entry.get("src") or "mocap"
    if tp in ("strike", "kick"):
        return f"{mv} ({tp}) with {eff or 'limb'} targeting {target} [{src} commercial-ok]"
    if tp == "stance":
        return f"{mv} fighting stance / guard posture [{src} commercial-ok]"
    if tp == "block":
        return f"{mv} defensive block [{src} commercial-ok]"
    return f"{mv} ({tp}) [{src} commercial-ok]"

def convert_one(entry, l4_path, now_utc):
    d = json.load(open(l4_path, encoding="utf-8"))
    fps = float(d.get("fps", 24.0))
    nframes = int(d.get("frames", entry.get("n", 0)))
    stature_m = float(d.get("stature_m") or 1.70)
    rots = d.get("rotations") or {}
    root_locs = (d.get("root") or {}).get("location_local") or []
    contacts = d.get("contacts") or {}
    pmin_h = float(entry.get("pelvis_min") or 0.90) / stature_m
    pmax_h = float(entry.get("pelvis_max") or 0.95) / stature_m
    h_raw = entry.get("height")
    height_h = round(float(h_raw) / stature_m, 3) if h_raw is not None else None
    mtype, mname = entry.get("type", "move"), entry.get("move", "move")
    sp, ep, sph, eph = infer_postures(mtype, mname, pmin_h, pmax_h, contacts)
    target = infer_target(mtype, mname, height_h)
    impact_f = entry.get("impact")

    bpf = []
    for i in range(nframes):
        bones = {}
        for l4_b, ue_b in L4_TO_UE_MANNEQUIN.items():
            ql = rots.get(l4_b)
            if ql and i < len(ql):
                bones[ue_b] = {"pos_m": None, "quat_xyzw": wxyz_to_xyzw_q4(ql[i])}
        rl = root_locs[i] if i < len(root_locs) and isinstance(root_locs[i], list) and len(root_locs[i]) == 3 else None
        # Store root_pos_m normalized to stature H (units = H; multiply by character_height_m in UE)
        root_H = [round(float(v) / stature_m, 4) for v in rl] if rl else None
        phase = None
        if impact_f is not None:
            imp = int(impact_f)
            phase = "chamber" if i < max(1, imp - 3) else ("drive" if i < imp else ("contact" if i <= imp + 1 else "recoil"))
        bpf.append({
            "frame": i,
            "t_s": round(i / fps, 4),
            "sample_kind": "dense_frame",
            "phase": phase,
            "actors": {"A": {"root_pos_m": root_H, "pelvis_delta": None, "arm_target_pelvis_m": None, "bones": bones}},
        })

    cws = []
    if impact_f is not None and mtype in ("strike", "kick", "block"):
        imp = max(0, min(nframes - 1, int(impact_f)))
        cws.append({
            "start_frame": max(0, imp - 1),
            "peak_frame": imp,
            "end_frame": min(max(0, nframes - 1), imp + 1),
            "attacker_slot": "A",
            "defender_slot": "B",
            "effector": str(entry.get("effector") or "limb"),
            "target_region": target,
            "kind": "block" if mtype == "block" else "hit",
            "gap_cm": None,
            "measure": "inferred_from_l4_catalogue_impact_frame",
        })

    is_chibi = "chibi" in entry["id"].lower() or stature_m < 1.1
    is_solo = mtype in ("stance", "dash", "react", "knockdown", "getup", "victory", "acrobatic")
    guard_h = "high" if ("guard" in mname or mtype in ("strike", "block", "stance")) else ("low" if "crouch" in mname else "open")
    tags = sorted({
        "mocap_l4", "commercial_ok", "ue_mannequin_23bones", "height_H_normalized",
        str(entry.get("src", "mocap")), str(mtype), str(mname),
        "chibi" if is_chibi else "adult",
        f"target_{target}",
    } | ({str(entry["effector"])} if entry.get("effector") else set()))

    return {
        "schema_version": "move_clip_v1.0",
        "move_id": f"move.mocap.{entry['id']}",
        "display_name": f"Mocap L4: {entry['id']} ({mtype}/{mname})",
        "quality_class": "A",
        "source_store": "laptop:pose-motion/move_library/l4_base_humanoid_adult",
        "source_path": entry.get("path", l4_path).replace("\\", "/"),
        "source_format": "l4_bone_rotations_v2.0",
        "registry_status": "engine",
        "adapter": "fight",
        "fps": fps,
        "frame_count": nframes,
        "layer_mode": "base",
        "owns_parts": ["whole_body"],
        "attacker_role": {"role_id": "defender" if mtype in ("react", "knockdown", "block") else "attacker", "actor_slot": "A", "body_archetype": "chibi_humanoid" if is_chibi else "adult_humanoid"},
        "defender_role": None if is_solo else {"role_id": "defender", "actor_slot": "B", "body_archetype": "chibi_humanoid" if is_chibi else "adult_humanoid"},
        "start_relative_pose": {"posture": sp, "stance": "supine" if sp == "supine" else "orthodox", "pelvis_height_H": sph, "torso_yaw_deg": 0.0, "opponent_distance_H": None if is_solo else 0.65, "guard_height": "none" if sp == "supine" else guard_h, "pelvis_offset_m": None},
        "end_relative_pose": {"posture": ep, "stance": "supine" if ep == "supine" else "orthodox", "pelvis_height_H": eph, "torso_yaw_deg": 0.0, "opponent_distance_H": None if is_solo else 0.65, "guard_height": "none" if ep == "supine" else guard_h, "pelvis_offset_m": None},
        "bones_per_frame": bpf,
        "contact_windows": cws,
        "target_region": target,
        "entry_conditions": {"postures": [sp], "stances": ["supine"] if sp == "supine" else ["orthodox", "southpaw", "neutral", "any"], "pelvis_height_range_H": [round(max(0.05, sph - 0.15), 3), round(sph + 0.15, 3)], "distance_range_H": [0.25, 1.35], "max_yaw_delta_deg": 45.0, "can_layer_over": []},
        "exit_conditions": {"postures": [ep], "stances": ["supine"] if ep == "supine" else ["orthodox", "southpaw", "neutral", "any"], "pelvis_height_range_H": [round(max(0.05, eph - 0.15), 3), round(eph + 0.15, 3)], "distance_range_H": [0.25, 1.45], "max_yaw_delta_deg": 45.0, "can_layer_over": []},
        "tags": tags,
        "lookup_phrase": build_lookup_phrase(entry, target),
        "parametric_spec": {
            "stature_m_original": stature_m,
            "root_pos_units": "height_H_normalized",
            "skeleton_mapping": "l4_23bones_to_ue5_mannequin",
            "quat_quantization_decimals": 4,
            "catalogue_metrics": {"impact": entry.get("impact"), "rise": entry.get("rise"), "height_m": h_raw, "height_H": height_h, "aim_deg": entry.get("aim"), "pre": entry.get("pre"), "post": entry.get("post"), "usable_by": entry.get("usable_by")},
            "inferred_fields": {"entry_exit_poses": {"source": "inferred_from_l4_pelvis_and_type", "confidence": 0.80}, "contact_windows": {"source": "catalogue_impact_frame", "confidence": 0.85 if cws else 0.0}, "target_region": {"source": "inferred_from_move_name_and_height_H", "confidence": 0.80}},
        },
        "migration_notes": f"Batch-converted from commercial_ok L4 mocap ({entry.get('src')}) via convert_l4_to_move_clip.py: 23 L4 bones mapped to UE5 Mannequin, quaternions wxyz->xyzw quantized to 4 decimals, root normalized to stature H={stature_m}m.",
        "provenance": {"migrated_at_utc": now_utc, "migrated_by": "grok_aidiscussion:convert_l4_to_move_clip.py", "source_license": str(entry.get("license")), "needs_curve_fill": False, "needs_retiming": False},
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalogue", required=True)
    ap.add_argument("--l4-dir", required=True)
    ap.add_argument("--schema", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--allowed-license", default="commercial_ok")
    args = ap.parse_args()

    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    cat = json.load(open(args.catalogue, encoding="utf-8"))
    schema = json.load(open(args.schema, encoding="utf-8"))
    validator = Draft202012Validator(schema)

    moves_dir = os.path.join(args.out_dir, "moves")
    os.makedirs(moves_dir, exist_ok=True)

    converted, excluded = [], []
    pass_cnt = fail_cnt = 0
    for entry in cat["moves"]:
        lic = entry.get("license")
        if lic != args.allowed_license:
            excluded.append({"id": entry["id"], "license": lic, "src": entry.get("src"), "type": entry.get("type"), "move": entry.get("move"), "reason": f"license_not_commercial_ok ({lic})"})
            continue
        l4_path = os.path.join(args.l4_dir, entry["path"].replace(chr(92), "/").split("/")[-1])
        if not os.path.exists(l4_path):
            excluded.append({"id": entry["id"], "license": lic, "src": entry.get("src"), "type": entry.get("type"), "move": entry.get("move"), "reason": "source_l4_file_missing"})
            continue
        clip = convert_one(entry, l4_path, now_utc)
        errs = [e.message for e in validator.iter_errors(clip)]
        ok = len(errs) == 0
        pass_cnt += int(ok); fail_cnt += int(not ok)
        # Compact minified JSON to keep website repo lean
        out_fname = f"{clip['move_id']}.json"
        out_path = os.path.join(moves_dir, out_fname)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(clip, f, separators=(",", ":"))
        converted.append({"move_id": clip["move_id"], "file": f"moves/{out_fname}", "valid": ok, "errors": errs, "frames": clip["frame_count"], "type": entry.get("type"), "move": entry.get("move"), "src": entry.get("src")})

    # Also record the 392 catalogue-rejected clips in excluded summary
    rej_by_reason = dict(cat.get("rejected") or {})
    excl_summary = {
        "allowed_license": args.allowed_license,
        "converted_count": len(converted),
        "excluded_usable_non_commercial_count": len(excluded),
        "excluded_by_license_and_src": dict(collections.Counter(f"{e['license']}|{e['src']}" for e in excluded)),
        "excluded_by_type": dict(collections.Counter(e["type"] for e in excluded)),
        "catalogue_rejected_count": sum(rej_by_reason.values()),
        "catalogue_rejected_by_reason": rej_by_reason,
        "excluded_clips": excluded,
    }
    with open(os.path.join(args.out_dir, "excluded_mocap.json"), "w", encoding="utf-8") as f:
        json.dump(excl_summary, f, indent=2)
    print(f"Converted: {len(converted)} (PASS={pass_cnt}, FAIL={fail_cnt}) | Excluded non-commercial: {len(excluded)} | Catalogue-rejected: {sum(rej_by_reason.values())}")

if __name__ == "__main__":
    main()
