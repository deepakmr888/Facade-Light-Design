from workbench import *
from verify import verify
if any(n.title(h).strip()=='HYFrm' for h in n.wins()):n.click(1826,786,n.find('HYFrm'))
open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');n.clear_area()
plate=['K']*7+[(235,160,35),('W',3),(55,32,4)]+['K']*9+[('C',3),('C',8),('W',8)]+['K']*18
normal(plate,120,'right',step=3,action='rotation');replace(1,120,(9,5,1),(0,0,0));n.save_as('Individual-Effects/13-Gold-White-Luxury-Shimmer.yme')
verify('Individual-Effects/13-Gold-White-Luxury-Shimmer.yme','core-D-shimmer-gold',13,[3,4,5,6,20,40,60,80,100,118])
