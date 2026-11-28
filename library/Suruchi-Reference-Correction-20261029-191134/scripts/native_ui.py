"""Session-specific LEDEasy UI automation. No native-file parsing or rendering."""
import ctypes as c,time,json,math
from ctypes import wintypes as w
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];PID=13852;MAIN=2624826
if (ROOT/'active-session.json').exists():
 _session=json.loads((ROOT/'active-session.json').read_text());PID=_session['pid'];MAIN=_session['main']
u=c.windll.user32;gdi=c.windll.gdi32
CB=c.WINFUNCTYPE(w.BOOL,w.HWND,w.LPARAM)
u.SendMessageW.argtypes=[w.HWND,w.UINT,w.WPARAM,w.LPARAM];u.SendMessageW.restype=w.LPARAM
u.GetForegroundWindow.restype=w.HWND
u.GetDC.argtypes=[w.HWND];u.GetDC.restype=w.HDC
u.ReleaseDC.argtypes=[w.HWND,w.HDC];u.ReleaseDC.restype=c.c_int
gdi.GetPixel.argtypes=[w.HDC,c.c_int,c.c_int];gdi.GetPixel.restype=w.DWORD
u.GetDlgItem.argtypes=[w.HWND,c.c_int];u.GetDlgItem.restype=w.HWND
class KI(c.Structure):_fields_=[('vk',w.WORD),('scan',w.WORD),('flags',w.DWORD),('time',w.DWORD),('extra',c.c_size_t)]
class MI(c.Structure):_fields_=[('dx',w.LONG),('dy',w.LONG),('data',w.DWORD),('flags',w.DWORD),('time',w.DWORD),('extra',c.c_size_t)]
class IU(c.Union):_fields_=[('ki',KI),('mi',MI)]
class INPUT(c.Structure):_fields_=[('type',w.DWORD),('u',IU)]
def type_text(text):
 for value in str(text).encode('utf-16-le')[::2]:
  # Task filenames/settings use ASCII; Unicode input ignores Caps Lock state.
  pair=(INPUT*2)(INPUT(1,IU(ki=KI(0,value,4,0,0))),INPUT(1,IU(ki=KI(0,value,6,0,0))))
  assert u.SendInput(2,pair,c.sizeof(INPUT))==2
  time.sleep(.002)
 time.sleep(.2)
def select_all_type(text):
 u.keybd_event(17,0,0,0);key(65);u.keybd_event(17,0,2,0);type_text(text)
def wait_text(h,text):
 deadline=time.monotonic()+2
 while time.monotonic()<deadline:
  if title(h)==str(text):return
  time.sleep(.08)
 raise AssertionError(('control text',str(text),title(h)))
def title(h):
 b=c.create_unicode_buffer(2000);u.SendMessageW(h,13,2000,c.addressof(b));return b.value
def pid(h):
 p=w.DWORD();u.GetWindowThreadProcessId(h,c.byref(p));return p.value
def wins(parent=None):
 a=[]
 def each(h,_):
  if pid(h)==PID and u.IsWindowVisible(h):a.append(h)
  return True
 (u.EnumChildWindows(parent,CB(each),0) if parent else u.EnumWindows(CB(each),0));return a
def find(name,timeout=20):
 end=time.monotonic()+timeout
 while time.monotonic()<end:
  a=[h for h in wins() if title(h).strip()==name.strip() and u.IsWindowEnabled(h)]
  if len(a)==1:return a[0]
  time.sleep(.05)
 raise RuntimeError(('Expected dialog',name,[(h,title(h)) for h in wins()]))
def focus(h):
 assert pid(h)==PID and u.IsWindowEnabled(h),(h,title(h),'not enabled')
 if u.GetForegroundWindow()==h:return
 fg=u.GetForegroundWindow();p=w.DWORD();ft=u.GetWindowThreadProcessId(fg,c.byref(p));ct=c.windll.kernel32.GetCurrentThreadId()
 u.AttachThreadInput(ct,ft,True);u.BringWindowToTop(h);u.SetForegroundWindow(h);u.AttachThreadInput(ct,ft,False)
 time.sleep(.1)
 for attempt in range(8):
  if pid(u.GetForegroundWindow())==PID:return
  u.BringWindowToTop(h);u.SetForegroundWindow(h);time.sleep(.15)
 assert pid(u.GetForegroundWindow())==PID
