# Solo sweep summary - DEV PROBE on rc0, timing only, not a result

source `C:\AI\Tools\anim-studio\engine\analysis\solo_sweep\probe\20261231_085622\probe_results.jsonl`; 40 cells = 20 clips x 2 bodies (darkness_v1.7e, manny_v2)

all-law PASS cells (not borrowed): 1 / 40; borrowed cells 0; per-body clip cells 18; cell errors 0

## Per-law verdicts (all cells)

| law | PASS | FAIL | NOT_RUN |
|---|---|---|---|
| JOINT-01 | 11 | 29 | 0 |
| SLIDE-01 | 3 | 37 | 0 |
| POP-01 | 24 | 16 | 0 |
| ACC-01 | 36 | 4 | 0 |
| AIR-01 | 23 | 17 | 0 |
| JOINTS-FK-01 | 40 | 0 | 0 |
| BONE-01 | 40 | 0 | 0 |
| MOVE-01 | 7 | 21 | 12 |
| SPEED-01 | 39 | 1 | 0 |
| SELF(extra) | 7 | 33 | 0 |
| BALANCE(extra) | 6 | 34 | 0 |

## Role x body: all-law pass / cells (per-law passes in summary.json)

| role | darkness_v1.7e | manny_v2 |
|---|---|---|
| block | 1/3 | 0/3 |
| guard | 0/3 | 0/3 |
| kick | 0/4 | 0/4 |
| straight | 0/4 | 0/4 |
| type:acrobatic | 0/2 | 0/2 |
| type:dash | 0/2 | 0/2 |
| type:dodge | 0/2 | 0/2 |

## Move x body

| clip | role | darkness_v1.7e | manny_v2 |
|---|---|---|---|
| anime_ref_krillin_vs_beerus_fighter_a_0034_punch | straight | FAIL:JOINT-01+SLIDE-01+POP-01+MOVE-01 | FAIL:JOINT-01+SLIDE-01+POP-01+ACC-01+MOVE-01 |
| anime_ref_krillin_vs_beerus_fighter_a_0157_stance | guard | FAIL:SLIDE-01+MOVE-01 | FAIL:JOINT-01+SLIDE-01+MOVE-01 |
| anime_ref_krillin_vs_beerus_fighter_a_0162_kick | kick | FAIL:JOINT-01+SLIDE-01+POP-01+AIR-01+MOVE-01 | FAIL:MOVE-01 |
| anime_ref_krillin_vs_beerus_fighter_b_0119_dash | type:dash | FAIL:JOINT-01+SLIDE-01+AIR-01 NR:MOVE-01 | FAIL:JOINT-01+SLIDE-01+POP-01 NR:MOVE-01 |
| keyframes_proc_chibi_block_high | block | PASS | FAIL:JOINT-01 |
| kimodo_backstep_out_of_range_s1 | type:dodge | FAIL:SLIDE-01 NR:MOVE-01 | FAIL:SLIDE-01 NR:MOVE-01 |
| kimodo_cartwheel_s3 | type:acrobatic | FAIL:JOINT-01+SLIDE-01+POP-01+AIR-01 NR:MOVE-01 | FAIL:JOINT-01+SLIDE-01+POP-01+AIR-01 NR:MOVE-01 |
| kimodo_kick_540_s2 | kick | FAIL:JOINT-01+SLIDE-01+AIR-01+MOVE-01 | FAIL:JOINT-01+SLIDE-01+ACC-01 |
| kimodo_mid_block_left_kf_s3 | block | FAIL:SLIDE-01 | FAIL:SLIDE-01 |
| kimodo_slide_stop_s2 | guard | FAIL:JOINT-01+SLIDE-01+POP-01+AIR-01+MOVE-01 | FAIL:JOINT-01+SLIDE-01+POP-01+MOVE-01 |
| kimodo_tornado_kick_kf_s3 | kick | FAIL:JOINT-01+SLIDE-01+POP-01+AIR-01+MOVE-01 | FAIL:JOINT-01+SLIDE-01+POP-01+ACC-01+AIR-01+MOVE-01 |
| kimodo_wall_kick_off_s3 | type:acrobatic | FAIL:JOINT-01+SLIDE-01+AIR-01 NR:MOVE-01 | FAIL:JOINT-01+SLIDE-01+POP-01+ACC-01 NR:MOVE-01 |
| momask_block_low_s3 | block | FAIL:JOINT-01+SLIDE-01+POP-01+AIR-01 | FAIL:JOINT-01+SLIDE-01 |
| momask_dodge_sidestep_s3 | type:dodge | FAIL:JOINT-01+SLIDE-01+AIR-01 NR:MOVE-01 | FAIL:JOINT-01+SLIDE-01+AIR-01 NR:MOVE-01 |
| pexels_7777387_right_fighter_0111_punch | straight | FAIL:JOINT-01+SLIDE-01+POP-01+AIR-01+MOVE-01 | FAIL:JOINT-01+SLIDE-01+MOVE-01 |
| yt_eGzAuoBlktM_live_action_dbz_fanfilm_fighter_orange_0334_punch | straight | FAIL:JOINT-01+SLIDE-01+MOVE-01 | FAIL:JOINT-01+SLIDE-01+MOVE-01 |
| yt_eGzAuoBlktM_live_action_dbz_fanfilm_fighter_white_0108_dash | type:dash | FAIL:SLIDE-01+POP-01 NR:MOVE-01 | FAIL:SLIDE-01 NR:MOVE-01 |
| yt_eGzAuoBlktM_live_action_dbz_fanfilm_fighter_white_0183_guard | guard | FAIL:SLIDE-01+MOVE-01 | FAIL:SLIDE-01+AIR-01+MOVE-01 |
| yt_eGzAuoBlktM_live_action_dbz_fanfilm_fighter_white_0877_high_kick | kick | FAIL:JOINT-01+SLIDE-01+AIR-01+MOVE-01 | FAIL:JOINT-01+SLIDE-01+POP-01+AIR-01+MOVE-01 |
| yt_eGzAuoBlktM_live_action_dbz_fanfilm_fighter_white_0917_punch | straight | FAIL:JOINT-01+SLIDE-01+POP-01+AIR-01+MOVE-01 | FAIL:JOINT-01+SLIDE-01+MOVE-01 |

