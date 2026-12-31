# v51 merged: AI reference clips for punches + kicks (the motion BASELINE per Neco)
Merged by Claude 2026-12-31 ~10:00 CT.
Inputs:
- Grok (grok_round-41-v51.md + 7 clips in grok/reference/; local review/anime_deliveries/ai_reference_v51/).
- ChatGPT: BLOCKED ("did not pass public output checks"). Its slot is filled by a labelled Claude SUBSTITUTE (sub_chatgpt_v51_kicks.json: kick + combo specs + the measure-without-artifacts procedure).
**Neco's baseline decision applies** (MERGED_capture_plan_v49.md §9): AI clips measured into specs, with safeguards; there is no capture pilot.

## Results
| Move | Side 90° clip | Baseline source |
|---|---|---|
| Cross | PASS (v49, Neco-approved) | the clip, measured (cross_from_grok_ref.json, motion-layers) |
| Lead jab | PASS | the clip, measured |
| Jab-jab-cross | FAIL (an unrequested knee added) | jab + cross clips + the combo rhythm spec (substitute) |
| Lead hook | FAIL (straightens; 0/6 across v49 + v51) | **v50 coordinate spec** (no AI clip) |
| Rear uppercut | FAIL (straight-armed) | **v50 coordinate spec** |
| Overhand | FAIL (flat straight) | **v50 coordinate spec** |
| Spinning back elbow | FAIL (a kick + punch) | **v50 coordinate spec** |
| Front push kick | PASS | the clip, measured, inside the kick spec envelope |
| Roundhouse body | PASS | the clip, measured; the hip turnover is LOW confidence (side view) |
| Roundhouse head | PASS | the same; ROM → UNSUPPORTED if a body can't reach |
| Side kick | PASS | the clip, measured |
| Spinning back kick | PASS | the clip, measured |
| Low kick | PASS | the clip, measured; Shadow's early leg lift f39-41 is an artifact (REACT-PRE) |
**Pattern (Grok, confirmed by the failures):** video diffusion handles straight punches and kicks, but fails every bent-elbow, looping or spinning-arm strike. Those four strikes take their baseline from the trio's coordinate specs alone.

## Measuring rules (Grok + the substitute agree)
- **KEEP:** the phase order, relative durations, key-pose silhouettes, line of action, target zone, the recoil direction.
- **REPLACE:**
  - lengths, reach and stance with the two-segment formula on measured bones;
  - joint bounds and the hand/foot shape with the identity rules;
  - timing with the style bible: fast phases on ones, 1-2 f hold instead of the AI's 12-20 f stalls;
  - the defender's onset with the measured contact.
- **FLAG:** limb-length change > 3 %, over-long holds (jab f31-45, front kick f29-44, cross f24-45), zoom/drift, morphing, out-of-ROM poses, pre-contact defender motion.
- Every value carries a confidence. Side-view-only values for out-of-plane motion (the roundhouse turnover, the spin) are LOW until front/30° clips exist.
- Never pixel/pose-loss against the clip; the clip's other use is the blind 1-5 readability rubric after the engine renders.

## Core-goal alignment
A clip-measured spec is general only for its dimensionless phase structure and feel. Every metric quantity comes from the body formulas. The proof is the crossed sweep (Dark × Shadow / Manny / E, Manny × E, one stamp).

## Next
1. motion-layers measures the 7 clips (sent directly).
2. **v52, Grok only, on a fresh run budget:**
   - front 0° + a TRUE 30° for the cross, the jab and the 6 kicks;
   - a combo retry ("punches only, no kicks").
   The hook, uppercut, overhand and spinning elbow stay coordinate-only unless Neco asks for more attempts.
3. The engine renders the merged punch specs + the measured kick specs; Claude verifies each from the run data.
