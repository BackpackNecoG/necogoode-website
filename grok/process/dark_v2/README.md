# Dark_v2 (`SKM_Dark_v2`) — Character Art Upgrade

Upgraded our existing Dark character (`library_showcase_A` / `SKM_Fighter_v17e`, 184-bone rig, 1.777 m, 6-head proportions) in Blender 5.2 headless and imported into Unreal Engine 5.8 (`FightStage`) as a reusable new asset (`/Game/GrokEngineScene/DarkV2/SKM_Dark_v2`) while keeping `library_showcase_A` and `L_HeroF82` intact.

**Zero AI on rendered frames, zero 2D paint-over, zero compositing of golden pixels.** All renders are pure UE 5.8 MRQ outputs (`1920x1080`) using our existing `M_Hero_InkPP` stencil/depth/normal ink pass, cel hair, and 3-tone cloth materials.

## What Was Reshaped vs Newly Modeled

### Reshaped on Existing Base Mesh (with Delta Propagated to All 101 Shape Keys)
- **Head / Face Profile (`F00_000_00_Face_00_SKIN`):** Added concave nose bridge dip, crisp forward anime nose tip (`-1.05 cm` in forward axis), narrower lower cheeks, sleeker jawline tapering to a pointed anime chin, and expanded eye sockets. The exact per-vertex delta was added to `Basis` and all 101 morph targets so existing `Fcl_*` and ARKit shapes remain compatible.
- **Eye & Brow Geometry (slots `EyeWhite`, `EyeIris`, `EyeHighlight`, `FaceEyeline`, `FaceEyelash`, `FaceBrow`):** Enlarged eye meshes (`1.25x` vertical, `1.16x` horizontal) around each eye center and lifted brows slightly (`+5.5 mm`).
- **Hidden Old Flat Ears & Under-Dress Body Skin:** Tucked the old protruding flat ear vertices (`|x| > 0.083`, `z = 1.52..1.655`) smoothly inside the temple without deleting vertex indices; tucked hidden torso and upper-arm skin under the dress/sleeves by 12–14% so skin never clips through clothing during combat.
- **Edited Anime Face Normals:** Applied smooth ellipsoid proxy normals (`85%` sphere / `15%` original) directly via `me.normals_split_custom_set` on 628 face-front vertices (preserving all morph targets) and imported into UE 5.8 with `FBXNIM_IMPORT_NORMALS_AND_TANGENTS`.

### Newly Modeled / Newly Generated Assets
- **Procedural Eye, Lash, Brow & Cloth Fold Textures (1024x1024, non-AI Python/PIL/numpy):**
  - `T_DarkV2_EyeIris` (tall crimson-red gradient iris, dark upper lid shadow, dark limbal ring, dark vertical pupil)
  - `T_DarkV2_EyeHighlight` (two crisp white specular catchlights)
  - `T_DarkV2_FaceEyeline` & `T_DarkV2_FaceEyelash` (bold thick black upper lash line with outer wing flick + thin lower lash)
  - `T_DarkV2_FaceBrow` (sharp charcoal-violet anime brows, rendered via `M_DarkV2_FaceBrow_OverBang` translucent material with `disable_depth_test = True` so brows show over bangs)
  - `T_DarkV2_ClothFold_N` (tangent-space fabric crease normal map)
- **Sculpted Thick Elf Ears (`DarkV2_Ears`, 514 verts):** 16-ring x 16-segment 3D lofted elf ears angled up (~38 deg) and back (~32 deg) from the temples with a thick outer helix rim, recessed inner concha/scapha bowl, antihelix ridge, and tapered 3D point; skinned 100% to existing `LeftEar` / `RightEar` bones.
- **Volumetric Clump Lavender Bob (`DarkV2_HairBob` + `DarkV2_HairBangs`, 4,452 verts):** Full crown scalp dome + 30 volumetric 3D tapered back/side bob clumps + 4 cheek-framing locks + 13 arched wispy front bangs; skinned smoothly to `HeadBase`, `Acc_BangL/C/R1-2`, `Acc_CurlL/R1-3`, and `Acc_CurlBackL/R1-2`.
- **Separate Gothic Long-Sleeve Dress (`DarkV2_Dress`, `DarkV2_Belt`, `DarkV2_CollarBow`, 2,178 verts):** Fitted gothic bodice, fuller long sleeves with elbow gather folds and flared cuffs with rim thickness, raised 3D waist belt, 14-pleat flared A-line skirt with hem turn-up thickness, folded white gothic collar, and sculpted 3D white ribbon bow; weights transferred from the original rig via Blender `DATA_TRANSFER` and normalized to 4 influences/vertex.

## Asset Paths

