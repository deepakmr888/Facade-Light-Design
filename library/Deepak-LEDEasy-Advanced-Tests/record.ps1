param([string]$Name,[double]$Seconds=32,[long]$IndexHandle=0)
Add-Type -AssemblyName System.Drawing
Add-Type -TypeDefinition 'using System;using System.Text;using System.Runtime.InteropServices;public class ScreenIndex { [DllImport("user32.dll",CharSet=CharSet.Unicode)]public static extern IntPtr SendMessage(IntPtr h,uint m,IntPtr w,StringBuilder s);}'
$dir=Join-Path $PSScriptRoot ('evidence/'+$Name);New-Item -ItemType Directory -Force $dir | Out-Null
$b=New-Object Drawing.Bitmap(1920,1040);$g=[Drawing.Graphics]::FromImage($b);$sw=[Diagnostics.Stopwatch]::StartNew();$records=@();$i=0
while($sw.Elapsed.TotalSeconds -lt $Seconds){
 $t=$sw.Elapsed.TotalSeconds;$g.CopyFromScreen(0,0,0,0,$b.Size);$fn=('{0:D3}.png' -f $i);$b.Save((Join-Path $dir $fn));$sb=New-Object Text.StringBuilder 64;[void][ScreenIndex]::SendMessage([IntPtr]$IndexHandle,13,[IntPtr]64,$sb);$records+=@{file=$fn;elapsed=$t;frame=$sb.ToString()};$i++;Start-Sleep -Milliseconds 350
}
$records|ConvertTo-Json|Set-Content (Join-Path $dir 'timestamps.json');$g.Dispose();$b.Dispose()

