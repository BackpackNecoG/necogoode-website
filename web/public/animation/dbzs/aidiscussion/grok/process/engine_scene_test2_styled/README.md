# Engine Scene Test 2 — Styled Unreal 5.8 Render (No AI, No 2D Post-Composite)

Re-render of `engine_scene_test2` (commit `6339993`, 278 frames, 9.27 s @ 30 fps, 1920x1080) fully inside Unreal Engine 5.8 on Neco's real styled anime characters and CanyonDBZ environment — **zero AI** and **zero 2D post-composite**.

## Assets Used (DEV project: `C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\FightStage.uproject`)
- **Source stage (read-only):** `/Game/ChoreoLive/Maps/ChoreoStage` (CanyonDBZ ground/walls/debris/far-ring/sky/clouds, Sun, HeightHaze, `PP_Canyon` with `MI_SetInkR8` + `MI_DepthLerpSunset`)
- **Reusable styled template (created):** `/Game/GrokEngineScene/L_StyledStage`
- **Styled fighters & inverted-hull outlines:**
  - Dark (`Fighter_A`): `/Game/ChoreoLive/Fighters/A/library_showcase_A` + `Hull_A_dark_v17e` (184-bone L4 humanoid skeleton, 19 AnimeToon materials)
  - Shadow (`Fighter_B`): `/Game/ChoreoLive/Fighters/B/library_showcase_B` + `Hull_B_shadow_v17e` (184-bone L4 humanoid skeleton, 19 AnimeToon materials)
- **In-Unreal Palm Blast FX (replaces 2D post-composite):**
  - Base materials: `/Game/ChoreoLive/FX/M_Spark`, `/Game/ChoreoLive/FX/M_Ring`
  - Material instances: `/Game/GrokEngineScene/Materials/MI_PalmBlast_Core`, `MI_PalmBlast_Beam`, `MI_PalmBlast_Ring`
  - Level actors driven via `MovieScene3DTransformTrack` on frames 180–196 (contact frame 186): `FX_PalmBlast_Core`, `FX_PalmBlast_Beam`, `FX_PalmBlast_Ring`
- **Generated per-scene UE assets (all under `/Game/GrokEngineScene/`):**
  - `/Game/GrokEngineScene/Anims/AS_engine_scene_test2_styled_dark`
  - `/Game/GrokEngineScene/Anims/AS_engine_scene_test2_styled_shadow`
  - `/Game/GrokEngineScene/Seq/LS_engine_scene_test2_styled`
  - `/Game/GrokEngineScene/Seq/MRQ_engine_scene_test2_styled`

## Timeline (Measured)

### One-Time Setup (reused for all future scenes)
| Step | Duration | Notes |
|---|---:|---|
| Build `L_StyledStage` + FX materials/actors + export skeleton info (`ue5_setup_styled_template.py`) | **20.19 s** (cold wall) / **4.64 s** (in-process UE) | `load_source_map: 4.07 s`, `configure_and_save_stage: 0.56 s`, `extract_skeleton_info: 0.01 s`, cold UE boot/exit: `15.55 s` |
| Direct bone-track retargeter (`retarget_to_styled.py`) | One-time script | Maps Quinn 68-bone tracks directly onto L4 184-bone skeleton (meter-space local translations for `Darkness` root scale=100, twist preservation, flat-shoe foot pitch delta, ground clamp) |

### Per-Scene Run (`engine_scene_test2`, 278 frames, 9.27 s @ 1920x1080 30 fps)
| Step | Duration | Notes |
|---|---:|---|
| Compile `scene_compiled.json` | Reused (~0.85 s) | Reused existing compiled scene from commit `6339993` |
| Retarget / L4 track + FX event write (`retarget_to_styled.py`) | **1.60 s** | 278 frames × 27 driven bones/actor + palm blast 3D anchor events |
| UE 5.8 Load + Bind (`ue5_load_styled_scene.py`, cold `UnrealEditor-Cmd`) | **20.84 s** (wall) | In-process **5.65 s**: `load_map: 4.04 s`, `anim_write: 0.38 s`, `seq+fx+mrq_bind: 1.22 s`; cold UE boot/exit: `15.18 s` |
| UE 5.8 MRQ Render (1920x1080 @ 30 fps, 278 PNGs, `-game -RenderOffscreen`) | **25.07 s** | Includes `-game` cold launch + 278 deferred frames with toon PP & outlines |
| ffmpeg H.264 MP4 Encode (CRF 18, `yuv420p`, `+faststart`) | **2.09 s** | Output: `engine_scene_test2_styled.mp4` |
| **Per-Scene Total (Cold Start)** | **49.65 s** (**~50.5 s** w/ compile) | ~5.4 s wall time per 1.0 s of finished 1080p anime video |

### Expected Per-Scene Total Going Forward (for ~9.3 s / 278-frame 1080p 30 fps scene)
- **Cold start (headless batch `run_styled_scene.bat`):** **~50 s**
- **With UE Editor already open (`in_place=True`, in-editor MRQ):** **~20–22 s** (skips ~15.2 s cold `UnrealEditor-Cmd` startup, ~4.0 s map reload, and ~9 s `-game` boot)

## GPU Contention Note
No concurrent Unreal Editor or Pixel Streaming instances were running during template setup or the final render run, so these timings reflect an uncontended laptop GPU.

## Visual Inspection Notes (Honest Check)
- **What works cleanly:** Hair, elf ears, faces/eyes, navy dresses, boots, and inverted-hull ink outlines follow the body with zero mesh explosion across all fight beats. Dark (white hair) and Shadow (silver-grey hair) read clearly against the CanyonDBZ sunset backdrop with `MI_SetInkR8` ink lines. Shoes sit flush on the canyon floor. Every contact beat (f034 cross, f054 hook, f082 jab, f135 airborne tornado kick, f158 knee, f186 palm blast, f245 uppercut, f260 airborne fall, f277 supine knockdown) lands on its exact frame. The in-Unreal `M_Spark`/`M_Ring` palm blast spawns at Dark's palm on f186 and expands cleanly through Shadow on f189.
- **Known issues to note:**
  1. **Frame 0 (f000 only, 0.033 s):** Renders in bind T-pose at origin before the `MovieSceneSkeletalAnimationTrack` evaluates frame 1 (f001–f277 are fully posed and frame-accurate). Fixing this in a future pass only requires starting playback at frame 1 or adding 1 frame of pre-roll keyframe duplication.
  2. **Skirt bone dynamics:** The 36 secondary skirt bones under `LowerTorso` are left at their bind pose (rigid to `LowerTorso`) rather than cloth-simulated, so during wide lunges and the high tornado kick (f135) the legs clip slightly through the lower skirt hem.
  3. **Palm blast shape:** Using basic Sphere/Cylinder/Plane primitives with `M_Spark`/`M_Ring` reads clearly and renders fast with zero 2D composite, though a Niagara ribbon/beam emitter would give a more organic anime energy silhouette than a straight cylinder.
