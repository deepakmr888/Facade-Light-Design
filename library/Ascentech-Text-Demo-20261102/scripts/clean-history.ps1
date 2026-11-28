$base=Split-Path $PSScriptRoot -Parent
$original=Join-Path $base '01-Ocean-Scroll-recording-155954'
$clean=Join-Path $base '01-Ocean-Scroll-share-frames'
New-Item -ItemType Directory -Path $clean -Force | Out-Null
Add-Type -AssemblyName System.Drawing
$brush=New-Object Drawing.SolidBrush([Drawing.Color]::FromArgb(16,24,39))
Get-ChildItem -LiteralPath $original -Filter '*.jpg' | ForEach-Object {
 $target=Join-Path $clean $_.Name
 if ([int]$_.BaseName -lt 36) {
  $img=[Drawing.Image]::FromFile($_.FullName)
  $g=[Drawing.Graphics]::FromImage($img)
  $g.FillRectangle($brush,320,578,640,21)
  $img.Save($target,[Drawing.Imaging.ImageFormat]::Jpeg)
  $g.Dispose();$img.Dispose()
 } else {Copy-Item -LiteralPath $_.FullName -Destination $target}
}
$brush.Dispose()
