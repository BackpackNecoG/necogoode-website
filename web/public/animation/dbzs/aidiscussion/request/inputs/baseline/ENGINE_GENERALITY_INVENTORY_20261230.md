# Is the engine general or tailored? Inventory, 2026-12-30

Read-only code audit, every row backed by file:line evidence. All paths are under C:/AI/Tools/anim-studio/.

**Verdict: MIXED.**
- **General at the core:** reach, hulls, spacing, receiver placement, camera framing, joint ranges and mass are measured per body, from the rest bones and attributes.json.
- **Tailored at the edges:** clip choice, default cast, intake templates, and a set of absolute cm/m constants calibrated on Darkness/Antonella and Manny/Quinn.
- **Off by default:** the ratio-scaling layer exists, but only runs with LIB_RATIO_RULES=1.

## By layer
| # | Layer | Class | Evidence | What's tailored |
|---|---|---|---|---|
| 1 | Intake → profile | MIXED | characters/measure_attributes.py (measured from the rig + mesh, "never typed"); physics profiles.body_params_for; hulls per 10 cm band | build configs come from the Darkness template: engine/intake/vrm_config.py:18, ue5_config.py:18; register_intake.py:23 default darkness_v1.2; physics_profile.py:3,33 |
| 2 | base_humanoid / variants | MIXED, no usable variant | base_humanoid/build_base_humanoid.py:22-25 parametric (height + Drillis-Contini fractions) but frozen (l.19-21) with fixed outputs; clone_character.py makes exact copies only | no growth / scale / ratio variant tool; v1.7 was a hand transform + full intake |
| 3 | Retarget checks | GENERAL | engine/intake/retarget_check.py RETARGET-01 kabsch_v2 vs base_humanoid_v1.1 | the Ant/Adalena report cards are stale (pca_v1 FAIL vs v2 0/96 PASS) |
| 4 | Reach / range | MIXED | pose_solver/reach.py limb_length l.156 (rig bone sums), reach l.200; library_fight body_hull_r l.974, hip_spacing l.1994; receiver_place.py:192 | absolute fallbacks: style_anime range_rule reach 1.5 / trigger 2.4 / step 1.0 / lunge 2.6 m (approach() l.1059-1066); fighters.json clear/head/hull constants, motion_allowance_frac 0.058 calibrated on Darkness; engine/scaling/ratio_adjust.py runs only with LIB_RATIO_RULES=1 (l.1025, 1075) |
| 5 | joint_law | MIXED | AAOS / Norkin & White ranges; ankle neutral measured from rest when a rig is missing (joint_law.py:176-195) | the ankle_neutral.rigs hand table (some values typed in, e.g. 10.17°) |
| 6 | Step-in / approach | MIXED | approach() l.1048-1096: step / lunge / dash from the reach verdict, step_m from reach.py | the dash is picked by type with the least-used picker, not by fit; footwork max_root_m_per_f 0.06 (l.622) |
| 7 | Clip choice | **TAILORED** | script_runner.named_move l.176-224 picks by NAME word, then filters by measured checks, then least-used | hard-coded clip ids in library_fight.py (l.1538, 1902, 1927, 1964, 2094, 2105, 2111, 2183, 2191-2241, 2435) and script_runner.py (l.1218, 1253, 1470); body_alias sends every darkness/shadow v1.5-v1.7e to the v1.4_flat clip folder; missing clips are borrowed from the nearest-height body |
| 8 | Strike placement / contact | MIXED | hit_contact signed skin gap on the real mesh; receiver_place = hull sum + reach R | cm bands not scaled to the body (hit_law, block_surface); mirror lane 0.07 m / tolerance 0.04 m as code defaults (script_runner.py:994, 1015) |
| 9 | Camera | MIXED (framing general) | camera_solver.py l.141-182 frames scale with the body's H | absolute metres in crash and set rules; Mesa_E_29 keep-out logic written for CR01 |
| 10 | Rig/pair names in logic | MIXED | mostly comments | default cast Antonella/Darkness in fighters.json + script_lexicon actors; command_gate.py:309 labels; run_engine.py:261 skins default; restage.py:28-29; tool defaults (floor_fix, contact_close, incremental, stage_attribution); report_card.py:162 regex |

## Parametric body variant
- **Does it exist?** Not usable. The base_humanoid builder is parametric but frozen.
- **Would the fight path adapt to a scaled body?** Yes, for the body maths: reach, hulls, spacing, receiver placement, camera and mass all read the profile, and capsules fit themselves on first use. The missing piece is a generator for the variant, plus the intake: a scaled mesh and bones, measure, physics profile, registration, cloth, ratios, proxy. Variants also need per-body clips or a body_alias.
- Approved as a capability (2026-12-30), ~1 day.

## Adalena (0.82 m) and Ant (1.16 m)
- **Technically usable** in the fight path: their profiles, attributes, rest bones, cloth and RETARGET v2 PASS all exist, and fight runs exist (ENG-20261228-E2E-ANTADALENA…).
- **Limits:** some clips are borrowed; the report cards are stale; FACE and EYE fail (no shape keys).
- **Rule:** both are excluded by the proven-rigs rule.

## What STEP 4 (+ the variant) must generalise
1. **Clip choice** by measured fit (reach, ROM, contact geometry against the target body) instead of names and hard-coded ids. Keep the lexicon only for intent.
2. **Range constants** (reach / trigger / step / lunge, exchange spacing, lanes, tolerances) as fractions of the measured limb length and height; ratio scaling ON by default.
3. **Contact-anchored pair solve:** contact solved backwards from the bones (motion bible), with no pair constants.
4. **Defaults** (cast, skins, tool profiles, intake template) made explicit inputs, never Darkness / Antonella.
5. **ankle_neutral:** measure for all rigs and drop the hand-typed values.
6. **Camera crash / set rules** relative to the set's measured geometry, with no Mesa_E_29-specific logic.
