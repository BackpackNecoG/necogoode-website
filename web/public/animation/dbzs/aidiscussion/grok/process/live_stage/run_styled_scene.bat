@echo off
setlocal enabledelayedexpansion
if "%~1"=="" (
  echo Usage: run_styled_scene.bat ^<scene_compiled_styled.json^> [--render] [--preview]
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
echo [run_styled] Loading %SCENE_JSON% into UE 5.8 L_StyledStage...
"%UE%" "%PROJ%" -ExecutePythonScript="%ENGINE_DIR%\ue5_load_styled_scene.py" -RenderOffscreen -Unattended -nop4 -nosplash -NoScreenMessages
if errorlevel 1 exit /b %errorlevel%

for /f "usebackq tokens=1,2 delims==" %%A in (`powershell -NoProfile -WindowStyle Hidden -Command "$j=Get-Content '%ENGINE_DIR%\last_styled_load_timing.json'|ConvertFrom-Json; Write-Output ('SCENE_ID='+$j.scene_id); Write-Output ('MAP_PATH='+$j.map_path); Write-Output ('SEQ_PATH='+$j.seq_path); Write-Output ('MRQ_PATH='+$j.mrq_path); Write-Output ('OUT_DIR='+$j.output_dir); Write-Output ('FPS='+$j.fps)"`) do set "%%A=%%B"

if "%DO_PREVIEW%"=="1" (
  echo [run_styled] Launching hidden offscreen -game preview...
  powershell -NoProfile -WindowStyle Hidden -Command "Start-Process -FilePath '%UE%' -ArgumentList @('%PROJ%','%MAP_PATH%','-game','-windowed','-resx=1280','-resy=720','-RenderOffscreen','-Unattended','-NoLoadingScreen','-nosplash','-NoScreenMessages') -WindowStyle Hidden"
  exit /b 0
)

if "%DO_RENDER%"=="1" (
  echo [run_styled] Rendering 1920x1080 @ %FPS%fps via MRQ...
  if exist "%OUT_DIR%" del /Q "%OUT_DIR%\*.png" 2>nul
  "%UE%" "%PROJ%" "%MAP_PATH%" -game -LevelSequence="%SEQ_PATH%" -MoviePipelineConfig="%MRQ_PATH%" -windowed -resx=1920 -resy=1080 -RenderOffscreen -Unattended -NoLoadingScreen -NoScreenMessages -nosplash
  if errorlevel 1 exit /b %errorlevel%
  echo [run_styled] Encoding MP4 via ffmpeg...
  "%FFMPEG%" -y -framerate %FPS% -start_number 1 -i "%OUT_DIR%\%SCENE_ID%.%%04d.png" -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart "%ENGINE_DIR%\%SCENE_ID%.mp4"
  if errorlevel 1 exit /b %errorlevel%
  echo [run_styled] DONE: %ENGINE_DIR%\%SCENE_ID%.mp4
)
exit /b 0
