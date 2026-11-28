from workbench import *
from verify import verify
import json

BASE=R/'Base-Mapping/Ascentech-40x16-Base.yme'
def begin():open_stopped(BASE);n.clear_area()
def finish(file,name,count,seconds=None,samples=None):
 n.clear_area();n.save_as(file)
 verify(file,name,seconds or max(12,count/20+2),samples or [4,min(40,count-2),count-2],True,80)
 rec=R/'Verification/recipes.json';data=json.loads(rec.read_text()) if rec.exists() else {};data[name]={'file':file,'native_frames':count};rec.write_text(json.dumps(data,indent=2))
def moving(file,name,palette,frames=120,prefix=80,direction='right',**kw):
 begin();normal(palette,frames+prefix,direction,**kw)
 if prefix:n.delete_frames(1,prefix)
 finish(file,name,frames)

def foundation():
 moving('Base-Mapping/Diagnostics-Row-Scan.yme','diag-rows',['W']+['K']*15,48,32,'down')
 begin();area(0,0,39,0);normal(['W']+['K']*39,120);n.clear_area();n.delete_frames(1,80);finish('Base-Mapping/Diagnostics-Moving-Point.yme','diag-point',40,samples=[3,20,38])
 begin();normal([('W',5)],1);finish('Base-Mapping/Diagnostics-All-On.yme','diag-all',1,seconds=3,samples=[1])
 moving('Base-Mapping/Diagnostics-Strip-Columns.yme','diag-strips',['W']+['K']*4,hblock=8)

def core():
 moving('Individual-Effects/03-Single-Comet-with-Trail.yme','effect-03',['W']+[('C',v) for v in [0,3,6,9,12]]+['K']*34)
 moving('Individual-Effects/07-Vertical-Waterfall.yme','effect-07',[('C',3),('C',7),('C',11)]+['K']*13,96,32,'down')
 moving('Individual-Effects/09-Diagonal-Colour-Sweep.yme','effect-09',{'spectrum_start':0},147,98,'rd')
 begin();normal(['K']*7+[(235,160,35),('W',3),(55,32,4)]+['K']*9+[('C',3),('C',8),('W',8)]+['K']*18,120,'right',step=3,action='rotation');replace(1,120,(9,5,1),(0,0,0));finish('Individual-Effects/13-Gold-White-Luxury-Shimmer.yme','effect-13',120)

if __name__=='__main__':
 import sys
 globals()[sys.argv[1]]()
