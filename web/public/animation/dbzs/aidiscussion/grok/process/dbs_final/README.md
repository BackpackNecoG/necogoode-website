# DBS final v2 — canyon reversal

A procedural Dragon Ball Super-style fight between Dark and Shadow, based on the approved Round 6 targets in `web/public/animation/dbzs/aidiscussion/targets/index.html`. No AI was used on any rendered frame.

- Video: [dbs_canyon_reversal_v2.mp4](dbs_canyon_reversal_v2.mp4), 1920×1080, 30 fps, 399 frames, 13.30 s. Plays scene frames 1–399, skipping the T-pose at frame 0.
- Comparison: [dbs_side_by_side.jpg](dbs_side_by_side.jpg). Targets: [dbs_style_targets.json](dbs_style_targets.json). Revised rules: [dbs_style_rules.json](dbs_style_rules.json).

![Target and render comparison](dbs_side_by_side.jpg)

## Style

Characters use hard two-tone cel shading, approved per-character palettes and dark ink outlines. The canyon is a procedural daylight set with golden ground, hatched orange rocks, cracks and a blue sky. The v2 map is `/Game/GrokEngineScene/DBS/L_DBSStage_v2`. The shared original canyon sublevel was detached only from this map and was not modified. Effects are hard-edged stars, shockwaves, dust, a power-up aura and opposing blue and purple ki beams. Full-screen inversion and speed lines are disabled.

## Scene

The existing scene_compile.py compiled scene_script.json with --fight-feel-gate. There is no tornado kick. The tracking camera follows the pair and varies focal length from 31.52 to 36.68 mm.

| Frames | Beat | Library move |
|---|---|---|
| 0–39 | 0. Standoff: rivals circle and lock eyes | `move.capture.dodge_slip_R_v1` |
| 32–79 | 1. Dark draws on his ki | `move.capture.guard_block_high_v1` |
| 72–103 | 2. First trade: Shadow dashes in | `move.mocap.kimodo_dash_in_punch_s1` |
| 98–121 | 3. Dark and Shadow reset, testing range | `move.capture.dodge_sway_back_v1` |
| 114–147 | 4. Dark returns a punch to Shadow | `move.mocap.kimodo_dash_in_punch_s1` |
| 140–183 | 5. Dark takes over with a leaping punch | `move.mocap.kimodo_leap_in_punch_kf_s1` |
| 170–197 | 6. Dark grabs Shadow's collar | `move.capture.clinch_entry_collar_tie_v1` |
| 192–221 | 7. Dark drives a knee into Shadow | `move.clinch.rising_knee_roundtrip_v1` |
| 215–244 | 8. Shadow breaks free and shoves Dark away | `move.capture.clinch_break_push_v1` |
| 231–268 | 9. Shadow counter: back elbow | `move.mocap.kimodo_back_elbow_s1` |
| 261–304 | 10. Shadow completes the comeback with a jumping knee | `move.mocap.kimodo_jumping_knee_chin_s1` |
| 297–350 | 11. Both fighters fire palm blasts that collide | `move.mocap.keyframes_proc_chibi_lunge_palm` |
| 337–400 | 12. Dark closes in and finishes with a spinning backfist | `move.mocap.kimodo_spin_backfist_kf_s1` |

Substitutions:

- **standoff**: `move.capture.dodge_slip_R_v1`. Paired footwork substitute so both fighters keep moving.
- **power_up**: `move.capture.guard_block_high_v1`. power_up_aura clips are tagged catalogue_rejected and solo charge moves align to a contact. Paired bracing guard keeps both fighters moving at range while the aura builds.
- **palm_blast_clash**: `move.mocap.keyframes_proc_chibi_lunge_palm`. Closest library palm move; DBS effects draw opposing blasts from both fighters.

## Timing

| Step | Seconds | Measurement | Notes |
|---|---:|---|---|
| Compile (scene_compile.py --fight-feel-gate) | 5.969 | wall clock | Internal compiler time 5.467 s |
| Retarget | 3.429 | wall clock | Internal retarget time 3.018 s |
| DBS prep | 0.305 | wall clock | Internal prep time 0.231 s |
| Style and materials rebuild | 36.135 | inside Unreal | Last full rebuild, reused by final render |
| Load sequence and write FX/camera | 11.055 | wall clock | 1.253 s inside Unreal; reused existing animations. Initial animation-writing load took 2.08 s inside Unreal. Exit code 3 at shutdown after successful save. |
| Render 399 frames at 1920x1080 | 21.062 | wall clock | Warm shaders; previous full render took 66.73 s |
| Encode MP4 | 2.843 | wall clock | H.264, CRF 18; video succeeded. Optional overview sheet failed on unsupported -vsync option. |
| **Sum** | **80.798** | mixed | |

## Gate metrics — passed

