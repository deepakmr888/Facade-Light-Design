"""Author only through native LEDEasy controls. Text pixels come from native YME."""
import sys,math,json,time
from pathlib import Path
import native_ui as n
R=Path(__file__).parent
BASE=R/'00-Final-Template.yme'
def begin():n.open_project(BASE);n.clear_area()
def finish(name):n.clear_area();n.seek(50);n.save_as('programs/'+name);print('SAVED',name,flush=True)
def multicolour():
 begin()
 for (start,end),rgb in zip([(1,33),(34,66),(67,100)],[(0,235,255),(255,70,200),(245,245,255)]):n.replace(start,end,rgb)
 finish('03-Multicolour-Text.yme')
def static():
 begin();n.area(0,0,43,15);n.replace(1,100,(0,235,255));n.clear_area();n.replace(1,100,(245,245,255));finish('01-Static-Cyan-White.yme')
def scroll():
 n.open_project(R.parent/'LEDEasy-Name-Prototype-20261028/Deepak-Scroll.yme');n.clear_area();n.replace(1,220,(0,235,255));finish('02-Right-to-Left-Scrolling.yme')
def fade():
 begin()
 n.replace(21,80,(0,235,255))
 for i in range(20):
  q=i/19;n.replace(i+1,i+1,(0,round(235*q),round(255*q)))
  n.replace(81+i,81+i,(0,round(235*(1-q)),round(255*(1-q))))
  if i%5==0:print('FADE',i+1,'/20',flush=True)
 finish('04-Fade-In-Out.yme')
def typewriter():
 begin();n.replace(1,8,(0,0,0))
 ends=[9,14,19,24,29,34,36,41,48,50,60,65,68,73,78,83,88,93]
 for i,end in enumerate(ends[:-1]):
  n.clear_area();n.area(end+1,0,95,15);n.replace(9+i*4,12+i*4,(0,0,0))
  if i%5==0:print('TYPE',i+1,'/18',flush=True)
 n.clear_area();n.replace(1,100,(220,245,255));finish('05-Typewriter.yme')
def pulse():
 begin()
 for i in range(50):
  q=(1-math.cos(2*math.pi*i/50))/2;v=round(170+50*q)
  n.replace(2*i+1,2*i+2,(0,round(v*235/255),v))
  if i%5==0:print('PULSE',i+1,'/50',flush=True)
 finish('06-Gentle-Neon-Pulse.yme')
for name in sys.argv[1:]:globals()[name]()
