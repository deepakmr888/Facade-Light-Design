param([string]$Action='capture',[string]$Value='',[int]$X=0,[int]$Y=0,[int]$Hwnd=0)
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;
public class NameUI {
[DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
[DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr h);
[DllImport("user32.dll")] public static extern bool AttachThreadInput(uint a,uint b,bool join);
[DllImport("kernel32.dll")] public static extern uint GetCurrentThreadId();
public delegate bool EnumProc(IntPtr h,IntPtr p);
[DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc p,IntPtr l);
[DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
[DllImport("user32.dll")] public static extern bool IsWindowEnabled(IntPtr h);
[DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h,out uint p);
[DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr h);
public static IntPtr Active(){IntPtr found=IntPtr.Zero; EnumWindows((h,l)=>{uint p;GetWindowThreadProcessId(h,out p);if(p==7024 && IsWindowVisible(h) && IsWindowEnabled(h) && GetWindowTextLength(h)>0){found=h;return false;} return true;},IntPtr.Zero);return found;}
[DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
[DllImport("user32.dll")] public static extern bool SetCursorPos(int x,int y);
[DllImport("user32.dll")] public static extern void mouse_event(uint f,uint x,uint y,uint d,UIntPtr e);
}
'@
if(!$Hwnd){$Hwnd=[NameUI]::Active().ToInt32()}; [uint32]$fgPid=0; $fg=[NameUI]::GetForegroundWindow(); $ft=[NameUI]::GetWindowThreadProcessId($fg,[ref]$fgPid); $ct=[NameUI]::GetCurrentThreadId(); [NameUI]::AttachThreadInput($ct,$ft,$true)|Out-Null; [NameUI]::BringWindowToTop([IntPtr]$Hwnd)|Out-Null; [NameUI]::SetForegroundWindow([IntPtr]$Hwnd)|Out-Null; [NameUI]::AttachThreadInput($ct,$ft,$false)|Out-Null; Start-Sleep -Milliseconds 250; [uint32]$activePid=0; [NameUI]::GetWindowThreadProcessId([NameUI]::GetForegroundWindow(),[ref]$activePid)|Out-Null; if($activePid -ne 7024){throw "Activation failed: $activePid"}
Start-Sleep -Milliseconds 150
if($Action -eq 'click'){[NameUI]::SetCursorPos($X,$Y)|Out-Null;Start-Sleep -Milliseconds 120;[NameUI]::mouse_event(2,0,0,0,[UIntPtr]::Zero);Start-Sleep -Milliseconds 80;[NameUI]::mouse_event(4,0,0,0,[UIntPtr]::Zero)}
if($Action -eq 'keys'){[System.Windows.Forms.SendKeys]::SendWait($Value)}
if($Action -eq 'capture'){$b=New-Object Drawing.Bitmap(1920,1040);$g=[Drawing.Graphics]::FromImage($b);$g.CopyFromScreen(0,0,0,0,$b.Size);$b.Save((Join-Path $PSScriptRoot "evidence/$Value.png"));$g.Dispose();$b.Dispose()}

if($Action -eq 'drag'){[NameUI]::SetCursorPos($X,$Y)|Out-Null;Start-Sleep -Milliseconds 150;[NameUI]::mouse_event(2,0,0,0,[UIntPtr]::Zero);Start-Sleep -Milliseconds 100;$v=$Value.Split(',');[NameUI]::SetCursorPos([int]$v[0],[int]$v[1])|Out-Null;Start-Sleep -Milliseconds 250;[NameUI]::mouse_event(4,0,0,0,[UIntPtr]::Zero)}




