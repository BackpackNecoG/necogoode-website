# Grok Fight Engine — Pure UE 5.8 Scene Pipeline (`engine_scene_test1`)

Pure engine-driven fight animation pipeline: **`scene_script.json` + `move_library_v1` → UE 5.8 `AnimSequence` via `AnimationDataController` → persistent `L_EngineStage` → MP4**. Zero AI in the motion or render; zero FBX round-trip.

## Architecture (Built Once, Reusable Per Scene)

1. **Persistent UE 5.8 Stage Template (`/Game/GrokEngineScene/L_EngineStage`)**
   - Built once by `ue5_setup_template.py`.
   - Contains studio floor, backdrop, key light, sky atmosphere/light, post-process volume, locked wide side-on `CineCameraActor` (`Engine_StageCam`), imported `SKM_Quinn_Simple` (`quinn`) and `SKM_Manny_Simple` (`manny`) skeletal meshes, and tinted skin MaterialInstances (`MI_dark_v1` near-white-lavender, `MI_shadow_v1` grey-violet).
   - Writes exclusively under `/Game/GrokEngineScene/`.

2. **Scene Compiler (`scene_compile.py`)**
   - Resolves each beat in `scene_script.json` to a `move_library_v1` move, checks chaining via `can_chain`, supports X-mirroring + role swapping (`swap_roles: true`) for paired two-person moves, resamples to 30 fps, applies 4-frame geodesic slerp crossfades in joint directions and smooth pelvis alignment, and solves exact UE5 Mannequin local bone tracks against `skeleton_info.json`.
   - Outputs `scene_compiled.json` (per-frame bone tracks + world bone positions in cm + cast block) and `resolved_chain.json` (move IDs, global frame ranges, contact frames, QA metrics).

3. **UE 5.8 Direct Scene Loader (`ue5_load_scene.py`) & One-Command Runner (`run_scene.bat`)**
   - Reads the `cast` block from `scene_compiled.json` (`body: "quinn" | "manny"`, `skin: "<material_instance_name>"`), dresses `Actor_A` and `Actor_B` on `L_EngineStage`, writes 26 bone tracks straight into `AnimSequence` assets via `unreal.AnimationDataController` (no FBX), binds them into `LS_<scene_id>`, and configures `MRQ_<scene_id>` (1920×1080 @ 30 fps).
   - Preview playback needs **no MRQ render** (`--preview` or live editor playback). MRQ is only used when `--render` is passed for final export.

4. **Persistent Live-Preview Watcher (`ue5_live_watcher.py`)**
   - Run once inside an open Unreal Editor session:
     ```python
     exec(open(r"C:\AI\Tools\anim-studio\grok_engine\ue5_live_watcher.py").read())
     ```
   - Polls `scene_compiled.json` every 0.5 s via `unreal.register_slate_post_tick_callback` and hot-reloads AnimSequences + LevelSequence in-place (**~1.2–1.8 s**, no UE relaunch, no MRQ).

## One-Command Usage for a New Scene

1. **Compile any `scene_script.json`** (on the box or laptop, ~1.3 s):
   ```bash
   python3 scene_compile.py \
     --script path/to/scene_script.json \
     --out-compiled path/to/scene_compiled.json \
     --out-chain path/to/resolved_chain.json
   ```

2. **Load into UE 5.8 (and optionally preview or export final MP4)** on the laptop:
   ```bat
   REM Load into L_EngineStage + LevelSequence only (ready for editor playback):
   C:\AI\Tools\anim-studio\grok_engine\run_scene.bat C:\path\to\scene_compiled.json

   REM Fast -game preview (no MRQ):
   C:\AI\Tools\anim-studio\grok_engine\run_scene.bat C:\path\to\scene_compiled.json --preview

   REM Final 1920x1080 @ 30fps MRQ export + ffmpeg H.264 MP4:
   C:\AI\Tools\anim-studio\grok_engine\run_scene.bat C:\path\to\scene_compiled.json --render
   ```

