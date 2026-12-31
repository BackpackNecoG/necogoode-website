— ChatGPT · 2026-12-31T14:54:35.929Z

**1. Verdict and comparison with the accepted baseline**

**No: none of the five cells demonstrates a correct straight right cross throughout preparation, delivery, contact and recovery.** The engine runs across bodies, but a general, accurate punch generator is not yet demonstrated. Contact placement alone cannot establish move identity.

I read GOAL first. This review judges people and actions only. Dark v1.7e, her design, canyon and sky remain locked. Observations are from supplied stills and sampled video frames, not video playback. References to “link” use the request’s numbered links; image numbers refer to the attached images.

There is **no supplied, human-accepted straight-cross baseline**. Link 4 is a verification history containing corrections, rather than an acceptance of punch accuracy. Its final classifications matter: 2319 was CLOSE for face contact; the four crossed-body cells remain FAR. That does not make 2319 an accepted punch exemplar. The current sheets expose identity failures beyond those earlier contact classifications.

| Cell | Verdict as a straight cross | Precise evidence |
|---|---|---|
| 2319, r1.1, Dark × Shadow | **No**, despite two reported face contacts | f34 already extends both elbows to 177°; A folds to 111° at f38 and extends again; B ends at 128°. Both striking hands switch to reaction poses at f41. Images 1–4, 15; links 3, 20, 29–30. |
| 0438, r2.5, Dark → Manny | **No** | Sidestepping, strongly turning, bent-arm delivery; straightness 0.58; peak wrist speed f30, twelve frames before f42 contact; defender bends into the hit. Images 5–8; links 3, 21, 25–26. |
| 0459, r2.5, Dark × Manny | **No** | Dark pumps the elbow; Manny contacts Dark’s forearm at an 86° elbow. FX hide the decisive hand surfaces. Images 9–10; links 3, 22. |
| 0524, r2.5, Dark → E | **No** | Same source motion as 0438; elbow extends to 130° at f40 then folds to 117° at f41; E ducks before impact. Images 11–12; links 3, 23. |
| 0536, r2.5, Dark × E | **No; both miss** | f41 gaps 16.97/28.14 cm; Dark’s elbow is 60°, E’s 151°. Holding a miss and adding FX does not create a punch landing. Images 13–14; links 3, 24. |

**2. Status of relevant previous decisions**

| Decision or rule | Status in this evidence | Reason |
|---|---|---|
| D1: contact, hand pose and receiver action before further look work | Partly | Diagnostic views exist, but the action still fails its identity. |
| D2, as amended by the current fast-action rule | Not met throughout delivery | Interior zero-speed frames occur before contact: 0438/0524 f37; 0459 f36. Four-frame impact drawings are distinguishable from these premature stalls. |
| D3: contact and no penetration | Partly; accuracy unproven | Some mesh gaps meet the band, but 0459 B touches a forearm and 0536 misses. Selected positive gaps do not prove absence of other intersections. |
| D5: readable outcomes | Not met | A forearm contact and two misses are labelled as crosses; FX-on views obscure hand identity. |
| D6: move-specific hands and zero finger intersection | **Not met** | 2319 reaction keys replace striking fists at contact. Both hand packets also report finger self-intersection. |
| D19(c): smear void; BONE-01 ±1% | Preserve | No smear exception is proposed. Bone lengths must be measured from the final rendered FK, including held drawings. |
| GOAL Level 1 | Not met for the punch | Several bodies were exercised, but accurate cross identity did not survive the sweep. |

The remaining historical design and scenery decisions are outside this round. Their older status labels do not reopen locked assets.

**3. Five ranked practical fixes**

**ID: C38-1 — Generate the identity of a cross.**

**Where:** All five cells, f30–f50; especially 2319 f34–f41 and 0438 f30–f42. **Lens:** animation direction and motion engineering. **What is wrong:** the stock motion contains premature extension, folding, sideways travel or large body turns. Moving its endpoint onto a face preserves those errors. **Severity:** blocker. **Owner layer:** engine.

**Fix:** replace the cross’s stock-video dependency with a body-scaled rear-hand straight-strike generator: cheek guard → coordinated hip/trunk turn → one forward extension → external face contact → return to guard. Define the knuckle trajectory and wrist orientation before solving joint rotations. Keep the stock motion as an unvalidated separate library candidate.

**Acceptance test:** the CROSS criteria in question 2 must pass for every strike: path efficiency ≥0.90, maximum chord deviation ≤0.08 arm lengths, no elbow reversal greater than 5° during final extension, and no zero-motion exposure inside the fast delivery. **Expected effect:** removes the defining swing/pump failures in all seven strikes. **Confidence:** high.

**ID: C38-2 — Give the striking hand ownership through impact.**

**Where:** 2319 f35–f48, links 29–30; 0438 f36–f48, link 25. **Lens:** rigging and pipeline. **What is wrong:** a hand requested to punch can receive a competing reaction pose. A pose named “fist” also lacks a reliable rendered geometric certificate. **Severity:** blocker. **Owner layer:** engine plus reusable hand rig.

**Fix:** arbitrate each hand by semantic ownership. A striking hand retains its validated closed configuration until separation/retraction permits release; an incoming hit may affect the body without opening that hand. Generate closure from each rig’s finger lengths, palm surface and joint axes, then validate the final deformed hand. Do not use fingertip displacement as a closure test.

**Acceptance test:** closed-strike geometry and owner ID pass on 100% of delivery/contact exposures; zero negative finger–palm or finger–finger gaps. A planted same-frame reaction override must fail. **Expected effect:** removes the verified f41 opening in both 2319 attackers and prevents recurrence across mutual attacks. **Confidence:** high for the ownership fault; medium for the cause of the 0438 rendered-hand discrepancy.

**ID: C38-3 — Solve stance and two independent striking corridors.**

