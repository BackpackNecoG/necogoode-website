# Grok Engine Standing Rule: `both_active` (Continuous Two-Fighter Motion)

Implements Neco's standing fight-choreography rule directly inside `scene_compile.py` and the 1,370-move library selector: **both fighters must be actively moving on every frame** (simultaneous counter-attack/trade, timed defense, same-frame hit reaction, or active footwork/sway), enforced by a hard compile-time QA gate calibrated from the two golden AI reference clips.

## 1. Golden Reference Measurements & Derived Thresholds

Measured across both golden reference clips (`clinch_knee_clip1`, `sweep_throw_clip2`, 217f @ 24 fps each) and the prior `engine_scene_test2` (278f @ 30 fps) on the unified activity definition:
- **Active frame definition:** `root_speed >= 25.0 cm/s` **OR** `summed 8-limb angular speed >= 180.0 deg/s` (left/right upper arm, forearm, thigh, shin).
- **Golden minimum `both_active` gate:** **`94.47%`** (from `sweep_throw_clip2`; golden median = **`96.55%`**).
- **Max idle streak gate:** **`<= 4 frames`** (`<= 0.133 s` at 30 fps).

### Before / After / Golden Comparison
| Clip / Run | Frames | FPS | Both Active % | Dark (A) Active % (Max Idle) | Shadow (B) Active % (Max Idle) | Median Limb Speed (deg/s) | QA Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| `clinch_knee_clip1` (Golden 1) | 217 | 24 | **98.62%** | 98.62% (3f) | 99.08% (2f) | 1033 / 1262 | Benchmark |
| `sweep_throw_clip2` (Golden 2) | 217 | 24 | **94.47%** | 94.47% (5f) | 97.70% (5f) | 1263 / 1639 | Benchmark (min) |
| **Old `engine_scene_test2` (Before)** | 278 | 30 | **49.28%** | 70.50% (**36f**) | 71.22% (**40f**) | 438 / 418 | **FAIL** |
| **New `engine_both_active` (After)** | 253 | 30 | **96.05%** | **98.81%** (**1f**) | **97.23%** (**1f**) | **980 / 909** | **PASS** |

## 2. Compiler Rule (`both_active`) Built Into `scene_compile.py`
1. **Dynamic Library Fill (`BothActiveLibrary` over `move_library_v1/index.json`):** Replaces the frozen `pre_guard_frame` mannequin on solo attack beats by selecting verified `quality == "ok"` L4 moves (respecting `can_chain()` and a no-repeat window) in priority order:
   - **(a) Simultaneous counter-attack / trade** (`intent.action == "strike"`)
   - **(b) Defensive action** (`intent.action in ("dodge", "block")` — slip, sway, parry, block, duck timed to the incoming strike's contact frame)
   - **(c) Force-scaled hit reaction** (triggered on the **exact contact frame** so both fighters change on the same frame)
   - **(d) Active footwork / circling / stance shift** (`intent.action in ("locomotion", "idle")`) for post-reaction recovery
2. **Cancel-Window Overlap:** Overlaps consecutive beats' recovery and wind-up (up to 8 frames, never overlapping contact frames), tightening dead pauses (`278f -> 253f`).
3. **Continuous Low-Level Rhythm Layer:** Adds subtle phase-offset guard bounce, lateral sway, forearm guard bob, and spine breathing (attenuated near contact frames to preserve contact accuracy, and modulated down when supine).
4. **Hard QA Gate:** Prints `Activity: both_active=..., A=... (idle_max=...), B=... (idle_max=...)` alongside `Contacts:` and `QA:`, and exits non-zero if `both_active < 94.47%` or any fighter has `idle_max > 4f`. (Verified: running with `--no-both-active` fails with `exit=1` at `49.28%` / `40f` idle.)

## 3. Per-Beat Fill Choices on Scene 2 (`engine_both_active`)
| Beat | Frames (30 fps) | Cancel Overlap | Contact Frame & Dist | Reaction / Fill Chosen |
|---|---|---:|---|---|
| `b1_guard` | 0–9 | 0f | — | Paired capture guard + continuous sway/bounce layer |
| `b2a_clinch_entry` | 2–35 | 8f | f30 (`2.5 cm`) | Paired capture collar-tie clinch (both fighters active) |
| `b2b_clinch_knee` | 31–66 | 5f | f48 (`4.1 cm`) | Paired capture clinch knee (both fighters active) |
| `b3_parry_push` | 59–90 | 8f | f73 (`2.2 cm`) | Paired capture parry & clinch-break push (both fighters active) |
| `b4_tornado_kick` | 83–132 | 8f | f122 (`0.0 cm`) | Dark pre-contact: **(a) counter** `move.mocap.anime_ref_krillin_vs_beerus_fighter_b_0122_punch` → same-frame **(c)** `keyframes_proc_react_stagger_back` |
| `b5_backhand` | 125–158 | 8f | f142 (`0.0 cm`) | Dark pre-contact: **(b) defense** `move.mocap.kimodo_casual_sway_dodge_kf_s1` → same-frame **(c)** `keyframes_proc_react_stagger_back` → **(d) recovery** `kimodo_back_step_guard_s1` |
| `b6_palm_blast` | 151–184 | 8f | f165 (`1.4 cm`) | Shadow pre-contact: **(b) defense** `move.mocap.kimodo_casual_sway_dodge_kf_s2` → same-frame **(c)** `keyframes_proc_react_stagger_back` → **(d) recovery** `kimodo_back_step_guard_s2` |
| `b7_final_backfist` | 177–252 | 8f | f220 (`0.0 cm`) | Shadow pre-contact: **(b) defense** `move.mocap.kimodo_casual_sway_dodge_kf_s1` → same-frame **(c) airborne knockdown** `move.capture.react_knockdown_airborne_back_v1` |

## 4. Styled UE 5.8 Render & GPU Contention Note
- Rendered on `/Game/GrokEngineScene/L_StyledStage` (Dark + Shadow styled anime meshes, inverted-hull outlines, CanyonDBZ + `PP_Canyon`, in-Unreal `M_Spark`/`M_Ring` palm blast at f165, **zero AI**, **zero 2D composite**) with `playback_start = 1` (252 rendered frames, **frame-0 T-pose fixed**).
- **Timings (with Pixel Streaming `UnrealEditor.exe` PID 5404 running concurrently):**
  - Compile (`scene_compile.py`): `2.60 s`
  - Retarget L4 (`retarget_to_styled.py`): `1.45 s`
  - UE 5.8 Load + Bind (cold `UnrealEditor-Cmd`): `27.96 s` wall (`8.07 s` in-process)
  - UE 5.8 MRQ Render (1920×1080 @ 30 fps, 252 PNGs): `32.71 s` (`0.130 s/frame` vs `0.090 s/frame` uncontended — **~44% GPU contention** from live Pixel Streaming)
  - ffmpeg H.264 Encode (CRF 18): `1.85 s`
- **Visual check:** First frame (`v000`, seq f001) starts cleanly in live guard stance (no T-pose). Both fighters stay visibly engaged across every beat (e.g. Dark actively counter-punching into Shadow's tornado kick at f109–f122). Known minor items: the final rendered frame (`v251`, 1/30 s) wraps to frame 0 because `playback_end = n_frames` exceeded the last key `n_frames - 1`; secondary skirt bones remain rigid to `LowerTorso`.
