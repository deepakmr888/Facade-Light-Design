param([string]$Name)
Add-Type -AssemblyName System.Drawing
$b=New-Object Drawing.Bitmap(1920,1040);$g=[Drawing.Graphics]::FromImage($b)
$ok=$false
foreach($i in 1..30){$g.CopyFromScreen(0,0,0,0,$b.Size);$c=$b.GetPixel(100,300);if($c.R -gt 100 -and $c.G -gt 100 -and $c.B -gt 100){$ok=$true;break};Start-Sleep -Milliseconds 100}
$b.Save((Join-Path $PSScriptRoot ('evidence/'+$Name+'.png')));$g.Dispose();$b.Dispose();Write-Output ('Sculpt tree painted: '+$ok)
