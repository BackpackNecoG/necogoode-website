# canyon_dbz_v1: FINAL PASS PLAN (r7 final, for review before it is built)

Written 2026-12-29 18:5x by scene-builder. Instruction (Neco, 18:45): ONE more pass on the canyon and cliffs, and it is the last. After
this pass the canyon is frozen as r7 and work moves to the characters. Process: this plan is reviewed (Grok + ChatGPT + the orchestrator)
and then built in ONE pass with no plan changes. That pass may use several GPU spurts. Then every check runs, every assumption is
double-checked against the result, the outcome is reported, and r7 is frozen.

## 0. What this is (for a reader with no other context)
- canyon_dbz_v1 is a persistent, painted, DBZ-style canyon set built once in Unreal Engine 5.8 (FightStage project). Fights are staged
  inside it; any camera is just a view of the same set.
- Rendering is real-time Unreal with authored, painted materials. There is NO AI on rendered frames (a product rule). AI may be used only
  at authoring time (for example a texture painted once).
- Every pass renders a 6-view still sheet plus a smash-test clip (a proxy fighter crashes into a mesa: staged crack -> pop -> burst ->
  settle, with flash / ring / dust FX cards), and machine checks run on the frames.
- Style target: Neco picked Grok's "richer texture" canyon images at 17:58. There is one per sheet angle (wide, mid, low, high,
  close_rock, crash_mesa) plus a spec (palette, shadow shapes, outline rules). They are copied to `config/targets/canyon/`.
- Folder: `C:/AI/Tools/anim-studio/scene_builder/canyon_dbz_v1/`. Config of this dev build: `config/canyon_dbz_v1_dev3.json`.
  The frozen earlier releases r4/r5/r6 are not touched.

## a. Current state (sheet 2026-12-29 18:37 = "1837")
Sheet: `LOOK_HERE_canyon_dbz_v1_dev3_vs_goalpost_20261229_1837.png`. Clip: `LOOK_HERE_canyon_smash_test_20261229_1837.mp4`.
Per-angle targets: `config/targets/canyon/<angle>.json` + `<angle>.png`.

Already true at 1837:
- The geometry is a corridor canyon. 4 corridor wall segments (66-87 m tall) flank the fight floor and recede in depth. The buttes are
  sheer walls with 2 deep vertical notches + 3 buttresses each and at most one low subtle band. The big boulders are rounded and lobed.
- The hero-formation test PASSES for all 12 formations (3-8 smoothed vertical features, <= 2 bands, >= 60 % uninterrupted).
- FX checks ALL PASS: flash f24-25 only, ring on 2s, 0 dust pops, fighter in front of the ring.
- WIDE composition PASSES: 66.9 % wall / 11.2 % sky.
- The "window" artefact on the tall walls is gone (cause: baked cavity paint on wall notches).

Per angle at 1837, measured against that angle's Grok target:

| angle | dE lit | dE shadow | dE sky | lit share (pts vs target) | texture density (vs target) | edge vertical share (ours* / target) |
|---|---|---|---|---|---|---|
| wide | 0.27 | 2.02 | 2.70 | +12.2 FAIL | 0.054 vs 0.089 (-39 %) FAIL | 0.38 / 0.78 FAIL |
| mid | 3.42 | 1.42 | 2.81 | +33.4 FAIL | 0.064 vs 0.068 (-5 %) PASS | 0.41 / 0.51 FAIL |
| low | 3.22 | 3.55 | 2.79 | +34.6 FAIL | 0.055 vs 0.097 (-43 %) FAIL | 0.40 / 0.64 FAIL |
| high | 2.78 | 4.70 | 6.42 FAIL | -5.9 PASS | 0.027 vs 0.070 (-61 %) FAIL | 0.34 / 0.58 FAIL |
| close_rock | 7.64 FAIL | 4.33 | (no sky) | -6.1 PASS | 0.076 vs 0.106 (-28 %) PASS | 0.47 / 0.31 FAIL |
| crash_mesa | 5.39 FAIL | 2.78 | (no sky) | +0.7 PASS | 0.082 vs 0.073 (+13 %) PASS | 0.39 / 0.58 FAIL |

\* At 1837 the vertical share was measured on the stills with a warm-hue rock proxy (the orientation check did not exist yet). From now
on it is measured inside the rendered rock mask.

By eye (orchestrator, 1837 beside the Grok targets): the plate texture reads as "crazy paving": an isotropic polygon crack net, like a
cobblestone wall. The boulder reads like a walnut. Grok's walls are tall vertical columns / flutes.

