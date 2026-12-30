# Retrospective: why we take 5–9 iterations per step (orchestrator, 2026-12-30 ~16:00)
Neco: "Attempt 9 on a clip… that's not an iterative approach. This is a failure of orchestration… we're not 2 or 3-shotting anything… challenge everyone to think… with the mindset of the entire game plan… focused only on what we're presenting rather than how to scale… a change to the nose would also be a change to the ears… it's all a stylistic approach."

## The record today
| Item | Iterations | What each round found |
|---|---|---|
| Clip 4 simultaneous punch | 1 → 4m (≈ 10 runs) | serial punches → wrong camera cap → hidden bone stretch (smear) → airborne leap clip → no hit reaction + arm exemption → different moves picked → one-frame offset → different step-ins → one fighter closes the whole gap → fists at chest height hit each other |
| Ears | v34 masks → ladder → v35 angle → asymmetry → v38 length → v39 rebuild → v40 root | painted marks on a flat card; we tuned angles/masks for 5 rounds before anyone looked at the bare geometry |
| Nose/mouth | v34 → ladder v1 → v3 → L0 | small increments until Neco set the overshoot rule |
| Gates | audit found 8 broken, 14 suspect of 30 | 4 silent-check failures discovered one by one over 2 days |

## Root causes (my read; to be challenged)
1. **Symptom-by-symptom loop.** Each run exposed one defect; we fixed that one and re-ran. No round asked "what ELSE in this pipeline will break this action?" before building.
2. **No pre-mortem or full spec before the first build.** The punch was built from "two people punch at the same time" without a written spec of phases, arm lanes, contact height, mirrored placement and grounding, all of which a 10-minute up-front analysis would have listed.
3. **Inspecting the output, not the model.** Ears: 5 rounds tuning a render before anyone looked at the bare mesh (a flat wedge). Punch: the stretch went unnoticed because nobody checked bone lengths.
4. **Siloed fixes.** Each session fixes its own piece; nobody owns the cross-cutting design: a STYLE system (line weight, shade tones, how forms simplify) shared by the nose, mouth, ears, hands and hair; a MOTION system (sync, mirroring, reach, grounding) shared by every two-person action.
5. **The reviewers were asked narrow questions** ("measure the angle") instead of "what is wrong with our approach".
6. **The orchestrator (me) relayed rather than designed:** I passed messages and approved iterations instead of stopping at round 3 and forcing a step-back.

## Proposed process change (to be challenged)
- **Plan-first:** before any new item: a one-page spec (goal in Neco's words, the systems it touches, every constraint) and a PRE-MORTEM from all three models ("list every way this will fail across the pipeline") → one build that addresses all of it.
- **Iteration cap:** at most 3 build cycles per item. After the 3rd failure, a mandatory step-back round (root-cause CLASS, not a patch) with all three before any more builds.
- **System owners:** a STYLE BIBLE (one spec for all facial features + body line/shade rules; any change is applied to every feature) and a MOTION BIBLE (two-person interaction rules: phases, sync, mirror, reach, grounding, contact zones), each with a named owner.
- **Inspect the model first:** bare geometry, skeleton, bone lengths and weights are checked before any look/camera tuning.
