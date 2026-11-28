import native_ui as n,time,subprocess
from ui_extra import open_stopped
n.click(1115,476,n.find('about'))
for filename,prefix in [('TEST-02C-Text-With-Gradient-Background.yme','gradient'),('TEST-03-Premium-Combined-Show.yme','premium')]:
 open_stopped(n.ROOT/filename);n.click(213,14);n.u.ShowWindow(n.MAIN,9);time.sleep(.2);n.u.ShowWindow(n.MAIN,3);n.focus(n.MAIN);n.click(281,14);n.click(213,14)
 subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(n.ROOT/'capture_sculpt.ps1'),'-Name',prefix+'-sculpt-final'],check=True)
n.click(281,14);n.click(111,100)
from verify import seek
seek(50);n.screenshot('premium-final-review')