## b. Planned changes (all concrete; nothing else changes)
1. **Rock-detail texture -> vertical COLUMN language (T_RockLines v2)**. Authored once by `scripts/paint_rocklines.py` v2 (v1 is kept as
   `paint_rocklines_v1_voronoi.py`). It is a procedural Python drawing with no AI.
   - Tileable 1024x1024 RGB mask:
     - R: seam / crack lines;
     - G: per-plate value;
     - B: lit lip.
   - Seams: 24-28 per tile. Each one is x(y) = x0 + sum of sin(2*pi*f*y/1024 + phase) for f = 1..3, with amplitudes 18 / 7 / 3 px. That
     keeps the seam slope within about +-15 deg of the world up-axis. Seams are drawn as 20 px straight segments with +-2 px jitter
     (a chiselled look), 2-3 px wide, with 0-2 gaps each.
   - Plates: 3-6 horizontal or diagonal breaks (+-45 deg) per column, giving an aspect ratio (height / width) of about 4-6.
   - Thin cracks follow 60 % of the column edges (offset 6-12 px, 30-60 % of the tile tall).
   - A lit lip (2 px, lighter) runs along one side of each seam.
   - Measured on the texture alone: vertical share 0.82, edge density 0.072.
     Preview: `work/T_RockLines_preview.png`.
   - In the material (`M_PaintedRock`, rock only, not the sand tops):
     - World-space triplanar projection at three world-fixed octaves:
       - 7 m everywhere;
       - 3.5 m near the camera (< 25 m) for close views;
       - 20 m far (blended in at 50-90 m, so distant walls show big plates and flutes instead of speckle).
     - Only the blend weights depend on camera distance; each octave is fixed in the world, so nothing swims.
     - Seams multiply the painted tone by 0.42 (a warm darker brown, never black: the spec says "zero black ink outlines on standing
       scenery").
     - Plate value: +-16 %. Lips: lighten lit faces by up to 30 % x 0.35.
2. **Boulder language**. It uses the same column texture through the shared material. The near octave goes from 2.2 m to 3.5 m, giving
   fewer and bolder plates instead of the walnut net. The geometry stays as built: a lobed dome with 6-7 deep clefts closing toward the
   crown, h/w about 0.8. Boulders A, C and E.
3. **Camera aims** (sheet views only; the sun stays fixed at azimuth 152 deg, elevation 28 deg, because WIDE passes with it):
   - wide: pos (-34, 4, 2.2), look_at (60, 12, 16). Was (60, -2, 16); lit share was +12 because more of the lit right wall was in frame.
   - mid: pos (-6, -3, 1.6), look_at (20, -0.6, 7). Interpolated to zero between the two measured aims: y 2 -> -11.8 pts, y -8 -> +33.4.
   - low: pos (-6, 3, 0.3), look_at (30, 5, 20). Interpolated between y 18 -> -26.9 and y -12 -> +34.6.
   - high: unchanged (-34, -22, 20) -> (50, 8, 12).
   - close_rock: pos (17.93, 1.01, 1.7), look_at (12, -10, 1.5). Orbited to 90 deg from the sun so the boulder is about half in shadow
     like Grok's; this already gave -6.1 PASS at 1837.
   - crash_mesa: unchanged (-20, 8, 3) -> (-4, 22.8, 7).
   - Lenses unchanged: 18 / 28 / 20 / 22 / 35 / 24 mm on the UE default 23.76 mm filmback.
4. **Everything else stays as at 1837**: geometry, walls, palette and sky (sky = the Grok targets' average Lab), shadow masses, FX, the
   fracture model, and the arena export for the engine (free radius 8.87 m).
   - Lit colour dE on close_rock / crash_mesa (5-8) is NOT tuned separately; see section e.

## c. FINAL acceptance criteria (each per angle unless noted; measured by the scripts named)
Measurement: `scripts/colour_check.py` v3 on the rendered stills + rock-mask pass (custom stencil 8). Targets: `config/targets/canyon/<angle>.json`.
- C1 Lab dE lit rock: CIEDE2000 between the median Lab of our lit rock pixels and the target's, <= 5.0. Lit / shadow = 2-means split on L*
  of the rock pixels.
- C2 Lab dE shadow rock: same method, <= 5.0.
- C3 Lab dE sky: median Lab of blue non-rock pixels (b* < -8) in the top 45 % of the frame, <= 5.0. Not applied to close_rock /
  crash_mesa, whose targets have no measurable sky.
- C4 Lit share: our lit fraction of rock pixels minus the target's, within +-8 points.
- C5 Texture density: Canny (40/110) edge pixels per rock pixel at 864 px frame height, eroded rock mask, within +-30 % of the target.
- C6 Edge orientation (NEW): share of rock edge pixels whose edge runs within +-25 deg of vertical (edge direction = Sobel gradient + 90 deg),
  within +-0.10 of the target, AND the 18-bin direction-histogram chi-square <= 0.15.
  - Target vertical shares: wide 0.777, mid 0.513, low 0.643, high 0.577, close_rock 0.305, crash_mesa 0.578.
- C7 WIDE composition: rock-mask pixels 57-77 % of the frame, sky (blue or cloud non-rock pixels) <= 17 %. WIDE only; our corridor rule,
  not the image's framing.
- C8 Hero-formation test (geometry, `scripts/vfeatures.py` hero_report), every mesa, wall and lobed boulder:
  - 3-8 vertical features after Gaussian smoothing (sigma = 3 % of the outline), spaced >= 25 deg (walls: >= 25/360 of their length);
  - <= 2 bands (a band = an isolated height step >= 2 % of size);
  - >= 60 % uninterrupted height.
- C9 Vertical rule (`scripts/ledge_check.py`): >= 3 vertical features visible (facing the camera, in frame, <= 300 m, >= 30 px tall) in
  >= 2 sheet views.
- C10 FX (`scripts/fx_timing_check.py` on the FX-only mask pass of the smash clip):
  - flash only on its scheduled frames (contact f24-25), none after the cut back;
  - ring drawings change only on 2s (outline width AND height);
  - fighter never behind the ring (depth margin >= 0 on every ring frame; currently 0.95 m);
  - dust: no frame-to-frame drop > 15 % of the 60-frame local peak (outside cut frames), and gone by the end;
  - every dust drawing set fades <= 15 % of its peak per drawing (gate in `scripts/paint_fx.py`).
- C11 Zero AI on rendered frames, and no ink outlines on standing scenery: by construction (material and post-process review), stated in the
  report.

## d. ASSUMPTIONS (each one is double-checked against the result after the build)
- A1 Grok's targets define STYLE (palette, texture, shapes, shadow character), not layout. Their framing is not our cameras, so composition
  is judged only by our WIDE corridor rule (C7).
- A2 The 27 Dec goalpost is superseded by the Grok texture targets for this pass. `default.json` (goalpost) stays only as a fallback for an
  angle with no file; every angle now has its own file.
- A3 Per-angle targets were measured inside hand-set rock boxes with a warm-hue mask. Ours are measured inside the rendered rock mask.
  The two masks differ slightly (sand or characters never enter ours; a little warm sky haze may enter theirs). That is treated as
  acceptable noise.
- A4 Lit share is fixed by CAMERA aim, not by moving the sun. The sun stays where WIDE passes, and changing it would ripple into every view
  and every fight.
- A5 The texture is world-space triplanar with world-fixed octaves, so it does not swim when the camera moves. Only the octave blend
  follows camera distance. (Checked by looking at the smash clip, whose camera cuts and moves.)
- A6 Edge density and orientation measure shading edges (plate value steps, cast-shadow borders) as well as painted lines, on both sides
  in the same way. So they compare "visual busyness and direction", not "line count".
- A7 Changing only the rock-detail texture and three camera aims will not break the criteria that pass at 1837 (hero test, vertical rule,
  FX, WIDE composition, sky dE). Geometry, FX and palette are unchanged.
- A8 The camera re-aims are linear interpolations between two measured aims. Lit share is assumed roughly linear in look-at y over that
  range.
- A9 A seam darkening of 0.42 stays warm brown after the grade LUT and never reads as black ink.
- A10 GPU: each spurt takes about 4 min of editor time (prio 2 in the shared GPU queue, with a preflight, RAM gate and lock), and the
  editor is closed after each.

## e. If a criterion still fails after the pass
The pass is built once, as planned. Failures are reported with their numbers and nothing is re-tuned, unless the orchestrator explicitly
reopens it. Proposed handling:
- Accept as KNOWN GAPS (reported, not blocking the freeze):
  - C1 lit dE on close_rock / crash_mesa up to 8. Their lit areas are small at these aims and one shared palette serves all angles;
    per-angle palette tuning is out of scope.
  - C3 sky dE on HIGH up to 7. HIGH's sky band is mostly pale horizon haze, which the target paints warmer.
  - C4 lit share within +-12 (instead of +-8) if the interpolated aim lands between: lit share depends nonlinearly on what enters the frame.
  - C5 / C6 within 1.5x their tolerance on far views (WIDE, LOW, HIGH). Distant walls are partly haze and mip-filtered.
- BLOCKING (would need the orchestrator's decision before freezing):
  - any FX failure (C10);
  - a WIDE composition failure (C7);
  - a hero-test or vertical-rule failure (C8 / C9);
  - the texture reading as black ink outlines (C11).
- After the report the orchestrator decides: freeze r7 as is (default), or a named exception.

## Build order (after approval; one pass, no plan changes)
Spurt 9 (already prepared, held in `review/gpu_queue/held_stepping/`) contains exactly section b. Release it at prio 2, then:
1. read the colour / texture / orientation / composition / FX reports;
2. run hero + vertical rule on the built assets;
3. check A1-A10 against the frames;
4. report the sheet path plus a per-criterion table to the orchestrator;
5. freeze r7 (pin assets_r7, freeze_set with a win note, verify all frozen releases);
6. retention: remove r5's frozen copy via the junction-safe deleter after a manifest check, logged.
If a spurt fails for a technical reason (editor crash, lost render), it is re-run unchanged. That is not a plan change.