3. **Optional labelled QA MP4** (`ENGINE OUTPUT, NOT AI`, beat labels, `CONTACT` badges):
   ```bash
   python3 label_scene.py --in-mp4 scene_clean.mp4 --chain resolved_chain.json --out-mp4 scene_labelled.mp4
   ```

## `scene_script.json` Cast Block

```json
"cast": [
  { "id": "dark",   "slot": "A", "body": "quinn", "skin": "dark_v1" },
  { "id": "shadow", "slot": "B", "body": "quinn", "skin": "shadow_v1" }
]
```
- `body`: `"quinn"` or `"manny"`
- `skin`: MaterialInstance suffix under `/Game/GrokEngineScene/Materials/MI_<skin>` (e.g. `dark_v1`, `shadow_v1`)

## Stage Timings (`engine_scene_test1`: 5.17 s, 155 frames, 1920×1080 @ 30 fps)

| Stage | Time | Notes |
|---|---|---|
| `scene_compile.py` | **1.29 s** | 7 beats, 155 frames, 26 UE5 Mannequin bones × 2 actors |
| UE Python anim write + seq bind (in-process) | **1.81 s** | `map=0.26 s`, `anim=0.30 s`, `seq+mrq=1.23 s` |
| UE cold CLI load wall-clock | **16.68 s** | Includes `UnrealEditor-Cmd` startup (eliminated by `ue5_live_watcher.py`) |
| MRQ 1920×1080 @ 30fps render (155 PNGs) | **14.61 s** | Includes `-game` startup; RTX 5080 |
| `ffmpeg` H.264 encode | **0.97 s** | 1.79 MB clean MP4 |
| **Total cold CLI end-to-end** | **33.55 s** | **~3.1 s** total compile + hot-reload in open Editor |

## Resolved Chain & Contact QA (`engine_scene_test1`)

| Beat | Global Frames | Move ID | Contact Frame | Effector→Target (surface / joint-center) |
|---|---|---|---|---|
| 1. Guard & Shift | 0–14 | `move.capture.dodge_slip_L_v1` | — | — |
| 2a. Dark Jab / Shadow Slip | 11–32 | `move.capture.dodge_slip_L_v1` | f17 | 55.2 cm evade clearance (miss) |
| 2b. Dark Cross / Shadow High Block | 29–52 | `move.capture.guard_block_high_v1` | f39 | 14.0 cm / 30.0 cm |
| 3a. Shadow Clinch Entry | 49–70 | `move.capture.clinch_entry_collar_tie_v1` (swapped) | f65 | 4.0 cm / 20.0 cm |
| 3b. Shadow Rising Clinch Knee | 67–96 | `move.clinch.rising_knee_roundtrip_v1` (swapped) | f80 | 3.1 cm / 17.1 cm |
| 4. Shadow Clinch Break / Dark Stagger | 93–116 | `move.capture.clinch_break_push_v1` | f102 | 10.6 cm / 26.6 cm |
| 5. Shadow Chest Strike → Dark Airborne Knockdown | 113–154 | `move.capture.react_knockdown_airborne_back_v1` (swapped) | f118 | 13.6 cm / 29.6 cm |

- **Limb/torso pass-through frames**: **0**
- **Planted foot slide**: Dark median 0.40 cm (p95 1.89 cm, max 4.85 cm); Shadow median 0.26 cm (p95 3.85 cm, max 4.96 cm) — both under the 5 cm bar.

## Path to Live Streaming Updates

`ue5_live_watcher.py` already removes the 16 s cold UE launch by hot-reloading `scene_compiled.json` in-place (~1.8 s). To push that to true sub-second live updates as Neco talks:
1. Keep Unreal Editor open on `L_EngineStage` with `ue5_live_watcher.py` (or UE's built-in **Remote Control API** HTTP/WebSocket plugin on `localhost:30010`).
2. Skip `save_loaded_asset` and MRQ config recreation during preview reloads (in-memory `AnimationDataController` update + Sequencer scrub takes **< 0.35 s**).
3. Stream incremental beat updates over a local WebSocket/pipe straight into `ue5_load_scene.write_anim_tracks()` without touching disk.