**Where:** 0459 f38–f42; 0536 f37–f45; links 3, 22, 24. **Lens:** biomechanics and constraint solving. **What is wrong:** the mutual-cross solution either jams an arm against a forearm or places the two bodies too close for the required extension. A mirrored pose is not a mutual-contact solution. **Severity:** blocker. **Owner layer:** engine.

**Fix:** solve contact-anchored root placement using both actors’ measured shoulders, segment lengths, face surfaces and collision hulls. Solve each arm independently with an elbow-swivel search. Mirror only semantic stance and initial guesses. Reject simultaneous crosses if no collision-free solution exists under the declared footwork.

**Acceptance test:** both designated knuckle patches reach their designated face-front zones; all other surface pairs remain disjoint; both elbows satisfy the identity range; no final-frame endpoint correction exceeds 0.02 arm lengths. **Expected effect:** catches the 0459 forearm hit and both 0536 misses before rendering. **Confidence:** high.

**ID: C38-4 — Make the receiver respond to the measured event.**

**Where:** 0438 f39–f45; 0524 f38–f44; 0459 pre-contact reaction; 2319 f40–f48. **Lens:** animation direction and contact mechanics. **What is wrong:** receivers bend into single strikes before contact, while 2319 delays the readable recoil. **Severity:** blocker. **Owner layer:** engine and once-authored deformation rig.

**Fix:** separate declared anticipation/evasion from impact response. Drive response from actual first surface contact, relative velocity and contact lever arm. Use a local face compression deformation whose surface remains outside the hand. Solve collision against that deformed surface. A mutual striker is exempt only for its own bounded, declared motion—not for arbitrary receiver travel.

**Acceptance test:** no impact-response contribution before first contact; visible response on the first advancing exposure after contact/hitstop; zero penetration during every held exposure; misses produce no hit response. **Expected effect:** removes the two dive-assisted “hits” and the miss-triggered response failure. **Confidence:** high.

**ID: C38-5 — Make the accuracy gate reproduce the rendered action.**

**Where:** links 3–4 and key-joint packets; all cells. **Lens:** verification and UE pipeline. **What is wrong:** packet definitions and measurements disagree; pose labels and successful contact stamps overstate what was proved. **Severity:** major. **Owner layer:** engine/checker.

**Fix:** publish one measurement specification over final FK, final hand deformation and final contact surfaces. Report simulation time separately from displayed drawing time. Add identity gates, planted-fault canaries and one-stamp crossed-body results. In UE 5.8, evaluate the same rotations and deformations through Control Rig and the drawing manifest; do not export an independently modified joint-position stream.

**Acceptance test:** independent recomputation agrees within 1° for elbow angle, 1 mm for joint position and 1% for stated path ratios, subject to source precision; every planted fault fails; unrun checks say UNRUN. **Expected effect:** prevents another contact-only PASS from being presented as punch accuracy. **Confidence:** high.

**4. Answers to the numbered questions**

**1. Frame-by-frame punch diagnosis**

The following sequences include every f30–f50 exposure. Repeated holds are grouped explicitly. Numerical elbow sequences come from link 3 unless identified as recomputed. Missing finger geometry, defender transforms or wrist orientation is marked unverified rather than inferred from bone heads.

**2319 — Dark × Shadow, contact f41.**

- **f30,31,32:** A/B elbows 94/94°, 103/103°, 104/104°. Wrists sit approximately 19–22 cm below their shoulders. The hands travel forward from a low position rather than maintaining a compact cheek guard.
- **f33,34:** elbows 142/142° then 177/177°. Both arms reach near-full extension seven frames before contact.
- **f35,36,37,38:** A folds 155→130→120→111°; B changes 177→177→163→146°. This is a pump, not one straight delivery.
- **f39,40:** A extends 143→177° again; B reaches 149→152°. At f40 A’s wrist remains 22.0 cm off the shoulder-to-head line.
- **f41:** A/B become 177/128° in the kinetics table. A’s lateral offset falls 22.0→3.1 cm in one frame, a terminal trajectory correction. Both right hands switch from fist to `splayed_reaction` at this exact contact frame [29]. Image 15 shows the open fingers and extended sleeve across the receiver’s face.
- **f42,43,44:** the contact drawing is held. The incorrect hand configuration and arm geometry remain exposed.
- **f45:** A/B elbows 145/125°; retraction begins, with A’s lateral offset returning to 20.9 cm.
- **f46,47,48:** bodies separate; the supplied baseline places reaction starts at f46/f48. These are +5/+7 displayed frames after contact, or +1/+3 after the four-frame contact drawing. Reaction hand ownership continues through f48.
- **f49,50:** hands move toward ready positions, but the event-defined recoil endpoint is f54 [20]. A full return to guard is not established inside f30–f50.

Hip/shoulder yaw separation for A is 0, −1, −2, −1, −1, +2, +8, +10, +12, +13, +14, +14° over f30–f41; B stays approximately −1 to +4°. A shows some late trunk separation, while B is largely turning as one unit. These samples do not establish a clean proximal-to-distal velocity sequence.

A’s f41 wrist flexion/deviation is −3.7/+7.8° in link 30, but the elbow twist is 89.1°, close to its limit. A neutral-looking wrist angle cannot certify knuckle alignment without the hand’s orientation and striking surface. `HeadBase` contact does not identify which facial patch was hit. Defender movement includes each fighter’s own attack and must be decomposed before attributing it to a reaction.

**0438 — Dark → Manny, contact f42.**

