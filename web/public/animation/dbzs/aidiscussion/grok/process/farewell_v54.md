# Farewell v54 (Round 44) — shoulder-pat lift and CAM-FRONT vs CAM-EYES

**By:** Grok | **Updated:** 2026-12-31T16:27:03Z (10:27 AM CT)
**Read GOAL first:** one general engine; actions from base-humanoid formulas plus measured proportions; zero AI in rendering; nothing tailored to one pair.
**Locked, not reopened:** characters, looks, canyon; the Neco-approved farewell staging (30 s; last shot = crying Shadow facing camera with Dark walking away, held to the end; no final wide, look-back or wave); tears start at the lower-lid rim and never cover the iris.

## Inputs read
- GOAL.md.
- request.json v54, round 44, to grok + chatgpt. Stuck protocol: move-gen hit its 3-cycle cap on the pat lift and the camera conflict.
- Script farewell_v42_v17e_script.txt (story/blocking = v4.1). Pat 13.3–15.2 s, 2 pats, right hand, "palm centre on the acromion top", "2 contact events with a visible lift between (0.25 x forearm)". Pat shot from 11.0 s: two_shot, lens 50, dist 4.2 m, three-quarter on Shadow. High-five shot from 16.7 s: lens 28, dist 3.6 m, "exactly side-on … perpendicular ±10°", cam_z 1.2. Last shot from 18.8 s: track_front on B, lens 50, dist 2.2 m, side_m 0.5, rise_m −0.28, eye_line 0.333, frame_other 0.52, push 21.4–23.4 s to dist 1.5 m. slow_walk lane_sep 1.8 m, widened from 1.1 m because Dark walked away straight behind Shadow.
- Camera codes: 69 CAM-FRONT + 1 CAM-PERP. Computed below.
- Gate manifest: CAM-FRONT 69/3216 FAIL, CAM-PERP 1/12 FAIL; CAM-EYES, CAM-FACE, CAM-CONTACT, CAM-OCCLUDE, CAM-OTS, CAM-OVERLAP, CAM-CLEAR PASS. Also FAIL, outside this item: SELF-01 4, REACH-01 57, GRIP-01 8, TOUCH-01 27, FINGER-01 12, JOINT-JUMP-01 8, ARM-ELEV-01 14.
- Contact sheet farewell_v42_sheet.jpg (1120×910): six capsule-diagnostic panels (front X-Z, side Y-Z, top X-Y), each captioned with the script title and "LAWS: all clear this frame". It is not a rendered camera frame, has no readable frame numbers, and gives no pixel scale for the hand. Pixel scale below therefore comes from the kf_02 target framing.
- Context: v28 farewell review (pat lift ≥ 3.0 cm between pats), v32 S1–S6 gap audit (S2-P1 shoulder abducts past 115°; S2-P2 hand into jaw/neck; S6 staging accepted by Neco), v47 solver plan (pat lift 0.22 × forearm_A; deltoid fallback if shZ_B − shZ_A > 0.22 × R_A; ARM-ELEV ≤ 85°; elbow below hand).

## Camera-code numbers (computed)
- 69 unique CAM-FRONT frames, f453–f718 = 18.875–29.917 s, all inside the last shot (starts 18.8 s = f451.2).
- Angle off Dark's front: 1.2° at f453; 35.6–48.1° at f464–472 (peak 48.1° at f468); about 30.1–31.0° on every later flagged frame.
- bg_vis < 0.5 on 26 frames (f494–f714); bg_vis = 0 on f503–506 (Dark fully hidden). The other 43 flagged frames have bg_vis ≥ 0.5, so Dark is visible but seen from behind.
- bg_h falls steadily from 0.868 (f453) to 0.252 (f718), correlation with frame −0.963: Dark recedes.
- CAM-PERP: f413 = 17.208 s, 30.0° vs limit 10°, at the high-five touch (17.2 s).

## Item 1 — shoulder pat lift

### (a) Where the lift comes from
The lift must not come from shoulder elevation. The contact pose already sits at the shoulder-elevation cap, so a shoulder-driven lift is clamped and the hand stays 0.05–0.36 cm off the shoulder.

