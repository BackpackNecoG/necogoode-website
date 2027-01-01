# Publish live-stage discovery blob to private Azure container studio.
# Storage key is fetched by az at runtime (--auth-mode key) and is never written to disk or git.
param(
  [Parameter(Mandatory=$true)][bool]$Online,
  [switch]$Redact
)
$ErrorActionPreference = "Continue"
$psDir = "C:\AI\Tools\anim-studio\pixelstream"
$tokPath = Join-Path $psDir "token.txt"
$urlPath = Join-Path $psDir "tunnel_url.txt"
$token = ""
if (Test-Path $tokPath) { $token = (Get-Content $tokPath -Raw).Trim() }
$tunnelUrl = ""
if (Test-Path $urlPath) { $tunnelUrl = (Get-Content $urlPath -Raw).Trim() }
$updated = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
$payload = [ordered]@{
  tunnel_url = $tunnelUrl
  token = $token
  iframe_path = "/uiless.html"
  updated_at = $updated
  online = [bool]$Online
}
$json = ($payload | ConvertTo-Json -Compress)
$tmp = Join-Path $env:TEMP ("live_stage_" + [guid]::NewGuid().ToString("N") + ".json")
$utf8 = New-Object System.Text.UTF8Encoding $false
[IO.File]::WriteAllText($tmp, $json, $utf8)
try {
  $az = "C:\Program Files (x86)\Microsoft SDKs\Azure\CLI2\wbin\az.cmd"
  & $az storage blob upload --account-name stnecogoodestudio --container-name studio --name config/live_stage.json --auth-mode key --overwrite true --content-type application/json --file $tmp --only-show-errors -o none 2>&1 | Out-Null
  if ($LASTEXITCODE -eq 0) {
    Write-Output ("AZURE_BLOB=studio/config/live_stage.json online=" + $Online.ToString().ToLower())
  } else {
    Write-Output ("WARNING: Azure blob upload failed (exit " + $LASTEXITCODE + "). Live stage itself is unaffected.")
  }
} finally {
  if (Test-Path $tmp) { Remove-Item $tmp -Force -ErrorAction SilentlyContinue }
}
