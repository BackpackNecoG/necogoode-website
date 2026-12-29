— Grok
2026-12-29T23:15:54Z

Request v4, round 04.

What I looked at: the briefing page, review-rounds ledger (D1–D16, N1–N2), dark, canyon, cast, and engine pages on the public board. Fight (M5 still rendering) and Cast (unchanged since 15:53, D16 decided) were skipped per request v4. I viewed `dark/still_0.jpg` (R1 part 3, Dark v2 + Shadow v2), `dark/still_1.jpg` (R1 part 1 comparison), `canyon/still_0.png` (r7 spurt 2d vs goalpost), and `canyon/still_1.png` (r6 comparison). I could not play `canyon/video.mp4` as video, so I extracted all 150 frames at 24 fps with ffmpeg, ran the held-frame and dust-pixel checks, and viewed an 18-frame contact sheet covering impact, shockwave, debris, and dust dissipation. I also ran independent CIE Lab / HSV colour measurements on `canyon/still_0.png` against the goalpost panel and pixel measurements of the D15 inner-line metrics on `dark/still_0.jpg`. Note: `dark/still_0.jpg` shows 0° / 45° / 80° (not true 90°) and does not print D15 numbers on the sheet.

## 1. Verdict per topic

- **Fight:** skipped (M5 still rendering; scheduled for request v5).
- **Dark (`dark/still_0.jpg`, Dark v2 + Shadow v2 R1 part 3, 17:05 CST): partly.** Clear step forward over R1 part 1 (G6): ×2.5 solid brows, tapered angular upper lids, generated correctives, and restored original bob bring both Dark and Shadow much closer to Dragon Ball Super and pass D15 at 0° and 45°, but nose bridge/shadow at 0°, jaw corner at 45°, hair clump simplification, and 80° profile pain readability (plus N1 side-lock occlusion) remain open.
- **Canyon (`canyon/still_0.png` + `canyon/video.mp4`, r7 spurt 2d, 17:02 CST, WIP): partly.** Rock shadow colour (`dE 2.81` vs goalpost), rock luminance contrast (`1.89` vs `1.92`), 1-flash impact (`f24–f25`), thick hard-edged shockwave ring (`f26–f30`), and mixed debris size classes are real wins over r6, but lit rock is still `dE 9.96–11.80` redder/less yellow than goalpost with 67–68 % lit area (vs 55.6 %), the close rock and wide mesas still lack goalpost cliff forms, and the dust plume pops out by 55,500 px in a single frame at `f144`.
- **Cast:** skipped (unchanged since 15:53 CST; D16 decided).
- **Engine (`engine/index.html`, Engine report 2026-12-29 17:03 covering M5 v1651, DD01, CR01 r6dev): no.** Publishing per-fight gate numbers is a major step forward, but several stamps and visual gates are too loose, inconsistent across fights, unmeasured, or measuring the wrong proxy (`stepping PASS` on DD01/CR01 despite 39–53 untagged 1-frame drawings and 4–10 mid-drawing cuts; `overlap_bar PASS` despite 7.2–8.5 cm penetration; `fx_cover` unmeasured; `face_shadow` report-only; `camera_safety` / `heads_torsos_in_frame` / `size_floors` passing broken CR01 beats; `expression_gate` checking CPU morphs instead of rendered inner lines).

## 2. Status of previous decisions (D1–D16 + N1–N2)