## Top failure causes per law

- **JOINT-01**: Right_ankle plantar x9, Left_ankle plantar x6, LeftLowerArm flex_over x3, Left_hip flex x3, Right_hip abd x3, Left_hip abd x1
- **SLIDE-01**: FOOT_SINK,FOOT_SLIDE x28, FOOT_SLIDE x7, FOOT_SINK x2
- **POP-01**: HEADPOP x14, POSE_POP,HEADPOP x2
- **ACC-01**: FRICTION x2, FALLS_FASTER_THAN_G x2
- **AIR-01**: AIRBORNE_ARC,NO_TAKEOFF_PUSH x9, NO_TAKEOFF_PUSH x7, AIRBORNE_ARC x1
- **JOINTS-FK-01**: none
- **BONE-01**: none
- **MOVE-01**: straight.not_extended x7, guard.elbow_out x6, guard.forearm_not_up x6, guard.wrist_below_chest x6, straight.not_aimed_at_target x4, kick.effector_outside_target_band x4
- **SPEED-01**: SPEED_LIMIT x1
- **SELF(extra)**: SELF_PENETRATION x18, LIMB_CROSS x12, LIMB_CROSS,SELF_PENETRATION x3
- **BALANCE(extra)**: OFF_BALANCE x34

## Top failure causes per body

- **darkness_v1.7e**: SLIDE-01 FOOT_SINK,FOOT_SLIDE x17, POP-01 HEADPOP x9, AIR-01 AIRBORNE_ARC,NO_TAKEOFF_PUSH x7, AIR-01 NO_TAKEOFF_PUSH x4, JOINT-01 Left_hip flex x3, MOVE-01 guard.elbow_out,guard.forearm_not_up,guard.wrist_below_chest x3
- **manny_v2**: SLIDE-01 FOOT_SINK,FOOT_SLIDE x11, JOINT-01 Right_ankle plantar x7, SLIDE-01 FOOT_SLIDE x5, POP-01 HEADPOP x5, MOVE-01 straight.not_extended x3, JOINT-01 Left_ankle plantar x3

