# BRIEF: dark_shadow_90s_r8 (action orchestrator → action director; 2027-01-01 ~00:55)
Contract: `review/process/ACTION_PIPELINE.md`. Criteria version: **per-fighter v1 (`CRITERIA_SPEC_per_fighter_motion.md`) + `MERGED_v67_per_fighter_criteria.md` (provisional bars)**. Pace: the 30-fight research (`ANIME_FIGHT_GRAMMAR.md` v2) + build-ups before big moments (Neco ~18:45: YES).

## ENGINE LAWS
1. **Nothing specific but style.** Nothing the engine builds may be tied to one fight, character, set, effect or show. Only STYLE is specific. Content lives in data (sheets, set and material files), never in code. Hard-coded ids, per-fight thresholds, per-character branches = DEFECTS.
2. **One contact rule for everything.** Any two things meeting in the same space raise ONE contact flag, resolved by the sheet into an interaction type from the OPEN registry (support/step, hit, block, pierce, break, launch, push, grab/attach → release, …). The visible response = contact type × MATERIAL. Effects never place themselves.

## Why this scene is being re-written (Neco, ~18:45, on the dense seg2 preview)
"very blocky. Punch, punch, I move my feet back, I move my feet forward… like somebody practicing moves within a training ground." Measured on our dense seg1/seg2: the defender is non-idle in only 60–69 % of attack frames (refs 88–93 %), both idle 30–33 % (refs ~0 in frame), longest still 57–83 f (refs 4–34 f), a quarter to a third of active frames move ONE body region, step-then-strike up to 9.8/min (refs 0–5).

## What the director writes (generic, style-free)
Per segment, `seg<N>/10_generic.json` (beat_sheet/1, `scene.id` = `dark_shadow_90s_r8.seg<N>`, no camera/pace/grade/fx, `script[].camera` and `script[].lighting` = "STYLER"). Must-haves, each scored by the reviewer:
- **The defender always responds relevantly** on every attack frame: her response block already running or starting within ≤ 3 f of the attack's launch, and it CHANGES the threatened relation (slip/bob/weave off the line, parry, block, step out of range, a counter). Not a bounce; not an early hit reaction.
- **Whole-body strikes:** each strike = prep/load → push-off → contact → recovery, with hips/trunk and the rear-foot pivot/heel/weight shift in the SAME window as the arm (chain order foot → pelvis → chest → arm). Use the strike blocks' whole-body channels where they exist; where a block is arms-only, layer a registry stance/weight-shift/pivot overlay under it and list the missing channel on the build list.
- **Footwork layered UNDER strikes** (the strike may start while the root travels), never "step, stop, punch". Step-then-strike ≤ 5/min per fighter.
- **No one still outside declared held beats:** both-idle ≤ 10 % in exchanges; longest still ≤ 30 f per fighter (held beats/build-ups declared in `scene.buildups` / exchanges and exempt).
- **Pace (research):** exchanges 1.3–2.0 strikes/s combined (target 1.6), flurries of 4–6 actions, a held beat every 4–6 s, a **build-up** (2–4 s: tension, stance, charge; the styler decides how it looks) before each punctuation (the double punch, the wall, the boulder, the launch, the finish).
- **Outcomes:** every contact has ONE contact type from the open registry; clean hits ≤ 30 % of strikes in technical exchanges.
- Run `python engine/runtime/validate_beat_sheet.py <sheet> --table --canaries --json seg<N>/10_generic.validation.json` and `python review/action/tools/content_lock.py generic <sheet>`; hand off with the results, failures included.

## Cast, set, frame
Dark (D, `darkness_v1.7e`, she/her) vs Shadow (S, `shadow_v1.7e`, she/her), canyon **r8** (`canyon_dbz_r8`). Fight line along y at x = 20; facing +y = yaw 180, facing −y = yaw 0. Wall inner face y −13 (back face −15.5), boulder BoulderSP_00 face y +2.24. The fight lives in y ∈ [−18.5, +2.2].

## Segment contracts (v2 geometry; the compiled END of N = the START of N+1, tolerance xy ≤ 5 cm, facing ≤ 5°, same posture, |Δv| ≤ 0.1 m/s)
| Seg | Story beat | START D / S | END D / S |
|---|---|---|---|
| 1 | The read → the clash → first exchanges | guard (20, −4.0) / guard (20, +1.5) | guard ~(20, −1.3) / guard ~(20, −0.6) |
| 2 | Escalation → the DOUBLE PUNCH | = 1 END | staggered (20, −2.0) / staggered (20, −0.7) |
| 3 | Setback: S drives D THROUGH THE WALL | = 2 END | staggered (20, −18.5) / guard (20, −9.0) |
| 4 | Comeback: D charges back, drives S into the BOULDER | = 3 END | guard (20, −0.5) / staggered at the boulder (20, +0.75) |
| 5 | Counter-comeback: S's rising uppercut launches D | = 4 END | supine (20, −4.0) via react.launch_v1 / guard (20, −2.0) |
| 6 | Climax: roll-away, kip-up, final exchange, D's uppercut finish | = 5 END | guard (20, −2.5) / supine (20, −0.5) |
Inputs, NOT constraints: `REAL_FIGHT_90s_STORY_AND_CONTRACTS.md`, `FIGHT_SCRIPT_dense_seg1..6.md`, `engine/runtime/scenes/dense_seg1..6.json`. Keep or rewrite any beat; the END punctuations and the stitch hold.

## Order
seg1 first → hand off → start seg2 while the reviewer scores seg1. One pass per step; at most 2 RETURN cycles per segment, then it goes forward labelled.
