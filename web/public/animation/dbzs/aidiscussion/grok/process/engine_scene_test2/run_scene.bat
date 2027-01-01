@echo off
setlocal enabledelayedexpansion
REM Usage: run_scene.bat <path	oscene_compiled.json> [--render] [--preview]
if "%~1"=="" (
  echo Usage: run_scene.bat ^<scene_compiled.json^> [--render] [--preview]
  exit /b 1
)
set "SCENE_JSON=%~f1"
set "DO_RENDER=0"
set "DO_PREVIEW=0"
if "%~2"=="--render" set "DO_RENDER=1"
if "%~3"=="--render" set "DO_RENDER=1"
if "%~2"=="--preview" set "DO_PREVIEW=1"
if "%~3"=="--preview" set "DO_PREVIEW=1"

set "UE=C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe"
set "PROJ=C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\FightStage.uproject"
set "ENGINE_DIR=C:\AI\Tools\anim-studio\grok_engine"
set "FFMPEG=C:\AI\Tools\media\ffmpeg\ffmpeg.exe"

set "GROK_SCENE_JSON=%SCENE_JSON%"
echo [run_scene] Loading %SCENE_JSON% into UE 5.8...
"%UE%" "%PROJ%" -ExecutePythonScript="%ENGINE_DIR%\ue5_load_scene.py" -unattended -nop4 -nosplash
if errorlevel 1 exit /b %errorlevel%

for /f "usebackq tokens=1,2 delims==" %%A in (`powershell -NoProfile -Command "$j=Get-Content '%ENGINE_DIR%\last_load_timing.json'|ConvertFrom-Json; Write-Output ('SCENE_ID='+$j.scene_id); Write-Output ('MAP_PATH='+$j.map_path); Write-Output ('SEQ_PATH='+$j.seq_path); Write-Output ('MRQ_PATH='+$j.mrq_path); Write-Output ('OUT_DIR='+$j.output_dir); Write-Output ('FPS='+$j.fps)"`) do set "%%A=%%B"

if "%DO_PREVIEW%"=="1" (
  echo [run_scene] Launching fast -game preview ^(no MRQ^)...
  start "" "%UE%" "%PROJ%" "%MAP_PATH%" -game -windowed -resx=1280 -resy=720 -NoLoadingScreen -nosplash
  exit /b 0
)

if "%DO_RENDER%"=="1" (
  echo [run_scene] Rendering 1920x1080 @ %FPS%fps via MRQ...
  if exist "%OUT_DIR%" del /Q "%OUT_DIR%\*.png" 2>nul
  "%UE%" "%PROJ%" "%MAP_PATH%" -game -LevelSequence="%SEQ_PATH%" -MoviePipelineConfig="%MRQ_PATH%" -windowed -resx=1920 -resy=1080 -RenderOffscreen -Unattended -NoLoadingScreen -NoScreenMessages -nosplash
  if errorlevel 1 exit /b %errorlevel%
  echo [run_scene] Encoding MP4 via ffmpeg...
  "%FFMPEG%" -y -framerate %FPS% -i "%OUT_DIR%\%SCENE_ID%.%%04d.png" -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart "%ENGINE_DIR%\%SCENE_ID%_clean.mp4"
  if errorlevel 1 exit /b %errorlevel%
  echo [run_scene] DONE: %ENGINE_DIR%\%SCENE_ID%_clean.mp4
)
exit /b 0
