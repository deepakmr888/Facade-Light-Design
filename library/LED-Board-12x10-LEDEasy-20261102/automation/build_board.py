from pathlib import Path
import time,json,hashlib
import native_ui as n
from workbench import normal,seek
from ui_extra import open_stopped,stop,index_control
R=n.ROOT
def snapshot_pixels():
 dc=n.u.GetDC(0);out=[]
 try:
  for y in range(10):
   for x in range(12):
    p=n.gdi.GetPixel(dc,int(481+(x+.5)*957/12),int(133+(y+.5)*797/10));out.append([p&255,(p>>8)&255,(p>>16)&255])
 finally:n.u.ReleaseDC(0,dc)
 return out
def begin():
 open_stopped(R/'Board-12x10-Base.yme')
 for h in n.wins():
  if n.title(h)=='HYFrm':n.click(1826,786,h)
 n.clear_area()
def finish(filename,label):
 n.clear_area();n.edit(n.MAIN,1300,1017,10);n.key(9);n.save_as('programs/'+filename+'.yme')
 # Unload target and reopen it from disk, rather than relying on unsaved state.
 open_stopped(R/'Board-12x10-Base.yme')
 for h in n.wins():
  if n.title(h)=='HYFrm':n.click(1826,786,h)
 open_stopped(R/'programs'/ (filename+'.yme'))
 samples=[]
 for f in (3,10,20,35):
  seek(f);samples.append({'requested':f,'displayed':n.title(index_control()),'pixels':snapshot_pixels()})
 n.screenshot(filename+'-design')
 seek(1);n.click(1212,1017);rec=[];start=time.monotonic()
 while time.monotonic()-start<17:
  rec.append({'elapsed':round(time.monotonic()-start,3),'index':n.title(index_control())});time.sleep(.15)
 stop()
 n.click(213,14);n.click(110,102);n.screenshot(filename+'-sculpt');n.click(281,14);n.click(111,100)
 n.click(362,14);n.click(110,102);n.screenshot(filename+'-output');n.click(281,14)
 record={'file':'programs/'+filename+'.yme','label':label,'samples':samples,'play_counter':rec,'sha256':hashlib.sha256((R/'programs'/(filename+'.yme')).read_bytes()).hexdigest()}
 (R/'evidence'/(filename+'-validation.json')).write_text(json.dumps(record,indent=2))
 print('SAVED REOPENED PLAYED',filename,flush=True)
def build():
 plans=[
 ('01-White-Columns-Right','White columns moving right',['W']+['K']*11,'right','moving'),
 ('02-Cyan-Columns-Left','Cyan columns moving left',['C']+['K']*11,'left','moving'),
 ('03-Blue-Waterfall-Down','Blue/cyan falling rows',[('C',3),('B',6)]+['K']*8,'down','moving'),
 ('04-Gold-Rows-Up','Gold rows moving up',['Y']+['K']*9,'up','moving'),
 ('05-Diagonal-Rainbow','Diagonal rainbow',{'spectrum_start':0},'rd','moving'),
 ('06-Cyan-Comet','Cyan comet and fading tail',['W',('C',3),('C',6),('C',9)]+['K']*8,'right','moving'),
 ('07-Symmetric-Waves','Symmetric colour waves',[('C',2),('B',6),'K','K'],'right','Symmetry'),
 ('08-Gentle-Breathing','Gentle white breathing',{'gradient':[('W',12),('W',5),('W',12)],'gradient_steps':32},'right','gradual')]
 for filename,label,palette,direction,action in plans:
  begin();normal(palette,120,direction,action=action);n.delete_frames(1,24);finish(filename,label)
if __name__=='__main__':build()
