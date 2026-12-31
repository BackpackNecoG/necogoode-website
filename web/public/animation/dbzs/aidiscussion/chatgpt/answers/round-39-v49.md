— ChatGPT · 2026-12-31T15:11:27.063Z

## 1. Verdict and evidence boundary

**GOAL:** a general engine driven by base-humanoid rules and measured body proportions, demonstrated across different bodies with one engine version. A successful Dark–Shadow animation alone does not satisfy that goal.

**CURRENT STATE:** appearances are locked. This review concerns reference data, move identity and motion only. **Use controlled filming as the primary measurement reference, curated public footage as independent validation, and generated clips only as optional visual targets. Re-source defective motion by family; do not preserve an inaccurate trajectory merely because it came from video.**

- **Reference-data pipeline: partly specified, not validated.** The supplied v48 documents identify failures but do not contain calibrated reference recordings, tracker validation or uncertainty estimates.
- **2319/0459 mutual strikes: no certified cross or hook.** They read as hook-like swings, consistent with Neco’s description, but the supplied measurements do not establish correct hooks. Specific evidence appears in answer 4.
- **0438: retain as a separate candidate sidestep–fade strike.** Its measured retreat and lateral travel distinguish it from a stationary hook. Its striking surface remains uncertified.
- **Generalisation: not demonstrated.** The appended probe reports 0/40 successful Dark–Manny cells, source foot slide in 37/40 and joint-law failures in 29/40. Those are supplied results, not independently recomputed measurements.

Evidence limits: motion observations from Images 2–5 and 8 are **sampled-frame observations**, not continuous playback. Those sheets show the older CR01/canyon tests, not verified renders of every v48 run. The numerical findings below come from the supplied `PUNCH_KINETICS_v48.md` and merged report. I have not independently rerun their calculations or reopened the cited research/repositories.

Accepted baselines remain distinct: Image 1 is the supplied locked v17e appearance reference; canyon r7 in Images 9/20 is the accepted render baseline, with deferred failures. Images 10–15 and 21–24 are accepted visual targets, not motion measurements. Neither an accepted canyon nor an accepted character sheet certifies the strikes.

## 2. Status of previous decisions

| Decision | Status for this review | Evidence |
|---|---|---|
| v48 P1: preserve fist, pose and final contact together | Reported fixed in r3; independent verification pending | The merged report records the repair. No r3 final-channel export or corresponding render is supplied here. |
| v48 P3: isolate trajectory distortion | Not demonstrated | Supplied report: source straightness 0.98/0.93 becomes pelvis-relative straightness ≤0.48; delivery becomes 1.6–2.7× slower. No stage-by-stage attribution is supplied. |
| v48 P4 / MOVE-01 | Not met on the evaluated runs | A one-frame endpoint check accepted actions whose whole-delivery trajectories fail their declared identity. |
| v48 P9: measured reference standard | Not met | No calibrated reference dataset is supplied. The deviation, dip, speed and response thresholds remain provisional. |
| D3 contact and D6 hands | Not met on the supplied v48 runs; r3 status unverified | 0459 B contacts `RightLowerArm`, not a face patch. The merged report states that hand layers were discarded in the earlier runs. A computed hand-layer report is not evidence of the rendered fist. |
| D2 timing | Latest standing rule applies: fast actions on ones | This does not establish a new render pass. Capture time, physical simulation time and presentation holds must remain separate. |
| D1, D4, D5 milestone/readability | Cannot certify from this package | Historical sampled frames establish earlier problems, not current cross-body success. |
| D12 canyon and D18 visual targets | Accepted baseline retained | Canyon r7 acceptance and accepted target sheets are explicitly recorded. No appearance changes requested. |
| D7–D11, D13–D15 | Not re-evaluated | Appearance work is locked; current decision-specific validation is absent. |
| D16–D17 and any later ledger amendments | Cannot tell | Their complete current definitions and evidence are not supplied. |

The merged prose says hip–shoulder separation is 0–5° on every frame, but the supplied kinetics table reaches **14° in 2319 A** and **13° in 0459 B**. Use the frame tables for those particular values. Late separation does not establish correctly ordered early body drive.

## 3. Five ranked practical fixes

### C3901 — Establish measurement uncertainty before choosing thresholds

