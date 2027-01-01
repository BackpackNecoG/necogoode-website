# Move Library v1.2 — Full Catalogue Conversion, Scene Authoring Schema & Limb-Aware Chaining

- **Updated (UTC):** `2027-01-01T21:33:01Z`
- **Converter Tool:** `grok/process/move_library_v1/tools/convert_l4_to_move_clip.py` (23 L4 bones -> UE 5.8 Mannequin names, height-H normalized, 4-decimal normalized quat_xyzw). Each clip records a neutral `source` {dataset, path} for reconversion.
- **Failures Log:** `grok/process/move_library_v1/excluded_mocap.json` (only genuine conversion/validation failures; currently 0).

## 1. Library Totals

| Category | Count | Details |
|---|---:|---|
| **Total moves in library** | **1370** | 1370 PASS / 0 FAIL (jsonschema Draft 2020-12) |
| Class A (dense per-frame) | 1305 | |
| Class B (partial / parametric / templates) | 65 | No dense limb data; limb states unavailable, chaining falls back to the base rule |
| Earlier library + captured moves | 229 | Includes the round-trip captures added on main (get-ups, slips/sway, clinch entry, clinch break, high block, airborne knockdown) |
| Converted from catalogue usable batch | 749 | anime 18, kimodo 611, momask 50, yt 70 |
| Converted from catalogue-rejected | 392 | All 392 passed validation; each carries `quality: "catalogue_rejected"` plus the catalogue reason: no_clear_impact 74, no_l4_on_base_humanoid 9, pose_pop_one_frame_glitch 28, too_short 103, trunk_teleport 56, type_not_used 122 |

By dataset: anime 37, block_registry 55, choreographer 8, grok_library_proposals 5, grok_roundtrip_test1 1, interaction_templates 5, keyframes 16, kimodo 794, momask 60, pexels 214, procedural_moves 16, strike_layers 2, studio 9, yt 148.

Storage: newly converted clips are stored as `.json.gz` (gzip minified JSON); earlier clips and captures stay plain `.json`.

## 2. Scene-Authoring Schema (move_clip_v1.1)

Every clip is `move_clip_v1.1`; v1.0 clips remain valid.

- `entry_state` / `exit_state`: posture, stance, guard, facing, range, lead foot, root velocity, plus `limb_state`: for each hand, elbow, foot and knee, position relative to the pelvis in H and velocity, plus `weight_side`. Computed for 1305 clips; unavailable for 65 Class B clips.
- `scene_role`: beat / filler / transition / reaction. Counts: beat 790, filler 319, reaction 106, transition 155.
- `intent`: action, target (head/body/legs/none), strike_type, direction, side, keywords.
- `contact`: contact frame + effector + target region.
- `phases`: windup, travel, contact (frame + effector + target region), follow_through, recovery, with frame ranges.
- `cancel_windows`: frames during recovery where the next move may begin early.
- `interaction_events`: paired attacker/defender records on 441 clips. The defender reaction is chosen by target region and force class (`scene_authoring/reaction_table.json`) and starts on the contact frame, so both characters change on the same frame.
- Scene objects: `filler_pool_v0.1`, `named_sequence_v0.1`, `scene_script_v0.1`, `scene_resolution_v0.1`.

## 3. How Moves Tie Together

1. Each move records entry and exit state, including limb positions. Two moves chain when the first exit matches the second entry under the base rule (posture, stance, pelvis height, facing, distance) and the next move's starting limb positions are reachable.
2. A script names key beats; the planner maps each beat's intent to a move and aligns the contact frame.
3. Gaps are filled from the filler pool, and saved combos (`named_sequence`) can be called by name.

## 4. Chaining Matrix (full library, 1370 moves)

| Check | Ordered pairs | Compatible |
|---|---:|---:|
| Base rule (posture/stance/pelvis/yaw/distance) | 1,875,530 | 1,613,956 |
| Limb-aware, mean limb gap <= 0.15 H | 1,875,530 | 541,625 |
| Limb-aware, mean limb gap <= 0.25 H | 1,875,530 | 1,274,268 |

At 0.25 H, base-compatible pairs rejected by the limb check: 339,688. Pairs without limb data keep the base decision: 154,204.

