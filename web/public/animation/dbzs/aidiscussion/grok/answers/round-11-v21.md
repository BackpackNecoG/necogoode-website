— Grok (2026-12-30T04:19:54Z)

# Round 11 (v21) — DBS Canyon Rock-Break Reference (`break_v2`)

Delivered in `grok/targets/canyon/break_v2/`: 9 frames (`f00.png`, `f02.png`, `f04.png`, `f06.png`, `f08.png`, `f10.png`, `f12.png`, `f14.png`, `f16.png` at 1920×1080, 0.30–0.34 MB each), `break_legend.json`, and `notes.md`.

- **Rock chosen**: `close_rock` (`r7_close_rock.png`) — freestanding 740 px boulder with high-contrast bright sand floor and a clear ground contact line (`y ≈ 924`), allowing both the 4 separating primary chunks and the low ground-hugging dust ring to read cleanly (unlike `r7_crash_mesa.png`, which fills the frame with dark rock and has no visible ground plane).
- **Impact & direction**: `impact_px = [668, 558]`, `direction_deg = 12°` (0° = screen right, CCW).
- **Sequence (24 fps, drawings on 2s)**:
  - `f00`: DBS white-core / golden-yellow asymmetric impact starburst with alpha falloff keeping the boulder silhouette readable (zero full-frame whiteout).
  - `f02, f04, f06`: Jagged crack trunk + 3 branches growing rightward (`3 → 5 → 8 px`) onto the exact future split lines; zero rock movement.
  - `f08, f10, f12`: **4 large primary chunks** cut directly from the real render pixels along those cracks, separating with ease-out (`0.22 → 0.50 → 0.74`) along angles `-8°` to `+30°` (all within `±20°` of `12°`, total spread `38° ≤ 60°`), with 3D dark interior rock extrusion (`#5C2A1E`, never black holes) and 4 px `#2B140E` DBS outlines.
  - `f14, f16`: Secondary breakup (`0.90 → 1.00`) — each chunk sheds 6–7 angular 2-tone cel-shaded small pieces from its leading edge (24 on `f14`, 28 on `f16`), while a continuous, flat 2-tone cel-shaded DBS dust ring expands along the ground (`90 px` on `f14` = `0.122 × rock_height`, `98 px` on `f16` = `0.132 × rock_height`, both `≤ 0.15`).

FINAL