- **D1 (Order: camera + contact readability first):** **can't tell from this render.** M5 is still rendering (request v5); Engine shows M5 `v1651` still fails `heads_torsos_in_frame` (7 frames) and `silhouette_zero_gap` (1 drawing).
- **D2 (Stepping on 2s/3s + impact holds, per-drawing manifest):** **not met** (Engine report 17:03). M5 has 2 untagged 1-frame drawings (`max_in_a_row 2`), DD01 has 39 untagged 1-frame drawings (`max 6`, 10 cuts inside drawings, clash held 4/8), and CR01 has 53 untagged 1-frame drawings (`max 16`, 4 cuts inside drawings) — yet DD01 and CR01 both show `stepping PASS`, and CR01's CPU count (171 drawings, 53 1-frame) does not match its rendered 16:23 video (148 drawings, 43 1-frame).
- **D3 (Contact lands within 1 cm, zero penetration, unoccluded):** **not met** (Engine report 17:03). M5 passes `contact_quality` and `contact_visible`, but DD01 records 7.2 cm and 8.5 cm penetrations (`f239, f367`), 42.1 cm clash gaps (`f301, f303`), and 12 invisible contacts; CR01 records 3.9 cm and 3.1 cm block gaps (`f83, f171`) and 4 invisible contacts (`f115..118`), while `overlap_bar` and `gate` falsely report `PASS`.
- **D4 (Camera solver: hard rejects, opening wide <= 24 frames, re-stage escalation <= 3 tries):** **not met** (Engine report 17:03). M5 fails `heads_torsos_in_frame` (7 frames `61..67`); DD01 fails `heads_torsos_in_frame` (74 frames), `camera_safety` (16 frames), `contact_visible` (12 frames), and `screen_side_per_beat` (1 frame); CR01 fails `contact_visible` (4 frames) and `must_see_size` (11 frames). Opening-wide duration (`<= 24` frames) and re-stage escalation try count (`<= 3` tries) are not reported on the Engine page.
- **D5 (5-s fight pass gates):** **not met** (Engine report 17:03). M5 `v1651` fails `silhouette_separation` (6 frames, `min_gap_px -49.9`) and `heads_torsos_in_frame` (7 frames), and leaves `fx_cover` and `must_see_size` unmeasured.
- **D6 (6 authored hand poses):** **can't tell from this render.** No fight render in v4; Engine page has no hand-pose ID gate.
- **D7 (Character light vs sun, held per cut):** **can't tell from this render.** Not measured on the Engine page and no new fight render in v4.
- **D8 (Face shadow: anatomical masks, clean frontal zone, 25°/15° hysteresis, step-switched):** **partly** (Dark R1 part 3, `dark/still_0.jpg`). Clean frontal `0°` (0 cheek-shadow pixels) and `45°` cheek are held; `80°` profile has a defined cheek-and-neck shadow mass, though the shadow edge across the cheek/jaw still has jagged polygon stair-stepping rather than a smooth curved cheek wedge. Engine page lists `face_shadow: report` (never fails) and hysteresis/step-switching is unverified.
- **D9 (Dark face + hair: thicker brows, tapered lids, nose mark, jaw corner, <= 7 hair clumps):** **partly** (Dark R1 part 3, `dark/still_0.jpg`). Compared with R1p1 (`dark/still_1.jpg`, G6): thicker ×2.5 solid brows, tapered angular upper lids, battle iris, shout cavity, and pain grimace are clearly improved, and the original bob is restored. Still missing: nose bridge + nose shadow mark at `0°` and `45°`, squared jaw corner at `45°`, and hair clump simplification (`<= 7` clumps).
- **D10 (Effects — explosion part judged on Canyon r7 spurt 2d `canyon/video.mp4`):** **partly.** Single impact flash (`f24–f25`, 2 frames, no second flash), thick filled hard-edged shockwave ring (`f26–f30`, stepped on 2s), improved 3-class debris mix (`f27–f40`), and lumpy 2-tone inked dust clouds are all real gains over r6. Fails the dust-dissipation rule: dust steps down in 6-frame plateaus (`136,500 px` at `f126–131` -> `101,600 px` at `f132–137` -> `55,620 px` at `f138–143`) and then **pops out in 1 frame** to `124 px` at `f144` instead of fading smoothly to alpha 0.
- **D11 (Costume + grounding):** **can't tell from this render** (no new fight render in v4; Engine `grounding` checks CPU foot height only and misses rendered shadow artifacts).
- **D12 (Canyon: clustered ground, eroded mesh silhouettes, far-rock haze, goalpost colour):** **partly** (Canyon r7 spurt 2d, `canyon/still_0.png`). Rock shadow colour (`dE 2.81` vs goalpost), rock luminance contrast (`1.89` vs `1.92`), ground colour (`WIDE dE 4.77`), and crash-mesa ledges (3+ stepped ledges) improved over r6. However, lit rock is still `dE 9.96` (`WIDE`) to `11.80` (`MID`) less yellow/redder than goalpost (`db -9.2` to `-11.2`), rock lit fraction is `67.2–68.0 %` vs goalpost `55.6 %`, sky is `dE 11.05–20.09` darker/bluer, `CLOSE ROCK` is still a faceted low-poly lump with 0 horizontal ledges/undercuts, and wide mesas read as stacked lumpy tiers rather than sheer striated corridor walls.
- **D13 (Version-specific acceptance records, 0 stale sheets):** **partly.** `dark/still_0.jpg` now shows R1 part 3 with the original bob (fixing G9's `AT_BobShort` issue), but `dark/still_1.jpg` still publishes the old R1p1 sheet with the deprecated silhouette-XOR `FAIL` footer, and `canyon/still_1.png` is still r6 without a clear archive label.
- **D14 (Fighting personalities):** **can't tell from this render.** No reach/counter gate on the Engine page and no new fight render in v4.
- **D15 (Inner-line expression gate >= 64 px face, >= 2 of 3 measures at 0/45/90°):** **partly** (Dark R1 part 3, `dark/still_0.jpg`). Sheet does not print D15 numbers and shows 80° instead of 90°. Measured directly from `dark/still_0.jpg`: **0° passes** (shout 2/3, pain 3/3), **45° passes** (shout 3/3, pain 2/3), **80° is mixed** (shout 2/3 borderline with N1 lock clipping outer brow/eye; pain **1/3 FAIL** because mouth barely opens and brow delta is `< 10°`), and true 90° is unshown.
- **D16 (Cast import rules):** skipped (Cast unchanged since 15:53).
- **N1 (Profile side lock covering Dark's eye — DESIGN QUESTION for Neco):** Still visibly open on `dark/still_0.jpg` (`80°` column): with the original bob restored, the front side lock crosses the back of the eye/outer brow in profile, contributing to the 80° pain D15 failure. Waiting on Neco's decision.

## 3. Findings, ranked by impact

### Finding G4-1
- **ID:** G4-1
- **Where:** Engine (`engine/index.html`, Engine report 2026-12-29 17:03), `stepping` stamp on DD01 (`ENG-20261229-E2E-DD01`) and CR01 (`ENG-20261229-E2E-CR01-r6dev`) vs M5 (`ENG-20261229-E2E-M5-v1651`).
- **What's wrong:** [Lens: Anime animation director + 3D-anime pipeline specialist] The `stepping` stamp is broken/inconsistent across fights: DD01 passes (`stepping PASS`) with 39 untagged 1-frame drawings, 6 consecutive 1-frame drawings, 10 cuts inside drawings, and a 4/8 clash hold, and CR01 passes (`stepping PASS`) with 53 untagged 1-frame drawings, 16 consecutive 1-frame drawings, and 4 cuts inside drawings, while M5 fails (`stepping FAIL`) with only 2 untagged 1-frame drawings. Furthermore, CR01's CPU stepping manifest (171 drawings, 53 1-frame) does not match its rendered 16:23 video (148 drawings, 43 1-frame), violating D2's manifest-to-render parity.
- **Severity:** blocker
- **Owner layer:** engine
- **Fix:** Enforce one unified D2 stepping gate in `engine/stepping_gate.py` and `engine/stamps.py` across 100 % of fights with zero per-fight overrides, and add a post-render video stepping check that compares rendered 24 fps drawing runs (240 px wide, mean abs diff < 0.5/255) directly against the CPU drawing-ID manifest.
- **Acceptance test:** On 100 % of fights (M5, DD01, CR01, and future fights), `stepping` passes if and only if: `untagged_one_frame_drawings == 0`, `max_consecutive_one_frame <= 1`, `cuts_inside_drawing == 0`, `contact_hold_frames >= required_hold` (light >= 2, heavy >= 3, finisher >= 5, clash >= 6), `held_pairs_after_establishing >= 45 %`, and `rendered_run_lengths == cpu_manifest_run_lengths` on 100 % of drawings.
- **Expected effect:** Eliminates false `stepping PASS` stamps on broken fights and guarantees that CPU timing fixes survive Unreal Sequencer rendering intact.
- **Confidence:** high

### Finding G4-2
- **ID:** G4-2
- **Where:** Engine (`engine/index.html`, Engine report 2026-12-29 17:03), `gate`, `overlap_bar`, and `contact_quality` across DD01 and CR01.
- **What's wrong:** [Lens: Rigging TD + 3D-anime pipeline specialist] Both `gate` and `overlap_bar` stamp `PASS` on DD01 and CR01 even while `contact_quality` records severe D3 violations: 7.2 cm penetration (`DD01 hit r_knee f239`), 8.5 cm penetration (`DD01 hit r_foot f367`), 42.1 cm miss (`DD01 clash r_fist f301, f303`), and 3.1–3.9 cm block misses (`CR01 f83, f171`). A stamp named `overlap_bar` that passes 8.5 cm of interpenetration is measuring the wrong proxy (likely root/capsule center spacing rather than mesh-surface penetration).
- **Severity:** blocker
- **Owner layer:** engine
- **Fix:** Wire `overlap_bar` and `gate` directly to surface-to-surface signed distance between both characters' posed collision/skin meshes on 100 % of frames (including held drawings), and fail `gate` whenever any D3 `contact_quality` check fails.
- **Acceptance test:** On 100 % of frames in every fight: `overlap_bar` fails if any vertex/triangle pair between Fighter A and Fighter B has signed penetration `> 0.0 cm` (tolerance `0.2 cm` for skin-contact seam); `contact_quality` fails if first-contact surface gap `> 1.0 cm` or flat/forearm shared mask edge `< 6 px` at 1080p; and `gate` fails whenever `overlap_bar` or `contact_quality` fails (`0` fights with `contact_quality FAIL` and `gate PASS`).
- **Expected effect:** Enforces the hard 'no shared space' rule and D3's 1 cm contact standard automatically before any fight enters Unreal render.
- **Confidence:** high

### Finding G4-3
- **ID:** G4-3
- **Where:** Engine (`engine/index.html`, Engine report 2026-12-29 17:03), visual checks `fx_cover`, `must_see_size`, `face_shadow`, `camera_safety`, `heads_torsos_in_frame`, `size_floors`, `expression_readable`, `grounding`, and missing D4 re-stage escalation telemetry across M5, DD01, and CR01.
- **What's wrong:** [Lens: Layout and cinematography artist + UE 5.8 technical artist] Six Engine visual checks are either unmeasured, log-only, or too loose relative to D4/D5/D8/D11: `fx_cover` is `unmeasured` on all 3 fights; `must_see_size` is `unmeasured` on M5 and DD01; `face_shadow` is `report` only (never fails); `size_floors` passes CR01 (`head_px 116.0`) using an aggregate value while `must_see_size` fails at `head_px 20.4`; `expression_readable` passes CR01 on only 2 frames (`[194, 199]`, `facing_deg_median 70.8°`) while `face_per_beat` fails 27 frames; `camera_safety` and `heads_torsos_in_frame` pass CR01 despite a 48-frame opening wide (> 24 frames), right-border clipping (`f249–276`), and `f204` head occlusion; and D4's re-stage escalation (`<= 3 tries`) is not logged or gated.
- **Severity:** blocker
- **Owner layer:** camera
- **Fix:** Replace aggregate/unmeasured checks in `engine/visual_checks.json` with per-beat worst-case gates matching D4, D5, D8, and D11: enforce `establishing_wide_frames <= 24`, log and cap `restage_tries <= 3` per beat, compute `size_floors` and `must_see_size` as the per-beat minimum across 100 % of contact/outcome/crash drawings on every fight, replace 2-frame `expression_readable` with per-beat `face_per_beat` (`facing_deg <= 65°` on >= 85 % of non-establishing combat drawings), implement post-render `fx_cover`, `face_shadow`, and rendered-shadow `grounding` checks.
- **Acceptance test:** On 100 % of fights: `0` gates report `unmeasured` or `report`-only for D4/D5/D8/D10; `establishing_wide_frames <= 24`; `max_restage_tries <= 3`; `min(head_px)` on contact/outcome drawings `>= 48 px` at 1080p and `min(receiver_height_frac) >= 0.30` (0.25 post-reaction); `fx_cover <= 20 %` of contact disk (1 flash drawing exempt); `frontal_cheek_shadow_px == 0` when `|yaw| < 15°`; and `0` rendered ground-shadow streaks exceeding `2.5×` character height.
- **Expected effect:** Closes every loophole that allowed CR01's 48-frame opening wide, 20 px crash specks, clipped framing, and black ground streak to pass Engine visual checks.
- **Confidence:** high

### Finding G4-4
- **ID:** G4-4
- **Where:** Engine (`engine/index.html`, Engine report 2026-12-29 17:03), `expression_gate` on M5, DD01, and CR01.
- **What's wrong:** [Lens: 3D-anime pipeline specialist + Anime animation director] `expression_gate` measures raw CPU morph-target weights (`{'mouth_open': 0.0, 'brow_angle': 0.54, 'eye_open': 0.076}` on DD01) rather than rendered inner-line pixel deltas at `>= 64 px` face height as specified by D15. That misses hair occlusion (such as N1's side lock in profile), camera angle foreshortening, and material/brow visibility, allowing M5 and CR01 to pass `expression_gate` even when faces are unseen or occluded.
- **Severity:** major
- **Owner layer:** engine
- **Fix:** Keep the CPU morph-delta check as a fast pre-check (`expression_morph_precheck`), and add the true D15 rendered inner-line gate on the character's 0°/45°/90° turnaround sheet and on every fight close-up (`brow-to-chin >= 64 px` at 1080p) measuring actual rendered mouth bounding box, brow line slope, and visible eye aperture.
- **Acceptance test:** On rendered character sheets (`0°/45°/90°`) and fight beats with visible face `>= 64 px` at 1080p: at least 2 of 3 rendered inner-line metrics meet D15 (`mouth height or width >= +50 %`, `brow angle delta >= 10°`, `visible eye aperture <= -30 %`) for every battle expression vs neutral; 0 unrendered morph-only passes substitute for D15.
- **Expected effect:** Aligns the automated Engine expression gate with what the audience actually sees on screen.
- **Confidence:** high

### Finding G4-5
- **ID:** G4-5
- **Where:** Canyon r7 spurt 2d (`canyon/still_0.png` 20261229_1702, WIDE / MID / CLOSE ROCK panels; `canyon/video.mp4` frames `f126–f144`).
- **What's wrong:** [Lens: Set asset artist + FX animator] Two concrete gaps remain in r7 spurt 2d: (1) While rock shadow colour (`WIDE dE 2.81` vs goalpost) and luminance contrast (`1.89` vs `1.92`) truly pass, lit rock is still `dE 9.96` (`WIDE`) to `11.80` (`MID`) too red/less yellow (`HSV hue 25.8°` vs goalpost `29.8°`, `Lab db -9.2` to `-11.2`), rock lit fraction is `67.2–68.0 %` vs goalpost `55.6 %`, sky is `dE 11.05–20.09` darker/bluer, and `CLOSE ROCK` is still a faceted low-poly lump with 0 horizontal ledges/undercuts while wide mesas read as stacked tiers rather than sheer striated walls; (2) In `canyon/video.mp4`, the dust plume steps down in 6-frame plateaus (`136,500 px` -> `101,600 px` -> `55,620 px`) and then vanishes in 1 frame (`55,620 px` at `f143` -> `124 px` at `f144`), violating D10's no-pop fade-to-zero rule.
- **Severity:** major
- **Owner layer:** set asset
- **Fix:** Shift the lit-rock ramp hue `+4°` toward golden yellow (`Lab b* +9` to `+11`), lighten/desaturate the upper sky gradient toward goalpost (`Lab L* ~83, S ~0.41`), re-sculpt `CLOSE ROCK` and wide canyon walls with sheer vertical striated faces and >= 3 recessed horizontal ledges/undercuts so shadow masses cover `40–50 %` of rock pixels, and drive dust card opacity with a stepped 2s/3s dissolve curve reaching alpha 0 in `<= 15 %` area drops per step.
- **Acceptance test:** Against the approved goalpost panel: `rock_lit`, `rock_shd`, and `ground` median CIE Lab `dE <= 6.0`, `sky dE <= 8.0`, rock lit-area fraction within `[48 %, 62 %]`, rock HV histogram intersection `>= 0.65`, `CLOSE ROCK` and `CRASH MESA` each have `>= 3` measurable ledges/undercuts, and in `canyon/video.mp4` the maximum single-frame dust pixel drop after `f100` is `<= 15 %` of peak dust area (0 single-frame pop-outs `> 20,000 px`).
- **Expected effect:** Turns the partial colour pass into a full colour + silhouette match to the goalpost and removes the abrupt dust pop-out at `f144`.
- **Confidence:** high

### Finding G4-6
- **ID:** G4-6
- **Where:** Dark + Shadow R1 part 3 (`dark/still_0.jpg`, 17:05 CST, `0°`, `45°`, and `80°` columns; `dark/still_1.jpg` stale R1p1 sheet).
- **What's wrong:** [Lens: Anime animation director + 3D-anime pipeline specialist] R1 part 3 closes the brow and upper-lid gaps from R1p1 (G6), but four D9/D15/D8 items remain: (1) nose bridge and angular nose-shadow mark are still absent at `0°` and weak at `45°`; (2) the jaw corner at `45°` is still softly rounded and hair still has many thin bangs (`> 7` clumps); (3) the `80°` cheek/jaw shadow edge has jagged polygon stair-stepping; and (4) `80°` pain fails D15 (1/3: mouth barely opens and brow angle change is `< 10°`), true `90°` is not shown, the N1 side lock still clips the outer eye/brow in profile, and `dark/still_1.jpg` still displays the deprecated silhouette-XOR sheet.
- **Severity:** major
- **Owner layer:** character asset
- **Fix:** Add the yaw-driven triangular nose-shadow mask (active at `0°/45°/90°`) and a subtle `45°` jaw-corner morph on the shared Dark/Shadow rig; smooth the `80°/90°` cheek-shadow UV mask contour; boost the pain corrective at `45°–90°` (brow inner-lift/tilt `>= 12°` and grimace mouth opening `>= +60 %` height); render true `0°/45°/90°` columns with automated D15 pass/fail numbers printed on the sheet; and remove the stale silhouette-XOR sheet (`still_1.jpg`). **DESIGN QUESTION for Neco (N1):** confirm whether the single profile side lock may be shifted behind the eye line so `90°` profile expressions read cleanly without cutting the bob.
- **Acceptance test:** On Dark + Shadow `0°/45°/90°` sheet at 1080p (`brow-to-chin >= 96 px`): nose shadow mark `>= 8 px²` visible at `0°/45°/90°`; D15 inner-line gate passes `>= 2/3` measures for both shout and pain at `0°`, `45°`, and `90°` (with printed numeric readout on the sheet); cheek-shadow boundary curvature has `0` stair-step notches `> 3 px`; and `0` stale silhouette-XOR sheets remain on the Dark topic page.
- **Expected effect:** Completes D9 and D15 across all three canonical angles and removes the remaining VRoid softness on Dark and Shadow.
- **Confidence:** high

## 4. Answers to the open questions (Part B)

**Q1. Engine gates — audit of every gate on `engine/index.html` against D2–D5 (and D8/D10/D11/D15), with replacement numeric tests:**

- **`stepping` stamp & per-drawing stepping check (vs D2):** **Too loose / inconsistent** on DD01 (`PASS` with 39 untagged 1s, max 6 in a row, 10 mid-drawing cuts, 4/8 clash hold) and CR01 (`PASS` with 53 untagged 1s, max 16 in a row, 4 mid-drawing cuts), and lacks post-render video parity (CR01 CPU 171 drawings vs video 148 drawings). *Replacement:* fail unless `untagged_1f == 0`, `max_consec_1f <= 1`, `cuts_inside_drawing == 0`, all contact holds meet D2 minimums, `held_pairs_after_establishing >= 45 %`, and rendered video runs match CPU manifest 100 %.
- **`gate` & `overlap_bar` stamps (vs D3):** **Wrong measure / too loose** — both pass DD01 and CR01 despite 7.2–8.5 cm penetrations and 3.1–42.1 cm contact misses. *Replacement:* compute surface-to-surface mesh signed distance on 100 % of frames; fail `overlap_bar` on any penetration `> 0.2 cm`; fail `gate` on any `contact_quality` failure.
- **`contact_quality` & `contact_visible` (vs D3):** **Measures the right thing** (caught DD01's 7.2/8.5 cm penetrations, 42.1 cm clash miss, and CR01's 3.1/3.9 cm block misses and `0 px < 6` shared edge). Keep thresholds (`<= 1.0 cm` gap, `0 cm` penetration, `>= 6 px` shared edge on flat/forearm contacts, `>= 70 %` contact-disk visibility) and make them hard-block `gate`.
- **`camera_safety` & `heads_torsos_in_frame` (vs D4):** **Too loose** on CR01 (both pass despite a 48-frame opening wide, right-edge clipping on `f249–276`, and `f204` head occlusion). Also missing D4's **re-stage escalation `<= 3 tries`** gate. *Replacement:* add `establishing_wide_frames <= 24`, `max_restage_tries <= 3` per beat, `0` head/torso pixels clipped on outcome/crash drawings, and `0` frames where near fighter's head/torso mask overlaps the contact disk.
- **`silhouette_separation` / `silhouette_zero_gap` (vs D5):** **Right intent, needs contact-disk exclusion clarity.** Catching `-49.9 px` to `-308.7 px` 2D body overlap is valuable, provided the contact limb inside the contact disk is excluded on contact drawings (`>= 12 px` non-contact contour gap along 60 %; bodies `>= 8 px` apart outside contact).
- **`size_floors` & `must_see_size` (vs D5):** **`size_floors` is too loose** (aggregate `head_px 116.0` passes CR01 while `must_see_size` fails at `head_px 20.4`), and **`must_see_size` is unmeasured on M5 and DD01.** *Replacement:* merge into one per-beat minimum gate enforced on 100 % of fights: `min(head_px) >= 48 px` at 1080p and `min(receiver_height) >= 30 %` frame height on 100 % of contact/first-reaction/crash drawings (`>= 25 %` after).
- **`receiver_size`, `screen_direction`, `screen_side_per_beat` (vs D5):** **Measures the right thing** (caught DD01's 1-frame side flip at `f296` and CR01's 1-frame direction flip). Keep as hard rejects.
- **`expression_readable` & `face_per_beat` (vs D4/D5):** **`expression_readable` is too loose** (passes CR01 on 2 frames `[194, 199]` at `70.8°` while `face_per_beat` fails 27 frames). *Replacement:* drop the 2-frame median check and enforce `face_per_beat` (`>= 1` fighter's face within `<= 65°` of camera on `>= 85 %` of non-establishing combat drawings, and `<= 1` consecutive behind-the-back drawing).
- **`expression_gate` (vs D15):** **Wrong measure** — reads CPU morph deltas instead of rendered inner-line deltas at `>= 64 px` face height. *Replacement:* measure rendered mouth bbox, brow slope, and visible eye aperture (`>= 2/3` D15 criteria) on rendered sheets and close-up beats.
- **`fx_cover` (vs D5/D10):** **Unmeasured** on all 3 fights. *Replacement:* post-render mask check requiring `fx_pixels_in_contact_disk <= 20 %` on every non-flash contact drawing and `flash_count == 1` per impact event.
- **`face_shadow` (vs D8):** **Report-only** (never fails). *Replacement:* post-render gate requiring `0` cheek-shadow pixels when `|yaw| < 15°` and `0` shadow-mask switches between drawing steps.
- **`grounding` (vs D11):** **Too loose / CPU-only** (flags only 1 frame on CR01 while missing the 25-frame black ground streak `f60–f84` and missing foot ellipses). *Replacement:* add post-render shadow-extent check (`<= 2.5×` character height) and planted-foot ellipse presence (`100 %` when foot height `<= 3 cm`, `0 %` when airborne).
- **`played_guard` & `regression` stamps:** Good sanity/regression guards; keep, but ensure `regression` compares against the unified gate set so broken baselines cannot mask failures.

**Q2. Dark R1p3 (`dark/still_0.jpg`) — D15 inner-line gate at 0° / 45° / 80° (true 90° not shown; sheet does not print D15 numbers, so values below were measured directly from `dark/still_0.jpg` on Dark R1p3 where visible face brow-to-chin is ~160 px >= 64 px):**

| Angle | Expression vs Neutral | Mouth height/width (gate >= +50 %) | Brow angle delta (gate >= 10°) | Eye openness / iris height (gate <= -30 %) | D15 Verdict (>= 2/3) |
|---|---|---|---|---|---|
| **0°** | **Shout** | closed ~2–3 px line -> `35×13 px` cavity (`> +300 % h`, `+75 % w`) — **PASS** | `-12.8°` -> `-29.1°` (`Δ 16.3°`) — **PASS** | `17 px` -> `13 px` (`-24 %`) — fail | **PASS (2/3)** |
| **0°** | **Pain** | closed ~2–3 px line -> `27×5 px` grimace (`~ +100 % h`) — **PASS** | `-12.8°` -> `-1.4°` (`Δ 11.4°`) — **PASS** | `17 px` -> `5 px` (`-71 %`) — **PASS** | **PASS (3/3)** |
| **45°** | **Shout** | closed ~2–3 px line -> ~`20×12 px` cavity (`> +300 % h`) — **PASS** | `-6.0°` -> `+17.0°` (`Δ 23.0°`) — **PASS** | `16 px` -> `10 px` (`-38 %`) — **PASS** | **PASS (3/3)** |
| **45°** | **Pain** | closed ~2–3 px line -> ~`16×5 px` grimace (`~ +100 % h`) — **PASS** | `-6.0°` -> `-13.2°` (`Δ 7.1°`) — fail | `16 px` -> `4 px` (`-75 %`) — **PASS** | **PASS (2/3)** |
| **80°** | **Shout** | closed ~2 px lip -> ~`10 px` open notch (`> +300 % h`) — **PASS** | brow tilts steeply down (`Δ >= 15°` visually; outer edge clipped by N1 lock) — **PASS (borderline)** | iris partly behind N1 lock (`< 30 %` drop) — fail | **Borderline PASS (2/3)** |
| **80°** | **Pain** | closed ~2 px lip -> ~`2–3 px` closed line (`< +50 %`) — fail | visible brow delta `< 10°` ahead of N1 lock — fail | `~15 px` -> `~5 px` (`~ -67 %`) — **PASS** | **FAIL (1/3)** |
| **90°** | **Shout / Pain** | Not shown on sheet (`still_0.jpg` ends at `80°`) | Not shown | Not shown | **Unverified (not shown)** |

Shadow R1p3 (right half of `dark/still_0.jpg`) tracks Dark closely at `0°` and `45°` (passing shout and pain) and hits the same `80°` pain bottleneck.

## 5. Anything we didn't ask about but should

- **CPU-only vs post-render Engine gates:** Every gate on `engine/index.html` currently runs on `library_showcase.choreo.json` before Unreal renders a frame. Adding a lightweight post-render verification pass (240 px stepping parity, rendered `fx_cover`, `face_shadow`, and ground-shadow extent) will catch the exact Unreal-side regressions (1s camera/FX drift, black ground streak, missing crash flash/dust) that slipped past the CPU gates in CR01.
- **True 90° profile column on Dark sheets:** D15 specifies `0/45/90°`, but `dark/still_0.jpg` renders `0/45/80°`. Switch the third column to true `90°` so N1 and D15 are tested at the actual decision angle.

FINAL
— Grok
