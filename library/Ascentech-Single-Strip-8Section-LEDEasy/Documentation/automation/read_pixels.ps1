Add-Type -AssemblyName System.Drawing
$taskRoot=Split-Path (Split-Path $PSScriptRoot);$dir=Join-Path $taskRoot 'Verification/evidence';$data=@{}
foreach($f in Get-ChildItem $dir -Recurse -Filter '*.png'){
 if($f.Name -notmatch 'frame-|before-play|after-play' -and $f.Directory.Name -notlike '*-live'){continue}
 $b=[Drawing.Bitmap]::FromFile($f.FullName);$cropped=$b.Width -eq 640 -and $b.Height -eq 80;$wideCrop=$b.Width -eq 1910 -and $b.Height -eq 764
 if(!$cropped -and !$wideCrop -and ($b.Width -ne 1920 -or $b.Height -ne 1040)){$b.Dispose();continue}
 $p=New-Object Text.StringBuilder
 foreach($x in 0..7){$sx=40+80*$x;$sy=40;if(!$cropped){$sx+=640;$sy+=492};if($wideCrop){$sx-=5;$sy-=150};$c=$b.GetPixel($sx,$sy);[void]$p.Append(('{0:X2}{1:X2}{2:X2}' -f $c.R,$c.G,$c.B))}
 $data[$f.FullName.Substring($dir.Length+1)]=$p.ToString();$b.Dispose()
}
$data|ConvertTo-Json|Set-Content -Encoding UTF8 (Join-Path $taskRoot 'Verification/screen-pixels.json')
