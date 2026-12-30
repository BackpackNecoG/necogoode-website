— Grok (2026-12-30T04:05:02Z)

# Round 10 (v20) — Why CR01 Feels Choppy & Blocky

## Independent Frame-by-Frame Measurement (`CR01_v15r7_2153.mp4`)
- **Video**: 1280×720, 24 fps, 291 frames (12.125 s). All pixel displacements below are normalized to **1080p** (`× 1.5`).
- **Held-frame verification**: **171 / 290 pairs held (58.97%)**, **120 distinct drawings**: `1f × 6` (`f55, f84, f116, f137, f155, f160`), `2f × 87`, `3f × 19`, `4–14f × 8` (`4f × 5`, `7f × 1` at `f92–98`, `13f × 1` at `f164–176`, `14f × 1` at `f60–73`). Matches Claude's counts exactly.
- **Camera vs character motion (71 continuous non-cut steps)**:
  - Camera moved on **67 / 71** continuous steps (**94.4%**) and was frozen on 100% of held character frames (D2 lock).
  - **Camera step (1080p)**: median **30.1 px/step** (moving median **31.2 px/step**), p90 **83.7 px/step**, max **112.5 px/step** (`f102→f103`).
  - **Character centroid step (1080p, camera-compensated)**: median **36.6 px/step**, p90 **138.1 px/step**, max **367.6 px/step**; median silhouette IoU **0.447** (p10 **0.032**).
- **The 9 biggest frame-to-frame jumps (ranked by MAD) — ALL 9 are camera events**:
  1. `f198→f199` (8.25 s, MAD 72.6): camera pan/orbit whiplash flinging Shadow off the right edge.
  2. `f196→f197` (8.17 s, MAD 67.9): **180° line-crossing cut** (Dark/Shadow swap screen left↔right).
  3. `f224→f225` (9.33 s, MAD 61.4): **camera clips inside mesa rock** (`f224` solid brown wall) then snaps out.
  4. `f054→f055` (2.25 s, MAD 59.7): hard camera cut (tight OTS → wide 2-shot).
  5. `f047→f048` (1.96 s, MAD 59.1): hard camera cut (wide approach → tight OTS).
  6. `f163→f164` (6.79 s, MAD 53.3): hard camera cut into a **13-frame dead impact freeze** (`f164–f176`).
  7. `f178→f179` (7.42 s, MAD 52.2): abrupt lateral camera snap over a nearly static pose.
  8. `f098→f099` (4.08 s, MAD 50.2): hard camera cut (medium → close 2-shot).
  9. `f176→f177` (7.33 s, MAD 49.0): hard camera cut exiting the 13f freeze.
- **Fighters out of frame**: **85 / 291 frames (29.2% of runtime)** from `f201` (8.33 s) to `f291` (12.08 s) show **zero fighters** (< 400 navy/hair px), staring at/inside mesa rock.

---

## 1. Camera Timing in DBS TV & Implementable Rule
*(Lenses: Anime Animation Director + Layout & Cinematography + 3D-Anime Pipeline)*

