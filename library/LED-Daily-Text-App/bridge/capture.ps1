param([Parameter(Mandatory=$true)][string]$Destination)
Add-Type -AssemblyName System.Drawing
$bitmap=[Drawing.Bitmap]::new(1920,1040)
$graphics=[Drawing.Graphics]::FromImage($bitmap)
try {$graphics.CopyFromScreen(0,0,0,0,$bitmap.Size);$bitmap.Save($Destination)} finally {$graphics.Dispose();$bitmap.Dispose()}
