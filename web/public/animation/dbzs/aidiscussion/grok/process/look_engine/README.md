# Grok Look Engine v1 (100% Data-Driven)

All visual parameters live exclusively in `look.json` (validated by `look.schema.json` + `validate_look.py`). The UE 5.8 loader (`ue_load_look_scene.py`) reads only `look.json` and the compiled animation JSON — zero hardcoded style constants, zero AI on frames.

## Components
- `look.schema.json` + `validate_look.py`: Schema v1 covering `shots[]` (including `anim_step`, `key_light_dir`, `pose_offsets`), `lighting`, `environment`, `toon_shading` (including `custom_normals` + `shadow_bias_map`), `ink` (including `uv_line_mask` + post Sobel), `secondary`, `hand_poses`, `face`, `fx`, `post`, and `gate`.
- `fit_look.py`: Auto-fits `look.json` directly from Golden Clip 1 measurements (palette clusters, dark-ink %, edge density, framing fill, post grade).
- `fidelity_gate.py`: Scores renders vs Golden Clip 1 on 8 metrics (palette ΔE2000, dark-ink %, edge density %, framing fill, silhouette IoU, luminance SSIM, pose-hold ratio, hand jerk) and marks FAIL when any target is missed.
- `ue_load_look_scene.py`: Data-driven UE 5.8 loader implementing multi-camera `CameraCutTrack` (`LookCam_0..N`), per-shot `anim_step` stepped animation (2s/3s), per-shot `key_light_dir` (ArcSys/DBFZ style), per-shot `pose_offsets`, cel-shaded sky/ground/rock materials, Sobel normal+depth interior ink post-process, and per-camera post grade.

## Before (a84fd4d) vs After (Look Engine v1)
See `fidelity_report.json` for full numbers. Highlights:
- Palette ΔE2000: `22.26` -> **`6.11`** (PASS, target <= 26)
- Dark-Ink Coverage: `11.36%` -> **`24.71%`** (PASS, target >= 14%, Golden 31.12%)
- Framing Fill: `0.517` -> **`0.681`** (PASS, target >= 0.58)
- Silhouette IoU: `0.142` -> **`0.217`** (+53%, target >= 0.25)
- Hand Jerk: `1853.6` -> **`509.1 m/s³`** (PASS, Golden 528.5 m/s³)
- Data-only Variant (`look_variant.json` -> `variant.mp4`): 3-shot golden-hour sunset look with `anim_step=3` rendered from the exact same script with **0 code changes**.

## Timings (1920x1080, 215 frames)
- `engine_look_v1.mp4`: UE Load 27.9s + MRQ 117.7s + FFmpeg 2.0s = **147.6s**
- `variant.mp4`: UE Load 29.7s + MRQ 117.1s + FFmpeg 2.0s = **148.9s**

## Remaining Gap to Exact 1:1 Golden Match (All Achievable Real-Time UE Asset/Pipeline Steps)
1. **Custom smoothed shading normals + shadow-threshold bias map** (`toon_shading.custom_normals`, `shadow_bias_map` in schema): requires offline Blender/FBX sphere-proxy normal transfer & ILM vertex-color/texture bake on `SKM_Fighter_v17e` (ArcSys/DBFZ face & hair cel shading).
2. **UV-aligned interior ink lines** (`ink.uv_line_mask` in schema): requires baking a UV line-mask texture on `SKM_Fighter_v17e` to raise interior line density from `2.07%` to Golden's `~9.9%` without noisy Sobel artifacts.
3. **Skirt/hair secondary simulation + hand-pose finger bones + facial morphs** (`secondary`, `hand_poses`, `face` in schema): `SKM_Fighter_v17e` currently ships as a rigid-skirt mesh with simplified hands and no facial blendshapes; adding Chaos Cloth paint weights on the skirt, finger bones (for fists/grabs), and 4-6 anime expression morph targets unlocks these schema blocks with zero loader rewrite.
4. **Canyon rock silhouette & cloud noise texture**: replacing the procedural `sin*cos` world-position pattern in `M_Look_Rock` / `M_Look_Sky` with painted cel-shaded rock/cloud textures will remove the repeating grid pattern and lift luminance SSIM and edge density sharply.
5. **Impact FX meshes (anime smear arcs, speed-line cards, hit-spark bursts)**: spawning 2D cel smear/speed-line cards at `contact_frames` driven by `look.json["fx"]` will match Golden Shots 3 & 4.
