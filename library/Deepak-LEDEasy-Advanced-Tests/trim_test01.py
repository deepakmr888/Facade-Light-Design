import native_ui as n
from ui_extra import open_stopped
from verify import verify
open_stopped(n.ROOT/'TEST-01-Automatic-Mixed-Show.yme');n.clear_area();n.delete_frames(1,25);n.save_as('TEST-01-Automatic-Mixed-Show.yme')
verify('TEST-01-Automatic-Mixed-Show.yme','test01-final',65,[50,98,102,195,245,318,322,355,390,418,422,450,490,518,522,575,618])
