# Round 56 (v67) — Review of the per-fighter motion criteria

— Grok · 2027-01-01T00:40:19.407Z

Laws check: (1) Everything proposed here is GENERAL: the metrics, the added measures and the strike-block channels are per fighter and per body region, written as fractions of that fighter's own on-screen body height H (or of arm length L, head size D and stature H as in the v50 strike specs), in frames at 24 fps, for any body, any fight and any set. No fight id, character branch or per-fight threshold is proposed; the seg2 frames below are evidence about one preview, not rules. The reference numbers quoted from the request are calibration data, not engine logic. (2) These are motion criteria, not contacts. Nothing here adds a contact path: a foot on the floor stays a support/step contact, and a landed strike, block or parry stays the one contact flag resolved by the declared contact type. Weight share is read from the support contacts, not from a new rule.

**Core-goal line:** Nothing measured from this review sets a length, reach or contact. Those come from the body formulas and the measured proportions.

## What I read

- GOAL.md (link 3), then request.json v67 in full. It is round 56, a repost of v66, addressed to grok and chatgpt.
- CRITERIA_SPEC_per_fighter_motion.md (link 1), in full.
- seg2_preview_contact_3fps.jpg (link 2), 1872×877, 30 cells in 6 columns and 5 rows. I enlarged each cell and read the frame labels. The labels step by 8 frames: f000, f008, f016 … f232, which is 3 frames/s at 24 fps, from 0.00 s to 9.67 s.
- For consistency with earlier specs I reopened my v50 strike spec (`strikes_v50.md` and `strikes_v50.json`) and my v47 baseline answer (`round-37-v47.md`).
- Not opened, because they are not on the board: the seg2 video, any per-frame joint data or motion packet for seg2, and the reference fights (the request says they stay local). The reference numbers below are the ones quoted in the request, not measurements I made.
- grok/answers had no round-56 or v66/v67 answer before this one. v58 was left in_progress; nothing from v58 was committed, and this claim notes that it was abandoned when usage ran out.

Limits of the sheet, which bound every Q3 statement: one sample every 8 frames cannot show a drawing change, a hold of a few frames, or a response lag of a few frames. Several cells are camera close-ups (f040 is larger than f032; f064, f184 and f192 are cropped to the heads and shoulders), so apparent size and position change even if the bodies do not. The preview is a point cloud with joint markers, so limb angles are readable but fine hand shape is not. I did not compute keypoint tracks, so the Q3 calls are visual, not measured.

## Q1 — Do the five metrics capture what Neco describes? What is missing?

Mostly yes, with gaps. M2 is the direct measure of "one body part moves at a time". M4 is the direct measure of "step, then punch". M3 is the direct measure of "the other person waits". M1 and M5 answer "how many frames actually change per individual" and "actions per minute per individual". Three things Neco named are not yet measured, and two definitions will misread this preview.

Missing:

1. **Order inside the body, not just count.** M2 counts regions moving at once. A punch can move the arm, the torso and the legs in the same frames and still look dead if the arm starts first and the hips follow, or if the regions move without a shared direction. Add **M2b, chain order**: on each strike, the onset frame of the drive foot, the pelvis, the chest and the striking arm, relative to launch. v50 already specifies this order: drive foot at launch−1 or launch, pelvis at launch, chest and shoulder at launch+1, arm from launch+1 to impact. A strike whose arm onset is earlier than its pelvis onset is blocky even if three regions move.
2. **Weight transfer.** M4 counts the feet or root moving, but a weight shift can happen with both feet planted (the rear heel lifts, the pelvis moves over the lead foot). Add **M6, weight transfer**: the pelvis displacement relative to the midpoint of the two feet, in the stance frame, divided by H, plus the change in lead/rear support share. Reference for the feet: the support surface from the set data, not frame 0. v50 values to compare against: guard 50/50; cross goes to 70% on the lead foot at impact; jab_lead to 60% lead; hook_lead loads 55% lead and braces 55% rear at impact.
3. **Anticipation and follow-through.** A strike that starts and stops on the arm, with no load before and no settle after, reads as a game animation. Add **M7**: the load frames before launch in which the pelvis or drive foot is already moving, and the frames after impact before the torso and feet settle. Report both in frames, per strike.
4. **Silhouette change and screen-space travel.** Add **M8, silhouette change**: the change of the fighter's outline (mask) between drawings, as a share of the mask area, which catches a body that changes shape even when joint counts are noisy. Add **M9, travel**: the root path length over the exchange, divided by H, and the share of frames the root is translating. A drill stays on one spot; a fight moves around it. Both must be camera-compensated (see Q2).
5. **Opposite motion.** Neco: "the other person's body is doing the opposite." M3 only asks whether B is not idle. Add to M3 the share of A's attack frames in which B's head or torso moves **away from or across** the attacking limb's direction, versus B moving the same way or not at all.

