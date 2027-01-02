# Hero Frame f82 v1 — Pure Unreal Engine 5.8 Single-Frame Clinch

100% derived through Unreal Engine 5.8 MRQ (`1920x1080`, single-frame render from `/Game/GrokEngineScene/HeroF82/L_HeroF82`). **Zero AI on frames, zero 2D paint-over, zero compositing of golden pixels, zero per-frame touch-up.** Every upgrade is saved as reusable character/engine data for all future frames.

## Avatar & Engine Upgrades (Existing Data vs Newly Added)

### Used from EXISTING Avatar Mesh / Rig / Material Data
1. **184-bone full skeletal rig (`library_showcase_A` / `library_showcase_B`)**:
   - **30 existing finger bones per character** (`Thumb1..3, Index0..3, Middle0..3, Ring0..3, Pinky0..3`) for 5-finger neck & collar wrap.
   - **Existing facial expression bones** (`Left/RightBrowInner/Mid/Outer`, `Left/RightUpperInner/OuterEyelid`) for clinch brow angle & narrowed glare.
   - **Existing hair accessory bones** (`Acc_BangL1/C1/R1`, `Acc_CurlL1/R1`) to sweep front bangs clear of camera-side eyes.
   - **Existing ear bones** (`LeftEar`, `RightEar`) tilted +11° and scaled `[1.18, 1.18, 1.14]` for sharper elf-ear silhouettes.
2. **Existing 101 morph targets on both avatar meshes**:
   - Activated **`Fcl_BRW_Angry = 0.90`**, **`Fcl_EYE_Angry = 0.50`**, and **`Fcl_MTH_Angry = 0.65`** via AnimSequence float curves (`AnimationLibrary.add_curve`).
3. **Existing `MI_AT_*_Face_00_SKIN`, `MI_AT_*_Body_00_SKIN`, and Eye/Lash/Brow/Mouth material slots (slots 0, 5–15)**:
   - Preserved all original avatar face/eye/lash/brow/body textures and material graphs; tuned existing parameters (`ShadeOverride`, `EarBowlColor`, `EarFoldColor`, `NoseInk`, `MouthColor`, `LightDirChar`) on reusable child instances `MI_Hero_{A,B}_{FaceSkin,BodySkin}`.
4. **Existing `MainTex` RGB + Alpha on Hair & Cloth slots** (preserving alpha-masked bangs on slots 4 & 18 and the white bow/collar on slot 1) + existing ArcSys v2 baked maps (`T_Look_{CustomNormal,ILM_Bias,UVLineMask}_{HAIR,CLOTH}`).
5. **Existing `r.CustomDepth=3`** in `DefaultEngine.ini`.

### NEWLY ADDED Reusable Engine Assets (saved in `/Game/GrokEngineScene/HeroF82/`)
1. **`M_Hero_InkPP` (Post-Process Material)**: CustomStencil boundary (`Fighter_A = 10`, `Fighter_B = 20`) + SceneDepth discontinuity + WorldNormal crease ink pass, driven by `look_hero_f82.json`. Kills black-on-black arm/sleeve merging and outlines every finger, ear, and silhouette cleanly.
2. **`M_Hero_Hair_Opaque` & `M_Hero_Hair_Masked`**: Reusable cel hair master materials with custom-normal + ILM shadow bias, world-Z **angel-ring crown highlight band**, clean clump strand ink (zero noisy hatch), and `BLEND_MASKED` alpha for bangs.
3. **`M_Hero_Cloth`**: Reusable 3-tone navy-black cel dress material (shadow / mid / navy highlight) + cool top-edge Fresnel rim light + automatic white bow/collar preservation from `MainTex`.
4. **`T_Hero_StormSky` + `M_Hero_SkyCard`**: Pure Python procedural multi-octave fBM painterly storm sky + dark rocky mesa silhouette (no AI).
5. **Pose & Collision Solver (`compile_hero_f82.py`, `hero_pose_f82.json`)**: Head+hair volume collision (`forehead_gap = 4.69 cm`, `nose_gap = 5.29 cm`) and Y-depth layered crossing arms (`A_RightHand Y = 6.7 cm`, `B_LeftHand Y = 4.1 cm`) so neither heads nor sleeves interpenetrate.

## Iteration Scores (5 Single-Frame Renders)

| Iter | Full SSIM | Full ΔE | Face SSIM | Face ΔE | Hand SSIM | Hand ΔE | What Changed |
|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 0.359 | 18.84 | 0.564 | 11.98 | 0.358 | 13.51 | Baseline: InkPP, Hair angel-ring, Cloth 3-tone, StormSky (caught Darkness cm scale bug & inverted LineMask) |
| 2 | 0.453 | 18.25 | 0.316 | 10.73 | 0.360 | 8.45 | Fixed Darkness root cm scale, true linear RGB palette, inverted UVLineMask, golden camera framing |
| 3 | 0.492 | 17.78 | 0.296 | 11.31 | 0.377 | 7.06 | Deep navy-black cel cloth (removed UV-seam grid lines), smooth hair, wider A-frame clinch, sharper elf ears |
| 4 | 0.476 | 3.49 | 0.231 | 11.47 | 0.293 | 19.19 | Eliminated salmon floor (sky card at Y=-140), raised 5-finger grips onto neck sides, eyelid glare bones, golden headroom |
| **5** | **0.465** | **3.38** | **0.240** | **10.69** | **0.278** | **18.76** | **Flipped sky card right-side up (mesa at bottom) + activated existing `Fcl_BRW/EYE/MTH_Angry` avatar morph curves in MRQ** |
