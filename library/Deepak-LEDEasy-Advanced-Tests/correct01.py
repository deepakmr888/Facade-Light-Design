import native_ui as n
from sequence import copy_frames
h=n.find('block paste');n.click(1116,620,h)
f=sorted((n.ROOT/'baseline').glob('TEST-01*.before-*.yme'))[-1]
n.open_project(f);n.seek(1);copy_frames(1,1,25);n.save_as('TEST-01-Automatic-Mixed-Show.yme')
n.open_project(n.ROOT/'TEST-01-Automatic-Mixed-Show.yme')
for i in [1,124,126,220,270,344,346,395,445,446,475,520,545,546,595,640]:n.seek(i);n.screenshot('correct01-'+str(i))
n.click(213,14);n.click(281,14);n.click(213,14);n.screenshot('test01-sculpt');n.click(281,14);n.click(111,100)
