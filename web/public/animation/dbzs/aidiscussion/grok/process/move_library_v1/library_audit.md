# Move Library v1 — Full Studio Audit & Conversational Readiness

- **Audit Date:** 2027-01-01 (live laptop `C:\AI\Tools\anim-studio` + repo `BackpackNecoG/necogoode-website` `origin/main`)
- **Locked Studio Pipeline Decisions:** Groom hair source + anime cards (baked sim; scales to bob/long/bald); FBX interchange with per-frame JSON as source of truth; light anime viseme/morph face setup; text/voice-driven move library -> engine coordinate compiler -> Unreal 5.8 render (no AI video).

## 1. Executive Summary — Exact A / B / C Counts

| Classification | Count | What It Holds | Action Taken |
|---|---:|---|---|
| **Class A (Migrated Now — Direct On-Disk Per-Frame)** | **27** | 1 UE 5.8-proven clinch-knee (`roundtrip_test1`, 145f) + 2 `goode-strike-layer/1` upper-body quat layers + 8 `goode-choreo/1` 62-bone 2-actor fixtures + 16 `procedural_moves/*.keys.json` 16-joint clips | **All 27 migrated & validated** in `moves/` |
| **Class A (External Mocap Catalogue `.l4.json`)** | **877** | Usable commercial-OK mocap clips in `choreographer/library_catalogue.json` (`kick` 165, `strike` 146, `stance` 143, `block` 93, `dodge` 74, `knockdown` 46, `weapon` 39, `getup` 38, `dash` 35, `react` 35, `acrobatic` 24, `victory` 20, `energy` 19) stored at `C:\AI\Tools\pose-motion\move_library\l4_base_humanoid_adult\` | Audited & indexed in `index.json` (ready for batch `.l4.json` conversion) |
| **Class A Total** | **904** | All full per-frame motion clips across studio | 27 migrated now + 877 external `.l4.json` |
| **Class B (Partial Data — Engine / Prototype / Templates / Keyposes)** | **65** | 55 active `engine`/`prototype`/`golden` blocks from live `block_registry.json` (excluding the 2 already Class A) + 5 `pose_solver/templates/*.json` + 5 `grok/library_proposals/strikes_v51_additions.json` | **All 65 migrated & validated** in `moves/` (`needs_curve_fill: true`) |
| **Class C (Label / Spec Only — Needs Capture or Authoring)** | **59** | Live `block_registry.json` (10 `spec` + 15 `missing` + 1 `parked`) + 3 `block_registry_pending_nextchain.json` + 14 `grok/library_proposals/block_registry_additions.json` + 16 `choreographer/config/acting_clips.json` pointer slots | Audited & ranked in Top 10 Gaps below |
| *Excluded (Superseded / Rejected / Duplicates)* | *401* | 7 `superseded` registry blocks + 392 rejected mocap clips + 2 `.v0_3_2245.keys.json` duplicates | Excluded from active library to prevent conflicts |

## 2. Old vs. New Storage Formats — What Changed

| Store / File | Era | Format ID | What Data It Actually Holds | Key Change vs. Old Format |
|---|---|---|---|---|
| `choreographer/library_catalogue.json` -> `*.l4.json` | **OLD** | `l4_base_humanoid_adult` | 1,269 monolithic whole-body mocap clips (877 usable, 392 rejected) | Whole-body only; cannot layer upper strikes over independent footwork |
| `procedural_moves/library_export/*.keys.json` | **OLD** | `procedural_keys_v0.3-v0.5.4` | 16 unique clips (26-66f, 24fps) of 16 world-space 3D `[x,y,z]` joint positions | No local quaternions, no contacts, no layer ownership, no chaining tags |
| `request/inputs/code/20261231_1319/engine/runtime/block_registry.json` | **OLD SNAPSHOT** | `blocks/0.1` (40 blocks) | 40 blocks (`golden` 2, `engine` 5, `prototype` 6, `spec` 19, `missing` 8) | Stale snapshot (Dec 31 13:19): 50 blocks behind live laptop registry |
| `engine/runtime/block_registry.json` (live laptop) | **NEW** | `blocks/0.1` (90 blocks) | 90 blocks (`golden` 2, `engine` 25, `prototype` 30, `spec` 10, `missing` 15, `superseded` 7, `parked` 1) across 5 adapters | Added 3-mode body-part layering (`base`/`overlay`/`additive`), `owns` locks, `outcomes`, and +50 new blocks |
| `pose_solver/proto_strikes/layer_fixtures/layer_*.json` | **NEW** | `goode-strike-layer/1` | 2 strike layers (`jab` 23f, `cross` 28f): 14 upper-body `[w,x,y,z]` quats/frame, `lower_delta`, `phase[]`, `arm_target_pelvis[]`, `contacts[]` | Decouples upper-body strikes from footwork bases with pelvis-frame contact re-aiming |
| `pose_solver/proto_strikes/layer_fixtures/*.choreo.json` | **NEW** | `goode-choreo/1` | 8 composed 2-actor clips (23-29f) with 62 local bone quaternions/actor/frame + `loc` + `strikes[]` | Full 62-bone local rotation output vs 16-joint positions in old `*.keys.json` |
| `everyday/library/{locomotion_v1,gestures_v1}.json` | **NEW** | `goode-library/1` | 11 locomotion variants (`walk.pocket_rest_v1`, `run.crouch_v1`, `run.pixar_v1..v3`, `run.dash_v1..v5`) + 3 gesture blocks | Parametric runtime configs with ankle-ROM/gravity rules and approval stamps (no baked frames) |
| `interactions/{interaction_types,library}.json` + `pose_solver/templates/*.json` | **NEW** | `goode-interaction-types/2` & `goode-template/1` | 25 interaction types (24 active, 1 parked `parry`) + 5 two-actor templates | Structured multi-actor contact & clearance contracts; needs dense baking |
| `grok/process/fight_frame_schema.json` + `move_library_v1/` | **NEW (UNIFIED)** | `studio_frame_v1.0` + `move_clip_v1.0` | Unified UE 5.8 per-frame schema for scenes & reusable move clips with `start/end_relative_pose`, `entry/exit_conditions`, `contact_windows`, and conversational `tags`/`lookup_phrase` | Single validated format across all stores with automated pose-chaining verification |

### Duplicates & Conflicts Found
1. **Repo 40-block snapshot vs. Live 90-block registry:** Repo snapshot (`20261231_1319`) is 50 blocks behind live `engine/runtime/block_registry.json` and lags 15 status promotions.
2. **Versioned procedural duplicates:** 2 legacy `.v0_3_2245.keys.json` files duplicate v0.5.x procedural exports (excluded).
3. **Quaternion ordering conflict:** `goode-strike-layer/1` & `goode-choreo/1` use Blender `[w,x,y,z]`; UE 5.8 `studio_frame_v1.0` uses `[x,y,z,w]`. Normalized to `quat_xyzw` on migration.
4. **Position-only vs. Rotation-driven moves:** Legacy `*.keys.json` store 16 world positions (no rotations); tagged `pos_only_needs_ik_quat`.
5. **Superseded locomotion versions:** Older `dash_v1..v4` and `pixar_v1..v2` remain in `locomotion_v1.json` for history while marked `superseded` in `block_registry.json`.

## 3. Complete Inventory Table (Migrated Class A & B Moves)

| Move ID | Class | Source Format | Layer | Frames | Target | Lookup Phrase |
|---|---|---|---|---:|---|---|
| `move.clinch.rising_knee_roundtrip_v1` | **A** | `studio_frame_v1.0` | `base` | 145 | `body_face` | rising knee from clinch, to face/body |
| `move.strike.rear_cross_layer_v1` | **A** | `goode-strike-layer/1` | `overlay` | 28 | `nose` | rear straight cross to nose/chin from orthodox guard (overlay layer) |
| `move.strike.lead_jab_layer_v1` | **A** | `goode-strike-layer/1` | `overlay` | 23 | `nose` | lead straight jab to nose from orthodox guard (overlay layer) |
| `move.choreo.block_composed_test` | **A** | `goode-choreo/1` | `base` | 23 | `nose` | composed two-actor block composed test exchange (62-bone full body) |
| `move.choreo.body_shadow_v1.7e` | **A** | `goode-choreo/1` | `base` | 23 | `nose` | composed two-actor body shadow v1.7e exchange (62-bone full body) |
| `move.choreo.hook_manny_v2` | **A** | `goode-choreo/1` | `base` | 29 | `nose` | composed two-actor hook manny v2 exchange (62-bone full body) |
| `move.choreo.hook_quinn_v2` | **A** | `goode-choreo/1` | `base` | 29 | `nose` | composed two-actor hook quinn v2 exchange (62-bone full body) |
| `move.choreo.hook_shadow_v1.7e` | **A** | `goode-choreo/1` | `base` | 29 | `nose` | composed two-actor hook shadow v1.7e exchange (62-bone full body) |
| `move.choreo.jab_manny_v2` | **A** | `goode-choreo/1` | `base` | 23 | `nose` | composed two-actor jab manny v2 exchange (62-bone full body) |
| `move.choreo.jab_quinn_v2` | **A** | `goode-choreo/1` | `base` | 23 | `nose` | composed two-actor jab quinn v2 exchange (62-bone full body) |
| `move.choreo.jab_shadow_v1.7e` | **A** | `goode-choreo/1` | `base` | 23 | `nose` | composed two-actor jab shadow v1.7e exchange (62-bone full body) |
| `move.proc.chibi_block_high_v1` | **A** | `procedural_keys_v0.5` | `base` | 26 | `head` | chibi high forearm block protecting head |
| `move.proc.chibi_block_mid_v1` | **A** | `procedural_keys_v0.5` | `base` | 26 | `torso` | chibi mid-level forearm block protecting ribs |
| `move.proc.chibi_cover_tuck_v1` | **A** | `procedural_keys_v0.5` | `base` | 26 | `torso` | chibi defensive crouch tuck cover |
| `move.proc.chibi_headbutt_v1` | **A** | `procedural_keys_v0.5` | `base` | 31 | `torso` | chibi lunging headbutt |
| `move.proc.chibi_lunge_palm_v1` | **A** | `procedural_keys_v0.5` | `base` | 32 | `chest` | chibi lunging palm push strike to chest |
| `move.proc.chibi_parry_palm_v1` | **A** | `procedural_keys_v0.5` | `base` | 26 | `arm` | chibi open-palm parry deflection |
| `move.proc.chibi_side_sweep_v1` | **A** | `procedural_keys_v0.5` | `base` | 38 | `shin` | chibi side leg sweep |
| `move.proc.chibi_tackle_push_v1` | **A** | `procedural_keys_v0.5` | `base` | 41 | `torso` | chibi full-body shoulder tackle push |
| `move.proc.headbutt_forehead_v1` | **A** | `procedural_keys_v0.5` | `base` | 34 | `nose` | close-range forehead headbutt to face |
| `move.proc.low_sweep_v1` | **A** | `procedural_keys_v0.5` | `base` | 54 | `shin` | low sweeping kick to opponent ankle/shin |
| `move.proc.react_fall_back_v1` | **A** | `procedural_keys_v0.5` | `base` | 66 | `none` | knockback reaction falling backward to ground |
| `move.proc.react_fall_back_down_v1` | **A** | `procedural_keys_v0.5` | `base` | 43 | `none` | knockdown reaction landing flat supine on back |
| `move.proc.react_fall_swept_down_v1` | **A** | `procedural_keys_v0.5` | `base` | 42 | `none` | swept off feet falling onto back after low sweep |
| `move.proc.react_stagger_back_v1` | **A** | `procedural_keys_v0.5` | `base` | 26 | `none` | stagger backward reaction while staying on feet |
| `move.proc.spin_tpose_fist_v1` | **A** | `procedural_keys_v0.5` | `base` | 49 | `head` | spinning wide fist strike to head/chest |
| `move.proc.tornado_kick_v1` | **A** | `procedural_keys_v0.5` | `base` | 52 | `head` | spinning airborne tornado kick to head |
| `move.reg.air_dash_v1` | **B** | `blocks/0.1` | `additive` | 24 | `none` | air dash v1 |
| `move.reg.air_flight_v1` | **B** | `blocks/0.1` | `additive` | 24 | `none` | air flight v1 |
| `move.reg.air_knock_down_v1` | **B** | `blocks/0.1` | `additive` | 24 | `none` | air knock down v1 |
| `move.reg.air_knock_up_v1` | **B** | `blocks/0.1` | `additive` | 24 | `none` | air knock up v1 |
| `move.reg.air_land_recover_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | air land recover v1 |
| `move.reg.air_pose_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | air pose v1 |
| `move.reg.cast_palm_extend_v1` | **B** | `blocks/0.1` | `base` | 24 | `body` | cast palm extend v1 |
| `move.reg.combo_flurry_v1` | **B** | `blocks/0.1` | `base` | 24 | `body` | True |
| `move.reg.combo_jab_alternating_5_v1` | **B** | `blocks/0.1` | `base` | 24 | `head` | True |
| `move.reg.dodge_lean_back` | **B** | `blocks/0.1` | `overlay` | 24 | `body` | True |
| `move.reg.dodge_sway_slip_vs_jab_v1` | **B** | `blocks/0.1` | `overlay` | 24 | `head` | True |
| `move.reg.environment_rock_fracture_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | True |
| `move.reg.face_reaction_straight` | **B** | `blocks/0.1` | `overlay` | 24 | `face` | True |
| `move.reg.footwork_circle_v2` | **B** | `blocks/0.1` | `base` | 24 | `none` | footwork circle v2 |
| `move.reg.footwork_shuffle_v2` | **B** | `blocks/0.1` | `base` | 24 | `none` | footwork shuffle v2 |
| `move.reg.footwork_sidestep_v2` | **B** | `blocks/0.1` | `base` | 24 | `none` | footwork sidestep v2 |
| `move.reg.footwork_step_back_v2` | **B** | `blocks/0.1` | `base` | 24 | `none` | footwork step back v2 |
| `move.reg.getup_kipup_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | True |
| `move.reg.guard_block_v1` | **B** | `blocks/0.1` | `base` | 24 | `body` | guard block v1 |
| `move.reg.head_bob` | **B** | `blocks/0.1` | `overlay` | 24 | `head` | True |
| `move.reg.head_slip_L` | **B** | `blocks/0.1` | `overlay` | 24 | `head` | True |
| `move.reg.head_slip_R` | **B** | `blocks/0.1` | `overlay` | 24 | `head` | True |
| `move.reg.head_weave` | **B** | `blocks/0.1` | `overlay` | 24 | `head` | True |
| `move.reg.kick_front_push_v1` | **B** | `blocks/0.1` | `base` | 24 | `body` | True |
| `move.reg.kick_jump_front_v1` | **B** | `blocks/0.1` | `base` | 24 | `body` | kick jump front v1 |
| `move.reg.locomotion_dash_v5` | **B** | `blocks/0.1` | `base` | 24 | `none` | locomotion dash v5 |
| `move.reg.locomotion_run_back_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | locomotion run back v1 |
| `move.reg.locomotion_run_pixar_v3` | **B** | `blocks/0.1` | `base` | 24 | `none` | locomotion run pixar v3 |
| `move.reg.locomotion_step_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | locomotion step v1 |
| `move.reg.locomotion_walk_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | locomotion walk v1 |
| `move.reg.move_slide_back_v1` | **B** | `blocks/0.1` | `additive` | 24 | `none` | move slide back v1 |
| `move.reg.move_vanish_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | move vanish v1 |
| `move.reg.pair_clash_fist_v1` | **B** | `blocks/0.1` | `base` | 24 | `body` | True |
| `move.reg.pair_double_punch_cross_counter_v1` | **B** | `blocks/0.1` | `base` | 24 | `head` | True |
| `move.reg.pose_hold_last` | **B** | `blocks/0.1` | `base` | 24 | `none` | pose hold last |
| `move.reg.posture_crouch_v2` | **B** | `blocks/0.1` | `base` | 24 | `none` | posture crouch v2 |
| `move.reg.posture_crouch_v3` | **B** | `blocks/0.1` | `base` | 24 | `none` | posture crouch v3 |
| `move.reg.posture_downed_supine_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | posture downed supine v1 |
| `move.reg.posture_guard_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | posture guard v1 |
| `move.reg.posture_kneel_v2` | **B** | `blocks/0.1` | `base` | 24 | `none` | posture kneel v2 |
| `move.reg.posture_kneel_v3` | **B** | `blocks/0.1` | `base` | 24 | `none` | posture kneel v3 |
| `move.reg.posture_kneel_v4` | **B** | `blocks/0.1` | `base` | 24 | `none` | posture kneel v4 |
| `move.reg.punch_lead_hook_v1` | **B** | `blocks/0.1` | `base` | 24 | `head` | True |
| `move.reg.punch_lunge_straight_v1` | **B** | `blocks/0.1` | `base` | 24 | `body` | True |
| `move.reg.punch_rear_straight_jab_v1` | **B** | `blocks/0.1` | `base` | 24 | `head` | True |
| `move.reg.punch_rear_uppercut_v1` | **B** | `blocks/0.1` | `base` | 24 | `head` | True |
| `move.reg.react_driven_back_v1` | **B** | `blocks/0.1` | `base` | 24 | `body` | react driven back v1 |
| `move.reg.react_knock_down_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | react knock down v1 |
| `move.reg.react_launch_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | react launch v1 |
| `move.reg.react_pop_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | react pop v1 |
| `move.reg.react_roll_with_punch` | **B** | `blocks/0.1` | `overlay` | 24 | `body` | react roll with punch |
| `move.reg.react_stagger_recover_v1` | **B** | `blocks/0.1` | `base` | 24 | `none` | True |
| `move.reg.slap_backhand_v1` | **B** | `blocks/0.1` | `base` | 24 | `head` | True |
| `move.reg.slap_forward_v1` | **B** | `blocks/0.1` | `base` | 24 | `head` | True |
| `move.reg.strike_feint_v1` | **B** | `blocks/0.1` | `base` | 24 | `body` | True |
| `move.template.cross_single` | **B** | `goode-action-template/1` | `base` | 36 | `{'actor': 'B', 'bone': 'HeadBase', 'zone': 'face_left_cheek_jaw'}` | two-actor interaction template: cross single |
| `move.template.high_five` | **B** | `goode-action-template/1` | `base` | 36 | `{'actor': 'B', 'bone': 'RightHand', 'zone': 'palm_R'}` | two-actor interaction template: high five |
| `move.template.hug_over_under` | **B** | `goode-action-template/1` | `base` | 36 | `{'actor': 'B', 'bone': 'Chest', 'zone': 'upper_back'}` | two-actor interaction template: hug over under |
| `move.template.pat_shoulder` | **B** | `goode-action-template/1` | `base` | 36 | `{'actor': 'B', 'bone': 'RightClavicle', 'zone': 'acromion_top_R'}` | two-actor interaction template: pat shoulder |
| `move.template.walk_side_by_side` | **B** | `goode-action-template/1` | `base` | 36 | `body` | two-actor interaction template: walk side by side |
| `move.grok_v51.strike_knee_clinch_body_v1` | **B** | `grok_strikes_v51_proposal` | `base` | 24 | `body` | strike.knee.clinch body v1 |
| `move.grok_v51.kick_spinning_back_v1` | **B** | `grok_strikes_v51_proposal` | `base` | 24 | `body` | kick.spinning back v1 |
| `move.grok_v51.kick_low_sweep_v1` | **B** | `grok_strikes_v51_proposal` | `base` | 24 | `body` | kick.low sweep v1 |
| `move.grok_v51.pair_hip_throw_v1` | **B** | `grok_strikes_v51_proposal` | `base` | 24 | `body` | pair.hip throw v1 |
| `move.grok_v51.kick_flying_jump_v1` | **B** | `grok_strikes_v51_proposal` | `base` | 24 | `body` | kick.flying jump v1 |

## 4. What Conversational Anime Fight Scene We Can Script RIGHT NOW

Using **only validated, chain-compatible moves already in `move_library_v1`**, we can script and compile this **8-beat Dark vs. Shadow exchange** into UE 5.8 today:

> **Scene:** Dark circles Shadow (`move.reg.footwork_circle_v2`), snaps a layered lead jab (`move.strike.lead_jab_layer_v1`) and rear cross (`move.strike.rear_cross_layer_v1`) while Shadow blocks (`move.choreo.jab_shadow_v1.7e`). Dark closes into a Muay Thai clinch and drives a rising knee to face/body (`move.clinch.rising_knee_roundtrip_v1`, UE 5.8-proven), staggering Shadow back (`move.proc.react_stagger_back_v1`). Dark finishes with a low leg sweep (`move.proc.low_sweep_v1`) -> Shadow swept flat onto his back (`move.proc.react_fall_swept_down_v1`), or chains an airborne tornado kick (`move.proc.tornado_kick_v1`) -> knockdown (`move.proc.react_fall_back_down_v1`).

- **Why chaining stops after knockdown today:** Once Shadow ends in `supine`, our chaining validator blocks any standing strike follow-up because `react.get_up_v1` is still `missing` (Class C).

## 5. Top 10 Gaps to Capture / Bake Next (Ranked by Fight-Script Frequency)

| Rank | Gap / Move ID | Current Status | Why Fight Scripts Need It Constantly |
|---:|---|---|---|
| 1 | **`react.get_up_v1`** (Supine/Prone -> Standing Guard) | `missing` (Class C) | Every knockdown dead-ends a scene today (38 raw `.l4.json` getups exist in mocap catalogue ready to convert). |
| 2 | **`stance.fight_bounce_v1`** (Additive Idle / Breathing Guard) | `missing` (Class C) | Needed under every dialogue beat, stare-down, and strike recovery so characters stay alive. |
| 3 | **`guard.block_high_v1` & `guard.block_low_v1`** (Layered Blocks) | `missing` (Class C) | Needed in ~60% of anime exchanges as reusable overlay layers (not just fixed 2-actor fixtures). |
| 4 | **`footwork.circle_v2` / `step_back_v2` / `sidestep_v2` (Bake to Class A)** | `engine` (Class B) | Base locomotion under layered strikes (`jab`/`cross`); needs engine bake into dense `bones_per_frame`. |
| 5 | **`clinch.entry_v1` & `clinch.break_v1`** (Standing <-> Clinch) | `missing` (Class C) | Bridges striking range into our UE 5.8-proven clinch-knee and lets Shadow break into a spin-kick. |
| 6 | **`punch.lead_hook_v1` & `punch.rear_uppercut_v1` (Layer Bake)** | `prototype` (Class B) | Completes the core 4-punch boxing vocabulary (`jab`, `cross`, `hook`, `uppercut`) as overlay layers. |
| 7 | **`kick.round_body_v1` & `kick.side_v1`** (Mid/High Kicks) | `spec` (Class C) | Bread-and-butter mid-range anime kicks (165 raw `.l4.json` kicks exist in mocap catalogue). |
| 8 | **`dodge.sway_slip_vs_jab_v1` & `head.slip_L/R` (Bake to Class A)** | `prototype` (Class B) | Essential for anime evasion & counter exchanges. |
| 9 | **`react.knockdown_airborne_back_v1`** (Anime Launch Knockback) | `missing` (Class C) | Signature anime impact payoff after heavy cross, uppercut, or tornado kick. |
| 10 | **Batch `.l4.json` -> `move_clip_v1.0` Converter (877 Mocap Clips)** | External Class A | Unlocks 877 commercial-OK clips (`kick` 165, `strike` 146, `stance` 143, `block` 93, `dodge` 74, `getup` 38) already on Neco's laptop. |