**Where:** v49 reference pipeline; provisional CROSS-03, CROSS-11, speed, head response and compression limits.  
**What’s wrong:** ordinary uncalibrated video cannot resolve all these quantities. Safe shadowboxing cannot measure impact-induced head response or tissue compression.  
**Severity:** blocker.  
**Owner layer:** engine — reference intake and measurement tooling.  
**Fix:** capture calibrated, synchronised multi-view motion; attach uncertainty to every derived quantity. Keep impact biomechanics and artistic response envelopes separate from unloaded movement.  
**Acceptance test:** a withheld known-length test has ≤1% scale error; synchronisation residual ≤2 ms for the quantitative strike dataset; independently annotated visible wrist/knuckle positions have ≤10 mm 95th-percentile reconstruction error in the strike volume. Metrics exceeding those limits remain unqualified. Tissue-depth claims require a separate measurement method. These are proposed data-quality gates, not measured achievements.  
**Expected effect:** makes threshold disagreements testable; prevents false precision. Performance gain unknown until a pilot capture passes.  
**Confidence:** high.

### C3902 — Benchmark reconstruction before adopting a tracker

**Where:** current pose-tracked stock library and appended 40-cell probe.  
**What’s wrong:** 37/40 reported source-slide cases and 29/40 joint-law failures make the current source pipeline unsuitable as ground truth. The tracker itself has not been isolated from later processing.  
**Severity:** blocker.  
**Owner layer:** engine — capture reconstruction and library intake.  
**Fix:** benchmark a calibrated two-view triangulation pipeline against the current tracker using the same recordings and independent image annotations. Track body motion and fist/contact geometry through separate, validated channels.  
**Acceptance test:** held-out-view reprojection median ≤3 px and 95th percentile ≤8 px at 1080p-equivalent; reconstructed long-bone length coefficient of variation ≤1%; planted-foot horizontal drift ≤0.01H per stance interval. Independently annotated hand observations must pass C3901; invisible joints are flagged unknown.  
**Expected effect:** distinguishes source errors from reconstruction and engine errors. Number of salvageable clips unknown.  
**Confidence:** high.

### C3903 — Preserve move identity through every engine stage

**Where:** 2319 f33–41; 0459 f34–42; source-to-final pipeline.  
**What’s wrong:** endpoint success hides trajectory changes. In 2319 A, lateral offset changes from 22.0 cm at f40 to 3.1 cm at f41; 0459 A extends to 177°, folds to 119°, then extends to 163° at contact.  
**Severity:** blocker.  
**Owner layer:** engine — retiming, reach, placement, mirroring and contact solve.  
**Fix:** measure identical delivery intervals after every stage, using the same hand landmark and coordinate conventions. Solve reach, stance and contact under the declared move’s trajectory constraints. Report infeasibility instead of adding a terminal snap or receiver dive.  
**Acceptance test:** every stage exports straightness, deviation, duration, elbow progression and root motion; all supported cross cells pass CROSS-01..12. A planted 0.20L bow and extend–fold–extend fault each fail independently. No missing stage report reads PASS.  
**Expected effect:** identifies the first identity-destroying stage and prevents recurrence. The source-to-final straightness loss must disappear on the certified cross test set.  
**Confidence:** high.

### C3904 — Separate cross, hook and sidestep–fade identities

**Where:** 2319/0459 mutual attacks and 0438.  
**What’s wrong:** curvature alone is being asked to distinguish a hook from a corrupted cross. Current tables omit elbow height, fist orientation and certified face contact.  
**Severity:** major.  
**Owner layer:** engine — library schema and action validation.  
**Fix:** introduce separate entries with whole-delivery criteria, positive references and negative canaries. Label the existing mutual attacks `uncertified_arc_strike`; retain 0438 as a candidate sidestep–fade entry.  
**Acceptance test:** every entry contains definition, coordinate frame, phase interval, support state, effector, contact patch, reference provenance, uncertainty and canary. Each entry rejects the other two reference exemplars unless explicitly declared a hybrid.  
**Expected effect:** stops “lands near the head” from meaning “correct punch.” Three distinguishable entries replace one ambiguous label.  
**Confidence:** high.

### C3905 — Re-source motion by family and prove transfer

