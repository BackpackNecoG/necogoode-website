# STEP-BACK: R1 compile fidelity (engine-lead, 2026-12-31)

Three acceptance runs of the seg1 CONTROL (10_generic.json, content d1b0070b5c13a7c6) have failed. Under the standing rule (3 cycles, then a step-back), there is no run 4 until this plan is reviewed.
Engine laws apply: (1) nothing specific but style; (2) one contact rule.

## 1. Measured state (run 3: runs/R1acc_seg1_d1b0070b5c13a7c6)

| condition | run 3 | bar | note |
|---|---|---|---|
| length compiled / sheet | 485 / 372 = **x1.30** | <= 1.15 | run 1 x2.52, run 2 x2.16 |
| teleports (pelvis step) | max 0.31 (D) / 0.44 (S) m/f | 0.35 H (~0.6 m) | **met**. seam_continuity still FAILs on small seam pops (max 29.9 cm) |
| composition_fidelity | **68 / 70 beats > 2 f late** (worst 109 f); **21 serialised** overlaps | +-2 f, 0 serialised | 19 recovery cuts fired; 10 "start before cancel point" errors |
| foot_slide_planted | **252** slides > 1 cm/f (max 30.5 cm/f); 222 (88 %) within 8 f after a seam; 71 over 5 cm/f | 0 | by the unit they fall in: head / dodge overlays 74, footwork 62, strikes 62, block clips 28, locomotion 26 |
| chain_order_m2b | **21 / 30** strikes arm-before-pelvis | 0 | |
| R2 regions / active | D 1.93 / S 1.79 | >= 2.5 (the ideal: 2.69 / 2.71) | |
| R2 blocky | D 0.27 / S 0.35 | <= 0.12 (the ideal: 0.02 / 0.05) | |
| R2 both-idle / longest still / response | 0.00 / D 7 f, S 11 f / 1.0 | | **pass** |

The ideal numbers come from the valid re-runs where they exist (see the VOID files for the old teleporting ideals).

**Which slides predate R1:** the pre-R1 dense_seg1 run (a different sheet, so not like-for-like) shows the same pattern: 175 slides, 82 % within 8 f of a seam, 24 over 5 cm/f, spread over strikes 49, overlays 42, footwork 33, locomotion 30, clips 21. The slide class is older than R1. R1's extra seams (recovery cuts, underlays) add to it: 252 slides, 71 of them large.

## 2. Root causes

**Confident:**
- **Strike contact lands at the END of its sheet window.** Median window 14 f, median contact f13 (jab 10 of 10, uppercut 14 of 14, cross 11 of 14). The cancel point (interim: contact + 2 f) is therefore always after the sheet's next beat. Every fighter's next move starts >= 2 f late, and the lateness accumulates through the sheet: that is the 68 / 70 and most of x1.30. Inserted approaches add the rest.
- The teleport (fixed), the air pop (fixed) and the walk / footwork / posture windows (fixed) were separate bugs; the numbers above are after those fixes.

**NOT sure:**
- **The slide spread.** 88 % of slides sit in the 8 f after a seam, so the seam blend / foot-lock is the prime suspect: the blend interpolates the pelvis while the foot-lock only handles blend rows, and the recovery cut creates a seam mid-recovery, where the feet are moving. Not yet isolated per cause.
- **M2b.** On the compiled joints the arm leads the pelvis in 21 / 30 strikes. Possible causes, none isolated:
  - the library strikes themselves (pose-solver's chain_check on the block alone would tell);
  - the seam blend shifting the pelvis onset later;
  - the onset measure being read from the unit start, which includes the blend-in.
- **regions / blocky** are likely downstream of both: holds at late starts + slides.

## 3. Options for the lateness, and P10

- **(a) Cancel at the contact (+0).** Saves ~2 f per strike. Still late whenever contact = the window end; partial.
- **(b) Strikes timed to the sheet (pose-solver):** a tempo parameter on the strike so its contact falls inside the window, e.g. at the sheet's intended fraction. The real fix; pose-solver's block; general (data, not per-move code).
- **(c) The sheet declares contact (director / roundtable):** each strike beat carries contact_f; the compiler aligns the block's contact to it and the window is the TOTAL move (load + drive + retract to the cancel point).
- **Interaction with Grok v70 P10** (cancel_phase on the RETRACT: jab 0.35, cross 0.45, hook / uppercut 0.50, kick 0.65 / 0.50):
  - P10 cancel points are LATER than contact + 2 f.
  - With today's windows (contact at the window end), P10 makes the lateness WORSE.
  - P10 is only consistent if the sheet's strike window INCLUDES the retract up to the cancel point, i.e. window = contact_f + cancel_phase x retract. That is (c), or (b) with the window defined that way.
  - **Recommendation: (b) + (c)'s window definition.** The director writes windows that include the retract to the cancel point, pose-solver times the strike to fit, and the compiler aligns contact + honours P10.

## 4. Pre-mortem: what makes run 4 fail too

- Windows still end at contact (the sheets were written that way): P10 alone pushes lateness up and length stays > 1.15.
- The slide class is untouched: foot_slide_planted FAILs regardless of timing (most of it predates R1).
- M2b is a library property: compiling cannot fix arm-before-pelvis if the blocks have it.
- One more cycle is spent on a sheet (the control) whose windows don't match the new rule, proving nothing about the approved sheets.

## 5. Before run 4 vs after

**Before run 4 (to make it worth running):**
1. The trio's pick of (b) / (c), and the window definition. Without it the length / fidelity bars cannot pass.
2. Foot-slide diagnosis to a cause (a seam blend vs a block), on the run-3 data; CPU, no compile needed.
3. M2b on the library blocks alone (pose-solver's chain_check) vs compiled, to know whose it is.
4. The acceptance sheet: the control d1b0070b was written before P10; either the director re-windows it or the acceptance moves to an approved sheet written to the new window rule.

**After (they don't block run 4):** hit reactions played as the receiver's block (director's build #3), the measured run / dash arrival rows already in, the seg3 ideal re-run (running), the regression library.

## Addendum: foot-slide diagnosis (run-3 data, CPU only)

**208 of 252 slides (83 %) fall INSIDE a seam's blend window** (seam.blend_frames per actor). By the seam they belong to:
- blends into an UNDERLAY-composed strike: 75;
- blends right after a RECOVERY CUT: 51;
- block clips 20, head.slip 16, dash 12, footwork step_back / circle / sidestep 27, the clash 6.

**Cause (now confident):** blend_seams interpolates the WHOLE pose, legs + pelvis, from the outgoing to the incoming block over the window; foot_lock does not hold the planted feet through it. The two new R1 seam kinds make it worse:
- the recovery cut starts the blend mid-recovery, while the feet are moving;
- the underlay's frame 0 is the footwork's pose.

**Fix (general, no timing dependency):** during a seam blend, a foot that is planted at BOTH ends of the window is pinned: leg IK holds its world position over the whole window (the same pin as the underlay re-plant). A foot planted at only one end steps: it lifts and moves, and is never dragged. Canary: a blend between two poses whose planted foot differs by 20 cm must show a lifted step, not a slide. This goes **before run 4**.
