from build import *
from sequence import copy_frames,paste
assert json.loads((R/'Verification/Core-Gate.json').read_text())['status']=='PASS'
dest='Mixed-Shows/Ascentech-Mixed-Show-01.yme'
sources=[('03-Single-Comet-with-Trail.yme',120),('07-Vertical-Waterfall.yme',96),('09-Diagonal-Colour-Sweep.yme',147),('13-Gold-White-Luxury-Shimmer.yme',120)]
open_stopped(R/'Individual-Effects'/sources[-1][0]);n.save_as(dest)
for file,count in reversed(sources[:-1]):
 open_stopped(R/'Individual-Effects'/file);copy_frames(1,count);open_stopped(R/dest);paste(1);n.save_as(dest)
verify(dest,'mixed-core',49,[60,160,280,420],True,150)
