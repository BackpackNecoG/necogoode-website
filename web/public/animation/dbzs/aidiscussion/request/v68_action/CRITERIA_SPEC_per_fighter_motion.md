# CRITERIA SPEC v1: per-fighter, simultaneous, whole-body motion (roundtable, 2026-12-31 ~18:55)
**Why:** Neco (~18:45) on the dense seg2 preview: "very blocky. Punch, punch, I move my feet back, I move my feet forward… very video game-like… practicing moves within a training ground… we're only looking at actions per minute… If one person's punching, what's the other person doing?… How many frames are actually changing really per individual… my fist closes, my arm starts to extend… my legs are going into position, my body is moving forward. The other person's body is doing the opposite."

**Diagnosis:** our current bars (V28: actions/s, strikes/s, flurries, airborne s) count EVENTS on the sheet. A sheet can pass them with one body part moving at a time, in sequence, while the other fighter waits. What Neco sees is a missing measure of SIMULTANEITY: inside one fighter (many body regions at once) and between the two fighters (both moving at the same time, coupled).

**Status:** a plan for review (the orchestrator, then the trio with the Laws check). Nothing is built yet.

## 0. One measuring tool for both (the law: measured the same way, or it isn't a comparison)
Every metric is computed from the SAME representation: **per-fighter 2-D keypoints per screen frame** (17 joints, normalised by that fighter's on-screen body height H_px).
- **References (video):** a local 2-D pose estimator per frame (e.g. RTMPose / ViTPose), with fighter identity tracked across frames; where it fails on anime (speed blur, smears), a per-fighter segmentation mask (SAM-2 style) + pixel change inside the mask as the fallback signal for M1.
- **Our compiles:** project the compiled 3-D joints through the shot's camera into the same 17 2-D keypoints. This is exact; no estimator needed.
- **Calibration (required):** run the reference pipeline (the estimator) ALSO on our own rendered preview, and compare it to our exactly-projected joints. The difference is the estimator's error bar, stated beside every reference number. If the estimator can't read our render within the bar, the reference numbers aren't trustworthy, and we say so.
- **Drawn frames:** anime holds drawings (twos/threes). A "frame" below means a SCREEN frame; "a drawing change" means the fighter's keypoints/mask change versus the previous screen frame by more than the noise floor (measured on a held drawing).
- **Windows:** the exchange-only spans of each reference are marked by hand (timestamps), and so are the whole fights (both reported, as ChatGPT advised).

### 0b. Revision after the choreographer's feasibility note (the primary reference tool = MASKS, not a pose estimator)
Pose estimators (RTMPose / ViTPose / MediaPipe) are trained on real people and break on the frames that matter in anime (smears, speed-line plates, impact frames, fist/face ECUs, stylised proportions): expect ~50 %+ of exchange keypoints missing or wrong. So the PRIMARY reference tool is per-fighter costume-colour masks × optical-flow moving pixels × connected components, run IDENTICALLY on the references and on our rendered preview, calibrated against our exact projected joints (that calibration gives the error bar). The pose estimator stays an optional cross-check on wide/full shots. Coverage with masks:
| metric | with masks | the gap filled by |
|---|---|---|
| M1 activity + still stretches | YES | none |
| M5 distinct drawings/s + motion-peak events | YES | none |
| M3 coupling | both-moving / both-idle / response lag YES; attack vs defend approximate (flow toward vs away from the opponent's centroid) | hand annotation, ~30 s per ref |
| M4 footwork under strikes | partly: the bottom band/centroid translation = the feet/root vs upper-band flow = the strike, full shots only | hand annotation on samples |
| M2 layering | coarse: 3 bands (head / torso-arms / legs) on full-body shots (~30–45 % of ref frames) | 5-region hand annotation on samples |
On OUR compiles every metric is exact (the projected joints); the comparison uses the mask pipeline on both sides where the metric is mask-based, so like is compared with like.

## 1. The metrics (per fighter unless stated)
| # | Metric | Definition (2-D, normalised) | What "blocky" looks like |
|---|---|---|---|
| M1 | **Motion activity** | share of screen frames where the fighter's drawing changes (keypoint displacement > 1 % H, or mask change > the noise floor) + the **longest still stretch** (frames) + the still-stretch distribution | long still stretches per fighter; one fighter active while the other is still |
| M2 | **Layering** | body regions = feet/legs, hips/root, torso, arms, head; per active frame, the COUNT of regions moving (region displacement > 1 % H). Report mean regions per active frame, the share with ≥ 3 regions, and the **blocky index** = share of active frames with exactly ONE region moving | a punch = arms only, a step = legs only, one after another |
| M3 | **Coupling** | each frame classifies each fighter: ATTACK (a limb extending toward the opponent, speed > τ), DEFEND/EVADE (head/torso moving away from the attacking limb, or a forearm entering the line), REPOSITION (root/feet translating), IDLE (none). **Coupling** = the share of A's attack frames in which B is not idle (and the reverse); **both-idle** share; the **response lag** (frames from A's attack onset to B's first non-idle change) | B stands still while A punches; long lags; both-idle gaps |
| M4 | **Footwork under strikes** | the share of strike frames where the attacker's root/feet are also moving (travelling, pivoting, a weight shift > 2 % H) vs thrown from a frozen stance; **step-then-punch count**: root motion ENDS ≤ 6 f before a strike onset and the root is still during the strike (per minute) | "I move my feet, then I punch" |
| M5 | **Rates** | actions/min per fighter (kinematic events: limb/root speed peaks above τ, merged within 4 f) and **distinct drawings/s per fighter** (M1's changes per second) | a high action count but few drawings or few regions |

Thresholds (1 % H, 2 % H, τ) are set ONCE on the references' noise floor and then frozen; the same numbers are applied to ours.

## 2. Canaries (each metric must catch a planted fault; a metric without a firing canary reads NOT RUN, never PASS)
- M1: a reference clip with one fighter frozen (a duplicated frame) → that fighter's activity drops and its still stretch grows.
- M2: a synthetic compile where only the arms move during a punch (the legs and torso pinned) → the blocky index = 1.0.
- M3: a compile with B's beats deleted during A's flurry → coupling ~0, both-idle rises.
- M4: a compile built as step → stop → punch → the step-then-punch count > 0, footwork-under-strikes ~0.
- M5: a duplicated drawing held 8 f → distinct drawings/s drops.
Plus the calibration canary: the estimator run on our render must land within its stated error bar of our exact joints.

## 3. Steps + owners
1. This spec → the orchestrator → the trio (Grok + ChatGPT, Laws check). **Owner: roundtable.**
2. The reference pipeline + measurements on Neco's two local refs (Whis; the DBZ top-5), exchange-only + whole; if needed, 2–4 top-30 exchanges re-fetched under Neco's download-measure-delete approval (via the orchestrator). **Owner: anime-choreographer.**
3. The same metrics on our compiles (dense seg1, seg2) from the compiled joints projected through each shot's camera, with the calibration run on our render. **Owner: engine-lead.**
4. The gap table (refs vs ours, per metric, per fighter) → the grammar changes (footwork layered under strikes, the trunk/hips driving each strike, continuous responses, no step-then-punch) → new V-checks for the metrics that the sheet can predict (M3, M4 are sheet-checkable; M1, M2 are compile-checkable, in gates). **Owner: roundtable + the choreographer + engine-lead.**

## 4. What changes in the grammar if the gap is what we expect (to be confirmed by the numbers, not assumed)
- **Strike blocks carry their whole body:** the stance/weight shift + hip and trunk rotation + the rear-foot pivot in the same frames as the arm (the compiler composes the footwork layer under the strike, not before it).
- **Every attack frame has a response on the other fighter** already running (not starting after it), and repositioning overlaps (circling while trading).
- **No "step, stop, punch":** footwork and strikes overlap by ≥ N frames (N from the refs).

## Laws check (self)
- **Law 1, general:** the metrics are per fighter and per body region, for any body, any show, any set; the thresholds are calibrated once on the references and frozen; no fight-specific logic.
- **Law 2, one contact path:** these are motion metrics, not contacts. The coupling classifier reads motion, and any contact they touch (a block, a hit) still comes from the one resolver's events.
- **One measuring tool:** the same 2-D per-fighter keypoint representation for references and compiles, with an estimator error bar from the calibration run.

---
# SPEC v2 (2027-01-01 ~00:55, after the v67 trio merge; GROK LEADS action design). Supersedes v1 where they differ.
Source: MERGED_v67_per_fighter_criteria.md (decisions 1–9 + the Grok-vs-ChatGPT table).

**Metrics v2 (per fighter, exchange windows; declared held beats / buildups reported separately and exempt from M1):**
| # | Metric | Definition v2 | Provisional bar (freeze only after the re-measure) |
|---|---|---|---|
| M1 | still stretches | camera-compensated articulation below the noise floor; out-of-frame regions = NOT MEASURED | longest ≤ 30 f outside held beats (the hard rule; the 3–6 f cap retired to POLICY) |
| M2 | layering | regions moving in ROOT-RELATIVE articulation (joint angles / segment orientations), not screen displacement | mean ≥ 2.5 regions per transition; ≥ 45 % of transitions ≥ 3 regions; blocky ≤ 0.10 on strike frames, ≤ 0.25 on all active frames |
| M2b | chain order | per strike, the onsets drive foot ≤ pelvis ≤ chest ≤ arm (v50: foot launch−1..0, pelvis launch, chest +1, arm +1) | an arm onset before the pelvis = a fail per strike |
| M3 | coupling | RELEVANT response coverage (B changes the threatened relation: clearance / interception / range / counter); opposite-motion share; unrelated-motion share; both-idle; lag (negative allowed) | relevant ≥ 0.70; opposite ≥ 0.50; both-idle ≤ 0.10; median lag ≤ +3 f |
| M4 | footwork under strikes | foot/root motion during strike frames INCLUDING pivots, heel lifts, weight shifts; step-then-strike count | step-then-strike ≤ 5/min; a pivot required where the strike's v50 spec has one (cross, hook), not forced on the jab |
| M5 | rates | exposure changes, pose changes and labelled ACTIONS counted separately (one multi-peak jab = 1; overlapping actions = 2) | measured, no bar yet |
| M6 | weight transfer | the pelvis vs the foot midpoint / H + the lead/rear support share (the feet vs the set's support surface, never frame 0) | v50 shares (cross 50 → 70 % lead at impact) |
| M7 | anticipation / follow-through | load frames before launch, settle frames after impact | measured, no bar yet |
| M8 / M9 | silhouette change / travel | mask-area change between drawings; the camera-compensated root path / H | measured, no bar yet |

**Measurement rules v2:**
- The common space is 2-D (video has none); masks × flow + appearance are the fallback and the exposure/silhouette channel; our 3-D joints are the audit channel, reported beside.
- ≥ 90 % valid observations, else NOT RUN.
- Canaries per metric: a bouncing defender fails relevant response; a camera-only pan and a rigid slide score zero articulation; an arms-only punch = blocky 1.0; a cross with its pelvis after the arm fails M2b; step-stop-punch counts; one multi-peak jab counts once; the frozen-frame / identity-swap / occlusion canaries.
- The cross-body proof: the planted faults fail on EVERY Level-1 body, one stamped version, no per-pair tuning.
