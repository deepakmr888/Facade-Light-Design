"""Generate a native design through the installed LEDEasy UI. No hardware output."""
from pathlib import Path
import sys,json,time,subprocess,hashlib,ctypes as c,traceback,os
sys.path.insert(0,str(Path(__file__).resolve().parent/'bridge'))
import native_ui as n
from model import ROOT,LIBRARY,normalise
from renderer import Animation,write_avi
from controller_export import write_program,write_preview
from ctypes import wintypes as w

def progress(stage):print(json.dumps({'event':'progress','message':stage}),flush=True)
def capture(name):
 subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(ROOT/'bridge/capture.ps1'),'-Destination',str(n.ROOT/'evidence'/f'{name}.png')],check=True,creationflags=0x08000000,timeout=20)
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
  exe=Path('C:/Program Files (x86)/LEDEasy/LEDEasy.exe')
  if not exe.exists():raise RuntimeError('LEDEasy is not installed at the configured path.')
  try:proc=subprocess.Popen([str(exe)])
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
def control_at(h,x,y,kind):
 found=[]
 for ch in n.wins(h):
  cl=c.create_unicode_buffer(100);n.u.GetClassNameW(ch,cl,100);r=w.RECT();n.u.GetWindowRect(ch,c.byref(r))
  if kind in cl.value.lower() and r.left<=x<r.right and r.top<=y<r.bottom:found.append((r.right-r.left,ch))
 if not found:raise RuntimeError('LEDEasy text controls differ from the tested version.')
 return max(found)[1]
def select_combo(h,x,y,value):
 ch=control_at(h,x,y,'combo');buf=c.create_unicode_buffer(value)
 index=c.c_int32(n.u.SendMessageW(ch,0x158,-1,c.addressof(buf))).value
 if index<0:raise RuntimeError('The text setting is unavailable: '+value)
 n.u.SendMessageW(ch,0x14E,index,0);n.u.SendMessageW(h,0x111,(1<<16)|n.u.GetDlgCtrlID(ch),ch)
 if n.title(ch).lower()!=value:raise RuntimeError('LEDEasy did not accept '+value)
def set_slider(h,x,y,value):
 ch=control_at(h,x,y,'trackbar');lo=c.c_int32(n.u.SendMessageW(ch,0x401,0,0)).value;hi=c.c_int32(n.u.SendMessageW(ch,0x402,0,0)).value
 if not lo<=value<=hi:raise RuntimeError('Unexpected LEDEasy slider range.')
 n.u.SendMessageW(ch,0x405,1,value);n.u.SendMessageW(h,0x114,0,ch)
 if n.u.SendMessageW(ch,0x400,0,0)!=value:raise RuntimeError('LEDEasy text slider did not update.')
def stopped_open(path):
 n.open_project(path);close_design_panel()
 from ui_extra import stop
 stop()
def pixels():
 dc=n.u.GetDC(0);a=[]
 try:
  for y in range(10):
   for x in range(12):
    v=n.gdi.GetPixel(dc,int(481+(x+.5)*957/12),int(133+(y+.5)*797/10));a.append((v&255,(v>>8)&255,(v>>16)&255))
 finally:n.u.ReleaseDC(0,dc)
 return a
def seek(frame):
 from ui_extra import stop,index_control
 stop();n.seek(frame);time.sleep(.1)
 if n.title(index_control())!=str(frame):raise RuntimeError('LEDEasy rejected a preview frame; generation needs review.')