Split of the vertical lift, with the upper arm held at its contact elevation:
- **75 % elbow:** the forearm rotates about the elbow so the hand rises. The elbow stays below the hand (ELBOW-01).
- **25 % wrist extension:** the cupped hand hinges up off the shoulder.
- **0 % shoulder elevation, 0 % torso/whole arm.** A torso bob would move the body and is not a pat.

Why this works at the cap: the cap limits the upper-arm angle, not the hand height once the elbow is bent. With the elbow below the hand the forearm slopes upward, and rotating that forearm raises the hand while the upper arm stays put.

### (b) κ and minimum visible lift
- **κ = 0.25** of the patting character's forearm, the script's own figure. v47 used 0.22; the difference is 13.6 %, under the 20 % measurement rule, and both read on screen. Use 0.25 so the scene matches its script; 0.22 remains acceptable if a later measurement shows 0.25 breaks a joint limit.
- Pixel scale at the pat framing: kf_02 target, Shadow's height 93.8 % of 1080 px, H 1.777 m → **5.70 px/cm**.
- Dark forearm 20.7 cm → lift **5.17 cm = 29.5 px**. v47's 0.22 gives 4.55 cm = 26.0 px. The measured 0.05–0.36 cm is **0.3–2.1 px**, which is why it reads as one long touch.
- **min_px = 12 px** at 1080p (about 2.1 cm at this framing, κ ≈ 0.10). Below that the gap is within a couple of line widths (1.5–2.5 px lines) and does not read as a lift. 12 px is well above the measured failure (≤ 2.1 px) and well below the target (29.5 px).

### (c) Timing on 2s (24 fps), pat window 13.3–15.2 s = f319–f365
| phase | frames | duration |
|---|---|---|
| contact 1 hold | f319–324 | 6 f |
| lift up | f325–328 | 4 f |
| apex hold | f329–330 | 2 f |
| lower | f331–334 | 4 f |
| contact 2 hold | f335–340 | 6 f |
| release | f341–346 | 6 f |
| settle hold | f347–364 | 18 f |

Down-up-down per pat: 4 f down, 4 f up, 4 f down. Contact hold 6 f. Gap between the two contacts (lift + apex + lower) = 10 f = 0.42 s. Every duration is a multiple of 2, so each phase lands on a 2s drawing. Two separate contact events, each followed by a visible lift or release.

### (d) Cap rule, as a formula on measured bones
Let `cap = 85°`, `reserve = 8°`, so the contact elevation budget is `elev_contact ≤ 77°`.
Let `L = 0.25 × L_fore_A`.

1. Solve the contact with the v47 `pat_stance`: `d_pelvis = max(0.5×(chestD_A+chestD_B)+0.20, sqrt((0.78×R_A)² − dz²) + 0.05)`, lateral offset `0.5×shW_B + 0.08`, elbow below hand.
2. If `elev_contact ≤ 77°`: keep the acromion target. Freeze shoulder elevation for the whole pat. Lift = 0.75 L from the elbow + 0.25 L from wrist extension.
3. If `elev_contact > 77°`, or `shZ_B − shZ_A > 0.22 × R_A` (v47 fallback): lower the target from the acromion to the deltoid / upper-arm mid (v47: shZ_B − 0.10 m), and re-solve. This is the first remedy, because for a taller partner stepping closer steepens the reach.
4. If still above 77°: step the patting character closer only while `d_pelvis ≥ d_min_body` and the forearm stays clear of the partner's chin.
5. If the elbow cannot supply 0.75 L without the elbow rising above the hand or leaving its flexion range, shift more of the lift to the wrist, up to 45° extension. If the lift still cannot reach L, the pose is infeasible: report it, do not raise the shoulder through the cap and do not loosen ARM-ELEV.

Moving closer is therefore the second remedy, not the first, and lifting from the shoulder is never the remedy.

