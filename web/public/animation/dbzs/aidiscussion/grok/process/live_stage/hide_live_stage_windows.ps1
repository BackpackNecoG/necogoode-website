param([int]$UePid)
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class HideWins {
  public delegate bool EnumProc(IntPtr hWnd, IntPtr lParam);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc lpEnumFunc, IntPtr lParam);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint pid);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr hWnd, IntPtr after, int x, int y, int cx, int cy, uint flags);
  [DllImport("user32.dll")] public static extern bool IsZoomed(IntPtr hWnd);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr hWnd, System.Text.StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT r);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  public static uint Target;
  public static bool Callback(IntPtr h, IntPtr l) {
    uint p;
    GetWindowThreadProcessId(h, out p);
    if (p == Target && IsWindowVisible(h)) {
      if (IsZoomed(h)) ShowWindow(h, 9); // SW_RESTORE so the window can be parked off-screen
      RECT r;
      GetWindowRect(h, out r);
      int w = r.R - r.L;
      int hgt = r.B - r.T;
      // Keep the editor window realized so the streamed viewport stays 1920x1080,
      // but park it far off every monitor and never activate it.
      if (r.L > -30000 || w < 1920 || hgt < 1080) {
        SetWindowPos(h, IntPtr.Zero, -32000, -32000, Math.Max(w, 1920), Math.Max(hgt, 1080), 0x0010 | 0x0004);
      }
    }
    return true;
  }
}
"@
$deadline = (Get-Date).AddHours(24)
while ((Get-Date) -lt $deadline) {
  $p = Get-Process -Id $UePid -ErrorAction SilentlyContinue
  if (-not $p) { break }
  [HideWins]::Target = [uint32]$UePid
  $cb = [HideWins+EnumProc]{ param($h,$l) [HideWins]::Callback($h,$l) }
  [HideWins]::EnumWindows($cb, [IntPtr]::Zero) | Out-Null
  try { if ($p.PriorityClass -ne "BelowNormal") { $p.PriorityClass = "BelowNormal" } } catch {}
  Start-Sleep -Seconds 2
}
