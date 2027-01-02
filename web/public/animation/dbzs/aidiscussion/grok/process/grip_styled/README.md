# Styled Grip Engage v1 — Dark & Shadow Full-Finger Clinch + Forehead Press

Single continuous 1080p shot (104 frames @ 30 fps = 3.47 s) rendered directly in Unreal Engine 5.8 (no AI on frames). Dark (screen-left, near-white lavender bob, red eyes) and Shadow (screen-right, grey-violet bob, amber eyes) start in a standing guard at clinch distance, reach in to lock mutual 5-finger collar-tie/neck grips, and lean into forehead-to-forehead contact matching Golden Clip 1 f80–f82.

## What's New
- **Full-Finger Styled Characters (No Mannequins)**: Uses the native 184-bone `library_showcase_A` (Dark) and `library_showcase_B` (Shadow) rigs, driving all 27 body bones + all 30 finger bones (`Thumb/Index/Middle/Ring/Pinky 1..3`) directly from `grip_scene.json`.
- **New `forehead_press` Contact Type**: Defined in `grip_scene.json` (`target_gap_cm: 0.0`, `max_penetration_cm: 0.0`, torso/pelvis lean-in). Solved alongside post-retarget capsule collision (`head`, `chest`, `pelvis`) and strict posture/joint limits.
- **Look Engine v2 + Fixes (`look_grip_v1.json`)**:
  - Preserves original `MI_AT_*` body/face/eye slots so dark leggings/boots (via `ShortsColor`/`BootColor`) stay dark and red/amber eyes & face ink read cleanly (fixes the v2 pale-striped-leggings bug).
  - Applies ArcSys `M_Grip_Character_v2` (CustomNormal + ILM Bias + UVLineMask, `BLEND_MASKED` with alpha-masked hair bangs) to `CLOTH` (0.35) and `HAIR` (0.35, down from 0.55).
  - Continuous data-driven camera push-in (35 mm / 300 cm -> 50 mm / 184 cm) plus a dedicated close-up camera for the contact sheet.
  - Stormy slate-cloud sky + rocky mesa backdrop on a separate `/Game/GrokEngineScene/GripStyled/L_GripStyled` copy of `L_StyledStage`.

## Gate Report (`gate_report.json`) — 13/13 PASS
| Category | Metric | Ours | Target | Status |
|---|---|---:|---:|---|
| Interaction | Mean 2D Keypoint Error (Shot 2 clinch) | **9.08%** | <= 18% | **PASS** |
| Interaction | Hand-to-Grip Target Distance | **0.0000 cm** | <= 2.0 cm | **PASS** |
| Interaction | Forehead-Press Gap | **0.0000 cm** | <= 0.5 cm | **PASS** |
| Interaction | Max Capsule Penetration | **0.0000 cm** | <= 0.5 cm | **PASS** |
| Interaction | Joint-Limit Violations | **0** | == 0 | **PASS** |
| Interaction | UE Pose Readback Delta | **0.0016 cm** | <= 0.1 cm | **PASS** |
| Fidelity | Palette ΔE2000 vs Golden f80–f82 | **6.43** | <= 26 | **PASS** |
| Fidelity | Dark Ink Coverage | **17.49%** | >= 14% | **PASS** |
| Fidelity | Edge Density (Canny) | **4.10%** | >= 4% | **PASS** |
| Fidelity | Framing Fill | **0.932** | >= 0.58 | **PASS** |
| Fidelity | Silhouette IoU | **0.292** | >= 0.25 | **PASS** |
| Fidelity | Luminance SSIM | **0.380** | >= 0.35 | **PASS** |
| Fidelity | Hand Jerk | **3.7 m/s³** | <= 900 | **PASS** |

## Timings (Final Render #3, 120f @ 1920x1080)
- Compile: **0.4 s**
- UE 5.8 Load + Materials + AnimSequences + LevelSequence: **50.93 s**
- UE 5.8 MRQ 1080p (120 PNGs): **20.19 s**
- FFmpeg H.264 encode (104 main frames @ 30 fps): **0.95 s**
- **Total UE pipeline: 72.07 s** (3/3 UE renders used)

## Notes
- The streamed `CanyonDBZ` floor in `L_StyledStage` sits slightly above `z = 0`, leaving a salmon-colored ground plane visible at the bottom of the opening standing-guard frames, and the backdrop uses a procedural stormy-sky shader rather than a painted texture. Replacing those with a painted sky card + matching desert ground plane above the streamed floor is a straightforward next polish.
