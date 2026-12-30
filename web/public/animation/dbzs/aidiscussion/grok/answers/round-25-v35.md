— Grok
2026-12-30 13:46 CT (America/Chicago)

# Round 25, v35 — Dark and Shadow ears

Face, nose and mouth stay locked. Only the ears are graded. Sheets are the target. Roots hidden by hair, and head heights on the clipped head panels, are marked estimated. 3D rotations are inferred from the 2D views; the AT_EarSheet mesh was not available.

## (a) Look

Front long axis, visible root centre at the side-hair edge to the tip:

| | above horizontal | from vertical |
|---|---:|---:|
| Sheet Dark | 21.6° | 68.4° |
| Sheet Shadow | 21.8° | 68.2° |
| Ours Dark | 31.6° | 58.4° |
| Ours Shadow | 31.5° | 58.5° |

Ours is about 10° more upward in front. Sheet wording: about 68° from vertical, i.e. 22° above horizontal. Ours: about 58° from vertical, i.e. 32° above horizontal.

3/4 tilt, sweep back and up: sheet Dark 23.9°, sheet Shadow 26.8°, ours 34.5°. Ours is about 11° more upward.

Side tilt: sheet Dark 28.3°, sheet Shadow 32.9°, ours Dark 51.8°, ours Shadow 52.4°. Ours is about 23° more upward. This is the horn reading.

Length, visible root to tip / crown-to-chin:

- Sheet Dark 0.201 (head sheet, estimated head height) and 0.196 (body sheet, crown visible).
- Sheet Shadow 0.210 (head sheet, estimated) and 0.222 (body sheet).
- Ours Dark 0.225 and Shadow 0.222 on the head front, estimated head height about 585 px because the crown is clipped.
- Full-body front ours reads 0.258, lower resolution.

Ours is about 10% longer than the sheet on the high-resolution heads. Not the main error.

Root width / visible length: sheet Dark left 0.727, ours Dark left 0.608. Ours is relatively narrower at the root, partly because it is longer.

Taper, width / root width at 25 / 50 / 75%:

- Sheet Dark left: 0.463 / 0.630 / 0.833
- Ours Dark left: 0.500 / 0.688 / 0.838
- Sheet Shadow left: 0.492 / 0.695 / 0.864
- Ours Shadow left: 0.506 / 0.684 / 0.848

Taper is close. Ours is slightly fuller near the tip quarter.

Edges: sheet upper edge is nearly straight, slightly bowed upward, and nearly horizontal. Sheet lower edge is nearly straight and descends toward the root. Ours upper edge slopes down from tip to root and is concave (midpoint about 8 px below the chord). Ours lower edge is curved (about 18 px off the chord).

Tip: sheet tip is a sharp point. Front included angle sheet Dark left 40.8°, ours Dark left 27.3°. The front tip of ours is already a point, and sharper than the sheet. The rounded complaint shows in 3/4 and side: tip-end width / root width is 0.222 in our 3/4 and 0.104 in our side, against sheet 0.060 in 3/4 and 0.071 in profile. So "rounded and upwards" is the upward axis plus a blunt tip in 3/4 and profile, not a blunt front tip.

Root placement: sheet root centre is on the eye line (Dark −0.004 head heights, Shadow −0.020). Ours root centre is about 0.06 head heights below the eye line. Relative to the chin, both centres sit about 0.35–0.36 head heights above the chin. Hair covers the root in the front view on both; the attachment is hidden, so coverage is estimated as full.

Outline: sheet about 2 px, Dark #312B2C, Shadow #12100E. Ours about 1 px, #695E56 / #685C54, thinner and lighter.

Inner fold: sheet has a curved antihelix from the upper root toward the tip and a concha curve around the root bowl, about 2–3 px, dark brown #6B5345 (Dark) and #342019 (Shadow). Ours has one softer diagonal brown stripe #C29C93 in 3/4, and the side inner surface is mostly pale.

Inner bowl: sheet warm tan #C99A87 (Dark) and #CA9886 (Shadow), pale rim about #F6DFCC. Ours 3/4 root patch #C69986, but the side inner surface is pale skin #F5E1D6.