def author(request,job):
 data=normalise(request);job=Path(job).resolve()
 if ROOT/'outputs' not in job.parents:raise ValueError('Output directory must be inside this app.')
 animation=Animation(data)
 job.mkdir(exist_ok=False)
 for name in ['evidence','baseline']:(job/name).mkdir()
 n.ROOT=job
 (job/'request.json').write_text(json.dumps(data,indent=2))
 progress('Preparing matching controller and design frames...')
 controller=write_program(job/'01_1.led',animation)
 write_preview(job/'Preview.html',animation)
 write_avi(job/'Animation.avi',animation)
 guide='''# Your LED board program

01_1.led is the verified offline controller export. Back up the current first file outside the card. Power off the controller before removing/reinserting its card; replace only01_1.led. Keep1903andP-01and the existing wiring. Other programs are unchanged. No formatting or firmware change is needed. The existing dark interval may remain.

Preview.html opens on a computer without LEDEasy. Animation.avi contains the same100logical RGB frames plus one repeated import guard. Animation.yme, when generated successfully, is the native LEDEasy design (editable pixel frames; change message through this app). Do not rename YME/AVI into LED. Session-Before-Generation.yme preserves the earlier LEDEasy session when the design option was used.

Use the controller SPEED buttons to set physical speed. The app5–30FPS slider controls preview/AVI/LEDEasy only. All8outputs mirror the same120-node board using the physically successful container. This is the derived tested encoder, not the incompatible native LEDMagic exporter. ASCENTECH compact scrolling was physically confirmed; new glyphs/colours/patterns have software checks, not a guarantee of readability. The program holds a complete cycle in100frames; longer requests are rejected, never truncated.
'''
 guide+=f"\nText colour correction: {data['text_colour_correction']}. This option changes only letter pixels in01_1.led; background data, preview and LEDEasy colours remain as selected. Hardware colour confirmation is pending.\n"
 (job/'HOW-TO-USE.md').write_text(guide,encoding='utf-8')
 result={'version':3,'status':'controller_ready','project':None,'request':data,'frames':100,
         'controller':controller,'controller_export':str(job/'01_1.led'),
         'preview':str(job/'Preview.html'),'source_positions':animation.source_count,
         'mapping':'12x10 top-right row-serpentine,120RGB nodes; all8outputs mirrored',
         'design_status':'not_requested' if data['export_mode']=='Controller program only' else 'pending'}
 (job/'result.json').write_text(json.dumps(result,indent=2))
 if data['export_mode']=='Controller program only':
  progress('Ready:01_1.led and preview saved. No LEDEasy session was opened.')
  print(json.dumps({'event':'done','project':None,'folder':str(job),'message':'Ready:01_1.led and preview saved.'}),flush=True)
  return result
 progress('Checking LEDEasy...');attach()
 progress('Preserving the current LEDEasy session...');n.save_as('Session-Before-Generation.yme')
 stopped_open(ROOT/'assets/Board-12x10-Base.yme');n.clear_area()
 progress('Loading the complete text and background animation...')
 n.click(211,75);n.file_dialog('Open',job/'Animation.avi')
 deadline=time.monotonic()+8;dialog=None
 while time.monotonic()<deadline:
  for h in n.wins():
   cl=c.create_unicode_buffer(100);n.u.GetClassNameW(h,cl,100)
   if cl.value=='TMovieFrm' or n.title(h) in ('Import Video','\u89c6\u9891\u5bfc\u5165'):dialog=h;break
  if dialog:break
  time.sleep(.1)
 if not dialog:raise RuntimeError('LEDEasy did not open the supported video import dialog.')
 # Use full-frame stretch and nearest-pixel sampling, with exact matrix dimensions.
 n.click(940,655,dialog);n.click(1104,632,dialog)
 n.checked(dialog,800,541,False)
 n.edit(dialog,1175,482,12);n.edit(dialog,1175,522,10)
 n.edit(dialog,1030,435,1);n.edit(dialog,1195,436,animation.count+1)
 capture('import-settings');n.click(1213,574,dialog)
 deadline=time.monotonic()+max(30,animation.count/10)
 while n.u.IsWindowVisible(dialog):
  if time.monotonic()>deadline:raise RuntimeError('LEDEasy import has not finished; output is not marked ready.')
  time.sleep(.15)
 from ui_extra import stop
 stop();n.edit(n.MAIN,1300,1017,data['speed']);n.key(9);n.save_as('Animation.yme')
 stopped_open(ROOT/'assets/Board-12x10-Base.yme');stopped_open(job/'Animation.yme')
 progress('Checking the saved pattern against the live preview...');samples=[]
 # The installed seek control rejects its final displayed frame positions.
 # Sample accepted positions and observe restart separately in validation.
 for frame in sorted({1,7,min(17,animation.count-4),max(1,animation.count-4)}):
  seek(frame);actual=pixels();expected=animation.frame(frame-1)
  differences=[i for i,(a,b) in enumerate(zip(actual,expected)) if tuple(a)!=tuple(b)]
  samples.append({'frame':frame,'pixels':actual,'different_pixels':differences})
  if differences:raise RuntimeError('Saved LEDEasy pixels do not match the selected preview; result needs review.')
 capture('animation-reopened');seek(1);n.click(1212,1017)
 output=job/'Animation.yme'
 result.update(status='ready',project=str(output),design_status='ready',native_frame_samples=samples,
               sha256=hashlib.sha256(output.read_bytes()).hexdigest(),preview_matches_saved_samples=True,
               recovery=str(job/'Session-Before-Generation.yme'),
               authoring='Same100RGBframes as controller export imported by supported AVI; saved/reopened nativeYME')
 (job/'result.json').write_text(json.dumps(result,indent=2));progress('Ready. Your selected pattern and background are playing in LEDEasy.')
 print(json.dumps({'event':'done','project':str(output),'folder':str(job),'message':'Ready:01_1.led and matching Animation.yme saved.'}),flush=True)
 return result

if __name__=='__main__':
 job_existed=len(sys.argv)>2 and Path(sys.argv[2]).exists()
 try:
  request=json.loads(Path(sys.argv[1]).read_text());author(request,Path(sys.argv[2]))
 except Exception as e:
  message=str(e)
  if isinstance(e,AssertionError):message='The app could not update a LEDEasy control. Your saved files are intact. Please retry generation; diagnostic details were recorded.'
  partial=None
  if len(sys.argv)>2:
   p=Path(sys.argv[2])
   if not job_existed and (p/'result.json').exists() and ROOT/'outputs' in p.resolve().parents:
    partial=json.loads((p/'result.json').read_text())
    if partial.get('status')=='controller_ready':
     partial.update(design_status='failed',design_error=message)
     (p/'result.json').write_text(json.dumps(partial,indent=2))
     message='01_1.led is ready in the output folder, but the LEDEasy design failed: '+message
  print(json.dumps({'event':'error','message':message,'folder':str(p) if partial else None}),flush=True)
  if len(sys.argv)>2:
   p=Path(sys.argv[2])
   if not job_existed and p.exists() and ROOT/'outputs' in p.resolve().parents:(p/'attempt-error.txt').write_text(traceback.format_exc())
  sys.exit(1)
