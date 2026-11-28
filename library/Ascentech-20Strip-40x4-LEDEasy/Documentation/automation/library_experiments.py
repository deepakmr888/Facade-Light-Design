from workbench import *
from library_batch import finish
from sequence import copy_frames,paste

def experiment(num,name,palette,action,frames=120,**kw):
 open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');n.clear_area();normal(palette,frames,action=action,**kw);finish(num,name,frames)

if __name__=='__main__':
 open_stopped(R/'Individual-Effects/07-Vertical-Waterfall.yme');copy_frames(1,80)
 open_stopped(R/'Base-Mapping/Ascentech-40x4-Base.yme');paste(1,direction='opposite');finish(8,'Reverse-Vertical-Waterfall',80)
 experiment(11,'Centre-Out-Expansion',['W',('C',4),('C',8),('C',12)]+['K']*36,'diffuse')
 experiment(18,'Breathing-Full-Matrix-Glow',{'gradient':[('W',14),('W',5),('W',14)]},'gradual',136)
 experiment(19,'Checkerboard-Colour-Shift',[('C',8),('B',11)],'Interleaving')
 experiment(20,'Four-Row-Synchronized-Wave',[('C',4),('C',7),('C',10),('C',13)]+['K']*36,'Symmetry')
 experiment(16,'Sparkle-Twinkle',[('W',6),('C',7),('M',8),('Y',8)]+['K']*76,'Random')