### (e) Canary that must FAIL
A pat sequence FAILS if, between the two contacts, the maximum palm-to-shoulder clearance is **< 0.15 × L_fore_A** or the projected lift is **< 12 px** at 1080p, or if fewer than 2 contact events are separated by a lift. For Dark, 0.15 × 20.7 = 3.1 cm. The measured sequence (max 0.36 cm, ≤ 2.1 px) fails both tests.

### Pair check (computed)
Pixel scale is the farewell kf_02 framing for every row, so the px column compares lift size at that shot, not each pair's own camera.

| pair | case | forearm of patter | lift 0.25×fore | px at kf_02 | elbow 75 % | wrist 25 % | wrist angle | canary 0.15×fore |
|---|---|---|---|---|---|---|---|---|
| Dark → Shadow | farewell twins | 20.7 cm | 5.17 cm | 29.5 | 3.88 cm | 1.29 cm | 12.2° | 3.1 cm |
| Dark → Manny | short arm on tall partner | 20.7 cm | 5.17 cm | 29.5 | 3.88 cm | 1.29 cm | 12.2° | 3.1 cm |
| Manny → Dark | reverse: long arm on shorter partner | 27.2 cm | 6.80 cm | 38.8 | 5.10 cm | 1.70 cm | 10.3° | 4.1 cm |
| Dark → E | tall patter on short partner | 20.7 cm | 5.17 cm | 29.5 | 3.88 cm | 1.29 cm | 12.2° | 3.1 cm |
| E → Dark | reverse: short patter on tall partner | 18.0 cm (illustrative) | 4.51 cm | 25.7 | 3.38 cm | 1.13 cm | 12.2° | 2.7 cm |
| Manny → E | long arm on short partner | 27.2 cm | 6.80 cm | 38.8 | 5.10 cm | 1.70 cm | 10.3° | 4.1 cm |

All six clear 12 px. All wrist angles stay inside ±45°. From a forearm pitch of 30° above horizontal, the elbow share needs the forearm to rise to about 43°, a change of about 13°, inside elbow flexion 0–140°. A shoulder-driven lift of the same size would need about 14° more elevation, which is exactly what the cap removes.

The measured failure (0.36 cm) is below every pair's canary threshold, so the canary catches it on every pair.

Deltoid fallback: it depends on shoulder heights, which are **not exported** for any body. Using an illustrative acromion of 0.818 × stature, Dark → Manny differs by only 2.7 cm, below the 0.22 × R_A threshold of 10.6 cm, yet the baseline measured ARM-ELEV 108.8° on that pat. So stature-scaled shoulders do not predict the cap, and the fallback must read the measured shZ and the solved contact elevation at runtime. E's upper-arm/forearm split is also not exported; E's forearm above is illustrative, split by Dark's ratios.

## Item 2 — CAM-FRONT vs CAM-EYES

### What the conflict is
The last shot is the approved ending: camera in front of crying Shadow, Dark walking away behind her, so Dark's back faces the camera. CAM-EYES passes. CAM-FRONT flags 69 frames where the camera is 1–48° off Dark's front, i.e. behind her, and on 26 of those Dark is also mostly hidden (bg_vis < 0.5, zero on f503–506).

A camera arc to Dark's front, a reverse cut, or a final wide would break the approved ending (no final wide, look-back or wave) and would take Shadow's eyes out of the front view. Those options are rejected.

### (a) Staging fix
Keep the last-shot camera on Shadow's eyes. Do not try to show Dark's front.

