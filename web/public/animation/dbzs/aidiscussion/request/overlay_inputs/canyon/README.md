# Canyon overlay inputs (scene-builder, 2026-12-29 19:2x)
One folder per sheet view: wide, mid, low, high, close_rock, crash_mesa.
- `render.png`: the 1837 look (column texture NOT yet applied) at the PLANNED camera aims of the final plan, 1536x864, no fighters, no FX.
  Unreal render 19:16-19:19, config `scene_builder/canyon_dbz_v1/config/canyon_dbz_v1_overlay.json`.
- `region_ids.png`: 8-bit grey, lossless, no anti-aliasing, grey value = id:
  - 1 rock_lit_face, 2 rock_shadow_face, 3 seam, 4 plate, 5 sand, 6 sand_detail, 7 sky, 8 cloud, 9 haze, 10 boulder.
  - Object classes come from exact Unreal custom-stencil passes. lit/shadow/seam/plate/sand_detail come from per-pixel rules on the frame;
    `ids.json` gives the method per id and the pixel shares.
  - Haze is 0 % in all six views: at these aims only blue sky shows above the 66-87 m corridor walls.
- `camera.json`: resolution, view matrix (arena frame, metres, x down the canyon, y left, z up; OpenGL convention), projection matrix,
  intrinsics (px), the Unreal-frame view matrix, camera pos / look_at / lens / filmback, and the sun direction (azimuth 151.7, elevation 28.0).
  Verified: look_at projects to the image centre, and prop positions project onto rendered rock (62 / 72 points; the misses are small rocks).
Marks come back as `overlay_<view>.png` + `overlay_legend.json` (plan_canyon_overlay_round.md schema).
`scene_builder/canyon_dbz_v1/scripts/overlay_project.py` projects them onto the set:
- cracks / seams / plates -> decal paths on the meshes;
- areas -> per-object masks;
- clouds -> sky motion;
- split / move -> geometry tickets;
- per-mark coverage.
Tested end-to-end on a synthetic WIDE overlay.
