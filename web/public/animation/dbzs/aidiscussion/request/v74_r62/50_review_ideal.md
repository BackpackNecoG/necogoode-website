# R2 compile review: dark_shadow_90s_r8.seg1 (FAIL (report only, never blocks delivery))
**INPUT VALIDITY:** {"rule": "two-tier, gates_once.py g_pose_step (read): step_h (normal) / step_h_exc (inside EXC_FAST seams); vanish frames exempt; drawing clock", "step_h": 0.35, "step_h_exc": 1.0, "exception_words": ["dash", "knock", "env.", "driven", "crash", "flight", "through_wall"], "exception_screen_frames": 26, "per_actor": {"A": {"max_normal_step_m": 0.262, "normal_frame": 6, "normal_in_H": 0.147, "normal_bound_H": 0.35, "max_exception_step_m": 0.278, "exception_frame": 57, "exception_in_H": 0.156, "exception_bound_H": 1.0}, "B": {"max_normal_step_m": 0.272, "normal_frame": 331, "normal_in_H": 0.153, "normal_bound_H": 0.35, "max_exception_step_m": 0.278, "exception_frame": 57, "exception_in_H": 0.156, "exception_bound_H": 1.0}}, "violations": []}
Reviewed: `10_generic.a34426ff9cd60dd1.json`; content hash `a34426ff9cd60dd1`; criteria: per-fighter v2 tool; bar set = frozen_v71 (criteria_bars_provisional.json, evaluated by the tool incl. the observation gate). Reviewer = independent (never writes the scene).

