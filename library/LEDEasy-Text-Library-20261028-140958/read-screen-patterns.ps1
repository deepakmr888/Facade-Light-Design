Add-Type -AssemblyName System.Drawing
$result=@{}
foreach($f in Get-ChildItem -LiteralPath (Join-Path $PSScriptRoot 'evidence') -Filter 'verify-*.png'){
 if($f.Name -like '*mapping*'){continue}
 $b=[Drawing.Bitmap]::FromFile($f.FullName)
 $pixels=New-Object Text.StringBuilder
 foreach($y in 0..15){foreach($x in 0..95){
  $c=$b.GetPixel([int][Math]::Floor(5+1910*($x+0.5)/96),[int][Math]::Floor(373+318*($y+0.5)/16))
  [void]$pixels.Append(('{0:X2}{1:X2}{2:X2}' -f $c.R,$c.G,$c.B))
 }}
 $b.Dispose();$result[$f.BaseName]=$pixels.ToString()
}
$result | ConvertTo-Json | Set-Content (Join-Path $PSScriptRoot 'verified-screen-pixels.json')
