param([string]$Folder)
Add-Type -AssemblyName System.Drawing
$full=New-Object Drawing.Bitmap(1920,1080)
$small=New-Object Drawing.Bitmap(1280,720)
$g=[Drawing.Graphics]::FromImage($full)
$s=[Drawing.Graphics]::FromImage($small)
$s.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$clock=[Diagnostics.Stopwatch]::StartNew();$i=0;$times=@()
while (!(Test-Path (Join-Path $Folder 'stop')) -and $clock.Elapsed.TotalSeconds -lt 240) {
 $g.CopyFromScreen(0,0,0,0,$full.Size)
 $s.DrawImage($full,0,0,1280,720)
 $small.Save((Join-Path $Folder ('{0:D5}.jpg' -f $i)),[Drawing.Imaging.ImageFormat]::Jpeg)
 $times += $clock.Elapsed.TotalSeconds;$i++
 $delay=[int](1000*($i/5-$clock.Elapsed.TotalSeconds));if($delay -gt 0){Start-Sleep -Milliseconds $delay}
}
$times | ConvertTo-Json | Set-Content (Join-Path $Folder 'timestamps.json')
$g.Dispose();$s.Dispose();$full.Dispose();$small.Dispose()
