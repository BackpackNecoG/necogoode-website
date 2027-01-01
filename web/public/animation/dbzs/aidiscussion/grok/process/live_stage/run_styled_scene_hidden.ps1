param(
  [Parameter(Mandatory=$true)][string]$SceneJson,
  [switch]$Render,
  [switch]$Preview
)
$bat = "C:\AI\Tools\anim-studio\grok_engine\run_styled_scene.bat"
$args = @("/c", $bat, $SceneJson)
if ($Render) { $args += "--render" }
if ($Preview) { $args += "--preview" }
$p = Start-Process -FilePath "cmd.exe" -ArgumentList $args -WindowStyle Hidden -PassThru -Wait
exit $p.ExitCode
