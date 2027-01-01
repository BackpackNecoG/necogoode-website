# dark_shadow_90s_r8 seg2 (generic): escalation, the air exchange, the hard trade, the DOUBLE PUNCH

Generic (style-free) fight script written by the action director. Source: `10_generic.json` (scene `dark_shadow_90s_r8.seg2`). Camera, lighting, pace, hit-stop and effects are the STYLER's; every contact below names only its contact type.

**Story beat:** Escalation: S finds her rhythm (cross, jab, hook; D reads the hook late and it lands), D answers inside; S's combo, D's side-step and counter, S slips into range. D breaks off; S leaps after her and they trade at height until S's push kick lands. On landing: the HARD TRADE, three landed each way. Both reel apart and load (BUILD-UP); both dash in and the DOUBLE PUNCH lands on both jaws at once; both reel, staggered.

**Start:** D guard (20, -1.3) yaw 180; S guard (20, -0.6) yaw 0
**End (contract):** D staggered (20, -2.0) yaw 180; S staggered (20, -0.7) yaw 0. Dry-plan end: {'D': {'planned_y': -1.88, 'contract_y': -2.0, 'off_m': 0.12}, 'S': {'planned_y': -0.68, 'contract_y': -0.7, 'off_m': 0.02}}.

**Structure:** buildups f258-330 (they separate and oppose: S circles, D cuts the angle; D sinks low with her weight back, S rocks back then creeps in (the load); offset timing); exchanges f0-134, f134-212, f212-258, f330-360; held beats none.

**Sheet-side self-measures (the reviewer scores independently):** strikes/s in exchanges 1.83 (22 strikes in 12.0 s); longest idle per fighter {'D': 5, 'S': 3} f; both-idle 0.007; relevant-response coverage 0.802; median response lag 1 f; clean hits ['s_hk1', 's_a3', 's_t1', 'd_t1', 's_t2', 'd_t2', 's_t3', 'd_t3'] (38%).

