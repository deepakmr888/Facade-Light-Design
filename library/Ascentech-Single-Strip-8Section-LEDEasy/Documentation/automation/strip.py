from workbench import *
from verify import verify
from sequence import copy_frames,paste
import hashlib

BASE=R/'Base-Mapping/Single-Strip-8x1-Base.yme'
FILES={1:('01-White-Chase-Forward',64),2:('02-White-Chase-Reverse',64),3:('03-Cyan-Comet-Trail',64),4:('04-Symmetric-Centre-Wave',64),5:('05-Rainbow-Flow',98),6:('06-Gentle-Breathing-Glow',130),7:('07-Soft-Twinkle',80)}
def begin():open_stopped(BASE);n.clear_area()
def path(i):return 'Individual-Effects/'+FILES[i][0]+'.yme'
def finish(i):
 n.clear_area();n.save_as(path(i));count=FILES[i][1];verify(path(i),f'strip-{i:02d}',max(17,count/10*2+3),[4,16,count-2],True,50)
def moving(i,palette,direction='right',prefix=32,action='moving'):
 begin();normal(palette,FILES[i][1]+prefix,direction,action=action);n.delete_frames(1,prefix);finish(i)
def individuals():
 moving(1,['W']+['K']*7)
 moving(2,['W']+['K']*7,'left')
 moving(3,['W',('C',3),('C',7),('C',11)]+['K']*4)
 moving(4,[('C',3),('C',9),'K','K'],action='Symmetry')
 moving(5,{'spectrum_start':0},prefix=98)
 begin();normal({'gradient':[('W',12),('W',5),('W',12)],'gradient_steps':32},130,action='gradual');finish(6)
 begin();normal([('W',6),('C',7),('Y',8)],80,action='Random');finish(7)

PLANS={8:('08-Mix-Corporate-Calm',[(3,64),(6,65),(4,64)],48),9:('09-Mix-Colour-Play',[(5,98),(2,64),(7,80)],58),10:('10-Mix-All-Seven-Demo',[(1,32),(2,32),(3,32),(4,32),(5,49),(6,65),(7,40)],70)}
def mixes():
 assert json.loads((R/'Verification/Individuals-Review.json').read_text())['status']=='PASS'
 begin();normal(['K'],4);n.save_as('Base-Mapping/Transition-Dark-4.yme')
 for num,(name,plan,seconds) in PLANS.items():
  dest='Mixed-Shows/'+name+'.yme';open_stopped(R/'Base-Mapping/Transition-Dark-4.yme');n.save_as(dest);first=True;timeline=[];index=1
  for effect,count in plan:timeline.append({'effect':effect,'start':index,'end':index+count-1});index+=count;timeline.append({'effect':'dark','start':index,'end':index+3});index+=4
  for effect,count in reversed(plan):
   if not first:open_stopped(R/'Base-Mapping/Transition-Dark-4.yme');copy_frames(1,4);open_stopped(R/dest);paste(1);n.save_as(dest)
   open_stopped(R/path(effect));copy_frames(1,count);open_stopped(R/dest);paste(1);n.save_as(dest);first=False
   print('Mix',num,'added effect',effect,flush=True)
  (R/f'Verification/Mix-{num:02d}-Plan.json').write_text(json.dumps({'file':dest,'frames':index-1,'timeline':timeline},indent=2));verify(dest,f'strip-{num:02d}',seconds,[b['start']+min(15,(b['end']-b['start'])//2) for b in timeline if b['effect']!='dark'],True,100)

if __name__=='__main__':
 import sys
 globals()[sys.argv[1]]()
