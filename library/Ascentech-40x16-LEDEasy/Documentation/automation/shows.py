from build import *
from sequence import copy_frames,paste
import hashlib

PLANS={
 1:('Corporate-Premium',[(13,120,2),(14,120,2),(15,130,1),(3,120,2),(18,130,2)],115),
 2:('Colour-Festival',[(5,147,2),(9,147,2),(4,120,2),(7,96,3),(18,130,3)],145),
 3:('Futuristic',[(20,120,2),(11,120,2),(10,120,2),(9,147,2),(21,205,1)],125)
}

def run(i):
 gate=json.loads((R/'Verification/Library-Review.json').read_text());assert gate['status']=='PASS'
 title,plan,seconds=PLANS[i];dest=f'Mixed-Shows/Ascentech-Show-{i:02d}-{title}.yme';transition='Base-Mapping/Transition-Dark-8.yme'
 if not (R/transition).exists():begin();normal(['K'],8);n.save_as(transition)
 open_stopped(R/transition);n.save_as(dest);timeline=[];index=1
 for effect,count,times in plan:
  source=gate['effects'][str(effect)]['file'];timeline.append({'name':f'effect-{effect:02d}','file':source,'start':index,'end':index+count*times-1,'repeats':times});index+=count*times;timeline.append({'name':'dark-transition','start':index,'end':index+7});index+=8
 # Begin with the final8dark frames; prepend the alternating effect/transition blocks in reverse.
 first=True
 for effect,count,times in reversed(plan):
  if not first:
   open_stopped(R/transition);copy_frames(1,8);open_stopped(R/dest);paste(1);n.save_as(dest)
  source=gate['effects'][str(effect)]['file'];open_stopped(R/source);copy_frames(1,count);open_stopped(R/dest);paste(1,times=times);n.save_as(dest);first=False
  print('Show',i,'prepended',effect,'x',times,flush=True)
 out={'file':dest,'frames':index-1,'timeline':timeline,'transition':'8native dark frames, no crossfade','timing':'Await actual uninterrupted recorded cycle measurement'};(R/f'Verification/Show-{i:02d}-Plan.json').write_text(json.dumps(out,indent=2))
 samples=[b['start']+min(40,(b['end']-b['start'])//2) for b in timeline if b['name']!='dark-transition'];verify(dest,f'show-{i:02d}',seconds,samples,True,200)

if __name__=='__main__':
 import sys
 for i in map(int,sys.argv[1:]):run(i)
