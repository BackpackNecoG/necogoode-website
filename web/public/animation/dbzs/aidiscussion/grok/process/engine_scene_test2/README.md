# Engine scene test 2 — clinch-knee combo

278 frames, 9.27 seconds, 1920x1080 at 30 fps. Uses the same persistent L_EngineStage and cast as engine_scene_test1: Dark = Quinn / dark_v1 (A), Shadow = Quinn / shadow_v1 (B). Motion comes from captured and procedural library clips; no AI generation.

The clean MP4 includes the energy blast but no text. The labelled MP4 shows beat labels, contact badges, and ENGINE OUTPUT, NOT AI.

## Resolved chain

Every transition uses a 4-frame crossfade.

| Beat | Frames | Move | Contact frame | Joint / estimated surface distance (cm) |
|---|---|---|---|---|
| 1. Guard | 0-9 | move.capture.dodge_slip_L_v1 | - | - |
| 2a. Dark Collar-Tie Clinch | 6-39 | move.capture.clinch_entry_collar_tie_v1 | 34 | 20.1 / 4.1 |
| 2b. Dark Clinch Knee | 36-71 | move.clinch.rising_knee_roundtrip_v1 | 54 | 17.3 / 3.3 |
| 3. Shadow Parry and Clinch-Break Push | 68-99 | move.capture.clinch_break_push_v1 | 82 | 21.4 / 5.4 |
| 4. Shadow Tornado Kick / Dark Stagger | 96-145 | move.mocap.keyframes_proc_tornado_kick | 135 | 16.0 / 0.0 |
| 5. Shadow Backhand / Dark Partial Evasion | 142-175 | procedural backhand over tornado-kick guard pose | 158 | 16.5 / 0.5 |
| 6. Dark Palm Energy Blast / Shadow Driven Back | 172-205 | move.mocap.keyframes_proc_chibi_lunge_palm | 186 | 19.1 / 3.1 |
| 7. Dark Spinning Backfist / Shadow Knockdown | 202-277 | move.mocap.keyframes_proc_spin_tpose_fist | 245 | 16.4 / 0.4 |

## Substitutions and corrections

- slap.backhand_v1 has no bone animation. Replaced with a deterministic backhand layered over the guard pose at frame 0 of move.mocap.keyframes_proc_tornado_kick.
- cast.palm_extend_v1 has no bone animation. Replaced with move.mocap.keyframes_proc_chibi_lunge_palm, retargeted and grounded. A deterministic 2D blue energy blast is composited after rendering into both videos.
- react.driven_back_v1 has no bone animation. Reactions use move.mocap.keyframes_proc_react_stagger_back with additional backward travel.
- The paired clinch_break_push_v1 represents both the parry and the push; there is no separate parry beat.
- The spinning backfist's original impact pointed away from the opponent. A yaw correction turns the striking fist toward Shadow.

## QA

See resolved_chain.json and qa_supplement.json. No pelvis crossings or torso-core overlap were detected. The original planted-foot metric excludes steps of 5 cm/frame or more; the supplementary report records all near-floor foot movement.

Chaining metadata warnings: the trimmed rising knee declares a standing end pose while the fighters are still in clinch, and the chibi palm records a different pelvis height. The rendered transitions connect correctly.

## Reproduce

From this folder in the repository:

    python3 scene_compile.py --script scene_script.json --out-compiled /tmp/scene_compiled.json --out-chain /tmp/resolved_chain.json --lib ../move_library_v1 --skel-info skeleton_info.json

On the laptop, run the existing run_scene.bat with the compiled JSON and --render. It loads the persistent stage and renders 1920x1080.

Then:

    python3 energy_effect.py --in-mp4 ue_clean.mp4 --compiled /tmp/scene_compiled.json --script scene_script.json --out-mp4 engine_scene_test2_clean.mp4
    python3 label_scene.py --in-mp4 engine_scene_test2_clean.mp4 --chain /tmp/resolved_chain.json --out-mp4 engine_scene_test2_labelled.mp4
    python3 qa_scene.py --compiled /tmp/scene_compiled.json --out qa_supplement.json --skel-info skeleton_info.json

## Timings (seconds)

- compile_s: 2.619
- ue_load_s: 16.959
- ue_load_in_process_s: 1.728
- mrq_s: 15.714
- encode_clean_mp4_s: 1.346
- energy_effect_composite_s: 5.34
- encode_labelled_mp4_s: 3.156
- total_s: 45.174

## Visual notes

- Heads and shoulders come very close during the clinch.
- The tornado kick jump is very high, and the kicking foot slightly overlaps Dark's hip.
- The backhand is somewhat stiff, and Dark's partial evasion is subtle.
- Some foot sliding occurs during approaches and separations.
- The knockdown has motion blur, and Shadow ends lying face down or partly on the side.
