from pathlib import Path
import sys,json,time,subprocess,shutil,hashlib,struct,traceback
BASE=Path(__file__).resolve().parents[1];APP=BASE.parent/'LED-Daily-Text-App'
sys.path.insert(0,str(APP))
from app import App,tk
from renderer import chunk,listing
import worker

def pack_video(folder,dest):
 files=sorted(folder.glob('*.jpg'));n=len(files);width,height=1280,720;size=max(p.stat().st_size for p in files)
 avih=struct.pack('<14I',200000,size*5,0,0x10,n,0,1,size,width,height,0,0,0,0)
 strh=struct.pack('<4s4sIHH8I4h',b'vids',b'MJPG',0,0,0,0,1,5,0,n,size,0xffffffff,0,0,0,width,height)
 strf=struct.pack('<IiiHH4sIiiII',40,width,height,1,24,b'MJPG',size,0,0,0,0)
 hdrl=listing(b'hdrl',chunk(b'avih',avih)+listing(b'strl',chunk(b'strh',strh)+chunk(b'strf',strf)))
 with dest.open('wb') as f:
  f.write(b'RIFF\0\0\0\0AVI '+hdrl);movi=f.tell();f.write(b'LIST\0\0\0\0movi');indexes=[]
  for p in files:
   raw=p.read_bytes();offset=f.tell()-movi-8;f.write(chunk(b'00dc',raw));indexes.append(struct.pack('<4sIII',b'00dc',0x10,offset,len(raw)))
  end=f.tell();f.seek(movi+4);f.write(struct.pack('<I',end-movi-8));f.seek(end);f.write(chunk(b'idx1',b''.join(indexes)));end=f.tell();f.seek(4);f.write(struct.pack('<I',end-8))
 return {'frames':n,'fps':5,'seconds':n/5,'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}

configs=[('01-Ocean-Scroll','Scroll left','#00e6ff','#153d66',12),('02-Aurora-Wave','Wave glide','#ffd54f','#154d39',14),('03-Tile-Typewriter','Typewriter','#ff78ce','#48205f',12)]
manifest={str(p.relative_to(BASE.parent)):hashlib.sha256(p.read_bytes()).hexdigest() for p in BASE.parent.rglob('*.yme')}
(BASE/'baseline/native-hashes.json').write_text(json.dumps(manifest,indent=2))
root=tk.Tk();app=App(root);root.update();reports=[]
def pump(seconds):
 end=time.monotonic()+seconds
 while time.monotonic()<end:root.update();time.sleep(.02)
try:
 for name,pattern,ink,tint,speed in configs:
  frames=BASE/(name+'-recording-'+time.strftime('%H%M%S'));frames.mkdir()
  app.text.set('Ascentech Lightning solution');app.pattern.set(pattern);app.colour.set(ink);app.background_colour.set(tint);app.background.set('Animated with pattern');app.speed.set(speed)
  app.text_colour_button.configure(bg=ink);app.background_colour_button.configure(bg=tint)
  root.deiconify();root.lift();root.update()
  recorder=subprocess.Popen(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(BASE/'scripts/record.ps1'),'-Folder',str(frames)],creationflags=0x08000000)
  pump(7);generation_started=time.time();app.generate_button.invoke();pump(1)
  start=time.monotonic()
  while app.busy:
   if time.monotonic()-start>180:raise RuntimeError('Generation timed out')
   pump(.2)
  assert (app.last_folder/'result.json').stat().st_mtime>generation_started,'Generation did not produce a new result'
  result=json.loads((app.last_folder/'result.json').read_text())
  assert result['request']['text']=='ASCENTECH LIGHTNING SOLUTION' and result['request']['pattern']==pattern
  pump(4);root.withdraw();root.update();worker.attach();worker.seek(1);worker.n.click(1212,1017)
  pump(result['frames']/speed+5)
  (frames/'stop').touch();recorder.wait(timeout=15)
  shutil.copy2(app.last_folder/'Animation.yme',BASE/(name+'.yme'))
  shutil.copy2(app.last_folder/'request.json',BASE/(name+'-settings.json'))
  video=pack_video(frames,BASE/(name+'-Demo.avi'))
  reports.append({'name':name,'source_folder':str(app.last_folder),'native_validation':result,'screen_recording':video})
  (BASE/'validation.json').write_text(json.dumps(reports,indent=2));print(name+' COMPLETE',flush=True)
 unchanged=all((BASE.parent/k).exists() and hashlib.sha256((BASE.parent/k).read_bytes()).hexdigest()==v for k,v in manifest.items())
 assert unchanged
 (BASE/'baseline/preservation.json').write_text(json.dumps({'prior_native_files':len(manifest),'all_unchanged':unchanged}))
except Exception:
 (BASE/'error.txt').write_text(traceback.format_exc());raise
finally:
 root.destroy()
