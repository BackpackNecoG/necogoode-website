# Grok Live Fight Stage — Unreal Engine 5.8 Pixel Streaming 2

Live Unreal Engine 5.8 Pixel Streaming 2 on Neco Goode's Windows laptop. The default stage is the styled CanyonDBZ stage `/Game/GrokEngineScene/L_StyledStage` with Dark = `/Game/ChoreoLive/Fighters/A/library_showcase_A` and Shadow = `/Game/ChoreoLive/Fighters/B/library_showcase_B`. The older Quinn stage `/Game/GrokEngineScene/L_EngineStage` remains available with `start_live_stage.bat -Stage engine`.

## Start / Stop

```bat
C:\AI\Tools\anim-studio\pixelstream\start_live_stage.bat
C:\AI\Tools\anim-studio\pixelstream\start_live_stage.bat -Stage styled
C:\AI\Tools\anim-studio\pixelstream\start_live_stage.bat -Stage engine
C:\AI\Tools\anim-studio\pixelstream\stop_live_stage.bat
```

Pass `-Redact` to print `<token>` instead of the secret. The token lives only in `C:\AI\Tools\anim-studio\pixelstream\token.txt`.

## Azure discovery blob

After cloudflared prints its quick-tunnel URL, `publish_live_stage_blob.ps1` uploads a private blob with the laptop's logged-in Azure CLI (subscription SoloLiftBPM):

- Account: `stnecogoodestudio`
- Container: `studio`
- Blob: `config/live_stage.json`
- Auth: `--auth-mode key` (the storage key is fetched by az at runtime and is never written to disk or git)

```json
{"tunnel_url":"https://....trycloudflare.com","token":"<from token.txt>","iframe_path":"/uiless.html","updated_at":"<ISO UTC>","online":true}
```

`stop_live_stage.ps1` uploads the same blob with `"online": false`. The studio site API can read this blob server-side and hand the iframe URL only to signed-in Neco.

Player URL format:

`https://<tunnel>.trycloudflare.com/uiless.html?token=<token>&AutoPlayVideo=true&AutoConnect=true`

## Styled hot reload

1. The page sends `{"type":"load_scene","scene_script":{...}}`.
2. `stage_proxy.mjs` runs `scene_compile.py` and writes `grok_engine/scene_compiled.json`.
3. `ue5_live_stage_runner.py` sees the change, runs `retarget_to_styled.py` (Quinn tracks to the 184-bone L4 skeleton, meter-space because root `Darkness` has scale 100, plus palm-blast FX keys), then `ue5_load_styled_scene.load_styled_scene(..., in_place=True)` writes Fighter_A / Fighter_B and the palm-blast FX.
4. Playback starts at frame 1 to skip the frame-0 T-pose.
5. The viewport is piloted on `Engine_StyledCam`.

Measured on engine_scene_test2 (278 frames), from the public tunnel:

- compile: about 4.0 s
- retarget: about 2.6 s
- in-place styled load: about 1.5 s
- beats sent to first styled reload visible in status: about 11.2 s
- a second reload followed about 2 s later (anim write about 4.6 s), so the scene can refresh twice after one request

## Commands

- `{"type":"load_scene","scene_script":{...}}`
- `{"type":"play"}`, `{"type":"pause"}`, `{"type":"restart"}`
- `{"type":"camera","mode":"wide"|"close"|"orbit"}`
- `GET /api/stage/status?token=<token>`


## Background / hidden operation

The live stage stays in the editor because hot-reload uses editor Python, which is not available in `-game`. It is launched with `Start-Process -WindowStyle Hidden` plus `-RenderOffscreen -Unattended -NoSplash -NoScreenMessages`, and `hide_live_stage_windows.ps1` hides any editor window that appears during the first 90 seconds. Unreal runs at BelowNormal priority.

SignallingWebServer, `stage_proxy.mjs`, and cloudflared are started with `-WindowStyle Hidden`.

Styled render jobs: `run_styled_scene.bat` uses `-RenderOffscreen -Unattended`. To launch that bat with no console window:

```powershell
powershell -NoProfile -WindowStyle Hidden -File C:\AI\Tools\anim-studio\pixelstream\run_styled_scene_hidden.ps1 -SceneJson <scene_compiled_styled.json> -Render
```

Logon task `GrokLiveStage` starts the styled live stage hidden at logon, and only when the laptop is on AC (`DisallowStartIfOnBatteries=true`). It was registered for the current user without admin.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\Tools\anim-studio\pixelstream\grok_live_stage_task.ps1 -Mode on
powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\Tools\anim-studio\pixelstream\grok_live_stage_task.ps1 -Mode off
powershell -NoProfile -ExecutionPolicy Bypass -File C:\AI\Tools\anim-studio\pixelstream\grok_live_stage_task.ps1 -Mode status
```
