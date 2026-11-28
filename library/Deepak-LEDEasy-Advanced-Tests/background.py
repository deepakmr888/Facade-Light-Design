import native_ui as n,time
from ui_extra import open_stopped,stop

def picker(x,y,rgb,h):
 n.click(x,y,h);ch=n.find('Color')
 for cy,v in zip((487,510,533),rgb):n.edit(ch,1150,cy,v);n.key(9)
 n.click(775,557,ch)

def replace(start,end,target,source=None):
 n.click(121,17);n.click(76,320);h=n.find('Color Process');n.click(862,428,h)
 n.edit(h,1101,499,1);n.edit(h,1101,551,end);n.edit(h,1101,499,start)
 if source is not None:picker(902,498,source,h)
 picker(1030,498,target,h);n.click(968,603,h)
 n.log('native-colour-replace',frame_range=[start,end],source_rgb=source,target_rgb=target)

def fit_area(a,b):n.clear_area();n.area(a,0,b,15)

if __name__=='__main__':
 n.click(1095,603,n.find('Color Process'))
 open_stopped(n.ROOT/'baseline/01-Static-Cyan-White.yme');n.clear_area()
 colors=[(0,2,10),(0,4,18),(0,8,27),(0,16,37),(0,28,45),(0,20,40),(0,10,29),(0,4,18)]
 for phase in range(8):
  start=phase*100//8+1;end=(phase+1)*100//8
  for band in range(4):
   fit_area(24*band,24*band+23);replace(start,end,colors[(band*2-phase)%8],(0,0,0) if phase==0 and band==0 else None)
  print('Ocean phase',phase+1,flush=True)
 n.clear_area();n.save_as('TEST-02A-Text-With-Ocean-Background.yme');open_stopped(n.ROOT/'TEST-02A-Text-With-Ocean-Background.yme');n.seek(50);n.screenshot('ocean-reopened')
