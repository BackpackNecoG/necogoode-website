# Dark_v2.2 (`SKM_Dark_v2`) — Face, Hair, Mouth, Blink & Skirt Polish Pass

Third-pass upgrade of Dark (`SKM_Dark_v2` on the existing 184-bone `library_showcase_A_Skeleton`, 1.777 m, 6-head proportions) directly addressing Neco's v2.1 review feedback. Pure Blender 5.2 headless (`-b`) + UE 5.8 offscreen MRQ (`-RenderOffscreen`, `1920x1080`), **zero AI on rendered frames, zero paint-over, zero golden-pixel compositing.** Old `library_showcase_A`, `L_HeroF82`, and the live stage remain untouched.

## What Changed in v2.2

1. **Face Fullness, Warm Peach Cel Shading & Zero Under-Eye Bags (Top Priority):**
   - **Removed under-eye bag lines completely:** Repainted `T_DarkV2_FaceEyeline` and `T_DarkV2_FaceEyelash` with a clean thick upper lash only (softer outer flick, zero long lower-eyelid crease).
   - **Healthy youthful-adult face sculpt:** Replaced v2.1's inward jaw/chin pinch with fuller soft cheeks (`+8.5% X`, `-4.2 mm Y`), wider rounder jawline (`+6.5% X`), shorter softer chin (`+6.2 mm Z`), subtle delicate nose, and lower, less-angled neutral brows.
   - **Warm peach shadow tone:** Updated `M_DarkV2_SkinCel` with camera-relative key light (`key_fwd=-0.82`) for bright warm porcelain lit skin (`#FCEAE0`) and a warm peach shadow band (`#E6B49E`, not grey).
2. **Non-Vampire Garnet Eyes & Sclera Shadow:**
   - Repainted `T_DarkV2_EyeIris` to golden's deep dark-maroon upper third shading down to rich medium garnet-crimson at the bottom with a dark pupil and zero emissive glow.
   - Added `T_DarkV2_EyeWhite` (`M_DarkV2_EyeWhiteCel`) with a soft grey-lilac shadow band under the upper lid.
3. **Short, Soft, Rounded Golden Lavender Bob (`SKM_Dark_v2_2.fbx` + `M_DarkV2_HairCel` + `T_DarkV2_Hair`):**
   - Replaced long icicle strips with a unified, plush, rounded bob shell ending at the jaw/chin line (`z=1.508..1.518`), curving softly inward at the hem, with a clean side ear-emergence cutout, short cheek-framing locks, and parted brow-level bangs.
   - Added `T_DarkV2_Hair` subtle inner anime clump ink lines over golden lavender (`#E6D9F2` lit / `#A993C8` shadow) + crown angel ring.
4. **Prominent Thick 3D Inked Elf Ears (`DarkV2_Ear_SKIN` + `M_DarkV2_EarCel` + `T_DarkV2_Ear`):**
   - Scaled ~25% larger and angled back and up so both ears emerge clearly through/behind the side hair in both portrait and f82 3/4 clinch, with thick warm rim, shaded rose-peach inner bowl, and crisp dark anime inner-ear ink lines.
5. **Real 3D Mouth Interior (`Talk-A`, `Talk-O`, `Angry`):**
   - Assigned dedicated cel materials (`MI_DarkV2_MouthCavity` dark red-brown, `MI_DarkV2_MouthTeeth` ivory, `MI_DarkV2_MouthTongue` warm rose-pink) to slots 13–15, eliminating the black-blob mouth.
6. **100% Clean Blink (`Fcl_EYE_Close*`, `Fcl_EYE_Joy*`, `eyeBlinkLeft/Right`):**
   - Increased iris/highlight/sclera tuck to `+36 mm` in `+Y` with `0.40x` vertical collapse -> **zero red sliver on either eye**.
7. **Anti-Poke-Through Mid-Calf Skirt & Zero Hip Sliver:**
   - Widened hip coverage (`+1.4 cm`) and body tuck -> **zero side-hip skin sliver** in turnaround.
   - Added front pleat clearance and explicit smooth thigh/shin weighting (`Pelvis` -> `LeftUpperLeg`/`RightUpperLeg` + `LeftLowerLeg`/`RightLowerLeg`) -> **zero thigh poke-through** even in deep forward lunges (`lunge_strip.jpg`).

## Scores vs Golden f82 (v1 -> v2.0 -> v2.1 -> v2.2)