| Metric | Result |
|---|---|
| Both active | 96.76% (minimum 94.47%) |
| Dark / Shadow active | 98.5% / 98.25% |
| Longest idle streak | 2 frames (maximum 4) |
| Distance range | 1.825 H |
| Midpoint travel | 0.434 H/s |
| Attacker follow | 14.9 cm |
| Deceleration ratio | 0.65 |
| Reaction uniqueness | 1.0 |
| Handoffs / flurries | 3 / 2 |
| Passthrough | 0 |
| Frozen or blank frames | none detected across all 399 frames |

## Target and render measurements

Delta E is CIE 1976; lower is closer. The approved sheets are turnarounds, so the comparison matches profile directions rather than identical combat poses.

| Metric | Approved | Target pixels | Render pixels | Delta E to target | Delta E to approved |
|---|---|---|---|---:|---:|
| Dark hair, lit | #E7DFF0 | #DED8F5 | #E7DFEF | 7.22 | 0.52 |
| Dark hair, shadow | #B8B0CC | #A9A4BF | #AEA8B5 | 7.8 | 8.86 |
| Dark dress, lit | #35304C | #35314D | #34304D | 0.82 | 0.76 |
| Dark dress, shadow | #222035 | #1D1D31 | #2A263A | 4.97 | 3.25 |
| Dark skin, lit | #F6E2D5 | #FBE1D2 | #F7E2D6 | 2.5 | 0.63 |
| Shadow hair, lit | #817C94 | #827D9A | #817C94 | 2.91 | 0.0 |
| Shadow hair, shadow | #524D63 | #5A5672 | #4A4656 | 10.1 | 4.92 |
| Shadow dress, lit | #39334B | #39334C | #39334A | 1.32 | 0.66 |
| Shadow dress, shadow | #262233 | #232030 | #2A263A | 4.07 | 2.79 |
| Shadow skin, lit | #F7DFD1 | #F5E1D6 | #F7DFD1 | 2.27 | 0.0 |
| Sky, upper | #73BFE3 | #5DB4E8 | #73BFE3 | 9.86 | 0.0 |
| Ground, lit | #ED9033 | #F0983A | #ED9033 | 3.55 | 0.0 |
| Ground, shadow | #C97228 | #CD722D | #C97228 | 2.38 | 0.0 |
| Rock, lit | #E4833A | #F5A14E | #E4833A | 11.98 | 0.0 |
| Rock, dark recess | #713827 | #8D5D4D | #713827 | 15.59 | 0.0 |
| Dark outer outline, px | 2.2 | 1.66 | 3.28 | — | — |
| Shadow outer outline, px | 2.2 | 1.54 | 2.57 | — | — |
| Rock detail edges, % | — | 2.67 | 11.72 | — | — |
| Rock near-black pixels, % | 0 ink | 0.0 | 0.0 | — | — |

## Reproduction

Copy the scripts, rules and scene script into C:\AI\Tools\anim-studio\grok_engine\dbs\final\.

1. Run `python pipeline_v2.py prepare` to compile, retarget and prepare the scene.
2. Set DBS_COMPILED to the prepared scene_v2_dbs.json, DBS_RULES to dbs_style_rules.json, and DBS_REBUILD_STYLE=1 to rebuild the style (or 0 to reuse it). Unset DBS_SKIP_ANIM_WRITE for a new scene and leave DBS_RANGE empty.
3. Build and load: `UnrealEditor-Cmd.exe FightStage.uproject -run=pythonscript -script=C:\AI\Tools\anim-studio\grok_engine\dbs\final\dbs_build_and_load_v2.py -unattended -nop4 -nosplash`
4. Render: `UnrealEditor-Cmd.exe FightStage.uproject /Game/GrokEngineScene/DBS/L_DBSStage_v2 -game -LevelSequence=/Game/GrokEngineScene/DBS/Seq/LS_dbs_canyon_reversal_v2 -MoviePipelineConfig=/Game/GrokEngineScene/DBS/Seq/MRQ_dbs_canyon_reversal_v2 -windowed -resx=1920 -resy=1080 -RenderOffscreen -Unattended -NoLoadingScreen -NoScreenMessages -nosplash -NoSound`
5. Run `python encode_v2.py`.

The research and comparison scripts use the box paths of the approved reference images.

## Remaining visual limitations

- A horizontal seam crosses the procedural canyon backdrop, and its repeated rock formations differ from the approved canyon. Foreground rocks enter some corners.
- The power-up aura is slightly offset ahead of Dark, with a somewhat jagged outline.
- Some heavy-impact stars still overlap the fighters' heads. Guards often hide the eyes.
- The compiler reported a 59.7 cm distance at the finisher contact (frame 364).
- The Unreal Python commandlet crashed during shutdown after successfully saving; Movie Render Queue exited normally.
