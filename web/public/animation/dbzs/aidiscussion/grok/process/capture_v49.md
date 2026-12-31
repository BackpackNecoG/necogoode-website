# Reference Data & Capture Specification — v49 (Round 39)

**Author:** Grok  
**Timestamp:** 2026-12-31T15:19:24.057Z  
**Scope:** Settling provisional v48 Library Accuracy Standard thresholds, evaluating open-source Video→3D tools, separating Cross / Hook / Sidestep-Fade-Whip, generating & auditing AI reference clips, and defining B1 (Dash / Dodge / Acrobatic) and B2 (Library Re-sourcing).

---

## 1. Filming vs. Public Video (and Practical Licensing Guidance)

**Verdict:** **Neco filming controlled two-phone takes is strictly better** as the primary measurement source for the Library Accuracy Standard. Public video should be used only for visual variety or human-eye study, not as a primary tracked measurement source.

| Criterion | Two-Phone Self-Capture (Neco) | Public Video (Pexels / YouTube) |
|---|---|---|
| 3D Depth & Foot Contact | True stereo triangulation -> zero monocular depth drift / foot skate | Monocular guessing -> 37/40 Pexels clips had baked-in foot slide |
| Frame Rate & Shutter | Controlled 120–240 fps, ≤ 1/1000 s (zero fist blur) | Usually 24–30 fps, blurry fast punches |
| Metric World Scale | Exact checkerboard + known H, L, W_s (< 1% error) | Unknown focal length, unknown subject height |
| Ownership & Licensing | 100% first-party, zero ambiguity | Mixed licenses / ToS restrictions |

### Practical Public Video Licensing Guidance *(not formal legal advice)*
- **Creative Commons & Stock (Pexels/Pixabay):** **CC0** and **CC-BY 4.0** allow downloading, derivative motion extraction, and commercial or non-commercial use (CC-BY requires attribution; **CC-BY-NC** prohibits commercial use; **CC-BY-ND** prohibits derivatives). Stock platforms like Pexels/Pixabay allow broad creative use, though automated scraping or redistributing raw stock as a standalone dataset can violate platform terms.
- **YouTube & Broadcast Footage:** YouTube's Terms of Service generally prohibit downloading videos without an explicit download button or written permission, even when publicly viewable.
- **Fair Use Is Uncertain:** Relying on US fair use (or international equivalents) to extract reusable 3D motion library assets from copyrighted fight footage is legally uncertain and fact-specific. Treat unlicensed third-party footage as human-eye visual study only.

---

## 2. Minimum Two-Phone Capture Specification (for Neco)

Designed specifically to settle the provisional v48 thresholds: `CROSS-03` (`0.08 L` vs `0.15 R`), `CROSS-11` (`0.04 H` vs `0.08 H`), peak wrist speed, head-response latency/angle, and cheek/pad compression.

- **Cameras (2 phones on fixed tripods, AE/AF locked, digital stabilization OFF, 1x main lens ~24–26 mm equiv):**
  - **Cam A (Side 90°):** Perpendicular to the punch line, height `~0.85 H` (`~1.45–1.55 m`), distance `3.0–3.5 m` (full body head-to-toe + `≥ 0.3 H` margin).
  - **Cam B (Oblique 30°–45° off punching line):** Same height & distance, forming a `45°–60°` stereo baseline with Cam A (optimal for Pose2Sim triangulation and resolving lateral deviation `CROSS-03`).
  - *Optional visual pass:* Front 0° over receiver's shoulder (staging check only; too occluded for primary stereo).
- **Frame Rate, Shutter & Lighting:**
  - **120 fps minimum (240 fps preferred):** At `10 m/s`, a fist travels `41.7 cm/frame` at 24 fps, `8.3 cm/frame` at 120 fps, and `4.2 cm/frame` at 240 fps.
  - **Shutter ≤ 1/1000 s** (1/2000 s outdoors) to freeze closed-fist contours for HaMeR.
  - **Flicker-free lighting:** Open outdoor shade or DC/flicker-free LED panels (avoid 60 Hz AC room bulbs, which band at 120–240 fps).
