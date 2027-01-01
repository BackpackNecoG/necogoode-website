# Grok Live Fight Stage — Unreal Engine 5.8 Pixel Streaming 2

Live Unreal Engine 5.8 Pixel Streaming 2 setup on Neco Goode's Windows laptop (RTX 5080 Laptop GPU) so `https://www.necogoode.com/animation/automate/` can embed the real Unreal fight stage (`/Game/GrokEngineScene/L_EngineStage`) in an `<iframe>` and push scene scripts in real time from an iPhone or desktop browser.

## Architecture

```
iPhone / Browser (https://www.necogoode.com/animation/automate/)
  │  iframe: https://<tunnel>/uiless.html?token=<token>&AutoPlayVideo=true&AutoConnect=true
  ▼
Cloudflare Quick Tunnel (cloudflared.exe) ──► 127.0.0.1:8090 (stage_proxy.mjs)
                                                ├─ Token auth gate (token.txt)
                                                ├─ CSP frame-ancestors for necogoode.com
                                                ├─ Injects /stage-bridge.js (WS token + postMessage + emitUIInteraction)
                                                ├─ POST /api/stage/command -> scene_compile.py / stage_cmd.json
                                                └─ Proxies HTTP + WebSocket ──► 127.0.0.1:8080 (SignallingWebServer)
                                                                                   ▲
                                                                                   │ ws://127.0.0.1:8888
                                                                                   ▼
                                                 UnrealEditor.exe (UE 5.8, PixelStreaming2 LevelEditorViewport)
                                                   └─ ue5_live_stage_runner.py (hot-reloads scene_compiled.json in ~1.5s,
                                                      loops Level Sequence playback, handles play/pause/restart/camera)
```

## Laptop Paths

- Pixel Streaming folder: `C:\AI\Tools\anim-studio\pixelstream\`
- Shared secret token (NEVER commit): `C:\AI\Tools\anim-studio\pixelstream\token.txt`
- Current quick-tunnel URL: `C:\AI\Tools\anim-studio\pixelstream\tunnel_url.txt`
- Dev UE 5.8 project: `C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\FightStage.uproject` (`PixelStreaming2` enabled)
- Stage map: `/Game/GrokEngineScene/L_EngineStage`

## Start / Stop

```bat
C:\AI\Tools\anim-studio\pixelstream\start_live_stage.bat
C:\AI\Tools\anim-studio\pixelstream\stop_live_stage.bat
```

Pass `-Redact` to `start_live_stage.bat -Redact` to print `<token>` instead of the raw secret.

## Player & Embed URL Format

- Full player UI: `https://<tunnel>.trycloudflare.com/?token=<token>&AutoPlayVideo=true&AutoConnect=true`
- Clean iframe embed (recommended for `necogoode.com/animation/automate/`):
  `https://<tunnel>.trycloudflare.com/uiless.html?token=<token>&AutoPlayVideo=true&AutoConnect=true`

Authentication accepts `?token=<token>`, `X-Stage-Token: <token>`, `Authorization: Bearer <token>`, or the `HttpOnly; SameSite=None; Secure` cookie set on initial load. Any unauthenticated HTTP or WebSocket request receives `401 Unauthorized`.

> Note: `trycloudflare.com` quick-tunnel URLs change on each restart. For a fixed hostname (e.g. `stage.necogoode.com`), create a named Cloudflare Tunnel once logged into Neco's Cloudflare account (`cloudflared tunnel login`).

## Sending Live Scene & Control Commands

Three equivalent ways from the embedding page on `https://www.necogoode.com/animation/automate/`:

1. **`iframe.contentWindow.postMessage(payload, "*")`** (recommended for cross-origin iframe):
   The injected `/stage-bridge.js` receives the message, calls `POST /api/stage/command?token=<token>`, and posts back `{ type: "stage_ack", request_type, ok, ... }`.
2. **`emitUIInteraction(payload)`** (Pixel Streaming data-channel style):
   `/stage-bridge.js` hooks `window.emitUIInteraction` so JSON strings or objects with the command types below are forwarded automatically.
3. **Direct HTTP**: `POST https://<tunnel>/api/stage/command` with header `X-Stage-Token: <token>` and `Content-Type: application/json`.

### Supported JSON Payloads

- **Load & compile a new fight scene** (~2.5s compile + ~1.5s UE hot-reload):
  ```json
  {
    "type": "load_scene",
    "scene_script": {
      "scene_id": "my_scene",
      "fps": 30,
      "beats": [ ... ]
    }
  }
  ```
- **Playback controls**:
  ```json
  { "type": "play" }
  { "type": "pause" }
  { "type": "restart" }
  ```
- **Camera controls**:
  ```json
  { "type": "camera", "mode": "wide" }
  { "type": "camera", "mode": "close" }
  { "type": "camera", "mode": "orbit" }
  ```
- **Status check**: `GET https://<tunnel>/api/stage/status?token=<token>`

## WebRTC, NAT & Cellular TURN

- `peer_options.json` configures public STUN servers (`stun.l.google.com:19302`, `stun1.l.google.com:19302`, `stun.cloudflare.com:3478`).
- **Wi-Fi / standard residential NAT**: WebRTC P2P UDP connects via STUN.
- **Cellular CGNAT / strict symmetric NAT / UDP-blocked networks**: Requires a TURN relay (UDP/3478 + TCP/443). To enable TURN without running a server, create a free **Cloudflare Calls TURN** token (1,000 GB/month free tier in the Cloudflare dashboard) and add its `iceServers` entry to `C:\AI\Tools\anim-studio\pixelstream\peer_options.json`, then restart with `stop_live_stage.bat` + `start_live_stage.bat`.

## Verified Performance (Jan 1, 2027)

- Codec: `video/H264` (iPhone Safari compatible)
- Observed FPS: **51–58 FPS** at `2032x810` viewport capture
- Scene compile (`engine_scene_test2`, 278 frames / 9.27s): **2.48s**
- UE 5.8 in-place hot-reload: **1.47–1.69s**
- End-to-end beats sent -> live Unreal motion: **~4.2s**
