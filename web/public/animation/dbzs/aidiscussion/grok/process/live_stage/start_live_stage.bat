@echo off
setlocal EnableDelayedExpansion
set "PS_DIR=C:\AI\Tools\anim-studio\pixelstream"
powershell -NoProfile -ExecutionPolicy Bypass -File "%PS_DIR%\launch_live_stage.ps1" %*
