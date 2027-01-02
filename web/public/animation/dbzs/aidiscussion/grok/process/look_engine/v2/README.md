# Grok Look Engine v2 — ArcSys/DBFZ Custom Normals, UV Ink Lines & Animation Style

100% data-driven (`look_v2.json` + `look.schema.json`), scripted headless Blender 5.2 bake, UE 5.8 render, zero AI on frames.

## What Was Added in v2
- **Item 1 (Custom Smoothed Face/Hair Normals + ILM Shadow-Threshold Bias Map)**:
  - `bake_v17e_arcsys_maps.py` runs headless in Blender 5.2 on `SKM_Fighter_v17e.fbx` (26.85s, zero manual steps) and bakes 1024x1024 `T_Look_CustomNormal_<CLASS>.png` (analytic sphere-proxy normals for FACE, smoothed hair-clump radial normals for HAIR) and `T_Look_ILM_Bias_<CLASS>.png` (R=shadow bias, G=rim mask, B=softness).
  - Wired into `M_Look_Character_v2` with `CustomNormalWeight` and `ShadowBiasStrength` controlled strictly from `look_v2.json` (toggleable on/off in data).
- **Item 2 (UV-Aligned Interior Ink Line-Mask Textures)**:
  - `bake_v17e_arcsys_maps.py` rasterizes mesh crease/dihedral edges and UV seams into 1024x1024 `T_Look_UVLineMask_<CLASS>.png` (`CLOTH` 11.64%, `HAIR` 43.08%, `FACE` 2.45%, `BODY` 15.45%).
  - Sampled in `M_Look_Character_v2` with per-class `UVLineWeight` and `UVLineThreshold` from `look_v2.json["ink"]["uv_line_mask"]`.
  - Lifted `edge_density_pct` from **`2.07%`** (v1 FAIL) -> **`8.45%`** (v2 **PASS**, Golden `9.92%`).
- **Item 3 (Animation Style Comparison + `anim_style` Data Block)**:
  - `anim_style_compare.py` quantified Golden vs v1 across pose holds, spacing/ease contrast, snap ratios, smear bursts, arc turn degrees, limb extension, and line-of-action tilt.
  - Added `look_v2.json["anim_style"]` (`timing_curve_power=1.65`, `hitstop_frames=3`, `anticipation_frames=3`, `anticipation_pullback=0.24`, `exaggeration_scale=1.18`, `hold_pattern=[2,2,3]`), lifting `spacing_contrast_ease_ratio` from `2.01` -> `3.30` (Golden `2.64`) and `smear_burst_frames` from `144` -> `157` (Golden `159`).

## Score Table (Golden / v1 / v2 / Target)
| Metric | Golden | v1 | v2 | Target | v2 Status |
|---|---:|---:|---:|---|---|
| Palette ΔE2000 | 0.00 | 6.11 | **4.45** | <= 26 | PASS |
| Dark-Ink % | 31.12% | 24.71% | **20.38%** | >= 14% | PASS |
| Edge Density % | 9.92% | 2.07% | **8.45%** | >= 4% | **PASS** (was FAIL) |
| Framing Fill | 0.965 | 0.681 | **0.833** | >= 0.58 | PASS |
| Hand Jerk (m/s³) | 528.5 | 509.1 | **509.1** | <= 900 | PASS |
| Silhouette IoU | 1.000 | 0.217 | **0.184** | >= 0.25 | FAIL |
| Luminance SSIM | 1.000 | 0.089 | **0.037** | >= 0.35 | FAIL |
| Spacing Ease Contrast | 2.64 | 2.01 | **3.30** | >= 2.15 | PASS |
| Snap p90/median | 1.89 | 2.29 | **2.05** | ~1.9 | PASS |
| Smear Burst Frames | 159 | 144 | **157** | ~159 | PASS |

## Timings
- Headless Blender 5.2 bake (12x 1024px maps): **26.85s**
- UE 5.8 Load + Material Build: **33.60s**
- UE 5.8 MRQ 1080p (215 frames): **117.66s**
- FFmpeg H.264 encode: **2.32s**
- Total v2 render: **153.59s**
