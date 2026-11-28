param([string]$Name)
Add-Type -AssemblyName System.Drawing
$bitmap=[Drawing.Bitmap]::new(1920,1040,[Drawing.Imaging.PixelFormat]::Format24bppRgb)
$graphics=[Drawing.Graphics]::FromImage($bitmap)
$graphics.CopyFromScreen(0,0,0,0,$bitmap.Size)
$root=Split-Path $PSScriptRoot
$bitmap.Save((Join-Path $root ('evidence/'+$Name+'.bmp')),[Drawing.Imaging.ImageFormat]::Bmp)
$graphics.Dispose()
$bitmap.Dispose()
