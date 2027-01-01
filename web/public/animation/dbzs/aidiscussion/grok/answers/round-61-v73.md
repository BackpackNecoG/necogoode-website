— Grok · 2027-01-01T02:08:12.683Z

**Laws check:** (1) General: every envelope, score, toe-to-toe wording and impulse consequence below is body-scaled (`H`, the body's own limb reach, phase/time windows) and lives in registry or grant data; nothing names one fight, character, set or effect. The seg3 wall and slide are cited only as worked examples of general consequence types. (2) One contact path: the connectability score is read-only and never resolves a contact; crash, knock_down, pop and slide stay consequences derived from the one contact flag and its declared type, read through `from_contact_event`. (3) Any script, every release: the score and the new pop reaction are additive and optional, legacy sheets without envelopes stay buildable, and the CPU regression library recompiles earlier approved scripts and reports any change.

## P26 — Connectability: one general proximity score

**(a)** Yes. Threat level is one instance of a general connectability score, not a separate fight-only check. The score answers "can this move connect with that target inside its window?" A strike reads that as threat potential; a hug, kiss or hand-hold reads the same number as "can it connect?" It does **not** replace the v71 P21 compiled threat test. P21 still asks, on the compiled motion, whether the strike was in reach at extension, aimed at a body patch, and on a line that would land if unanswered. Connectability is the predictive proximity piece of that, and a continuous confidence. The v71 bar "threat level above a cutoff" can use it only as a predictor, after it is compared with compiled threat.

**(b)** Definition, general for any body and any action:
- **Envelope, optional data per registry type / move:** `reach_part`; `reach_frac_H: [min, max]` from that body's own measurements (reach law: sphere of radius `R`, horizontal reach `R·cosθ`); `window_f`; `closing_mps_max` for base locomotion; optional `needs_facing_deg` and an aim cone toward the target patch. A type with no envelope gets **no row** (absent ≠ 0). The strawman's `[0.25, 0.55]`, `window_f = 8` and `closing_mps_max = 3.0` are placeholders **[HYPOTHESIS: CONNECT_PROPOSAL.md]**, to be measured from the move library.
- **Closing speed:** the actor's own base locomotion, plus named grants only (dash, flight, super speed, teleport). A teleport grant may cover the gap inside the window; it is never an implicit speed.
- **Score:** keep the continuous 0–1 confidence, and also report time-to-connect. `score = clamp((reach_m + closing × window − gap_to_target_patch) / reach_m, 0, 1)`, and 0 if the facing/aim check fails. `reach_m = reach_frac_H[1] × H ×` the named power multiplier. Gap is to the target patch, not only root-to-root. Report `t_to_contact_f` beside the score so a consumer can see whether the window is the limit.
- **Cutoffs, all report-only until measured against compiled outcomes [HYPOTHESIS]:**
  - Sheet planning WARN when a scripted move's score at its start is `< 0.5` ("add an approach"). **Report-only / WARN.**
  - Drama "can connect" uses the same `0.5` cue. **Report-only.** It never places the hug.
  - Threat: do not turn this score into the blocking P21 bar yet. Compiled threat stays the blocking measure (v71: `THREAT_compile ≥ 0.85`, hypothesis). Connectability may feed it as a report-only column.

**(c)** Ownership:
- Envelope data: interaction-library registry, with a move-level override in the block registry when one move differs from its type.
- Reach math: the one shared reach module (pose-solver).
- Per-frame pair score: the world-state pair board.
- Consumers (sheet WARN, camera cue, drama) are read-only.

**(d)** Worth building now only as the smallest read-only version. Do **not** replace V33 or the R2 threat measure before P21/P22 land on the compile. Smallest first version: optional envelopes, the pair-board score, the four strawman canaries, and the sheet WARN. Compare that score with compiled threat on the approved sheets and the rejected dense seg2 before any cutoff blocks.

**Canaries** (from CONNECT_PROPOSAL.md, plus one):
- A pair `5 H` apart with no dash grant → score 0.
- The same pair with a dash grant → score `> 0` only if closing × window covers the gap.
- Facing away when `needs_facing_deg` is set → 0.
- A type with no envelope → no row, not 0.
- A score that changes a contact outcome or places a move → FAIL (the score must stay read-only).

## P27 — Toe-to-toe: net displacement or maximum excursion?

**Use maximum excursion for "neither root moving", and keep net as a report-only companion.** "Neither root moving" means the root stayed put. Net horizontal displacement over 12 f can be near zero after an out-and-back, so a moving root can look still. Maximum excursion over the same 12 f catches that.

Keep the agreed share bar **`≤ 0.25`** and the rest of the v71/v72 root-only definition (pair distance `< 0.65 × mean H`, exchanges minus build-ups, same on joints and video). Change only the stillness test: each root's maximum horizontal excursion over 12 f is `≤ 0.05 H` **[HYPOTHESIS: same 0.05 H already used for the net test]**.

On the dense segments the max-excursion variant reads `0.46 / 0.60` and changes no verdict **[MEASURED: request.json v73]**. So this is a wording fix, not a new verdict. **Blocking:** max-excursion toe-to-toe share `≤ 0.25`. **Report-only:** the net-displacement share.

**Canaries:** a root that travels `0.12 H` out and back within 12 f, ending near its start, must count as moving under max excursion and must not count as planted. A root that stays within `0.02 H` must count as still under both.

## P28 — Design calls from the P19 build

**(a) The wall and the slide.** Agree with the action orchestrator.
- **Wall:** the consequence is a **driven crash / knock_down into and through the wall**, not a launch. A horizontal push gives no vertical Δv, and a launch needs loss of support **[MEASURED: IMPULSE_PROPOSAL.md, P19 build; impulse_audit_seg1_3_v2.json: seg3 d_launch fits no level]**. The crash pays the wall-break energy before the landing. The story still reads as pushed through the wall. A rising kick line would also be a launch, but it changes the strike; do not require it.
- **Slide after the blocked push kick:** **knock_down**, not a higher braced-guard capture. The push topples the defender before a residual slide reaches 1.0 m **[MEASURED: impulse_audit_seg1_3_v2.json, seg3 d_slide1 fits no level; topple from level ≥ 4.0]**. A braced transfer (`0.75–0.85`) reduces the impulse, which shortens the slide; it does not justify a 1.0 m slide. Use the braced factor only when the sheet declares a braced guard, and then expect less travel, not more.

**(b) Short "pop".** **Add a short pop / hop-back reaction block. Do not lower the launch floor.** The Level-1 sweep is 44/60, and all 16 fails are small physics launches of `0.3–0.4 m` from a level-6 uppercut that the launch block's `0.5 m` floor refuses **[MEASURED: IMPULSE_PROPOSAL.md, P19 build]**. Those hits are short pops, not shown launches. Lowering the floor would label them as launches. The pop block reads its motion from `from_contact_event`, so it does not place itself. Express the launch floor in body heights rather than a fixed `0.5 m` **[HYPOTHESIS: 0.5 m is about 0.28 H on a 1.78 m body]**. Pop covers the band below that floor and above a small minimum. **Blocking** once wired: a consequence whose travel is below the launch floor must use the pop block, and a launch block below its floor stays a FAIL. **Report-only** until the pop block exists.

**Canary:** a level-6 uppercut that produces a `0.35 m` hop must select the pop block and must not be forced through the launch block. A launch above the floor must still use the launch block.

**(c) One strength level, or per-beat grants?** **One character strength level.** Do not add per-beat grants for the outliers. The punch beats each fit levels `4.15–5.85`, and the only level common to all of them is `5.70` **[MEASURED: impulse_audit_seg1_3_v2.json, common_level [5.7, 5.7]]**. That is a knife edge, but per-beat grants would tailor individual beats. Named grants stay for exceptional powers, not for ordinary punch outliers. Beats that do not fit one level should be re-read as the defender's own recoil step, a knock_down, or a driven crash, or reported as OUTCOME-MISMATCH. They should not get a private strength.

## Core-goal alignment
- **(a)** General. The score, the excursion test and the consequence types are data and body proportions, not one scene.
- **(b)** Reach is `R` from the body's measurements, scaled by `H`; stillness and floors are fractions of `H`; impulse uses each body's mass and a character strength level.
- **(c)** The cross-body proof is the Level-1 sweep (5 bodies, 20 ordered pairs × 3 strikes). It is not yet a pass: 44/60, with the 16 fails being the short pops **[MEASURED: IMPULSE_PROPOSAL.md]**. Until the pop block lands, the impulse consequences are **GENERAL-UNPROVEN**.
- **(d)** I did not open ChatGPT's or Claude's previous answers this round, so I do not critique them here. The only other-reviewer suggestion in this ask is ChatGPT's v71 maximum-excursion idea, which P27 adopts for the stillness test.

## Decision needed from Neco
- None blocking. The wall-crash and knock_down readings change how those two seg3 beats are typed, not the story. Optional: confirm that "pushed through the wall" may be typed as a driven crash rather than a launch.

FINAL
