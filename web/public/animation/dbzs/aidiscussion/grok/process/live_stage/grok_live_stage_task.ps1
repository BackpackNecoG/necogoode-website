param(
  [ValidateSet("on","off","status")][string]$Mode = "status"
)
$ErrorActionPreference = "Stop"
$taskName = "GrokLiveStage"
$psDir = "C:\AI\Tools\anim-studio\pixelstream"
$launch = Join-Path $psDir "launch_live_stage.ps1"

function Test-OnAc {
  Add-Type -AssemblyName System.Windows.Forms
  return ([System.Windows.Forms.SystemInformation]::PowerStatus.PowerLineStatus -eq "Online")
}

if ($Mode -eq "status") {
  $t = Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
  if ($t) { Write-Output ("TASK=" + $t.State) } else { Write-Output "TASK=missing" }
  Write-Output ("AC=" + (Test-OnAc))
  exit 0
}

if ($Mode -eq "off") {
  $t = Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
  if ($t) { Disable-ScheduledTask -TaskName $taskName | Out-Null }
  & (Join-Path $psDir "stop_live_stage.ps1")
  Write-Output "GrokLiveStage disabled and live stage stopped."
  exit 0
}

# on
$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument ("-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"" + $launch + "`" -Redact -Stage styled")
$trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries:$false -DontStopIfGoingOnBatteries -Hidden -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Force | Out-Null
Enable-ScheduledTask -TaskName $taskName | Out-Null
Write-Output "GrokLiveStage registered for logon, hidden, AC only."
if (Test-OnAc) {
  $running = Get-Process | Where-Object { $_.ProcessName -match "^UnrealEditor" }
  if (-not $running) {
    Start-Process -FilePath "powershell.exe" -ArgumentList @("-NoProfile", "-WindowStyle", "Hidden", "-ExecutionPolicy", "Bypass", "-File", $launch, "-Redact", "-Stage", "styled") -WindowStyle Hidden | Out-Null
    Write-Output "Started live stage because the laptop is on AC."
  } else {
    Write-Output "Live stage already running; left it alone."
  }
} else {
  Write-Output "On battery; logon task is enabled but the live stage was not started."
}

