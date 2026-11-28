import native_ui as n
from sequence import copy_frames,paste
n.click(900,200)
n.open_project(n.ROOT/'baseline/01-Static-Cyan-White.yme');n.seek(50);copy_frames(1,1,2);n.screenshot('copy-only-result');n.click(110,58);n.screenshot('copy-paste-inspect')