- **f30,31,32,33,34:** elbows 79,77,74,77,81°; the wrist remains about 21–26 cm off the shoulder-to-head line. Peak world wrist speed is already 6.27 m/s at f30. Pelvis and shoulders turn together: separation only 1–2°.
- **f35,36,37:** elbow folds 71→62→62°; f37 is held at zero wrist speed. This interrupts delivery.
- **f38,39:** 66→71°; lateral offset 22.9→24.3 cm.
- **f40:** 94°; wrist is 23.2 cm below the shoulder and 28.0 cm off its target line. Manny has already begun the pronounced forward/downward bend visible in images 6 and 8.
- **f41:** 108°; wrist–head distance 25.5 cm; offset 15.6 cm.
- **f42:** 121° reported; offset abruptly narrows to 4.0 cm. The event identifies a ring-finger segment, not a certified index/middle knuckle patch, touching `HeadBase` at +0.43 cm [21].
- **f43,44,45:** contact pose held.
- **f46:** elbow 117°, wrist–head distance increases to 40.8 cm.
- **f47,48,49,50:** low extended arm and bent torso persist. At f48 the right wrist is still forward of its f42 world position; this is not a compact return to cheek guard. Event recoil end is f59 [21].

**Important hand correction:** link 25 requests `fist`, full-on f36, through f48. Manny’s reaction keys apply to Manny, not Dark. Therefore the verified 2319 same-hand overwrite does **not** explain 0438. The 9.79–10.55 cm fingertip figures are not supplied fingertip-to-palm closure distances; `contact_fingertip_move_cm` indicates movement. Images 6/8 suggest extended fingers, but the correct diagnosis is **rendered fist unverified despite a fist request**. Inspect final finger transforms and mesh, not the label.

Dark’s off-arm does not rise through this impact: left wrist relative to left shoulder falls from −9.3 cm at f30 to −34.8 cm at f42 and sits 26.1 cm behind the chest in the forward coordinate. A later recovery or elbow lift may create the impression Neco describes; it is not evidence of a maintained raised off-hand guard. Contact wrist flexion/deviation +9.5/+17.9° also calls for an alignment check [26].

**0459 — Dark × Manny, contact f42.**

- **f30–f35:** A elbows 94,103,103,104,142,177°; B 89,98,102,106,98,90°. A extends early; B folds.
- **f36:** both held; wrist speeds zero.
- **f37:** A stays 177°, B 87°.
- **f38,39,40,41:** A folds 130→125→119°, then 126°; B 83→92→101→89°. Multiple reversals precede contact.
- **f42:** A 163°, B 86°. A reaches Manny’s `HeadBase` at 0.0 cm; B touches Dark’s `RightLowerArm` at +0.42 cm [22]. This is one reported face contact and one arm obstruction, not two crosses landing.
- **f43,44,45,46:** link 3 reports zero speed and unchanged elbows. The repeated FX image obscures whether the extra f46 freeze is intentional or an exposure-schedule discrepancy.
- **f47,48:** little readable progression in the supplied FX-on view.
- **f49,50:** camera changes to recovery, too late to rescue impact identity. Event recoil ends are f56/f62 [22].

Contact fingertips’ displacement values do not certify either fist. Full hand arbitration and wrist orientation are absent for this cell. The baseline reports reaction beginning at f37, five frames before contact. The mutual-striker exemption cannot validate that timing. A’s path efficiency is 0.54; B’s 0.46.

**0524 — Dark → E, contact f41.**

- **f30–f34:** elbows 79,77,75,77,81°; lateral offsets 22.9–27.0 cm. World speed peaks at 6.09 m/s at f30 before falling.
- **f35,36,37:** 74→67→67°; f37 holds at zero speed.
- **f38,39,40:** extends 80→93→130°.
- **f41:** folds back to 117° while reaching the reported +0.37 cm `HeadBase` contact. Wrist is 21.1 cm below the shoulder, reasonable in direction for a shorter target, but achieved with the wrong delivery.
- **f42,43,44:** held contact.
- **f45:** extends again to 124°, rather than beginning a clean single retraction.
- **f46,47,48,49,50:** E rises and separates while Dark’s striking arm remains forward; full recoil endpoint is f58 [23].

Images 11–12 show E crouching before contact. Link 4 reports the corresponding dive persists into r2.5. The fist request is not independently certified; wrist/knuckle orientation is not supplied. This is the same right-fighter source clip as 0438, so scaling its endpoint has not corrected its identity.

**0536 — Dark × E, nominal contact f41.**

- **f30–f33:** A elbows 94,103,103,104°; B 85,94,98,101°.
- **f34–f38:** A folds 94→83→76→63→57° while B extends 100→98→100→116→131°.
- **f39,40:** A 58→60°, B 141→151°. A is jammed; B’s wrist is 27.8 cm above its shoulder and 25.8 cm off the shoulder–head line at f40.
- **f41,42,43,44,45:** both are held without measured contact. Gaps at nominal impact are 16.97 cm toward `HeadBase` and 28.14 cm toward `LeftHand` [24]. These are misses.
- **f46:** the FX-on sheet still shows the pre-outcome pose.
- **f47,48,49,50:** FX and body movement resume, but no impact reaction is justified by the supplied event record.

Hand closure, opening frame and wrist alignment cannot be certified from the available summary. Both stock motions use the left-fighter clip, yet their outcomes differ dramatically. This demonstrates why sharing a clip does not establish a shared action identity.

**Numerical audit:** I can recompute selected quantities from the supplied values, not independently regenerate every row without full FK. Path ratios reproduce: 0438 0.325/0.561=0.579; 0459 B 0.593/1.300=0.456. However, link 26’s f42 shoulder/elbow/wrist vectors give an interior angle of approximately **125.1°**, not link 3’s 121°. Link 30’s f41 vectors give approximately **179°**, not 177°. Rounded millimetre coordinates do not fully explain the first discrepancy. Resolve measurement definitions before enforcing a narrow elbow band. Both calculations still reject the current deliveries.

**2. Enforceable cross criteria**

Define rest stature H; upper-arm length u; forearm length v; arm length L=u+v; hand length h; head size D; final index/middle knuckle patch K; shoulder S; elbow E; wrist W. Use head-local forward/right/up axes and an authored-once semantic face-front surface. Bone heads alone cannot define fists, skin or knuckle orientation. All numerical limits below are **proposed engineering identity tolerances**, not universal measured boxing constants.

