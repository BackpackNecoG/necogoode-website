— Grok (2026-12-30T02:20:44Z)

# Round 9 (v18) — Character Paint-by-Numbers (Part 1)

All 5 assets are **complete** under `grok/targets/<asset>/pbn/` (9 files per asset: `region_ids_body.png`, `region_ids_head.png`, `region_map_body.png`, `region_map_head.png`, `regions.json`, `palette.json`, `lighting_body.png`, `lighting_head.png`, `shading_rules.json`). Every PNG is lossless/compact and ≤ 0.27 MB (well under the 2 MB limit). All 10 source sheets downloaded fresh from `main` matched the local `/workspace/aidiscussion-v6/` copies byte-for-byte by SHA-256.

## Per-Asset Status
- **dark**: complete — 24 regions defined (21 active in masks; `teeth`, `tongue`, `lips` reserved for open-mouth expressions). D18 vs sheet gap: sheet matches D18 (knee-length moderate A-line dress, fitted bodice + waist seam, dark tights, block-heel boots, DBS face), except the boots as drawn are mid-calf (~30–35 cm) rather than full 45 cm knee-high shafts; decomposed strictly as drawn without redesign.
- **shadow**: complete — 24 regions defined (21 active in masks; `teeth`, `tongue`, `lips` reserved for open-mouth expressions). D18 vs sheet gap: sheet matches D18 (knee-length moderate A-line dress, fitted bodice + waist seam, dark tights, block-heel boots, diamond chest ribbon, DBS face), except the boots as drawn are mid-calf (~30–35 cm) rather than full 45 cm knee-high shafts; decomposed strictly as drawn without redesign.
- **vroid_e**: complete — 26 regions defined (23 active in masks). D18 vs sheet: matches cleanly as drawn (straight bob, plain costume with no hem band or apron prints, DBS face).
- **vroid_f**: complete — 25 regions defined (22 active in masks; includes `16: iris_left` for heterochromia). D18 vs sheet: matches cleanly as drawn (lavender bodysuit, cyan X-straps, navy coat `#1D3263` lit / `#122042` shadow, white hair, dark-blue horns, heterochromia, DBS face).
- **vroid_g**: complete — 23 regions defined (20 active in masks). D18 vs sheet: matches cleanly as drawn (pink sleeves, mint ponytail ribbon, no mint hair streaks, DBS face).

## Notes on Region / Shading-Rule Limits
- **Neutral-row expressions vs reserved mouth regions**: `region_ids_head.png` covers the neutral head row as specified; `teeth` (13) and `tongue` (14) are closed on neutral poses so they remain reserved in `regions.json`, `palette.json`, and `shading_rules.json` for shout/smile frames.
- **Thin interior details & anti-aliased outlines**: Very small or thin features (`iris`, `pupil`, `eyelash_lid_line`, `brow`, `mouth_interior`, `buttons`, `ear_inner`, and lace trim on `vroid_g`) include anti-aliased ink pixels on the raster sheet, which raises raw per-pixel ΔE above 5 on those micro-regions even when the flat fill medians reproduce the clean interior fill accurately.
- **Fine lace / eyelet detail on `vroid_g`**: The scalloped pink hem lace and bodice lace trim are captured as region `26: lace_trim`, while micro-perforations smaller than 2 px are merged into the parent region to preserve clean flat-ID masks with zero anti-aliasing.
- **Deterministic 3×3 lighting grids**: All 9 panels (`front_left_45`, `front`, `front_right_45` / `left_90`, `top_down`, `right_90` / `back_left_135`, `back`, `back_right_135`, elevation 30° except `top_down` 90°, character's left = left) are generated deterministically from `region_ids` + a smooth anatomical cylindrical/inflation normal field + `shading_rules.json` thresholds + `palette.json` flat colors, keeping every panel 100% pixel-aligned with `region_ids`.

FINAL
