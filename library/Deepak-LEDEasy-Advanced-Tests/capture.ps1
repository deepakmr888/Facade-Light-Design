param([Parameter(Mandatory=$true)][string]$Name)
Add-Type -AssemblyName System.Drawing
$b=[Drawing.Bitmap]::new(1920,1040,[Drawing.Imaging.PixelFormat]::Format24bppRgb)
$g=[Drawing.Graphics]::FromImage($b)
$g.CopyFromScreen(0,0,0,0,$b.Size)
$b.Save((Join-Path $PSScriptRoot ('evidence/'+$Name+'.png')))
$g.Dispose();$b.Dispose()

