from workbench import *
from verify import verify
from sequence import copy_frames,paste
import hashlib

SOURCE='Individual-Effects/21-Ascentech-Scrolling-Name.yme'
FILES={22:'22-Scrolling-Text-Ocean-Bands.yme',23:'23-Scrolling-Text-Coordinated-Colours.yme',24:'24-Scrolling-Text-Gentle-Pulse.yme'}
def intervals(n):return [(p*205//n+1,(p+1)*205//n) for p in range(n)]
def start():open_stopped(R/SOURCE);n.clear_area()
def finish(number):
 n.clear_area();dest='Individual-Effects/'+FILES[number];n.save_as(dest);verify(dest,f'text-bg-{number}',24,[40,100,160],True,100)

def ocean():
 start();replace(1,205,(235,245,255),(255,0,0))
 palette=[(0,2,10),(0,4,18),(0,8,27),(0,16,37),(0,28,45),(0,20,40),(0,10,29),(0,4,18)]
 for phase,(a,b) in enumerate(intervals(8)):
  for band in range(4):
   area(band*10,0,band*10+9,15);replace(a,b,palette[(band*2-phase)%8],(0,0,0) if phase==0 and band==0 else None)
  print('Ocean text phase',phase+1,'/8',flush=True)
 finish(22)

def coordinated():
 start();fg=[(235,245,255),(0,225,240),(235,185,55),(230,125,225),(235,245,255),(0,225,240),(235,185,55),(230,125,225)]
 bg=[(0,4,22),(12,2,23),(0,18,24),(2,5,24),(0,4,22),(12,2,23),(0,18,24),(2,5,24)]
 for p,(a,b) in enumerate(intervals(8)):replace(a,b,fg[p],(255,0,0) if p==0 else None)
 for p,(a,b) in enumerate(intervals(8)):replace(a,b,bg[p],(0,0,0) if p==0 else None)
 finish(23)

def pulse():
 start();levels=[0,.25,.5,.75,1,.75,.5,.25]
 for p,((a,b),q) in enumerate(zip(intervals(8),levels)):replace(a,b,(0,round(170+65*q),round(190+65*q)),(255,0,0) if p==0 else None)
 for p,((a,b),q) in enumerate(zip(intervals(8),levels)):replace(a,b,(0,round(3+8*q),round(12+16*q)),(0,0,0) if p==0 else None)
 finish(24)

def sampler():
 dest='Mixed-Shows/Ascentech-Text-Background-Show-01.yme';open_stopped(R/'Individual-Effects'/FILES[24]);n.save_as(dest)
 for num in [23,22]:
  open_stopped(R/'Individual-Effects'/FILES[num]);copy_frames(1,205);open_stopped(R/dest);paste(1);n.save_as(dest)
 verify(dest,'text-bg-show',64,[40,245,450],True,150)

if __name__=='__main__':
 assert json.loads((R/'Verification/Library-Review.json').read_text())['status']=='PASS'
 original=hashlib.sha256((R/SOURCE).read_bytes()).hexdigest()
 for fn in [ocean,coordinated,pulse,sampler]:fn()
 assert hashlib.sha256((R/SOURCE).read_bytes()).hexdigest()==original