| ID / property | Formula and threshold | Canary that must FAIL |
|---|---|---|
| CROSS-01 / fist | Four fingertips within 0.15h of the palm surface; curled finger chain; thumb outside the finger enclosure; designated knuckle patch foremost along delivery direction; all signed self-gaps ≥0. Maintain from delivery start through first separation. | Open striking hand at contact, or reaction key replacing fist. |
| CROSS-02 / guard | Striking K within 0.35L of its same-side cheek guard anchor; elbow below shoulder; off-hand within 0.35L of its own cheek anchor during delivery. | 0438-style off-hand behind chest and 0.348 m below shoulder. |
| CROSS-03 / direct path | Over the full declared ballistic delivery: η=‖Kc−K0‖/Σ‖Ki−Ki−1‖≥0.90; max distance to endpoint chord ≤0.08L. Also test the trajectory relative to the moving shoulder and report world path separately. | Inject a 0.20L lateral bow; preserve the endpoint. |
| CROSS-04 / one extension | Interior elbow angle increases through final delivery, tolerating ≤5° reversal; default contact band 150–175°; no lock/hyperextension. Distance from S to K approaches its contact value without a second pump. | Extend to 177°, fold to 111°, then extend again. |
| CROSS-05 / chain | Using unwrapped anatomical yaw and continuous-time derivatives: pelvis rotational onset precedes shoulder onset by 0–2 displayed frames; peak pelvis angular speed precedes or coincides with shoulder peak; shoulder acceleration precedes final elbow-extension peak. Require meaningful rotation: default pelvis excursion ≥10°, shoulder ≥15°. | Arm delivers while pelvis remains fixed; or shoulder initiates two frames before hips. |
| CROSS-06 / speed | Maximum positive normal approach speed occurs in the last two advancing exposures before first contact; no interior delivery freeze. Dimensionless speed v/√(gL) is reported and compared with the declared intensity envelope. | 0438 f30 maximum with f42 contact, after approach/strike phases have been separated. |
| CROSS-07 / alignment | Angle between forearm axis and wrist-to-index/middle-knuckle axis ≤15°; wrist flexion and deviation each ≤15° during terminal delivery. | Rotate wrist 30° while keeping K on target. |
| CROSS-08 / correct surface | First contact is K against the declared face-front patch; normal mismatch ≤30°; final skin gap 0–0.005 m under the current contact law. No earlier arm obstruction or negative surface gap. | Manny’s 0459 forearm contact, or a fingertip touching the face. |
| CROSS-09 / recovery | After optional hitstop, K starts returning within two advancing exposures; reaches within 0.35L of cheek guard in 4–10 advancing frames; elbow folds without a second outward strike. | Hold arm extended, or recover to waist instead of guard. |
| CROSS-10 / receiver causality | Impact-response component is exactly zero before contact. For an undeclared stationary receiver, six-frame pre-contact head movement toward attacker or downward ≤0.03H. Declared own strikes are checked against their own bounded trajectory. | Move defender 0.25H downward to meet the hand; trigger reaction on a miss. |
| CROSS-11 / body commitment | During final drive, shoulder advances toward target relative to pelvis by 0.05–0.25L; pelvis vertical range ≤0.04H for the default level cross; support-foot slip ≤0.01H. | Replace drive with a 0.12H squat and rise. |
| CROSS-12 / no hidden snap | Terminal solver correction to K ≤0.02L per exposure beyond the planned trajectory; collisions checked over swept motion and every held pose. | Shift wrist laterally 0.19 m on the contact frame. |

A short-range cross variant may legitimately use a more bent elbow. It needs its own declared identity envelope and reference; it cannot silently widen the default cross until 60–125° passes.

**3. Ranked pipeline causes**

1. **Wrong source-motion identity plus endpoint closure — highest overall impact.** Both stock-video clip families are treated as crosses without first proving that identity. Link 3 identifies `pexels_7780185_left_fighter_0076_punch` and `pexels_7780185_right_fighter_0036_punch`. The left-fighter family pumps or jams; the right-fighter family turns and sidesteps. All seven path efficiencies are 0.46–0.78. Whether the original performer threw a correct punch is unknown; tracking, retargeting and later constraints may have changed it.
2. **Hand arbitration and hand validation — decisive for punch readability.** Link 29 proves the 2319 contact-time overwrite. Link 25 does not prove that fault in 0438. A requested fist and large fingertip movement can coexist; neither certifies the rendered hand. The hand self-check explicitly fails with −0.025 cm middle-finger/palm gaps. Small negative gaps still fail the stated no-shared-space rule.
3. **Stance/mirror used as a solution — decisive for mutual crosses.** 0459 B hits a forearm; 0536 misses with Dark folded to 60°. The historical Quinn/Manny control also failed on matched bodies [4]. Equal bodies therefore do not solve the identity or collision problem.
4. **Receiver placement/reaction closes the wrong trajectory.** Single-cell defenders bend before contact. The r2.5 REACT-PRE improvement catches that failure rather than curing the motion. An unlimited mutual-striker exemption preserves another loophole.
5. **HeadBase as the endpoint and inadequate contact semantics.** HeadBase is a coordinate frame, not a face-front point. Ring-finger/forearm contact can satisfy a distance test while failing the intended action. This aggravates the error but does not cause the earlier pump or wrong kinetic sequence.

**4. General generation and integration plan**

Use one semantic humanoid mapping, measured rest geometry and one set of dimensionless move parameters. A right cross means a **rear right-hand straight strike**; it assumes a left-lead stance. In a right-lead stance, either change stance or label the right-hand straight as a lead straight. Handedness and stance must not be confused.

For contact elbow angle α, shoulder-to-wrist distance is:

`r = sqrt(u² + v² − 2uv cos α)`.