## I1 S finds her rhythm; the hook lands on D's late read (segment 0.00-1.62 s (f0-39))
- **Where:** D y -1.30 -> -1.22 m on the fight line (dry plan), facing the opponent (+y); S y -0.60 -> -0.81 m on the fight line (dry plan), facing the opponent (-y); 0.7 m apart.
- **Attacker (S):** S: jab, cross, lead hook in one rhythm. Beats: s_j1 punch.rear_straight.jab_v1 -> miss f0-10; s_cr1 punch.rear_straight.cross_v1 -> miss f10-24; s_hk1 punch.lead_hook_v1 -> land f24-38; s_j1_ft footwork.shuffle_v2 {"dist_m": 0.1, "dir": "forward", "step_f": 6, "around": "D"} f0-8; s_cr1_ft footwork.circle_v2 {"angle_deg": 10, "dir": "left", "around": "D"} f10-18; s_hk1_ft footwork.shuffle_v2 {"dist_m": 0.1, "dir": "forward", "step_f": 6, "around": "D"} f24-32.
- **Defender (D):** D slips and turns off the jab, slips the cross while circling, reads the hook late and slips INTO it. Beats: d_b1 head.slip_R [responds to s_j1: slip] f1-9; d_ci0 footwork.circle_v2 {"angle_deg": 10, "dir": "left", "around": "S"} [responds to s_j1: sidestep] f0-10; d_sl1 head.slip_L [responds to s_cr1: slip] f11-19; d_ci1 footwork.circle_v2 {"angle_deg": 15, "dir": "left", "around": "S"} [responds to s_cr1: sidestep] f10-24; d_b2 head.slip_R [responds to s_hk1: slip FAILED] f25-31; d_rx1 face.reaction.straight f31-39.
- **Expected:** s_j1 miss; s_cr1 miss; s_hk1 land (CLEAN: D reads the hook late: her weight is still on the circling step and she slips INTO the hook's path). Contact: s_j1: no contact, clearance >= 5 cm (evaded); s_cr1: no contact, clearance >= 5 cm (evaded); s_hk1: on the jaw, contact type hit (f31).
- **Reaction:** D's head turns with the hook.
- **After:** D y -1.22 (dry plan), active; S y -0.81 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I2 D answers; S's uppercut leaned off (segment 1.58-2.75 s (f38-66))
- **Where:** D y -1.22 -> -1.36 m on the fight line (dry plan), facing the opponent (+y); S y -0.81 -> -0.94 m on the fight line (dry plan), facing the opponent (-y); 0.41 m apart.
- **Attacker (D):** D: the cross at once; S: the uppercut under it. Beats: d_cr1 punch.rear_straight.cross_v1 -> miss [responds to s_hk1: counter] f38-52; d_lb1 dodge.lean_back [responds to s_up1: lean] f53-63; d_bk1 footwork.step_back_v2 {"dist_m": 0.15, "around": "S"} [responds to s_up1: step_back] f56-64; d_cr1_ft footwork.circle_v2 {"angle_deg": 10, "dir": "right", "around": "S"} f38-46.
- **Defender (S):** S weaves the cross and circles off it; D leans off the uppercut (launched inside the cross's recovery) and drifts a half step. Beats: s_b1 head.weave [responds to d_cr1: weave] f39-49; s_ci0 footwork.circle_v2 {"angle_deg": 15, "dir": "left", "around": "D"} [responds to d_cr1: sidestep] f38-48; s_up1 punch.rear_uppercut_v1 -> miss f52-66; s_up1_ft footwork.circle_v2 {"angle_deg": 10, "dir": "left", "around": "D"} f52-60.
- **Expected:** d_cr1 miss; s_up1 miss. Contact: d_cr1: no contact, clearance >= 5 cm (evaded); s_up1: no contact, clearance >= 5 cm (evaded).
- **Reaction:** S weaves the cross and circles off it; D leans off the uppercut (launched inside the cross's recovery) and drifts a half step.
- **After:** D y -1.36 (dry plan), active; S y -0.94 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I3 S's combo side-stepped; D's counter slipped as S steps in (segment 2.75-4.00 s (f66-96))
- **Where:** D y -1.36 -> -1.57 m on the fight line (dry plan), facing the opponent (+y); S y -0.94 -> -1.12 m on the fight line (dry plan), facing the opponent (-y); 0.42 m apart.
- **Attacker (S):** S: L-R-L; D: the cross off the side-step angle. Beats: s_co1 combo.jab_alternating_5_v1 {"pattern": "LRL"} -> block f66-86; s_sl1 head.slip_R [responds to d_cr2: slip] f83-91; s_sh1 footwork.shuffle_v2 {"dist_m": 0.3, "dir": "forward", "around": "D"} f86-96; s_co1_ft footwork.circle_v2 {"angle_deg": 15, "dir": "right", "around": "D"} f66-78.
- **Defender (D):** D covers jab 1 and exits; S slips the cross and the slip carries her into range. Beats: d_b3 guard.block_high_v1 (runs clip:kimodo_block_high_s1, labelled) [responds to s_co1: block] f66-74; d_ss1 footwork.sidestep_v2 {"dist_m": 0.4, "dir": "right", "around": "S"} [responds to s_co1: sidestep] f74-82; d_cr2 punch.rear_straight.cross_v1 -> miss [responds to s_co1: counter] f82-96; d_cr2_ft footwork.circle_v2 {"angle_deg": 10, "dir": "left", "around": "S"} f82-90.
- **Expected:** s_co1 block; d_cr2 miss. Contact: s_co1: on the guard forearm, contact type block (f70), no head/body contact; d_cr2: no contact, clearance >= 5 cm (evaded).
- **Reaction:** D covers jab 1 and exits; S slips the cross and the slip carries her into range.
- **After:** D y -1.57 (dry plan), active; S y -1.12 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I4 S's cross and hook; D's uppercut out of the bob (segment 4.00-5.58 s (f96-134))
- **Where:** D y -1.57 -> -1.53 m on the fight line (dry plan), facing the opponent (+y); S y -1.12 -> -1.08 m on the fight line (dry plan), facing the opponent (-y); 0.45 m apart.
- **Attacker (S):** S: cross, hook; D: the uppercut out of the bob. Beats: s_cr2 punch.rear_straight.cross_v1 -> miss f96-110; s_hk2 punch.lead_hook_v1 -> miss f110-124; s_bl1 dodge.lean_back [responds to d_up1: lean] f121-131; s_bk9 footwork.step_back_v2 {"dist_m": 0.1, "around": "D"} [responds to d_up1: step_back] f124-134; s_cr2_ft footwork.shuffle_v2 {"dist_m": 0.1, "dir": "forward", "step_f": 6, "around": "D"} f96-104; s_hk2_ft footwork.circle_v2 {"angle_deg": 10, "dir": "right", "around": "D"} f110-118.
- **Defender (D):** D slips the cross and side-steps out, bobs and rolls round the hook; S leans off the uppercut and gives a half step. Beats: d_b4 head.slip_L [responds to s_cr2: slip] f97-105; d_ss4 footwork.sidestep_v2 {"dist_m": 0.3, "dir": "left", "around": "S"} [responds to s_cr2: sidestep] f96-104; d_bob1 head.bob [responds to s_hk2: bob] f111-121; d_ci5 footwork.circle_v2 {"angle_deg": 15, "dir": "right", "around": "S"} [responds to s_hk2: sidestep] f110-120; d_up1 punch.rear_uppercut_v1 -> miss [responds to s_hk2: counter] f120-134; d_up1_ft footwork.circle_v2 {"angle_deg": 10, "dir": "left", "around": "S"} f120-128.
- **Expected:** s_cr2 miss; s_hk2 miss; d_up1 miss. Contact: s_cr2: no contact, clearance >= 5 cm (evaded); s_hk2: no contact, clearance >= 5 cm (evaded); d_up1: no contact, clearance >= 5 cm (evaded).
- **Reaction:** D slips the cross and side-steps out, bobs and rolls round the hook; S leans off the uppercut and gives a half step.
- **After:** D y -1.53 (dry plan), active; S y -1.08 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I5 the break-off and the leap (segment 5.58-8.17 s (f134-196))
- **Where:** D y -1.53 -> -2.21 m on the fight line (dry plan), facing the opponent (+y); S y -1.08 -> -1.71 m on the fight line (dry plan), facing the opponent (-y); 0.45 m apart.
- **Attacker (S):** S jabs at the break-off, then leaps after her and closes at height. Beats: s_j0 punch.lead_straight.jab_v1 -> miss f134-144; s_fly air.flight_v1 {"height_m": 1.0, "rise_f": 8} f146-196; s_adash air.dash_v1 {"stop_at": "opponent"} f146-156; s_j0_ft footwork.shuffle_v2 {"dist_m": 0.1, "dir": "forward", "step_f": 6, "around": "D"} f134-142.
- **Defender (D):** D breaks off (the jab falls short), turns and meets her in the air. Beats: d_run1 locomotion.run_back_v1 {"dist_m": 0.8, "opponent": "S"} [responds to s_j0: step_back] f134-146; d_fly air.flight_v1 {"height_m": 1.0, "rise_f": 6} f148-194; d_ci2 footwork.circle_v2 {"angle_deg": 10, "dir": "right", "around": "S"} f146-156.
- **Expected:** s_j0 miss. Contact: s_j0: no contact, clearance >= 5 cm (evaded).
- **Reaction:** D breaks off (the jab falls short), turns and meets her in the air.
- **After:** D y -2.21 (dry plan), active; S y -1.71 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I6 the AIR EXCHANGE; S's push kick lands (segment 6.50-8.75 s (f156-210))
- **Where:** D y -2.21 -> -2.21 m on the fight line (dry plan), facing the opponent (+y); S y -1.71 -> -1.71 m on the fight line (dry plan), facing the opponent (-y); 0.5 m apart.
- **Attacker (S):** S: jab, cross, then the push kick at height. Beats: s_a1 punch.lead_straight.jab_v1 -> miss f156-166; s_a2 punch.rear_straight.cross_v1 -> miss f166-180; s_asl1 head.slip_R [responds to d_a1: slip] f173-181; s_a3 kick.front_push_v1 -> land f186-198; s_land air.land_recover_v1 f198-210.
- **Defender (D):** D slips at height twice (legs split under her), counters with a hook that S slips; she tries to lean off the kick but it lands as the hook returns. Beats: d_ab1 head.slip_L [responds to s_a1: slip] f157-165; d_asl1 head.slip_L [responds to s_a2: slip] f167-175; d_apose air.pose_v1 {"style": "split_guard", "elev_m": 1.0} f166-172; d_a1 punch.lead_hook_v1 -> miss [responds to s_a2: counter] f172-186; d_abl1 dodge.lean_back [responds to s_a3: lean FAILED] f187-192; d_land air.land_recover_v1 f198-210.
- **Expected:** s_a1 miss; s_a2 miss; d_a1 miss; s_a3 land (CLEAN: her hook is still coming back across her body; she tries to lean away but the foot is already in). Contact: s_a1: no contact, clearance >= 5 cm (evaded); s_a2: no contact, clearance >= 5 cm (evaded); d_a1: no contact, clearance >= 5 cm (evaded); s_a3: on the stomach, contact type hit (f192).
- **Reaction:** D folds over the kick and lands bent over it; both land and rise to guard.
- **After:** D y -2.21 (dry plan), active; S y -1.71 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I7 the HARD TRADE (slugfest) (segment 8.83-10.79 s (f212-259))
- **Where:** D y -2.21 -> -2.44 m on the fight line (dry plan), facing the opponent (+y); S y -1.71 -> -1.65 m on the fight line (dry plan), facing the opponent (-y); 0.5 m apart.
- **Attacker (S):** S: a pressing jab, a hook out of the turn, the uppercut as she is driven back; D: a turning cross, the pressing hook, a last jab. Beats: s_t1 punch.lead_straight.jab_v1 -> land f212-222; s_fs1 head.slip_L [responds to d_t1: slip FAILED] f219-226; s_t2 punch.lead_hook_v1 -> land [responds to d_t1: counter] f226-240; s_trx1 face.reaction.straight f226-234; s_fs3 head.bob [responds to d_t2: bob FAILED] f234-239; s_drv1 move.slide_back_v1 {"dist_m": 0.2} f239-247; s_t3 punch.rear_uppercut_v1 -> land [responds to d_t2: counter] f240-254; s_trx2 face.reaction.straight f239-247; s_fs5 head.slip_R [responds to d_t3: slip FAILED] f247-251; s_trx3 face.reaction.straight f251-259; s_t1_ft footwork.circle_v2 {"angle_deg": 15, "dir": "left", "around": "D"} f212-220; s_t2_ft footwork.circle_v2 {"angle_deg": 15, "dir": "left", "around": "D"} f226-234; s_t3_ft footwork.circle_v2 {"angle_deg": 15, "dir": "right", "around": "D"} f240-248.
- **Defender (D):** each receiver is MOVED by the hit (gives ground, turns, is driven back) and fires back within a beat. Beats: d_rb1 head.slip_R [responds to s_t1: slip FAILED] f213-218; d_t1 punch.rear_straight.cross_v1 -> land [responds to s_t1: counter] f218-232; d_trx1 face.reaction.straight f218-226; d_fs2 head.slip_R [responds to s_t2: slip FAILED] f227-233; d_t2 punch.lead_hook_v1 -> land [responds to s_t2: counter] f232-246; d_trx2 face.reaction.straight f233-241; d_fs4 dodge.lean_back [responds to s_t3: lean FAILED] f241-248; d_t3 punch.lead_straight.jab_v1 -> land [responds to s_t3: counter] f246-256; d_drv1 move.slide_back_v1 {"dist_m": 0.2} f248-256; d_trx3 face.reaction.straight f248-256; d_t1_ft footwork.circle_v2 {"angle_deg": 12, "dir": "right", "around": "S"} f218-226; d_t2_ft footwork.shuffle_v2 {"dist_m": 0.15, "dir": "forward", "step_f": 6, "around": "S"} f232-240; d_t3_ft footwork.step_back_v2 {"dist_m": 0.1, "around": "S"} f246-252.
- **Expected:** s_t1 land (CLEAN: still rising from the landing: the slip is a beat late and the jab reaches); d_t1 land (CLEAN: still finishing her own jab: the slip is a beat late); s_t2 land (CLEAN: her cross is still out: she slips the wrong way, into the hook); d_t2 land (CLEAN: she starts to dip under it as her own hook returns: too late); s_t3 land (CLEAN: she leans back off the uppercut but is still coming forward off her hook); d_t3 land (CLEAN: driven back, the slip starts from a broken stance). Contact: s_t1: on the mouth_chin, contact type hit (f218); d_t1: on the mouth_chin, contact type hit (f226); s_t2: on the jaw, contact type hit (f233); d_t2: on the jaw, contact type hit (f239); s_t3: on the chin_under, contact type hit (f248); d_t3: on the mouth_chin, contact type hit (f251).
- **Reaction:** bodies move with every landed hit: steps back, turns, two drive-backs on planted feet.
- **After:** D y -2.44 (dry plan), active; S y -1.65 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I8 BUILD-UP: they oppose and load (segment 10.75-13.75 s (f258-330))
- **Where:** D y -2.44 -> -2.28 m on the fight line (dry plan), facing the opponent (+y); S y -1.65 -> -1.04 m on the fight line (dry plan), facing the opponent (-y); 0.79 m apart.
- **Attacker (D):** D gives ground, cuts the angle off, sinks low with her weight back, rises circling the other way. Beats: d_bk2 footwork.step_back_v2 {"dist_m": 0.4, "around": "S"} f258-268; d_cut1 footwork.sidestep_v2 {"dist_m": 0.4, "dir": "left", "around": "S"} f268-280; d_low1 posture.crouch_v3 {"depth": 0.35, "around": "S"} f280-296; d_ci4 footwork.circle_v2 {"angle_deg": 20, "dir": "left", "around": "S"} f296-330.
- **Defender (S):** S circles wide, rocks back, sinks low as D rises, creeps in loaded. Beats: s_ci2 footwork.circle_v2 {"angle_deg": 30, "dir": "right", "around": "D"} f258-282; s_bk1 footwork.step_back_v2 {"dist_m": 0.4, "around": "D"} f282-294; s_low1 posture.crouch_v3 {"depth": 0.3, "around": "D"} f294-308; s_sh2 footwork.shuffle_v2 {"dist_m": 0.2, "dir": "forward", "around": "D"} f308-330.
- **Expected:** none (footwork only: no contact but support/step on the floor). Contact: no body contact; feet = support/step contacts on the floor.
- **Reaction:** S circles wide, rocks back, sinks low as D rises, creeps in loaded.
- **After:** D y -2.28 (dry plan), active; S y -1.04 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I9 the DOUBLE PUNCH; both reel (segment 13.75-16.00 s (f330-384))
- **Where:** D y -2.28 -> -1.88 m on the fight line (dry plan), facing the opponent (+y); S y -1.04 -> -0.68 m on the fight line (dry plan), facing the opponent (-y); 1.24 m apart.
- **Attacker (D):** both dash in; both rear straights cross and land on both jaws at the same frame. Beats: d_dash1 locomotion.dash_v5 {"stop_at": "opponent"} f330-340; dbl pair.double_punch_cross_counter_v1 {"both_actors": true, "simultaneous": true, "meet": "jaw"} -> land f342-360; d_reel move.slide_back_v1 {"dist_m": 0.45} f353-368; d_stag react.stagger_recover_v1 (runs clip:kimodo_heavy_stagger_s1, labelled) f360-384.
- **Defender (S):** the same, mirrored. Beats: s_dash1 locomotion.dash_v5 {"stop_at": "opponent"} f330-342; dbl pair.double_punch_cross_counter_v1 {"both_actors": true, "simultaneous": true, "meet": "jaw"} -> land f342-360; s_reel move.slide_back_v1 {"dist_m": 0.45} f353-368; s_stag react.stagger_recover_v1 (runs clip:kimodo_heavy_stagger_s1, labelled) f360-384.
- **Expected:** dbl land. Contact: dbl: on the jaw, contact type hit (f353).
- **Reaction:** both driven back ~0.45 m on planted feet, heavily staggered.
- **After:** D y -1.88 (dry plan), active; S y -0.68 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