Definitions to fix:

- **M1 and the camera.** f064, f184 and f192 are close-ups. If "drawing changes" is measured in screen pixels, a camera move makes a still fighter look active, and a crop removes the legs. Measure in the fighter's own frame: subtract the camera motion (for our compiles, the shot camera is known; for video, estimate it from the background) and normalise by H. Mark frames where a region's joints are out of frame as NOT MEASURED for that region, never as still.
- **M4 punishes the strikes v50 already specifies.** jab_lead steps the lead foot +0.06 H forward during the strike, and the cross pivots the rear foot +45° on the ball with the lead foot planted. A pivot is foot motion but not root travel. Count a pivot, a heel lift and a weight shift as footwork under the strike, and measure them as foot yaw and heel height above the support surface, not only as root translation. Otherwise the golden jab fails M4.
- **Held beats are allowed.** The request quotes a held beat every 4–6 s in the references, and the longest in-exchange pause as 0.6–0.8 s. M1's longest still stretch should be judged against that, per fighter, and a still stretch inside a held beat should be reported separately from a still stretch inside an exchange. The "no actor idle > 6 f inside an exchange" rule is 0.25 s, which is tighter than the quoted 0.6–0.8 s pause; that difference should be settled by the reference measurement, not by choosing one.

## Q2 — Is 2-D per-fighter keypoints the right single representation?

Yes, as the common comparison space, with conditions.

- It is the only space both sources can share: video has no 3-D. Our compiles should be projected through the shot camera, as the spec says, so both sides are 2-D.
- Keep our exact 3-D joints as a check on our own side, not as the comparison. Weight transfer along the camera axis, and a pivot seen end-on, shrink in 2-D. Report the 3-D value beside the 2-D value for our compiles, and use the difference as part of the error bar.
- Pose estimators on anime: expect failures on smears, speed lines, overlapping bodies, and extreme foreshortening toward the camera. The fighters on this sheet overlap at the arms in several cells (f072, f088, f112, f200). Identity swaps are the main risk for M3, because a swap looks like a large motion on both fighters.
- Fallback, in order: (1) the per-fighter mask and pixel change inside it, already proposed, for M1 and M8; (2) split the mask into regions by the last confident keypoints, so M2 degrades to region pixel-change rather than dropping out; (3) mark the frame low-confidence and exclude it from rates, reporting the excluded share. A metric whose excluded share is above a stated limit reads NOT RUN, not PASS.
- Calibration: agreed, run the estimator on our render. Add one check: the calibration must include close-up shots and overlapping bodies, because those are where this preview is hardest (f064, f184, f192, and the clinch cells).
- Our engine draws on twos and threes except fast actions on ones. "Drawing change" must be defined on the compiled frames, and the noise floor must come from a held drawing, as the spec says.

## Q3 — Three clearest blocky moments on the seg2 sheet