- **Synchronization:** Loud, crisp clap (hands or clapperboard) visible in **both** camera views at the **start and end** of every take (audio spike sync `< 1 ms` + visual frame check + drift check).
- **Calibration & Scale:**
  - Sweep a rigid printed checkerboard (`9×6` inner corners, `60–80 mm` squares on foamcore) slowly through the full capture volume for 15 s visible to both cameras without moving tripods.
  - Film a `1.00 m` ruler/tape on the floor along the punch line for 3 s, and measure subject height `H`, arm length `L` (acromion to 3rd MCP), shoulder width `W_s`, and head radius `R`.
- **Clothing & Scene:** Fitted matte solid-color athletic wear contrasting with a plain uncluttered background; barefoot or flat shoes with visible ankle/heel.
- **Moves, Reps & Takes:**
  1. *Solo shadowboxing (no occlusion; settles CROSS-03, CROSS-11, speed):* 5 full-speed + 3 half-speed right crosses; 5 right hooks (90° bent elbow); 5 left jabs; 3 sidestep-fade-whips (0438-style).
  2. *Focus mitt / heavy bag at jaw height (settles deceleration & wrist rigidity):* 5 right crosses, 5 right hooks.
  3. *Controlled light-contact two-person spar (settles head-response delay/angle & safe cheek touch):* 3–5 light-contact touches each for cross and hook (safety first — controlled contact or cheek-level mitt).
- **Metadata (`session.json`):** date/time, phone models, focal length, fps, shutter, resolution, `H / L / W_s / R`, camera positions, calibration clip, start/end clap frames, take manifest.

---

## 3. Open-Source Video → 3D Body & Hand Tools (Verified Directly on GitHub)

