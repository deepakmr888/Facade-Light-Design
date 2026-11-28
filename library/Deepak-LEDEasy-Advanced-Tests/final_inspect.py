import native_ui as n,time
from ui_extra import open_stopped
from verify import seek
files=[('TEST-01-Automatic-Mixed-Show.yme','test01-final'),('TEST-02A-Text-With-Ocean-Background.yme','ocean'),('TEST-02B-Text-With-Sparkle-Background.yme','sparkle'),('TEST-02C-Text-With-Gradient-Background.yme','gradient'),('TEST-02D-Scrolling-Text-With-Ocean-Background.yme','scroll-background'),('TEST-03-Premium-Combined-Show.yme','premium')]
for filename,prefix in files:
 open_stopped(n.ROOT/filename);n.click(213,14);n.u.ShowWindow(n.MAIN,6);time.sleep(.25);n.u.ShowWindow(n.MAIN,3);n.focus(n.MAIN);time.sleep(.4);n.click(281,14);n.click(213,14);time.sleep(.4);n.screenshot(prefix+'-sculpt-final')
 print('Sculpt recaptured',filename,flush=True)
n.click(281,14);n.click(111,100);seek(50)
n.click(1819,17);n.screenshot('version-current');print('Version dialogs',[(h,n.title(h)) for h in n.wins()],flush=True)
