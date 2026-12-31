# move-gen: formula-fix PLAN from the baseline (drama path). Draft, not built
Date 2026-12-30 ~20:15. Baseline: release DR-20261230-1951 (tree dc5b0a73629b5e9c) + physics PC-REL-20261230-1913. Cells and numbers: BASELINE_20261230.md, section "move-gen: drama path cells".
Status: a WRITTEN PLAN for the board gate round. It is meant to become ONE shared design with engine-lead's step-4 pair solver / motion bible. Nothing here is built. Everything lands later as ONE drama release with canaries and a re-run of all baseline cells on that release.

## Rule for every fix
Each fix is a formula on base-humanoid frames + the body's MEASURED proportions (rig bone lengths, mesh sockets: acromion, palm, nape, waist; stature, shoulder width, chest depth, arm reach). No per-pair constant. A tolerance is either PHYSICAL-FIXED (one number for every body, in the rules registry) or DERIVED (computed per body from measurements, with the formula written down).

## 0. Diagnosed failures (with their cause)
| Cell | Failure | Cause (from the cell's own data) | Class |
|---|---|---|---|
| walk side by side (both pairs) | REACH-01 up to 230 cm, GROUND-01 up to 62 cm, f105–160 | `slow_walk` / `walk_by` never updates `marks`; the following `step_in` starts from the stale start mark (2.8 m back). Roots go y −0.78 (f90) → 1.97 (f135) → forward again | engine composition bug |
| high five r1 (both pairs) | crash (IndexError in side_of) | the partner's root track is unkeyed when high_five is the first beat; only components that key stands (converse) set it | engine composition bug |
| high five r2 | REACH/GRIP/JOINT-JUMP; palms 9–26 cm apart | the step to the stance ends after the scripted touch (2.25 s Manny, 2.88 s E vs 2.0 s) because the step duration comes from the distance, while the touch time is fixed. E: hand-side shoulders 0.24 m apart (stance too tight for 1.41 m) | timing not derived from the bodies |
| pat (both pairs) | Manny: elbow above shoulder (ARM-ELEV 109°); E: forearm 4.7 cm into her chin | the approach is an ABSOLUTE step_in point (from Dark × Shadow); the arm then solves whatever distance results. No pat stance formula | stance not derived |
| hug (both pairs) | Manny: Dark's arm 10 cm through his chest; E: Dark's own forearm in her torso 4 cm, E's arm 7 cm in Dark's abdomen | region targets (nape / mid_back), pole vectors and over/under roles are fixed per style, tuned on two equal-height bodies | regions/roles not derived |

## 1. Engine composition fixes (body-independent)
1a. Every component that moves an actor writes its end position and yaw back to `marks` (walk_by, gait paths, step_in, embrace release). Canary: a script "walk 3 m, then step_in to face" must have zero REACH/GROUND jumps at the join.
1b. Scene start keys every actor's stand from `marks` at f0, so any component can be first. Canary: high five as the only beat solves.
1c. NEW component `walk_side_by_side(A, B, dist_m, speed, stop="face")`:
- lanes parallel to the given heading;
- lateral gap = (shoulder_width_A + shoulder_width_B)/2 + clearance (the clearance is a physical-fixed rule, e.g. 0.15 m);
- the shorter stride sets the shared pace (cadence from leg length);
- the stop is a planted two-step turn to face, from the CURRENT pose.

## 2. Stances derived from the bodies
2a. High-five stance (high_five_stance exists and is general) gets TIMING from the bodies:
- the step is scheduled backwards from the touch: step_t0 = t_touch − step_duration(distance, leg length) − settle (≥ 6 frames);
- or the touch moves to the step end + settle, whichever the script marks as fixed.
- The hand-side shoulder spacing comes from the reach envelope (reach_frac × arm length of the SHORTER arm), not a fixed offset.
2b. NEW pat stance (`pat_stance(A, B)`), the same pattern as high_five_stance:
- solve A's foot position + yaw so that A's palm reaches B's acromion socket with the arm at reach_frac 0.70–0.85, elbow below the hand (ELBOW-01), arm elevation ≤ the ARM-ELEV limit;
- a partner shoulder higher than the limit allows (Manny) → step closer and/or switch the target to the upper arm (declared alternative zone);
- a short partner (E) → the forearm clears the chin by the CONTACT clearance, by moving A laterally (behind-shoulder approach).
2c. The pat lift becomes visible: 4–6 cm, scaled by forearm length, over ~4 drawings (ai-roundtable/strategy ask), two pats.

## 3. Hug: roles and regions from measured heights
3a. Role rule: the TALLER body's arms go OVER (nape/upper back), the shorter body's go UNDER (mid/lower back). Within a few cm of equal height, mirror (today's over-under).
3b. The region target point comes from the partner's measured sockets (nape, scapula, waist) and A's reach sphere:
- choose the highest region on the partner's back that A's palm reaches with reach_frac ≤ 0.9 without the forearm crossing the partner's neck/chest capsules;
- else the next region down;
- the arm-clearance-by-swivel rule picks the pole: no fixed pole vectors.
3c. Stance distance from both chest depths (already measured in embrace_stance) + head side from the role (the shorter head goes beside the taller one's shoulder/chest).
3d. Self-collision: the wrap of A's own arm around the partner is checked against A's own torso in the region choice, not only after the solve (the E cell: Dark's forearm in her own torso).

## 4. Measurement + laws in the same release (already decided)
- FLOOR/GROUND from physics_check foot_hull per frame (foot_hull.sole_height when it lands); the per-actor first-frame offset is removed.
- TOUCH-01 / KISS-01 call engine/engine_measure's gap directly, at RENDER-DEFAULT shape keys (render_keys_delta). face_mesh.py also applies them: Dark renders AT_ProfileDBS / AT_MouthW / AT_JawCorner.
- Kiss nose: ONE physical-fixed rule (D21): nose-to-partner ≥ 1.0 cm AND zero head/face penetration, every body, in the rules registry. The per-face nose-to-lip depth is used only to TARGET the kiss pose. Canary.
- CAM-CONTACT: every declared contact point (lips, palms, chest) is visible and unoccluded by either body or the hair, with the faces readable; the shot picks a 3/4 angle/lens that satisfies it. Canary: a camera behind the hair must FAIL.
- Hand-shape layer (step 4, shared with engine-lead): a per-contact declared hand shape (pat cupped, high five flat and aligned, normals anti-parallel ≤ 30°, hug spread hand), finger + thumb channels in the export, judged by the hand-mesh TOUCH-01.

## 5. Shared schema with engine-lead (motion bible, step 4): AGREED 20:2x
Build against ONE motion_bible.json (engine-lead writes action_template_schema when STEP 4 M1 locks v1):
- contact: effector = {bone, socket}, target = {bone, zone id from contact_zones.zones}, hand_shape = an id from contact_zones.hand_shapes, band = a registry id (gap_band_cm), never a number;
- approach = {stance_fn (a shared solver fn), reach_frac [min, max] (touches declared; strikes derived from the bone-reach law), anchor: touch | step};
- roles.rule ∈ {taller_over, role_swap, attacker_defender};
- clearances = registry ids only;
- phase_frames / reaction_start / lanes as in the draft.
Fields move-gen proposed adding: ACCEPTED by engine-lead (20:3x), 11 field groups at STEP 4 M1: exit, repeat (lift_frac x forearm), target_fallback (ordered zone ids, each re-checked by reach), partner_prep, visibility (CAM-CONTACT point id), timing_class per PHASE (ones/twos, checked against the fast_action_on_ones classifier, contradictions flagged), measure (which surface sets; the verdict is ALWAYS mesh at render-default keys).
CONSEQUENCE for the drama laws: capsules are never a contact verdict, only pair-proximity checks. So CONTACT-02 on DECLARED body contacts (forearm/chest on the partner in hugs, chin on shoulder) moves to the body mesh at render-default keys in the same release; BODY-01 capsules stay as the undeclared-overlap proximity check.
The original draft follows (superseded by the above):
Each contact action declares the following, so fight and drama use one layer:
- `contact`: {zone_A, zone_B (sockets), hand_shape, band (touch 0..0.5 cm)};
- `approach`: {stance_fn, reach_frac range, timing anchor (touch-fixed or step-fixed)};
- `roles`: {rule (taller-over / mirror / attacker-defender)};
- `clearances`: [physical-fixed ids from the registry].

## 6. Verification plan
After the release:
- re-run all 8 baseline cells + the generalisation sweep (Dark × Shadow, × Dark v1.5, × Manny, × Quinn, Quinn × Manny, Dark × VRoid E non-romantic, scaled Dark 0.86–1.14, arms ±10 %, head ±10 %), one release stamp, sweep_index.json for verify_sweep.py;
- every new rule has its canary run in the suite;
- report per cell PASS/FAIL + which failures are generality vs hand shape.

## Estimate (AI time, ×1.5 buffer included)
- 1a–1c: 1.5–2 h.
- 2a–2c: 2–3 h.
- 3a–3d: 3–4 h (the biggest risk).
- 4: 2–3 h.
- Sweep + canaries: ~1.5 h.
Total ≈ 10–13 h. Order: 1 → 2 → 4 → 3 (hug last: it needs the hand shapes and the shared schema).
