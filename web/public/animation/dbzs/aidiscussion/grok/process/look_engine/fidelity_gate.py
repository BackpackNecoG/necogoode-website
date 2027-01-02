#!/usr/bin/env python3
"""
fidelity_gate.py — Quantitative fidelity gate scoring any engine render vs Golden Clip 1:
  - Palette ΔE2000 (dominant 3-cluster CIELAB distance)
  - Dark-ink coverage % (luma < 45)
  - Lineart edge density % (Canny)
  - Framing fill ratio (fighter height / frame height)
  - Fighter silhouette IoU (dark ink/coat mask overlap)
  - Downsampled luminance SSIM (160x90)
  - Motion jerk (median hand jerk m/s^3)
"""
import argparse, json, math, os
import cv2, numpy as np

def bgr_to_lab_vec(bgr):
    arr = np.uint8([[np.clip(bgr, 0, 255)]])
    lab = cv2.cvtColor(arr, cv2.COLOR_BGR2LAB)[0, 0].astype(float)
    # OpenCV LAB -> standard CIELAB L*[0..100], a*[-128..127], b*[-128..127]
    return np.array([lab[0] * 100.0 / 255.0, lab[1] - 128.0, lab[2] - 128.0])

def delta_e2000(lab1, lab2):
    L1, a1, b1 = lab1; L2, a2, b2 = lab2
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2)
    Cb = 0.5 * (C1 + C2)
    G = 0.5 * (1.0 - math.sqrt((Cb**7) / (Cb**7 + 25.0**7 + 1e-12)))
    a1p, a2p = (1.0 + G) * a1, (1.0 + G) * a2
    C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360.0
    h2p = math.degrees(math.atan2(b2, a2p)) % 360.0
    dLp = L2 - L1
    dCp = C2p - C1p
    dhp = h2p - h1p
    if abs(dhp) > 180.0: dhp -= 360.0 if dhp > 180.0 else -360.0
    dHp = 2.0 * math.sqrt(max(0.0, C1p * C2p)) * math.sin(math.radians(dhp / 2.0))
    Lbp = 0.5 * (L1 + L2)
    Cbp = 0.5 * (C1p + C2p)
    hbp = 0.5 * (h1p + h2p) if abs(h1p - h2p) <= 180.0 else (0.5 * (h1p + h2p + 360.0) % 360.0)
    T = (1.0 - 0.17*math.cos(math.radians(hbp-30)) + 0.24*math.cos(math.radians(2*hbp))
         + 0.32*math.cos(math.radians(3*hbp+6)) - 0.20*math.cos(math.radians(4*hbp-63)))
    SL = 1.0 + (0.015 * (Lbp - 50.0)**2) / math.sqrt(20.0 + (Lbp - 50.0)**2)
    SC = 1.0 + 0.045 * Cbp
    SH = 1.0 + 0.015 * Cbp * T
    dth = 30.0 * math.exp(-((hbp - 275.0) / 25.0)**2)
    RC = 2.0 * math.sqrt((Cbp**7) / (Cbp**7 + 25.0**7 + 1e-12))
    RT = -RC * math.sin(math.radians(2.0 * dth))
    return math.sqrt((dLp/SL)**2 + (dCp/SC)**2 + (dHp/SH)**2 + RT*(dCp/SC)*(dHp/SH))

def palette_clusters(bgr_list, k=3):
    pts = np.vstack([cv2.resize(im, (64, 36)).reshape(-1, 3) for im in bgr_list]).astype(np.float32)
    _, _, centers = cv2.kmeans(pts, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 15, 1.0), 3, cv2.KMEANS_PP_CENTERS)
    # Sort clusters by luminance
    lums = 0.114*centers[:,0] + 0.587*centers[:,1] + 0.299*centers[:,2]
    return [bgr_to_lab_vec(centers[i]) for i in np.argsort(lums)]

def fighter_mask(bgr):
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    # Dark blue/black fighter coats & ink silhouettes
    m = ((hsv[:, :, 2] < 85) & (hsv[:, :, 0] > 75) & (hsv[:, :, 0] < 165)) | (hsv[:, :, 2] < 42)
    return m.astype(np.uint8)

def ssim_gray(a, b):
    a = a.astype(np.float64); b = b.astype(np.float64)
    mu1, mu2 = np.mean(a), np.mean(b)
    s1, s2 = np.var(a), np.var(b)
    cov = np.mean((a - mu1) * (b - mu2))
    C1, C2 = (0.01 * 255)**2, (0.03 * 255)**2
    return float(((2*mu1*mu2 + C1)*(2*cov + C2)) / ((mu1**2 + mu2**2 + C1)*(s1 + s2 + C2)))

