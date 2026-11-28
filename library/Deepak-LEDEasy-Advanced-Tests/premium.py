import native_ui as n
from ui_extra import open_stopped
from background import replace
from more_backgrounds import stars,wave,GRADIENT
from sequence import copy_frames,paste
from verify import verify
R=n.ROOT
# Only run after the saved Test1 and Test2 capability checks have passed.
stars('baseline/05-Typewriter.yme','Working-Typewriter-Stars.yme')
wave('baseline/06-Gentle-Neon-Pulse.yme','Working-Pulse-Gradient.yme',100,GRADIENT)
open_stopped(R/'baseline/03-Multicolour-Text.yme');n.clear_area();replace(1,100,(0,3,14),(0,0,0));n.save_as('Working-Multicolour-Dark.yme')
open_stopped(R/'TEST-02A-Text-With-Ocean-Background.yme');n.clear_area();replace(1,100,(245,245,255),(0,235,255));n.save_as('Working-White-Ocean.yme')
open_stopped(R/'Working-Pulse-Gradient.yme');n.save_as('TEST-03-Premium-Combined-Show.yme')
for source,end in [('Working-Typewriter-Stars.yme',100),('Working-Multicolour-Dark.yme',100),('TEST-02D-Scrolling-Text-With-Ocean-Background.yme',220),('Working-White-Ocean.yme',100)]:
 open_stopped(R/source);copy_frames(1,end);open_stopped(R/'TEST-03-Premium-Combined-Show.yme');paste(1);n.save_as('TEST-03-Premium-Combined-Show.yme');print('Premium prepended',source,flush=True)
verify('TEST-03-Premium-Combined-Show.yme','premium',45,[5,50,98,102,125,175,195,245,295,318,322,355,390,418,422,450,490,518,522,550,575,600,618])
