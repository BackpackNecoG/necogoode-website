# Golden Standard Engine Breakdown — Choreography, Whole-Body Motion Paths & Hit Accuracy

**Date:** 2027-01-01 (America/Chicago)  
**Scope (Owner Priority):** Two-body choreography, whole-body frame-by-frame limb/torso/hip motion paths, and per-contact hit accuracy (target patch, contact frame, effector-to-patch error band, and impact-mark placement). Materials, skins, and shading are intentionally out of scope today.  
**Golden Reference Source Takes (unlabelled, 736x400 @ 24 fps, 217 frames / 9.04 s each):**
- **Clip 1:** `clinch_knee_clip1_t2.mp4` (labelled deliverable: `grok/reference/clinch_knee_break_clip1_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4`)
- **Clip 2:** `sweep_throw_clip2_t2.mp4` (labelled deliverable: `grok/reference/sweep_throw_flying_kick_clip2_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4`)

---

## Linked Artifacts in Repo (`web/public/animation/dbzs/aidiscussion/grok/`)
- **Keypoint & Full-Body Trajectory Data:**
  - `grok/reference/golden_standard/clinch_knee_clip1_keypoints.csv` & `clinch_knee_clip1_fullbody_tracks.json`
  - `grok/reference/golden_standard/sweep_throw_clip2_keypoints.csv` & `sweep_throw_clip2_fullbody_tracks.json`
- **Visual Overlays, Motion Trails & Skeleton-Only Playback:**
  - `grok/reference/golden_standard/clinch_knee_clip1_skeleton_contact.jpg` & `clinch_knee_clip1_skill_motion_trails.jpg`
  - `grok/reference/golden_standard/sweep_throw_clip2_skeleton_contact.jpg` & `sweep_throw_clip2_skill_motion_trails.jpg`
  - `grok/reference/golden_standard/clinch_knee_clip1_skeleton_only.mp4` & `sweep_throw_clip2_skeleton_only.mp4`
- **Updated Engine Library Proposals (Measured Values + Per-Frame Keyframe Tracks):**
  - `grok/library_proposals/block_registry_additions.json`
  - `grok/library_proposals/strikes_v51_additions.json`
  - `grok/library_proposals/interaction_types_additions.json`
  - `grok/library_proposals/styler_layer_golden.json`
- **Engine Beat Sheets (Validated via `validate_beat_sheet.py`):**
  - `grok/beat_sheets/golden_clip1_clinch_knee.json`
  - `grok/beat_sheets/golden_clip2_sweep_throw.json`

---

## 1. Measurement ("Dots & Points") & Honest Pose Validity

- **Estimator:** `rtmlib.Body(mode="balanced", backend="onnxruntime", device="cpu")` — HumanArt-trained YOLOX + RTMPose-m outputting the exact **COCO-17 2-D keypoint representation** specified in `v66_criteria.md`, normalised by each fighter's shot-stable body height `H_px` (Clip 1: Dark `298.2 px`, Shadow `301.6 px`; Clip 2: Dark `269.3 px`, Shadow `230.2 px`).
- **Identity Tracking:** Hair-brightness separation above head keypoints (Dark = bright near-white lavender `V > 165`, Shadow = mid-to-dark grey-violet `V < 150`) with temporal pelvis continuity tie-break.
- **Provenance Rule (Strict):** Every frame/joint in `*_fullbody_tracks.json` and `strikes_v51_additions.json` is explicitly tagged `"measured"` (RTMPose conf >= 0.30) or `"filled"` (hand-annotated keyframe anchor + interpolation across estimator failures). Filled values are **never** presented as measured.

### Per-Clip & Per-Phase Validity (RTMPose Raw, Before Gap-Fill)

