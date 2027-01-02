# Grok Interaction Engine v1 — Full-Finger Grips, Coupled Contacts & Post-Retarget Collision

Data-driven character interaction engine targeting UE5 `SKM_Quinn_Simple` (89 bones, full 30-bone 5-finger hands). All scene, hand-pose, contact-constraint, joint-limit, and collision parameters live in `interaction_scene.json`.

## What Works in v1
1. **Full-Finger Skeleton & Data-Driven Hand Poses**: Retargeted onto UE5 `SKM_Quinn_Simple` (53 driven bones/actor including all 30 finger bones: `thumb/index/middle/ring/pinky_01..03_l/r`). Named hand poses (`open`, `fist`, `guard`, `grip_neck`, `grip_collar`, `underhook`) defined by curl/oppose/spread values in `interaction_scene.json`.
2. **Interaction Contact Constraints + Analytic 2-Bone IK**: Scene JSON `interaction_constraints[]` pins both fighters' hands to partner `neck_01` offsets with coupled pull dynamics, solved by analytic 2-bone arm/leg IK (**`0.000 cm`** max grip error vs `<= 2.0 cm` target).
3. **Post-Retarget Capsule Collision (UE World Space)**: Capsules on `head`, `chest`, and `pelvis` resolved iteratively every frame on the final UE-space skeleton with allowed-contact pairs (`hand <-> neck_01`, `head <-> head` touching allowed at `<= 0.0 cm` penetration). **`0.0000 cm`** max penetration — zero head merging, zero torso pass-through.
4. **Posture & Joint Limits (No "Horse" Poses)**: Hard limits on `pelvis_pitch_deg [-22, 22]`, `spine_total_pitch_deg [-28, 30]`, `spine_twist_deg [-42, 42]`, `head_upright_bias 0.65`, `elbow_hinge_deg [5, 148]`, `knee_hinge_deg [2, 145]`. **`0`** joint-limit violations across all 102 frames.
5. **Pose Gate vs Golden (`pose_gate_v1.py`)**: Extracts Golden Clip 1 2D keypoints via local RTMPose (`rtmlib`) and scores projected UE joints from the matched camera.

## Gate Report (`gate_report.json`)
| Metric | Ours | Target | Status |
|---|---:|---|---|
| **Hand-to-Grip-Target Distance** | **0.000 cm** (max & mean) | <= 2.0 cm | **PASS** |
| **Max Capsule Penetration** | **0.0000 cm** | <= 0.5 cm | **PASS** |
| **Joint-Limit Violations** | **0** | == 0 | **PASS** |
| **Mean 2D Keypoint Error (% body H)** | **23.83%** (Shot 2 Clinch: **8.14%**, Shot 4 Kick: 30.06%) | <= 18.0% | **FAIL** |

Overall Gate: **FAIL** (3/4 PASS; Shot 2 Clinch passes at **8.14%**, Shot 4 Kick fails at 30.06% due to horizontal framing/side offset).

## Timings (102 frames @ 1920x1080, Plain Studio Stage)
- Compiler + Pose Gate: **< 1.0s**
- UE 5.8 Load + AnimSequence + LevelSequence: **22.27s**
- UE 5.8 MRQ 1080p (101 PNGs): **14.52s**
- FFmpeg H.264 encode: **0.78s**
- **Total UE render pipeline: 37.57s**

## What's Left for v1.1
1. **Wrist palm-inward orientation**: Add explicit wrist aim (`palm_normal -> -neck_radial`) so the 5 curled fingers wrap flush inward around the partner's neck instead of angling slightly outward.
2. **Shot 4 kick side & framing alignment**: Match the left/right screen placement and wider camera distance (~320 cm) for Shot 4 so `shot4_kick_pct_h` drops below 18% (passing the full 4/4 pose gate).
3. **Strip inherited `ExponentialHeightFog`** from `L_InteractionStage` for higher plain-stage contrast.
