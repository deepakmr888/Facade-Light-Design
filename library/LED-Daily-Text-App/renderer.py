"""Shared 120-pixel frames for the live preview and supported AVI import."""
import colorsys,math,struct
from model import glyph_columns,PATTERNS
def rgb(value):return tuple(int(value[i:i+2],16) for i in (1,3,5))
class SourceAnimation:
 def __init__(self,settings):
  self.settings=settings;self.columns=glyph_columns(settings['text']);self.period=len(self.columns)-11
  self.kind=settings['pattern'];self.ink=rgb(settings['colour']);self.tint=rgb(settings['background_colour'])
  if self.kind=='Readable pages' and max(self.ink)>120:
   peak=max(self.ink);self.ink=tuple(round(value*120/peak) for value in self.ink)
  self.offsets=[]
  if self.kind=='Step & pause':
   for i in range(self.period):self.offsets.extend([i]*(5 if i%6==0 else 1))
  self.pages=[glyph_columns(settings['text'][i:i+2],padded=False) for i in range(0,len(settings['text']),2)] or [[]]
  self.count=(2*(self.period-1) if self.kind=='Bounce' else len(self.offsets) if self.offsets else len(self.pages)*20 if self.kind=='Typewriter' else self.period)
  if self.kind=='Readable pages':self.count=max(100,len(self.pages)*10)
 def mask(self,frame):
  f=frame%self.count;shift=0
  if self.kind=='Scroll right':offset=self.period-1-f
  elif self.kind=='Bounce':offset=f if f<self.period else self.count-f
  elif self.kind=='Step & pause':offset=self.offsets[f]
  elif self.kind in ('Typewriter','Readable pages'):offset=0
  else:offset=f
  if self.kind=='Wave glide':shift=round((1+math.sin(2*math.pi*f/18))/2)
  columns=self.columns
  if self.kind in ('Typewriter','Readable pages'):
   page=self.pages[f//20 if self.kind=='Typewriter' else f*len(self.pages)//self.count];left=(12-len(page))//2
   columns=[[0]*10 for _ in range(left)]+page+[[0]*10 for _ in range(12-left-len(page))]
  out=set()
  for y in range(10):
   for x in range(12):
    sy=y-shift;cx=x+offset
    visible=(self.kind!='Typewriter' or x<min(12,f%20))
    if visible and 0<=sy<10 and 0<=cx<len(columns) and columns[cx][sy]:out.add(y*12+x)
  return out
 def background(self,x,y,frame):
  mode=self.settings['background']
  if mode=='Black':return (0,0,0)
  if mode=='Solid colour':return self.tint
  t=(frame%self.count)/self.count;k=PATTERNS.index(self.kind);tau=2*math.pi
  if k==0:h=.55+.13*math.sin(tau*(x/12-t));v=.10+.22*(.5+.5*math.sin(tau*(x/12+y/20-t)))
  elif k==1:h=.88+.16*math.sin(tau*(x/12+t));v=.10+.22*(.5+.5*math.cos(tau*(x/12-y/20+t)))
  elif k==2:
   d=abs(x-5.5)/6;h=.42+.33*d;v=.08+.24*(.5+.5*math.cos(tau*(d-2*t)))
  elif k==3:h=.32+.26*math.sin(tau*(x/18+y/16-t));v=.10+.24*max(0,math.sin(tau*(x/15+y/12-t)))
  elif k==4:h=.57+.18*math.sin(tau*t);v=.08+.24*(.5+.5*math.sin(tau*2*t))
  elif k==5:h=((x//3+y//2+frame//4)%6)/6;v=.12+.12*((x+y+frame//3)%3)/2
  else:h=.58+.18*math.sin(tau*(x/18+y/16-t));v=.10+.18*(.5+.5*math.sin(tau*(x/12-t)))
  base=colorsys.hsv_to_rgb(h%1,.9,v);maximum=max(self.tint) or 1
  return tuple(round(255*(.82*base[i]+.18*v*self.tint[i]/maximum)) for i in range(3))
 def frame(self,index):
  mask=self.mask(index)
  pixels=[self.ink if y*12+x in mask else self.background(x,y,index) for y in range(10) for x in range(12)]
  if self.kind=='Readable pages':
   limit=min(12,max(self.ink)//8)
   for node,color in enumerate(pixels):
    if node not in mask and max(color)>limit:
     peak=max(color);pixels[node]=tuple(round(value*limit/peak) for value in color)
  return pixels

class Animation:
 """One complete source cycle held across the physically tested100-frame file.

 Never discard a scrolling position to fit a longer message.
 """
 def __init__(self,settings):
  self.settings=settings;self.source=SourceAnimation(settings);self.count=100
  self.source_count=self.source.count
  if self.source_count>self.count:
   raise ValueError(f'This message and pattern need {self.source_count} positions; the tested controller export supports 100. Shorten the message or choose a different pattern. Nothing will be truncated.')
  self.indices=tuple(min(self.source_count-1,f*self.source_count//self.count) for f in range(self.count))
 def frame(self,index):return self.source.frame(self.indices[index%self.count])
 def text_mask(self,index):return self.source.mask(self.indices[index%self.count])

def chunk(tag,data):return tag+struct.pack('<I',len(data))+data+b'\0'*(len(data)%2)
def listing(tag,data):return chunk(b'LIST',tag+data)
def write_avi(path,animation,scale=8):
 """Standard BI_RGB AVI; 8x tiles prevent interpolation of logical colours."""
 # LEDEasy's supported importer drops the last capture boundary. Repeat the
 # final frame as a guard so the complete intended animation is retained.
 width,height=12*scale,10*scale;stride=(width*3+3)&~3;size=stride*height;n=animation.count+1;fps=animation.settings['speed']
 avih=struct.pack('<14I',round(1e6/fps),size*fps,0,0x10,n,0,1,size,width,height,0,0,0,0)
 strh=struct.pack('<4s4sIHH8I4h',b'vids',b'DIB ',0,0,0,0,1,fps,0,n,size,0xffffffff,0,0,0,width,height)
 strf=struct.pack('<IiiHHIIiiII',40,width,height,1,24,0,size,0,0,0,0)
 hdrl=listing(b'hdrl',chunk(b'avih',avih)+listing(b'strl',chunk(b'strh',strh)+chunk(b'strf',strf)))
 with path.open('wb') as f:
  f.write(b'RIFF\0\0\0\0AVI '+hdrl);movi=f.tell();f.write(b'LIST\0\0\0\0movi');indexes=[]
  for i in range(n):
   pixels=animation.frame(min(i,animation.count-1));rows=[]
   for y in range(9,-1,-1):
    row=b''.join(bytes(pixels[y*12+x][::-1])*scale for x in range(12));row+=b'\0'*(stride-len(row));rows.extend([row]*scale)
   raw=b''.join(rows);offset=f.tell()-movi-8;f.write(chunk(b'00db',raw));indexes.append(struct.pack('<4sIII',b'00db',0x10,offset,len(raw)))
  end=f.tell();f.seek(movi+4);f.write(struct.pack('<I',end-movi-8));f.seek(end);f.write(chunk(b'idx1',b''.join(indexes)));end=f.tell();f.seek(4);f.write(struct.pack('<I',end-8))
