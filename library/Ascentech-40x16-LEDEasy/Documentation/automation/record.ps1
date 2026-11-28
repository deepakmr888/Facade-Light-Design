param([string]$Name,[double]$Seconds=12,[long]$IndexHandle=0,[int]$IntervalMs=150,[switch]$Viewport)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -TypeDefinition 'using System;using System.Text;using System.Runtime.InteropServices;public class NativeCounter { [DllImport("user32.dll",CharSet=CharSet.Unicode)]public static extern IntPtr SendMessage(IntPtr h,uint m,IntPtr w,StringBuilder s);}'
$taskRoot=Split-Path (Split-Path $PSScriptRoot)
$requestedSeconds=$Seconds
$minimumFile=Join-Path $taskRoot 'Verification/Capture-Minimum-Duration.json'
if(Test-Path -LiteralPath $minimumFile){$minimums=Get-Content -Raw -LiteralPath $minimumFile|ConvertFrom-Json;$entry=$minimums.PSObject.Properties[$Name];if($null -ne $entry){$Seconds=[Math]::Max($Seconds,[double]$entry.Value)}}
$dir=Join-Path $taskRoot ('Verification/evidence/'+$Name)
New-Item -ItemType Directory -Force $dir|Out-Null
if($Viewport){$sx=5;$sy=150;$width=1910;$height=764}else{$sx=0;$sy=0;$width=1920;$height=1040}
$b=[Drawing.Bitmap]::new($width,$height,[Drawing.Imaging.PixelFormat]::Format24bppRgb)
$g=[Drawing.Graphics]::FromImage($b);$sw=[Diagnostics.Stopwatch]::StartNew();$records=@();$i=0
while($sw.Elapsed.TotalSeconds -lt $Seconds){
 $t=$sw.Elapsed.TotalSeconds;$g.CopyFromScreen($sx,$sy,0,0,$b.Size)
 $fn=('{0:D4}.png' -f $i);$b.Save((Join-Path $dir $fn))
 $sb=New-Object Text.StringBuilder 64;[void][NativeCounter]::SendMessage([IntPtr]$IndexHandle,13,[IntPtr]64,$sb)
 $records+=@{file=$fn;elapsed=$t;nativeCounter=$sb.ToString();screenRect=@($sx,$sy,$width,$height)}
 $i++;Start-Sleep -Milliseconds $IntervalMs
}
$records|ConvertTo-Json -Depth 5|Set-Content -Encoding UTF8 (Join-Path $dir 'timestamps.json')
@{name=$Name;requestedSeconds=$requestedSeconds;effectiveSeconds=$Seconds;actualElapsedSeconds=$sw.Elapsed.TotalSeconds;manualInput=$false}|ConvertTo-Json|Set-Content -Encoding UTF8 (Join-Path $dir 'session.json')
$g.Dispose();$b.Dispose()

