import native_ui as n,time,subprocess,sys
from ctypes import wintypes as w
name=sys.argv[1];seconds=sys.argv[2]
from ui_extra import stop
stop()
n.seek(1);ctrl=None
for ch in n.wins(n.MAIN):
 r=w.RECT();n.u.GetWindowRect(ch,n.c.byref(r))
 if r.left<=1360<r.right and r.top<=1013<r.bottom and 'edit' in n.title(ch).lower():pass
 cl=n.c.create_unicode_buffer(80);n.u.GetClassNameW(ch,cl,80)
 if 'edit' in cl.value.lower() and r.left<=1360<r.right and r.top<=1013<r.bottom:ctrl=ch
assert ctrl
n.click(1212,1017)
subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(n.ROOT/'record.ps1'),'-Name',name,'-Seconds',seconds,'-IndexHandle',str(ctrl)],check=True)
n.click(1212,1017);n.log('uninterrupted-play',seconds=seconds,name=name)

