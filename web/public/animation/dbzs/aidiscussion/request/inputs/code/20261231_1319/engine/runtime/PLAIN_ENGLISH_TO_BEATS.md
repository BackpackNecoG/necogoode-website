# Plain English → beat sheet (beat_sheet/1)
Roundtable, 2026-12-31, for engine-lead's runtime. Neco speaks a scene; this procedure turns it into a validated `scenes/<id>.json`. Then `compile.py` runs it.
Files: `beat_sheet_schema.json` (the grammar), `block_registry.json` (what exists), `validate_beat_sheet.py` (the checks + canaries), `scenes/exchange_v60.json` (the worked example).

## The procedure (7 steps, each one's output saved)
1. **Capture the words verbatim** → `scene.neco_words`. Never paraphrase into the sheet. Restate in one line what the scene must prove (the align-on-goal rule).
2. **Extract the action list** in order: who does what to whom, with the outcome (lands / misses / blocks / clash), the environment (rocks, floor, walls), and the camera/pace asks ("slow-mo", "different angles", "change of pace").
3. **Map each action to a registry block.** Look up `block_registry.json`: an exact id, else an alias, else a `clip:<catalogue id>`. **The component-existence table comes FIRST** (Neco's rule: when he lists a scene, check every component exists): run the validator with `--table` on the draft and send the table before any build.
4. **Not runnable (spec/missing)?** Use the registry's `nearest` list for a **labelled substitute** (`substitute.label` ≥ 8 chars, written into the render). Never silently swap; a substitute never reports as the original passing. If no runnable substitute exists → the beat stays UNRESOLVABLE (V04 error) and goes on the build list.
5. **Time it** (source frames, 24 fps, t1 exclusive):
   - **Default durations:** jab 9-24 f window; cross 24; combo of 5 = 48; kick 24; walk 48; run 48; reaction = its strike's window; a knockdown 48; holds come from pace, not from stretching a block.
   - **Parallel beats = layers:** a base (whole-body block) + overlays (head / arms). Two bases on one actor never overlap (V08). Head movement is its own overlay (the Lego rule), never baked into a punch.
   - **Use `after`** for contact-linked beats (a reaction starts at the strike's contact). Put the planning estimate in `t0` / `events[].at`; the solver exports the true frames.
6. **Camera + pace + grade + fx** (the cinematography owner = anime-choreographer):
   - shots tile the scene, cutting only on phrase boundaries (V10);
   - pace: `timing` on 1s/2s/3s, `hold`s at contact events, `remap` slow-mo with ramps; the screen length is recomputed (V13);
   - grade: saturation only, per the trio shape (instant in, hold = the held drawing, ease 6-8, reset at a cut; V11);
   - fx are data for unreal-target.
7. **Validate:** `python validate_beat_sheet.py scenes/<id>.json --table --canaries`. Ship to `compile.py` only on PASS with all canaries FIRES. Warnings (V14 pairing) go into the delivery note.

## Asking vs defaulting
- **Default (don't ask):** durations, camera sizes/lenses, pace numbers, which library clip substitutes, the screen side, the cast order. These are engineering calls; the choreographer refines them.
- **Ask Neco (via the orchestrator), one question, only if the answer changes the scene:** who wins or loses; an outcome he didn't state that changes the story (does the knockdown happen?); a set or cast not in the locked list; a content call he hasn't made before.
- **Never ask:** whether to use a substitute (always, labelled), whether to run the gates (always).

## The LLM prompt (for the conversational front end; text only, zero AI in rendering)
```
You convert a director's spoken scene into a beat_sheet/1 JSON for an animation engine.
INPUTS: (1) the director's words verbatim; (2) block_registry.json (ids, status, owns, mode, outcomes, params, nearest);
(3) the library clip ids (clip:<id>); (4) the cast (actor ids + body profiles) and the locked set.
RULES:
- Output ONLY JSON valid against beat_sheet_schema.json. Frames = source frames at 24 fps, t1 exclusive.
- Use a registry block id for every action. If its status is spec or missing, add "substitute": {"block_id": <a runnable nearest>,
  "label": "SUBSTITUTE/LIBRARY CLIP for <id> (<status>)"}. Never invent a block id. Never omit an action the director said: if
  nothing runnable exists, keep the beat without a substitute (it will fail validation and go on the build list).
- One actor's whole-body blocks never overlap in time; head/face reactions and dodges are overlays.
- Every landed strike gets a reaction on its target (use "after": {"beat": <strike>, "at": "contact"}); every miss gets an evasion.
- Camera shots tile 0..duration; never cut inside a strike, reaction, kick, clash or fracture beat.
- Pace: holds at contact events, slow-mo as remap with ramps; grade = saturation only: instant_in true, ease_out 6-8, value >= 0.4.
- Put the director's words in scene.neco_words. Nothing character-specific in params: body units only.
THEN list, outside the JSON, the component-existence table: block | status | runs as | label.
```
After the LLM drafts, the validator is the authority: fix the errors, re-run, and send the table + PASS line with the sheet.

## Worked example
`scenes/exchange_v60.json` (generator: `scenes/_make_exchange_v60.py`) is the merged v60 exchange: 36 beats, 19 shots, the pace map, the trio grade, fx. It runs PASS, 0 warnings, screen 708 f (29.5 s), all 15 canaries FIRE. The first run caught a real conflict: the merged sheet's 552-600 floor reaction contained the choreographer's f576 cut and started after its contacts. It was split into three per-contact reactions (512/528/544).

## v0 compiler rules (engine-lead, 2026-12-31): what renders differently from the sheet
- A strike beat ABSORBS the target's overlapping face/roll reaction (strikegen builds both). Keep the reaction beat as the record; the validator lists it as V19 info.
- `environment.rock_*` ABSORBS an overlapping `react.driven_back` (the fight segment does the push).
- A standalone reaction with no strike is HELD + labelled in v0.
- `as_overlay` copies rotations only; contact is NOT solved, so a `land` on an overlay is unverified (V15 warning) and must carry that label in the render.