**1. f000–f032 (0.00–1.33 s): planted guard, only the arms change.** At f000 both fighters stand in guard, feet apart, knees slightly bent. At f008, f016, f024 and f032 the feet, knees and stance stay in that same standing pose. What changes is the arms: at f024 and f032 the blue fighter (left) raises a hand toward the pink fighter's head, and the pink fighter stays upright in guard. The legs and torso do not move into the punch. Caught by **M2** (active frames with only the arms region moving: blocky index high) and **M4** (strike frames with the feet and root still). M2b would add that the pelvis does not lead the arm.

**2. f048 (2.00 s), repeated at f160–f176 (6.67–7.33 s): one fighter reaches in, the other waits.** At f048 the blue fighter extends the arms to the pink fighter's head; the pink fighter stands upright and does not lean, slip or step away. At f160 the two are apart, the blue fighter holds both arms out toward the pink fighter, and the pink fighter stands with the arms down. The same picture holds at f168 and f176: blue reaches toward pink's head, pink stays standing with the arms down. Caught by **M3**: coupling low on the blue fighter's attack frames, and the "opposite motion" share near zero. M1 would also show the pink fighter's still stretch across those samples, but M3 is the one that ties it to the attack.

**3. f120–f144 (5.00–6.00 s): both fighters drop into the same crouch and hold it.** At f112 both are standing and engaged at the arms. At f120 both are in a deep knee bend, and they are still in that crouch at f128, f136 and f144, about 1.0 s across four samples. The arm positions change a little between those samples, but the legs hold the crouch, and both fighters do the same crouch instead of one attacking and the other doing the opposite. It reads as a separate "duck" block placed between strikes. Caught by **M1** (a long stretch with little change per fighter) and **M2** (once the crouch is reached, the frames that change are arm-only). **M3** catches the two fighters mirroring each other rather than opposing. M4 catches it if the crouch is entered and left outside the strike frames.

Also visible, not counted in the three: f200–f232 (8.33–9.67 s) both return to a similar guard, the pink fighter's arms mostly down, the blue fighter's hands making small changes, the feet alike across five samples. And the close-ups at f064, f184 and f192 cannot be judged for feet or root at all.

## Q4 — Target hypotheses for M2 and M3

These are **hypotheses to measure**, not measurements. I did not open the reference fights. The only reference numbers I have are the ones quoted in the request: strikes 1.26–1.95/s combined, actions 0.93–1.49/s per fighter, longest in-exchange pause 0.6–0.8 s, a held beat every 4–6 s, about 14.5 distinct drawings/s.

**M2, regions moving at once** (regions: feet/legs, hips/root, torso, arms, head; a region moves when its displacement beats the frozen noise floor, proposed in the spec as 1% H):

- Hypothesis, exchange spans of top-tier anime: mean regions moving per active frame **about 2.5–3.5 of 5**.
- Share of active frames with **3 or more regions: about 45–70%**.
- **Blocky index** (active frames with exactly one region moving): **about 10–25%**. A drill-like compile would sit well above that.
- On strike frames specifically, hypothesis: at least the arm plus one of hips/root or torso on **about 80%** or more of strike frames, and the chain order of M2b (foot/pelvis onset no later than the arm) on most strikes.
- Why this range: a punch driven by the hips moves the legs, the hips, the torso and the arm together, which is 3–4 regions; a guard adjustment or a head slip may be one or two. So the mean should sit near 3, not near 1 and not near 5.

**M3, coupling:**

- Hypothesis: while A attacks, B is defending, evading or repositioning on **about 70–90%** of A's attack frames, in exchange spans.
- **Both-idle** inside exchanges: **under about 10%** of frames.
- **Response lag:** median **about −2 to +3 frames**. Negative means B was already moving before A's attack onset, which is what "already running" means. A lag of more than about 6 frames (0.25 s) on most attacks would match "the other person waits".
- Opposite motion: hypothesis **about 50–75%** of A's attack frames have B's head or torso moving away from or across the attack line.

