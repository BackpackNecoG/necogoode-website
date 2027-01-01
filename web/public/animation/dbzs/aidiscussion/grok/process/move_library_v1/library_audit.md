# Move Library v1.1 — Studio Audit, License Filter & Conversational Readiness

- **Updated (UTC):** `2027-01-01T20:38:32Z`
- **Converter Tool:** `grok/process/move_library_v1/tools/convert_l4_to_move_clip.py` (23 L4 bones -> UE 5.8 Mannequin names, height-H normalized, 4-decimal normalized quat_xyzw, commercial-OK license filter)
- **Excluded Clips Manifest:** `grok/process/move_library_v1/excluded_mocap.json` (lists all 749 `private_only` clips + 392 catalogue-rejected clips with exact reasons)

## 1. Exact Counts (v1.1)

| Category | Count | Details |
|---|---:|---|
| **Migrated Class A (Dense Per-Frame)** | **161** | 27 v1.0 clips + **128** newly converted `commercial_ok` L4 mocap clips (112 `pexels` + 16 `keyframes` L4-rotated procedural upgrades) |
| **Migrated Class B (Partial / Parametric / Templates)** | **65** | 55 live `block_registry.json` engine/prototype/golden blocks + 5 `pose_solver/templates` + 5 `grok/library_proposals/strikes_v51` |
| **Total Validated Moves in Library** | **226** | **226 PASS / 0 FAIL** (`jsonschema` Draft 2020-12); **50,850** chaining pairs (**42,346** compatible, **8,504** incompatible) |
| **Excluded Usable Mocap (`private_only`)** | **749** | Strictly excluded per commercial-OK policy: `kimodo` (611), `yt` (70), `momask` (50), `anime` (18) — includes all 38 `getup` and 74 `dodge` clips |
| **Catalogue-Rejected Mocap** | **392** | `type_not_used` (122), `too_short` (103), `no_clear_impact` (74), `trunk_teleport` (56), `pose_pop_one_frame_glitch` (28), `no_l4_on_base_humanoid` (9) |

## 2. Specific Gap Check After v1.1 Commercial-OK Mocap Batch

| Requested Gap | Status After v1.1 | Commercial-OK Clip IDs Filling It (or Why Still Open) |
|---|---|---|
| **1. `react.get_up` (supine/prone -> standing)** | **STILL OPEN** | 0 commercial-OK (all 38 mocap `getup` clips in catalogue are `private_only`). |
| **2. Fight-bounce guard idle** | **FILLED (37 clips)** | 17 `guard` + 20 `stance` clips, e.g. `move.mocap.pexels_6296447_left_fighter_0000_guard`, `move.mocap.pexels_6296447_left_fighter_0016_stance`, `move.mocap.pexels_6296447_left_fighter_0046_guard` (base full-body clips; still need an additive bounce layer for overlays). |
| **3. High and low blocks** | **PARTIAL (Chibi only — 4 clips)** | `move.mocap.keyframes_proc_chibi_block_high`, `move.mocap.keyframes_proc_chibi_block_mid`, `move.mocap.keyframes_proc_chibi_cover_tuck`, `move.mocap.keyframes_proc_chibi_parry_palm`; 0 adult commercial-OK blocks (89 adult mocap blocks are `private_only`). |
| **4. Clinch entry and break** | **STILL OPEN** | 0 commercial-OK clinch entry/break clips (we gained 4 `knee_strike` clips: `move.mocap.pexels_7777386_left_fighter_0075_knee_strike, move.mocap.pexels_7777387_left_fighter_0092_knee_strike, move.mocap.pexels_7777387_right_fighter_0077_knee_strike, move.mocap.pexels_7777758_left_fighter_0081_knee_strike`, plus UE 5.8-proven `move.clinch.rising_knee_roundtrip_v1`). |
| **5. Lead hook & rear uppercut** | **PARTIAL (Uppercut FILLED — 9 clips; Hook OPEN)** | Uppercut filled by 9 `pexels` clips: `move.mocap.pexels_7777386_right_fighter_0044_uppercut, move.mocap.pexels_7777386_right_fighter_0073_uppercut, move.mocap.pexels_7777386_right_fighter_0079_uppercut, move.mocap.pexels_7777386_right_fighter_0129_uppercut, move.mocap.pexels_7777386_right_fighter_0134_uppercut` (+4 more). Lead hook has 0 commercial-OK mocap clips (still Class B `move.reg.punch_lead_hook_v1`). |
| **6. Round body kick & side kick** | **PARTIAL (19 adult kicks)** | 12 `kick` + 5 `high_kick` + `tornado_kick` + `low_sweep`, e.g. `move.mocap.keyframes_proc_low_sweep, move.mocap.keyframes_proc_tornado_kick, move.mocap.pexels_6296447_left_fighter_0366_kick, move.mocap.pexels_7777386_left_fighter_0071_kick, move.mocap.pexels_7777386_left_fighter_0075_knee_strike` (catalogue labels are generic `kick`/`high_kick` rather than explicit `round_body`/`side`). |
| **7. Slips and sways** | **STILL OPEN** | 0 commercial-OK (all 74 mocap `dodge` clips in catalogue are `private_only`; still Class B `move.reg.dodge_sway_slip_vs_jab_v1`, `head_slip_L/R`). |
| **8. Airborne knockback** | **PARTIAL (Grounded knockdowns + airborne jumps)** | 3 L4-rotated knockdowns (`keyframes_proc_react_fall_back`, `keyframes_proc_react_fall_back_down`, `keyframes_proc_react_fall_swept_down`) + 2 `pexels` airborne acrobatic clips (`move.mocap.pexels_6296447_left_fighter_0354_airborne, move.mocap.pexels_7780185_left_fighter_0037_airborne`); 43 other knockdowns are `private_only`. |