- **Source honesty**: I could not verify specific *Dragon Ball Super* episode numbers from primary frame-by-frame camera-timing breakdowns in this run, so I will not invent episode numbers.
- **Standard TV-anime compositing (*satsuei*) practice**: Camera pans, trucks, slides, and follow-cameras are executed in compositing **on 1s (24 fps)** over character cels held **on 2s or 3s**, because sliding a background painting or camera layer at 24 fps costs zero extra drawings and avoids full-frame strobe/judder (verified reference: Anime & Manga Stack Exchange production breakdown, https://anime.stackexchange.com/questions/15567/what-does-it-mean-for-animation-to-be-done-on-ones-or-on-twos). The exception is **impact beats**: the camera holds on the contact flash and applies **stepped camera shake on 2s** during hit-stop so blows feel heavy rather than floaty.
- **Implementable Camera Timing RULE**:
  - **Move on 1s (24 fps)**: All continuous pans, trucks, dollies, and follow-cameras. Require **4–6f (167–250 ms) S-curve ease-in and ease-out**, cap continuous background speed at **≤ 18 px/frame at 1080p** (≤ 36 px/frame only on whip-pans paired with speedlines), and forbid unmotivated continuous 3D orbit (prefer planar pan/truck/push-in).
  - **Hold (0 px/frame)**: During anticipation holds (2–3f), taunt/idle beats, and the first **1–2f of a heavy contact flash** before shake begins.
  - **Step on 2s (12 Hz)**: **Only** for impact camera shake (damped 2-frame stepped impulses, **12–28 px at 1080p**, decaying 50% every 2f over 4–8f) and intentional 2f punch-in zoom snaps on heavy hits.

---

## 2. Top 3 Causes of "Choppy / Blocky" in CR01 (Ranked by Measured Impact)

### #1 — Camera Stepped on 2s/3s with Huge Un-Eased Jumps (D2 Camera Clause)
*(Lenses: Layout & Cinematography + 3D-Anime Pipeline + UE 5.8 Tech Artist)*
- **Measured impact**: 94.4% of continuous steps move the camera at median **30.1 px/step**, p90 **83.7 px/step**, max **112.5 px/step** at 1080p, strobing 100% of the canyon background at 8–12 Hz. Shot 1 (`f002–f023`) steps at a flat linear 31–60 px/step (`CV = 0.22`) with no ease-in/out; all 9 top MAD jumps are camera events.
- **ENGINE RULE**: Decouple Sequencer/camera evaluation from the character stepped-pose clock — evaluate continuous camera moves on **1s (24 fps)** with **4–6f S-curve ease-in/out**, cap continuous speed at **≤ 18 px/frame (1080p)** (≤ 36 px/frame whip-pan), disallow mid-shot orbit snaps, and limit 2s camera stepping strictly to damped impact shake.
- **Numeric acceptance test**: During active non-cut camera moves, camera updates on ≥ 95% of frames (1s); p90 background step ≤ 18 px/frame at 1080p and 0 non-cut steps > 36 px/frame; first/last 4 frames of every camera move have speed ≤ 40% of move peak.

### #2 — Linear, Un-Eased Key-Pose Spacing Missing Anticipation, Arcs, Smears & Live Holds
*(Lenses: Anime Animation Director + 3D-Anime Pipeline)*
- **Measured impact**: Travel and exchange shots (`f002–f023`, `CV = 0.22`; `f155–f161`, `CV = 0.14`) use flat linear spacing. In the `f129–f141` strike exchange, fighters snap from stiff upright guard directly into overhead contact (`f135–f138`) with **0 frames of reverse-coil anticipation**, **0 smear/stretch drawing** on the 1f launch (`f137`), straight-line limb paths, and low pose continuity (median camera-compensated IoU **0.447**, p10 **0.032**). Two holds (**14f** at `f60–73` and **13f** at `f164–176`) are dead freezes that exceed D2's 5–8f finisher cap.
- **ENGINE RULE**: Author/solve every action beat with 5 mandatory anime spacing rules: (a) **anticipation** = 2–4f reverse windup moving ≥ 12% of strike travel opposite the launch vector; (b) **curved arcs** = minimum arc sagitta ≥ 10% of chord length on every limb swing/dodge; (c) **smear/stretch drawing** = 1–2f authored smear mesh or silhouette stretch whenever a limb/body steps > 90 px at 1080p; (d) **ease-in/out** = first and last drawing steps of a beat ≤ 40% of peak step; (e) **live holds capped to D2** (light 2f, heavy 3–5f, finisher 5–8f) with hair/skirt settle + 2s impact shake so no hold > 3f is a dead freeze.
- **Numeric acceptance test**: 100% of strikes show ≥ 2f opposite-sign velocity anticipation before launch; ≥ 90% of limb trajectories have arc curvature ratio ≥ 0.10; 100% of limb steps > 90 px (1080p) display a smear/stretch drawing; 0 impact holds > 8f and 0 dead-frozen holds > 3f without shake or secondary motion.

### #3 — Camera Framing, 180° Continuity & Rock-Collision Breakdown (D4 Violation)
*(Lenses: Layout & Cinematography + UE 5.8 Tech Artist)*
- **Measured impact**: **85 / 291 frames (29.2% of the entire clip, `f201–f291`, 8.33–12.08 s)** show **zero fighters** while the camera clips inside the mesa (`f224` solid rock wall), triggered by a **180° line-crossing cut** at `f196→f197` (8.17 s) and a framing-breaking pan snap at `f198→f199` (8.25 s).
- **ENGINE RULE**: Run D4 hard-reject framing + UE 5.8 camera sphere-sweep collision (**≥ 60 cm clearance** from all canyon meshes) on **every frame including knockback/crash beats**; enforce 180° screen-side lock unless an explicit neutral/establishing cut resets the axis; keep active fighter(s) inside the central 80% safe zone.
- **Numeric acceptance test**: **0%** of fight frames with zero fighters visible (down from 29.2%); **0** frames with camera-to-mesh clearance < 60 cm; **0** unmotivated 180° fighter-swap cuts; ≥ 95% of action frames keep active fighter centroid(s) inside the central 80% safe box.

---

## 3. Proposed Reversal of D2's Camera Clause (Variant B)
- **Stance: AGREE** — adopt **Variant B** (camera on **1s** with eased moves; characters stay on **2s/3s**).
- **Reason**: Stepping a 3D camera at 30–112 px/step on 2s/3s is the single largest driver of "choppy/slideshow" perception in CR01 and contradicts standard TV-anime *satsuei* practice, where smooth 1s camera slides carry held 2s/3s character drawings cleanly.
- **Conditions (3)**:
  1. **Impact hold + 2s shake**: Hold the base camera trajectory for 1–2f on heavy contact flashes, then apply **impact shake on 2s (12 Hz)** (damped 12–28 px at 1080p over 4–8f).
  2. **Speed & ease discipline**: Mandatory **4–6f S-curve ease-in/out** and **≤ 18 px/frame at 1080p** (≤ 36 px/frame whip-pan), with planar 2D-style staging (no unmotivated continuous 3D orbits).
  3. **Contact-lock ceiling**: During held contact drawings, base camera drift must stay **≤ 4 px/frame at 1080p** unless executing an intentional eased push-in/pull-back centered on the contact point.

FINAL
