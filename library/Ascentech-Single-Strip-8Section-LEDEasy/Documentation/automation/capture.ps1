param([Parameter(Mandatory=$true)][string]$Name)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$b=[Drawing.Bitmap]::new(1920,1040,[Drawing.Imaging.PixelFormat]::Format24bppRgb)
$g=[Drawing.Graphics]::FromImage($b)
$g.CopyFromScreen(0,0,0,0,$b.Size)
$taskRoot=Split-Path (Split-Path $PSScriptRoot)
$b.Save((Join-Path $taskRoot ('Verification/evidence/'+$Name+'.png')))
$g.Dispose();$b.Dispose()