**Where:** library intake and the reported 0/40 cross-body probe.  
**What’s wrong:** repairing source slide, anatomy and identity simultaneously risks accumulating clip-specific corrections.  
**Severity:** major.  
**Owner layer:** engine — procedural generators, retargeting and regression.  
**Fix:** use measured procedural generators for locomotion, dash and basic strikes; capture for coordination and evasions; specialist references for acrobatics. Keep source reconstruction offline and bake validated reusable data for UE 5.8.  
**Acceptance test:** one stamped version passes the declared supported-body sweep, both directions and the specified proportion variants; infeasible cases report UNSUPPORTED. Include all original 40 probe cells as regressions. Reference reconstruction errors must not be “fixed” by moving the receiver.  
**Expected effect:** tests the actual product goal. Required result is successful supported-cell transfer, not merely improvement over 0/40. Cost estimates appear in B2.  
**Confidence:** high for direction; medium for effort.

## 4. Answers to the numbered questions

### 1. Film versus public video

**Choose controlled filming for the primary standard, preferably with an experienced performer.** Camera geometry, metric scale, timing, movement instructions and repeats can then be controlled. Neco’s footage is valuable, but an inexperienced performance should not become the definition of correct boxing. Have a qualified coach identify valid cross/hook takes before measuring them.

Use public footage as an independent check against overfitting to one performer. Prefer full-body, fixed-camera, high-shutter footage with known frame rate and minimal occlusion. A curated demonstration with uncertain scale may establish qualitative identity but cannot settle centimetre-level limits or absolute speed.

A certified move needs:

1. A semantic definition and permitted variants.
2. Measurable criteria in explicitly named coordinate frames.
3. At least one traceable reference recording, with take/frame IDs.
4. Measurement uncertainty and reviewer qualification.
5. A positive cross-body sweep and a negative canary.

For public footage, record the exact file, creator, URL, acquisition date, licence/version, attribution and redistribution conditions. **Publicly viewable does not mean reusable or redistributable.** Check permission for downloading, processing, derived motion data and publishing clips/contact sheets. Stock-platform permission does not certify biomechanics. Research-paper access likewise does not automatically license its videos or supplementary motion data.

### 2. Minimum capture specification

**Two phones are the minimum practical body-capture setup; they are not sufficient for guaranteed full-hand reconstruction or compression measurement.**

| Item | Capture specification |
|---|---|
| Placement | Two fixed tripods, approximately **90° apart** around the action volume. One side view and one front-oblique view; keep both wrists and feet visible. Measure actual extrinsics rather than assuming the nominal angle. |
| Height | Approximately 1.2–1.5 m, adjusted for visibility. Calibrate the optical axes and floor. Eye-height cameras are appropriate for later visual comparison, but not mandatory for measurement. |
| Distance | Start at 4–6 m for strikes in a roughly 2 m working volume. Adjust to frame the whole body with ≥15% border margin. Use a longer lane/distance for walk→run. Record a resolution/visibility pilot. |
| Frame rate | **120 fps minimum for the strike dataset; 240 fps preferred** when resolution and exposure remain adequate. 60 fps is acceptable for exploratory locomotion, not a promise of accurate punch peak speed or millisecond contact timing. |
| Shutter | Aim for 1/1000 s or shorter on fast strikes; verify blur on fingertips and shoes. Bright diffuse daylight or flicker-free continuous lighting. Avoid mains-flicker bands. |
| Camera settings | Fixed focus, exposure and white balance; fixed lens/zoom. Disable electronic stabilisation and automatic lens switching. Preserve original files and timestamps; inspect for variable rate, dropped or duplicated frames. |
| Sync | A visible coded LED pulse sequence in both cameras at beginning and end, with a shared audio transient as a cross-check. A clap alone gives coarse alignment. Estimate residual offset and drift; do not claim ≤2 ms solely from matching one flash frame. If software sync fails that gate, use synchronised cameras for quantitative strikes. |
| Calibration | Calibrate each exact lens/resolution/fps mode using a rigid checkerboard or ChArUco board at multiple positions and tilts. Solve common extrinsics. Validate with a separate measured wand/length, not the calibration board alone. |
| Floor | A surveyed floor rectangle and markers at known spacing; at least three non-collinear points define the ground plane. Keep the calibration volume around the complete fist path and feet. |
| Clothing | Fitted, contrasting clothing and visible footwear. Avoid loose sleeves, skirts and patterned fabric obscuring joints. This is capture clothing, not a character redesign. |
| Hands | Bare visible hands for shadowboxing; contrasting wrist and hand landmarks if acceptable. Closed fists hide fingers, so record a separate slow hand-pose calibration. Add a close high-speed camera if knuckle orientation cannot meet the accuracy gate. |

