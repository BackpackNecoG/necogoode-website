# dark_shadow_90s_r8 seg1 (generic): the read, the clash, the first exchanges

Generic (style-free) fight script written by the action director. Source: `10_generic.json` (scene `dark_shadow_90s_r8.seg1`). Camera, lighting, pace, hit-stop and effects are the STYLER's; every contact below names only its contact type.

**Story beat:** The read: both circle and close, then rush in and their fists CLASH. A running exchange in which every strike rides moving feet and every answer leaves the line: counters launched inside the other's recovery, a retreating jab, a level change, D's cross off the side-step lands clean, S's push kick falls short as D hops back out. S pursues; a circling trade swings them round (angle changes, a position swap and back), S's hook over D's whiffed cross lands; the trade goes on, in range.

**Start:** D guard (20, -4.0) yaw 180; S guard (20, 1.5) yaw 0
**End (contract):** D guard (20, -1.3) yaw 180; S guard (20, -0.6) yaw 0. Dry-plan end: {'D': {'planned_y': -1.4, 'contract_y': -1.3, 'off_m': 0.1}, 'S': {'planned_y': -0.55, 'contract_y': -0.6, 'off_m': 0.05}}.

**Structure:** buildups f0-48 (the read: both circle at distance, D sinks low and rises, both close a step and circle back; the clash follows within 24 f); exchanges f48-226, f258-372; held beats f226-258 (held beat: both circle wide (the pair swings round: a position swap), then S dashes in).

**Sheet-side self-measures (the reviewer scores independently):** strikes/s in exchanges 1.73 (21 strikes in 12.17 s); longest idle per fighter {'D': 2, 'S': 2} f; both-idle 0.0; relevant-response coverage 0.878; median response lag 1 f; clean hits ['d_cr1', 's_hk1'] (10%).

