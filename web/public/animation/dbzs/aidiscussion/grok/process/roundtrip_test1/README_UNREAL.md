# Unreal Engine 5.8 Headless Render Guide — Grok Roundtrip Test 1 (Windows 11 / RTX 5080)

Recreates the measured rising-knee clinch sequence in **Unreal Engine 5.8** using **zero AI** — pure skeletal FBX data, Level Sequence, CineCamera, and Movie Render Queue.

## Safety Guarantee
- **Never modifies existing maps or assets.** Everything is written under `/Game/GrokRoundtrip/`:
  - Map: `/Game/GrokRoundtrip/Maps/L_GrokRoundtripTest1`
  - Anims: `/Game/GrokRoundtrip/Anims/Dark/`, `/Game/GrokRoundtrip/Anims/Shadow/`
  - Level Sequence: `/Game/GrokRoundtrip/Seq/LS_GrokRoundtripTest1` (24 fps, 145 frames, marked contact frame `f=65`)

## Files to Copy to `C:\AI\Tools\anim-studio\roundtrip_test1\`
1. `dark_clinch_knee_ue5.fbx`
2. `shadow_clinch_knee_ue5.fbx`
3. `ue5_recreate_roundtrip.py`

## Step 1: Build Level, Import FBX, and Create Level Sequence Headless (cmd.exe)
```bat
"C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe" "C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\FightStage.uproject" -ExecutePythonScript="C:\AI\Tools\anim-studio\roundtrip_test1\ue5_recreate_roundtrip.py" -unattended -nop4 -nosplash
```

## Step 2: Render via Movie Render Queue (Headless CLI)
```bat
"C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe" "C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\FightStage.uproject" "/Game/GrokRoundtrip/Maps/L_GrokRoundtripTest1" -game -LevelSequence="/Game/GrokRoundtrip/Seq/LS_GrokRoundtripTest1" -MoviePipelineConfig="/Game/GrokRoundtrip/Seq/LS_GrokRoundtripTest1" -windowed -ResX=1280 -ResY=720 -NoLoadingScreen -NoScreenMessages -unattended
```
*(Or open `FightStage.uproject` in `UnrealEditor.exe`, open `Window -> Cinematics -> Movie Render Queue`, and click **Render (Local)** on the pre-populated `GrokRoundtripTest1` job.)*

## Step 3: Encode Rendered PNG Sequence to MP4
```bat
ffmpeg -y -framerate 24 -i "C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\Saved\MovieRenders\GrokRoundtripTest1\rt1_ue5_%04d.png" -c:v libx264 -pix_fmt yuv420p -crf 18 "C:\AI\Tools\anim-studio\roundtrip_test1\roundtrip_test1_ue5_render.mp4"
```

## Retargeting to Dark & Shadow
Edit `CONFIG` at the top of `ue5_recreate_roundtrip.py` to point `dark_mesh`, `shadow_mesh`, and `ik_retargeter` at your character SkeletalMesh and `IKRetargeter` assets (or copy `SK_Mannequin` from `C:\AI\Models\ue5_mannequins_2026-12-28\ue_export_project\MannequinExport.uproject`).