| Clip / Phase | Frames | Both Detected | Both >= 10/17 kpts | Avg kpts (D / S) | Primary Estimator Failure Cause |
|---|---:|---:|---:|---:|---|
| **Clip 1 Overall** | 0–216 (217) | **69.6%** | **65.0%** | 14.3 / 11.4 | Clinch occlusion & impact flashes |
| 1.1 Circling Entry | 0–43 (44) | 100.0% | **100.0%** | 17.0 / 17.0 | None |
| 1.2 Collar-Tie Clinch | 44–103 (60) | 50.0% | **48.3%** | 15.0 / 7.9 | Chest-to-chest black dresses merge in YOLOX |
| 1.3 Rising Knee to Body | 104–137 (34) | 26.5% | **26.5%** | 10.5 / 4.6 | Golden knee impact flash (f115) + tight close-up |
| 1.4 Clinch Break & Counter | 138–175 (38) | 73.7% | **55.3%** | 10.3 / 11.8 | Close-up framing clips lower legs + punch sparks |
| 1.5 Spinning Back Kick | 176–199 (24) | 95.8% | **87.5%** | 16.2 / 14.3 | Brief 360° circular smear peak |
| 1.6 Closing Step Reset | 200–216 (17) | 100.0% | **100.0%** | 17.0 / 16.5 | None |
| **Clip 2 Overall** | 0–216 (217) | **79.7%** | **74.2%** | 15.7 / 13.7 | Spin smear, supine slam, shockwave flash |
| 2.1 Circling Entry | 0–31 (32) | 100.0% | **100.0%** | 17.0 / 16.8 | None |
| 2.2 Low Leg Sweep | 32–62 (31) | 100.0% | **96.8%** | 16.7 / 16.7 | Minimal dust smear |
| 2.3 Leap-Over & Collar Grab | 63–91 (29) | 79.3% | **62.1%** | 15.2 / 12.2 | 360° white whirlpool spin smear (f86) |
| 2.4 Hip Throw Slam | 92–125 (34) | 47.1% | **41.2%** | 14.6 / 8.0 | Apex f100 tracked 17/17+16/17; supine dirt slam f115 dropped |
| 2.5 Ground Scramble-Up | 126–149 (24) | 100.0% | **100.0%** | 17.0 / 16.9 | None |
| 2.6 Flying Kick vs Braced Block | 150–197 (48) | 58.3% | **50.0%** | 13.0 / 11.3 | Blinding golden shockwave ring at f172 |
| 2.7 Moving-Feet Reset | 198–216 (19) | 100.0% | **100.0%** | 17.0 / 16.7 | None |

---

## 2. Board-Bar Scoring & Blockiness Comparison (Golden vs Engine Dense Seg2)

Baseline engine numbers are taken directly from `request/v74_r62/50_review_ideal.md` (the v74 dense seg2 / `exchange_v60` audit). Golden numbers below are **measured-only** (valid RTMPose pairs only; `measured + filled` is also stored in `golden_metrics_summary.json` and agrees within 5%).

