import native_ui as n
from workbench import *
from verify import verify
open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');area(0,0,39,0);normal(['W']+['K']*39,80,'right');n.clear_area();n.delete_frames(1,40);n.save_as('Base-Mapping/Diagnostics-Single-Moving-Pixel.yme')
blank(200)
colors=[(0,180,210),(40,170,70),(220,150,35),(160,65,190)]
for group in range(20):
 row,section=divmod(group,5);area(section*8,row,section*8+7,row);replace(group*10+1,group*10+10,colors[row],(0,0,0) if group==0 else None)
 if group%5==4:print('Strip groups',group+1,'/20',flush=True)
n.clear_area();n.save_as('Base-Mapping/Diagnostics-20-Strip-Groups.yme')
verify('Base-Mapping/Diagnostics-Rows-and-All.yme','map-rows',12,[10,30,50,70,90])
verify('Base-Mapping/Diagnostics-Single-Moving-Pixel.yme','map-moving',15,[3,13,23,33,38],True,20)
verify('Base-Mapping/Diagnostics-20-Strip-Groups.yme','map-strips',25,[5+10*i for i in range(20)])
