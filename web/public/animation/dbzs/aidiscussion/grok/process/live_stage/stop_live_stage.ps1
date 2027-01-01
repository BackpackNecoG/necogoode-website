$ErrorActionPreference = "Continue"
$psDir = "C:\AI\Tools\anim-studio\pixelstream"
$pidsPath = Join-Path $psDir "pids.json"
if (Test-Path $pidsPath) {
  $pids = Get-Content $pidsPath -Raw | ConvertFrom-Json
  foreach ($k in @("cloudflared", "proxy", "worker", "sws", "ue")) {
    $id = $pids.$k
    if ($id) {
      $p = Get-Process -Id $id -ErrorAction SilentlyContinue
      if ($p) {
        Write-Output "Stopping $k (PID $id)..."
        Stop-Process -Id $id -Force -ErrorAction SilentlyContinue
      }
    }
  }
  Remove-Item $pidsPath -Force -ErrorAction SilentlyContinue
  Write-Output "Stopped live stage processes."
} else {
  Write-Output "No pids.json found."
}
& (Join-Path $psDir "publish_live_stage_blob.ps1") -Online $false -Redact
