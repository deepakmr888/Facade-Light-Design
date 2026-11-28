"""Native LEDEasy controls only; no native-file encoding or rendered imports."""
import time,json
from pathlib import Path
from ctypes import wintypes as w
import native_ui as n
from ui_extra import stop,open_stopped
from background import replace,picker
R=n.ROOT
GRID=(5,150,1910,764)

def area(x0,y0,x1,y1):
 n.clear_area();n.click(485,75);n.focus(n.MAIN)
 ax=int(5+1910*(x0+.5)/40)-4;ay=int(150+764*(y0+.5)/16)-4
 bx=int(5+1910*(x1+.5)/40)+4;by=int(150+764*(y1+.5)/16)+4
 n.u.SetCursorPos(ax,ay);time.sleep(.05);n.u.mouse_event(2,0,0,0,0);time.sleep(.05);n.u.SetCursorPos(bx,by);time.sleep(.08);n.u.mouse_event(4,0,0,0,0);time.sleep(.08)
 n.log('subarea-40x16',logical_zero_based=[x0,y0,x1,y1])

def control_at(parent,x,y,contains='edit'):
 found=[]
 for ch in n.wins(parent):
  cl=n.c.create_unicode_buffer(100);n.u.GetClassNameW(ch,cl,100);r=w.RECT();n.u.GetWindowRect(ch,n.c.byref(r))
  if contains in cl.value.lower() and r.left<=x<r.right and r.top<=y<r.bottom:found.append((r.right-r.left,ch))
 assert found,(parent,x,y,contains)
 return max(found)[1]

def fast_click(x,y):
 n.u.SetCursorPos(x,y);time.sleep(.012);n.u.mouse_event(2,0,0,0,0);time.sleep(.015);n.u.mouse_event(4,0,0,0,0);time.sleep(.02)

ROWS={'R':539,'Y':554,'G':569,'C':584,'B':599,'M':614,'W':629,'K':629}
DIRS={'right':(1844,601),'left':(1796,601),'down':(1820,625),'up':(1820,577),'rd':(1844,625),'lu':(1796,577),'ru':(1844,577),'ld':(1796,625)}

def normal(palette,frames,direction='right',hblock=1,vblock=1,step=1,close=True,action='moving'):
 n.click(348,75);h=n.find('HYFrm');n.click(1538,299,h);n.click(1690,508,h);n.focus(h)
 if palette=='rainbow' or isinstance(palette,dict):
  steps=palette.get('gradient_steps',8) if isinstance(palette,dict) else 8
  cb=control_at(h,1660,711,'combo');n.u.SendMessageW(cb,0x14E,[8,16,32,64,128,256].index(steps),0)
  n.u.SendMessageW(h,0x111,(1<<16)|n.u.GetDlgCtrlID(cb),cb)
  if palette=='rainbow':n.click(1575,422,h)
  elif 'gradient' in palette:
   stops=palette['gradient'];key,level=stops[0];fast_click(1528+13*level,ROWS[key]);n.u.keybd_event(17,0,0,0)
   try:
    for key,level in stops[1:]:fast_click(1528+13*level,ROWS[key])
   finally:n.u.keybd_event(17,0,2,0)
  else:
   hues=['R','Y','G','C','B','M'];start=palette['spectrum_start']
   fast_click(1528,ROWS[hues[start%6]])
   n.u.keybd_event(17,0,0,0)
   try:
    for j in range(1,7):fast_click(1528,ROWS[hues[(start+j)%6]])
   finally:n.u.keybd_event(17,0,2,0)
  time.sleep(.15);expected=1+steps*(len(palette['gradient'])-1) if isinstance(palette,dict) and 'gradient' in palette else 49
 else:
  for i,item in enumerate(palette):
   if isinstance(item,(list,tuple)) and len(item)==3 and all(isinstance(v,int) for v in item):
    picker(1665,670,tuple(item),h);n.click(1880,470,h);continue
   key,level=(item,0) if isinstance(item,str) else item
   if key=='K':x,y=1724,(629 if i%2 else 539)
   else:x,y=1528+13*level,ROWS[key]
   fast_click(x,y)
  expected=len(palette)
 count=int(n.title(control_at(h,1660,747)));assert count==expected,('native palette count',count,expected)
 actions=['moving','diffuse','rotation','moving2','gradual','Symmetry','Interleaving','Sound','V shape','Picture','Random']
 n.click(1879,550,h);n.click(1818,575+22*actions.index(action),h)
 if action=='Random':
  n.edit(h,1847,586,1);n.edit(h,1847,614,1);n.edit(h,1847,639,24);n.edit(h,1847,664,4);n.checked(h,1762,740,True);n.edit(h,1847,691,frames)
 else:
  n.edit(h,1847,658,step);n.edit(h,1847,686,vblock);n.edit(h,1847,714,hblock);n.click(*DIRS[direction],h);n.edit(h,1847,742,frames)
 n.log('native-normal',palette=palette,frames=frames,direction=direction,horizontal_block=hblock,vertical_block=vblock,step=step,native_action=action)
 n.click(1627,786,h)
 if close:n.click(1826,786,h);stop()

def blank(frames=100):
 open_stopped(R/'Base-Mapping/Ascentech-40x16-Base.yme');n.clear_area();normal(['K'],frames)

def seek(frame):stop();n.seek(frame);n.key(13);n.key(9);time.sleep(.15)

if __name__=='__main__':
 open_stopped(R/'Base-Mapping/Ascentech-40x4-Blank-100.yme');n.clear_area()
 for row,rgb in enumerate([(0,200,230),(50,180,70),(230,155,35),(160,70,210)]):
  area(0,row,39,row);replace(row*20+1,row*20+20,rgb,(0,0,0) if row==0 else None)
 n.clear_area();replace(81,100,(180,180,180),(0,0,0));n.save_as('Base-Mapping/Diagnostics-Rows-and-All.yme')
 open_stopped(R/'Base-Mapping/Diagnostics-Rows-and-All.yme')
 for f in [10,30,50,70,90]:seek(f);n.screenshot('diagnostic-rows-'+str(f))
 open_stopped(R/'Base-Mapping/Ascentech-40x16-Base.yme');area(0,0,39,0);normal(['W'],40,'right');n.clear_area();n.save_as('Base-Mapping/Diagnostics-Single-Moving-Pixel.yme');open_stopped(R/'Base-Mapping/Diagnostics-Single-Moving-Pixel.yme')
 for f in [3,13,23,33,38]:seek(f);n.screenshot('diagnostic-moving-'+str(f))

