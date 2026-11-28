Add-Type -AssemblyName System.Drawing
$taskRoot=Split-Path (Split-Path $PSScriptRoot);$dir=Join-Path $taskRoot 'Verification/evidence';$data=@{}
foreach($f in Get-ChildItem $dir -Recurse -Filter '*.png'){
 if($f.Name -notmatch 'frame-|diagnostic-|sample-|before-play|after-play' -and $f.Directory.Name -notlike '*-live'){continue}
 $b=[Drawing.Bitmap]::FromFile($f.FullName);$cropped=$b.Width -eq 1910 -and $b.Height -eq 191
 if(!$cropped -and ($b.Width -ne 1920 -or $b.Height -ne 1040)){$b.Dispose();continue}
 $p=New-Object Text.StringBuilder
 foreach($y in 0..3){foreach($x in 0..39){$sx=[int][Math]::Floor(1910*($x+.5)/40);$sy=[int][Math]::Floor(191*($y+.5)/4);if(!$cropped){$sx+=5;$sy+=436};$c=$b.GetPixel($sx,$sy);[void]$p.Append(('{0:X2}{1:X2}{2:X2}' -f $c.R,$c.G,$c.B))}}
 $data[$f.FullName.Substring($dir.Length+1)]=$p.ToString();$b.Dispose()
}
$data|ConvertTo-Json|Set-Content -Encoding UTF8 (Join-Path $taskRoot 'Verification/screen-pixels.json')
