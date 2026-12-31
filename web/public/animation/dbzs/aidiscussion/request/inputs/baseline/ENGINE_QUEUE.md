# Engine-lead queue (after STEP 1 unless marked)

## 2026-12-30 (from ChatGPT retro, adopted by orchestrator): queued after STEP 1, alongside STEP 4 solver
- (a) motion_packet: export knuckle / fist-surface points + face/lip landmarks per frame (via measure.py once it exists).
- (b) METADATA-01 consistency check + canary: metadata must agree with frames (e.g. 4l hitstop_f=0 while f42-45 held).
- (c) STEP 4 solver: 180-deg mirror = INITIALISATION only; each body re-solved against its own bones (no copied pose).
## Already queued
- Make "reaction at measured contact" general (style hit_reaction.start) after C9.
- Physics-check flip (touch-only laws + capsule fit) after C9; ping them.
- fast_action_on_ones live after C9 (timing helper).
- v1.7e intake (dark_v17e/shadow_v17e) -> tell unreal-target; farewell re-solve verdict.
## Clip 4n leftovers for STEP 4 (board gate verification 2026-12-30)
- Contact: hold the contact at the measured touch frame (4n f40 = 0.2 cm) so the hit sits in the 0-0.5 cm band; ZONE angle <= 60 via lean + elbow.
- Foot slide: A right foot up to 4.45 m/s, left 2.6 m/s (f0-117) -> foot-lock IK on planted feet (bible grounding rule), dash clip has no foot holds.
- Pop f27-30 (16.9 / 15.8 cm): covered by fast_action_on_ones (live 2026-12-30) on the next solve; verify.
## Crash (CR01) step-back (3-cycle cap hit 2026-12-30: (b) x2 + (a) x1)
- WAIT for unreal-target GC hierarchy + per-leaf OBB export (static, headless).
- Then measure: does a through-path between real leaf pieces exist? (engine, CPU, no solve).
- If none: options for Neco with a picture each: (i) Unreal true smash-through of base, (ii) different rock, (iii) "into" crater beat.
## C9 regressions -> STEP 4
- A hip abduction -49 deg at knee step-in (f154-158); get-up rise 106 cm one-drawing pop (f271) + B ankle inversion; blocks -2.4/-3.5 cm too deep under touch-only.
## Speed note (after gate integrity)
- physics_check capsule-fit table: first gate per profile builds ~10 min (plan1_40 649 s), cached after. Pre-build tables at intake (add to model_sheet / intake step) so clip runs never pay it.
## pc_world format v2 (physics-check request via strategy, 2026-12-30)
- Append 9 rig26 extras after the 17 joints: LeftToeBase head/tail, RightToeBase head/tail, HeadBase, 4 knuckles; extend joints_bones. Versioned format field; every pc_world reader audited (many assume 17). Do with measure.py (same FK source). physics-check reads toes from sibling choreo meanwhile.
## Hand contacts (orchestrator decision 2026-12-30)
- (a) measure.py: open-hand contact API (palm plate + finger/thumb mesh points) for TOUCH-01 / contacts; move-gen switches TOUCH-01 to it.
- (b) STEP 4: hand-shape layer (pat cupped, high five flat aligned, hug spread) declared per touch action in motion_bible; then farewell re-solve -> final.
- (queued) move engine/intake/v17e_work/render_space_contacts.py into engine/measure.py as the open-hand contact API (roundtable now uses it as contact verdict)
- C9 camera: from ~f243 lens at/behind mesa wall (crash invisible); camera keep-out vs anchored/set geometry must hold through crash shots
- CRASH: anchored sets = leaf-only (debris_clear, fracture_stage) [doing now]; burst-lead timing proposal pending orchestrator
## After final canary suite (D17, 2026-12-30)
- post_render fx_cover: re-baseline thresholds at hit frames on the MERGED FX pass (old fxonly pass skipped strike hit-flash cards) + canary (hit frame w/o flash card FAIL, normal PASS). One small bump.
- rules registry: Unreal re-render equivalence bound = noise floor (mean 0.79% / max 3.1% pixels > 8/255).
## Next bump window (after final suite): physics batch 4 + D17 fx_cover + frame_check.py -> GATE_FILES; then ONE canary run.
## APPROVED capability (orchestrator, Neco request 2026-12-30): GENERAL parametric body variant
- variant = scaled mesh + rest bones (uniform scale + limb/head/torso ratios) fed through the EXISTING intake -> every derived file re-derived (physics fit, hulls, visual capsules, sockets, joint_law entries, cloth panels, attributes) + model_sheet.
- CPU-test bodies (no RENDER-01 unless rendered). First targets: Dark x0.86 / x1.12 / x1.14 for the sweep. Unblocks Level 2 intake.
- Start: after STEP 1 closes, own helper, parallel with STEP 4. Estimate updated when the sweep report lands.
- C10 debris: when chunks_ENG-20261230-E2E-CR01-v15r7C10-1825.json lands -> run engine/analysis/crash_leaf/crash_leaf.py <export> <choreo>; pass = 0 cm release->rest; else numbers + 3 options to orchestrator (no iteration)
- After baseline: convert ~40 BODY-SCALED tolerances to formulas (TOLERANCE_CLASSIFICATION_20261230.md), locate wrist_trim, fix hold_separate touch band to 0..0.5 + register; one bump + canaries
- Release scope gap: characters/*/visual_capsules.json, render_keys_delta.npz, attributes.json, humanoids/*.json, live_profiles/actor_profiles not hashed in v0.5.0-fight-r1 -> include in next release
- Re-render noise floor: provisional (mean 0.79% / max 3.1% px >8/255, n=1 pair, review/speed/NOISE_FLOOR.md); asked unreal-target for >=3 pairs before hard bound
- Check physics mass scaling: Hana 31.4 kg at 1.41 m (adult_f preset cube-scaled) looks low vs real adult ~40-45 kg; decide formula (cube vs height^2.x) in variant/tolerance work
## fight-r2 (after baseline): known r1 defects
- D-1 pair_pick.py:190 block aim band[0]+1.0 -> inside touch band
- D-2 ones window source-frame skip (crash fly-back 1.69 m teleport f209) + hard continuity on ones-window output (mine)
- D-3 evade clearance must include defender arms
- D-4 hip abduction cap in knee reach (joint-law-aware reach)
- D-5 scope gap: fight_director/*.py etc into release hash
- D-6 append canary result to r1
- wire run_engine --release pinning (RELEASE_PROCESS.md)
- Registry (post-baseline bump): KISS-01 nose clearance >=1.0 cm + zero head/face penetration, PHYSICAL-FIXED (D21); measured on the render pose AT render-default shape keys (board confirmed: no ledger decision chose keys 0)
- fight-r2: engine_measure.poser alias map (skin names dark_v17e->darkness_v1.7e etc) + joint_law drama rot layout support so gate_manifest measures drama choreos
- after fight-r2: RE-MEASURE recorded drama baseline cells with gate_manifest (no re-solve) as second independent source next to move-gen's laws
- STEP 4 M1: motion_bible action_template_schema = contact{effector{bone,socket},target{bone,zone},hand_shape id,band registry id} + approach{stance_fn,reach_frac (strikes derived from elbow+lean),anchor} + roles.rule{taller_over,role_swap,attacker_defender} + clearances[registry ids]; merge move-gen plan review/baseline/MOVEGEN_FORMULA_FIX_PLAN_20261230.md
- action_template_schema += exit{waypoint id, frames from release speed}, repeat{count, lift_frac x forearm, drawings/beat}, target_fallback[zone ids], partner_prep{turn_to_face, settle_frames}, visibility{contact-point id for CAM-CONTACT}, timing_class per phase (must agree with fast_action_on_ones), measure{surface sets; always mesh @ render-default keys}
- Post-baseline registry check: board draft numbers changed 20:06 - nose_clearance >=1.0 cm (D21), high_five palms at head top +-5 cm / arm_ext 0.85-0.95 / elbow interior 145-165 (flex 15-35, inside joint_law), pop_scope ruling, over_under_hug trapezius zone
- fight-r2: crash camera keep-out through explosion (C10 lens inside/against rock from ~f240); crash_leaf.py no_fixed IndexError on rows9 (optional path step) fix
- fight-r2: apply choreographer grapple pin proposal (side-session-notes/local_079fcd24-.../choreographer_grapple_pin_fight-r2_proposal.diff): grapple() plays only pinned+approved runs w/ matching sha256; skip+count unpinned; HARD_STOP rc5 on mismatch; stamp grapple_pins_used; drop newest-glob + LIB_GRAPPLE_RUN_PREFIX; + canary. Side effect: Act 1 grapple beats drop until a Level 1 pin approved.
- AFTER 9 BASELINE renders drain: GO canaries -> physics_check/venv/Scripts/python.exe engine/tests/run_canaries.py --keep (rules 37bc383364be); if green -> engine/analysis/append_canary_final.py (adds canary_final to r1.1). Note physics FRICTION row = physics harness issue (fix in their next release), not a gate defect.
- fight-r2: rebuild_pc_world_final 17 joints from choreo_fk (single truth); TIMING LAYER (fast_action_on_ones, mine) must slerp rotations + derive joints by FK (it blends stored positions -> drift up to 9.9 cm C10; stage-proven on BL2); hold_separate also via rotations/IK; NEW required check JOINTS-FK-01 (stored joints vs FK <= 0.5 cm) + canary
- fight-r2: JOINTS-FK-01 as LAST stage before manifest AND on variant outputs + canary (planted 2 cm joint-only shift FAILs); audit stages writing joint positions directly: variants/variant_one.py:50/111, kinds.py:69/290, choreo_solve.py:457, guard_pose.py:327, played_guard.py:846/863, block_surface.py:651, fracture_stage.py:299, rubble_rest.py:186, joint_law.py:941 (review/alignment/AUDIT_LOG.md FIGHT-R2 MUST-HAVE)
