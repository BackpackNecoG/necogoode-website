# v48 merged: is it a punch? → ONE punch plan + the library accuracy standard
Merged by Claude 2026-12-31 ~09:15 CT. Inputs:
- ChatGPT (dbzs/round-38/chatgpt_round-38-v48.md).
- Grok (grok_punch_v48.md / .json).
- The Claude entry (punch_v48_claude.md).
- Engine-lead's independent punch review (review/engine_report/PUNCH_REVIEW_20261231.md), with its CORRECTION + ROOT CAUSE.
Ask mapping: the orchestrator's appended A1/A2/A3 = my asks 5/6/7 (0438 name / physics / library standard).
Rule applied: trio agreement = decided. Disagreements over 20 % are settled by measurement (here: by the v49 reference data), never by averaging. Only taste goes to Neco.

## 0. Verdict (unanimous, 4 of 4 incl. engine-lead)
**None of the 8 strikes in 2319 / 0438 / 0459 / 0524 / 0536 is a punch.** They are open-handed, arcing, arm-first swings, landed by a last-frame snap and (single crosses) a defender who dives into the hand. Neco's reading is confirmed on every point.

## 1. Measured facts (each verified from the runs' own data by at least two of us)
| Fact | Numbers | Verified by |
|---|---|---|
| **Open hand = pipeline bug** | stage_guard REFUSED the hand layer (fist) and the pose layer (spine→chest→clavicle twist + anticipation) in 2319/0438/0459/0524 and silently shipped the pre-layer file. Final choreo finger channels: 0 (0438), 0 (2319), 60 (0536, the only cell where both strikes miss). Log: "STAGE_GUARD REFUSED hand_layer broke ['contact_0']". Cause: contact solved with the open hand; curling the fist moves the fingertips 10.55 cm, the guard measured before contact_finish | engine-lead + Claude |
| No hip lead | hip-shoulder separation 0-5° on every frame; pelvis and chest yaw peak on the same frame; mirrored-0076 cells extend the elbow 3-5 f before the body turns | all four |
| Arc, not a straight line | world straightness 0.46-0.78; pelvis-relative 0.07-0.48 (0438 A: 0.24 / 31 cm translation-only; 0.40 / 16 cm in the pelvis-yaw frame); wrist 0.16-0.36 m off the shoulder→face line until the frame before contact, then a one-frame snap (2319 A lateral offset 22.0→3.1 cm f40→41) | all four |
| **The ENGINE makes the arc and the slowdown** | the source clips are straight (0.98 / 0.93) and take 6-10 f; delivered 14-16 f (1.6-2.7× slower). The stage responsible is not isolated (candidates: timing retime, reach re-aim, receiver placement, mirroring) | engine-lead (reviewers did not have this; their "the clip is the cause" is corrected) |
| Elbow pump | 2319 A 177° (f34) → 111° (f38) → 177°; 0438 121° (key-joint recompute 125°) at contact; 0524 130→117° at f40→41 | all |
| Peak speed early | 0438 peak 6.27 m/s at f30 (contact f42), f37 a zero-speed hold mid-delivery | all |
| 2319 dip + retreat | both pelvises drop 21.0 cm (11.8 % H) f26-32, rise 18.7 cm by f40; at contact the pelvis gap opens 0.790→0.913 m, A retreats 11.9 cm | Claude, ChatGPT, Grok |
| 0438 move | advances 1.04 m, then in 8 f before contact retreats 0.26 m (0.146 H) and sidesteps 0.185 m (0.104 H), ~86° turn; off-arm wrist drops to −0.348 m below the shoulder and 0.26 m behind the chest. Neco saw the arm "move up": by the joints the WRIST goes down; the elbow/recovery may read as up (all three agree on the numbers) | all |
| Defender dives (single crosses) | Manny 56.8 toward / 44.1 cm down; E 41.0 / 37.3 cm (REACT-PRE FAIL in r2.5) | engine-lead, Claude |
| Defender "floats" (new, Grok; Claude-verified) | 0459 Manny: both ankles rise 12-15 cm while the pelvis sinks 0.95→0.83 m (f26-30), a crouch-hop with no push; 0536 E: 5-14 cm. The air gate does not flag the defender | Grok + Claude |
| Wrong surface | target = HeadBase (skull base); first contacts are ring finger / thumb / forearm | all |
| MOVE-01 is blind | passes both clips as "straight" from ONE frame (extension + aim) | engine-lead |
Corrections: Grok's "0438 closed fist at f42" is wrong (0 finger channels shipped). Both reviewers' and my own "the reaction pose overrides the fist" is superseded: neither the fist nor the reaction pose reached the render. The ownership rule is still adopted (below), because it WILL collide once the layers ship.

