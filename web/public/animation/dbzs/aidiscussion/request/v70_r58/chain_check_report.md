# v67 chain check (M2b order foot->pelvis->chest->arm, M6 weight), pose-solver

onsets = frames relative to the launch start (foot/pelvis/chest/arm; '-' = that channel does not move); weight = lead-foot share at load start -> impact

| spec | strike | H F P C W | run | onsets f/p/c/a | drive | weight | M2b | M6 |
|---|---|---|---|---|---|---|---|---|
| air\air_knee.json | air_knee | ..P.. | 1231_180545 | -/-/-/-1 | L | [0.954, 0.246] | PASS | n/a (airborne: no support) |
| air\air_straight.json | jab_lead | ..PC. | 1231_171947 | -/1/1/2 | R | [0.954, 0.945] | PASS | n/a (airborne: no support) |
| air\axe_kick_air.json | axe_kick_air | ..... | 1231_182631 | -/-/-/-1 | L | [0.954, 0.831] | PASS | n/a (airborne: no support) |
| air\spin_back_kick_air.json | spin_back_kick_air | ..... | 1231_175647 | 0/0/0/1 | L | [0.954, 1.241] | PASS | n/a (airborne: no support) |
| cast\cast_palm_extend.json | cast_palm_R | ..PC. | 1231_183752 |  |  |  | n/a | n/a |
| kicks_v51\front_kick.json | front_kick | ....W | 1231_121323 | -/-/-/-1 | L | [0.417, 1.054] | PASS | PASS |
| kicks_v51\front_kick_pitch_ground.json | front_kick | ....W | 1231_175718 | -/-/-/-1 | L | [0.417, 1.014] | PASS | PASS |
| kicks_v51\jump_kick.json | jump_front_kick | ..... | 1231_163912 | -1/-/-/-1 | L | [0.417, 0.835] | PASS | PASS |
| knee\knee_strike.json | knee_strike | ..... | 1231_175517 | -/-/-/-1 | L | [0.417, 1.359] | PASS | PASS |
| merged_v50\combo_jab_LRLRL.json | j1_L | ..PC. | 1231_131956 | -/1/1/2 | R | [0.417, 0.42] | PASS | n/a (planted) |
| merged_v50\combo_jab_LRLRL.json | j2_R | H.PC. | 1231_131956 | -/1/1/2 | R | [0.42, 0.413] | PASS | FAIL |
| merged_v50\combo_jab_LRLRL.json | j3_L | ..PC. | 1231_131956 | -/0/1/2 | R | [0.413, 0.42] | PASS | n/a (planted) |
| merged_v50\combo_jab_LRLRL.json | j4_R | H.PC. | 1231_131956 | -/1/1/2 | R | [0.42, 0.413] | PASS | FAIL |
| merged_v50\combo_jab_LRLRL.json | j5_L | ..PC. | 1231_131956 | -/0/1/2 | R | [0.413, 0.42] | PASS | n/a (planted) |
| merged_v50\cross_grok.json | cross | HFPCW | 1231_110007 | 1/0/2/2 | R | [0.417, 0.717] | FAIL | PASS |
| merged_v50\hook_lead.json | hook_lead | HFPCW | 1231_110133 | 1/0/0/-1 | L | [0.417, 0.377] | FAIL | FAIL |
| merged_v50\jab_lead.json | jab_lead | ..PC. | 1231_131756 | -/1/1/2 | R | [0.493, 0.496] | PASS | n/a (planted) |
| merged_v50\jab_rear.json | jab_rear | H.PC. | 1231_105817 | -/1/1/2 | R | [0.417, 0.413] | PASS | FAIL |
| merged_v50\overhand_rear.json | overhand_rear | HFPCW | 1231_110513 | 1/1/1/2 | R | [0.417, 0.485] | PASS | PASS |
| merged_v50\spinning_back_elbow.json | spinning_back_elbow | H.... | 1231_111011 | 4/4/4/-1 | R | [0.417, 0.407] | FAIL | FAIL |
| merged_v50\uppercut_rear.json | uppercut_rear | HFPCW | 1231_154620 | 1/1/1/-1 | R | [0.417, 0.407] | FAIL | FAIL |
| neco_combo\combo6_partial.json | p1_L | ..PC. | 1231_112903 | -/1/1/2 | R | [0.493, 0.496] | PASS | n/a (planted) |
| neco_combo\combo6_partial.json | p2_R | HFPCW | 1231_112903 | 1/1/1/2 | R | [0.496, 0.56] | PASS | PASS |
| neco_combo\combo6_partial.json | p3_L | ..PC. | 1231_112903 | 0/0/0/2 | R | [0.56, 0.496] | PASS | n/a (planted) |
| neco_combo\combo6_partial.json | p4_R | HFPCW | 1231_112903 | 1/1/1/2 | R | [0.496, 0.56] | PASS | PASS |
| neco_combo\combo6_partial.json | p5_L | ..PC. | 1231_112903 | 0/0/0/2 | R | [0.56, 0.496] | PASS | n/a (planted) |
| neco_combo\combo6_partial.json | p6_R_cross | HFPCW | 1231_112903 | 1/1/1/2 | R | [0.496, 0.519] | PASS | FAIL |
| pair\clash_fist.json | clash | HFPCW | 1231_152717 | 1/0/2/2 | R | [0.417, 0.526] | FAIL | PASS |
| pair\double_punch_cross_counter.json | cross_counter | HFPCW | 1231_154221 | 1/0/2/2 | R | [0.417, 0.526] | FAIL | PASS |
| provisional_v0\combo_LRLRL.json | j1_L | ..PCW |  |  |  |  | no run | n/a |
| provisional_v0\combo_LRLRL.json | j2_R | H.PCW |  |  |  |  | no run | n/a |
| provisional_v0\combo_LRLRL.json | j3_L | ..PCW |  |  |  |  | no run | n/a |
| provisional_v0\combo_LRLRL.json | j4_R | H.PCW |  |  |  |  | no run | n/a |
| provisional_v0\combo_LRLRL.json | j5_L | ..PCW |  |  |  |  | no run | n/a |
| provisional_v0\cross_R.json | cross | HFPCW | 1231_094335 | 1/1/2/2 | R | [0.487, 0.541] | PASS | PASS |
| provisional_v0\hook_L.json | hook | HFPCW |  |  |  |  | no run | n/a |
| provisional_v0\jab_L.json | jab | H.PCW | 1231_093811 | -/1/2/2 | R | [0.487, 0.538] | PASS | PASS |
| provisional_v0\jab_R.json | jab | H.PCW | 1231_094101 | -/1/2/2 | R | [0.513, 0.462] | PASS | FAIL |
| provisional_v0\overhand_R.json | overhand | HFPCW |  |  |  |  | no run | n/a |
| provisional_v0\spin_elbow_R.json | spin_elbow | H...W |  |  |  |  | no run | n/a |
| provisional_v0\uppercut_R.json | uppercut | HFPCW |  |  |  |  | no run | n/a |
| v2\combo_flurry.json | f1_L | ..PC. | 1231_151914 | -/1/1/1 | R | [0.417, 0.419] | PASS | n/a (planted) |
| v2\combo_flurry.json | f2_R | H.PC. | 1231_151914 | -/-1/-1/1 | R | [0.419, 0.415] | PASS | FAIL |
| v2\combo_flurry.json | f3_L | ..PC. | 1231_151914 | -/-1/-1/1 | R | [0.415, 0.419] | PASS | n/a (planted) |
| v2\combo_flurry.json | f4_R | H.PC. | 1231_151914 | -/-1/-1/1 | R | [0.419, 0.415] | PASS | FAIL |
| v2\combo_flurry.json | f5_L | ..PC. | 1231_151914 | -/-1/-1/1 | R | [0.415, 0.419] | PASS | n/a (planted) |
| v2\combo_flurry.json | f6_R | H.PC. | 1231_151914 | -/-1/-1/1 | R | [0.419, 0.415] | PASS | FAIL |
| v2\combo_flurry_defended.json | f1_L | ..PC. | 1231_173508 | -/1/1/1 | R | [0.417, 0.419] | PASS | n/a (planted) |
| v2\combo_flurry_defended.json | f2_R | H.PC. | 1231_173508 | -/-1/-1/1 | R | [0.417, 0.415] | PASS | FAIL |
| v2\combo_flurry_defended.json | f3_L | ..PC. | 1231_173508 | -/-1/-1/1 | R | [0.417, 0.419] | PASS | n/a (planted) |
| v2\combo_flurry_defended.json | f4_R | H.PC. | 1231_173508 | -/-1/-1/1 | R | [0.417, 0.415] | PASS | FAIL |
| v2\combo_flurry_defended.json | f5_L | ..PC. | 1231_173508 | -/-1/-1/1 | R | [0.417, 0.419] | PASS | n/a (planted) |
| v2\combo_flurry_defended.json | f6_R | H.PC. | 1231_173508 | -/-1/-1/1 | R | [0.417, 0.415] | PASS | FAIL |
| v2\cross_miss_past.json | cross | HFPCW | 1231_152313 | 1/0/2/2 | R | [0.417, 0.717] | FAIL | PASS |
| v2\guard_block_body.json | jab_blocked | ..PC. | 1231_182842 | -/1/1/2 | R | [0.493, 0.496] | PASS | n/a (planted) |
| v2\guard_block_hook.json | hook_lead | HFPCW | 1231_182438 | 1/0/0/-1 | L | [0.417, 0.377] | FAIL | FAIL |
| v2\guard_block_jab.json | jab_blocked | ..PC. | 1231_153016 | -/1/1/2 | R | [0.493, 0.496] | PASS | n/a (planted) |
| v2\guard_block_late.json | jab_blocked | ..PC. | 1231_182903 | -/1/1/2 | R | [0.493, 0.496] | PASS | n/a (planted) |
| v2\guard_parry_jab.json | jab_parried | ..PC. | 1231_161350 | -/1/1/2 | R | [0.493, 0.496] | PASS | n/a (planted) |
| v2\guard_parry_slip_v3.json | jab_parried_v3 | ..PC. | 1231_164439 | -/1/1/2 | R | [0.493, 0.496] | PASS | n/a (planted) |
| v2\guard_parry_v3.json | jab_parried_v3 | ..PC. | 1231_163515 | -/1/1/2 | R | [0.493, 0.496] | PASS | n/a (planted) |
| v2\jab_lead_miss_short.json | jab_lead | ..PC. | 1231_152243 | -/1/1/2 | R | [0.493, 0.496] | PASS | n/a (planted) |
| v2\kick_push_driven_back.json | front_kick | ....W | 1231_165644 | -/-/-/-1 | L | [0.417, 1.057] | PASS | PASS |
| v2\lunge_straight.json | lunge_straight | ..PCW | 1231_151914 | 2/3/4/3 | R | [0.417, 0.521] | FAIL | PASS |
| v2\slap_backhand.json | slap_backhand | H.PC. | 1231_155126 | -/-1/-1/-1 | R | [0.417, 0.41] | PASS | FAIL |
| v2\slap_forward.json | slap_forward | HFPCW | 1231_155026 | 1/0/0/-1 | L | [0.417, 0.377] | FAIL | FAIL |
| v2\strike_feint.json | feint_jab | ..PCW | 1231_182633 |  |  |  | n/a | n/a |
