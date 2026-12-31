# T3 "outline all hair": build draft for the trio (unreal-target, 2026-12-31)
Neco decided: "Yes, outline all". Target: light-edge inked coverage ≥ 90 % (sheet 91–99 %); outer width stays about 2.7–3.0 px at H310 (already matching).
Scope: hair outline only. Ears, eyes, nose, mouth, face marks, hull width and ink colour are unchanged.
Evidence (zero AI, Unreal, locked AnimeStd path):
- `SBS_T3_outline_all_{dark,shadow}_t3v1.png`: four rows at the same H (sheet / locked / A / B), plus H648 close-ups.
- `T3_measure_t3v1.json`: the numbers below.
- `T3_dark_B_H648_missed_edges_red.png`: green = inked silhouette edge, red = un-inked.

## How the outline works today (current code)
`anime_toon_lib.py` line 396. The inverted hull (`hull_cm` 0.3, screen-scaled, ink #1F1716) is drawn only on hair slots that start with a `cfg.hull_hair_slots` prefix (default HairBack only). Every `__hair_front` split slot is always excluded.
So the front clumps (`F00_000_Hair_00_HAIR_01/02`) and all fringe slots get no outline. That is the 30–37 % (Dark) / 49–74 % (Shadow) coverage.

## Options measured (same views, same measure code as STYLE-01)
| Light-edge inked %, H310 (yaw 0 / 45 / 90) | Dark | Shadow | Outer px Dark / Shadow |
|---|---|---|---|
| Approved sheet | 91 / 91 / 96 | 91 / 95 / 99 | 2.77–2.86 / 3.62–3.84 |
| LOCKED now | 30 / 35 / 37 | 49 / 67 / 74 | 2.74–3.03 / 2.90–4.25 |
| **A**: cfg `hull_hair_slots` += `F00_000_Hair_00_HAIR` | 75 / 66 / 73 | 86 / 91 / 85 | 2.62–2.90 / 3.22–3.75 |
| **B**: A + `hull_hair_front: true` | 73 / 68 / 77 | 86 / 95 / 94 | 2.64–2.90 / 3.23–3.75 |

- **A is config only** (two profile keys per twin). No ink crosses the eyes or the face in the H648 close-ups.
- **B** needs a new flag in `anime_toon_lib.py`. It is already added and **default OFF** (backup `anime_toon_lib.py.bak_hullfront`), so with the flag absent the code path is identical; lib_guard re-proves this on the next fight render. For Dark, B adds about 0 to 4 points over A. It also draws dotted, broken lines inside the fringe (H648 yaw 0 close-up).
- **Neither A nor B reaches 90 % on Dark.** The miss map shows why: the remaining un-inked edges are the outer edges of the side locks and the strand tips. These are thin hair cards. An inverted hull extruded along the normals gives almost no line where a card is seen edge-on, so this is a geometry limit, not a width setting.

## Proposed build (for trio agree / disagree)
1. **Adopt A now**: add `"F00_000_Hair_00_HAIR"` to `hull_hair_slots` in the dark_v17e / shadow_v17e look profiles and in the AnimeStd job cfg. This is a config change. It moves Shadow to 85–91 % and Dark to 66–75 %, with width unchanged. Do not adopt B: it adds little and introduces fringe dots.
2. **C, to reach ≥ 90 % on card hair**: a screen-space hair silhouette line in the same look pass.
   - Each hair slot writes a stencil value (CustomDepth-Stencil, e.g. 3).
   - A post-process material draws ink #1F1716 where a hair-stencil pixel borders a non-hair pixel (background, or skin through a gap), with width in px from the same token (about 2.8 px at H310, screen-scaled like the hull).
   - The inverted hull stays as it is for the body; C only adds edges the hull cannot draw.
   - Risk: lines between hair and face skin (the fringe over the forehead). The sheet draws those, so it may be wanted; the trio should say whether hair→skin borders get ink or only hair→background.
   - Cost: one post-process material in `anime_toon_lib.py` + a stencil write per hair slot. Then one STYLE-01 re-render (~5 min) and this same measure.
3. Pass condition: light-edge inked ≥ 90 % at H310 yaw 0/45/90 for both twins; outer width within the 2.6–3.1 px (Dark) / 3.2–3.9 px (Shadow) band; no ink crossing the eyes in the H648 close-ups; STYLE-01 contact sheet rebuilt with no missing cells; lib_guard reference frames unchanged for profiles without the new keys.

## C17 (nose core): not reproduced, nothing to fix on the locked path
- STYLE-01 renders through the locked tt17f path (v17e ears + L0 face). There the nose core is near-black at every front size, e.g. #100810 at H648 (ΔE00 5.5 to the ink token, darker than the token), and the stroke is present from H80 to H648.
- The fight profile dark_v17e passes FACE-LOCK with the locked face marks (daaddcff645d).
- C17 was measured on the earlier 1616 turntable (the tt17e job, before the L0 face was added to that job). I propose closing C17 as "fixed by tt17f / L0 face marks", with this sheet as evidence. One open point: the core is darker than the token (ΔE00 5.5). If the trio wants the core exactly #1F1716, that's a face-mark ink setting, and face marks are locked, so I made no change.
