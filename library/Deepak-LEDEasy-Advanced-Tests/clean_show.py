import native_ui as n
from ui_extra import open_stopped
from sequence import copy_frames,paste
open_stopped(n.ROOT/'baseline/01-Static-Cyan-White.yme');copy_frames(1,1,25);n.save_as('Working-Static-125.yme');copy_frames(1,125)
n.open_project(n.ROOT/'baseline/TEST-01-Automatic-Mixed-Show.before-1793188841173500600.yme')
from ui_extra import stop
stop();n.delete_frames(1,100);paste(1);n.save_as('TEST-01-Automatic-Mixed-Show.yme')
from verify import verify
verify('TEST-01-Automatic-Mixed-Show.yme','test01-clean',45,[50,124,127,220,270,344,347,395,444,447,475,520,544,547,595,640])