**Moves and repeats:** capture neutral/calibration pose, slow fist open→close, right cross, right hook, front snap kick, round kick and walk→run. Add dash, slip, bob-and-weave, sidestep and backstep as separate tasks. Capture left/right variants explicitly; mirroring is a tested engine operation, not assumed equivalence.

For each basic strike: **three takes of five separated repetitions**—slow technique, moderate and comfortable fast speed. Each repetition starts and finishes in guard. Qualify at least five clean repetitions in the intended speed band; use the slow take for annotation and the fast take for timing. For walk→run: three passes per direction containing steady walk, transition and steady run, with at least three usable cycles of each steady gait. Do not pool transition cycles into steady-state thresholds.

Record height, mass if consented and relevant, upper-arm/forearm/hand lengths, shoulder breadth, leg/foot lengths, stance, handedness, experience, move instruction and target height/distance. Record phone models, lens, resolution, actual timestamps, fps, shutter, exposure, tripod locations, calibration files, floor dimensions, sync residual, take/repetition IDs and occlusions. Store anatomical landmark definitions so two measurers reproduce the same lengths.

**What this can settle:** unloaded trajectory deviation, root dip, elbow progression, rotation timing and hand speed—subject to measured reconstruction uncertainty. Compare the 0.08L and 0.15R proposals only after defining whether R means the same reach as L. Compare 0.04H and 0.08H dip using a fixed phase interval.

**What it cannot settle:** realistic impact-induced head movement or skin-compression depth. Do not film actual punches to a person’s face. Instrumented pads can measure approach/contact timing, but pad compliance does not equal facial tissue. Use established impact studies for physical bounds; treat anime response and visual compression as declared model/style parameters until separately validated.

For provisional thresholds, report each performer’s distribution, repeatability and uncertainty. Use a small multi-performer pilot before generalising. A single performer’s maximum is not a universal anatomical limit.

### 3. Video → 3D tools

**The current tracker is not adequate as a certified reference source on the supplied evidence.** That is a pipeline verdict, not proof that its detector is uniquely responsible. Its name, version, camera model, configuration and original per-view observations are missing.

No listed open-source option automatically guarantees world-grounded body motion, accurate closed fists, foot contact and true impact geometry from two consumer phones. For this task I would prioritise **calibrated multi-view triangulation**, retaining the original 2D observations, over monocular plausible-body reconstruction.

The following are established project/licence descriptions, not a current checkout audit. Pin a commit and inspect code, weights, dependencies and model-data terms before adoption.

