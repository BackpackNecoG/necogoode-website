param([switch]$Redact)
$ErrorActionPreference = "Stop"
$psDir = "C:\AI\Tools\anim-studio\pixelstream"
$logsDir = Join-Path $psDir "logs"
New-Item -ItemType Directory -Force -Path $logsDir | Out-Null

$existingUE = Get-Process | Where-Object { $_.ProcessName -match "^UnrealEditor" }
if ($existingUE) {
  Write-Output ("ERROR: UnrealEditor is already running (PID: " + ($existingUE.Id -join ", ") + "). Wait for it to finish or run stop_live_stage.bat first.")
  exit 1
}

$tokPath = Join-Path $psDir "token.txt"
if (-not (Test-Path $tokPath)) {
  $bytes = New-Object byte[] 32
  [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($bytes)
  $hex = ($bytes | ForEach-Object { $_.ToString("x2") }) -join ""
  [IO.File]::WriteAllText($tokPath, $hex)
}
$token = (Get-Content $tokPath -Raw).Trim()
$pids = @{}

# 1. Start SignallingWebServer (127.0.0.1:8080 player, 127.0.0.1:8888 streamer)
$swsDir = Join-Path $psDir "ps_infra\SignallingWebServer"
$swsEntry = Join-Path $swsDir "dist\index.js"
$httpRoot = Join-Path $swsDir "www"
$peerOpts = Join-Path $psDir "peer_options.json"
$swsArgs = @($swsEntry, "--no_config", "--serve", "--http_root", $httpRoot, "--homepage", "player.html", "--player_port", "8080", "--streamer_port", "8888", "--reverse-proxy", "--peer_options_file", $peerOpts, "--log_level_console", "info")
$swsProc = Start-Process -FilePath "node" -ArgumentList $swsArgs -WorkingDirectory $swsDir -RedirectStandardOutput (Join-Path $logsDir "sws_out.log") -RedirectStandardError (Join-Path $logsDir "sws_err.log") -WindowStyle Hidden -PassThru
$pids.sws = $swsProc.Id
Write-Output ("Started SignallingWebServer (PID " + $swsProc.Id + ")")

# 2. Start Auth & Scene Bridge Proxy (127.0.0.1:8090)
$proxyProc = Start-Process -FilePath "node" -ArgumentList @((Join-Path $psDir "stage_proxy.mjs")) -WorkingDirectory $psDir -RedirectStandardOutput (Join-Path $logsDir "proxy_out.log") -RedirectStandardError (Join-Path $logsDir "proxy_err.log") -WindowStyle Hidden -PassThru
$pids.proxy = $proxyProc.Id
Write-Output ("Started stage_proxy (PID " + $proxyProc.Id + ")")

# 3. Start Unreal Editor 5.8 GUI with PixelStreaming2 LevelEditorViewport + live stage runner
$ueExe = "C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe"
$uproj = "C:\AI\Tools\anim-studio\unreal_target_dev\FightStage\FightStage.uproject"
$runnerPy = Join-Path $psDir "ue5_live_stage_runner.py"
$q = [char]34
$execCmds = "py $runnerPy"
$ueArgStr = "$q$uproj$q /Game/GrokEngineScene/L_EngineStage -PixelStreamingConnectionURL=ws://127.0.0.1:8888 -PixelStreamingID=FightStage -PixelStreamingEditorStartOnLaunch -PixelStreamingEditorUseRemoteSignallingServer -PixelStreamingEditorSource=LevelEditorViewport -PixelStreamingEncoderCodec=H264 -PixelStreamingWebRTCFps=30 -ResX=1280 -ResY=720 -Windowed -NoSplash -ExecCmds=$q$execCmds$q"
$ueProc = Start-Process -FilePath $ueExe -ArgumentList $ueArgStr -PassThru
$pids.ue = $ueProc.Id
Write-Output ("Started UnrealEditor (PID " + $ueProc.Id + ")")

# 4. Start Cloudflare Quick Tunnel -> http://127.0.0.1:8090
$cfLog = Join-Path $logsDir "cloudflared.log"
if (Test-Path $cfLog) { Remove-Item $cfLog -Force }
$cfExe = Join-Path $psDir "cloudflared.exe"
$cfProc = Start-Process -FilePath $cfExe -ArgumentList @("tunnel", "--url", "http://127.0.0.1:8090", "--no-autoupdate") -WorkingDirectory $psDir -RedirectStandardOutput (Join-Path $logsDir "cloudflared_out.log") -RedirectStandardError $cfLog -WindowStyle Hidden -PassThru
$pids.cloudflared = $cfProc.Id
Write-Output ("Started cloudflared (PID " + $cfProc.Id + ")")

$pids | ConvertTo-Json | Set-Content -Path (Join-Path $psDir "pids.json") -Encoding UTF8

$tunnelUrl = ""
for ($i = 0; $i -lt 50; $i++) {
  Start-Sleep -Milliseconds 500
  if (Test-Path $cfLog) {
    $txt = Get-Content $cfLog -Raw -ErrorAction SilentlyContinue
    if ($txt -match "(https://[a-z0-9-]+\.trycloudflare\.com)") {
      $tunnelUrl = $Matches[1]
      break
    }
  }
}

if ($tunnelUrl) {
  Set-Content -Path (Join-Path $psDir "tunnel_url.txt") -Value $tunnelUrl -Encoding UTF8
  Write-Output "TUNNEL_URL=$tunnelUrl"
  if ($Redact) {
    Write-Output "PLAYER_URL=$tunnelUrl/?token=<token>"
    Write-Output "IFRAME_URL=$tunnelUrl/uiless.html?token=<token>"
  } else {
    Write-Output "PLAYER_URL=$tunnelUrl/?token=$token"
    Write-Output "IFRAME_URL=$tunnelUrl/uiless.html?token=$token"
  }
} else {
  Write-Output "WARNING: Tunnel URL not detected within 25s. Check $cfLog"
}