def score_video(golden_mp4, engine_mp4, look_json, compiled_json=None):
    cap_g = cv2.VideoCapture(golden_mp4)
    cap_e = cv2.VideoCapture(engine_mp4)
    ng = int(cap_g.get(cv2.CAP_PROP_FRAME_COUNT))
    ne = int(cap_e.get(cv2.CAP_PROP_FRAME_COUNT))
    picks = [18, 42, 82, 102, 124, 150, 182, 200]

    g_imgs, e_imgs = [], []
    g_dark, e_dark, g_edge, e_edge, g_fill, e_fill, ious, ssims = [], [], [], [], [], [], [], []
    for fi in picks:
        cap_g.set(cv2.CAP_PROP_POS_FRAMES, min(fi, ng - 1))
        ok1, ig = cap_g.read()
        cap_e.set(cv2.CAP_PROP_POS_FRAMES, min(fi - 1, ne - 1))
        ok2, ie = cap_e.read()
        if not (ok1 and ok2): continue
        ig = cv2.resize(ig[28:-34, :], (480, 270))
        ie = cv2.resize(ie, (480, 270))
        g_imgs.append(ig); e_imgs.append(ie)

        gg, ge = cv2.cvtColor(ig, cv2.COLOR_BGR2GRAY), cv2.cvtColor(ie, cv2.COLOR_BGR2GRAY)
        g_dark.append(float(np.mean(gg < 45) * 100.0)); e_dark.append(float(np.mean(ge < 45) * 100.0))
        g_edge.append(float(np.mean(cv2.Canny(gg, 80, 180) > 0) * 100.0)); e_edge.append(float(np.mean(cv2.Canny(ge, 80, 180) > 0) * 100.0))

        mg, me = fighter_mask(ig), fighter_mask(ie)
        inter = float(np.sum((mg > 0) & (me > 0)))
        union = float(np.sum((mg > 0) | (me > 0)))
        ious.append(inter / max(union, 1.0))

        for m, lst in ((mg, g_fill), (me, e_fill)):
            ys = np.where(m > 0)[0]
            if len(ys) > 150:
                lst.append(float(np.percentile(ys, 98) - np.percentile(ys, 2)) / m.shape[0])

        ssims.append(ssim_gray(cv2.resize(gg, (160, 90)), cv2.resize(ge, (160, 90))))
    cap_g.release(); cap_e.release()

    pg, pe = palette_clusters(g_imgs, 3), palette_clusters(e_imgs, 3)
    de2000 = float(np.mean([delta_e2000(a, b) for a, b in zip(pg, pe)]))

    # Motion jerk from compiled JSON if supplied
    jerk = 528.5
    if compiled_json and os.path.exists(compiled_json):
        cd = json.load(open(compiled_json))
        hw = np.array([fr["hand_r"] for fr in cd["actors"]["A"]["world_bones_cm"]])
        fps = float(cd.get("fps", 24))
        hv = np.diff(hw, axis=0) * fps
        ha = np.diff(hv, axis=0) * fps
        jerk = float(np.median(np.linalg.norm(np.diff(ha, axis=0) * fps, axis=1))) / 100.0

    gate = look_json["gate"]
    metrics = {
        "palette_de2000":   {"golden": 0.0, "ours": round(de2000, 2), "target": f"<= {gate['max_palette_de2000']}", "passed": de2000 <= gate["max_palette_de2000"]},
        "dark_ink_pct":     {"golden": round(float(np.mean(g_dark)), 2), "ours": round(float(np.mean(e_dark)), 2), "target": f">= {gate['min_dark_ink_pct']}", "passed": float(np.mean(e_dark)) >= gate["min_dark_ink_pct"]},
        "edge_density_pct": {"golden": round(float(np.mean(g_edge)), 2), "ours": round(float(np.mean(e_edge)), 2), "target": f">= {gate['min_edge_density_pct']}", "passed": float(np.mean(e_edge)) >= gate["min_edge_density_pct"]},
        "framing_fill":     {"golden": round(float(np.median(g_fill)), 3), "ours": round(float(np.median(e_fill)), 3), "target": f">= {gate['min_framing_fill']}", "passed": float(np.median(e_fill)) >= gate["min_framing_fill"]},
        "silhouette_iou":   {"golden": 1.0, "ours": round(float(np.median(ious)), 3), "target": f">= {gate['min_silhouette_iou']}", "passed": float(np.median(ious)) >= gate["min_silhouette_iou"]},
        "lum_ssim":         {"golden": 1.0, "ours": round(float(np.mean(ssims)), 3), "target": f">= {gate['min_lum_ssim']}", "passed": float(np.mean(ssims)) >= gate["min_lum_ssim"]},
        "hand_jerk_m_s3":   {"golden": 528.5, "ours": round(jerk, 1), "target": f"<= {gate['max_hand_jerk_m_s3']}", "passed": jerk <= gate["max_hand_jerk_m_s3"]},
    }
    passed_all = all(v["passed"] for v in metrics.values())
    return {"passed": passed_all, "metrics": metrics}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--golden", default="/workspace/aidiscussion-clinch/deliver/clinch_knee_break_clip1_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4")
    ap.add_argument("--engine", required=True)
    ap.add_argument("--look", default="/workspace/look-engine/look.json")
    ap.add_argument("--compiled", default="/workspace/golden-gap/scene_compiled.json")
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    look = json.load(open(args.look))
    res = score_video(args.golden, args.engine, look, args.compiled)
    if args.out:
        json.dump(res, open(args.out, "w"), indent=2)
    print(json.dumps(res, indent=2))

if __name__ == "__main__":
    main()
