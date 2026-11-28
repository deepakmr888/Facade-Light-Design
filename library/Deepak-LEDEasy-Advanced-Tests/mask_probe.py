import native_ui as n
from ui_extra import open_stopped
n.click(1087,685,n.find('CommandFrm'));n.click(1225,353,n.find('TimeListFrm'))
open_stopped(n.ROOT/'baseline/01-Static-Cyan-White.yme');n.clear_area();n.click(121,17);n.click(61,282);n.screenshot('native-mask-dialog');print([(h,n.title(h)) for h in n.wins()])