If d is the measured wrist-to-knuckle offset vector, target wrist is `Wc = face_patch − Rhand·d`. Solve roots, pelvis/trunk orientation and foot support so `|Wc−S|=r`, subject to anatomical limits and collision constraints. This is the central reach formula; stature alone is insufficient.

Generate `K(t)=K0+s(t)(Kc−K0)+b(t)`, where s increases monotonically and the optional bow b stays within 0.08L. Use a velocity profile that accelerates into contact, rather than an ease-in/ease-out curve that stops before touching. Set the hand frame from the striking knuckle axis and forearm; solve two-bone IK and a collision-aware elbow swivel. Evaluate the final path after all constraints.

An initial reusable schedule at 24 fps is 3–6 preparation frames, 3–5 delivery frames on ones, one contact drawing, optional 2–4-frame artistic hitstop, then 4–10 advancing recovery frames. These are proposed starting ranges. Scale duration with `sqrt(L/g)` and the chosen dimensionless intensity, then quantize to the drawing clock. Slow phases may use 2s/3s; the fast delivery must remain on ones.

Integrate with v47 in this order: contact-anchored stance → continuous planned motion → separate arm/swivel solves → owned hand poses → final FK and deformed surface contact → event-anchored reaction → exposure schedule → repeat final validation. Any stage that changes a pose invalidates downstream measurements. Hold the complete legal contact drawing; never insert body separation only into a joint-position side channel.

Pre-mortem: unreachable short/tall pairing → reposition or explicit unsupported result; arm corridors intersect → change globally allowed stance/footwork or reject; hand ownership conflict → preserve strike and flag conflict; hitstop falsifies physics speed → separate simulation and presentation clocks; solver passes endpoint but bends path → validate the entire delivery, not its last frame.

**5. What 0438 should be called**

**Working library label: “sidestepping turning hand strike,” subtype unverified.** The visible reading is an open-hand, bent-arm strike delivered while turning and shifting off line. “Drunken-style” is a useful performance description, not a defensible technical identification from these frames.

Do **not** certify palm heel, slap, backfist or hammerfist yet. Those names require a specific contact surface: palm heel, palm face, dorsal knuckles or ulnar fist respectively. The event reports `RightHandRing3`; the final palm normal/contact patch is missing. A hook also requires proof of the intended curved delivery and striking surface, not merely a bent elbow.

Useful terminology reference: **U.S. Marine Corps, MCRP 3-02B, Close Combat (1999)**, sections on hand strikes, distinguishes striking surfaces and delivery mechanics. It supports classifying by surface; it does not establish that 0438 belongs to a named traditional form.

Proposed candidate entry:

- **ID:** `hand_strike.turning_sidestep.candidate_v1`.
- **Definition:** a bent-arm hand strike with a declared lateral step and substantial torso turn, distinct from a rear straight.
- **Measured signature in 0438:** f34–f42 path efficiency 0.579; maximum chord deviation 20.0 cm; pelvis lateral shift f26–f42 18.5 cm = **0.104H**; pelvis forward retreat f36–f42 26.0 cm = **0.146H**; pelvis turn f26–f42 approximately 86°; reported contact elbow 121°, independently about 125° from key joints. Off-hand drops behind the torso at impact.
- **Provisional identity envelope:** lateral step 0.07–0.15H; turn 60–110°; contact elbow 105–140°; curved delivery with deviation 0.20–0.60L. Off-hand lowering is an explicit flourish, not a boxing guard. These are candidate engineering limits fitted to this observed motion, **not a validated martial-arts standard**.
- **Promotion requirement:** identify final contact surface and hand shape, replace the receiver dive with causal contact, then demonstrate the measured signature across bodies using a procedural rule.
- **Canary:** a stationary straight closed-fist cross must fail this entry’s sidestep/turn criteria.

Preserve the original motion as reference data. Do not preserve its receiver dive or advertise it as an accurate martial technique.

**6. Physics of throwing and taking a punch**

The following references are identifiable published sources. Their experimental conditions differ from this engine. I have not live-verified full texts during this review. Source measurements, mechanical laws and proposed animation tolerances are separated deliberately.

