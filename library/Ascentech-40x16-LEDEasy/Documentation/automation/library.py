from build import *
from sequence import copy_frames,paste

NAMES={1:'Left-to-Right-Chase',2:'Right-to-Left-Chase',4:'Dual-Opposing-Comets',5:'Horizontal-Rainbow-Wave',6:'Blue-Ocean-Flow',8:'Reverse-Vertical-Waterfall',10:'Alternating-Row-Chase',11:'Centre-Out-Expansion',12:'Outside-In-Convergence',14:'Corporate-Cyan-Green-Flow',15:'Gentle-Neon-Pulse',16:'Sparkle-Twinkle',17:'Moving-Colour-Blocks',18:'Breathing-Full-Matrix-Glow',19:'Checkerboard-Colour-Shift',20:'Synchronized-Row-Wave'}
TAIL=['W']+[('C',v) for v in [0,3,6,9,12]]+['K']*34
def path(i):return f'Individual-Effects/{i:02d}-{NAMES[i]}.yme'
def done(i,count):finish(path(i),f'effect-{i:02d}',count)
def overlays(i,areas,palette,directions,frames=200,trim=80,action='moving',**kw):
 begin();normal(['K'],frames);n.click(623,75)
 for box,direction in zip(areas,directions):seek(1);area(*box);normal(palette,frames,direction,action=action,**kw)
 n.clear_area()
 if trim:n.delete_frames(1,trim)
 done(i,frames-trim)
def make(i):
 if i in [1,2]:moving(path(i),f'effect-{i:02d}',['W']+['K']*39,direction='right' if i==1 else 'left')
 elif i==4:overlays(i,[(0,0,39,7),(0,8,39,15)],TAIL,['right','left'])
 elif i==5:moving(path(i),'effect-05',{'spectrum_start':0},147,98)
 elif i==6:
  pal=[('B',8+j//2) for j in range(10)]+[('C',12-j) for j in range(10)]+[('C',3+j) for j in range(10)]+[('B',12-j//2) for j in range(10)]
  overlays(i,[(0,0,39,4),(0,5,39,10),(0,11,39,15)],pal,['right','left','right'])
 elif i==8:moving(path(i),'effect-08',[('C',3),('C',7),('C',11)]+['K']*13,96,32,'up')
 elif i==10:overlays(i,[(0,y,39,y) for y in range(16)],[('C',2)]+['K']*39,['right' if y%2==0 else 'left' for y in range(16)])
 elif i==11:moving(path(i),'effect-11',['W',('C',4),('C',8),('C',12)]+['K']*16,120,80,action='diffuse')
 elif i==12:
  open_stopped(R/path(11));copy_frames(1,120);begin();paste(1,direction='opposite');done(i,120)
 elif i==14:moving(path(i),'effect-14',[('C',4),('G',5),'K',('C',10),('G',10)],120,80,'rd',hblock=8,vblock=4,action='moving2')
 elif i==15:overlays(i,[(0,0,39,0),(0,15,39,15),(0,1,0,14),(39,1,39,14)],{'gradient':[('C',13),('C',4),('C',13)],'gradient_steps':32},['right']*4,130,0,action='gradual')
 elif i==16:
  begin();normal([('W',6),('C',7),('M',8),('Y',8)],120,action='Random');done(i,120)
 elif i==17:moving(path(i),'effect-17',[('C',4),('C',4),'K',('G',6),('G',6),'K',('M',5),('M',5),'K','K'],hblock=4,vblock=2)
 elif i==18:
  begin();normal({'gradient':[('W',14),('W',5),('W',14)],'gradient_steps':32},130,action='gradual');done(i,130)
 elif i==19:
  begin();normal([('C',9),('B',11)],120,action='Interleaving');done(i,120)
 elif i==20:moving(path(i),'effect-20',[('C',4),('C',7),('C',10),('C',13)]+['K']*16,120,80,action='Symmetry')

if __name__=='__main__':
 import sys
 assert json.loads((R/'Verification/Mixed-Core-Gate.json').read_text())['status']=='PASS'
 for i in map(int,sys.argv[1:]):make(i)
