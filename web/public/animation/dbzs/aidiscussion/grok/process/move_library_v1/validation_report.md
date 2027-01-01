# Move Library v1 — Validation & Chaining Report

- **Generated (UTC):** `2027-01-01T20:10:53Z`
- **Schema:** `grok/process/fight_frame_schema.json` (JSON Schema Draft 2020-12, backward-compatible `studio_frame_v1.0` + `move_clip_v1.0`)
- **Migrated Move Files Validated:** **92** (**92 PASS / 0 FAIL**)
- **Backward-Compatibility Scene Checks (`studio_frame_v1.0`):** **3/3 PASS** (`golden_clip1_knee_example.json`, `drama_sit_down_example.json`, `roundtrip_test1_frames.json`)
- **Pose-Chaining Matrix:** **8,372** ordered pairs evaluated — **7,657 compatible**, **715 incompatible** (supine/downed exits cannot chain into standing strikes without a get-up transition).

## Sample Conversational Fight Chains Tested

| Chain | Result | Step-by-Step Verification |
|---|---|---|
| `move.reg.footwork_circle_v2` -> `move.strike.lead_jab_layer_v1` -> `move.strike.rear_cross_layer_v1` -> `move.clinch.rising_knee_roundtrip_v1` -> `move.proc.react_stagger_back_v1` | **PASS** | `footwork_circle_v2`->`lead_jab_layer_v1`: OK; `lead_jab_layer_v1`->`rear_cross_layer_v1`: OK; `rear_cross_layer_v1`->`rising_knee_roundtrip_v1`: OK; `rising_knee_roundtrip_v1`->`react_stagger_back_v1`: OK |
| `move.reg.locomotion_walk_v1` -> `move.strike.lead_jab_layer_v1` -> `move.proc.low_sweep_v1` -> `move.proc.react_fall_swept_down_v1` | **PASS** | `locomotion_walk_v1`->`lead_jab_layer_v1`: OK; `lead_jab_layer_v1`->`low_sweep_v1`: OK; `low_sweep_v1`->`react_fall_swept_down_v1`: OK |
| `move.reg.footwork_circle_v2` -> `move.clinch.rising_knee_roundtrip_v1` -> `move.proc.tornado_kick_v1` -> `move.proc.react_fall_back_down_v1` | **PASS** | `footwork_circle_v2`->`rising_knee_roundtrip_v1`: OK; `rising_knee_roundtrip_v1`->`tornado_kick_v1`: OK; `tornado_kick_v1`->`react_fall_back_down_v1`: OK |
| `move.proc.react_fall_back_down_v1` -> `move.strike.lead_jab_layer_v1` | **FAIL (expected negative test)** | `react_fall_back_down_v1`->`lead_jab_layer_v1`: BLOCKED (pelvis 0.12H vs [0.45,0.62]H) |

## Per-Move Schema Validation Table