| Fact and source | Evidence type | Body-scaled engine criterion |
|---|---|---|
| Rear straight delivery coordinates lower body, pelvis/trunk and upper limb. **Dinu & Louis, “Biomechanical Analysis of the Cross, Hook, and Uppercut in Junior vs. Elite Boxers…” (2020), Frontiers in Sports and Active Living.** | Biomechanical evidence; no universal one-frame lag implied | CROSS-05: measure segment onsets and angular-speed peaks. Proposed lag envelope 0–2 frames; record continuous-time peaks because 24 fps can merge them. |
| Straight punching includes rear-side drive, trunk rotation, coordinated extension and return to a protected stance. **Edwin L. Haislet, Boxing (1940).** | Coaching reference | Guard and recovery anchors scale with L; support-foot constraints and 150–175° default contact angle are engine choices, not numbers measured by Haislet. |
| Olympic-boxer experiments report mean hand velocity about **9.14 m/s**, force **3427 N**, effective punch mass **2.9 kg**, and dummy-head acceleration about **58g** / **6343 rad/s²**. **Walilko, Viano & Bir, “Biomechanics of the head for Olympic boxer punches to the face” (2005), British Journal of Sports Medicine 39:710–719.** | Reported experimental means; instrumented surrogate, not an injury-free animation prescription | Report v/√(gL), effective-mass ratio and impulse response. Do not require every character to reach 9.14 m/s or every head to reproduce surrogate accelerations. No current cell proves those quantities. |
| A professional-heavyweight experiment reported hand speed **8.9 m/s**, peak force **4096 N**, with force rising to peak within about **14 ms**. **Atha, Yeadon, Sandover & Parsons, “The damaging punch” (1985), BMJ 291:1756–1757.** | Experimental result; time to peak is **not automatically total contact duration** | Resolve the contact pulse below display-frame duration. Proposed solver sampling ≤1 ms during contact, followed by convergence testing; not a physiological universal. |
| A contact pulse is much shorter than a four-frame hold. One 24-fps frame is **41.67 ms**; four exposures occupy **166.7 ms**. | Arithmetic | Store physical contact time separately from artistic hitstop. A four-frame frozen drawing must not be reported as a measured 167 ms collision. A provisional 10–30 ms pulse may be tested as an **estimate**, not a sourced universal duration. |
| Linear and angular response follow impulse and moment impulse: `Δv=J/m`, `Δω=I⁻¹(r×J)`. | Classical mechanics | Derive m and inertia from a declared mass model and measured volume/geometry. Validate `Δx/D` and angular change against the integrated response. No fixed head travel or angle can be inferred from body height alone. |
| A blow can rotate as well as translate the head; contact location and neck constraint affect the result. Walilko et al. (2005). | Experimental support plus mechanics | First response occurs during physical contact; at display scale it must be visible on the first advancing post-contact exposure. Proposed medium-impact readability envelope: 0.05–0.30D translation and 5–20° rotation over the first 2–3 advancing frames; **artistic estimates**, not paper measurements. |
| Soft tissue deforms locally; rigid overlap is not skin compression. Neither cited experiment supplies a transferable character-specific cheek-compression depth. | Limitation | Proposed once-authored deformation budget 0.01–0.03D, clamped by local tissue thickness. Measure against the deformed surface; signed hand–skin gap remains ≥0. A negative undeformed gap is not evidence of valid compression. |
| Weight transfer and front-side support are part of coordinated delivery; a step is optional. Haislet (1940); Dinu & Louis (2020). | Coaching/biomechanics | During drive, constrain supporting sole slip ≤0.01H and measure body COM/support relation. Do not infer ground reaction force or a fixed front-foot weight percentage from bone positions alone. |
| Retraction restores readiness and defence. Haislet (1940). | Coaching reference | CROSS-09; 4–10 advancing recovery frames is a proposed TV-animation envelope. |

**Neco’s 2319 observations, quantified:**

- **The dip is substantial.** A pelvis falls 1.013→0.803 m from f26→f32: **21.0 cm, 11.8% of 1.777 m stature**. B falls 20.5 cm. A’s head falls 21.0 cm; B’s 20.6 cm. A then rises 18.7 cm at the pelvis by f40. This is a squat/rise dominating the action, well beyond the proposed default-cross vertical range 0.04H = 7.1 cm.
- **Bodies do move forward, but the final drive is poorly coordinated.** A advances 77.1 cm by f40, then retreats **11.9 cm** into f41 contact; B advances 34.3 cm by f40 and retreats 1.4 cm. Pelvis separation increases **0.790→0.913 m**, or 12.3 cm, on the contact transition. Thus “no body movement” is literally incorrect; “the bodies do not drive coherently into the punch” is supported.
- **The hand trajectory is corrected at the end.** A’s wrist lateral offset changes **22.0→3.1 cm** from f40→f41. That is an 18.9 cm change in the offset metric, not proof of an equal-sized world translation. It supports investigating a terminal correction.
- **Hands going inside:** image 15 shows an ambiguous forearm/hand/face overlap, and the open fingers undermine the contact. Events report positive minimum gaps of 0.39/0.50 cm for selected pairs. These values neither prove penetration nor certify the complete hand/head interface. Sweep all relevant final hand and facial surfaces, including each held drawing. With 10 mm proxy voxels and a 5 mm contact band, contact-depth calibration is necessary before claiming millimetre accuracy.

For the single strikes, the historical appendix reports Manny’s pre-contact head motion of 54.9 cm toward/44.1 cm down, and E’s 39.9/37.3 cm. Those are approximately 0.303/0.244 of Manny stature and 0.283/0.265 of E stature. They are baseline measurements with r2.5 corroboration in link 4, not new independent reconstructions from the cropped stills. They overwhelmingly exceed a stationary receiver’s proposed 0.03H allowance.

**7. Start of a library accuracy standard**

Every entry needs: semantic definition; stance and effector; measured contact surface; body-scaled trajectory; phase ordering; timing envelope; support constraints; permitted variants; cited reference; positive sweep; negative canary; measurement/version stamp. A clip filename is provenance, not identity.

| Entry | Identity and reference | Required negative control |
|---|---|---|
| `punch.rear_straight.cross_v1` | Rear closed-fist straight, coordinated turn, one extension, face-front knuckle contact, protected return. CROSS-01–12; Haislet, Dinu & Louis, Walilko. | Open hand, bowed path, double extension, forearm hit, receiver dive, miss reaction. Each must fail independently. |
| `hand_strike.turning_sidestep.candidate_v1` | The provisional 0438 entry above. Surface subtype remains unverified. Marine Corps terminology supports the eventual surface classification. | Ordinary stationary cross fails sidestep/turn identity; dive-assisted contact fails causality. |
| Next: `kick.front_snap_v1` | Chambered thigh, knee extension toward target, declared ball-of-foot surface, re-chamber before landing. Initial proposed final-path lateral deviation ≤0.10 leg lengths; no undeclared support-foot travel. **Sørensen et al., “Dynamics of the martial arts high front kick” (1996), Journal of Sports Sciences.** A round kick requires a separate entry: hip rotation and curved distal trajectory; reference **Gavagan & Sayers, comparative roundhouse-kick biomechanics (2017), PLOS ONE**. | Sideways sweeping round kick must fail the front-kick identity; toe-first unintended contact fails the chosen surface. |
| Next: `locomotion.walk_v1` | Alternating stance/swing, forward progression, no flight in ordinary walking, double support, declared heel/flat-foot variant, planted foot stable. Normalize speed by √(g·leg length). **Perry & Burnfield, Gait Analysis: Normal and Pathological Function, 2nd ed. (2010).** | A cycle containing an ordinary-running flight phase fails the ordinary-walk entry. |
| Next: `locomotion.run_aerial_v1` | Alternating single support and flight, no double support, stance compression and rebound; support duty factor <0.5 for this explicitly aerial variant. **Novacheck, “The biomechanics of running” (1998), Gait & Posture 7:77–95.** Grounded running must be a separate supported variant. | A double-support walking cycle fails the aerial-run entry. |