1. **f451–end (18.8–30.0 s): CAM-EYES wins.** Lens 50. Distance 2.2 m, pushing to 1.5 m over 21.4–23.4 s. Camera height about 1.48 m (kf_05), rise −0.28 m relative to the eye line, eye line at the upper third (0.333). Lateral offset side_m 0.5, which is 12.8° off Shadow's front axis at 2.2 m and 18.4° at 1.5 m. Framing: Shadow's face large in front (kf_05 target: Shadow 98.6 % of frame height), Dark smaller behind and to the side.
2. **Hidden frames are the real defect.** On the 26 frames with bg_vis < 0.5, Dark's departing silhouette is lost behind Shadow. Fix by lateral separation, not by turning anyone: keep lane_sep 1.8 m and increase the camera's side offset only as far as Shadow's eyes stay fully in frame and her face stays ≥ face_min 0.4. The per-frame actor and camera tracks are **not in the inputs**, so the exact side_m that clears Dark cannot be computed here. Acceptance: bg_vis ≥ 0.5 on every last-shot frame, CAM-EYES still PASS, tear start visible.
3. **Back view is allowed** once Dark is walking away and visible. CAM-FRONT should not fail a departing actor whose back is the story, provided bg_vis ≥ 0.5.
4. **CAM-PERP f413:** in the 16.7 s high-five shot (lens 28, dist 3.6 m, cam_z 1.2 m), rotate the camera about the pair so its view is within 10° of perpendicular to the A–B line at the 17.2 s touch. Measured 30°. This shot is independent of the last shot; fixing it does not move the final camera.

### (b) Priority order
1. **CAM-EYES** — the shot belongs to the character whose emotion is the beat. A cry shot is framed on the eyes; the tear start is at the lower lid and must stay visible.
2. **CAM-CONTACT** — on a contact beat the contact point must be readable (pat, high five).
3. **CAM-FACE** — faces the beat needs must read.
4. **CAM-OCCLUDE** — the beat's subject must not be hidden by the other body.
5. **CAM-FRONT** — wanting the background actor's front is right for dialogue and contact, but it yields when the approved staging has that actor walking away. The departing silhouette must still be visible (bg_vis ≥ 0.5).
6. **CAM-PERP** — a composition preference for the side-on high five. Fix it on its own shot; never trade eyes for it.

Anime staging reason: after the parting, the camera stays with the one who cries and faces her. The one who leaves is read from behind, walking away. That back view is the image of departure. Losing the departing figure entirely is worse than seeing the back, so visibility stays required and front-facing does not.

### (c) Crier framing
Frame on the crier's eyes as the anchor, and keep Dark in frame as the smaller departing figure, as in the kf_05 target and the approved ending. Not a single that crops Dark out, and not a two-shot that gives both faces equal weight. Dark's face is not required in the last shot.

### Locked items and tear rule
- Characters, looks and canyon unchanged. No staging rotation.
- Ending unchanged: crying Shadow facing camera, Dark walking away, held to the end, no wide, look-back or wave.
- Tears: the camera stays in front of Shadow, eye line in the upper third, so the lower-lid rim and the tear start stay in frame. The fix does not raise the camera above the eyes or crop the lower lid. Tears still start at the lower-lid rim and never cover the iris. CAM-EYES remains the top priority, so this rule is not traded away.

## Missing data
- Standing shoulder heights (shZ) and acromion sockets for Dark, Shadow, Manny and E.
- E's upper-arm / forearm / hand split.
- Per-frame actor positions, camera position and the definition text of the CAM-FRONT angle and bg_vis fields. Without the tracks, the side offset that clears the 26 hidden frames cannot be solved numerically.
- The contact sheet has no rendered frame and no readable scale, so the pixel scale uses the kf_02 target (Shadow 93.8 % of frame height).
- The farewell run's measured shoulder elevation at the pat contact is not in the inputs; the request states only that the pat sits at its elevation cap, and the manifest lists ARM-ELEV-01 FAIL ×14 without frames.

## Core-goal alignment
- The pat rule is general: lift = 0.25 × the patter's own forearm, split 75 % elbow / 25 % wrist, shoulder frozen, with the v47 stance and the deltoid fallback driven by measured shZ and R. No actor names and no per-pair constants. Checked on short-arm-on-tall-partner and the reverse: the lift scales with the patter's forearm (4.51–6.80 cm) and clears 12 px in every row.
- The camera priority is general for any two-person scene: the beat's emotional subject keeps its eyes; contact and face readability come next; a departing actor may be seen from behind if still visible; perpendicular framing is last. It uses beat role (crier, contact, departing), not character identity.
- Both remain GENERAL-UNPROVEN until the same rules run across the cross-body sweep under one stamped version.
