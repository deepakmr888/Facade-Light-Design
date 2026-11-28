Add-Type -AssemblyName System.Drawing
$result=@{}
foreach($f in Get-ChildItem -LiteralPath (Join-Path $PSScriptRoot 'evidence') -Recurse -Filter '*.png'){
 if($f.Name -eq 'initial.png'){continue}
 $b=[Drawing.Bitmap]::FromFile($f.FullName);$pixels=New-Object Text.StringBuilder
 foreach($y in 0..15){foreach($x in 0..95){$c=$b.GetPixel([int][Math]::Floor(5+1910*($x+.5)/96),[int][Math]::Floor(373+318*($y+.5)/16));[void]$pixels.Append(('{0:X2}{1:X2}{2:X2}' -f $c.R,$c.G,$c.B))}}
 $b.Dispose();$result[$f.FullName.Substring($PSScriptRoot.Length+10)]=$pixels.ToString()
}
$result|ConvertTo-Json|Set-Content -Encoding UTF8 (Join-Path $PSScriptRoot 'screen-pixels.json')