## 2. Causes, ranked (reconciled)
1. **stage_guard discards the hand + pose layers** (open hand, no twist/anticipation), silently. Highest impact, cheapest fix.
2. **Engine stages distort straight sources** into slow arcs (1.6-2.7× slower, straightness 0.98→≤0.48) and finish with a contact snap.
3. **No move-identity checks**: the gates check where the hand lands, never what the move is (MOVE-01 one frame). All three of us missed this in v47 (unanimous self-critique).
4. **Stance/mirror as the solution** (mutual crosses: forearm hits, misses, jammed arms) + **receiver motion closing the gap** (dives, floats).
5. **HeadBase as the target**, no face-front surface, no skin compression/head-turn coupling.
6. Unvalidated source identity: 0036 is a sidestep strike, 0076 unproven. Even straight sources are not certified punches.

## 3. The ONE plan (build order; owner engine-lead unless noted; one release each, canaries first)
| # | Change | Done when |
|---|---|---|
| P1 | **r3 core (accepted 09:30):** hand_layer + pose_layer + contact_finish guarded as ONE unit (or contacts solved with the final hand + pose); every refused stage burns STAGE-REFUSED-<stage>; a new mandatory gate "stage_guard" FAILs when hand/pose is refused; the render label says "no fist" / "no hip twist" | first r3 run: finger channels > 0 in the final choreo, the codes + manifest row present (Claude verifies) |
| P2 | **Hand ownership**: strike fist (P1) > guard / off-hand (P2) > hit reaction (P3) on the same hand, from delivery start to separation; closure GENERATED from each rig's finger lengths and palm, certified on the rendered skin (CROSS-01), never on a layer's own report | a planted same-frame reaction override FAILs; 0 finger self-intersections |
| P3 | **Isolate the arc/slowdown stage**: measure the path + duration after EVERY stage (source → retime → reach re-aim → receiver placement → mirror → contact_finish) on 0438/2319; fix the culprit | the stage that drops 0.98 → ≤0.48 is named with numbers |
| P4 | **CROSS gate** (section 4) mandatory, with canaries; MOVE-01 extended to a whole-delivery check per body; the air gate extended to the defender (no foot lift without a push) | every canary FAILs; the gate reproduces this verdict on all 8 strikes |
| P5 | **Procedural rear straight-cross generator** (replaces the clips for the cross; library clips may seed timing only): cheek guard → hip-led turn (pelvis onset leads shoulder 0-2 f) → straight knuckle path K(t) = K0 + s(t)(Kc − K0), s monotonic, accelerating into contact → one elbow extension → face-front knuckle contact → hold → retraction to guard. Reach r = √(u² + v² − 2uv·cos α); wrist target Wc = face_patch − R_hand·d_knuckle; elbow swivel by clearance (v47 C3); stance by the v47 pair solver (C2); reaction from the measured event (C4) | PUNCH sweep below |
| P6 | **Face-front target zones** (nose/cheek/jaw patches on each head mesh, parented to HeadBase) + receiver response from the measured contact (impulse direction + lever arm) on a deformed skin surface; physical contact time stored separately from the artistic hitstop | gap ≥ 0 against the deformed surface on every held exposure |
| P7 | **Library re-tag**: 0036 → `strike.hand.sidestep_fade_whip` (section 5); 0076 → unvalidated, out of `straight_cross` | library ids carry identity criteria + a canary |
| P8 | **Sweep** on one stamp: Dark × Shadow / Manny / E / Quinn, Manny × Quinn, both directions, single + mutual, Dark ×0.86 / ×1.14, upper arm / forearm ±20 %, hand/head ±15 % | all supported cells pass; infeasible ones report UNSUPPORTED |
| P9 | **Reference data (v49)**: real footage (Neco's two phones or licensed public video) for the measurable thresholds; AI clips of OUR characters for the LOOK/feel only | the thresholds marked "provisional" below are replaced by measured values |

## 4. `punch.rear_straight.cross_v1`: identity criteria (merged; L = arm length u + v, h = hand length, H = rest height, D = head size; all measured per body)
| ID | Property | Decided threshold | Status |
|---|---|---|---|
| CROSS-01 | closed fist on the rendered skin | fingertips ≤ 0.15 h from the palm surface; all finger self-gaps ≥ 0; knuckle patch foremost; held from delivery start to separation | agreed |
| CROSS-02 | guard | both hands start within 0.35 L of their cheek anchors; the off-hand stays there during delivery | agreed (Grok 0.30 R ≈ same) |
| CROSS-03 | straight path | straightness ≥ 0.90 over the delivery, measured in the PELVIS-TRANSLATED + YAW-ROTATED frame (shoulder-relative and world reported too); max deviation ≤ 0.08 L | ≥ 0.90 agreed by all; deviation 0.08 L (ChatGPT + Claude) vs 0.15 R (Grok): decided 0.08 L provisionally, to confirm against the v49 reference footage |
| CROSS-04 | one extension | elbow interior non-decreasing (≤ 5° reversal) through delivery; at contact 150-170°; **no widening for mutual strikes** (a short-range cross is its own entry) | band within 20 % across all; Grok's mutual 135° rejected (2 of 3, as in v47) |
| CROSS-05 | kinetic chain | pelvis onset leads shoulder by 0-2 f; peak order pelvis ≤ chest ≤ elbow ext ≤ wrist; separation ≥ 12-15° during the wind-up; pelvis excursion ≥ 10° | agreed |
| CROSS-06 | speed timing | peak knuckle approach speed in the last 2 advancing exposures before contact; no zero-speed exposure inside the delivery; speed MAGNITUDE reported as v/√(gL) (Walilko 2005: 9.14 m/s Olympic mean), not gated until the reference data | timing agreed; Grok's magnitude gate (≥ 3.8 H/s) deferred to P9 |
| CROSS-07 | wrist | forearm-to-knuckle axis ≤ 15°; wrist flexion/deviation ≤ 15° | agreed |
| CROSS-08 | surface | the first contact is the knuckle patch on a face-front zone; normal mismatch ≤ 30°; gap 0-0.5 cm against the DEFORMED surface, never negative | ≥ 0 decided (ChatGPT + Claude + the zero-penetration law); Grok's −0.5 cm allowance rejected |
| CROSS-09 | retraction | starts within 2 advancing exposures after the hold; knuckles within 0.35 L of the guard in 4-8 advancing frames; no second outward strike | agreed (Grok ≤ 8 f, ChatGPT 4-10: decided 4-8) |
| CROSS-10 | receiver causality | zero impact response before contact; undeclared pre-contact head travel ≤ 0.03 H over 6 f; a miss gives no hit reaction; the mutual-striker exemption covers only its own declared motion (r3) | agreed |
| CROSS-11 | body drive | pelvis forward velocity ≥ 0 over the last 3 f (no retreat); vertical pelvis range ≤ 0.04 H; support-foot slip ≤ 0.01 H | dip 0.04 H (ChatGPT, Claude) vs 0.08 H (Grok): decided 0.04 H provisionally, confirm with P9 |
| CROSS-12 | no snap | terminal correction ≤ 0.02 L per exposure; swept collisions clear | agreed |
| — | hitstop + head response (style/physics) | hitstop 2-3 f (presentation clock, separate from the physical contact); head response starts on the first advancing frame after contact; magnitudes (ChatGPT 5-20°, 0.05-0.30 D; Grok 25-35°, 0.08-0.14 H) are ESTIMATES | magnitude disagreement > 20 % → settle with P9 reference |
Canaries: an open striking hand; a same-frame reaction override; a 0.20 L lateral bow; extend-fold-extend; arm-first delivery; an early speed peak + stall; a 30° bent wrist; a forearm or fingertip contact; an extended arm held after the hit; a defender dive of 0.25 H; a 0.12 H squat; a 0.19 m contact-frame snap. Each must FAIL on its own.

## 5. The 0438 move (A1)
- **Library id:** `strike.hand.sidestep_fade_whip` (merges ChatGPT's `hand_strike.turning_sidestep.candidate_v1`, Grok's `drunken_sidestep_whip` and my `arc_fade_sidestep`).
- **Display name:** "Drunken-style sidestep whip". "Drunken-style" (Zui Quan, Grok's Wikipedia source) is a PERFORMANCE description, not a certified technique (ChatGPT, Claude). The striking surface (palm, back of hand, backfist) is certified only after P1 ships the hand.
- **Identity (provisional, fitted to 0438):** lateral step 0.07-0.15 H; backward root pull ≥ 0.10 H in the last 8 f; turn 60-110°; contact elbow 105-140°; curved path (straightness 0.45-0.75, lateral offset ≥ 0.30 L); off-arm counterbalance below and behind the chest; hip-shoulder separation ≤ 8° (whole-body evade).
- **Canary:** a stationary straight closed-fist cross must FAIL it.
- Kept in the library ON PURPOSE (Neco); its receiver dive is NOT kept.

## 6. Physics (A2): cited facts → criteria
| Fact | Source (as cited by the reviewers) | Use |
|---|---|---|
| Olympic straight punch to the face: hand 9.14 ± 2.06 m/s, force 3427 ± 811 N, effective mass 2.9 kg; head 58 ± 13 g, 6343 ± 1789 rad/s² | Walilko, Viano & Bir 2005, Br J Sports Med 39:710-719 (PMC1725037) | CROSS-06 magnitude (report v/√(gL)); head response direction and rotation exist from contact on |
| Professional heavyweight: 8.9 m/s, 4096 N, force peaks within ~14 ms | Atha et al. 1985, BMJ 291:1756 | the physical contact (≪ 1 frame at 24 fps) is separate from the artistic hitstop |
| Cross: front-foot load 60.6 ± 24.9 % (elite) vs 54.1 ± 7.1 % (junior); multi-segment coordination | Dinu & Louis 2020, Front Sports Act Living (PubMed 33345181) | CROSS-05 / CROSS-11: weight onto the lead foot, no retreat |
| Straight from the chin guard; the rear shoulder covers the chin; return to guard | Haislet, Boxing (1940); Wikipedia "Cross (boxing)" | CROSS-02 / CROSS-09 |
| Head response = impulse: Δv = J/m, Δω = I⁻¹(r × J) | mechanics | P6 receiver response from the contact point + direction |
| Skin compression without penetration | no transferable depth in the sources | estimate 0.01-0.03 D (ChatGPT) / 5-12 mm (Grok); gap ≥ 0 on the deformed surface |
Walilko / Atha / Dinu & Louis are cited by both reviewers, and Grok reports opening them. Not yet re-opened by Claude: treat the exact values as cited, not verified.

## 7. Library accuracy standard (A3)
Every entry: id + definition + stance/effector + contact surface + body-scaled trajectory + phase order + timing envelope + support constraints + permitted variants + cited reference + a positive sweep + a negative canary + a measurement/version stamp. A clip filename is provenance, not identity.
Entries now:
1. `punch.rear_straight.cross_v1` (section 4).
2. `strike.hand.sidestep_fade_whip` (section 5).
Next, outlines:
- `kick.front_snap_v1`: chambered thigh, knee extension, ball of the foot, re-chamber; Sørensen et al. 1996.
- `kick.round_v1`: separate entry; hip turnover, support-foot pivot 90-135°; Gavagan & Sayers 2017 / Estevan.
- `locomotion.walk_v1`: double support each cycle, no flight; stride and speed normalised by leg length; CoM bob 0.02-0.04 H; Perry & Burnfield 2010.
- `locomotion.run_v1`: a flight phase, no double support, trunk lean; Novacheck 1998.
A `punch.hook_v1` entry comes from v49 (Neco reads the mutual strike as a hook).

## 8. Core-goal alignment (merged verdict)
- **Today: TAILORED/ACCIDENTAL.** Clip retargeting plus a contact snap plus receiver motion; identity is not generated (all three).
- **After P1-P8: GENERAL-UNPROVEN.** Every parameter is a fraction of measured L, h, H, D or a face patch; reach comes from the two-segment equation; timing from the style bible.
- **Proof:** the P8 sweep on one stamp + all canaries FAIL.
- **Shared self-critique (unanimous):** in v47 all three of us solved WHERE the hand lands and never defined WHAT a punch is. Endpoint success was allowed to stand in for action accuracy. The library standard is the correction.

## 9. Sign-off facts for Neco (the orchestrator assembles)
1. Intent: Neco's words, "open handed hits, not punches… the swing motion is off".
2. Verdict: confirmed on all 8 strikes by 3 reviewers + engine-lead.
3. Root causes: (a) the engine computed the fist and the hip twist and a safety guard threw both away silently (fixed in r3: P1); (b) engine stages bend straight source punches into slow arcs (P3); (c) no check knew what a punch is (P4).
4. The plan P1-P9 above; the trio agrees, so it is DECIDED.
5. For Neco only (taste): the display name of the 0438 move ("Drunken-style sidestep whip" proposed), and the hitstop length (2-3 frames proposed, now 4).
6. The reference data question (film vs public video vs AI clips) goes to v49.
