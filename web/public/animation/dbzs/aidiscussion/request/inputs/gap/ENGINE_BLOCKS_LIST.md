# Our motion library today: engine blocks (names + one line each), 2026-12-31
All are engine-generated from body-relative coordinate specs (zero AI in rendering); "golden" = Neco-approved; "candidate" = specified/measured, not yet approved.
## Strikes
- punch.lead_straight.jab_v1: the left jab, GOLDEN (Neco-approved).
- punch.rear_straight.jab_v1: the right (rear) jab, GOLDEN.
- combo.jab_alternating: left-right alternation; the rhythm baseline is approved (the gates still being fixed).
- punch.rear_straight.cross_v1: the cross, in prototype (an elbow-pump fix pending).
- punch.lead_hook_v1: the hook, specified (a held bent elbow, a horizontal arc); a reference clip pending.
- punch.rear_uppercut_v1: the uppercut, rebuilt per Neco (an inside chamber, a leg drive, a follow-through); prototype pending.
- punch.rear_overhand_v1: the overhand, specified.
- strike.elbow.spinning_back_v1: the spinning back elbow, specified.
- slap.backhand_v1: the backhand slap, specified from Neco's words.
- slap.forward_v1: the forward slap = the hook path with an open hand, palm leading.
- strike.hand.sidestep_fade_whip ("Drunken-style sidestep whip"): candidate.
- punch.crouch / punch.crouch_down: crouched punches (the downward one Neco called "great"): candidates.
## Kicks
- kick.front_push_v1, kick.round_body_v1, kick.round_head_v1, kick.side_v1, kick.spinning_back_v1, kick.low_thigh_v1: specified (substitute specs), with measured AI references for several.
- kick.mid_L / kick.mid_R / kick.high_R: measured from a front-on reference.
- kick.jump: measured (two jump kicks, ~8 f airborne, landing into a crouch).
## Head / defence / reactions (independent "Lego" blocks)
- head.slip_L / head.slip_R, head.bob, head.weave: head movement blocks.
- body.bob_lr: a slow side-to-side body sway.
- dodge.lean_back, dodge.sway_slip_vs_jab_v1: pre-contact evasions.
- head.roll_with_punch (react.roll_with_punch_v1): riding a landed punch.
- face.reaction.straight / hook / uppercut / slap: head reactions by strike type.
## Posture / locomotion
- posture.crouch_v1: a reusable crouch layer (composes with any strike or locomotion).
- locomotion.walk_v1 / locomotion.run_v1: a procedural gait (walk → run), engine-rendered.
- locomotion.crouch_run: run + posture.crouch.
## Drama / social (other track)
- hug, shoulder pat, high five, walk side by side, kiss test: drama-path blocks (in progress).
## In the current Grok batch (v59, pending)
- the side kick and roundhouse (front-on), a backflip, a front flip, an anime dash evade, a knockdown fall (two people).
## Notes (2026-12-31 ~12:10)
- locomotion.run_pixar_v1 (Neco's name: the "Pixar run"): our current upright run, kept as its own block. Measured faults vs a natural run (move-gen run v2): the pelvis drops 15-18 cm per stride; the foot lands ~0.33 m AHEAD of the hips with a FLAT foot.
- social.special_handshake_v1: the ~17 s high-five beat of the farewell becomes its own library block.
- The farewell is no longer re-rendered as a whole; its components are tested in isolation.
