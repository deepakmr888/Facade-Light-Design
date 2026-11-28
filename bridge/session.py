import ctypes as c
from ctypes import wintypes as w
import json, os, subprocess, time
from pathlib import Path
import native_ui as n

def progress(stage):print(json.dumps({'event':'progress','message':stage}),flush=True)

def attach():
 n.u.SetProcessDPIAware();found=[]
 def each(h,_):
  if n.u.IsWindowVisible(h):
   b=c.create_unicode_buffer(256);n.u.GetWindowTextW(h,b,256)
   if b.value.strip()=='advanced edition':found.append(h)
  return True
 n.u.EnumWindows(n.CB(each),0)
 if not found:
  progress('Opening LEDEasy…')
  exe=Path(os.environ.get('LEDEASY_EXE', r'C:\Program Files (x86)\LEDEasy\LEDEasy.exe')).resolve()
  if not exe.exists():raise RuntimeError('LEDEasy is not installed at the configured path.')
  try:proc=subprocess.Popen([str(exe)], cwd=exe.parent)
  except OSError as e:raise RuntimeError('Open LEDEasy first, using the same administrator level as this app.') from e
  n.PID=proc.pid;deadline=time.monotonic()+15
  while time.monotonic()<deadline:
   for h in n.wins():
    children=n.wins(h)
    if any('no flash player' in n.title(ch).lower() for ch in children):n.focus(h);n.key(13)
   found.clear();n.u.EnumWindows(n.CB(each),0)
   if found:break
   time.sleep(.25)
  # Only a freshly launched, blank startup dialog may be cancelled automatically.
  if len(found)==1:
   time.sleep(.6)
   for h in n.wins():
    if h==found[0]:continue
    children=n.wins(h);captions=[n.title(ch).strip().lower() for ch in children]
    if 'confirm' not in captions:continue
    for ch in children:
     if n.title(ch).strip().lower() in ('cancel','cancel(&c)'):
      r=w.RECT();n.u.GetWindowRect(ch,c.byref(r));n.click((r.left+r.right)//2,(r.top+r.bottom)//2,h);break
 if len(found)!=1:raise RuntimeError('Open LEDEasy and finish its startup dialogs, then generate again. Exactly one LEDEasy window is needed.')
 n.MAIN=found[0];n.PID=n.pid(n.MAIN)
 # Check actual executable identity before sending any input.
 k=c.windll.kernel32;k.OpenProcess.restype=w.HANDLE
 handle=k.OpenProcess(0x1000,False,n.PID)
 if not handle:raise RuntimeError('Cannot access LEDEasy. Run both applications with the same administrator level.')
 try:
  buf=c.create_unicode_buffer(2048);size=w.DWORD(2048)
  k.QueryFullProcessImageNameW.argtypes=[w.HANDLE,w.DWORD,w.LPWSTR,c.POINTER(w.DWORD)]
  if not k.QueryFullProcessImageNameW(handle,0,buf,c.byref(size)) or Path(buf.value).name.lower()!='ledeasy.exe':raise RuntimeError('The selected window is not LEDEasy.')
 finally:
  k.CloseHandle.argtypes=[w.HANDLE];k.CloseHandle(handle)
 extra=[n.title(h) for h in n.wins() if h!=n.MAIN and n.title(h).strip()]
 if extra:raise RuntimeError('Close the open LEDEasy dialog/editor first: '+', '.join(extra))
 if not n.u.IsWindowEnabled(n.MAIN):raise RuntimeError('Finish the open LEDEasy dialog before generating.')
 if (n.u.GetSystemMetrics(0),n.u.GetSystemMetrics(1))!=(1920,1080):raise RuntimeError('This version needs a 1920×1080 desktop at 100% display scale.')
 # Fix the authoring viewport independently of taskbar height.
 n.u.ShowWindow(n.MAIN,9);n.u.MoveWindow(n.MAIN,0,0,1920,1040,True);time.sleep(.2)
 rect=w.RECT();n.u.GetWindowRect(n.MAIN,c.byref(rect))
 if tuple([rect.left,rect.top,rect.right,rect.bottom]) not in [(0,0,1920,1040),(-8,-8,1928,1048)]:raise RuntimeError('This authoring bridge currently needs a 1920×1080 desktop at 100% scale, with LEDEasy maximized.')
 if hasattr(n.u,'GetDpiForWindow') and n.u.GetDpiForWindow(n.MAIN)!=96:raise RuntimeError('Set the display scale to 100% for this version of the LEDEasy bridge.')
 n.focus(n.MAIN)

def close_design_panel():
 for h in n.wins():
  if n.title(h)=='HYFrm':n.click(1826,786,h)

def stopped_open(path):
 n.open_project(path);close_design_panel()
 from ui_extra import stop
 stop()
