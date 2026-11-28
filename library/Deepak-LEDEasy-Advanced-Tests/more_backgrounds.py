import native_ui as n,sys
from ui_extra import open_stopped
from background import replace,fit_area
from verify import verify,seek
R=n.ROOT
OCEAN=[(0,2,10),(0,4,18),(0,8,27),(0,16,37),(0,28,45),(0,20,40),(0,10,29),(0,4,18)]
GRADIENT=[(3,1,14),(8,2,22),(15,3,32),(22,5,40),(10,18,43),(4,26,40),(8,12,32),(8,2,22)]

def wave(source,dest,total=100,palette=OCEAN):
 open_stopped(R/source);n.clear_area()
 for phase in range(8):
  for band in range(4):
   fit_area(band*24,band*24+23);replace(phase*total//8+1,(phase+1)*total//8,palette[(band*2-phase)%8],(0,0,0) if phase==0 and band==0 else None)
  print(dest,'phase',phase+1,flush=True)
 n.clear_area();n.save_as(dest)

def gradient():
 open_stopped(R/'TEST-02A-Text-With-Ocean-Background.yme');n.clear_area()
 for old,new in dict(zip(OCEAN,GRADIENT)).items():replace(1,100,new,old)
 n.save_as('TEST-02C-Text-With-Gradient-Background.yme');verify('TEST-02C-Text-With-Gradient-Background.yme','gradient')

def stars(source,dest):
 open_stopped(R/source);n.clear_area();replace(1,100,(0,2,9),(0,0,0))
 for phase in range(4):
  coords=[(12+phase*19,1),(82-phase*17,14),(1,3+phase*3),(94,12-phase*3)]
  for x,y in coords:
   n.clear_area();n.area(x,y,x,y);replace(phase*25+1,(phase+1)*25,(80,130,150),(0,2,9) if x==coords[0][0] and y==1 else None)
  print('Stars phase',phase+1,flush=True)
 n.clear_area();n.save_as(dest)

def sparkle():
 stars('baseline/01-Static-Cyan-White.yme','TEST-02B-Text-With-Sparkle-Background.yme');verify('TEST-02B-Text-With-Sparkle-Background.yme','sparkle',12,[5,30,55,80,98])

def scrolling():
 wave('baseline/02-Right-to-Left-Scrolling.yme','TEST-02D-Scrolling-Text-With-Ocean-Background.yme',220);verify('TEST-02D-Scrolling-Text-With-Ocean-Background.yme','scroll-background',25,[25,75,95,96,97,145,195,218])

def independent():
 open_stopped(R/'TEST-02A-Text-With-Ocean-Background.yme');n.clear_area();replace(1,100,(220,245,255),(0,235,255));n.save_as('Working-Foreground-Colour-Test.yme');verify('Working-Foreground-Colour-Test.yme','foreground-edit',10,[3,32,72])
 open_stopped(R/'TEST-02A-Text-With-Ocean-Background.yme');n.clear_area()
 for old in sorted(set(OCEAN)):replace(1,100,tuple(round(v*.5) for v in old),old)
 n.save_as('Working-Background-Dim-Test.yme');verify('Working-Background-Dim-Test.yme','background-dim',10,[3,32,72])

if __name__=='__main__':
 for job in sys.argv[1:]:globals()[job]()
