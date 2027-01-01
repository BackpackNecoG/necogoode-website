# Move Library v1.1 — Validation & Chaining Report

- **Generated (UTC):** `2027-01-01T20:38:32Z`
- **Schema:** `grok/process/fight_frame_schema.json` (Draft 2020-12: `studio_frame_v1.0` + `move_clip_v1.0`)
- **Migrated Move Files Validated:** **226** (**226 PASS / 0 FAIL**) — 92 v1.0 moves + 128 v1.1 commercial-OK L4 mocap clips
- **Backward-Compatibility Scene Checks (`studio_frame_v1.0`):** **3/3 PASS**
- **Pose-Chaining Matrix:** **50,850** ordered pairs evaluated — **42,346 compatible**, **8,504 incompatible** (supine/downed exits still correctly block standing follow-ups because all 38 mocap getups are `private_only`).

## Sample Conversational Fight Chains Tested

| Chain | Result | Step Summary |
|---|---|---|
| `pexels_6296447_left_fighter_0000_guard` -> `footwork_circle_v2` -> `lead_jab_layer_v1` -> `rear_cross_layer_v1` -> `pexels_7777386_right_fighter_0044_uppercut` -> `pexels_7777386_left_fighter_0075_knee_strike` -> `rising_knee_roundtrip_v1` -> `react_stagger_back_v1` -> `pexels_7777386_left_fighter_0048_dash` -> `pexels_7777386_left_fighter_0081_high_kick` -> `keyframes_proc_react_fall_back_down` | **PASS** | 10/10 links OK |
| `locomotion_walk_v1` -> `lead_jab_layer_v1` -> `keyframes_proc_low_sweep` -> `keyframes_proc_react_fall_swept_down` | **FAIL (expected negative test)** | 2/3 links OK; blocked: keyframes_proc_low_sweep->keyframes_proc_react_fall_swept_down (pelvis 0.443H vs [0.063,0.363]H) |
| `keyframes_proc_react_fall_back_down` -> `lead_jab_layer_v1` | **FAIL (expected negative test)** | 0/1 links OK; blocked: keyframes_proc_react_fall_back_down->lead_jab_layer_v1 (pelvis 0.12H vs [0.45,0.62]H) |

## Per-Move Schema Validation Table (All 220 Moves)

