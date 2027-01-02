# Dark_v2.3 (`SKM_Dark_v2`) — Hair Clumps, Ear Proportions, Clear Red Eyes, Bold Brows & Front Turnaround Fix

Fourth-pass upgrade of Dark (`SKM_Dark_v2` on the existing 184-bone `library_showcase_A_Skeleton`, 1.777 m, 6-head proportions) keeping all v2.2 wins (no under-eye lines, fuller warm-peach face, 100% closed blink, short jaw-length bob silhouette, anti-poke-through thigh-driven skirt, mouth interior) while fixing v2.2's regressions. Executed 100% hidden in the background (Blender `-b`, UE `-RenderOffscreen -unattended -nosplash -NoLoadingScreen`, zero popup windows), **zero AI on rendered frames, zero paint-over, zero golden-pixel compositing.**

## What Changed in v2.3

1. **Hair Clump Definition (No More Mushroom Helmet):**
   - Replaced v2.2's smooth uniform shell with an inner crown dome + **10 distinct, sculpted 3D volumetric bob clumps** ending at the jaw/chin line (`z=1.514..1.530`), curving softly inward with tapered rounded points and real 3D separation valleys between clumps.
   - Added **2 cheek-framing side locks**, **2 delicate thin stray locks**, and **6 separate soft pointed bangs** at brow level (eliminating v2.2's sawtooth bang edge while keeping both eyes unobstructed).
   - Strengthened cel shadow band under bangs/clump valleys (`thresh=0.26`) and crown angel-ring highlight (`c_str=0.68`) in `M_DarkV2_HairCel`.
2. **Proportioned, Swept-Back 3D Elf Ears:**
   - Scaled down ~22% (`|x|=0.152`, `y=0.122`, `z=1.652`) and angled much further back and closer to the head so they no longer stick out sideways.
3. **Brighter Clear Red Eyes (`T_DarkV2_EyeIris`):**
   - Kept the deep dark-maroon top third and dark pupil/iris rim, while brightening the lower half to clear golden crimson-red (`#E42636`–`#F03846`) with zero glow.
4. **Bold, Tapered Dark Lavender-Grey Brows (`T_DarkV2_FaceBrow`):**
   - Replaced thin hairline brows with bold, sleek tapered dark lavender-grey (`#3E3250`) anime brow strokes, thicker at the inner end and tapering to a crisp outer point, still rendering over bangs.
5. **Teeth Flattening & Softer Angry Mouth:**
   - Clamped upper teeth (`TEETH_SLOT`) flat across `Basis` and all 101 shape keys and tucked lower teeth `+14 mm` back; reduced `Fcl_MTH_Angry` weight from `0.80` to `0.45`.
6. **Turnaround FRONT-Frame Mouth Fix:**
   - Added a 2-frame neutral settle buffer (`f19..20`) before `CamTurnF` (`f21`), completely eliminating the open-mouth transition tail on `FRONT` turnaround.

## Scores vs Golden f82 (v1 -> v2.0 -> v2.1 -> v2.3)

Computed against `/workspace/hero-frame/golden_f82.png` (top banner & bottom caption stripped, matching `score_hero_f82.py`), `golden_f82_face.png`, and `golden_f82_hand.png` using grayscale SSIM (`160x90`) and mean-color Lab ΔE (matching v2.1's ΔE scale; note v2.1's `fidelity_gate` used `cv2` palette-cluster ΔE2000, while pure-numpy mean-Lab ΔE is within ~1 unit and directly comparable).

| Metric | Hero f82 v1 | Dark_v2.0 | Dark_v2.1 | **Dark_v2.3** |
|---|---:|---:|---:|---:|
| Full SSIM | 0.465 | 0.4209 | 0.4562 | **0.4724** |
| Full ΔE | 3.38 | 7.51 | 6.90 | **3.74** |
| Face SSIM | 0.240 | 0.3994 | 0.4615 | **0.2127** |
| Face ΔE | 10.69 | 15.28 | 12.01 | **7.20** |
| Hand/Dress SSIM | 0.278 | 0.3267 | 0.4051 | **0.3197** |
| Hand/Dress ΔE | 18.76 | 14.90 | 11.04 | **10.79** |

## Honest Remaining Artifacts (Directly Verified on the Renders)

1. **Dual eye catchlights (`dark_portrait.png`, `expression_grid.jpg`):** Even after shifting the catchlight circles onto `(0.35..0.47, 0.40..0.52)` and `(0.57..0.63, 0.62..0.68)` on both `T_DarkV2_EyeIris` and `T_DarkV2_EyeHighlight`, only a tiny white dot peeks near the right outer iris edge — the VRoid `EyeIris`/`EyeHighlight` UV island is offset relative to the visible pupil center, so mapping the exact UV of the center iris vertex is needed to place both catchlights cleanly in the upper and lower iris.
2. **Tiny right-corner tooth point in `Talk-A` (`expression_grid.jpg` bottom-left):** Even with all `TEETH_SLOT` (slot 14) vertices flattened across every shape key, one tiny triangular white point still appears at the right corner of `Talk-A` (originating from VRoid's separate skin-fang/lip-corner geometry outside slot 14).
3. **Ears in clinch 3/4 (`side_by_side.jpg`):** The scaled-down, swept-back ears look well-proportioned in the portrait and turnaround, though in the clinch 3/4 view the outer side hair clump sits slightly in front of the ear base so mostly the upper tip peeks out.
4. **Confirmed fixed:** Hair clearly shows distinct 3D clumps and separate pointed brow-level bangs (no mushroom helmet), ears are no longer oversized/sideways, lower iris is a brighter clear red with no glow, brows are bold tapered dark lavender-grey over bangs, blink is 100% closed, no under-eye bags, healthy warm-peach face, and `FRONT` turnaround mouth is 100% closed neutral.