Limb-aware compatible pairs by threshold: 0.08 H -> 226,331, 0.1 H -> 279,857, 0.12 H -> 360,034, 0.15 H -> 541,625, 0.2 H -> 956,916, 0.25 H -> 1,274,268, 0.3 H -> 1,455,361.

The scene planner currently uses 0.25 H.

## 5. Worked Example Scene

Script: "Dark and Shadow face off in guard. They trade punches. Shadow lands a cross to the face. Dark staggers. Both reset to guard." (`scene_authoring/scene_script_example_trade_punches.json`)

**Dark**

| Frames | Role | Beat | Move | Contact (global frame) |
|---|---|---|---|---|
| 0-9 | filler | b0 | `move.mocap.anime_ref_krillin_vs_beerus_fighter_a_0157_stance` |  |
| 6-17 | filler | b1 | `move.mocap.pexels_6296447_left_fighter_0000_guard` |  |
| 15-37 | beat | b1 | `move.choreo.jab_manny_v2` | 25 |
| 35-46 | filler | b1 | `move.mocap.pexels_6296447_left_fighter_0000_guard` |  |
| 44-73 | filler | b1 | `move.mocap.pexels_6296447_left_fighter_0016_stance` |  |
| 70-79 | filler | b2 | `move.mocap.anime_ref_krillin_vs_beerus_fighter_a_0157_stance` |  |
| 75-100 | reaction | b3 | `move.mocap.keyframes_proc_react_stagger_back` |  |
| 98-127 | filler | b4 | `move.mocap.pexels_6296447_left_fighter_0016_stance` |  |

**Shadow**

| Frames | Role | Beat | Move | Contact (global frame) |
|---|---|---|---|---|
| 0-9 | filler | b0 | `move.mocap.anime_ref_krillin_vs_beerus_fighter_a_0157_stance` |  |
| 6-35 | filler | b1 | `move.mocap.pexels_6296447_left_fighter_0016_stance` |  |
| 32-43 | filler | b1 | `move.mocap.anime_ref_krillin_vs_beerus_fighter_b_0343_stance` |  |
| 41-50 | filler | b1 | `move.mocap.anime_ref_krillin_vs_beerus_fighter_a_0157_stance` |  |
| 46-59 | beat | b1 | `move.mocap.anime_ref_krillin_vs_beerus_fighter_a_0118_punch` | 50 |
| 55-66 | filler | b2 | `move.mocap.anime_ref_krillin_vs_beerus_fighter_b_0343_stance` |  |
| 64-91 | beat | b2 | `move.strike.rear_cross_layer_v1` | 75 |
| 89-100 | filler | b3 | `move.mocap.pexels_6296447_left_fighter_0000_guard` |  |
| 97-108 | filler | b4 | `move.mocap.anime_ref_krillin_vs_beerus_fighter_b_0343_stance` |  |

Shadow's cross contacts on global frame 75, and Dark's stagger starts on frame 75. All 15 links pass the base rule and the limb-aware rule at 0.25 H. At 0.15 H, 9 of 15 links have a mean limb gap above the threshold. Resolution: `scene_authoring/scene_resolution_example_trade_punches.json`.

## 6. Hook and Low Body Block Check

- Bent-arm lead hook (lead elbow 70-110 degrees at contact, horizontal arc at head height): best candidate `move.mocap.pexels_7777386_right_fighter_0073_uppercut` (quality ok). Lead left elbow is 84.3 degrees at contact frame 11; during the swing the left hand travels outward across the body at head height (about 0.17 H above the shoulder) with little vertical change. It is labelled uppercut and its contact effector is recorded as l_elbow. The three named hook clips (`move.choreo.hook_manny_v2`, `move.choreo.hook_quinn_v2`, `move.choreo.hook_shadow_v1.7e`) have lead elbow angles of 115.2, 134.4 and 129.7 degrees at contact, outside 70-110. `move.reg.punch_lead_hook_v1` is a parametric placeholder with no bone data.
- Low body block (forearm dropped to the ribs): best candidate `move.mocap.momask_block_low_s2` (quality ok). From about frame 33 to 39 both forearm midpoints sit about 0.12-0.14 H above the pelvis, roughly halfway from pelvis to shoulder (shoulder about 0.25 H above pelvis). Alternates: `move.mocap.momask_block_low_s1` and `move.mocap.momask_block_low_s3`.
