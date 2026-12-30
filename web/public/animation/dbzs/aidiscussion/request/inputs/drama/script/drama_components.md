# Drama components (everyday engine)

## drama.py

drama.py v1 (move-gen, 2026-12-30) - drama components for the everyday engine + the SCRIPT runner (one command).

  physics_check/venv/Scripts/python.exe drama.py scripts/<script>.json [--no-video] [--cel]

A script (goode-everyday-script/1) is engine data: cast, set, start marks, dialogue lines (speaker, text, t0, t1),
beats (component + actors + window + params), face/fx cues, camera shot list. Every beat is a reusable component:
  converse      two standing, facing; talk idle: speaker hand gestures, listener nods, weight shifts, breathing
  shoulder_pat  A's hand onto B's shoulder from above, n pats (held contact, <= 1 cm press), lifts between pats
  high_five     both raise the hand on the near side; palms meet at ONE shared contact point while walking past
  slow_walk     both walk past each other on lanes (footstep planner, planted feet), opposite directions
  cry_walk      a walker slows, head drops, shoulders shake (layer on slow_walk); drives the face/tears curves
Same laws on every frame as everyday.py (BODY/SELF/PROP/CLOTH/FLOOR/GROUND/SLIDE/REACH/GRIP/CONTACT/READY).
Outputs runs/<name>_<time>/: laws.json, frames.json, run_log.json, pose_<actor>.npz, <name>.choreo.json (choreo_v1 for
unreal-target: per-bone quats, Root + LowerTorso loc, face curves per actor, per-frame camera + shots, fx cues) and
LOOK_HERE_drama_<name>_<time>.mp4 (capsule flipbook + law codes).

## everyday.py README (laws and rules)

# everyday: basic everyday activity through the engine's laws (owner: move-gen, 2026-12-30)

Neco 2026-12-30 (via strategy): "people sitting in a classroom, walking around in a courtyard, pausing, holding somebody's
arm... holding their leg while somebody's sitting down. Very basic activity." Same laws as fights, CPU only, no hand-keyed shots.

## One command
```
C:\AI\Tools\anim-studio\physics_check\venv\Scripts\python.exe everyday.py scenes/<scene>.json [--no-video]
```
About 20 s solve plus about 40 s flipbook on the CPU. Output: `runs/<scene>_<time>/` (frames.json = every body capsule per frame, laws.json = codes per
frame, run_log.json = summary/sources/timings, sheet.jpg = 6-frame contact sheet) + `LOOK_HERE_everyday_<action>_<time>.mp4`
(front / side / top capsule flipbook, codes burned in per frame). PNG frames are deleted after encoding.

## Commands (everyday move-library entries) - scenes/*.json pick cast, props, timings
| command | what | contacts |
|---|---|---|
| `sit_at_desk` | stand between chair and desk, sit onto the seat, seated idle (breathing, head/hand motion, hands on desk), stand up, ready | pelvis/thighs on seat top, hands on desk top |
| `walk_pause` | footstep planner along a path (planted feet, lift-before-move), stop feet together, look left/right, continue, ready | feet on floor |
| `hold_forearm` | B lifts the forearm, A takes it (held grip), holds, releases, both ready | A hand on B forearm (held) |
| `kneel_hold` | B on a bench offers the leg, A kneels on both knees beside it, holds B's lower shin (carries it), lets go, stands, ready | B seat + hands on bench; A knees on floor; A hands on B shin (held) |

Cast: any physics_check profile (proven: manny_v2, quinn_v2). Props: boxes (`seat: true` = sittable top). Every number
that changes lives in config.json (laws, walk, posture, reach follow, contact press).

## Engine rules (apply to every command)
- reach follow: a bound hand that falls short leans the trunk in (bisection, cap `reach_follow.max_extra_lean_deg`)
- contact settle: held contacts measure the real hand-capsule gap to the held capsule and move the IK target by it
- contact approach: hands come onto a contact along a clear side (default from above), never through an edge
- posture balance: per rig, the trunk pitch that puts the head over the pelvis (UE mannequin rest leans back ~6-8 deg)
- gait: swing foot lifts before it moves and lands before it loads (no slide), stance width = standing width
- seat solve: root height that rests the pelvis/thighs on the seat top (only the parts over the seat footprint count)

## Laws (codes per frame)
BODY-01 body in other body (except declared contact pairs) | SELF-01 own hand/forearm in own torso/head/legs |
PROP-01 body in a prop (except declared contact) | CONTACT-02 declared contact pressed > 2 cm | FLOOR-01 below floor |
GROUND-01 nothing supports the body (feet / seat / knee) | SLIDE-01 planted foot moves > 0.6 cm/frame |
REACH-01 IK target > 1 cm out of reach | GRIP-01 held contact (palm or wrist capsule) > 2 cm off | READY-01 not settled at end.

## Reuse (read-only, never edited)
grapples/body.py (rig, capsules, IK, anchors), grapples/flipbook.py (ffmpeg path), pose_solver/solve.py (seg_dist).

## Limits (v1)
Capsule flipbook, not a skinned render. Motion is engine-procedural (contact-target keys + smoothstep), so timing is
clean but plain; Kimodo/mocap style layer would add naturalness (strategy option A). Kneel feet are flat (no toe bend).