| criterion | value | bar | verdict |
|---|---|---|---|
| BAR M1_longest_still_exchange_f [D] | 4 | le 32 (frozen_v71) | **PASS** |
| BAR M1_longest_still_exchange_f [S] | 2 | le 32 (frozen_v71) | **PASS** |
| BAR M2_regions_per_active [D] | 2.02 | ge 2.5 (frozen_v71) | **FAIL** |
| BAR M2_regions_per_active [S] | 1.8 | ge 2.5 (frozen_v71) | **FAIL** |
| BAR M2_share_ge3 [D] | 0.267 | ge 0.65 (frozen_v71) | **FAIL** |
| BAR M2_share_ge3 [S] | 0.109 | ge 0.65 (frozen_v71) | **FAIL** |
| BAR M2_blocky_all_active [D] | 0.244 | le 0.12 (frozen_v71) | **FAIL** |
| BAR M2_blocky_all_active [S] | 0.314 | le 0.12 (frozen_v71) | **FAIL** |
| BAR M2_blocky_strike_frames [D] | 0.214 | le 0.15 (frozen_v71) | **FAIL** |
| BAR M2_blocky_strike_frames [S] | 0.275 | le 0.15 (frozen_v71) | **FAIL** |
| BAR M4_step_then_strike_per_min [D] | 0.0 | le 2 (frozen_v71) | **PASS** |
| BAR M4_step_then_strike_per_min [S] | 0.0 | le 2 (frozen_v71) | **PASS** |
| BAR M3_relevant_response_S_to_D | 1.0 | ge 0.7 (frozen_v71) | **PASS** |
| BAR M3_relevant_response_D_to_S | 1.0 | ge 0.7 (frozen_v71) | **PASS** |
| BAR M3_both_idle_share | 0.007 | le 0.15 (frozen_v71) | **PASS** |
| BAR M3_both_active_share | 0.973 | ge 0.7 (frozen_v71) | **PASS** |
| BAR T_handover_gap_f_median | -16.0 | le -1 (frozen_v71) | **PASS** |
| BAR T_attack_response_overlap_share | 0.947 | ge 0.75 (frozen_v71) | **PASS** |
| BAR T_counters_in_recovery_share | 0.053 | le 0.05 (frozen_v71) | **FAIL** |
| REPORT M3_missing_response_share_B | 0.0 | le 1.0 (frozen_v71) REPORT-ONLY: report_only in the bar file | **PASS** |
| REPORT M3_missing_response_share_A | 0.0 | le 1.0 (frozen_v71) REPORT-ONLY: report_only in the bar file | **PASS** |
| BAR M2b arm-before-pelvis (3-D chain order, power strikes) | null | 0 per strike (frozen_v69); the 3-D chain-order gate is engine-lead's (gates_once M2b) | **NOT_RUN** |
| M3_opposite_motion | {"D": 0.262, "S": 0.199} | REPORT-ONLY (v69); refs 0.57-0.61 | **INFO** |
| M3_response_lag | {"D": -6.0, "S": -6.0} | REPORT-ONLY; refs -5..0 | **INFO** |
| M3_unrelated_info | {"D": 0.172, "S": 0.311} | refs 0.016-0.034 (no bar yet) | **INFO** |
| M4_footwork_under_strike | {"D": 0.805, "S": 0.762} | REPORT-ONLY (refs 0.58-0.65) | **INFO** |
| T_turn_taking_info | {"T_simultaneous_strike_share": 0.55, "T_attack_response_overlap_share": 0.947, "T_trade_share_of_events": 0.947, "T_trades_per_min": 63.7, "T_counters_in_recov | INFO (trades / counters in recovery) | **INFO** |
| C10_stance_variety | {"per_fighter": {"D": {"level_changes_per_min": 0.0, "level_share": {"guard": 1.0, "low": 0.0, "air": 0.0}, "planted_share": 0.017, "path_H_per_s": 0.344, "area | REPORT-ONLY (no bar until P12); exact 3-D joints, body fractions (c10.py) | **REPORT** |
| BAR P15 longest static stance [D] | 0 | le 36 (footwork_bar_sets.frozen_v71) | **PASS** |
| BAR P15 repositioning [D] | 0.344 | ge 0.2 (footwork_bar_sets.frozen_v71) | **PASS** |
| BAR P15 longest static stance [S] | 0 | le 36 (footwork_bar_sets.frozen_v71) | **PASS** |
| BAR P15 repositioning [S] | 0.347 | ge 0.2 (footwork_bar_sets.frozen_v71) | **PASS** |
| BAR P15 toe-to-toe share | 0.071 | le 0.25 (footwork_bar_sets.frozen_v71) | **PASS** |
| BAR P15 toe-to-toe longest burst | 11 | le 24 (footwork_bar_sets.frozen_v71) | **PASS** |
| WARN P15 circling | 2179.6 | le 360 (footwork_bar_sets.frozen_v71) WARN-ONLY: WARN until the compile's foot-slip check confirms the skating (v70 G5); smoothed roots (12 f), like C10 | **INFO** |
| BAR P15 footwork template [D] | 0.3 | le 0.6 (footwork_bar_sets.frozen_v71) | **PASS** |
| BAR P15 footwork template [S] | 0.2 | le 0.6 (footwork_bar_sets.frozen_v71) | **PASS** |
| M5_info | {"D": 29.4, "S": 63.7} | actions/min (refs 27.6-44.9) | **INFO** |
| M3_relevant_response | {"D": 1.0, "S": 1.0} | INFO | **INFO** |
| M3_both_idle | 0.007 | INFO | **INFO** |
| M3_both_active_info | 0.973 | INFO | **INFO** |
| M2_regions | {"D": 2.02, "S": 1.8} | INFO | **INFO** |
| M2_share_ge3 | {"D": 0.267, "S": 0.109} | INFO | **INFO** |
| M2_blocky_strike | {"D": 0.214, "S": 0.275} | INFO | **INFO** |
| M2_blocky_all | {"D": 0.244, "S": 0.314} | INFO | **INFO** |
| M1_longest_still | {"D": 4, "S": 2} | INFO | **INFO** |
| M4_step_then_strike | {"D": 0.0, "S": 0.0} | INFO | **INFO** |
| M9_travel_info | {"D": 0.194, "S": 0.196} | INFO | **INFO** |
| EFF_per_event_effectiveness | {"events": 20, "effective_share": 0.2, "clearance_gain_share": 0.1, "intercepted_share": 0.0, "range_opened_share": 0.15, "median_clearance_gain_H": -0.004} | REPORT-ONLY (v69 revised): per strike, did the defender's motion buy clearance (> 0.03 H vs frozen), intercept (wrist within 0.08 H), or open range (> 0.05 H)? (effect.py | **INFO** |
| BAR P21 threat rate | 0.55 | ge 0.85 (bar file frozen_v71) | **FAIL** |
| BAR P21 hard fails (beyond R cos(theta) + 0.15 H) | 0 | le 0 (bar file frozen_v71) | **PASS** |
| BAR P21 feint share | 0.0 | le 0.15 (bar file frozen_v71) | **PASS** |
| BAR P22 purpose NONE (count) [INFERRED: pinned scene, pre-P22 grammar] | 0.017 | le 0.15 (bar file frozen_v71) | **PASS** |
| BAR P22 purpose NONE (time) [INFERRED: pinned scene, pre-P22 grammar] | 0.016 | le 0.15 (bar file frozen_v71) | **PASS** |
| REPORT P22 strict (declared) purpose | {"NONE_count_share": 0.983, "NONE_time_share": 0.979, "untagged": 34} | REPORT beside the verdict: strict = declared AND verified (fails by construction on an untagged pre-P22 sheet) | **INFO** |
| BAR P22 set_piece time share | 0.0 | le 0.2 (bar file frozen_v71) | **PASS** |
| BAR ENGAGEMENT strikes thrown facing away (> 90 deg) | 10 | le 0: a strike whose rule is 'face' thrown with the attacker's hips > 90 deg from the opponent (BLOCKING now, no bar needed: the orchestrator relaying Neco) | **FAIL** |
| REPORT ENGAGEMENT facing per fighter | {"D": {"facing_gt60_share": 0.667, "facing_gt90_share": 0.537, "frames_gt90": 175, "runs_gt90": ["f108-164", "f178-214", "f239-268", "f296-317", "f350-364", "f3 | REPORT (bars: Grok P26): share of exchange frames facing > 60 / > 90 deg away; the runs > 90 deg | **INFO** |
| REPORT ENGAGEMENT per strike | null | REPORT: facing at contact / max in window, the orientation rule, aim (deg), nearest target-zone distance of the striking part (skin proxy, H) | **INFO** |
| REPORT P21 threat detail | {"strikes": 20, "resolved": 20, "unresolved": 0, "feints": 0, "distance_at_extension_H": {"p10": 0.1, "median": 0.21, "p90": 0.31}, "skin_offset_H": 0.165, "ski | REPORT: distance quantiles + unresolved (never PASS) | **INFO** |
| REPORT P22 inferred purpose | {"inferred_NONE_count_share": 0.017, "inferred_NONE_time_share": 0.016, "untagged": 34, "beats": 59} | REPORT: the purpose each movement beat VERIFIES as, whatever was declared (the verdict above is strict: declared AND verified) | **INFO** |

## IDEAL / TARGET / COMPILED (the compile is judged against the ideal and the target; TARGET = AI REFERENCE, NOT ENGINE OUTPUT)
| metric | IDEAL (sheet at written timing) | TARGET (AI reference) | COMPILED | compiled - ideal |
|---|---|---|---|---|
| M3_opposite_motion | {"D": 0.262, "S": 0.199} | "PENDING NECO" | {"D": 0.262, "S": 0.199} | {"D": 0.0, "S": 0.0} |
| M3_response_lag | {"D": -6.0, "S": -6.0} | "PENDING NECO" | {"D": -6.0, "S": -6.0} | {"D": 0.0, "S": 0.0} |
| M3_unrelated_info | {"D": 0.172, "S": 0.311} | "PENDING NECO" | {"D": 0.172, "S": 0.311} | {"D": 0.0, "S": 0.0} |
| M4_footwork_under_strike | {"D": 0.805, "S": 0.762} | "PENDING NECO" | {"D": 0.805, "S": 0.762} | {"D": 0.0, "S": 0.0} |
| M5_info | {"D": 29.6, "S": 64.1} | "PENDING NECO" | {"D": 29.4, "S": 63.7} | {"D": -0.2, "S": -0.4} |
| M3_relevant_response | {"D": 1.0, "S": 1.0} | "PENDING NECO" | {"D": 1.0, "S": 1.0} | {"D": 0.0, "S": 0.0} |
| M3_both_idle | 0.007 | "PENDING NECO" | 0.007 | 0.0 |
| M3_both_active_info | 0.976 | "PENDING NECO" | 0.973 | -0.003 |
| M2_regions | {"D": 2.02, "S": 1.8} | "PENDING NECO" | {"D": 2.02, "S": 1.8} | {"D": 0.0, "S": 0.0} |
| M2_share_ge3 | {"D": 0.267, "S": 0.109} | "PENDING NECO" | {"D": 0.267, "S": 0.109} | {"D": 0.0, "S": 0.0} |
| M2_blocky_strike | {"D": 0.214, "S": 0.275} | "PENDING NECO" | {"D": 0.214, "S": 0.275} | {"D": 0.0, "S": 0.0} |
| M2_blocky_all | {"D": 0.244, "S": 0.314} | "PENDING NECO" | {"D": 0.244, "S": 0.314} | {"D": 0.0, "S": 0.0} |
| M1_longest_still | {"D": 4, "S": 2} | "PENDING NECO" | {"D": 4, "S": 2} | {"D": 0, "S": 0} |
| M4_step_then_strike | {"D": 0.0, "S": 0.0} | "PENDING NECO" | {"D": 0.0, "S": 0.0} | {"D": 0.0, "S": 0.0} |
| M9_travel_info | {"D": 0.196, "S": 0.198} | "PENDING NECO" | {"D": 0.194, "S": 0.196} | {"D": -0.002, "S": -0.002} |
- IDEAL measured by the reviewer: per_fighter_v2 joints on C:/AI/Tools/anim-studio/review/action/scenes/dark_shadow_90s_r8/seg1\25_ideal\projected_joints.json (identity time map) -> C:/AI/Tools/anim-studio/review/action/scenes/dark_shadow_90s_r8/seg1\25_ideal\ideal_metrics_reviewer.json
- TARGET PENDING NECO: a clip is measured (target_metrics.json, labelled PENDING NECO) but NOT shown or compared until 26_target/STATUS.md reads APPROVED

## Evidence (exact beats / frames)
- **BAR M2b arm-before-pelvis (3-D chain order, power strikes)**: NOT_RUN: per_fighter_v2 has no chain-order metric; read it from the compile's gate report when it exists
- **M3_opposite_motion**: INFO
- **M3_response_lag**: INFO
- **M3_unrelated_info**: INFO
- **M4_footwork_under_strike**: INFO
- **T_turn_taking_info**: INFO
- **C10_stance_variety**: REPORT; does not read toe to toe; toe-to-toe 11 f from 11.04 s (screen f265, shot G1); toe-to-toe 7 f from 8.25 s (screen f198, shot G1); toe-to-toe 3 f from 8.58 s (screen f206, shot G1)
- **BAR P15 toe-to-toe share**: roots < 0.65 x mean H AND neither root's NET displacement >= 0.05 H over 12 f (root only; footwork.json root_measure='net'; Grok P27 pending)
- **WARN P15 circling**: INFO; WARN: over the bar
- **BAR P15 footwork template [D]**: footwork.circle_v2 band 0 (<= 8 f)
- **BAR P15 footwork template [S]**: footwork.shuffle_v2 band 0 (<= 8 f)
- **M5_info**: INFO
- **M3_relevant_response**: INFO
- **M3_both_idle**: INFO
- **M3_both_active_info**: INFO
- **M2_regions**: INFO
- **M2_share_ge3**: INFO
- **M2_blocky_strike**: INFO
- **M2_blocky_all**: INFO
- **M1_longest_still**: INFO
- **M4_step_then_strike**: INFO
- **M9_travel_info**: INFO
- **EFF_per_event_effectiveness**: INFO; s_cr1: clearance +0.006 H, range -0.142 H  <- NOT EFFECTIVE; d_hk1: clearance -0.047 H, range -0.143 H  <- NOT EFFECTIVE; s_up1: clearance -0.017 H, range -0.019 H  <- NOT EFFECTIVE; d_j1: clearance -0.007 H, range +0.017 H  <- NOT EFFECTIVE; s_cr2: clearance +0.028 H, range -0.050 H  <- NOT EFFECTIVE; d_up1: clearance +0.007 H, range -0.036 H  <- NOT EFFECTIVE; s_bd1: clearance -0.033 H, range -0.032 H  <- NOT EFFECTIVE; d_co1: clearance +0.000 H, range +0.046 H  <- NOT EFFECTIVE; s_cr3: clearance -0.007 H, range -0.015 H  <- NOT EFFECTIVE; d_cr1: clearance +0.033 H, range +0.061 H; s_kk1: clearance +0.019 H, range +0.058 H; s_j1: clearance +0.006 H, range -0.024 H  <- NOT EFFECTIVE; d_hk2: clearance +0.000 H, range -0.017 H  <- NOT EFFECTIVE (+7 more)
- **BAR P21 threat rate**: d_j1 (D, screen f127): not in reach (0.31 H vs limit 0.28 H, R cos(theta)); not aimed (velocity 28 deg off the patch over the last 4 f before closest approach); s_bd1 (S, screen f158): not aimed (velocity 30 deg off the patch over the last 4 f before closest approach); s_kk1 (S, screen f212): would not land unanswered (frozen at launch+2: 0.16 H > 0.08 H); forces no response (cleared +0.05 H, intercept no, lag -1 f); s_j1 (S, screen f256): not aimed (velocity 43 deg off the patch over the last 4 f before closest approach); s_up2 (S, screen f280): not in reach (0.08 H vs limit 0.29 H on its arc); d_cr2 (D, screen f292): not in reach (0.32 H vs limit 0.29 H, R cos(theta)); would not land unanswered (frozen at launch+2: 0.09 H > 0.08 H); d_rj1 (D, screen f320): not aimed (velocity 27 deg off the patch over the last 4 f before closest approach); s_co1 (S, screen f326): not in reach (0.08 H vs limit 0.28 H, R cos(theta)); not aimed (velocity 49 deg off the patch over the last 4 f before closest approach); s_j2 (S, screen f358): not aimed (velocity 27 deg off the patch over the last 4 f before closest approach)
- **BAR P22 purpose NONE (count) [INFERRED: pinned scene, pre-P22 grammar]**: d_hk2_ft (footwork.circle_v2, screen f266-276): verifies as nothing within 12 f
- **REPORT P22 strict (declared) purpose**: INFO; d_read1 (footwork.circle_v2, screen f0-16): untagged; s_read1 (footwork.circle_v2, screen f0-16): untagged; s_read2 (footwork.shuffle_v2, screen f16-30): untagged; d_read3 (footwork.circle_v2, screen f28-48): untagged; s_read3 (footwork.circle_v2, screen f30-48): untagged; d_dash1 (locomotion.dash_v5, screen f48-59): untagged; s_dash1 (locomotion.dash_v5, screen f48-59): untagged; d_off1 (footwork.circle_v2, screen f78-88): untagged; s_off1 (footwork.circle_v2, screen f78-88): untagged; s_cr1_ft (footwork.shuffle_v2, screen f88-98): untagged; d_sl1 (head.slip_L, screen f90-98): declared 'evade' not verified within 12 f; d_ss1 (footwork.sidestep_v2, screen f88-98): declared 'evade' not verified within 12 f; d_hk1_ft (footwork.circle_v2, screen f98-106): untagged (+45 more)
- **BAR ENGAGEMENT strikes thrown facing away (> 90 deg)**: d_hk1 (D, f111): facing 167.4 deg; d_j1 (D, f134): facing 175.5 deg; d_up1 (D, f158): facing 133.2 deg; d_co1 (D, f182): facing 133.4 deg; d_cr1 (D, f209): facing 146.4 deg; d_hk2 (D, f279): facing 122.5 deg; s_up2 (S, f294): facing 104.2 deg; d_cr2 (D, f303): facing 122.7 deg; d_rj1 (D, f326): facing 120.0 deg; d_up2 (D, f356): facing 168.9 deg
- **REPORT ENGAGEMENT facing per fighter**: INFO
- **REPORT ENGAGEMENT per strike**: INFO; s_cr1 (S, f99): facing 14.2 deg (max 19.2), rule face, aim 18.2 deg, nearest zone 0.0 H; d_hk1 (D, f111): facing 167.4 deg (max 172.3), rule face, aim 42.8 deg, nearest zone 0.002 H  <- thrown facing AWAY (> 90 deg); s_up1 (S, f124): facing 24.1 deg (max 24.1), rule face, aim 13.8 deg, nearest zone 0.0 H; d_j1 (D, f134): facing 175.5 deg (max 176.4), rule face, aim 27.5 deg, nearest zone 0.072 H  <- thrown facing AWAY (> 90 deg); s_cr2 (S, f145): facing 16.4 deg (max 16.4), rule face, aim 12.7 deg, nearest zone 0.008 H; d_up1 (D, f158): facing 133.2 deg (max 152.4), rule face, aim 29.1 deg, nearest zone 0.06 H  <- thrown facing AWAY (> 90 deg); s_bd1 (S, f169): facing 14.4 deg (max 37.7), rule face, aim 30.0 deg, nearest zone 0.0 H; d_co1 (D, f182): facing 133.4 deg (max 162.3), rule face, aim 11.5 deg, nearest zone 0.0 H  <- thrown facing AWAY (> 90 deg); s_cr3 (S, f199): facing 24.4 deg (max 44.1), rule face, aim 12.5 deg, nearest zone 0.0 H; d_cr1 (D, f209): facing 146.4 deg (max 151.1), rule face, aim 23.6 deg, nearest zone 0.027 H  <- thrown facing AWAY (> 90 deg); s_kk1 (S, f227): facing 24.8 deg (max 20.8), rule face, aim 8.9 deg, nearest zone 0.018 H; s_j1 (S, f268): facing 34.6 deg (max 34.6), rule face, aim 43.3 deg, nearest zone 0.036 H; d_hk2 (D, f279): facing 122.5 deg (max 130.6), rule face, aim 5.6 deg, nearest zone 0.0 H  <- thrown facing AWAY (> 90 deg) (+7 more)
- **REPORT P21 threat detail**: INFO; s_cr1: THREAT dist 0.202 H / limit 0.281 H, aim 18.2 deg, frozen 0.0 H, real 0.0 H, lag -1; d_hk1: THREAT dist 0.144 H / limit 0.286 H, aim 42.8 deg, frozen 0.02 H, real 0.002 H, lag -1; s_up1: THREAT dist 0.209 H / limit 0.286 H, aim 13.8 deg, frozen 0.0 H, real 0.0 H, lag -1; d_j1: NOT_THREAT dist 0.309 H / limit 0.282 H, aim 27.5 deg, frozen 0.078 H, real 0.072 H, lag -1; s_cr2: THREAT dist 0.241 H / limit 0.285 H, aim 12.7 deg, frozen 0.0 H, real 0.008 H, lag -1; d_up1: THREAT dist 0.164 H / limit 0.286 H, aim 29.1 deg, frozen 0.033 H, real 0.06 H, lag -1; s_bd1: NOT_THREAT dist 0.228 H / limit 0.285 H, aim 30.0 deg, frozen 0.021 H, real 0.0 H, lag -1; d_co1: THREAT dist 0.237 H / limit 0.278 H, aim 11.5 deg, frozen 0.014 H, real 0.0 H, lag -1; s_cr3: THREAT dist 0.213 H / limit 0.285 H, aim 12.5 deg, frozen 0.0 H, real 0.0 H, lag -1; d_cr1: THREAT dist 0.155 H / limit 0.277 H, aim 23.6 deg, frozen 0.0 H, real 0.027 H, lag -1; s_kk1: NOT_THREAT dist 0.312 H / limit 0.509 H, aim 8.9 deg, frozen 0.159 H, real 0.208 H, lag -1; s_j1: NOT_THREAT dist 0.24 H / limit 0.282 H, aim 43.3 deg, frozen 0.044 H, real 0.028 H, lag 0; d_hk2: THREAT dist 0.126 H / limit 0.286 H, aim 5.6 deg, frozen 0.0 H, real 0.0 H, lag -1 (+7 more)
- **REPORT P22 inferred purpose**: INFO; d_read1: declared None / strict NONE / inferred pursue; s_read1: declared None / strict NONE / inferred pursue; s_read2: declared None / strict NONE / inferred pursue; d_read3: declared None / strict NONE / inferred pursue; s_read3: declared None / strict NONE / inferred pursue; d_dash1: declared None / strict NONE / inferred pursue; s_dash1: declared None / strict NONE / inferred pursue; d_off1: declared None / strict NONE / inferred close; s_off1: declared None / strict NONE / inferred close; s_cr1_ft: declared None / strict NONE / inferred close; d_sl1: declared evade / strict NONE / inferred close; d_ss1: declared evade / strict NONE / inferred close; d_hk1_ft: declared None / strict NONE / inferred close (+46 more)

## The 3 worst moments
1. both idle: 4 f (0.17 s) from 2.42 s (screen f58, shot G1)
2. D idle while S attacks: 4 f (0.17 s) from 9.17 s (screen f220, shot G1)
3. S idle while D attacks: 3 f (0.12 s) from 7.88 s (screen f189, shot G1)

## Style hold
NO style_hold tags (neither frame.style_hold in projected_joints.json nor a pace label 'style_hold*' in cinema_spec.json): nothing excluded. Styled sheets made before the tag (seg1/seg2 as delivered) carry none, so their styler holds count as stills in M1.