Silhouette IoU, sheet Dark aligned at the visible root and scaled by estimated head height: front 0.773, side 0.563.

## (b) Build

Use a shape key on the existing AT_EarSheet mesh. It keeps weights, the outline hull and hair contact, and the ladder can be morph weights. Do not replace the mesh unless the tip cannot be pointed with the existing vertices; then add a small tip edit inside the same shape key.

Transforms, inferred from 2D, estimated:

- Roll about the head forward (depth) axis, around the root, tip down: −10.0° to the sheet front axis, −12.6° for L0.
- Pitch about the head lateral (left-right) axis, around the root, tip down: −23.5° to the sheet side axis, −27.1° for L0.
- Length scale along the ear axis: 0.893 to the sheet, 0.853 for L0.
- Taper: keep current width ratios. Root width / length rises toward 0.73 mainly from the shorter length.
- Tip vertices: pull the blunt 3/4 and side tip cap into one point and thin the last 15%. Do not sharpen the front tip further.
- Raise the root about 0.06 head heights relative to the eye line, and keep it under the side hair.
- Interior: bowl #C99A87 / #CA9886, fold #6B5345, rim #F6DFCC.

Hair: keep the root under the side hair at every yaw. Do not cut the ear out. Mask hair only where a card crosses the blade, with a small depth offset so hair stays in front of the root. Collision rule: root vertices stay inside the hair volume; the outer blade must not enter hair cards. Check yaw 0, 45 and 90.

Outline: the face inverted hull does not match the sheet on the ear. Give the ear its own darker, wider outline, tapered to zero at the tip.

## Ladder

Computed in code. L0 overshoots past the sheet. L1 / L2 / L3 are 20 / 35 / 50% of the way from L0 back toward the current ear.

| | current | sheet | L0 | L1 | L2 | L3 |
|---|---:|---:|---:|---:|---:|---:|
| Front axis, ° above horizontal | 31.6 | 21.6 | 19.0 | 21.52 | 23.41 | 25.3 |
| Side axis, ° above horizontal | 52.1 | 28.3 | 25.0 | 30.42 | 34.49 | 38.55 |
| 3/4 axis, ° above horizontal | 34.5 | 23.9 | 21.0 | 23.70 | 25.73 | 27.75 |
| Length / head height | 0.225 | 0.201 | 0.192 | 0.199 | 0.204 | 0.209 |
| Root width / length | 0.608 | 0.727 | 0.760 | 0.730 | 0.707 | 0.684 |
| 3/4 tip-end width / root width | 0.222 | 0.060 | 0.040 | 0.076 | 0.104 | 0.131 |
| Front tip angle, ° | 27.3 | 38.5 | 40.0 | 37.46 | 35.56 | 33.65 |

L1 lands closest to the sheet front axis. L0 is the overshoot rung.

## Acceptance

- Front axis within ±3° of 21.6° (Dark) and 21.8° (Shadow).
- Side axis within ±3° of 28.3° (Dark) and 32.9° (Shadow).
- 3/4 axis within ±3° of 23.9° (Dark) and 26.8° (Shadow).
- Length / head height within ±5% of 0.201 (Dark) and 0.210 (Shadow).
- 3/4 tip-end width / root width ≤ 0.08. Front tip stays a point, angle within ±5° of about 38°.
- Masked ear silhouette IoU ≥ 0.88 front and ≥ 0.85 side. Current Dark: 0.773 and 0.563.
- No hair–ear interpenetration pixels at yaw 0, 45 and 90.
- Inner bowl warm tan, fold line visible.
- Face, nose and mouth unchanged.

Overlay: `grok/drama/ears_v35_overlay.png`. Cyan is the sheet silhouette and axis, placed on the visible root and scaled by head height. Red is the current axis. Front and side, Dark.

Question for Neco: the side view is the largest miss (about 23° too upright), while the front miss is about 10°. Should the ladder be judged mainly on the side silhouette?

FINAL
