# MOTION PACKET PRIMER
run ENG-20261231-BLR2-BL2-d17e-manny2-0438 pass 1 | choreo sha1 fa603adacdf5 | rules 1b7ddd38594e | 143 frames @ 24 fps (5.96 s) | A = HERO, darkness_v1.7e-p2, 1.78 m; B = VILLAIN, manny_v2-p2, 1.81 m

## Dots
The preview dots are NOT independent points: they are mesh_proxy surface samples (10 mm voxels, 7822/17778 points per body) of each fighter's rendered skin, skinned to the skeleton (linear blend, top-4 bone weights). Every dot follows from the joint rotations; check motion on the joints below. Pink RGB(255, 127, 191) = A, violet-blue RGB(122, 92, 255) = B. Red circle = planned strike contact (+-2 f).

## Skeleton + frame
Rig bones (rest JSON per body): LowerTorso(pelvis) > Spine > UpperTorso > Chest > NeckMid > HeadBase/Head; Clavicle > UpperArm > LowerArm > Hand; UpperLeg > LowerLeg > Foot > ToeBase. Packet joints = 16 bone HEADS: pelvis, chest, neck, head(skull base), shoulders, elbows, wrists, hips, knees, ankles. World: metres, Z up, origin = fight centre on the floor (floor z = 0.0), x down the canyon, y left; right-handed (verified on this clip: head>pelvis>ankle in z = True; f0 A's forward ((right-to-left hips) x up) points at B = True). Frames are SCREEN frames at 24 fps (holds included: a held drawing gives speed 0); t_s = frame/24. speed_mps = central difference of position.

## Laws (live config)
JOINT-01 (engine/joint_law.json, deg; margin_deg = distance to nearest limit, < 0 = violation):
- elbow flex 0..150, backward bend (hyper) > 5 fails, off-hinge 15+0.1x|flex|, twist [-85, 90]
- knee flex 0..150, hyper > 5, off 10+0.1x|flex|, twist [-30, 30] (straight [-10, 10])
- wrist flex [-70, 80] dev [-20, 30]; ankle plantar [-25, 55] (planted foot [-35, 55]) inv [-20, 35]
- hip flex [-30, 125] abd [-30, 50]; shoulder behind <= 60 across <= 50
- neck (head vs chest) flex [-50, 50] lat [-45, 45] rot [-80, 80]; trunk (chest vs pelvis, on 'chest') flex [-30, 80] lat [-35, 35] rot [-45, 45]
- named exceptions widen ranges in windows (strike window [-10, 4] f), never the hyper limit.
No shared space (contact_law.json): skin-to-skin gap < -0.0 cm = body in body (BODY-01). Strike contact band [0.0, 0.5] cm (hit window [-3, 2] f): gap in band = landed, above = miss (MISS-01), below = too deep (HIT-01). Gaps: signed cm, negative = inside, cloth/hair excluded.
Pose pop (POP-01): whole body > 15 cm in one frame. Speed (SPEED-01): hand > 15.0 m/s, foot > 26.0 m/s. There is no separate JOINT-JUMP code; summary max_step_cm_per_frame gives per-joint jumps.

## Preview colours
Joint markers: green = in range, amber = within 5.0 deg of a limit, red = JOINT-01 (label = signed angle, e.g. "R_ankle -36.4" = law column of that row). Burned code labels = summary.json law_codes.

## Files
events.csv strikes (wind-up = most-chambered limb frame before contact, recoil end = most-retracted after, within 24 f); joints_key_*.csv key frames; joints_full.csv every frame; contacts.csv region-pair gaps; summary.json totals.