## I1 the read (BUILD-UP) (segment 0.00-2.00 s (f0-48))
- **Where:** D y -4.00 -> -4.33 m on the fight line (dry plan), facing the opponent (+y); S y +1.50 -> +0.87 m on the fight line (dry plan), facing the opponent (-y); 5.5 m apart.
- **Attacker (D):** D circles, sinks low (level change) and rises circling back. Beats: d_read1 footwork.circle_v2 {"angle_deg": 15, "dir": "left", "around": "S"} f0-16; d_read2 posture.crouch_v3 {"depth": 0.3, "around": "S"} f16-28; d_read3 footwork.circle_v2 {"angle_deg": 15, "dir": "right", "around": "S"} f28-48.
- **Defender (S):** S circles the same way, takes a step of ground, mirrors. Beats: s_read1 footwork.circle_v2 {"angle_deg": 15, "dir": "left", "around": "D"} f0-16; s_read2 footwork.shuffle_v2 {"dist_m": 0.3, "dir": "forward", "around": "D"} f16-30; s_read3 footwork.circle_v2 {"angle_deg": 15, "dir": "right", "around": "D"} f30-48.
- **Expected:** none (footwork only: no contact but support/step on the floor). Contact: no body contact; feet = support/step contacts on the floor.
- **Reaction:** S circles the same way, takes a step of ground, mirrors.
- **After:** D y -4.33 (dry plan), active; S y +0.87 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I2 the rush-in and the CLASH; the pair swings round (segment 2.00-3.67 s (f48-88))
- **Where:** D y -4.33 -> -0.30 m on the fight line (dry plan), facing the opponent (+y); S y +0.87 -> +0.14 m on the fight line (dry plan), facing the opponent (-y); 5.2 m apart.
- **Attacker (D):** both dash in; D a beat first; both rear straights meet fist to fist. Beats: d_dash1 locomotion.dash_v5 {"dist_m": 4.0} f48-62; clash1 pair.clash_fist_v1 {"both_actors": true, "meet": "fist"} -> clash f62-78; d_off1 footwork.circle_v2 {"angle_deg": 20, "dir": "left", "around": "S"} f78-88.
- **Defender (S):** the same; both spin off it onto a new angle. Beats: s_dash1 locomotion.dash_v5 {"stop_at": "opponent"} f48-62; clash1 pair.clash_fist_v1 {"both_actors": true, "meet": "fist"} -> clash f62-78; s_off1 footwork.circle_v2 {"angle_deg": 20, "dir": "left", "around": "D"} f78-88.
- **Expected:** clash1 clash. Contact: clash1: fist meets fist, contact type clash (f70), no body contact.
- **Reaction:** both arms jar back.
- **After:** D y -0.30 (dry plan), active; S y +0.14 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I3 S's cross on a step; D's counter hook inside it; S's uppercut inside that (segment 3.67-5.17 s (f88-124))
- **Where:** D y -0.30 -> -0.52 m on the fight line (dry plan), facing the opponent (+y); S y +0.14 -> -0.03 m on the fight line (dry plan), facing the opponent (-y); 0.44 m apart.
- **Attacker (S):** S: cross on a step in, then the uppercut out of the bob; D: the hook inside the cross's recovery. Beats: s_cr1 punch.rear_straight.cross_v1 -> miss f88-102; s_cr1_ft footwork.shuffle_v2 {"dist_m": 0.2, "dir": "forward", "step_f": 6, "around": "D"} f88-96; s_bob1 head.bob [responds to d_hk1: bob] f99-109; s_ci1 footwork.circle_v2 {"angle_deg": 15, "dir": "right", "around": "D"} [responds to d_hk1: sidestep] f102-110; s_up1 punch.rear_uppercut_v1 -> block [responds to d_hk1: counter] f110-124; s_up1_ft footwork.circle_v2 {"angle_deg": 10, "dir": "right", "around": "D"} f110-118.
- **Defender (D):** D slips AND side-steps; S bobs and rolls round the hook; D closes her elbows on the uppercut. Beats: d_sl1 head.slip_L [responds to s_cr1: slip] f89-97; d_ss1 footwork.sidestep_v2 {"dist_m": 0.35, "dir": "right", "around": "S"} [responds to s_cr1: sidestep] f88-96; d_hk1 punch.lead_hook_v1 -> miss [responds to s_cr1: counter] f98-112; d_hk1_ft footwork.circle_v2 {"angle_deg": 12, "dir": "left", "around": "S"} f98-106; d_bl1 guard.block_low_v1 (runs clip:kimodo_block_low_s1, labelled) [responds to s_up1: block] f112-124.
- **Expected:** s_cr1 miss; d_hk1 miss; s_up1 block. Contact: s_cr1: no contact, clearance >= 5 cm (evaded); d_hk1: no contact, clearance >= 5 cm (evaded); s_up1: on the guard forearm, contact type block (f118), no head/body contact.
- **Reaction:** D slips AND side-steps; S bobs and rolls round the hook; D closes her elbows on the uppercut.
- **After:** D y -0.52 (dry plan), active; S y -0.03 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I4 D's retreating jab; S's chasing cross weaved; D's uppercut inside it (segment 5.17-6.58 s (f124-158))
- **Where:** D y -0.52 -> -0.70 m on the fight line (dry plan), facing the opponent (+y); S y -0.03 -> -0.06 m on the fight line (dry plan), facing the opponent (-y); 0.49 m apart.
- **Attacker (D):** D: a jab stepping BACK, then the uppercut; S: the cross chasing on a step. Beats: d_j1 punch.lead_straight.jab_v1 -> miss f124-134; d_j1_ft footwork.step_back_v2 {"dist_m": 0.2, "around": "S"} f124-132; d_wv1 head.weave [responds to s_cr2: weave] f135-145; d_ci1 footwork.circle_v2 {"angle_deg": 20, "dir": "left", "around": "S"} [responds to s_cr2: sidestep] f134-144; d_up1 punch.rear_uppercut_v1 -> miss [responds to s_cr2: counter] f144-158; d_up1_ft footwork.circle_v2 {"angle_deg": 10, "dir": "right", "around": "S"} f144-152.
- **Defender (S):** S slips and circles; D weaves and circles away; S leans off the uppercut and gives a half step. Beats: s_sl1 head.slip_R [responds to d_j1: slip] f125-133; s_ci2 footwork.circle_v2 {"angle_deg": 20, "dir": "left", "around": "D"} [responds to d_j1: sidestep] f124-134; s_cr2 punch.rear_straight.cross_v1 -> miss f134-148; s_cr2_ft footwork.shuffle_v2 {"dist_m": 0.2, "dir": "forward", "step_f": 6, "around": "D"} f134-142; s_lb1 dodge.lean_back [responds to d_up1: lean] f145-155; s_bk1 footwork.step_back_v2 {"dist_m": 0.15, "around": "D"} [responds to d_up1: step_back] f148-156.
- **Expected:** d_j1 miss; s_cr2 miss; d_up1 miss. Contact: d_j1: no contact, clearance >= 5 cm (evaded); s_cr2: no contact, clearance >= 5 cm (evaded); d_up1: no contact, clearance >= 5 cm (evaded).
- **Reaction:** S slips and circles; D weaves and circles away; S leans off the uppercut and gives a half step.
- **After:** D y -0.70 (dry plan), active; S y -0.06 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I5 S's level-change body shot; D's circling combo; S's cross back in; D's cross lands CLEAN (segment 6.58-8.92 s (f158-214))
- **Where:** D y -0.70 -> -0.86 m on the fight line (dry plan), facing the opponent (+y); S y -0.06 -> -0.21 m on the fight line (dry plan), facing the opponent (-y); 0.64 m apart.
- **Attacker (S):** S: drops and drives a cross to the body, then a cross back in; D: an L-R-L while circling, then the cross off the side-step. Beats: s_bd1 punch.rear_straight.cross_v1 -> block f158-172; s_bd1_ft footwork.shuffle_v2 {"dist_m": 0.15, "dir": "forward", "step_f": 6, "around": "D"} f158-166; s_b1 guard.block_high_v1 (runs clip:kimodo_block_high_s1, labelled) [responds to d_co1: block] f172-180; s_ss1 footwork.sidestep_v2 {"dist_m": 0.35, "dir": "left", "around": "D"} [responds to d_co1: sidestep] f180-188; s_cr3 punch.rear_straight.cross_v1 -> miss [responds to d_co1: counter] f188-202; s_cr3_ft footwork.shuffle_v2 {"dist_m": 0.15, "dir": "forward", "step_f": 6, "around": "D"} f188-196; s_sl2 head.slip_L [responds to d_cr1: slip FAILED] f199-206; s_bk2 footwork.step_back_v2 {"dist_m": 0.3, "around": "D"} [responds to d_cr1: step_back] f202-210; s_rx1 face.reaction.straight f206-214.
- **Defender (D):** D blocks low; S covers jab 1 and steps out; D slips and side-steps outside; S's slip goes to the old line and she rides it back late. Beats: d_bl2 guard.block_low_v1 (runs clip:kimodo_block_low_s1, labelled) [responds to s_bd1: block] f158-172; d_co1 combo.jab_alternating_5_v1 {"pattern": "LRL"} -> block f172-192; d_co1_ft footwork.circle_v2 {"angle_deg": 15, "dir": "left", "around": "S"} f172-184; d_sl2 head.slip_L [responds to s_cr3: slip] f189-197; d_ss2 footwork.sidestep_v2 {"dist_m": 0.3, "dir": "right", "around": "S"} [responds to s_cr3: sidestep] f192-198; d_cr1 punch.rear_straight.cross_v1 -> land [responds to s_cr3: counter] f198-212; d_cr1_ft footwork.circle_v2 {"angle_deg": 10, "dir": "left", "around": "S"} f198-206.
- **Expected:** s_bd1 block; d_co1 block; s_cr3 miss; d_cr1 land (CLEAN: S's cross is still extended and D is now outside it: the slip goes to the old line). Contact: s_bd1: on the guard forearm, contact type block (f166), no head/body contact; d_co1: on the guard forearm, contact type block (f176), no head/body contact; s_cr3: no contact, clearance >= 5 cm (evaded); d_cr1: on the mouth_chin, contact type hit (f206).
- **Reaction:** S's head snaps back ~15 deg as she steps back.
- **After:** D y -0.86 (dry plan), active; S y -0.21 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I6 S's push kick; D hops back out of it (segment 8.83-9.42 s (f212-226))
- **Where:** D y -0.86 -> -1.32 m on the fight line (dry plan), facing the opponent (+y); S y -0.21 -> -0.21 m on the fight line (dry plan), facing the opponent (-y); 0.65 m apart.
- **Attacker (S):** S: a push kick off the back step. Beats: s_kk1 kick.front_push_v1 -> miss [responds to d_cr1: counter] f212-226.
- **Defender (D):** D hops back out of range: the kick falls short. Beats: d_run1 locomotion.run_back_v1 {"dist_m": 0.6, "opponent": "S"} [responds to s_kk1: step_back] f212-224; d_hop1 air.flight_v1 {"height_m": 0.35, "rise_f": 5} f212-224.
- **Expected:** s_kk1 miss. Contact: s_kk1: no contact, clearance >= 5 cm (evaded).
- **Reaction:** D hops back out of range: the kick falls short.
- **After:** D y -1.32 (dry plan), active; S y -0.21 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I7 HELD BEAT: the position swap; S pursues (segment 9.42-10.75 s (f226-258))
- **Where:** D y -1.32 -> -1.15 m on the fight line (dry plan), facing the opponent (+y); S y -0.21 -> -1.59 m on the fight line (dry plan), facing the opponent (-y); 1.11 m apart.
- **Attacker (S):** S circles wide round her, then dashes in. Beats: s_ci3 footwork.circle_v2 {"angle_deg": 90, "dir": "left", "around": "D"} f226-246; s_dash2 locomotion.dash_v5 {"stop_at": "opponent"} f246-258.
- **Defender (D):** D circles the same way: they have swapped sides. Beats: d_ci2 footwork.circle_v2 {"angle_deg": 90, "dir": "left", "around": "S"} f226-250.
- **Expected:** none (footwork only: no contact but support/step on the floor). Contact: no body contact; feet = support/step contacts on the floor.
- **Reaction:** D circles the same way: they have swapped sides.
- **After:** D y -1.15 (dry plan), active; S y -1.59 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I8 the circling trade: S's jab off the dash, D's hook inside it, S ducks under and rises with the uppercut, D's cross inside that (segment 10.75-12.75 s (f258-306))
- **Where:** D y -1.15 -> -1.64 m on the fight line (dry plan), facing the opponent (-y); S y -1.59 -> -1.14 m on the fight line (dry plan), facing the opponent (+y); 0.44 m apart.
- **Attacker (S):** S: jab off the dash, the rising uppercut out of the crouch; D: the hook inside the jab, the cross inside the uppercut (both circling hard). Beats: s_j1 punch.lead_straight.jab_v1 -> block f258-268; s_j1_ft footwork.shuffle_v2 {"dist_m": 0.1, "dir": "forward", "step_f": 6, "around": "D"} f258-266; s_bob2 head.bob [responds to d_hk2: bob] f267-277; s_low1 posture.crouch_v3 {"depth": 0.3, "around": "D"} [responds to d_hk2: duck] f268-280; s_up2 punch.rear_uppercut_v1 -> block [responds to d_hk2: counter] f280-294; s_up2_ft footwork.circle_v2 {"angle_deg": 45, "dir": "left", "around": "D"} f280-288; s_sl3 head.slip_R [responds to d_cr2: slip] f293-301; s_ss2 footwork.sidestep_v2 {"dist_m": 0.3, "dir": "left", "around": "D"} [responds to d_cr2: sidestep] f294-302.
- **Defender (D):** D blocks the jab and the uppercut; S bobs and ducks all the way under the hook, slips and steps outside the cross. Beats: d_b1 guard.block_high_v1 (runs clip:kimodo_block_high_s1, labelled) [responds to s_j1: block] f258-266; d_hk2 punch.lead_hook_v1 -> miss [responds to s_j1: counter] f266-280; d_hk2_ft footwork.circle_v2 {"angle_deg": 45, "dir": "left", "around": "S"} f266-276; d_bl3 guard.block_low_v1 (runs clip:kimodo_block_low_s1, labelled) [responds to s_up2: block] f280-292; d_cr2 punch.rear_straight.cross_v1 -> miss [responds to s_up2: counter] f292-306; d_cr2_ft footwork.circle_v2 {"angle_deg": 45, "dir": "left", "around": "S"} f292-300.
- **Expected:** s_j1 block; d_hk2 miss; s_up2 block; d_cr2 miss. Contact: s_j1: on the guard forearm, contact type block (f263), no head/body contact; d_hk2: no contact, clearance >= 5 cm (evaded); s_up2: on the guard forearm, contact type block (f288), no head/body contact; d_cr2: no contact, clearance >= 5 cm (evaded).
- **Reaction:** D blocks the jab and the uppercut; S bobs and ducks all the way under the hook, slips and steps outside the cross.
- **After:** D y -1.64 (dry plan), active; S y -1.14 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I9 S's hook over the whiffed cross lands CLEAN; D answers (segment 12.58-13.67 s (f302-328))
- **Where:** D y -1.64 -> -1.68 m on the fight line (dry plan), facing the opponent (+y); S y -1.14 -> -1.52 m on the fight line (dry plan), facing the opponent (-y); 0.5 m apart.
- **Attacker (S):** S: the lead hook from outside; D: a rear jab stepping back. Beats: s_hk1 punch.lead_hook_v1 -> land [responds to d_cr2: counter] f302-316; s_hk1_ft footwork.circle_v2 {"angle_deg": 45, "dir": "left", "around": "D"} f302-310; s_sl4 head.slip_L [responds to d_rj1: slip] f317-325; s_ci4 footwork.shuffle_v2 {"dist_m": 0.15, "dir": "forward", "around": "D"} f316-326.
- **Defender (D):** D's slip goes the wrong way; S slips the answer and steps in on it. Beats: d_sl3 head.slip_L [responds to s_hk1: slip FAILED] f303-309; d_rx1 face.reaction.straight f309-317; d_rj1 punch.rear_straight.jab_v1 -> miss [responds to s_hk1: counter] f316-328; d_rj1_ft footwork.step_back_v2 {"dist_m": 0.15, "around": "S"} f316-324.
- **Expected:** s_hk1 land (CLEAN: her rear arm is still returning from the whiffed cross and S is outside it: the slip goes the wrong way, into the hook); d_rj1 miss. Contact: s_hk1: on the jaw, contact type hit (f309); d_rj1: no contact, clearance >= 5 cm (evaded).
- **Reaction:** D's head turns with the hook ~15 deg; she answers at once.
- **After:** D y -1.68 (dry plan), active; S y -1.52 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

## I10 the trade goes on: S's circling combo, D's uppercut inside it (segment 13.58-15.50 s (f326-372))
- **Where:** D y -1.68 -> -1.40 m on the fight line (dry plan), facing the opponent (+y); S y -1.52 -> -0.55 m on the fight line (dry plan), facing the opponent (-y); 0.16 m apart.
- **Attacker (S):** S: L-R-L circling; D: the uppercut inside its last jab. Beats: s_co1 combo.jab_alternating_5_v1 {"pattern": "LRL"} -> block f326-346; s_co1_ft footwork.circle_v2 {"angle_deg": 15, "dir": "right", "around": "D"} f326-338; s_lb2 dodge.lean_back [responds to d_up2: lean] f343-353; s_bk3 footwork.circle_v2 {"angle_deg": 15, "dir": "right", "around": "D"} [responds to d_up2: sidestep] f346-354; s_ci5 footwork.step_back_v2 {"dist_m": 0.8, "around": "D"} f354-372; s_j2 punch.lead_straight.jab_v1 -> miss f358-368.
- **Defender (D):** D covers and pivots out; S leans off and turns, gives ground and covers her exit with a retreating jab that D slips; both keep moving into seg2. Beats: d_b2 guard.block_high_v1 (runs clip:kimodo_block_high_s1, labelled) [responds to s_co1: block] f328-336; d_ss3 footwork.circle_v2 {"angle_deg": 20, "dir": "right", "around": "S"} [responds to s_co1: sidestep] f336-342; d_up2 punch.rear_uppercut_v1 -> miss [responds to s_co1: counter] f342-356; d_up2_ft footwork.circle_v2 {"angle_deg": 15, "dir": "right", "around": "S"} f342-350; d_ci3 footwork.shuffle_v2 {"dist_m": 0.5, "dir": "forward", "around": "S"} f356-372; d_sl4 head.slip_R [responds to s_j2: slip] f359-367.
- **Expected:** s_co1 block; d_up2 miss; s_j2 miss. Contact: s_co1: on the guard forearm, contact type block (f330), no head/body contact; d_up2: no contact, clearance >= 5 cm (evaded); s_j2: no contact, clearance >= 5 cm (evaded).
- **Reaction:** D covers and pivots out; S leans off and turns, gives ground and covers her exit with a retreating jab that D slips; both keep moving into seg2.
- **After:** D y -1.40 (dry plan), active; S y -0.55 (dry plan), active.
- **Camera / lighting / effects:** STYLER.