| Move ID | Class | Frames | File | Status | Reason |
|---|---|---:|---|---|---|
| `move.clinch.rising_knee_roundtrip_v1` | A | 145 | `moves/move.clinch.rising_knee_roundtrip_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.strike.rear_cross_layer_v1` | A | 28 | `moves/move.strike.rear_cross_layer_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.strike.lead_jab_layer_v1` | A | 23 | `moves/move.strike.lead_jab_layer_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.choreo.block_composed_test` | A | 23 | `moves/move.choreo.block_composed_test.json` | **PASS** | Valid move_clip_v1.0 |
| `move.choreo.body_shadow_v1.7e` | A | 23 | `moves/move.choreo.body_shadow_v1.7e.json` | **PASS** | Valid move_clip_v1.0 |
| `move.choreo.hook_manny_v2` | A | 29 | `moves/move.choreo.hook_manny_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.choreo.hook_quinn_v2` | A | 29 | `moves/move.choreo.hook_quinn_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.choreo.hook_shadow_v1.7e` | A | 29 | `moves/move.choreo.hook_shadow_v1.7e.json` | **PASS** | Valid move_clip_v1.0 |
| `move.choreo.jab_manny_v2` | A | 23 | `moves/move.choreo.jab_manny_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.choreo.jab_quinn_v2` | A | 23 | `moves/move.choreo.jab_quinn_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.choreo.jab_shadow_v1.7e` | A | 23 | `moves/move.choreo.jab_shadow_v1.7e.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.chibi_block_high_v1` | A | 26 | `moves/move.proc.chibi_block_high_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.chibi_block_mid_v1` | A | 26 | `moves/move.proc.chibi_block_mid_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.chibi_cover_tuck_v1` | A | 26 | `moves/move.proc.chibi_cover_tuck_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.chibi_headbutt_v1` | A | 31 | `moves/move.proc.chibi_headbutt_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.chibi_lunge_palm_v1` | A | 32 | `moves/move.proc.chibi_lunge_palm_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.chibi_parry_palm_v1` | A | 26 | `moves/move.proc.chibi_parry_palm_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.chibi_side_sweep_v1` | A | 38 | `moves/move.proc.chibi_side_sweep_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.chibi_tackle_push_v1` | A | 41 | `moves/move.proc.chibi_tackle_push_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.headbutt_forehead_v1` | A | 34 | `moves/move.proc.headbutt_forehead_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.low_sweep_v1` | A | 54 | `moves/move.proc.low_sweep_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.react_fall_back_v1` | A | 66 | `moves/move.proc.react_fall_back_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.react_fall_back_down_v1` | A | 43 | `moves/move.proc.react_fall_back_down_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.react_fall_swept_down_v1` | A | 42 | `moves/move.proc.react_fall_swept_down_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.react_stagger_back_v1` | A | 26 | `moves/move.proc.react_stagger_back_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.spin_tpose_fist_v1` | A | 49 | `moves/move.proc.spin_tpose_fist_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.proc.tornado_kick_v1` | A | 52 | `moves/move.proc.tornado_kick_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.air_dash_v1` | B | 24 | `moves/move.reg.air_dash_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.air_flight_v1` | B | 24 | `moves/move.reg.air_flight_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.air_knock_down_v1` | B | 24 | `moves/move.reg.air_knock_down_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.air_knock_up_v1` | B | 24 | `moves/move.reg.air_knock_up_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.air_land_recover_v1` | B | 24 | `moves/move.reg.air_land_recover_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.air_pose_v1` | B | 24 | `moves/move.reg.air_pose_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.cast_palm_extend_v1` | B | 24 | `moves/move.reg.cast_palm_extend_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.combo_flurry_v1` | B | 24 | `moves/move.reg.combo_flurry_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.combo_jab_alternating_5_v1` | B | 24 | `moves/move.reg.combo_jab_alternating_5_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.dodge_lean_back` | B | 24 | `moves/move.reg.dodge_lean_back.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.dodge_sway_slip_vs_jab_v1` | B | 24 | `moves/move.reg.dodge_sway_slip_vs_jab_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.environment_rock_fracture_v1` | B | 24 | `moves/move.reg.environment_rock_fracture_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.face_reaction_straight` | B | 24 | `moves/move.reg.face_reaction_straight.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.footwork_circle_v2` | B | 24 | `moves/move.reg.footwork_circle_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.footwork_shuffle_v2` | B | 24 | `moves/move.reg.footwork_shuffle_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.footwork_sidestep_v2` | B | 24 | `moves/move.reg.footwork_sidestep_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.footwork_step_back_v2` | B | 24 | `moves/move.reg.footwork_step_back_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.getup_kipup_v1` | B | 24 | `moves/move.reg.getup_kipup_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.guard_block_v1` | B | 24 | `moves/move.reg.guard_block_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.head_bob` | B | 24 | `moves/move.reg.head_bob.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.head_slip_L` | B | 24 | `moves/move.reg.head_slip_L.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.head_slip_R` | B | 24 | `moves/move.reg.head_slip_R.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.head_weave` | B | 24 | `moves/move.reg.head_weave.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.kick_front_push_v1` | B | 24 | `moves/move.reg.kick_front_push_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.kick_jump_front_v1` | B | 24 | `moves/move.reg.kick_jump_front_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.locomotion_dash_v5` | B | 24 | `moves/move.reg.locomotion_dash_v5.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.locomotion_run_back_v1` | B | 24 | `moves/move.reg.locomotion_run_back_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.locomotion_run_pixar_v3` | B | 24 | `moves/move.reg.locomotion_run_pixar_v3.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.locomotion_step_v1` | B | 24 | `moves/move.reg.locomotion_step_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.locomotion_walk_v1` | B | 24 | `moves/move.reg.locomotion_walk_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.move_slide_back_v1` | B | 24 | `moves/move.reg.move_slide_back_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.move_vanish_v1` | B | 24 | `moves/move.reg.move_vanish_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.pair_clash_fist_v1` | B | 24 | `moves/move.reg.pair_clash_fist_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.pair_double_punch_cross_counter_v1` | B | 24 | `moves/move.reg.pair_double_punch_cross_counter_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.pose_hold_last` | B | 24 | `moves/move.reg.pose_hold_last.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.posture_crouch_v2` | B | 24 | `moves/move.reg.posture_crouch_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.posture_crouch_v3` | B | 24 | `moves/move.reg.posture_crouch_v3.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.posture_downed_supine_v1` | B | 24 | `moves/move.reg.posture_downed_supine_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.posture_guard_v1` | B | 24 | `moves/move.reg.posture_guard_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.posture_kneel_v2` | B | 24 | `moves/move.reg.posture_kneel_v2.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.posture_kneel_v3` | B | 24 | `moves/move.reg.posture_kneel_v3.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.posture_kneel_v4` | B | 24 | `moves/move.reg.posture_kneel_v4.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.punch_lead_hook_v1` | B | 24 | `moves/move.reg.punch_lead_hook_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.punch_lunge_straight_v1` | B | 24 | `moves/move.reg.punch_lunge_straight_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.punch_rear_straight_jab_v1` | B | 24 | `moves/move.reg.punch_rear_straight_jab_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.punch_rear_uppercut_v1` | B | 24 | `moves/move.reg.punch_rear_uppercut_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.react_driven_back_v1` | B | 24 | `moves/move.reg.react_driven_back_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.react_knock_down_v1` | B | 24 | `moves/move.reg.react_knock_down_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.react_launch_v1` | B | 24 | `moves/move.reg.react_launch_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.react_pop_v1` | B | 24 | `moves/move.reg.react_pop_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.react_roll_with_punch` | B | 24 | `moves/move.reg.react_roll_with_punch.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.react_stagger_recover_v1` | B | 24 | `moves/move.reg.react_stagger_recover_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.slap_backhand_v1` | B | 24 | `moves/move.reg.slap_backhand_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.slap_forward_v1` | B | 24 | `moves/move.reg.slap_forward_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.reg.strike_feint_v1` | B | 24 | `moves/move.reg.strike_feint_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.template.cross_single` | B | 36 | `moves/move.template.cross_single.json` | **PASS** | Valid move_clip_v1.0 |
| `move.template.high_five` | B | 36 | `moves/move.template.high_five.json` | **PASS** | Valid move_clip_v1.0 |
| `move.template.hug_over_under` | B | 36 | `moves/move.template.hug_over_under.json` | **PASS** | Valid move_clip_v1.0 |
| `move.template.pat_shoulder` | B | 36 | `moves/move.template.pat_shoulder.json` | **PASS** | Valid move_clip_v1.0 |
| `move.template.walk_side_by_side` | B | 36 | `moves/move.template.walk_side_by_side.json` | **PASS** | Valid move_clip_v1.0 |
| `move.grok_v51.strike_knee_clinch_body_v1` | B | 24 | `moves/move.grok_v51.strike_knee_clinch_body_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.grok_v51.kick_spinning_back_v1` | B | 24 | `moves/move.grok_v51.kick_spinning_back_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.grok_v51.kick_low_sweep_v1` | B | 24 | `moves/move.grok_v51.kick_low_sweep_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.grok_v51.pair_hip_throw_v1` | B | 24 | `moves/move.grok_v51.pair_hip_throw_v1.json` | **PASS** | Valid move_clip_v1.0 |
| `move.grok_v51.kick_flying_jump_v1` | B | 24 | `moves/move.grok_v51.kick_flying_jump_v1.json` | **PASS** | Valid move_clip_v1.0 |
