Add-Type -AssemblyName PresentationCore,WindowsBase
$base=Split-Path $PSScriptRoot -Parent
$results=@()
Get-ChildItem -LiteralPath $base -Filter '*-Demo.avi' | ForEach-Object {
 $player=New-Object Windows.Media.MediaPlayer
 $player.Open([Uri]$_.FullName)
 $clock=[Diagnostics.Stopwatch]::StartNew()
 while (!$player.NaturalDuration.HasTimeSpan -and $clock.Elapsed.TotalSeconds -lt 10) {
  $frame=New-Object Windows.Threading.DispatcherFrame
  $timer=New-Object Windows.Threading.DispatcherTimer
  $timer.Interval=[TimeSpan]::FromMilliseconds(100)
  $timer.Add_Tick({$frame.Continue=$false;$timer.Stop()})
  $timer.Start();[Windows.Threading.Dispatcher]::PushFrame($frame)
 }
 $seconds=0;if($player.NaturalDuration.HasTimeSpan){$seconds=$player.NaturalDuration.TimeSpan.TotalSeconds}
 $results+=@{file=$_.Name;width=$player.NaturalVideoWidth;height=$player.NaturalVideoHeight;duration_seconds=$seconds;opened=($seconds -gt 0)}
 $player.Close()
}
$results | ConvertTo-Json | Set-Content (Join-Path $base 'video-decoder-validation.json')
