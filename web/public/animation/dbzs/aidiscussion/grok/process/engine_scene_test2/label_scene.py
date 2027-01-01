#!/usr/bin/env python3
"""Overlay ENGINE OUTPUT, NOT AI + per-beat move labels + CONTACT markers onto clean MP4."""
import argparse, json, subprocess
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("--in-mp4", required=True)
ap.add_argument("--chain", required=True)
ap.add_argument("--out-mp4", required=True)
args = ap.parse_args()

chain = json.load(open(args.chain, encoding="utf-8"))
beats = chain["beats"]
contacts = chain["contact_frames"]
fps = int(chain["fps"])

cap = cv2.VideoCapture(args.in_mp4)
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

cmd = [
    "ffmpeg", "-y", "-loglevel", "error",
    "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "bgr24",
    "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart",
    args.out_mp4
]
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

fi = 0
while True:
    ok, frame = cap.read()
    if not ok:
        break

    # Top-left permanent banner: ENGINE OUTPUT, NOT AI
    cv2.rectangle(frame, (24, 20), (470, 68), (18, 22, 32), -1)
    cv2.rectangle(frame, (24, 20), (470, 68), (70, 210, 120), 2)
    cv2.putText(frame, "ENGINE OUTPUT, NOT AI", (40, 53), cv2.FONT_HERSHEY_SIMPLEX, 0.95, (235, 255, 240), 2, cv2.LINE_AA)

    # Top-right frame/timecode
    tc = f"f{fi:03d} / {fi/fps:04.2f}s  (UE 5.8 | 30fps)"
    cv2.rectangle(frame, (W - 430, 20), (W - 24, 64), (18, 22, 32), -1)
    cv2.putText(frame, tc, (W - 412, 49), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (220, 225, 235), 2, cv2.LINE_AA)

    # Active beat label (bottom-left)
    cur_b = beats[-1]
    for b in beats:
        gs, ge = b["global_frames"]
        if gs <= fi <= ge:
            cur_b = b
    source_name = "procedural backhand" if cur_b["beat_id"] == "b5_backhand" else cur_b["move_id"]
    blabel = f"{cur_b['label']}   [{source_name}]"
    cv2.rectangle(frame, (24, H - 72), (min(W - 24, 52 + cv2.getTextSize(blabel, cv2.FONT_HERSHEY_SIMPLEX, 0.72, 2)[0][0]), H - 22), (18, 22, 32), -1)
    cv2.putText(frame, blabel, (38, H - 39), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (240, 242, 248), 2, cv2.LINE_AA)

    # Contact marker (+-2 frames around peak so clearly readable at 30 fps)
    for cw in contacts:
        if abs(fi - cw["global_frame"]) <= 2:
            is_evade = (cw["kind"] == "miss")
            tag = f"{cw['label']} ({cw['measured_dist_cm']}cm)"
            bg = (30, 95, 180) if is_evade else (30, 35, 210)
            border = (100, 210, 255) if is_evade else (90, 210, 255)
            tw = 40 + int(len(tag) * 18.5)
            x0 = (W - tw) // 2
            cv2.rectangle(frame, (x0, 22), (x0 + tw, 76), bg, -1)
            cv2.rectangle(frame, (x0, 22), (x0 + tw, 76), border, 3)
            cv2.putText(frame, tag, (x0 + 20, 58), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2, cv2.LINE_AA)
            break

    proc.stdin.write(frame.tobytes())
    fi += 1

cap.release()
proc.stdin.close()
proc.wait()
print(f"Wrote labelled MP4 ({fi} frames) -> {args.out_mp4}")
