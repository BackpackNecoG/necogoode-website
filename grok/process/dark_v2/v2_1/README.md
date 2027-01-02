# Dark_v2.1 (`SKM_Dark_v2`) — Character Art Fix Pass

Second-pass upgrade of Dark (`SKM_Dark_v2` on the existing 184-bone `library_showcase_A_Skeleton`, 1.777 m, 6-head proportions) addressing every gap flagged in the v2.0 visual review. Pure Blender 5.2 headless + UE 5.8 MRQ (`1920x1080`), **zero AI on rendered frames, zero paint-over, zero golden-pixel compositing.** Old `library_showcase_A`, `L_HeroF82`, and live stage PID 20380 remain intact.

## What Changed in v2.1

1. **Hair (Volumetric Golden Lavender Bob + Parted Brow-Level Bangs + Spring Swing):**
   - Replaced the 30 thin spiky strips and 13 eye-slicing bangs with **10 broad, thick, rounded volumetric bob clumps** (`n_seg=14`, ~6 cm wide, softly curving inward at the jawline), **2 broad cheek-framing side locks**, and **6 parted anime bangs** ending cleanly at brow level (`z = 1.606..1.622`) with clear parting gaps over both eyes.
   - Built **`M_DarkV2_HairCel`** calibrated in linear RGB to golden's lavender palette (`#E6D9F2` lit -> linear `(0.799, 0.701, 0.896)`; `#A993C8` shadow -> linear `(0.397, 0.292, 0.584)`) with a camera-relative top-left key light so every angle gets a crisp 2-tone lavender cel shadow band plus the crown angel-ring highlight.
   - Added damped spring-mass swing curves on `Acc_Bang*` and `Acc_Curl*` chains in `AS_DarkV2_HairSwing` (derived from `AS_engine_both_active_dark`) and verified hair swing across a 3-frame strike strip (`hair_swing_strip.jpg`).
2. **Thick 3D Elf Ears (`DarkV2_Ear_SKIN` + `M_DarkV2_EarCel` + `T_DarkV2_Ear`):**
   - Upgraded ear rim thickness and recessed inner bowl depth, rooted slightly deeper so the base tucks naturally behind the side hair.
   - Assigned a dedicated UV unwrap (`u` = root-to-tip, `v` = cross-section) and procedural 1024x1024 `T_DarkV2_Ear` texture with warm skin rim, rose-tan inner bowl shadow, deep concha pocket, and crisp anime inner-ear ink contour lines.
3. **Face Artifacts, Golden Eye Ratio & Blink Fix:**
   - Built **`M_DarkV2_SkinCel`** (clean 2-tone anime porcelain cel skin with `used_with_skeletal_mesh` + `used_with_morph_targets` enabled), completely eliminating the brown neck UV-bleed patch.
   - Repainted `T_DarkV2_FaceEyeline` and `T_DarkV2_FaceEyelash` strictly inside UV margins (`t in [0.08, 0.90]`), removing the floating outer black lash mark and reducing lower-lash overshoot.
   - Reduced eye scale by ~12% toward golden's eye-to-face ratio (`1.06x X, 1.12x Z`) and softened the neutral gaze.
   - Added corrective blink deltas on `Fcl_EYE_Close*`, `Fcl_EYE_Joy*`, and `eyeBlinkLeft/Right`.
4. **Widened f82 Clinch Nose Gap (`AS_HeroF82_A_v21`, `AS_HeroF82_B_v21`):**
   - Widened root X separation by `+4.4 cm` (`±2.2 cm` each) so the foreheads/bangs meet cleanly while the noses are clearly separated and the hands still wrap the neck.
5. **Turnaround Headroom & Softer Mid-Calf Skirt:**
   - Backed turnaround cameras to `430 cm` (and moved `SoloSkyCard_PosY` to `Y=560`) so all 4 views show full head-to-toe framing with crown headroom.
   - Extended the gothic skirt hem from mid-thigh (`z=0.56`) down to mid-calf (`z=0.385`) with a gentler A-line drape and 10 softer folds.

## Scores vs Golden f82 (v1 -> v2.0 -> v2.1)

| Metric | Hero f82 v1 | Dark_v2.0 | **Dark_v2.1** | Net vs v1 |
|---|---:|---:|---:|---|
| Full SSIM | 0.465 | 0.4209 | **0.4562** | -0.009 |
| Full ΔE | 3.38 | 7.51 | **6.90** | +3.52 |
| **Face SSIM** | 0.240 | 0.3994 | **0.4615** | **+0.222 (+92%)** |
| Face ΔE | 10.69 | 15.28 | **12.01** | +1.32 |
| **Hand/Dress SSIM** | 0.278 | 0.3267 | **0.4051** | **+0.127 (+46%)** |
| **Hand/Dress ΔE** | 18.76 | 14.90 | **11.04** | **-7.72 (-41%)** |

## Asset Paths

- **UE 5.8 Package:** `/Game/GrokEngineScene/DarkV2/` (`SKM_Dark_v2`, `PA_Dark_v2`, `M_DarkV2_HairCel`, `M_DarkV2_SkinCel`, `M_DarkV2_EarCel`, `M_DarkV2_EyeMasked`, `M_DarkV2_FaceBrow_OverBang`, `M_DarkV2_ClothFold`, `L_DarkV2`, `LS_DarkV2_Val21`, `MRQ_DarkV2_Val21`, `AS_HeroF82_A_v21`, `AS_HeroF82_B_v21`, `AS_DarkV2_HairSwing`, `AS_DarkV2_ExprTest`)
- **Box Deliverables:** `/workspace/dark-v2/v2_1/`
- **Public Repo:** `grok/process/dark_v2/v2_1/` (renders, `scores.json`, `README.md` only)

## Honest Remaining Artifacts (Self-Reviewed)

1. **Deep Lunge Skirt Thigh Poke (`hair_swing_strip.jpg`, f26 & f42):** During the deep forward martial-arts lunge, the front thigh pokes through the longer mid-calf skirt (needs a front pleat/slit or Chaos Cloth / thigh-driven skirt bones for high-knee lunges).
2. **Tiny Side-Hip Skin Sliver (`turnaround.jpg`, 3/4 & Side):** A small ~1–2 cm white skin sliver peeks out at the side hip just below the waist belt.
3. **Hairline Seam & Thin Blink Sliver (`dark_portrait.png`, `expression_grid.jpg`):** A tiny pale triangle of forehead peeks at the upper-left bang root seam on extreme close-up, and `Fcl_EYE_Close = 1.0` leaves a ~2 px red iris hairline on the left eye (+3 mm more iris tuck finishes it). The right lower-lash line still extends ~2 px past the outer sclera edge.
4. **Front Turnaround Mouth Transition (`turnaround.jpg`, Front):** Frame 16 inherited 1 frame of open-mouth blend from frame 15 (`Talk-A`).
5. **Live AnimBP Hair Spring Node:** Headless UE Python cannot wire AnimGraph `AnimDynamics` nodes inside an AnimBlueprint, so spring swing is currently proven via damped spring-mass ODE curves on `Acc_Curl*`/`Acc_Bang*` in `AS_DarkV2_HairSwing` (alongside `PA_Dark_v2`); adding live AnimDynamics/KawaiiPhysics nodes in the AnimBP editor is a quick interactive step.