| Tool | Repo | Verified License | Maintained | Multi-Person | Outputs | Failure Modes | Validation Check |
|---|---|---|---|---|---|---|---|
| **Pose2Sim** *(Primary 2-phone pick)* | [perfanalytics/pose2sim](https://github.com/perfanalytics/pose2sim) | **BSD-3-Clause** | Active (pushed 2026-12-20) | **Yes** (built-in cross-cam association) | 3D triangulated RTMPose keypoints + OpenSim full-body 3D joint angles (`.trc`, `.mot`) | Hands need RTMPose-WholeBody or HaMeR pairing; bad baseline (<30°/>150°) hurts depth | Reprojection error `< 5 px`; 1.00 m scale error `< 1%`; bone-length std `< 1%` |
| **HaMeR** *(Hand companion)* | [geopavlakos/hamer](https://github.com/geopavlakos/hamer) | **MIT** *(code; MANO model separate)* | Maintained (pushed 2026-02-07) | Yes (per-hand crop) | 3D MANO articulated hand pose + 21 3D hand joints | Fails on motion blur (`<1/1000 s`) or small hand crops (`<60 px`) | Fingertip-to-palm distance on calibration fist vs open-hand frames |
| **GVHMR** *(Best 1-phone fallback)* | [zju3dv/GVHMR](https://github.com/zju3dv/GVHMR) | **GVHMR PRL v1.0** *(royalty-free w/ registration; SMPL/SMPL-X weights separate)* | Active (pushed 2026-12-14) | No (needs external crop/track) | World-grounded SMPL/SMPL-X body pose + root translation | Monocular occlusion depth drift; no articulated fingers on base SMPL | Cross-check vs Pose2Sim on same take; stance foot-slide `≤ 0.02 H/s` |
| **FreeMoCap** | [freemocap/freemocap](https://github.com/freemocap/freemocap) | **AGPL-3.0** *(copyleft)* | Active (pushed 2026-12-29) | No (single-person focus) | Triangulated 3D MediaPipe Holistic (body+hands+face), Blender export | AGPL-3.0 restriction for commercial services; MediaPipe drops fast punches more than RTMPose | Bone-length variance `< 3%` and reprojection residuals |
| **WHAM** *(Skip)* | [yohanshin/WHAM](https://github.com/yohanshin/WHAM) | **MIT** *(SMPL separate)* | **Stale** (pushed 2024-04-18) | No | Monocular world-grounded SMPL | Superseded by GVHMR; higher drift/foot skate | Skip |
| **Sapiens** *(NC only)* | [facebookresearch/sapiens](https://github.com/facebookresearch/sapiens) | **CC-BY-NC-4.0** *(Non-Commercial)* | Active (pushed 2026-12-22) | Yes | High-res 2D whole-body/hand keypoints & depth | Non-commercial license blocks commercial engine use; 2D/2.5D only | Research cross-check only |

**Recommended Stack:** **Pose2Sim (BSD-3-Clause)** on Neco's 2-phone capture for world-grounded 3D body + **HaMeR (MIT)** on high-shutter fist crops for `CROSS-09` finger/thumb verification.

---

## 4. Three Separate Library Entries: Cross vs. Hook vs. Sidestep-Fade-Whip

All criteria scale proportionally to subject standing height `H`, arm length `L` (acromion→3rd MCP), shoulder width `W_s`, and head radius `R`.

### 4.1 `strike.hand.cross` (Straight Right Cross)
- **Definition:** Rear-hand straight linear punch fired from chin guard along the shoulder→target axis via rear-foot pivot, hip yaw, shoulder yaw, and monotonic elbow extension.
- **Criteria:** Elbow interior `155°–178°` at contact (monotonic from `~50°–80°`, `CROSS-02`); lateral deviation `≤ 0.08 L` (provisional `CROSS-03`); vertical wrist dip `≤ 0.04 H` (provisional `CROSS-11`); peak wrist speed `≥ 3.5 H/s` (target `4.5–6.0 H/s`, `~8–10.5 m/s` at `H = 1.78 m`); hip-shoulder separation `+5°..+25°`; closed fist (`CROSS-09`).
- **Sources:** Walilko et al. 2005 ([PMC1725037](https://pmc.ncbi.nlm.nih.gov/articles/PMC1725037/)), Dinu & Louis 2020 ([PMID 33345181](https://pubmed.ncbi.nlm.nih.gov/33345181/)), [Wikipedia: Cross (boxing)](https://en.wikipedia.org/wiki/Cross_(boxing)).

### 4.2 `strike.hand.hook` (Right Hook)
- **Definition:** Horizontal arcing punch sweeping laterally across the target's jaw/cheek with elbow held flexed near `90°` and forearm roughly horizontal, driven by trunk/hip rotation.
- **Criteria:** Elbow interior `70°–115°` throughout swing and at contact (never hyper-extends `> 130°`); deliberate lateral arc deviation `0.25–0.55 L` curving inward; forearm levelness `|z_wrist - z_elbow| ≤ 0.06 H`; vertical wrist dip `≤ 0.06 H`; trunk yaw delta `≥ 35°`; closed fist.
- **Sources:** [Wikipedia: Hook (boxing)](https://en.wikipedia.org/wiki/Hook_(boxing)), Dinu & Louis 2020 ([PMID 33345181](https://pubmed.ncbi.nlm.nih.gov/33345181/)).

### 4.3 `strike.hand.sidestep_fade_whip` (0438 / 0036 Family)
- **Definition:** Evasive lateral/back-diagonal step combined with a low-dropped, mid-flexed whipping counter-strike with minimal hip-shoulder torque separation.
- **Criteria:** Root evasive travel `≥ 0.15 H`; wrist dip `≥ 0.10 H` below shoulder; elbow interior `105°–135°` at contact; lateral deviation `≥ 0.30 L`; `|hip-shoulder separation| ≤ 5°`.
- **Source:** Internal v48 audit (`PUNCH_KINETICS_v48.md` run `0438`, `MERGED_punch_plan_v48.md`).

### 4.4 Which of the Three Is Our Mutual Strike (`2319` / `0459`)? — Verified Numbers
Using Dark's `H = 1.777 m`, `L ≈ 0.68 m` (`0.08 L ≈ 0.054 m`, `0.04 H ≈ 0.071 m`) from `PUNCH_KINETICS_v48.md`:

| Run / Attacker | Contact Frame | Peak Speed | Max Lateral Offset | Min Wrist Dip | Max Elbow / At Contact | Sep at Contact | Classification |
|---|---|---|---|---|---|---|---|
| `2319` A → B | f41 | 6.39 m/s (3.60 H/s) | **0.260 m (0.38 L, 4.8× limit)** | **-0.220 m (-0.124 H, 3.1× limit)** | **177°** / 177° | +14° | Corrupted Cross Hybrid |
| `2319` B → A | f41 | 3.95 m/s (2.22 H/s) | **0.251 m (0.37 L)** | **-0.208 m (-0.117 H)** | **177°** / 128° | +4° | Corrupted Cross Hybrid |
| `0459` A → B | f42 | 8.84 m/s (4.97 H/s) | **0.358 m (0.53 L, 6.6× limit)** | **-0.215 m (-0.121 H)** | **177°** / 163° | +5° | Corrupted Cross Hybrid |
| `0459` B → A | f42 | 6.60 m/s (3.71 H/s) | **0.410 m (0.60 L)** | **-0.317 m (-0.178 H)** | 106° / 86° | +13° | Low-dipped Arm Collision (hit forearm) |
| `0438` A → B | f42 | 6.27 m/s (3.53 H/s) | 0.280 m (0.41 L) | -0.232 m (-0.131 H) | 121° / 121° | +2° | `sidestep_fade_whip` |

**Verdict:** Our mutual strike (`2319`/`0459`) is **neither a clean cross nor a clean hook**. Its source clip (`0076_punch`) was straight (`0.98/0.93` per v48 engine audit), but engine retarget/blend stages bent it into a low-dipped wide arc that fails `CROSS-03` by 4.8×–6.6× and `CROSS-11` by 3.1× while still hyper-extending the elbow to `177°` (disqualifying a hook). The fix is in the engine stages, not re-labeling `0076` as a hook.

---

## 5. AI Reference Clips of Dark & Shadow (Honest Inspection Report)

- **Tool:** Grok Imagine (`bot/media` `generateVideo`, `480p`, `16:9`, `24 fps`, `3.04 s` / `73 frames`, reference image `dark_shadow_v17e_turnaround.jpg`).
- **Total generated:** 9 clips (6 initial + 3 targeted retries). Every clip was extracted with `ffmpeg` and visually inspected frame-by-frame.
- **Labeling:** Every committed clip filename is prefixed `ai_ref_not_engine_` and every contact sheet carries the banner **`AI REFERENCE - NOT ENGINE OUTPUT - NOT A MEASUREMENT SOURCE`**.

| Move & Camera | Result | Committed Paths (under `grok/reference/`) | Honest Visual Audit |
|---|---|---|---|
| **Cross — Side 90°** | **PASS** | `ai_ref_not_engine_cross_side90.mp4` (456 KB) + `_sheet.jpg` (139 KB, f18–f53 every frame) | Straight closed-fist right cross, clear head snap, linear retraction. Minor: slight zoom-out f15–f24, hold f27–f41. |
| **Cross — Front 0° (over shoulder)** | **PASS (v2)** | `ai_ref_not_engine_cross_front0.mp4` (521 KB) + `_sheet.jpg` (163 KB, f24–f59 every frame) | Unbroken OTS shot (v1 failed w/ hard cut); straight closed-fist cross along camera line, head jerk, clean retraction. Minor: zoom-in + hold f30–f54. |
| **Cross — 30° off-line** | **PASS** | `ai_ref_not_engine_cross_30deg.mp4` (496 KB) + `_sheet.jpg` (151 KB, f24–f59 every frame) | Clean hip/shoulder turn, dead-straight level closed-fist cross, crisp retraction. Minor: angle closer to ~70–80° than 30°. |
| **Hook — Side 90°** | **FAIL (0/2)** | *Not committed* | Both v1 & v2 collapsed the 90° bent-elbow hook into a straight-arm extension (`~170–180°`). |
| **Hook — Front 0°** | **FAIL (0/1)** | *Not committed* | Broken spatial layout (Shadow stood behind Dark) + straight-arm poke. |
| **Hook — 30° off-line** | **FAIL (0/2)** | *Not committed* | v1 punched away from Shadow then flipped; v2 collapsed into a straight-arm punch at f39–f45. |

**Key empirical takeaway:** Video diffusion succeeded on **3/3 straight right cross angles** (after 1 retry on OTS front-0°) and **0/5 right hook attempts**, systematically collapsing bent-elbow horizontal hooks into straight punches.

---

## 6. What AI Clips CAN and CANNOT Serve As (and Scoring Protocol)

- **CAN serve as:** Visual staging, framing, silhouette clarity, and 24 fps anime impact-beat moodboards.
- **CANNOT serve as:** Measurement sources for joint angles, speeds, trajectories, thresholds, or pose-tracking inputs (empirically proven by 0/5 hook failure, zoom drift, and extended-arm holds).
- **Combining AI + Real Footage + v48 Biomechanics:**
  1. *Tier 1 — Hard Numeric Gates:* v48 biomechanics + Neco's 2-phone Pose2Sim capture settle all metric pass/fail thresholds.
  2. *Tier 2 — Real Kinematics & Structural Checks:* 2-phone capture + Kimodo/optical mocap drive skeletal motion; zero foot-slide, zero penetration, closed fists.
  3. *Tier 3 — Readability Rubric:* AI clips sit beside real footage ONLY for human/VLM side-by-side readability grading (1–5: *"does this read as a crisp cross from 90°/30°/0° at 24 fps?"*) — never as pixel/keypoint L2 ground truth.

---

## 7. Core-Goal Alignment (a–d)

- **(a) Measurable standard:** Body-scaled (`H, L, W_s, R`) thresholds settled by metric 2-phone Pose2Sim captures.
- **(b) Cross-character generalization:** Body-proportional gates apply identically to Dark, Shadow, Manny, and Hana.
- **(c) No-AI-on-frames:** AI reference clips are strictly quarantined in `grok/reference/` as non-engine moodboards and never touch the render or tracking pipeline.
- **(d) Practical solo iteration:** One 15-minute two-phone capture session costs `$0` and resolves every provisional v48 threshold.

---

## B1. Identity Criteria for Additional Move Families

- **DASH (`locomotion.dash`):** Peak pelvis speed `≥ 1.8 H/s` (target `2.0–3.2 H/s`); stance-foot slide `≤ 0.02 H/s` while grounded; torso lean `15°–35°` toward travel; clean lead-foot plant dropping pelvis speed `≥ 50%` within `0.15 s`. *Canary:* `0.6 H` forward dash to guard stop across Dark + Manny with zero skate.
- **DODGE (`defense.dodge.{slip,bob_weave,sidestep,backstep}`):**
  - *Slip:* lateral head shift `≥ 1.5 R` in `0.15–0.30 s`, both feet planted (`≤ 0.02 H/s` slide).
  - *Bob-and-weave:* vertical head drop `≥ 0.15 H` + lateral U-arc `≥ 1.5 R` via knee flexion (not waist collapse).
  - *Sidestep / Backstep:* root displacement `≥ 0.20 H` in `0.20–0.35 s` with clean single-step transfer.
  - *All dodges:* guard hands stay `≥ 0.70 H`. *Canary:* slip outside straight cross with `≥ 0.5 R` fist clearance and zero skate.
- **ACROBATIC (`acrobatic.{flip,cartwheel,aerial}`):** Airborne clearance both feet `≥ 0.08 H` (flip/aerial); inversion `pelvis_up · world_up < -0.5` at apex; ballistic gravity during flight `a_z = -9.81 m/s² ± 15%`; landing knee flexion `≥ 25°`, zero floor penetration, post-plant foot slide `≤ 0.02 H/s`. *Canary:* aerial/backflip across Dark + Manny verifying parabolic CoM curve.

---

## B2. Re-Sourcing Recommendation for the Pose-Tracked Library

Given the solo-sweep failure (**0/40 generalizing across Dark+Manny, 37/40 foot-slide baked into source clips, 29/40 joint-law violations, 0/4 straight punches**), **stop using monocular single-camera Pexels tracking for primary library clips**. Replace with a **3-tier hybrid sourcing pipeline**:

1. **Core Strikes & Close-Range Dodges (cross, jab, hook, uppercut, slip, weave, sidestep):** **Neco's two-phone Pose2Sim capture + HaMeR hand pass + procedural contact IK.** Cost: `$0` + 1–2 hrs filming. Quality: Highest (true 3D metric grounding, zero skate).
2. **Locomotion, Dashes, Footwork & Guard Transitions:** **NVIDIA Kimodo** ([nv-tlabs/kimodo](https://github.com/nv-tlabs/kimodo), **Apache-2.0**, trained on 700h commercially-friendly optical mocap, SOMA-77 / SMPL-X, text + waypoint/keyframe constraints) gated by our joint-law & foot-lock validator. Cost: `$0` (runs on consumer GPU). Quality: High optical-mocap foot contact.
3. **Acrobatics (flips, aerials, cartwheels):** **Kimodo + open optical mocap (e.g., BONES-SEED) + ballistic gravity-constrained polish.** Cost: `$0`. Safe (no live stunts) and physically valid.