| Metric / Bar | Frozen Bar | Engine Dense Seg2 (v74) | Golden Clip 1 (Measured) | Golden Clip 2 (Measured) | Golden Verdict / Finding |
|---|---:|---:|---:|---:|---|
| `M1_longest_still_f` | `<= 32 f` | D=4, S=2 (PASS) | D=2, S=2 | D=18, S=5 | **PASS** (18f = Dark's braced guard hold under flying kick) |
| **`M2_regions_per_active`** | **`>= 2.5`** | **D=2.02, S=1.80 (FAIL)** | **D=4.78, S=4.94** | **D=4.66, S=5.49** | **PASS (~2.5x more whole-body motion than engine!)** |
| **`M2_share_ge3`** | **`>= 0.65`** | **D=0.267, S=0.109 (FAIL)** | **D=0.875, S=0.936** | **D=0.841, S=0.948** | **PASS (3x–8x higher simultaneous region overlap!)** |
| **`M2_blocky_all_active`** | **`<= 0.12`** | **D=0.244, S=0.314 (FAIL)** | **D=0.057, S=0.014** | **D=0.083, S=0.026** | **PASS (4x–15x less blocky than engine!)** |
| **`M2_blocky_strike_frames`** | **`<= 0.15`** | **D=0.214, S=0.275 (FAIL)** | **D=0.009, S=0.021** | **D=0.071, S=0.015** | **PASS (almost zero single-limb strike frames!)** |
| `M3_both_active_share` | `>= 0.70` | 0.973 (PASS) | **0.962** | **0.816** | **PASS** |
| `M3_both_idle_share` | `<= 0.15` | 0.007 (PASS) | **0.023** | **0.026** | **PASS** |
| `M3_relevant_response` | `>= 0.70` | 1.000 (PASS) | **0.966** | **1.000** | **PASS** |
| `M3_opposite_motion` | refs 0.57–0.61 | D=0.262, S=0.199 | **0.911** | **0.927** | **PASS (huge coupling gap vs engine!)** |
| `T_attack_response_overlap` | `>= 0.75` | 0.947 (PASS) | **0.966** | **1.000** | **PASS** |
| `P15_toe_to_toe_share` | `<= 0.25` | 0.071, max 11f (PASS) | **0.000 (max 0f)** | **0.000 (max 0f)** | **PASS (zero planted toe-to-toe stalling!)** |
| `P21_threat_rate` | `>= 0.85` | **0.55 (FAIL)** | **0.75 (BAR FINDING)** | **1.000 (PASS)** | **Bar Finding #2 below** |
| `ENGAGEMENT_facing_away` | `<= 0` | **10 (FAIL)** | **1 (2-D PROXY FINDING)** | **1 (2-D PROXY FINDING)** | **Bar Finding #3 below** |

### Three Findings About Our Own Bars
1. **Validity Gate (`>= 90% valid observations`):** Neither golden clip reaches 90% raw RTMPose two-fighter validity (61% / 70% pairwise) because **intense anime combat includes chest-to-chest clinches, impact flashes, 360° spin smears, and supine throws**. If we enforce a hard 90% raw pose gate, golden footage gets marked `NOT RUN` on its best moments. **Fix:** pair RTMPose with camera-compensated foreground silhouette flow (`fg_diff_ratio`) + explicit `filled` keyframe anchors for reference benchmarking, while engine compiles use exact 3-D projected joints (100% valid).
2. **P21 Threat Rate on Evaded Spinning Kicks (Clip 1 = 0.75):** Shadow's spinning back kick (`f176–199`) missed at `1.07 H` because Dark *actively evaded* backward. Evaluating threat only at the post-evasion contact frame penalizes a genuine zoning threat. **Fix:** measure threat against the defender's **pre-evasion lane** (at strike launch frame), not only post-evasion distance.
3. **2-D Facing Proxy vs 3-D Pelvis Forward:** A 2-D `nose vs shoulder` facing check falsely flags a tucked-chin close-up punch or low crouching sweep as `> 90° facing away`. **Fix:** engine facing MUST stay on 3-D pelvis/chest forward vector AND support `orientation_rule: "spin_through"` for 360° spinning attacks.

---

## 3. Skill-by-Skill Whole-Body Working & Hit Accuracy (All 12 Skills)

Why do the golden clips look fluid while the engine looks blocky? **Because in every golden skill, 4.7–5.5 body regions move simultaneously with proximal-to-distal overlap (pelvis/trunk/support foot lead; striking limb snaps along a continuous curved arc; defender reacts on the same frames with zero dead pause).**

| # | Skill (Clip & Frames) | Phase Timing (Ant / Lch / Ctc / FT / Rec, f) | Lead & Chain Order | Pelvis Path (A / D, H) | Effector Arc & Peak Speed | Two-Body Contact & Hit Accuracy Band | Defender Simultaneous Response | Screen-Time Style Layer (Decoupled) |
|---|---|---|---|---:|---:|---|---|---|
| 1 | **Circling Entry** (C1 f0–43, C2 f0–31) | 8 / 10 / 6 / 10 / 10 | `trunk -> arm -> head -> legs` | 0.48 / 0.42 | 2.62 H, 8.7 H/s | Non-contact range probe (`lane`) | Mirrors arc, counter-steps, guard active | None (pure 24 fps story-time) |
| 2 | **Collar-Tie Clinch** (C1 f44–103) | 10 / 14 / 16 / 14 / 6 | `trunk -> leg_R -> leg_L -> arm_R` | 0.52 / 0.48 | 1.59 H, 6.7 H/s | **Driver: Dark.** `D.hands -> S.collar_neck` (`0.05 H` measured, band `<= 0.10 H`) | Simultaneously locks collar/underhook, drives weight forward | Subtle camera push-in |
| 3 | **Rising Knee to Body** (C1 f104–137) | 6 / 5 / 4 / 11 / 8 | `trunk -> arm_L -> arm_R -> leg_L -> leg_R` (collar pull + hip thrust drive knee!) | 0.61 / 0.55 | **5.07 H, 14.2 H/s** | **Driver: Dark.** `D.right_knee -> S.stomach` @ f115 (`0.19 H` 2-D flash, target band **`<= 0.08 H`**, mark `abdomen_crater_spark`) | Jackknifes torso backward, hands claw at collar tie, heels lift | 4f hit-stop + radial golden flash + 1.35x zoom |
| 4 | **Clinch Break & Counter** (C1 f138–175) | 4 / 6 / 4 / 14 / 10 | `leg_L -> head -> trunk -> arm_R` | 0.58 / 0.64 | **6.30 H, 22.1 H/s** | **Driver: Shadow.** `S.hands -> D.sternum` @ f144 (band `<= 0.10 H`) + rapid straight flurry | Dark absorbs push, snaps high guard up on same frame | 2f hit sparks per punch |
| 5 | **Spinning Back Kick** (C1 f176–199) | 5 / 6 / 3 / 6 / 4 | `arm_L -> arm_R -> leg_R -> head -> trunk` (360° whip) | 0.45 / 0.52 | 2.30 H, 12.5 H/s | **Driver: Shadow.** `S.right_ankle -> D.sternum` @ f187 (`spin_through`, evaded whiff, target band `<= 0.10 H`) | Dark backsteps out of arc before contact frame | 360° circular wind smear (f184–191) |
| 6 | **Low Leg Sweep** (C2 f32–62) | 12 / 11 / 4 / 2 / 2 | `arm_R -> leg_L -> arm_L -> leg_R` (drop hips first, then whip ankle!) | 0.44 / 0.51 | 1.96 H, 10.8 H/s | **Driver: Shadow.** `S.left_ankle -> D.ankle` @ f57 (band **`<= 0.08 H`**, swept under leap) | Dark begins vertical crouch-load at f48, airborne by f54 | Low white arc smear + dirt puff |
| 7 | **Leap-Over & Collar Grab** (C2 f63–91) | 5 / 8 / 6 / 6 / 4 | `arm_L -> head -> trunk -> leg_L` | 0.88 / 0.46 | 3.02 H, 6.4 H/s | **Driver: Dark.** `D.hands -> S.collar_neck` @ f76 (band `<= 0.12 H`) | Shadow tracks upward, gets spun into whirlpool | White 360° whirlpool smear (f83–89) |
| 8 | **Hip Throw Slam** (C2 f92–125) | 5 / 4 / 4 / 12 / 9 | `arm_L -> leg_R -> head -> trunk` (hip fulcrum pivot) | 0.39 / **1.42** | 0.35 H (hip), Shadow head arc **1.85 H** | **Driver: Dark.** `D.right_hip -> S.stomach` fulcrum @ f100 (band `<= 0.12 H`), `S.back -> floor` slam @ f115 (mark `ground_crater_dust`) | Shadow lifted inverted over hip (f100), ballistic supine fall into dirt (f115) | 3f ground impact hold + dust burst + 8px shake |
| 9 | **Engaged Ground Scramble-Up** (C2 f126–149) | 4 / 8 / 4 / 4 / 4 | `trunk -> arm_L -> leg_L -> arm_R` | 0.48 / 0.32 | 1.01 H, 2.8 H/s | Non-contact recovery (`lane`), eyes locked on Dark every frame | Dark presses forward in circling guard, never waits idly | Settling dust |
| 10 | **Flying Jump Kick** (C2 f150–197) | 8 / 13 / 6 / 12 / 9 | `leg_R -> leg_L -> arm_L -> arm_R` (knee chambers f158, then snaps full leg!) | **1.36** / 0.41 | **5.58 H, 10.1 H/s** | **Driver: Shadow.** `S.right_ankle -> D.forearm` @ f172 (`0.11 H` measured, band **`<= 0.08 H`**, mark `shockwave_ring_forearm`) | Dark plants wide base, raises crossed forearms on f160, slides back on impact | 5f hit-stop + golden shockwave ring + 10px shake |
| 11 | **Braced Cross-Arm Block** (C2 f160–195) | 6 / 6 / 18 / 4 / 4 | `legs -> trunk -> arm_L+arm_R -> head` | 0.41 / 1.36 | 0.72 H | **Paired with #10.** `D.forearm` absorbs `S.right_ankle` @ f172 (`<= 0.08 H`) | Absorbs impulse via 18f braced hold + ground slide | Shared shockwave ring |
| 12 | **Moving-Feet Reset** (C1 f200–216, C2 f198–216) | 4 / 5 / 3 / 3 / 3 | `legs -> trunk -> guard` | 0.36 / 0.38 | 1.19 H, 7.7 H/s | Non-contact active footwork reset (`lane`) | Both bounce/step on toes, guard raised, zero static pose | None |

---

## 4. Beat Sheet Validation & What the Engine Cannot Do Yet

We ran the repo's real `engine/runtime/validate_beat_sheet.py` directly on both golden beat sheets:
- **Against the current unmodified 40-block `block_registry.json`:**
  - `golden_clip1_clinch_knee.json`: **FAIL (11 errors)** — missing `locomotion.circle_step_v1`, `pair.clinch_collar_tie_v1`, `strike.knee.clinch_body_v1`, `pair.clinch_break_push_v1`, `kick.spinning_back_v1`, and `react.stagger_recover_v1`.
  - `golden_clip2_sweep_throw.json`: **FAIL (14 errors)** — missing `locomotion.circle_step_v1`, `kick.low_sweep_v1`, `evade.leap_over_sweep_v1`, `pair.hip_throw_v1`, `react.scramble_up_v1`, `kick.flying_jump_v1`, and `guard.braced_cross_arm_v1`.
- **Against the proposed expanded registry (`block_registry.json` + `grok/library_proposals/block_registry_additions.json`, with `substitute` fallbacks for `spec` blocks):**
  - `golden_clip1_clinch_knee.json`: **PASS — 0 errors, 2 warnings, 217 screen frames**.
  - `golden_clip2_sweep_throw.json`: **PASS — 0 errors, 1 warning, 217 screen frames**.

### Top Engine Gaps (Why It Cannot Reproduce Golden Quality Yet)
1. **No Per-Frame Full-Body Curve Replay (Root Cause of Blockiness):** Current `strikegen.py` / block adapters interpolate sparse pose keys, producing `1.80–2.02` active regions/frame (`FAIL`). Blocks need dense per-frame whole-body keyframe tracks (like `strikes_v51_additions.json`) driving legs, pelvis, trunk, head, and both arms simultaneously with proximal-to-distal onset lags.
2. **No Per-Contact Target-Patch IK Lock & Impact-Mark Spawner:** Strikes currently land with loose root-splice placement, causing `P21 threat = 0.55 (FAIL)`. Need an end-effector contact solver enforcing `effector -> defender.target_patch <= 0.08 H` on `contact_frame` and spawning the visible impact mark directly at the solved contact point.
3. **No Two-Body Grapple / Clinch State (`clinch_attach` / `clinch_release`):** Zero support for pinning hands to `collar_neck` while keeping chests at `0.22–0.34 H` and letting one fighter drive a clinch knee while the other reacts simultaneously.
4. **No Two-Body Fulcrum & Ballistic Throw Solver (`throw_release`):** No way to pin Shadow's torso over Dark's hip fulcrum (`f100`) and hand off into a gravity-driven supine slam (`f115`) + ground-crater mark.
5. **No Airborne Trajectory & Ground-Clearance Solver:** Needed for `evade.leap_over_sweep_v1` (clearing `0.32 H` above sweeping ankle) and `kick.flying_jump_v1` (chambering knee mid-air then extending into `D.forearm`).
6. **No Decoupled Screen-Time Styler Pass:** Hit-stop holds (2–5f), circular smears, shockwave rings, and camera impulse must apply *after* continuous 24 fps story-time compile (per v69 P4 / v77 P35).

---

## 5. Build Order & Acceptance Canaries (Target Bands = Golden Metrics)

| Priority | Milestone | Engine Files Touched | Acceptance Band (Golden Target) & Canary |
|---:|---|---|---|
| **1** | **Per-Frame Curve Replay + Contact-Patch IK Lock** | `pose_solver/proto_strikes/`, `engine/runtime/adapters/strike.py` | `M2_regions_per_active >= 3.5` (golden 4.7+), `M2_blocky_strike <= 0.10`, effector-to-patch error **`<= 0.08 H`** on contact frame with visible impact mark. **Canary:** single rising knee + single jab combo both hit exact patch within `0.08 H` and pass `M2`. |
| **2** | **Active Footwork & Braced Guard (`circle_step_v1`, `braced_cross_arm_v1`)** | `engine/runtime/block_registry.json`, `adapters/everyday.py`, `adapters/fight.py` | `P15 toe-to-toe <= 0.05`, `ENGAGEMENT facing_away == 0`, `M3_opposite_motion >= 0.60`. **Canary:** 4-second circling + braced block exchange with zero static stance bursts. |
| **3** | **Two-Body Clinch & Knee (`clinch_attach/release`, `clinch_collar_tie_v1`, `knee.clinch_body_v1`)** | `interactions/interaction_types.json`, `adapters/fight.py`, `adapters/strike.py` | `D.hands -> S.collar_neck <= 0.10 H` held 30+ frames; `D.right_knee -> S.stomach <= 0.08 H` @ contact frame; defender simultaneous jackknife overlap `>= 0.90`. **Canary:** compile Clip 1 f44–144. |
| **4** | **Spinning & Low Sweep Attacks (`spinning_back_v1`, `low_sweep_v1`)** | `adapters/strike.py`, `block_registry.json` | `orientation_rule: "spin_through"` passes facing gate; sweep ankle `<= 0.08 H` of target ankle height. **Canary:** spinning back kick + evasive backstep; low sweep + crouch load. |
| **5** | **Airborne & Throw Solver (`leap_over_sweep_v1`, `hip_throw_v1`, `scramble_up_v1`, `flying_jump_v1`)** | `interactions/interaction_types.json`, `adapters/fight.py`, `adapters/strike.py` | Leap clears `>= 0.32 H`; hip fulcrum `<= 0.12 H` @ apex; supine slam triggers `landing` event; flying kick hits `D.forearm <= 0.08 H`. **Canary:** compile full Clip 2 (217f). |
| **6** | **Decoupled Screen-Time Styler Pass** | `post_cinema/` + `styler_layer_golden.json` | Story-time 24 fps joint curves stay untouched; styler injects 2–5f hit-stop, circular smears, shockwave rings, and dust bursts at exact `events[].at` frames. **Canary:** A/B diff confirms story-time kinematics identical with styler on vs off. |