## NOT_RUN

- MOVE-01: no MOVE-01 rule for label 'dash' / type 'dash' x4
- MOVE-01: no MOVE-01 rule for label 'dodge' / type 'dodge' x4
- MOVE-01: no MOVE-01 rule for label 'acrobatic' / type 'acrobatic' x4

## Generalises (all laws PASS on every body, no borrowed cell)

- none

## One body short

- `keyframes_proc_chibi_block_high` fails on manny_v2

## MOVE-IDENTITY: rename table (claimed -> measured; measure only, nothing relabelled)

Rules provisional (identity.config.json). holds = the claimed family's rule passes on that body (- = no rule for the label / kick: raw, verdict TBD v48).

| clip | claimed | measured (consensus) | holds @ darkness_v1.7e | holds @ manny_v2 | evidence (darkness_v1.7e) |
|---|---|---|---|---|---|
| anime_ref_krillin_vs_beerus_fighter_a_0034_punch | punch | swing+palm | NO | NO | straight 0.34 dev 36.4 cm (lat -13.5 / vert -4.5) arc 18.3 cm vfrac 0.934 ext 0.93 RLowerArm 137.3 deg deliver 7 f peakv -1 f roll 109.1 deg chain pelvis < chest < mid fist NOT_RUN |
| anime_ref_krillin_vs_beerus_fighter_a_0162_kick | kick | raw (kick) | - | - | straight 0.21 dev 12.0 cm (lat 3.2 / vert -10.0) arc 4.2 cm vfrac 0.307 ext 0.96 LLowerLeg 145.3 deg deliver 8 f peakv +0 f roll 78.4 deg chain mid < pelvis < chest fist NOT_RUN |
| kimodo_kick_540_s2 | spinning_kick | raw (kick) | - | - | straight -1.00 dev None cm (lat None / vert None) arc None cm vfrac None ext 0.92 RLowerLeg 132.5 deg deliver 0 f peakv +3 f roll 77.1 deg chain mid < pelvis < chest fist NOT_RUN |
| kimodo_tornado_kick_kf_s3 | spinning_kick | raw (kick) | - | - | straight 1.00 dev 1.4 cm (lat 1.0 / vert 0.1) arc 1.0 cm vfrac 0.343 ext 0.76 RLowerLeg 98.7 deg deliver 3 f peakv -1 f roll 76.4 deg chain pelvis < chest < mid fist NOT_RUN |
| pexels_7777387_right_fighter_0111_punch | punch | swing+palm | NO | NO | straight 0.08 dev 13.0 cm (lat -12.9 / vert 0.5) arc 12.9 cm vfrac 0.984 ext 0.88 LLowerArm 122.0 deg deliver 19 f peakv -18 f roll 110.7 deg chain pelvis < chest < mid fist NOT_RUN |
| yt_eGzAuoBlktM_live_action_dbz_fanfilm_fighter_orange_0334_punch | punch | swing+palm | NO | NO | straight 0.36 dev 23.1 cm (lat 2.0 / vert -20.1) arc 2.3 cm vfrac 0.205 ext 0.54 RLowerArm 64.6 deg deliver 9 f peakv -7 f roll 93.4 deg chain pelvis < chest < mid fist NOT_RUN |
| yt_eGzAuoBlktM_live_action_dbz_fanfilm_fighter_white_0877_high_kick | high_kick | raw (kick) | - | - | straight 0.40 dev 1.5 cm (lat -0.9 / vert 1.2) arc 0.9 cm vfrac 0.416 ext 0.70 RLowerLeg 88.8 deg deliver 6 f peakv -5 f roll 138.9 deg chain pelvis < chest < mid fist NOT_RUN |
| yt_eGzAuoBlktM_live_action_dbz_fanfilm_fighter_white_0917_punch | punch | unclassified+palm | - | NO | chamber == impact on this body: no delivery path to classify |

Identity NOT_RUN reasons: no effector / impact frame in the catalogue for this clip x24, chamber == impact on this body: no delivery path to classify x1
