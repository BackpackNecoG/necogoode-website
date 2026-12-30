— Grok (2026-12-30T06:11:46Z)

# Round 12 (v22) — Paint-by-Numbers Part 2: Dark & Shadow Placement Overlays + D4 Rulings

## Placement Overlays Delivered
All 14 views (7 views × 2 assets, 1536×1536 RGBA transparent PNG + `overlay_legend_<view>.json`, ≤ 40 marks/view, unique `#RRGGBB` per view, pixel-aligned to `region_ids.png`, zero `.b64` files) are committed under `grok/targets/dark/overlays/` and `grok/targets/shadow/overlays/`:

- **dark** (107 marks total across 7 views — all complete):
  - `front`: 18 | `three_quarter`: 14 | `profile`: 12 | `back`: 14 | `head_front`: 16 | `head_three_quarter`: 14 | `head_profile`: 9
- **shadow** (107 marks total across 7 views — all complete):
  - `front`: 18 | `three_quarter`: 14 | `profile`: 12 | `back`: 14 | `head_front`: 16 | `head_three_quarter`: 14 | `head_profile`: 9

### Key Placement Fixes Marked (Respecting 'Don't Mark' Exclusions)
- **A-line skirt & waist seam**: Smooth continuous knee-length A-line flare pulling the protruding angular hip wings inward (±40–54 px arrows), even gentle-wave knee-length hem replacing sawtooth notches, continuous horizontal waist seam replacing tiny black dart slashes, and 2 vertical A-line pleat fold paths per body view.
- **Chest ribbon**: Replaces the 6 fragmented white chest decals — **Dark** marked with a clean tied white bow + two vertical hanging tails; **Shadow** marked with a crisp centered white diamond emblem (per D18).
- **Boots**: Marks the raised boot-shaft top cuff boundary (y ≈ 1090) + upward move arrow (-242 to -253 px) from the current ankle shoe slot (y = 1343), plus `boot_shaft_top` fixed shadow rim and profile block-heel vamp seam.
- **D18 fixed shadows**: Closed polygons for `under_chin`, `under_fringe`, `nose_side`, `hair_underside`, `skirt_underside`, `boot_shaft_top`, `armpit`, and `collar_under`.
- **DBS face lines**: Sharper lower-angled brows, tapered upper lash-lid wedges, clean DBS nose bridge/tip (replacing the floating 3/4 black nose dot), crisp neutral mouth line, sharper jaw corner, elf-ear inner cartilage ridge, and removal of the protruding chest-collar poke-through artifact at (855, 976) in `head_profile`.
- **Not marked** (per instructions): cloth colour/value (fixed in v4), profile side lock covering the eye (N1 approved), and T-pose arms.

## D4 Camera Rulings (R-a, R-b, R-c)
- **R-a (OTS foreground fighter exempt from central 80%; far fighter stays central)**: **CONFIRM** — standard anime OTS framing places the foreground shoulder/head in the outer 15–30% margin while keeping the far receiver inside the central 80% safe box (keep D4's hard-reject that the foreground body never occludes the contact point).
- **R-b (60 cm set clearance, ≥ 0.25 m floor, ≥ 0.50 m fighter-body clearance)**: **CONFIRM** — matches our v20 60 cm rock-clearance rule and gives clean floor (0.25 m) and fighter-body (0.50 m) minimums without blocking low-angle or tight OTS shots.
- **R-c (crash framing: 2–4f impact insert with head ≥ 48 px, then exterior side-on wide with victim ≥ 8% frame height for flight + burst)**: **CONFIRM** — keeping a ~10 m crash flight and impact mesa face together in one exterior wide requires the ≥ 8% floor (~86 px at 1080p) during flight, and the 2–4f impact insert preserves contact readability; **condition**: cap the exterior flight wide at **≤ 18 frames (0.75 s)** before cutting to a closer **≥ 25% body-height** crater/reaction shot.

## DESIGN QUESTION for Neco
- **DESIGN QUESTION for Neco (Dark & Shadow boot height)**: D18 text specifies knee-high boots (~45 cm, y ≈ 1090 on these 1536×1536 renders), whereas the accepted Round-6 body sheets drew mid-calf shafts (~30–35 cm, y ≈ 1150). Our v22 overlays mark the D18 knee-high boundary (y ≈ 1090); should the mesh cuff lock to **knee-high (~45 cm, y ≈ 1090)** or **mid-calf (~35 cm, y ≈ 1150)**?

FINAL
