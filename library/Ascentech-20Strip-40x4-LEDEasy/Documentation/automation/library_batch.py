from workbench import *
from verify import verify
import json
assert json.loads((R/'Verification/Phase-3-Gate.json').read_text())['status']=='PASS'

def finish(num,name,count):
 file=f'Individual-Effects/{num:02d}-{name}.yme';n.clear_area();n.save_as(file)
 verify(file,f'library-{num:02d}',max(13,count/20+3),[3,4,5,6,20,40,60,count-2],True,100)

def moving(num,name,palette,direction='right',hblock=1,vblock=1):
 open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');n.clear_area();normal(palette,200,direction,hblock,vblock);n.delete_frames(1,80);finish(num,name,120)

if __name__=='__main__':
 moving(1,'Left-to-Right-Chase',['W']+['K']*39)
 moving(2,'Right-to-Left-Chase',['W']+['K']*39,'left')
 for num,name,tail in [(4,'Dual-Opposing-Comets',True),(10,'Alternating-Row-Chase',False),(6,'Blue-Ocean-Flow',None)]:
  blank(200);n.click(623,75)
  rows=[(0,1,'right'),(2,3,'left')] if tail else [(i,i,'right' if i%2==0 else 'left') for i in range(4)]
  for a,b,direction in rows:
   seek(1);area(0,a,39,b)
   if tail:pal=['W',('C',0),('C',3),('C',6),('C',9),('C',12)]+['K']*34
   elif tail is False:pal=[('C',2)]+['K']*39
   else:pal=[('B',8+i//2) for i in range(10)]+[('C',12-i) for i in range(10)]+[('C',3+i) for i in range(10)]+[('B',12-i//2) for i in range(10)]
   normal(pal,200,direction)
  n.clear_area();n.delete_frames(1,80);finish(num,name,120)
 moving(17,'Moving-Colour-Blocks',[('C',4),('C',4),'K',('G',6),('G',6),'K',('M',5),('M',5),'K','K'],hblock=4,vblock=2)
 open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');n.clear_area();normal('rainbow',245);n.delete_frames(1,98);finish(5,'Horizontal-Rainbow-Wave',147)