def click(x,y,h=MAIN):
 focus(h);u.SetCursorPos(int(x),int(y));time.sleep(.08);u.mouse_event(2,0,0,0,0);time.sleep(.06);u.mouse_event(4,0,0,0,0);time.sleep(.25);return
 assert pid(h)==PID and u.IsWindowEnabled(h),(h,title(h),'not enabled')
 candidates=[]
 for ch in [h]+wins(h):
  r=w.RECT();u.GetWindowRect(ch,c.byref(r))
  if r.left<=x<r.right and r.top<=y<r.bottom:candidates.append(((r.right-r.left)*(r.bottom-r.top),ch))
 assert candidates,('No native control at',x,y)
 target=min(candidates)[1];pt=w.POINT(int(x),int(y));u.ScreenToClient(target,c.byref(pt));lp=(pt.y<<16)|(pt.x&65535)
 cls=c.create_unicode_buffer(100);u.GetClassNameW(target,cls,100)
 if cls.value=='TCnButton':
  u.PostMessageW(u.GetParent(target),0x111,u.GetDlgCtrlID(target)&65535,target);time.sleep(.3);return
 if cls.value in ['Button','TButton','TCheckBox']:
  u.PostMessageW(target,0xF5,0,0);time.sleep(.3);return
 u.SendMessageW(target,0x200,0,lp);u.SendMessageW(target,0x201,1,lp);u.PostMessageW(target,0x202,0,lp);time.sleep(.3)

def command(identifier):
 owner=2559290  # Runtime GUI-thread menu owner, verified TPUtilWindow for this PID.
 u.PostMessageW(owner,0x1F,0,0);time.sleep(.1)
 u.PostMessageW(owner,0x111,identifier,0);time.sleep(.4)
def edit(h,x,y,value):
 choices=[]
 for ch in wins(h):
  cl=c.create_unicode_buffer(100);u.GetClassNameW(ch,cl,100);r=w.RECT();u.GetWindowRect(ch,c.byref(r))
  if 'edit' in cl.value.lower() and r.left<=x<r.right and r.top<=y<r.bottom:choices.append((r.right-r.left,ch))
 assert choices,('edit not found',title(h),x,y)
 target=max(choices)[1];click(x,y,h);buf=c.create_unicode_buffer(str(value));u.SendMessageW(target,12,0,c.addressof(buf));wait_text(target,value)
 return target
def key(vk):u.keybd_event(vk,0,0,0);time.sleep(.015);u.keybd_event(vk,0,2,0)
def file_dialog(name,path):
 h=find(name);ed=[]
 for ch in wins(h):
  cl=c.create_unicode_buffer(80);u.GetClassNameW(ch,cl,80);r=w.RECT();u.GetWindowRect(ch,c.byref(r))
  if cl.value=='Edit' and r.right-r.left>200 and r.top>300:ed.append((r.top,ch))
 assert ed,('filename edit',h)
 target=max(ed)[1];u.SendMessageW(target,0xB1,0,-1)
 for char in str(path):u.SendMessageW(target,0x102,ord(char),1)
 wait_text(target,path)
 buttons=[q for q in wins(h)if title(q).replace('&','').strip()in ['Open','Save']]
 assert buttons,('File dialog action button',[(q,title(q))for q in wins(h)])
 u.PostMessageW(buttons[0],0xF5,0,0)
 end=time.monotonic()+30
 while u.IsWindowVisible(h) and time.monotonic()<end:time.sleep(.2)
 time.sleep(.3)
def open_project(path):
 path=Path(path).resolve();assert path.exists()
 opened=[h for h in wins()if title(h)=='Open']
 if not opened:command(10)
 file_dialog('Open',path)
 wait_main();click(281,14);click(111,100);time.sleep(.1)
 log('open',path=str(path))

def wait_main(timeout=45):
 end=time.monotonic()+timeout;stable=0
 while time.monotonic()<end:
  stable=stable+1 if u.IsWindowEnabled(MAIN) else 0
  if stable>=5:return
  time.sleep(.2)
 raise RuntimeError('Application did not finish loading')