| Move ID | Class | Frames | File | Status |
|---|---|---:|---|---|
| `move.capture.clinch_entry_collar_tie_v1` | A | 73 | `moves/move.capture.clinch_entry_collar_tie_v1.json` | **PASS** |
| `move.capture.dodge_slip_L_v1` | A | 73 | `moves/move.capture.dodge_slip_L_v1.json` | **PASS** |
| `move.capture.dodge_slip_R_v1` | A | 73 | `moves/move.capture.dodge_slip_R_v1.json` | **PASS** |
| `move.capture.dodge_sway_back_v1` | A | 73 | `moves/move.capture.dodge_sway_back_v1.json` | **PASS** |
| `move.capture.react_get_up_from_prone_v1` | A | 97 | `moves/move.capture.react_get_up_from_prone_v1.json` | **PASS** |
| `move.capture.react_get_up_from_supine_v1` | A | 97 | `moves/move.capture.react_get_up_from_supine_v1.json` | **PASS** |
| `move.choreo.block_composed_test` | A | 23 | `moves/move.choreo.block_composed_test.json` | **PASS** |
| `move.choreo.body_shadow_v1.7e` | A | 23 | `moves/move.choreo.body_shadow_v1.7e.json` | **PASS** |
| `move.choreo.hook_manny_v2` | A | 29 | `moves/move.choreo.hook_manny_v2.json` | **PASS** |
| `move.choreo.hook_quinn_v2` | A | 29 | `moves/move.choreo.hook_quinn_v2.json` | **PASS** |
| `move.choreo.hook_shadow_v1.7e` | A | 29 | `moves/move.choreo.hook_shadow_v1.7e.json` | **PASS** |
| `move.choreo.jab_manny_v2` | A | 23 | `moves/move.choreo.jab_manny_v2.json` | **PASS** |
| `move.choreo.jab_quinn_v2` | A | 23 | `moves/move.choreo.jab_quinn_v2.json` | **PASS** |
| `move.choreo.jab_shadow_v1.7e` | A | 23 | `moves/move.choreo.jab_shadow_v1.7e.json` | **PASS** |
| `move.clinch.rising_knee_roundtrip_v1` | A | 145 | `moves/move.clinch.rising_knee_roundtrip_v1.json` | **PASS** |
| `move.grok_v51.kick_flying_jump_v1` | B | 24 | `moves/move.grok_v51.kick_flying_jump_v1.json` | **PASS** |
| `move.grok_v51.kick_low_sweep_v1` | B | 24 | `moves/move.grok_v51.kick_low_sweep_v1.json` | **PASS** |
| `move.grok_v51.kick_spinning_back_v1` | B | 24 | `moves/move.grok_v51.kick_spinning_back_v1.json` | **PASS** |
| `move.grok_v51.pair_hip_throw_v1` | B | 24 | `moves/move.grok_v51.pair_hip_throw_v1.json` | **PASS** |
| `move.grok_v51.strike_knee_clinch_body_v1` | B | 24 | `moves/move.grok_v51.strike_knee_clinch_body_v1.json` | **PASS** |
| `move.mocap.keyframes_proc_chibi_block_high` | A | 19 | `moves/move.mocap.keyframes_proc_chibi_block_high.json` | **PASS** |
| `move.mocap.keyframes_proc_chibi_block_mid` | A | 19 | `moves/move.mocap.keyframes_proc_chibi_block_mid.json` | **PASS** |
| `move.mocap.keyframes_proc_chibi_cover_tuck` | A | 19 | `moves/move.mocap.keyframes_proc_chibi_cover_tuck.json` | **PASS** |
| `move.mocap.keyframes_proc_chibi_headbutt` | A | 24 | `moves/move.mocap.keyframes_proc_chibi_headbutt.json` | **PASS** |
| `move.mocap.keyframes_proc_chibi_lunge_palm` | A | 23 | `moves/move.mocap.keyframes_proc_chibi_lunge_palm.json` | **PASS** |
| `move.mocap.keyframes_proc_chibi_parry_palm` | A | 19 | `moves/move.mocap.keyframes_proc_chibi_parry_palm.json` | **PASS** |
| `move.mocap.keyframes_proc_chibi_side_sweep` | A | 28 | `moves/move.mocap.keyframes_proc_chibi_side_sweep.json` | **PASS** |
| `move.mocap.keyframes_proc_chibi_tackle_push` | A | 30 | `moves/move.mocap.keyframes_proc_chibi_tackle_push.json` | **PASS** |
| `move.mocap.keyframes_proc_headbutt_forehead` | A | 34 | `moves/move.mocap.keyframes_proc_headbutt_forehead.json` | **PASS** |
| `move.mocap.keyframes_proc_low_sweep` | A | 54 | `moves/move.mocap.keyframes_proc_low_sweep.json` | **PASS** |
| `move.mocap.keyframes_proc_react_fall_back` | A | 53 | `moves/move.mocap.keyframes_proc_react_fall_back.json` | **PASS** |
| `move.mocap.keyframes_proc_react_fall_back_down` | A | 43 | `moves/move.mocap.keyframes_proc_react_fall_back_down.json` | **PASS** |
| `move.mocap.keyframes_proc_react_fall_swept_down` | A | 36 | `moves/move.mocap.keyframes_proc_react_fall_swept_down.json` | **PASS** |
| `move.mocap.keyframes_proc_react_stagger_back` | A | 26 | `moves/move.mocap.keyframes_proc_react_stagger_back.json` | **PASS** |
| `move.mocap.keyframes_proc_spin_tpose_fist` | A | 49 | `moves/move.mocap.keyframes_proc_spin_tpose_fist.json` | **PASS** |
| `move.mocap.keyframes_proc_tornado_kick` | A | 52 | `moves/move.mocap.keyframes_proc_tornado_kick.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0000_guard` | A | 12 | `moves/move.mocap.pexels_6296447_left_fighter_0000_guard.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0007_punch` | A | 14 | `moves/move.mocap.pexels_6296447_left_fighter_0007_punch.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0016_stance` | A | 30 | `moves/move.mocap.pexels_6296447_left_fighter_0016_stance.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0046_guard` | A | 140 | `moves/move.mocap.pexels_6296447_left_fighter_0046_guard.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0190_punch` | A | 31 | `moves/move.mocap.pexels_6296447_left_fighter_0190_punch.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0222_punch` | A | 25 | `moves/move.mocap.pexels_6296447_left_fighter_0222_punch.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0256_guard` | A | 66 | `moves/move.mocap.pexels_6296447_left_fighter_0256_guard.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0322_crouch` | A | 14 | `moves/move.mocap.pexels_6296447_left_fighter_0322_crouch.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0336_guard` | A | 12 | `moves/move.mocap.pexels_6296447_left_fighter_0336_guard.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0354_airborne` | A | 12 | `moves/move.mocap.pexels_6296447_left_fighter_0354_airborne.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0366_kick` | A | 14 | `moves/move.mocap.pexels_6296447_left_fighter_0366_kick.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0385_stance` | A | 10 | `moves/move.mocap.pexels_6296447_left_fighter_0385_stance.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0398_stance` | A | 52 | `moves/move.mocap.pexels_6296447_left_fighter_0398_stance.json` | **PASS** |
| `move.mocap.pexels_6296447_left_fighter_0450_crouch` | A | 18 | `moves/move.mocap.pexels_6296447_left_fighter_0450_crouch.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0000_stance` | A | 65 | `moves/move.mocap.pexels_6296447_right_fighter_0000_stance.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0066_stance` | A | 10 | `moves/move.mocap.pexels_6296447_right_fighter_0066_stance.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0085_guard` | A | 126 | `moves/move.mocap.pexels_6296447_right_fighter_0085_guard.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0222_guard` | A | 68 | `moves/move.mocap.pexels_6296447_right_fighter_0222_guard.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0305_stance` | A | 26 | `moves/move.mocap.pexels_6296447_right_fighter_0305_stance.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0336_stance` | A | 34 | `moves/move.mocap.pexels_6296447_right_fighter_0336_stance.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0377_punch` | A | 25 | `moves/move.mocap.pexels_6296447_right_fighter_0377_punch.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0388_punch` | A | 14 | `moves/move.mocap.pexels_6296447_right_fighter_0388_punch.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0416_stance` | A | 26 | `moves/move.mocap.pexels_6296447_right_fighter_0416_stance.json` | **PASS** |
| `move.mocap.pexels_6296447_right_fighter_0442_guard` | A | 26 | `moves/move.mocap.pexels_6296447_right_fighter_0442_guard.json` | **PASS** |
| `move.mocap.pexels_7777386_left_fighter_0038_punch` | A | 11 | `moves/move.mocap.pexels_7777386_left_fighter_0038_punch.json` | **PASS** |
| `move.mocap.pexels_7777386_left_fighter_0048_dash` | A | 14 | `moves/move.mocap.pexels_7777386_left_fighter_0048_dash.json` | **PASS** |
| `move.mocap.pexels_7777386_left_fighter_0063_guard` | A | 13 | `moves/move.mocap.pexels_7777386_left_fighter_0063_guard.json` | **PASS** |
| `move.mocap.pexels_7777386_left_fighter_0071_kick` | A | 24 | `moves/move.mocap.pexels_7777386_left_fighter_0071_kick.json` | **PASS** |
| `move.mocap.pexels_7777386_left_fighter_0075_knee_strike` | A | 22 | `moves/move.mocap.pexels_7777386_left_fighter_0075_knee_strike.json` | **PASS** |
| `move.mocap.pexels_7777386_left_fighter_0077_kick` | A | 14 | `moves/move.mocap.pexels_7777386_left_fighter_0077_kick.json` | **PASS** |
| `move.mocap.pexels_7777386_left_fighter_0081_high_kick` | A | 17 | `moves/move.mocap.pexels_7777386_left_fighter_0081_high_kick.json` | **PASS** |
| `move.mocap.pexels_7777386_left_fighter_0088_kick` | A | 20 | `moves/move.mocap.pexels_7777386_left_fighter_0088_kick.json` | **PASS** |
| `move.mocap.pexels_7777386_left_fighter_0111_crouch` | A | 100 | `moves/move.mocap.pexels_7777386_left_fighter_0111_crouch.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0031_punch` | A | 23 | `moves/move.mocap.pexels_7777386_right_fighter_0031_punch.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0044_uppercut` | A | 35 | `moves/move.mocap.pexels_7777386_right_fighter_0044_uppercut.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0060_punch` | A | 17 | `moves/move.mocap.pexels_7777386_right_fighter_0060_punch.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0073_uppercut` | A | 15 | `moves/move.mocap.pexels_7777386_right_fighter_0073_uppercut.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0078_kick` | A | 11 | `moves/move.mocap.pexels_7777386_right_fighter_0078_kick.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0079_uppercut` | A | 14 | `moves/move.mocap.pexels_7777386_right_fighter_0079_uppercut.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0083_kick` | A | 11 | `moves/move.mocap.pexels_7777386_right_fighter_0083_kick.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0087_high_kick` | A | 23 | `moves/move.mocap.pexels_7777386_right_fighter_0087_high_kick.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0098_punch` | A | 25 | `moves/move.mocap.pexels_7777386_right_fighter_0098_punch.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0107_punch` | A | 24 | `moves/move.mocap.pexels_7777386_right_fighter_0107_punch.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0128_punch` | A | 11 | `moves/move.mocap.pexels_7777386_right_fighter_0128_punch.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0129_uppercut` | A | 11 | `moves/move.mocap.pexels_7777386_right_fighter_0129_uppercut.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0134_uppercut` | A | 16 | `moves/move.mocap.pexels_7777386_right_fighter_0134_uppercut.json` | **PASS** |
| `move.mocap.pexels_7777386_right_fighter_0147_crouch` | A | 64 | `moves/move.mocap.pexels_7777386_right_fighter_0147_crouch.json` | **PASS** |
| `move.mocap.pexels_7777387_left_fighter_0049_punch` | A | 23 | `moves/move.mocap.pexels_7777387_left_fighter_0049_punch.json` | **PASS** |
| `move.mocap.pexels_7777387_left_fighter_0065_guard` | A | 26 | `moves/move.mocap.pexels_7777387_left_fighter_0065_guard.json` | **PASS** |
| `move.mocap.pexels_7777387_left_fighter_0086_kick` | A | 16 | `moves/move.mocap.pexels_7777387_left_fighter_0086_kick.json` | **PASS** |
| `move.mocap.pexels_7777387_left_fighter_0092_knee_strike` | A | 25 | `moves/move.mocap.pexels_7777387_left_fighter_0092_knee_strike.json` | **PASS** |
| `move.mocap.pexels_7777387_left_fighter_0097_kick` | A | 35 | `moves/move.mocap.pexels_7777387_left_fighter_0097_kick.json` | **PASS** |
| `move.mocap.pexels_7777387_left_fighter_0117_stance` | A | 14 | `moves/move.mocap.pexels_7777387_left_fighter_0117_stance.json` | **PASS** |
| `move.mocap.pexels_7777387_left_fighter_0131_crouch` | A | 18 | `moves/move.mocap.pexels_7777387_left_fighter_0131_crouch.json` | **PASS** |
| `move.mocap.pexels_7777387_left_fighter_0149_stance` | A | 121 | `moves/move.mocap.pexels_7777387_left_fighter_0149_stance.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0027_punch` | A | 31 | `moves/move.mocap.pexels_7777387_right_fighter_0027_punch.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0048_uppercut` | A | 22 | `moves/move.mocap.pexels_7777387_right_fighter_0048_uppercut.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0060_punch` | A | 25 | `moves/move.mocap.pexels_7777387_right_fighter_0060_punch.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0070_uppercut` | A | 14 | `moves/move.mocap.pexels_7777387_right_fighter_0070_uppercut.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0074_kick` | A | 13 | `moves/move.mocap.pexels_7777387_right_fighter_0074_kick.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0077_knee_strike` | A | 14 | `moves/move.mocap.pexels_7777387_right_fighter_0077_knee_strike.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0090_high_kick` | A | 12 | `moves/move.mocap.pexels_7777387_right_fighter_0090_high_kick.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0092_kick` | A | 21 | `moves/move.mocap.pexels_7777387_right_fighter_0092_kick.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0093_punch` | A | 11 | `moves/move.mocap.pexels_7777387_right_fighter_0093_punch.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0094_uppercut` | A | 14 | `moves/move.mocap.pexels_7777387_right_fighter_0094_uppercut.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0098_punch` | A | 16 | `moves/move.mocap.pexels_7777387_right_fighter_0098_punch.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0111_punch` | A | 22 | `moves/move.mocap.pexels_7777387_right_fighter_0111_punch.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0128_guard` | A | 25 | `moves/move.mocap.pexels_7777387_right_fighter_0128_guard.json` | **PASS** |
| `move.mocap.pexels_7777387_right_fighter_0160_crouch` | A | 110 | `moves/move.mocap.pexels_7777387_right_fighter_0160_crouch.json` | **PASS** |
| `move.mocap.pexels_7777758_left_fighter_0000_guard` | A | 84 | `moves/move.mocap.pexels_7777758_left_fighter_0000_guard.json` | **PASS** |
| `move.mocap.pexels_7777758_left_fighter_0079_kick` | A | 12 | `moves/move.mocap.pexels_7777758_left_fighter_0079_kick.json` | **PASS** |
| `move.mocap.pexels_7777758_left_fighter_0081_knee_strike` | A | 13 | `moves/move.mocap.pexels_7777758_left_fighter_0081_knee_strike.json` | **PASS** |
| `move.mocap.pexels_7777758_left_fighter_0084_kick` | A | 13 | `moves/move.mocap.pexels_7777758_left_fighter_0084_kick.json` | **PASS** |
| `move.mocap.pexels_7777758_left_fighter_0087_high_kick` | A | 17 | `moves/move.mocap.pexels_7777758_left_fighter_0087_high_kick.json` | **PASS** |
| `move.mocap.pexels_7777758_left_fighter_0111_guard` | A | 122 | `moves/move.mocap.pexels_7777758_left_fighter_0111_guard.json` | **PASS** |
| `move.mocap.pexels_7777758_right_fighter_0108_high_kick` | A | 11 | `moves/move.mocap.pexels_7777758_right_fighter_0108_high_kick.json` | **PASS** |
| `move.mocap.pexels_7777758_right_fighter_0109_punch` | A | 14 | `moves/move.mocap.pexels_7777758_right_fighter_0109_punch.json` | **PASS** |
| `move.mocap.pexels_7777758_right_fighter_0128_punch` | A | 20 | `moves/move.mocap.pexels_7777758_right_fighter_0128_punch.json` | **PASS** |
| `move.mocap.pexels_7777758_right_fighter_0159_crouch` | A | 64 | `moves/move.mocap.pexels_7777758_right_fighter_0159_crouch.json` | **PASS** |
| `move.mocap.pexels_7780185_left_fighter_0037_airborne` | A | 10 | `moves/move.mocap.pexels_7780185_left_fighter_0037_airborne.json` | **PASS** |
| `move.mocap.pexels_7780185_left_fighter_0042_punch` | A | 15 | `moves/move.mocap.pexels_7780185_left_fighter_0042_punch.json` | **PASS** |
| `move.mocap.pexels_7780185_left_fighter_0050_dash` | A | 17 | `moves/move.mocap.pexels_7780185_left_fighter_0050_dash.json` | **PASS** |
| `move.mocap.pexels_7780185_left_fighter_0057_punch` | A | 13 | `moves/move.mocap.pexels_7780185_left_fighter_0057_punch.json` | **PASS** |
| `move.mocap.pexels_7780185_left_fighter_0076_punch` | A | 16 | `moves/move.mocap.pexels_7780185_left_fighter_0076_punch.json` | **PASS** |
| `move.mocap.pexels_7780185_left_fighter_0095_stance` | A | 52 | `moves/move.mocap.pexels_7780185_left_fighter_0095_stance.json` | **PASS** |
| `move.mocap.pexels_7780185_left_fighter_0147_guard` | A | 144 | `moves/move.mocap.pexels_7780185_left_fighter_0147_guard.json` | **PASS** |
| `move.mocap.pexels_7780185_right_fighter_0013_punch` | A | 15 | `moves/move.mocap.pexels_7780185_right_fighter_0013_punch.json` | **PASS** |
| `move.mocap.pexels_7780185_right_fighter_0018_uppercut` | A | 28 | `moves/move.mocap.pexels_7780185_right_fighter_0018_uppercut.json` | **PASS** |
| `move.mocap.pexels_7780185_right_fighter_0036_punch` | A | 26 | `moves/move.mocap.pexels_7780185_right_fighter_0036_punch.json` | **PASS** |
| `move.mocap.pexels_7780185_right_fighter_0056_punch` | A | 36 | `moves/move.mocap.pexels_7780185_right_fighter_0056_punch.json` | **PASS** |
| `move.mocap.pexels_7780185_right_fighter_0091_stance` | A | 15 | `moves/move.mocap.pexels_7780185_right_fighter_0091_stance.json` | **PASS** |
| `move.mocap.pexels_7780185_right_fighter_0101_punch` | A | 22 | `moves/move.mocap.pexels_7780185_right_fighter_0101_punch.json` | **PASS** |
| `move.mocap.pexels_7780185_right_fighter_0118_stance` | A | 14 | `moves/move.mocap.pexels_7780185_right_fighter_0118_stance.json` | **PASS** |
| `move.mocap.pexels_7780185_right_fighter_0195_punch` | A | 14 | `moves/move.mocap.pexels_7780185_right_fighter_0195_punch.json` | **PASS** |
| `move.mocap.pexels_7780185_right_fighter_0204_stance` | A | 87 | `moves/move.mocap.pexels_7780185_right_fighter_0204_stance.json` | **PASS** |
| `move.mocap.pexels_7780192_left_fighter_0039_punch` | A | 17 | `moves/move.mocap.pexels_7780192_left_fighter_0039_punch.json` | **PASS** |
| `move.mocap.pexels_7780192_left_fighter_0069_guard` | A | 10 | `moves/move.mocap.pexels_7780192_left_fighter_0069_guard.json` | **PASS** |
| `move.mocap.pexels_7780192_left_fighter_0074_punch` | A | 16 | `moves/move.mocap.pexels_7780192_left_fighter_0074_punch.json` | **PASS** |
| `move.mocap.pexels_7780192_left_fighter_0100_stance` | A | 35 | `moves/move.mocap.pexels_7780192_left_fighter_0100_stance.json` | **PASS** |
| `move.mocap.pexels_7780192_left_fighter_0135_guard` | A | 26 | `moves/move.mocap.pexels_7780192_left_fighter_0135_guard.json` | **PASS** |
| `move.mocap.pexels_7780192_left_fighter_0161_stance` | A | 10 | `moves/move.mocap.pexels_7780192_left_fighter_0161_stance.json` | **PASS** |
| `move.mocap.pexels_7780192_left_fighter_0171_guard` | A | 44 | `moves/move.mocap.pexels_7780192_left_fighter_0171_guard.json` | **PASS** |
| `move.mocap.pexels_7780192_left_fighter_0220_guard` | A | 128 | `moves/move.mocap.pexels_7780192_left_fighter_0220_guard.json` | **PASS** |
| `move.mocap.pexels_7780192_right_fighter_0016_punch` | A | 11 | `moves/move.mocap.pexels_7780192_right_fighter_0016_punch.json` | **PASS** |
| `move.mocap.pexels_7780192_right_fighter_0021_punch` | A | 27 | `moves/move.mocap.pexels_7780192_right_fighter_0021_punch.json` | **PASS** |
| `move.mocap.pexels_7780192_right_fighter_0043_stance` | A | 13 | `moves/move.mocap.pexels_7780192_right_fighter_0043_stance.json` | **PASS** |
| `move.mocap.pexels_7780192_right_fighter_0051_punch` | A | 26 | `moves/move.mocap.pexels_7780192_right_fighter_0051_punch.json` | **PASS** |
| `move.mocap.pexels_7780192_right_fighter_0076_stance` | A | 13 | `moves/move.mocap.pexels_7780192_right_fighter_0076_stance.json` | **PASS** |
| `move.mocap.pexels_7780192_right_fighter_0097_punch` | A | 12 | `moves/move.mocap.pexels_7780192_right_fighter_0097_punch.json` | **PASS** |
| `move.mocap.pexels_7780192_right_fighter_0103_punch` | A | 16 | `moves/move.mocap.pexels_7780192_right_fighter_0103_punch.json` | **PASS** |
| `move.mocap.pexels_7780192_right_fighter_0114_stance` | A | 56 | `moves/move.mocap.pexels_7780192_right_fighter_0114_stance.json` | **PASS** |
| `move.mocap.pexels_7780192_right_fighter_0180_stance` | A | 144 | `moves/move.mocap.pexels_7780192_right_fighter_0180_stance.json` | **PASS** |
| `move.proc.chibi_block_high_v1` | A | 26 | `moves/move.proc.chibi_block_high_v1.json` | **PASS** |
| `move.proc.chibi_block_mid_v1` | A | 26 | `moves/move.proc.chibi_block_mid_v1.json` | **PASS** |
| `move.proc.chibi_cover_tuck_v1` | A | 26 | `moves/move.proc.chibi_cover_tuck_v1.json` | **PASS** |
| `move.proc.chibi_headbutt_v1` | A | 31 | `moves/move.proc.chibi_headbutt_v1.json` | **PASS** |
| `move.proc.chibi_lunge_palm_v1` | A | 32 | `moves/move.proc.chibi_lunge_palm_v1.json` | **PASS** |
| `move.proc.chibi_parry_palm_v1` | A | 26 | `moves/move.proc.chibi_parry_palm_v1.json` | **PASS** |
| `move.proc.chibi_side_sweep_v1` | A | 38 | `moves/move.proc.chibi_side_sweep_v1.json` | **PASS** |
| `move.proc.chibi_tackle_push_v1` | A | 41 | `moves/move.proc.chibi_tackle_push_v1.json` | **PASS** |
| `move.proc.headbutt_forehead_v1` | A | 34 | `moves/move.proc.headbutt_forehead_v1.json` | **PASS** |
| `move.proc.low_sweep_v1` | A | 54 | `moves/move.proc.low_sweep_v1.json` | **PASS** |
| `move.proc.react_fall_back_down_v1` | A | 43 | `moves/move.proc.react_fall_back_down_v1.json` | **PASS** |
| `move.proc.react_fall_back_v1` | A | 66 | `moves/move.proc.react_fall_back_v1.json` | **PASS** |
| `move.proc.react_fall_swept_down_v1` | A | 42 | `moves/move.proc.react_fall_swept_down_v1.json` | **PASS** |
| `move.proc.react_stagger_back_v1` | A | 26 | `moves/move.proc.react_stagger_back_v1.json` | **PASS** |
| `move.proc.spin_tpose_fist_v1` | A | 49 | `moves/move.proc.spin_tpose_fist_v1.json` | **PASS** |
| `move.proc.tornado_kick_v1` | A | 52 | `moves/move.proc.tornado_kick_v1.json` | **PASS** |
| `move.reg.air_dash_v1` | B | 24 | `moves/move.reg.air_dash_v1.json` | **PASS** |
| `move.reg.air_flight_v1` | B | 24 | `moves/move.reg.air_flight_v1.json` | **PASS** |
| `move.reg.air_knock_down_v1` | B | 24 | `moves/move.reg.air_knock_down_v1.json` | **PASS** |
| `move.reg.air_knock_up_v1` | B | 24 | `moves/move.reg.air_knock_up_v1.json` | **PASS** |
| `move.reg.air_land_recover_v1` | B | 24 | `moves/move.reg.air_land_recover_v1.json` | **PASS** |
| `move.reg.air_pose_v1` | B | 24 | `moves/move.reg.air_pose_v1.json` | **PASS** |
| `move.reg.cast_palm_extend_v1` | B | 24 | `moves/move.reg.cast_palm_extend_v1.json` | **PASS** |
| `move.reg.combo_flurry_v1` | B | 24 | `moves/move.reg.combo_flurry_v1.json` | **PASS** |
| `move.reg.combo_jab_alternating_5_v1` | B | 24 | `moves/move.reg.combo_jab_alternating_5_v1.json` | **PASS** |
| `move.reg.dodge_lean_back` | B | 24 | `moves/move.reg.dodge_lean_back.json` | **PASS** |
| `move.reg.dodge_sway_slip_vs_jab_v1` | B | 24 | `moves/move.reg.dodge_sway_slip_vs_jab_v1.json` | **PASS** |
| `move.reg.environment_rock_fracture_v1` | B | 24 | `moves/move.reg.environment_rock_fracture_v1.json` | **PASS** |
| `move.reg.face_reaction_straight` | B | 24 | `moves/move.reg.face_reaction_straight.json` | **PASS** |
| `move.reg.footwork_circle_v2` | B | 24 | `moves/move.reg.footwork_circle_v2.json` | **PASS** |
| `move.reg.footwork_shuffle_v2` | B | 24 | `moves/move.reg.footwork_shuffle_v2.json` | **PASS** |
| `move.reg.footwork_sidestep_v2` | B | 24 | `moves/move.reg.footwork_sidestep_v2.json` | **PASS** |
| `move.reg.footwork_step_back_v2` | B | 24 | `moves/move.reg.footwork_step_back_v2.json` | **PASS** |
| `move.reg.getup_kipup_v1` | B | 24 | `moves/move.reg.getup_kipup_v1.json` | **PASS** |
| `move.reg.guard_block_v1` | B | 24 | `moves/move.reg.guard_block_v1.json` | **PASS** |
| `move.reg.head_bob` | B | 24 | `moves/move.reg.head_bob.json` | **PASS** |
| `move.reg.head_slip_L` | B | 24 | `moves/move.reg.head_slip_L.json` | **PASS** |
| `move.reg.head_slip_R` | B | 24 | `moves/move.reg.head_slip_R.json` | **PASS** |
| `move.reg.head_weave` | B | 24 | `moves/move.reg.head_weave.json` | **PASS** |
| `move.reg.kick_front_push_v1` | B | 24 | `moves/move.reg.kick_front_push_v1.json` | **PASS** |
| `move.reg.kick_jump_front_v1` | B | 24 | `moves/move.reg.kick_jump_front_v1.json` | **PASS** |
| `move.reg.locomotion_dash_v5` | B | 24 | `moves/move.reg.locomotion_dash_v5.json` | **PASS** |
| `move.reg.locomotion_run_back_v1` | B | 24 | `moves/move.reg.locomotion_run_back_v1.json` | **PASS** |
| `move.reg.locomotion_run_pixar_v3` | B | 24 | `moves/move.reg.locomotion_run_pixar_v3.json` | **PASS** |
| `move.reg.locomotion_step_v1` | B | 24 | `moves/move.reg.locomotion_step_v1.json` | **PASS** |
| `move.reg.locomotion_walk_v1` | B | 24 | `moves/move.reg.locomotion_walk_v1.json` | **PASS** |
| `move.reg.move_slide_back_v1` | B | 24 | `moves/move.reg.move_slide_back_v1.json` | **PASS** |
| `move.reg.move_vanish_v1` | B | 24 | `moves/move.reg.move_vanish_v1.json` | **PASS** |
| `move.reg.pair_clash_fist_v1` | B | 24 | `moves/move.reg.pair_clash_fist_v1.json` | **PASS** |
| `move.reg.pair_double_punch_cross_counter_v1` | B | 24 | `moves/move.reg.pair_double_punch_cross_counter_v1.json` | **PASS** |
| `move.reg.pose_hold_last` | B | 24 | `moves/move.reg.pose_hold_last.json` | **PASS** |
| `move.reg.posture_crouch_v2` | B | 24 | `moves/move.reg.posture_crouch_v2.json` | **PASS** |
| `move.reg.posture_crouch_v3` | B | 24 | `moves/move.reg.posture_crouch_v3.json` | **PASS** |
| `move.reg.posture_downed_supine_v1` | B | 24 | `moves/move.reg.posture_downed_supine_v1.json` | **PASS** |
| `move.reg.posture_guard_v1` | B | 24 | `moves/move.reg.posture_guard_v1.json` | **PASS** |
| `move.reg.posture_kneel_v2` | B | 24 | `moves/move.reg.posture_kneel_v2.json` | **PASS** |
| `move.reg.posture_kneel_v3` | B | 24 | `moves/move.reg.posture_kneel_v3.json` | **PASS** |
| `move.reg.posture_kneel_v4` | B | 24 | `moves/move.reg.posture_kneel_v4.json` | **PASS** |
| `move.reg.punch_lead_hook_v1` | B | 24 | `moves/move.reg.punch_lead_hook_v1.json` | **PASS** |
| `move.reg.punch_lunge_straight_v1` | B | 24 | `moves/move.reg.punch_lunge_straight_v1.json` | **PASS** |
| `move.reg.punch_rear_straight_jab_v1` | B | 24 | `moves/move.reg.punch_rear_straight_jab_v1.json` | **PASS** |
| `move.reg.punch_rear_uppercut_v1` | B | 24 | `moves/move.reg.punch_rear_uppercut_v1.json` | **PASS** |
| `move.reg.react_driven_back_v1` | B | 24 | `moves/move.reg.react_driven_back_v1.json` | **PASS** |
| `move.reg.react_knock_down_v1` | B | 24 | `moves/move.reg.react_knock_down_v1.json` | **PASS** |
| `move.reg.react_launch_v1` | B | 24 | `moves/move.reg.react_launch_v1.json` | **PASS** |
| `move.reg.react_pop_v1` | B | 24 | `moves/move.reg.react_pop_v1.json` | **PASS** |
| `move.reg.react_roll_with_punch` | B | 24 | `moves/move.reg.react_roll_with_punch.json` | **PASS** |
| `move.reg.react_stagger_recover_v1` | B | 24 | `moves/move.reg.react_stagger_recover_v1.json` | **PASS** |
| `move.reg.slap_backhand_v1` | B | 24 | `moves/move.reg.slap_backhand_v1.json` | **PASS** |
| `move.reg.slap_forward_v1` | B | 24 | `moves/move.reg.slap_forward_v1.json` | **PASS** |
| `move.reg.strike_feint_v1` | B | 24 | `moves/move.reg.strike_feint_v1.json` | **PASS** |
| `move.strike.lead_jab_layer_v1` | A | 23 | `moves/move.strike.lead_jab_layer_v1.json` | **PASS** |
| `move.strike.rear_cross_layer_v1` | A | 28 | `moves/move.strike.rear_cross_layer_v1.json` | **PASS** |
| `move.template.cross_single` | B | 36 | `moves/move.template.cross_single.json` | **PASS** |
| `move.template.high_five` | B | 36 | `moves/move.template.high_five.json` | **PASS** |
| `move.template.hug_over_under` | B | 36 | `moves/move.template.hug_over_under.json` | **PASS** |
| `move.template.pat_shoulder` | B | 36 | `moves/move.template.pat_shoulder.json` | **PASS** |
| `move.template.walk_side_by_side` | B | 36 | `moves/move.template.walk_side_by_side.json` | **PASS** |

## Capture follow-up

- Library moves now: **229** (Class A 164, Class B 65).
- Schema validation: **229 PASS / 0 FAIL**.
- Chaining: **43175 compatible / 52212 checked**.
- Added this step: move.capture.react_knockdown_airborne_back_v1 (retry take 3).
- Not added: punch.lead_hook_v1 (retry elbow angles at contact 171.5, 177.1, 178.6 deg, outside 70-110), guard.block_low_v1 (retry takes are not a low body block).
- Chain checks: {"entry_then_break": true, "break_then_jab": true, "jab_then_high_block": true, "knockdown_getup_jab": true, "airborne_knockdown_then_supine_getup": true, "airborne_knockdown_then_getup_then_jab": true}
