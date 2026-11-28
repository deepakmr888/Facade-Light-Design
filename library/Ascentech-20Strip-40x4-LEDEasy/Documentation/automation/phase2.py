import json
import native_ui as n
from workbench import *
from verify import verify
assert json.loads((R/'Verification/Phase-1-Gate.json').read_text())['status']=='PASS'
# Close the inspected effect controls without applying them to the diagnostic source.
if any(n.title(h).strip()=='HYFrm' for h in n.wins()):n.click(1826,786,n.find('HYFrm'))
# A: padded native moving palette, three steady cycles.
open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');n.clear_area();normal(['W']+[('C',v) for v in [0,3,6,9,12]]+['K']*34,200,'right');n.delete_frames(1,80);n.save_as('Individual-Effects/03-Single-Comet-with-Trail.yme')
verify('Individual-Effects/03-Single-Comet-with-Trail.yme','core-A-comet',13,[3,4,5,6,7,20,40,60,80,100,118])
# B: four independently addressed rows in a cyclic downward sequence.
open_stopped(R/'Base-Mapping/Diagnostics-Rows-and-All.yme');n.clear_area();n.delete_frames(81,None);n.save_as('Individual-Effects/07-Vertical-Waterfall.yme')
verify('Individual-Effects/07-Vertical-Waterfall.yme','core-B-waterfall',10,[10,30,50,70,78])
# C: native rainbow template and diagonal motion; four32-colour cycles.
open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');n.clear_area();normal('rainbow',224,'rd');n.delete_frames(1,96);n.save_as('Individual-Effects/09-Diagonal-Colour-Sweep.yme')
verify('Individual-Effects/09-Diagonal-Colour-Sweep.yme','core-C-diagonal',13,[3,4,5,6,16,32,48,64,96,126])
# D: native rotating glints with a restrained gold/cyan/white palette.
open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');n.clear_area()
plate=['K']*7+['Y',('W',3),('Y',10)]+['K']*9+[('C',3),('C',8),('W',8)]+['K']*18
normal(plate,120,'right',step=3,action='rotation');replace(1,120,(235,160,35),(255,255,0));replace(1,120,(9,5,1),(0,0,0));n.save_as('Individual-Effects/13-Gold-White-Luxury-Shimmer.yme')
verify('Individual-Effects/13-Gold-White-Luxury-Shimmer.yme','core-D-shimmer',13,[3,4,5,6,20,40,60,80,100,118])
