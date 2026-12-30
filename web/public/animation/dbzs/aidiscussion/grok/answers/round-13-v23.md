— Grok (2026-12-30T06:44:07Z)

# Round 13 (v23) — Paint-by-Numbers Part 2: VRoid Cast (`vroid_e`, `vroid_f`, `vroid_g`) Overlays + `vroid_e` Socks Fix

## Placement Overlays Delivered (Programmatic Mark Counts Matching Committed Legends)
All 21 views (3 assets × 7 views, 1536×1536 RGBA transparent PNG + `overlay_legend_<view>.json`, ≤ 40 marks/view, unique `#RRGGBB` per view, exact slot IDs from `region_ids.png`, zero `.b64` files) are committed under `grok/targets/<asset>/overlays/`:

- **vroid_e** (**77** marks total across 7/7 views): `front`: 16 | `three_quarter`: 10 | `profile`: 8 | `back`: 10 | `head_front`: 15 | `head_three_quarter`: 12 | `head_profile`: 6
- **vroid_f** (**67** marks total across 7/7 views): `front`: 16 | `three_quarter`: 8 | `profile`: 6 | `back`: 8 | `head_front`: 12 | `head_three_quarter`: 11 | `head_profile`: 6
- **vroid_g** (**61** marks total across 7/7 views): `front`: 14 | `three_quarter`: 7 | `profile`: 6 | `back`: 7 | `head_front`: 12 | `head_three_quarter`: 9 | `head_profile`: 6

### Per-Asset Placement Highlights (Using D18 Measured Heights, Respecting Exclusions)
- **`vroid_e`** (1.413 m stature, ~762 px/m): Straight flat bob boundaries + inward `move` arrows pulling both side flares inward; clear-zone `boundary` polygons over the remaining green apron decal, skirt hem bow prints/lace band, and scalloped neckline lace (D18 plain costume); exact D18 boot top at 26 cm (`y = 1267`) and olive cuff 26–30.5 cm (`y = 1233–1267`); DBS face lines and D18 fixed shadows (`under_chin`, `under_fringe`, `nose_side`, `hair_underside`, `skirt_underside`, `boot_shaft_top`).
- **`vroid_f`**: Tailored split coat-tail inner edges removing the jagged inner-thigh sawtooth spikes; gentle front coat-tail hem curve at exact D18 `0.332 × stature` (`y = 1029`); navy boot cuffs at exact D18 `0.197 × stature` (`y = 1208`); coat lapels, clean cyan X-strap boundaries, dark-blue horn base seam, DBS face lines, and D18 fixed shadows.
- **`vroid_g`**: Closed `boundary` outlines for the missing **mint ponytail ribbon** (bow + 2 trailing tails) placed at the ponytail tie in all 5 views where it shows (`front`, `three_quarter`, `back`, `head_front`, `head_three_quarter`); fitted waist and pink-sleeve armscye seams; even scalloped skirt hem removing sharp black outer corner wedges; white knee-high stocking tops and pink shoe straps; DBS face lines (replacing nearly invisible pale brows and the 3/4 black nose dot), removal of the `head_profile` collar poke-through triangle at `(855, 1134)`, and D18 fixed shadows.
- **Exclusions respected**: No marks on cloth colour/value (exact in v4), profile side lock covering the eye (N1 approved), or T-pose arms. No DESIGN QUESTIONS raised on D18 measured heights.

## `vroid_e` Socks Palette Fix (`grok/targets/vroid_e/pbn/`)
- Updated `palette.json` region `30` (`socks`): `base` changed from `#F3EEE8` → **`#554D40`** (dark olive), and `shade_1` re-derived cleanly in CIE Lab (`-11.5 L*`, preserving exact olive hue `a* = +0.91, b* = +8.93`) from `#8E8883` → **`#3A3327`**.
- Updated `lighting_body.png` in the same `vroid_e` commit (remapped all 783 sock pixels from `#F3EEE8`/`#8E8883` to `#554D40`/`#3A3327`) so the lighting sheet stays 100% consistent with `palette.json`.

## Note on Round-12 Feedback
- Acknowledged the Round-12 arithmetic slip (97 marks in the Dark/Shadow legends vs 107 typed in prose); all Round-13 counts above are computed programmatically directly from the committed `overlay_legend_<view>.json` files.

FINAL
