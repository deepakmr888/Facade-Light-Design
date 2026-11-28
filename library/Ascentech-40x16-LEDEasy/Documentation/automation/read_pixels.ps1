param([string]$Prefix='')
Add-Type -AssemblyName System.Drawing
$taskRoot=Split-Path (Split-Path $PSScriptRoot);$dir=Join-Path $taskRoot 'Verification/evidence';$data=@{}
$cache=Join-Path $taskRoot 'Verification/screen-pixels.json'
if($Prefix -and (Test-Path -LiteralPath $cache)){$old=Get-Content -Raw -LiteralPath $cache|ConvertFrom-Json;foreach($prop in $old.PSObject.Properties){$data[$prop.Name]=$prop.Value}}
foreach($f in Get-ChildItem $dir -Recurse -Filter '*.png'){
 if($Prefix -and !$f.FullName.Substring($dir.Length+1).StartsWith($Prefix)){continue}
 if($f.Name -notmatch 'frame-|diagnostic-|sample-|before-play|after-play' -and $f.Directory.Name -notlike '*-live'){continue}
 $b=[Drawing.Bitmap]::FromFile($f.FullName);$cropped=$b.Width -eq 1910 -and $b.Height -eq 764
 if(!$cropped -and ($b.Width -ne 1920 -or $b.Height -ne 1040)){$b.Dispose();continue}
 $p=New-Object Text.StringBuilder
 foreach($y in 0..15){foreach($x in 0..39){$sx=[int][Math]::Floor(1910*($x+.5)/40);$sy=[int][Math]::Floor(764*($y+.5)/16);if(!$cropped){$sx+=5;$sy+=150};$c=$b.GetPixel($sx,$sy);[void]$p.Append(('{0:X2}{1:X2}{2:X2}' -f $c.R,$c.G,$c.B))}}
 $data[$f.FullName.Substring($dir.Length+1)]=$p.ToString();$b.Dispose()
}
$data|ConvertTo-Json|Set-Content -Encoding UTF8 (Join-Path $taskRoot 'Verification/screen-pixels.json')

