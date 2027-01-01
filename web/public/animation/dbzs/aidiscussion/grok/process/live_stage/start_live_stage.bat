@echo off
setlocal EnableDelayedExpansion
set "PS_DIR=C:\AI\Tools\anim-studio\pixelstream"
set "UE_EXE=C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe"
set "UPROJ=C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\FightStage.uproject"
set "MAP=/Game/GrokEngineScene/L_EngineStage"

powershell -NoProfile -ExecutionPolicy Bypass -File "%PS_DIR%\launch_live_stage.ps1" %*
