param([int]$UePid)
Add-Type @"
using System;
using System.Text;
using System.Collections.Generic;
using System.Runtime.InteropServices;
public class HideWins {
  public delegate bool EnumProc(IntPtr hWnd, IntPtr lParam);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc lpEnumFunc, IntPtr lParam);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint pid);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
  public static uint Target;
  public static int HiddenCount;
  public static bool Callback(IntPtr h, IntPtr l) {
    uint p;
    GetWindowThreadProcessId(h, out p);
    if (p == Target && IsWindowVisible(h)) {
      ShowWindow(h, 0); // SW_HIDE
      HiddenCount++;
    }
    return true;
  }
}
"@
$deadline = (Get-Date).AddSeconds(90)
while ((Get-Date) -lt $deadline) {
  $p = Get-Process -Id $UePid -ErrorAction SilentlyContinue
  if (-not $p) { break }
  [HideWins]::Target = [uint32]$UePid
  $cb = [HideWins+EnumProc]{ param($h,$l) [HideWins]::Callback($h,$l) }
  [HideWins]::EnumWindows($cb, [IntPtr]::Zero) | Out-Null
  try { if ($p.PriorityClass -ne "BelowNormal") { $p.PriorityClass = "BelowNormal" } } catch {}
  Start-Sleep -Seconds 2
}
