# runtime v0: ONE move schema + block interface (FROZEN 2026-12-31, engine-lead; Neco: "one runtime + scene compiler")

Everything below is in-process Python. No agent hand-off, no frames routed through other sessions.

## 1. Block (what every adapter returns)
A `Block` is a plain dict (JSON-serialisable):

```
{
  "id": "punch.lead_straight.jab_v1",          # library id the beat sheet asked for
  "source": "strikegen | everyday | fight_clip | fight_engine",
  "substitute_for": null | "<requested id>",     # set when a NEAREST substitute was used (must be labelled in the render)
  "fps": 24, "frames": N,
  "actors": {                                     # per actor id used in the beat ("A", "B"); engine choreo actor layout
     "A": {"profile": "darkness_v1.7e", "rot": {bone: [[w,x,y,z] * N]}, "loc": {"Root": [[x,y,z] * N], ...}},
     "B": {...}                                   # an actor not moved by the block is ABSENT (the compiler holds its last pose)
  },
  "contacts": [{"frame": f, "attacker": "A", "defender": "B", "effector": "l_fist", "target": "nose|head|stomach|...",
                "kind": "hit|block|miss|clash", "gap_cm": g | null, "measure": "place_check|exact_skin|none"}],
  "events": [{"kind": "dust|debris|light_cue|...", "frame": f, ...}],   # engine fx layout, block-local frames
  "end_marks": {"A": {"xy": [x, y], "yaw_deg": y, "pelvis": [x, y, z]}, "B": {...}},   # world, block-local frame N-1
  "report": {...},                               # the source's own report (ik status, gaps, gates it ran)
  "label": "PROTOTYPE ..." 
}
```
Units and frames: world metres, +Z up, Blender convention (as every choreo today); `rot` = pose-bone basis quaternions (rest-relative)
on the actor's own rig; Root `loc` in world. Yaw: forward(yaw) = (sin yaw, -cos yaw) (move-gen convention); the compiler converts
from the pelvis FK forward, so adapters may leave yaw out if they give `pelvis`.

## 2. Interface (every adapter module exposes)
```
resolve(block_id: str, params: dict, bodies: {"A": profile, "B": profile}, start_marks: {"A": {...}, "B": {...}} | None) -> Block
```
- `start_marks` = where the actors stand when the beat starts (from the previous block's end_marks). An adapter that cannot start
  from given marks (it builds at its own origin) returns its block in ITS frame; the COMPILER moves it rigidly onto the marks
  (pair line + midpoint, today's splice) and labels any residual. So adapters need not solve placement.
- Never loop to "fix": a block that fails its own check is returned with the failure in `report` and `label`; the compiler runs the
  gates ONCE on the whole scene.
- Fast: no subprocesses unless the source only exists as a runner (then in-process import of the runner, one call).

## 3. Adapters (v0 owners)
| module | source | blocks |
|---|---|---|
| engine/runtime/adapters/strike.py | pose_solver/proto_strikes run_proto.build / strikegen.generate (imported) | punch.*, combo.*, kick.front_push_v1, uppercut |
| engine/runtime/adapters/everyday.py | everyday/drama.py (move-gen) + everyday/library/*.json | locomotion.walk (pocket_rest_v1), run.pixar_v1, run.crouch_v1, gestures |
| engine/runtime/adapters/fight.py | choreographer choreo_core Clip/Actor (library clips) + a fight-engine segment call | reactions, knockdown, get_up, dodge, dash, rock crash segment |

## 4. Compiler (engine/runtime/compile.py)
beat sheet JSON -> resolve each beat (parallel beats = layers on the same frames) -> one timeline (rigid root alignment per beat,
4-frame seam blend, held poses for actors a block doesn't move) -> joints by FK -> gate_manifest ONCE -> post_cinema (shot list +
pace map) -> choreo + CPU preview + unreal-target queue. One command.
