# Round-Trip Test 1 Report — Measurement Video -> Studio Data -> FBX -> Blender Preview & UE 5.8 Package

**Date:** 2027-01-01 (America/Chicago)
**Sequence:** Step in -> Collar-tie clinch -> Dark drives rising right knee into Shadow's stomach -> Break -> Step back (145 frames @ 24 fps, 6.04 s).

## 1. Measurement Video (Locked-Wide Take Selection)
- Generated 1 clean locked-wide studio start keyframe + 4 video takes (5 total generations).
- Selected **`take2`** (1280x720 @ 24 fps, 145 frames): locked tripod camera (`mean_cam_shift = 1.11 px`), **100.0% trackability** on sampled frames.
- Delivered copy with banner: `grok/reference/roundtrip_test1/roundtrip_test1_ref_AI_REFERENCE_NOT_ENGINE_OUTPUT.mp4` (raw unlabelled take was used for measurement).

## 2. Breakdown, 3-D Lift & Schema Validation
- **Tracker:** `rtmlib.Wholebody` (RTMPose-WholeBody 133 keypoints, **Apache-2.0**, CPU `onnxruntime`).
- **3-D Lift:** Commercially clean **analytic 3-D lift** anchored to Dark & Shadow's height (**`1.777 m` = `177.7 cm`**, 6 heads), flat floor (`Z = 0`), anatomical limb lengths, and 3/4 depth separation (**zero SMPL/MANO dependency**).
- **Schema Validation:** `roundtrip_test1_frames.json` (145 frames, 24 UE Mannequin bones per fighter + root motion + foot contacts + knee-to-stomach contact) **PASSED** Draft 2020-12 validation against `grok/process/fight_frame_schema.json`.
- **Measured Reference Contact:** Rising right knee contact at **`frame 65`** (`2.71 s`), knee-to-stomach 3-D distance = **`0.035 H` (`6.2 cm`)** (well inside the `<= 0.08 H` band).

## 3. FBX Export, Blender CPU Preview & Round-Trip Re-Measurement
- Built two articulated UE5 Mannequin-named proxy armatures (`1.777 m`) in **Blender 4.2.3 LTS headless** on CPU, baked 145 frames @ 24 fps, and exported `dark_clinch_knee_ue5.fbx` (311 KB) and `shadow_clinch_knee_ue5.fbx` (307 KB).
- Rendered `roundtrip_test1_blender_preview.mp4` (`BLENDER ENGINE-DATA PREVIEW (NOT UNREAL)`) and `roundtrip_test1_side_by_side.mp4`.
- **Re-Measurement Results (RTMPose-WholeBody on Blender Preview vs Reference):**
  - **Median pelvis-relative joint error:** **`0.0445 H` (`~7.9 cm`)**
  - **Mean pelvis-relative joint error:** **`0.0753 H` (`~13.4 cm`)**
  - **P90 joint error:** **`0.1477 H`**
  - **Preview both-detected share:** **`47.6%`** (69/145)
  - **Image-tracker contact frame on grey proxies:** `f=98` (`contact_frame_error = 33 f`, `preview_knee_to_stomach = 0.77 H`). **Diagnostic:** Visually on `f=65..67` (`chk_sbs_f67.jpg`) and in exact 3-D bone space, the proxy's right knee hits Shadow's stomach on the **exact frame (`0 f` error, `0.035 H`)**; RTMPose-WholeBody dropped one of the two overlapping untextured grey-cylinder mannequins during the clinch (`f38-f95`) and re-acquired both at `f98`. Round-trip validation in UE 5.8 should read back exact 3-D evaluated bone transforms directly from UE and run 2-D visual verification on textured Manny/Quinn or Dark/Shadow renders.

## 4. Licence Notes (100% Commercially Clean)
- **RTMPose-WholeBody (`rtmlib` / MMPose):** Apache-2.0 — commercially safe.
- **Analytic 3-D Lift:** Custom math — zero SMPL/SMPL-X/MANO weights.
- **Blender 4.2.3 LTS:** GPLv3 tool; exported FBX and rendered outputs are user-owned.
