#!/usr/bin/env python3
"""
anim_style_compare.py — Quantitative Animation Style Comparison: Golden Clip 1 vs Engine Look v1
Measures: pose-hold/step pattern, timing/spacing (ease vs linear), anticipation before contacts,
snap-into-contact speed, follow-through/hit-stop, arc smoothness, pose exaggeration, smear bursts.
"""
import argparse, json, cv2, numpy as np

def analyze_video_motion(path, hold_thresh=3.5):
    cap = cv2.VideoCapture(path)
    prev = None
    diffs = []
    high_motion_fracs = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        g = cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (160, 90)).astype(np.float32)
        if prev is not None:
            d = np.abs(g - prev)
            diffs.append(float(np.mean(d)))
            high_motion_fracs.append(float(np.mean(d > 28.0)))
        prev = g
    cap.release()
    d = np.array(diffs, dtype=np.float32)
    hm = np.array(high_motion_fracs, dtype=np.float32)
    # Step / hold lengths (runs of diff < hold_thresh)
    is_hold = d < hold_thresh
    holds = []
    cur = 1
    for h in is_hold:
        if h:
            cur += 1
        else:
            holds.append(cur)
            cur = 1
    holds.append(cur)
    holds = np.array(holds, dtype=np.float32)
    # Timing/spacing: ratio of p90/p50 speed (high = snappy ease-in/out; ~1.0 = flat linear)
    med = float(np.median(d)) + 1e-6
    snap_ratio = float(np.percentile(d, 90) / med)
    p95_ratio = float(np.percentile(d, 95) / med)
    # Acceleration / spacing variance (normalized std of diff changes)
    dd = np.abs(np.diff(d)) if len(d) > 1 else np.array([0.0])
    spacing_contrast = float(np.percentile(dd, 85) / (np.median(dd) + 1e-6))
    # Smear bursts (frames where >8% of pixels jump >28 luma in 1 frame)
    smear_frames = int(np.sum(hm > 0.08))
    return {
        "n_frames": int(len(d) + 1),
        "unique_pose_frames": int(np.sum(~is_hold) + 1),
        "unique_pose_ratio": round(float((np.sum(~is_hold) + 1) / max(1, len(d) + 1)), 3),
        "pose_hold_ratio": round(float(np.mean(is_hold)), 3),
        "mean_hold_len": round(float(np.mean(holds)), 2),
        "pct_on_2s_or_3s": round(float(np.mean(holds >= 2)), 3),
        "median_frame_diff": round(float(np.median(d)), 2),
        "p90_frame_diff": round(float(np.percentile(d, 90)), 2),
        "snap_p90_over_median": round(snap_ratio, 2),
        "snap_p95_over_median": round(p95_ratio, 2),
        "spacing_contrast_ease_ratio": round(spacing_contrast, 2),
        "smear_burst_frames": smear_frames,
    }

def analyze_compiled_rig(compiled_path):
    sc = json.load(open(compiled_path))
    contacts = [int(c.get("frame", c.get("f", c.get("frame_idx", 0)))) if isinstance(c, dict) else int(c) for c in sc.get("contact_frames", [])]
    if not contacts:
        contacts = [18, 82, 124, 182]
    fps = float(sc.get("fps", 24))
    out_actors = {}
    for slot in ("A", "B"):
        wb = sc["actors"][slot]["world_bones_cm"]
        n = len(wb)
        def bpos(fi, name, fallback="LowerTorso"):
            d = wb[max(0, min(n - 1, fi))]
            for k in (name, fallback, "pelvis", "Hips"):
                if k in d:
                    return np.array(d[k], dtype=np.float32)
            return np.zeros(3, dtype=np.float32)

        # Right hand + right foot speed profiles (m/s)
        rh = np.array([bpos(i, "RightHand", "hand_r") for i in range(n)]) / 100.0
        lh = np.array([bpos(i, "LeftHand", "hand_l") for i in range(n)]) / 100.0
        pel = np.array([bpos(i, "LowerTorso", "pelvis") for i in range(n)]) / 100.0
        hd = np.array([bpos(i, "Head", "head") for i in range(n)]) / 100.0
        rs = np.array([bpos(i, "RightUpperArm", "upperarm_r") for i in range(n)]) / 100.0

        vh = np.linalg.norm(np.diff(rh, axis=0), axis=1) * fps
        med_v = float(np.median(vh)) + 1e-6
        # Anticipation & snap-into-contact around contact_frames
        antic_dips = []
        snap_peaks = []
        hitstop_ratios = []
        for cf in contacts:
            if 5 <= cf < len(vh) - 4:
                pre_antic = float(np.min(vh[cf-5:cf-1])) / med_v
                snap_in = float(np.max(vh[cf-2:cf+1])) / med_v
                post_hold = float(np.mean(vh[cf+1:cf+4])) / (snap_in * med_v + 1e-6)
                antic_dips.append(pre_antic)
                snap_peaks.append(snap_in)
                hitstop_ratios.append(post_hold)
        # Arc smoothness: mean angle change along right-hand trajectory during motion
        dv = np.diff(rh, axis=0)
        norms = np.linalg.norm(dv, axis=1, keepdims=True) + 1e-6
        dirs = dv / norms
        cos_a = np.clip(np.sum(dirs[:-1] * dirs[1:], axis=1), -1.0, 1.0)
        mean_turn_deg = float(np.mean(np.degrees(np.arccos(cos_a))))
        # Limb extension (max hand-to-shoulder reach / torso height)
        torso_h = float(np.median(np.linalg.norm(hd - pel, axis=1))) + 1e-6
        ext = np.maximum(np.linalg.norm(rh - rs, axis=1), np.linalg.norm(lh - rs, axis=1)) / torso_h
        # Line of action tilt (pelvis->head angle from vertical)
        loav = hd - pel
        tilt_deg = np.degrees(np.arctan2(np.linalg.norm(loav[:, :2], axis=1), np.abs(loav[:, 2]) + 1e-6))
        out_actors[slot] = {
            "median_hand_speed_m_s": round(float(np.median(vh)), 2),
            "p95_hand_speed_m_s": round(float(np.percentile(vh, 95)), 2),
            "snap_into_contact_ratio": round(float(np.mean(snap_peaks)) if snap_peaks else 1.0, 2),
            "anticipation_dip_ratio": round(float(np.mean(antic_dips)) if antic_dips else 1.0, 2),
            "post_contact_hitstop_ratio": round(float(np.mean(hitstop_ratios)) if hitstop_ratios else 1.0, 2),
            "arc_mean_turn_deg": round(mean_turn_deg, 2),
            "p95_limb_extension_ratio": round(float(np.percentile(ext, 95)), 2),
            "p95_line_of_action_tilt_deg": round(float(np.percentile(tilt_deg, 95)), 2),
        }
    return {"contacts": contacts, "actors": out_actors}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--golden", required=True)
    ap.add_argument("--v1", required=True)
    ap.add_argument("--compiled", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    res = {
        "golden_video": analyze_video_motion(args.golden),
        "engine_v1_video": analyze_video_motion(args.v1),
        "engine_v1_rig": analyze_compiled_rig(args.compiled),
    }
    json.dump(res, open(args.out, "w"), indent=2)
    print(json.dumps(res, indent=2))
