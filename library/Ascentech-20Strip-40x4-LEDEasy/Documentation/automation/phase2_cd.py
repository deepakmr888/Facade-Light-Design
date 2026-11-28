import native_ui as n
from workbench import *
from verify import verify
if any(n.title(h).strip()=='HYFrm' for h in n.wins()):n.click(1826,786,n.find('HYFrm'))
blank(245);n.click(623,75)
for row in range(4):
 seek(1);area(0,row,39,row);normal({'spectrum_start':row},245,'right')
 print('Diagonal spectrum row',row+1,flush=True)
n.clear_area();n.delete_frames(1,98);n.save_as('Individual-Effects/09-Diagonal-Colour-Sweep.yme')
verify('Individual-Effects/09-Diagonal-Colour-Sweep.yme','core-C-diagonal',16,[3,4,5,6,16,32,49,65,98,145])
open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');n.clear_area();plate=['K']*7+['Y',('W',3),('Y',10)]+['K']*9+[('C',3),('C',8),('W',8)]+['K']*18
normal(plate,120,'right',step=3,action='rotation');replace(1,120,(235,160,35),(255,255,0));replace(1,120,(9,5,1),(0,0,0));n.save_as('Individual-Effects/13-Gold-White-Luxury-Shimmer.yme')
verify('Individual-Effects/13-Gold-White-Luxury-Shimmer.yme','core-D-shimmer',13,[3,4,5,6,20,40,60,80,100,118])
