"""Activate the advanced native editor after a verified .yme shell-open launch."""
import ctypes as c,time,json,sys
from ctypes import wintypes as w
from pathlib import Path
R=Path(__file__).resolve().parents[1];pid=int(sys.argv[1]);u=c.windll.user32
u.SendMessageW.argtypes=[w.HWND,w.UINT,w.WPARAM,w.LPARAM];u.SendMessageW.restype=w.LPARAM
CB=c.WINFUNCTYPE(w.BOOL,w.HWND,w.LPARAM)
def text(h):
 b=c.create_unicode_buffer(300);u.GetWindowTextW(h,b,300);return b.value
def cls(h):
 b=c.create_unicode_buffer(100);u.GetClassNameW(h,b,100);return b.value
def children(h=None):
 out=[]
 @CB
 def each(q,_):
  p=w.DWORD();u.GetWindowThreadProcessId(q,c.byref(p))
  if p.value==pid:out.append(q)
  return True
 (u.EnumChildWindows(h,each,0)if h else u.EnumWindows(each,0));return out
deadline=time.monotonic()+20
while time.monotonic()<deadline:
 for h in children():
  if cls(h)=='#32770'and u.IsWindowVisible(h):
   ch=children(h)
   if any('no flash Player'in text(q)for q in ch):
    for q in ch:
     if cls(q)=='Button'and text(q)=='OK':u.SendMessageW(q,0xF5,0,0)
 wins=children();main=next((h for h in wins if cls(h)=='TMainHighFrm'),None);basic=next((h for h in wins if cls(h)=='TMainFrm'),None)
 if main and basic:break
 time.sleep(.2)
assert main and basic
if not u.IsWindowVisible(main):
 u.ShowWindow(basic,3);u.SetForegroundWindow(basic);time.sleep(.2)
 button=next(h for h in children(basic)if text(h)=='basic edition')
 r=w.RECT();u.GetWindowRect(button,c.byref(r));u.SetCursorPos((r.left+r.right)//2,(r.top+r.bottom)//2);u.mouse_event(2,0,0,0,0);u.mouse_event(4,0,0,0,0);time.sleep(.5)
assert u.IsWindowVisible(main)
(R/'active-session.json').write_text(json.dumps({'pid':pid,'main':main,'basic':basic}))
print({'pid':pid,'main':main,'basic':basic})