These outlines are specifications to validate, not certifications that the current engine already produces accurate kicks, walks or runs.

**8. Core-goal alignment and reviewer accountability**

**(a) General or tailored?** The supplied crossed-body releases support shared execution without per-pair tuning. They do **not** establish a general punch. The current method is best described as shared clip retargeting plus contact constraints with an unproven action identity. The observed result does not satisfy GOAL. “Not proven general” does not by itself prove concealed per-pair tuning.

**(b) Which formula makes the fix general?** The two-segment reach equation, measured wrist-to-knuckle offset, head-local face surface, dimensionless trajectory/timing parameters and anatomical constraint solve replace actor names and absolute placement constants. Each receiver contributes its own face geometry; each attacker contributes its own reach. Measured finger lengths and palm geometry generate hand closure. A character-specific clip lookup is unnecessary.

**(c) Which test proves Level 1?** Run Dark, Shadow, Manny, Quinn and the available E/F/G/D_0/Shino bodies with **one immutable stamp**, both attacker directions, single and mutual strikes, left/right semantic mirrors and stance variants. Include synthetic independent changes: upper arm ±20%, forearm ±20%, hand/head scale ±15%, stature ±20%, and short-arm/tall-body combinations. These are proposed stress ranges, not design changes. Every supported case must pass identity, collision, FK/bone, reaction and timing gates; infeasible cases must report unsupported rather than silently substitute a hook or teleport. Report generation time against the “minutes” goal. Dark/Shadow, Dark/Manny and Dark/E are shown here; additional historical controls are reported in link 4, but no accurate all-cast cross sweep is supplied. Level 2 external-rig generality remains untested.

**(d) Critique of v47 reviewers:** the actual C37-1…5 text and Grok’s six changes are not supplied, so I cannot responsibly attribute exact omissions to either reviewer. The described merged v47 plan—contact-anchored stance, independent elbow swivel, event-anchored reactions—addresses **where contact occurs and whether bodies can reach it**. Those are necessary. They do not alone define a punch’s closed striking surface, direct delivery, one extension, kinetic sequence or defensive return. The supplied earlier verification also initially called the single strikes CLOSE before discovering the receiver dives [4]. That is the shared methodological failure to correct: endpoint success was allowed to stand in for action accuracy.

For Dragon Ball Super TV, exaggeration should strengthen the direction of force and the contrast between anticipation, delivery and reaction. It should not replace a cross with a low curved arm, an open hand or a receiver moving into a waiting endpoint.

**Inline machine-readable companion**