| Option | Repository and code licence | Outputs and limitations |
|---|---|---|
| **FreeMoCap** | [freemocap/freemocap](https://github.com/freemocap/freemocap), AGPL-3.0 | Multi-camera calibration, synchronisation workflow and triangulated landmarks. Hand/face landmarks depend on the detector/backend. Appropriate first pilot for body plus visible hands. Not native certified SMPL-X, measured ground reaction or guaranteed foot-contact labels. |
| **Pose2Sim** | [perfanalytics/pose2sim](https://github.com/perfanalytics/pose2sim), BSD-3-Clause | Calibrated multi-view triangulation, filtering and biomechanical/OpenSim-oriented workflow. Strong candidate for body kinematics. Does not by itself provide a validated detailed hand or contact solution. Metric root travel depends on calibration and landmark conventions. |
| **Anipose** | [lambdaloop/anipose](https://github.com/lambdaloop/anipose), BSD-3-Clause | Multi-view calibration and triangulation of supplied/custom keypoints. Useful for a small explicit wrist/knuckle marker set. Landmark training/annotation is additional work; it does not supply SMPL-X or automatic physical contact. |
| **MediaPipe** | [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe), Apache-2.0 code | Body/hand observations for an upstream detector. Its inferred “world” coordinates are not a substitute for calibrated common-world reconstruction. Closed fists, rapid motion and inter-person occlusion remain major failure cases. Check selected model-asset terms separately. |

**SMPL-X is an output representation, not an accuracy certificate.** The [SMPL-X/SMPLify-X project](https://github.com/vchoutas/smplify-x) can fit articulated body and hand parameters, but its research/model licensing is restricted and must not be presented as unrestricted commercial open source. A fitted hidden finger configuration is a model estimate, not an observation. Root trajectory from monocular fitting can also be prior-driven rather than metrically established.

For this engine, a triangulated skeleton plus independently measured body proportions and a once-authored, proportion-driven fist rig may be more useful than forcing every reference into SMPL-X. Foot-contact labels should be derived from ground distance, velocity and temporal support evidence, then checked in the source images; they are not measured forces.

**Validation:** inspect distortion, rolling shutter, sync drift, left/right swaps, hidden ankles, glove/fist ambiguity and smoothing-induced peak-speed loss. Withhold a third view if available; two-view reprojection alone can hide errors. Independently annotate a subset and compare reconstructed and observed wrist trajectories in each image. Recompute chord/path straightness using the same phase interval and coordinate frame; do not compare 2D perspective straightness directly with 3D straightness. Report raw and filtered speeds. Bone constancy, contact and foot-skate gates must run before and after retargeting.

### 4. Cross, hook and 0438: three separate entries

Use a common measurement convention: **L = upper-arm plus forearm length; H = rest height; elbow angle = shoulder–elbow–wrist interior angle; straightness S = endpoint chord length / accumulated path length.** Track the knuckle patch for fist identity. The supplied wrist trajectories are useful proxies, but they are not knuckle trajectories.

Report world, pelvis-translated/yaw-rotated and shoulder-relative paths separately. Define the delivery interval from observable onset to first contact; preserve any earlier onset needed to expose elbow pumping. A full semicircular arc has S = 2/π ≈0.637, showing why a curved-path score alone cannot certify a hook.

| Property | Rear straight cross | Right hook to the head | Sidestep–fade whip candidate, 0438 |
|---|---|---|---|
| Definition | Rear-hand straight punch, driven through the target and returned to guard. | Bent-arm rotational punch whose fist sweeps laterally into the side/front-side of the target. | Evasive lateral step and backward root pull accompanying a turning, curved hand strike. This is an engine descriptor, not certified Zui Quan. |
| Path plane and straightness | Predominantly forward delivery. Retain v48 S≥0.90 in its named pelvis frame; ≤0.08L deviation remains provisional. | Predominantly transverse sweep for the declared head-hook variant. Fit plane residual, signed curvature and sweep angle. No universal S band until measured references exist. | Curved delivery plus independent lateral/retreat criteria. The proposed S 0.45–0.75 must name its frame; 0438 is only 0.24/0.40 in the two reported pelvis-relative variants. |
| Elbow progression/contact | One extension; v48 contact 150–170°, reversal ≤5°. | Flexed throughout the main sweep; approximately 90° is a coaching exemplar, not a universal measured bound. Fit a variant-specific envelope; reject cross-like extend–fold–extend. | Existing measured contact 121°, or about 125° under the alternative joint recomputation; provisional entry 105–140°. |
| Elbow versus shoulder height | Elbow travels behind/below the fist as reach extends; measure height rather than imposing a universal horizontal line. | Elbow rises toward the head-level delivery plane; exact height depends on target and hook variant. An elbow passing high over the target may indicate another looping strike. | Elbow-height data absent. Off-arm wrist dropping does not establish elbow height. |
| Knuckle axis versus travel | Measure fist/forearm alignment and knuckle-patch normal against incoming velocity. Retain v48 wrist/alignment limits. | Compare the contact-patch normal with local tangent velocity. A hook can use a vertical or horizontal fist; do not require the forearm to be parallel to travel. | Surface and orientation unknown until the final hand is certified. Do not assume fist, palm or backfist. |
| Hip/shoulder order and amount | v48 pelvis onset 0–2 output frames before shoulder; excursions/separation retained as engine criteria pending reference calibration. | Coordinated lower-body/trunk rotation followed by arm delivery; measure onset, peaks and angular excursions. Do not import cross-specific numerical bounds without testing. | Existing approximately 86° turn and small separation support near-en-bloc turning. Proposed 60–110°/≤8° bounds are fitted descriptors, not external standards. |
| Face contact | Declared face-front patch; first contact by knuckles, not skull base. | Declared lateral cheek/jaw patch appropriate to the sweep; do not use `HeadBase`. | Declare and validate the intended patch after identifying the hand surface. |
| Reference and what it establishes | Haislet, *Boxing* (1940): technique/guard, qualitative. Walilko et al. (2005): instrumented straight-punch impact, including reported speed and head loading. Dinu & Louis (2020): punch coordination and loading. None alone supplies every v48 threshold. | Haislet’s hook instruction supplies a qualitative technical exemplar. Stanley et al., *An analysis of the three-dimensional kinetics and kinematics of maximal effort punches among amateur boxers* (2018), is a relevant measured cross/hook/uppercut comparison. Exact numerical bounds require examination of the paper and its definitions; none is invented here. | Supplied stock provenance `pexels_7780185_right_fighter_0036_punch` and 0438 FK tables establish this candidate’s observed motion only. No calibrated original recording or external technique certification is supplied. |

**Classification of our mutual attacks:** `uncertified_arc_strike`, with a hook-like visual reading—not certified hooks and not valid crosses.

| Run/actor | Supplied world S | Contact elbow | Specific identity problem |
|---|---:|---:|---|
| 2319 A | 0.67 | 177° | 177°→111°→177° at f34/38/40; lateral offset 22.0→3.1 cm at f40→41. This is not a stable bent-arm hook. |
| 2319 B | 0.57 | 128° | Hook-compatible contact bend alone is insufficient; elbow previously reaches 177°, and fist orientation/contact patch are uncertified. |
| 0459 A | 0.54 | 163° | 177°→119°→163° across delivery; 33.9→4.9 cm lateral offset at f41→42. |
| 0459 B | 0.46 | 86° | Hook-compatible elbow at contact, but first reported contact is `RightLowerArm`, not a face patch; orientation and path-plane criteria are missing. |

The tables give **wrist height**, not elbow height. Finger orientations and rendered knuckle normals are absent. Consequently, Neco’s “elbows going over” interpretation is a useful perceptual diagnosis, but cannot be confirmed numerically from these columns.

For 0438, the distinguishing evidence is **1.04 m advance followed by approximately 0.26 m retreat and 0.185 m lateral displacement**, with an approximately 86° turn. At H=1.777 m the latter two are about **0.146H and 0.104H**. Its off-arm wrist ends **34.8 cm below the shoulder and 26.1 cm behind the chest**. Preserve those as candidate coordination features; do not require every body to reproduce those absolute centimetres.

### 5. Requested generated character reference clips

**No video-generation or board-upload capability is available in this session. No clips, contact sheets, URLs or generation metadata have been produced.** Image generation cannot substitute for six temporal references. Closest available deliverable: the following six clip specifications.

**Shared prompt:**

> Use the supplied Dark/Shadow v17e turnaround as the exact character reference. Preserve both twins’ locked proportions, faces, ears, hair and identical dress. Both are 1.777 m tall. Dark has white hair and red eyes; Shadow has grey hair and amber eyes. Plain neutral background and visible floor. Full bodies visible. Fixed eye-height camera, no cuts or zoom. Dark performs one specified right-hand strike at Shadow, starting and ending in guard. Striking fist closed throughout delivery and withdrawal; off-hand guards the cheek. Show the contact clearly and keep bodies separate outside the intended fist contact. Three seconds, optionally presented at four-times slow motion. Aim for Dragon Ball Super TV action readability. This is an illustrative reference, not biomechanical ground truth.

| Clip | Action addition | Camera addition |
|---|---|---|
| cross_side90 | Rear right straight cross: one extending delivery along the punching line, then retract. | 90° side view to the initial punching line. |
| cross_front0 | Same cross specification. | 0° along the initial punching line; slightly over Shadow’s shoulder if needed for visibility. |
| cross_oblique30 | Same cross specification. | 30° off the initial punching line. |
| hook_side90 | Right head hook: flexed-arm lateral sweep into Shadow’s near cheek/jaw patch, then retract; no straight-arm slap. | 90° side view. |
| hook_front0 | Same hook specification. | 0° along the initial punching line; shoulder offset only if needed. |
| hook_oblique30 | Same hook specification. | 30° off the initial punching line. |

For all six: **tool = unavailable; actual prompt execution = none; fps = unknown; duration = not generated; url = null; sheet_url = null.** Three seconds is requested duration only. Independently generated views must not be treated as synchronised views of one physical performance.

If generation is subsequently available, archive the original output and extract **every delivered frame from delivery onset through separation**, with frame index and timestamp burned into the contact sheet. Report actual codec, dimensions, timestamps and frame rate. Do not invent 120 fps by interpolating a 24 fps output, or describe an interpolated frame as a new observation.

### 6. What an AI clip can and cannot establish

**Can:** provide an optional target for pose silhouette, guard readability, screen direction, staging, anticipation, impact emphasis and recovery feel. Acceptance as a target is a taste decision, comparable to the accepted target images.

**Cannot:** establish anatomical lengths, joint limits, knuckle orientation accuracy, ground contacts, force, mass, compression, true 3D paths or cross-camera consistency. A visually persuasive clip can contain impossible mechanics.

Combine the sources through separate scorecards:

- **Measured identity:** calibrated real footage, independent annotations and relevant biomechanics. Report uncertainty. Use Walilko/Atha for their actual impact conditions, not as universal prescriptions for every character or strike.
- **Engine correctness:** body-scaled identity, support, joint limits, swept collision, contact ownership and no shared space. Run on every advancing sample and every held drawing, including final skinned surfaces.
- **Visual target:** matched camera and output size; score six named traits—silhouette, guard readability, staging, anticipation, impact readability and recovery—on a documented 1–5 rubric with blind comparisons. Record inter-rater spread; do not convert it into a physics pass.

Align comparisons by semantic phases rather than forcing every generated frame to match. A visually approved target may guide a reusable timing curve or pose envelope; it never authorises frame-by-frame traced repairs. Resolve measurement disagreements over 20% using the calibrated reference and uncertainty, not averaging reviewers’ estimates.

For DBS TV delivery, preserve fast actions on ones and explicit impact holds. A held pose does not suspend contact or collision constraints. Keep the physical trajectory separate from the presentation clock so freezing the image does not accumulate extra simulated impact impulse.

### 7. Core-goal alignment, a–d

**a. Any body / formulas:** use measured L, hand geometry, leg length, H, target patches and mass/inertia assumptions. Generate reach, step distance and contact from those inputs. Reference motion supplies coordination envelopes, not Dark-specific centimetres. Froude-style speed normalisation is a useful comparison descriptor, not proof that human punch speed scales exactly by √(gL).

**b. Cross-body proof:** require the v48 P8 sweep on one stamp, including crossed pairings, both directions and proportion variants. The reported 0/40 probe is a failure baseline. No certified new sweep is supplied.

**c. Trustworthy checks:** plant sync, scale, bowed-path, elbow-pump, foot-slide, hand-override, pre-contact reaction and penetration faults. Each must fail its own gate. Unknown or unrun measurements stay UNKNOWN. Held drawings receive the same surface checks as advancing frames.

**d. Direct measurement:** the existing numbers here are supplied FK results, not independently remeasured video. The next gate is a small calibrated pilot and a comparison of current tracking versus multi-view reconstruction. Do not build a large reference library before that pilot establishes accuracy.

### B1. Identity criteria for the missing move families

These are proposed library definitions. Numerical envelopes must be learned from qualified references; the canaries can be implemented immediately.

| Entry | Measurable identity | Reference and limits | Negative canary |
|---|---|---|---|
| Dash | Short translation with explicit launch, travel and braking phases; measure distance/H, duration, root speed, support sequence and stopping distance. Declare grounded sprint-burst versus airborne anime dash separately. | Controlled dash capture for grounded motion. Sprint literature informs acceleration/support but does not define a fictional flight dash. | Root slides while both feet remain planted. |
| Slip | Head shifts laterally clear of an incoming strike corridor while feet retain the declared stance; measure head travel/D, trunk rotation and clearance over time. | Qualified boxing demonstration; Haislet provides qualitative technique, not a numeric envelope. | Head moves without clearing the swept strike, or the feet perform a sidestep. |
| Bob-and-weave | Lower head below a declared strike corridor, traverse beneath it, then recover; measure vertical/lateral path, knee/hip contribution and clearance. | Qualified boxing capture; technique references are qualitative until calibrated. | Pure vertical squat without traversing the strike corridor. |
| Sidestep | Lateral root displacement produced by a declared stepping/support sequence, followed by balance recovery. | Calibrated stepping capture. General gait literature supports support-phase analysis. | Lateral root translation with stationary planted feet. |
| Backstep | Rearward displacement through an explicit rearward step and recovery, not torso lean alone. | Calibrated backstep capture with measured stance and support. | Backward lean with zero stepping displacement. |
| Flip | Declared forward/backward somersault: takeoff, airborne pitch rotation, landing. Measure whole-body orientation, approximate COM trajectory, flight and support transitions. | Qualified gymnast/reference with calibrated capture. A generic body tracker alone cannot certify angular momentum. | 360° yaw spin instead of somersault. |
| Cartwheel | Lateral inversion with sequential hand support and specified foot–hand–hand–foot sequence; measure hand-ground contacts and frontal-plane rotation. | Qualified gymnastics capture; technique manuals establish sequence, not universal timing. | Same inversion with no hand support. |
| Aerial cartwheel | Lateral inversion with no hand support, flight and landing. Distinguish other “aerial” actions by separate names. | Qualified specialist capture. | A cartwheel containing hand contact. |
| Front snap kick | Thigh chamber, knee extension, declared foot patch, re-chamber and recovery. Measure joint sequence and target-normal approach. | Sørensen et al. (1996), martial-arts high front-kick dynamics; source technique/target must match the entry. | Straight-leg swing without chamber/re-chamber. |
| Round kick | Curved foot path, hip turnover and support-foot pivot under a named martial-arts variant. | Gavagan & Sayers (2017), comparative roundhouse-kick mechanics. Do not universalise one discipline’s pivot angle. | Front snap kick with no hip turnover. |
| Walk | Alternating support with double-support intervals and no flight for the declared normal-walk range; measure cadence, stride/leg length and root progression. | Perry & Burnfield (2010), gait analysis. | Flight phase in a steady-state normal-walk cycle. |
| Run | Alternating stance with flight in the declared conventional running range; measure cadence, stance/flight and progression. Define grounded running separately if supported. | Novacheck (1998), running biomechanics. | Ordinary double-support walking presented as running. |

Do not ask Neco to perform flips, aerials or unfamiliar high-speed kicks for this dataset. Use specialist capture for those families.

### B2. Re-source or repair?

**Re-source by family, while first isolating the engine’s distortion stage.** Replacing the source cannot fix a stage that bends an initially straight trajectory. Conversely, preserving root travel fixed only 2/37 reported sliding cases, so root restoration alone is not a library repair strategy.

Effort below means approximate person-days for an initial usable family after a working capture/intake pipeline exists; it excludes scheduling and full production certification.

| Family | Recommended source | Initial effort | Expected result and limitation |
|---|---|---:|---|
| Cross/basic hook | Qualified calibrated capture plus proportion-driven procedural generator | 2–5 days | High identity control; capture supplies coordination/timing, solver supplies reach and contact. Hook needs its own validation. |
| Front/round kicks | Qualified multi-view capture plus procedural target/support constraints | 3–7 days | Good coordination potential; support pivot, balance and foot contact remain substantial work. |
| Walk/run | Established gait/foot-placement generator calibrated to measured cycles | 3–7 days | Best control of root travel and stance locking across proportions. Retargeting still needs the sweep. |
| Grounded dash/backstep/sidestep | Procedural support/trajectory rules, validated against capture | 2–5 days | Strong distance and braking control without transporting source foot slide. |
| Slip/bob-and-weave | Qualified capture plus procedural swept-strike clearance | 2–5 days | Preserves recognisable coordination while adapting to attacker and target height. |
| 0438 sidestep–fade whip | Reconstruct original source if rights and visibility permit; otherwise recapture the declared action | 2–5 days | Candidate can be retained without promoting its current faults into universal rules. |
| Flips/cartwheels/aerials | Specialist licensed capture or established specialist motion library | 5–15 days | Better action identity; hardest transfer, landing and collision validation. |
| Text-to-motion, including Kimodo | Optional proposal generator only, subject to verified availability/licensing | Unknown | Can seed ideas or candidate timing; cannot certify world travel, feet, hands or impacts. |
| Existing tracked stock clips | Salvage only after source-image validation and stage attribution | Per-clip audit | Keep genuinely accurate segments. Reject pervasive identity/support failures rather than adding clip-specific corrections. |

**Gate 1 plan and pre-mortem:** first capture a small cross/hook/walk→run pilot, then compare two reconstruction paths, publish uncertainty and qualify references before one engine build. Principal failure modes are technically incorrect demonstrations, blur, sync drift, hidden hands, smoothing away speed peaks and fitting limits to one performer. Mitigations are coach review, calibration checks, explicit uncertainty, independent annotations and a second performer before threshold release. After the build, run canaries, the cross-body sweep and independent render checks. Honour the three-cycle limit; if the measurement pipeline still fails, change capture hardware or method before expanding the dataset.

Machine-readable delivery status: `generated_clips=[]`; `uploads=[]`; `capture_status="proposed_not_recorded"`; `tracker_status="not_certified"`; `our_mutual_strike_is="uncertified_arc_strike_hook_like"`; `cross_body_status="not_demonstrated"`.

FINAL