- **UE 5.8 Project (`LAPTOP-B9U1VKUA`):** `C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\FightStage.uproject`
- **UE Package:** `/Game/GrokEngineScene/DarkV2/`
  - Skeletal Mesh: `/Game/GrokEngineScene/DarkV2/SKM_Dark_v2` (uses existing `/Game/ChoreoLive/Fighters/A/library_showcase_A_Skeleton`, 99 imported morphs)
  - Physics Asset: `/Game/GrokEngineScene/DarkV2/PA_Dark_v2`
  - Reusable Materials: `M_DarkV2_EyeMasked`, `M_DarkV2_FaceBrow_OverBang`, `M_DarkV2_EyeWhite`, `M_DarkV2_ClothFold`, plus instances `MI_DarkV2_EyeIris`, `MI_DarkV2_EyeHighlight`, `MI_DarkV2_FaceEyeline`, `MI_DarkV2_FaceEyelash`, `MI_DarkV2_FaceBrow`, `MI_DarkV2_HairBob`, `MI_DarkV2_Dress`, `MI_DarkV2_Belt`, `MI_DarkV2_CollarBow` (reuses `M_Hero_InkPP`, `M_Hero_Hair_Opaque`, `MI_Hero_A_FaceSkin`, `MI_Hero_A_BodySkin`)
  - Validation Map & Sequence: `/Game/GrokEngineScene/DarkV2/L_DarkV2`, `LS_DarkV2_Val`, `MRQ_DarkV2_Final`, `AS_DarkV2_ExprTest`
- **Laptop Source Build Files (not committed to public repo):** `C:\AI\Tools\anim-studio\grok_engine\dark_v2\Dark_v2.blend`, `SKM_Dark_v2.fbx`, `build_dark_v2.py`, `gen_textures_dark_v2.py`
- **Box Deliverables:** `/workspace/dark-v2/` (`f82_render.png`, `dark_portrait.png`, `side_by_side.jpg`, `turnaround.jpg`, `expression_grid.jpg`, `clip_contact_sheet.jpg`, `scores.json`, `README.md`)

## Validation & Scores vs Golden f82 (and Hero f82 v1 Baseline)

| Metric | Hero f82 v1 (old Dark) | Dark_v2 (UE 5.8) | Change |
|---|---:|---:|---|
| Full SSIM | 0.465 | 0.4209 | -0.044 (brighter white-lit hair) |
| Full ΔE | 3.38 | 7.51 | +4.13 |
| **Face SSIM** | **0.240** | **0.3994** | **+0.159 (+66%)** |
| Face ΔE | 10.69 | 15.28 | +4.59 |
| **Hand/Dress SSIM** | **0.278** | **0.3267** | **+0.049 (+17.5%)** |
| **Hand/Dress ΔE** | **18.76** | **14.90** | **-3.86 (improved)** |

- **Existing Fight Clips Tested:** `AS_engine_fight_feel_v1_dark` and `AS_engine_both_active_dark` played directly on `SKM_Dark_v2` via the shared `library_showcase_A_Skeleton` with zero retargeting, zero skinning breaks, zero torso/sleeve clipping, and zero hair explosion (`clip_contact_sheet.jpg`).

## Honest Known Issues & Next Polish Items

1. **f82 Clinch Nose Spacing & Cheek-Lock Clearance:** Because `Dark_v2`'s new anime nose tip extends ~1 cm further forward, Dark's nose tip touches Shadow's nose in the unchanged `AS_HeroF82_A` pose (needs ~2 cm wider head gap in `hero_pose_f82.json`). One cheek-side hair lock still partially crosses the outer eye corner in strict side profile, and the procedural lower-lash line extends slightly past the outer eye corner.
2. **Hair Cel Shadow Contrast:** Under the current world-space `KeyDir`, the camera-facing side of the bob lights almost uniformly near-white, losing the lavender shadow gradient and clump depth seen in golden f82. Tuning `MI_DarkV2_HairBob` shadow threshold / adding a vertex-AO or clump-ambient shadow tint will fix this.
3. **Inner Ear Bowl Ink:** The sculpted 3D ear has a recessed inner bowl, but sharing a uniform UV `(0.5, 0.5)` on `MI_Hero_A_FaceSkin` keeps the bowl shadow subtle rather than golden's crisp inked inner ear contours. Unwrapping the ear UVs onto a dedicated inner-bowl shade/line mask will make the ear anatomy pop.
4. **Blink Morph (`Fcl_EYE_Close`):** Because the eyes were scaled 1.25x vertically and the delta was propagated linearly, `Fcl_EYE_Close = 1.0` closes ~80% of the iris, leaving a thin red sliver. Needs a small corrective downward delta on `Fcl_EYE_Close` (and `eyeBlinkLeft`/`Right`).
5. **Live Hair Spring Physics:** `PA_Dark_v2` is assigned and hair clumps are skinned to `Acc_Bang*`/`Acc_Curl*`, but dedicated AnimDynamics / Kawaii-style spring nodes still need to be wired in the character AnimBlueprint for dynamic secondary hair swing.
6. **Turnaround Camera Headroom:** The UE turnaround camera slightly crops the top of the crown in the 16:9 strip; backing the turnaround camera by +40 cm fixes framing.