def save_as(name):
 dest=(ROOT/name).resolve();assert ROOT in dest.parents and dest.suffix=='.yme',dest
 if dest.exists():
  import shutil,hashlib
  bk=ROOT/'Verification'/'baseline'/(dest.stem+'.before-'+str(time.time_ns())+'.yme');shutil.copy2(dest,bk)
  assert hashlib.sha256(dest.read_bytes()).digest()==hashlib.sha256(bk.read_bytes()).digest()
 command(12);file_dialog('Save As',dest)
 end=time.monotonic()+45;previous=-1;stable=0
 while time.monotonic()<end:
  size=dest.stat().st_size if dest.exists()else 0
  stable=stable+1 if size>0 and size==previous else 0;previous=size
  if stable>=3:break
  time.sleep(.3)
 assert dest.exists() and dest.stat().st_size>0;log('save',path=str(dest))
def area(x0=0,y0=0,x1=95,y1=15):
 focus(MAIN);u.SetCursorPos(20,900);time.sleep(.05)
 dc=u.GetDC(0);p=gdi.GetPixel(dc,460,120);u.ReleaseDC(0,dc)
 r=p&255;g=(p>>8)&255;b=(p>>16)&255
 if not (g>r+15 and b>r+15):click(485,75)
 def pos(x,y):return int(5+1910*(x+.5)/96),int(373+318*(y+.5)/16)
 ax,ay=pos(x0,y0);bx,by=pos(x1+1,y1+1);bx=min(1918,bx);by=min(800,by)
 u.SetCursorPos(ax,ay);time.sleep(.12);u.mouse_event(2,0,0,0,0);time.sleep(.12);u.SetCursorPos(bx,by);time.sleep(.18);u.mouse_event(4,0,0,0,0);time.sleep(.2)
 log('subarea',cells=[x0,y0,x1,y1])
def clear_area():
 focus(MAIN);u.SetCursorPos(20,900);time.sleep(.05);dc=u.GetDC(0);p=gdi.GetPixel(dc,460,120);u.ReleaseDC(0,dc)
 r=p&255;g=(p>>8)&255;b=(p>>16)&255
 if g>r+15 and b>r+15:click(485,75)
def checked(h,x,y,value):
 for ch in wins(h):
  cl=c.create_unicode_buffer(80);u.GetClassNameW(ch,cl,80);r=w.RECT();u.GetWindowRect(ch,c.byref(r))
  if cl.value=='TCheckBox' and r.left<=x<r.right and r.top<=y<r.bottom:
   if bool(u.SendMessageW(ch,0xF0,0,0))!=value:click(x,y,h)
   assert bool(u.SendMessageW(ch,0xF0,0,0))==value
   return
 raise RuntimeError('checkbox not found')
def delete_frames(start,end=None):
 click(757,75);h=find('frame delete');checked(h,759,595,False)
 click(1003,460,h)
 if end is None:click(1003,516,h)
 else:edit(h,893,516,end)
 edit(h,893,461,start);click(1119,450,h)
def replace(start,end,rgb):
 """Native Color Process: replace red in a 1-based inclusive frame range."""
 click(121,17);click(76,320);h=find('Color Process');click(862,428,h)
 edit(h,1101,499,1);edit(h,1101,551,end);edit(h,1101,499,start)
 click(1030,498,h);ch=find('Color')
 for y,value in zip((487,510,533),rgb):edit(ch,1150,y,value);key(9)
 click(775,557,ch);click(968,603,h);time.sleep(.04)
 log('replace-red',frame_range=[start,end],target_rgb=list(rgb))
def seek(n):
 focus(MAIN);target=edit(MAIN,1360,1013,n);u.SendMessageW(target,0x102,13,0);time.sleep(.15)
 log('seek',requested=n,displayed=title(target))
def log(action,**kw):
 with (ROOT/'Verification'/'native-actions.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps({'utc':time.time(),'action':action,**kw})+'\n')
def screenshot(name):
 import subprocess
 subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(Path(__file__).parent/'capture.ps1'),'-Name',name],check=True,creationflags=0x08000000)
def pixels():
 dc=u.GetDC(0);a=[]
 try:
  for y in range(16):
   for x in range(96):
    p=gdi.GetPixel(dc,int(5+1910*(x+.5)/96),int(373+318*(y+.5)/16));a.append([p&255,(p>>8)&255,(p>>16)&255])
 finally:u.ReleaseDC(0,dc)
 return a