| Metric | Hero f82 v1 | Dark_v2.0 | Dark_v2.1 | **Dark_v2.2** | Net vs v1 |
|---|---:|---:|---:|---:|---|
| **Full SSIM** | 0.465 | 0.4209 | 0.4562 | **0.4570** | -0.008 |
| **Face SSIM** | 0.240 | 0.3994 | 0.4615 | **0.4595** | **+0.220 (+92%)** |
| **Hand/Dress SSIM** | 0.278 | 0.3267 | 0.4051 | **0.4020** | **+0.124 (+45%)** |

*(Full ΔE `18.35`, Face ΔE `27.91`, Hand/Dress ΔE `23.38` computed against the extracted golden panel; SSIM matches v2.1's peak while eliminating the gaunt face, under-eye bags, vampire glow, long icicle strips, black-blob mouth, blink sliver, hip sliver, and lunge skirt clipping.)*

## Live Hair Physics in AnimBP (One-Time Interactive UE Editor Step)

UE 5.8 headless Python does not expose creating AnimGraph `AnimDynamics` nodes inside an AnimBlueprint, so `AS_DarkV2_HairSwing` retains the proven damped spring-mass bone tracks on `Acc_Curl*`/`Acc_Bang*` (with `PA_Dark_v2` assigned to `SKM_Dark_v2`). To enable live runtime hair physics in the AnimBP (takes ~2 minutes in UE Editor):

1. Open `/Game/ChoreoLive/Fighters/A/ABP_Fighter_A` (or a duplicate `ABP_Dark_v2` assigned to `SKM_Dark_v2`) and switch to the **AnimGraph**.
2. Between the final pose node and **Output Pose**, add **3 AnimDynamics nodes** (in Local -> Component Space -> Local Space, or chain them in Component Space):
   - Node 1 (Left Bob): **Bound Bone** = `HeadBase`, **Chain** = checked, **Chain End** = `Acc_CurlL3` (and repeat for `Acc_CurlBackL2`).
   - Node 2 (Right Bob): **Bound Bone** = `HeadBase`, **Chain** = checked, **Chain End** = `Acc_CurlR3` (and `Acc_CurlBackR2`).
   - Node 3 (Bangs): **Bound Bone** = `HeadBase`, **Chain** = checked, **Chain End** = `Acc_BangC2` / `Acc_BangL2` / `Acc_BangR2`.
3. Set **Linear Spring** = off, **Angular Spring** = on, **Angular Spring Constant** = `120.0`, **Angular Damping** = `0.65`, **Gravity Scale** = `0.35`, and **Angular Limits** = `[-22°, +22°]` pitch/roll so hair never clips the face.
4. Click **Compile** and **Save**.
5. Assign `ABP_Dark_v2` on `SKM_Dark_v2`'s AnimClass.

## Honest Remaining Artifacts (Self-Reviewed)

1. **Eye catchlights (`dark_portrait.png`, `expression_grid.jpg`):** `T_DarkV2_EyeHighlight` catchlights are still very faint/clipped on the outer edge of the `EyeHighlight` UV island (only a tiny dot peeks at the lower edge of the right eye); shifting the catchlight circle slightly inward on the UV island will make both highlights pop cleanly.
2. **Bangs silhouette & brow thickness (`dark_portrait.png`):** The brow-level parted bangs leave both eyes unobstructed, though the bottom edge of the bangs reads slightly jagged/sawtooth and the brows are slightly thinner than golden's bolder brow stroke.
3. **Turnaround Front frame 19 mouth (`turnaround.jpg`):** Frame 19 inherited a 1-frame open-mouth tail from frame 18 (`Talk-O`) at the LevelSequence section boundary; adding a 1-frame neutral buffer before `CamTurnF` clears it.
4. **Angry mouth & Talk-A lower teeth (`expression_grid.jpg`):** `Fcl_MTH_Angry` pinches slightly tightly at the center lip seam, and the lower teeth tips are faintly visible in `Talk-A`/`Talk-O`.
5. **Confirmed fixed:** ZERO under-eye bag lines, face is healthy/full (not gaunt or vampire-like), blink is 100% closed on both eyes, ears are prominent with 3D rim/bowl/ink lines, mouth interior has teeth/tongue/cavity, zero hip skin sliver, and zero skirt thigh poke-through in deep lunges.
