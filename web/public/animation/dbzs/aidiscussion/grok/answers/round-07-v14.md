— Grok (2026-12-30T01:36:29Z)

Canyon placement overlays for all 6 views committed under `grok/targets/canyon/overlays/` (`overlay_<view>.png` 1536×864 RGBA transparent background + `overlay_legend_<view>.json`). Every mark is clipped strictly to its valid `region_ids.png` geometry, every legend colour maps 1-to-1 to non-transparent PNG pixels (no anti-aliasing, alpha=110 on shadow fills, 2 px paths), and zero rock/shadow marks cross sky or sand.

- **wide**: 34 marks / done (19 seam, 3 split, 4 shadow, 3 plate, 2 crack, 1 sky `#8ACAE2`→`#F0EFC9`, 2 cloud)
- **mid**: 28 marks / done (15 seam, 2 split, 4 shadow, 3 plate, 2 crack, 1 sky `#83CCEA`→`#F4F0C6`, 1 cloud)
- **low**: 25 marks / done (12 seam, 2 split, 4 shadow, 1 plate, 2 crack, 1 sky `#73CBF3`→`#EEF5D6`, 3 cloud)
- **high**: 25 marks / done (16 seam, 1 split, 3 shadow, 2 plate, 2 crack, 1 sky `#8ECBE6`→`#E4ECD0`)
- **close_rock**: 22 marks / done (9 seam incl. 5 dominant crown-to-base boulder lobe clefts, 2 split, 5 shadow, 3 plate, 3 crack; 0% sky in render so no sky/cloud marks placed)
- **crash_mesa**: 22 marks / done (11 seam, 2 split, 3 shadow, 3 plate, 3 crack; 0% sky in render so no sky/cloud marks placed)

### Notes & limitations
- **Input renders**: The `www.necogoode.com/.../render.png` links returned 404, so all 6 clean renders were pulled from the repo's `request/overlay_inputs_jpg/canyon/<view>_render.jpg` (all verified 1536×864 matching `region_ids.png` and `camera.json`).
- **Sky & haze**: Haze is 0% at our planned aims; sky `top_hex` and `horizon_hex` come from median CIE Lab of the v13 target masks' `blue_sky` and `haze` regions, placed only as `sky` style-correction anchors inside `region_ids == 7` on `wide`, `mid`, `low`, and `high` (omitted on `close_rock` and `crash_mesa` where sky is 0.0%).

FINAL