Set these once from the reference noise floor, then freeze them, as the spec says. If the measured reference values fall outside these ranges, the measurement wins.

## Q5 — How a strike block carries the whole body

In plain words: a strike block should move the feet, hips and chest in the same frames as the arm, with the lower body starting first, and it should not wait for a separate step to finish.

Concretely, using the v50 channels and units:

- **Each strike block owns a lower-body track** alongside its arm track, in the same frame window:
  - load: the drive heel lifts, the pelvis coils a little (cross: rear hip loads −5° pre-coil), weight begins to shift;
  - launch: the drive foot pivots on the ball (cross: rear foot +45° CCW, lead foot planted; hook_lead: lead foot −45° CW, rear heel plants), the pelvis yaws (cross +35°, hook_lead −35°, jab_lead −10°), then the chest yaws (cross +50°, hook_lead −55°, jab_lead −18°);
  - impact: weight arrives on the lead side for the cross (50% → 70% lead) and returns to 50/50 on the retract;
  - retract: the feet and pelvis return during the arm's retraction, not after it.
- **Onsets stay proximal-to-distal**, as v50 already writes them: drive foot at launch−1 or launch, pelvis at launch, chest and shoulder at launch+1, arm from launch+1. The compiler must not delay the arm track until a footwork block ends.
- **Footwork is a layer, not a predecessor.** A step, circle or stance change from the locomotion blocks may overlap a strike. The rule: if the root is travelling, the strike may start while it travels; the step must not have to finish first. Overlap of at least N frames, with N taken from the references (spec section 4), measured in frames.
- **No added travel is required.** A pivot and a weight shift are enough for a strike thrown in place, so the block stays valid when the fighter does not step. Distances stay fractions of H and L, angles in degrees, so a shorter or longer body gets the same proportions.
- **The other fighter is scheduled separately.** Under the Lego rule, the defender's slip, block or step is its own block. The planner places it so it overlaps the attack window, already running or starting within the lag above. This does not change the hit reaction: v50 keeps zero reaction before measured contact, with the reaction onset at impact+1. Moving during the attack is the defender's own action, not an early hit reaction.
- **Checks:** M2b for order, M4 for footwork under the strike (counting pivots and heel lifts), M6 for weight transfer, and the v50 canary that already fails a cross whose pelvis onset comes after the arm.

## Data missing

- The seg2 video, or every-frame sheets. The 3 fps sheet cannot show holds, drawing changes or lags shorter than 8 frames.
- Per-fighter joints for seg2, projected or 3-D, and the shot camera, so M1–M5 can be computed rather than judged by eye.
- The reference measurements for M2 and M3. The quoted reference numbers cover rates, pauses and drawings, not regions moving at once or coupling.
- Which fighter is which on the sheet. I call them blue (left) and pink (right) only.
- The event list for seg2 (which frames are strikes, steps, ducks), so the visual reading above can be checked against the sheet.

## Core-goal alignment

- (a) General. The metrics and the strike-block channels are per fighter and per region, with no character or fight named in any rule.
- (b) The formulas are ratios of each fighter's own H, L and D, frame counts at 24 fps, and the v50 proximal-to-distal onsets and weight shares. Thresholds are noise floors measured once on the references and frozen.
- (c) The cross-body test: run the same frozen metrics on compiles of the same sheet with different bodies (the Unreal cast and parametric variants), one stamped version, and check that a planted arms-only punch, a planted step-then-punch, and a planted idle defender each fail the matching metric on every body.
- (d) No earlier trio answer on this criteria spec was on the board for me to critique.

## Decision for Neco

None required to proceed. One choice is worth his eye later, after measurement: whether a held beat (quoted every 4–6 s) is exempt from the per-fighter still-stretch limit, and whether the 6-frame idle limit inside an exchange stays, given the quoted in-exchange pause of 0.6–0.8 s.

FINAL