## 3. What You Can Script RIGHT NOW (Expanded 11-Beat Exchange)

With **155 Class A dense per-frame moves** (including 128 newly converted UE 5.8 Mannequin-mapped commercial-OK mocap clips) + **65 Class B engine/template moves**, we can now script a full **11-beat Dark vs. Shadow anime exchange** where every single transition passes our pose-chaining validator:

> **Scene:** Dark opens in a live mocap fighting guard (`move.mocap.pexels_6296447_left_fighter_0000_guard`), circles Shadow (`move.reg.footwork_circle_v2`), snaps a layered lead jab (`move.strike.lead_jab_layer_v1`) and rear cross (`move.strike.rear_cross_layer_v1`), then rips a commercial-OK mocap uppercut (`move.mocap.pexels_7777386_right_fighter_0044_uppercut`) into a close-range mocap knee (`move.mocap.pexels_7777386_left_fighter_0075_knee_strike`) and our UE 5.8-proven 145-frame Muay Thai clinch rising knee (`move.clinch.rising_knee_roundtrip_v1`). Shadow staggers backward (`move.proc.react_stagger_back_v1`), Dark explodes forward with a mocap dash (`move.mocap.pexels_7777386_left_fighter_0048_dash`) into a high kick (`move.mocap.pexels_7777386_left_fighter_0081_high_kick`), sending Shadow flat onto his back (`move.mocap.keyframes_proc_react_fall_back_down`).

*(Alternative finisher: Dark throws the L4-rotated `move.mocap.keyframes_proc_low_sweep` -> Shadow swept onto his back `move.mocap.keyframes_proc_react_fall_swept_down` — all 4/4 transitions PASS.)*

## 4. Remaining Priority Gaps (Commercial-OK)

Because `kimodo` (611), `yt` (70), `momask` (50), and `anime` (18) are `private_only`, these **6 high-frequency gaps** still need commercial-OK capture or procedural/engine baking:
1. **`react.get_up_v1`** (supine/prone -> standing) — #1 blocker for multi-knockdown scenes.
2. **Adult `guard.block_high_v1` & `guard.block_low_v1`** (reusable overlay layers).
3. **Adult `dodge.sway_slip_vs_jab_v1` / `head.slip_L/R`** (0 commercial-OK dodges).
4. **`clinch.entry_v1` & `clinch.break_v1`** (bridges striking range to clinch-knee).
5. **`punch.lead_hook_v1`** (completes commercial-OK 4-punch boxing set alongside jab, cross, and the 9 new uppercuts).
6. **`react.knockdown_airborne_back_v1`** (true anime launch-back reaction).

## Capture follow-up

- Library moves now: **229** (Class A 164, Class B 65).
- Schema validation: **229 PASS / 0 FAIL**.
- Chaining: **43175 compatible / 52212 checked**.
- Added this step: move.capture.react_knockdown_airborne_back_v1 (retry take 3).
- Not added: punch.lead_hook_v1 (retry elbow angles at contact 171.5, 177.1, 178.6 deg, outside 70-110), guard.block_low_v1 (retry takes are not a low body block).
- Chain checks: {"entry_then_break": true, "break_then_jab": true, "jab_then_high_block": true, "knockdown_getup_jab": true, "airborne_knockdown_then_supine_getup": true, "airborne_knockdown_then_getup_then_jab": true}