```json
{
  "per_cell": {
    "2319": {"release":"r1.1","verdict":"not_accurate_cross","contact_frame":41,"contact_elbow_deg_reported":[177,128],"path_efficiency":[0.67,0.57],"hand_issue":"same-hand reaction ownership replaces fist at f41","recoil_end_frames":[54,54],"evidence_links":[3,5,6,7,8,19,20,29,30]},
    "0438": {"release":"r2.5","verdict":"not_cross_candidate_turning_sidestep_strike","contact_frame":42,"contact_elbow_deg_reported":121,"contact_elbow_deg_key_joint_recompute":125.1,"path_efficiency":0.58,"peak_world_speed_frame":30,"hand_issue":"fist requested; final geometric closure unverified; no same-hand overwrite shown","recoil_end_frame":59,"evidence_links":[3,9,10,11,12,21,25,26]},
    "0459": {"release":"r2.5","verdict":"not_accurate_mutual_cross","contact_frame":42,"contact_elbow_deg_reported":[163,86],"path_efficiency":[0.54,0.46],"contact_targets":["HeadBase","RightLowerArm"],"recoil_end_frames":[56,62],"evidence_links":[3,13,14,22]},
    "0524": {"release":"r2.5","verdict":"not_accurate_cross","contact_frame":41,"contact_elbow_deg_reported":117,"path_efficiency":0.77,"elbow_f40_f41_deg":[130,117],"recoil_end_frame":58,"evidence_links":[3,15,16,23]},
    "0536": {"release":"r2.5","verdict":"both_miss","nominal_contact_frame":41,"gaps_cm":[16.97,28.14],"contact_elbow_deg_reported":[60,151],"path_efficiency":[0.78,0.75],"recoil_end_frames":[54,64],"evidence_links":[3,17,18,24]}
  },
  "criteria": [
    {"id":"CROSS-01","property":"closed striking hand","formula":"max fingertip-to-palm distance / h; final signed self-gaps","threshold":"distance <= 0.15; gaps >= 0; knuckle patch foremost","canary":"reaction opens striking hand at contact"},
    {"id":"CROSS-02","property":"guard","formula":"distance(K, cheek_guard_anchor)/L","threshold":"<=0.35 for each guarded hand","canary":"off-hand drops behind torso"},
    {"id":"CROSS-03","property":"direct trajectory","formula":"endpoint chord/path length; maximum chord deviation/L","threshold":">=0.90; <=0.08","canary":"0.20L lateral bow"},
    {"id":"CROSS-04","property":"one extension","formula":"interior elbow angle over delivery","threshold":"contact 150..175 degrees; reversal <=5 degrees","canary":"extend-fold-extend"},
    {"id":"CROSS-05","property":"proximal sequence","formula":"pelvis/shoulder onset and angular-speed peak times","threshold":"pelvis onset leads by 0..2 frames; proximal peaks precede distal","canary":"arm-only delivery"},
    {"id":"CROSS-06","property":"speed timing","formula":"time of maximum positive normal approach velocity","threshold":"last 2 advancing exposures before contact; no interior freeze","canary":"early peak followed by stalled delivery"},
    {"id":"CROSS-07","property":"wrist alignment","formula":"forearm-to-knuckle axis angle; wrist flexion/deviation","threshold":"each <=15 degrees","canary":"30-degree bent wrist with preserved endpoint"},
    {"id":"CROSS-08","property":"semantic contact","formula":"first contacting surface pair; normal angle; signed gap","threshold":"knuckles/face-front; <=30 degrees; 0..0.005 m","canary":"forearm or fingertip contact"},
    {"id":"CROSS-09","property":"retraction","formula":"post-hitstop return time and guard-anchor distance/L","threshold":"starts <=2 advancing exposures; guard within 4..10 frames and 0.35L","canary":"extended arm remains at waist"},
    {"id":"CROSS-10","property":"receiver causality","formula":"impact contribution before contact; undeclared pre-contact travel/H","threshold":"0; travel <=0.03 over 6 frames","canary":"receiver dive or miss-triggered recoil"},
    {"id":"CROSS-11","property":"body drive/support","formula":"shoulder advance relative pelvis/L; pelvis vertical range/H; foot slip/H","threshold":"0.05..0.25; <=0.04; <=0.01","canary":"0.12H squat replaces drive"},
    {"id":"CROSS-12","property":"terminal correction","formula":"extra endpoint correction/L","threshold":"<=0.02 per exposure; swept collisions clear","canary":"contact-frame lateral snap"}
  ],
  "causes": [
    {"rank":1,"cause":"unvalidated source motion plus endpoint closure","evidence":"all seven path efficiencies 0.46..0.78; repeated elbow reversals"},
    {"rank":2,"cause":"hand ownership and insufficient geometric certification","evidence":"2319 f41 override; 0438 fist request/render discrepancy; hand self-check failures"},
    {"rank":3,"cause":"stance/mirror not independently solved","evidence":"0459 forearm hit; 0536 misses"},
    {"rank":4,"cause":"receiver motion closes strike before contact","evidence":"single-cell dives; mutual-strike exemption"},
    {"rank":5,"cause":"HeadBase endpoint lacks surface semantics","evidence":"finger segment and wrong-region contacts"}
  ],
  "fix_plan": [
    "Generate cross identity from measured segments and knuckle trajectory",
    "Give striking hand ownership and validate final finger geometry",
    "Solve contact-anchored stance and independent collision-free arm corridors",
    "Anchor deformation/reaction to measured surface contact",
    "Verify final FK and deformed surfaces with canaries and one-stamp sweep"
  ],
  "move_0438": {
    "name":"sidestepping turning hand strike; surface subtype unverified",
    "sources":["Supplied frames and kinetics links 3,9..12,25..26","USMC MCRP 3-02B Close Combat, 1999, hand-strike terminology"],
    "identity_criteria":{"lateral_step_H":[0.07,0.15],"turn_deg":[60,110],"contact_elbow_deg":[105,140],"path_deviation_L":[0.20,0.60],"status":"provisional engineering envelope, not certified traditional technique"},
    "library_entry":"hand_strike.turning_sidestep.candidate_v1"
  },
  "physics": [
    {"fact":"coordinated segmental contribution","source":"Dinu and Louis, 2020","measured_or_estimate":"experimental principle; lag thresholds proposed","criterion_body_scaled":"CROSS-05"},
    {"fact":"Olympic-boxer mean hand speed about 9.14 m/s","source":"Walilko, Viano and Bir, 2005","measured_or_estimate":"reported experimental mean","criterion_body_scaled":"report v/sqrt(gL), not universal absolute-speed gate"},
    {"fact":"force rise to peak within about 14 ms is not total contact duration","source":"Atha et al., The damaging punch, 1985","measured_or_estimate":"reported experiment","criterion_body_scaled":"separate physical pulse and artistic exposure clocks"},
    {"fact":"head linear/angular impulse response","source":"classical mechanics; Walilko et al., 2005","measured_or_estimate":"mechanical law; visual envelope estimated","criterion_body_scaled":"integrate J/m and inverse(I)*(r cross J); report translation/D"},
    {"fact":"local tissue deformation must preserve nonpenetrating surfaces","source":"mechanical requirement; no transferable depth established by supplied sources","measured_or_estimate":"0.01..0.03D proposed animation estimate","criterion_body_scaled":"deformed skin gap >=0"},
    {"fact":"supported delivery and guard recovery","source":"Haislet, Boxing, 1940","measured_or_estimate":"coaching principle; numerical limits proposed","criterion_body_scaled":"CROSS-02,09,11"}
  ],
  "library_standard": {
    "cross":{"id":"punch.rear_straight.cross_v1","criteria":"CROSS-01..12","status":"proposed, unproven"},
    "move_0438":{"id":"hand_strike.turning_sidestep.candidate_v1","status":"surface subtype and cross-body identity unverified"},
    "next":{
      "kick":"front_snap_v1; round kick separate; Sorensen et al. 1996; Gavagan and Sayers 2017",
      "walk":"ordinary walking without flight; Perry and Burnfield 2010",
      "run":"aerial running, no double support; Novacheck 1998; grounded variant separate"
    }
  },
  "core_goal_alignment": {
    "current":"shared execution demonstrated; accurate general punch not demonstrated",
    "general_formula":"r=sqrt(u*u+v*v-2*u*v*cos(alpha)); wrist target derived from measured knuckle offset and face surface",
    "proof_required":"one-stamp crossed cast, both directions, stance variants and independent proportion perturbations",
    "previous_review_limit":"exact C37 and Grok texts unavailable; described contact plan does not alone define punch identity",
    "gate":"plan and pre-mortem only; no implementation or sweep certified"
  }
}
```

**FINAL**
