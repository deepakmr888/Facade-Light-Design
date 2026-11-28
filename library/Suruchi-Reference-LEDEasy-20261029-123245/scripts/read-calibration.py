from pathlib import Path
import struct,json,collections,math,sys
R=Path(__file__).resolve().parents[1];num=int(sys.argv[1]);ds=json.loads((R/'reference-layouts.json').read_text());d=ds[num-1]
b=(R/'evidence'/f'calibration-{num:02d}-clean.bmp').read_bytes();off=struct.unpack_from('<I',b,10)[0];w,h=struct.unpack_from('<ii',b,18);stride=(w*3+3)&~3
pixels={}
for y in range(128,1030):
 for x in range(1,1830):
  p=off+(h-1-y)*stride+x*3;blue,g,r=b[p:p+3]
  if blue==240 and r>=20 and g>=20:pixels[x,y]=(r-20,g-20)
clusters=[]
while pixels:
 point=next(iter(pixels));colour=pixels.pop(point);group=[point];todo=[point]
 while todo:
  x,y=todo.pop()
  for s in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
   if s in pixels and pixels[s]==colour:pixels.pop(s);todo.append(s);group.append(s)
 clusters.append(dict(x=sum(p[0]for p in group)/len(group),y=sum(p[1]for p in group)/len(group),native_x=colour[0],native_y=colour[1]))
x0=min(q['x']for q in clusters);x1=max(q['x']for q in clusters);y0=min(q['y']for q in clusters);y1=max(q['y']for q in clusters)
gx0=min(q['gx']for q in d['samples']);gx1=max(q['gx']for q in d['samples']);gy0=min(q['gy']for q in d['samples']);gy1=max(q['gy']for q in d['samples'])
results=[]
for i,q in enumerate(d['samples']):
 x=x0+(q['gx']-gx0)/(gx1-gx0)*(x1-x0);y=y0+(q['gy']-gy0)/(gy1-gy0)*(y1-y0)
 nearest=min(clusters,key=lambda c:math.hypot(c['x']-x,c['y']-y));distance=math.hypot(nearest['x']-x,nearest['y']-y)
 results.append(dict(sample=i,predicted_screen=[x,y],distance=distance,**nearest))
print('clusters',len(clusters),'samples',len(results),'max distance',max(q['distance']for q in results),'over 3px',sum(q['distance']>3 for q in results),'unique native coords',len({(q['native_x'],q['native_y'])for q in results}))
(R/'evidence'/f'calibration-{num:02d}-mapping.json').write_text(json.dumps(results,indent=2))
