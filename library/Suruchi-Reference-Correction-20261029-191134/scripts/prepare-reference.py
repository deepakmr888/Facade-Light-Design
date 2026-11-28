"""New image-traced virtual layouts, using the existing verified DXF recipe.
No prior geometry or native project is modified. Image pixels are not metres.
"""
from pathlib import Path
import json,math,csv
R=Path(__file__).resolve().parents[1]
W=R.parent
views=[]
def view(name,start,duration):
 d=dict(name=name,start=start,duration=duration,paths=[]);views.append(d);return d
def path(d,name,points,kind='linear accent'):
 d['paths'].append(dict(id=name,points=points,kind=kind))
a=view('01-Vertical-Elevation',0,87)
path(a,'Roof-and-sloping-outline',[(275,537),(438,12),(872,116),(826,228)])
columns=[(322,402,322,541),(361,263,363,543),(392,166,394,554),
 (429,171,430,554),(466,178,466,550),(499,183,501,550),
 (537,189,538,546),(567,192,568,545),(591,195,592,543),
 (619,199,621,542),(649,205,650,541),(696,211,701,538),
 (725,218,731,538),(755,222,759,536),(780,226,785,535),(813,230,819,533)]
for k,(x,y,xx,yy) in enumerate(columns,1):
 def at(v):return [x+(xx-x)*(v-y)/(yy-y),v]
 if x<506:
  path(a,f'Vertical-{k:02d}-full',[at(y),at(yy)])
 else:
  upper=349+(x-506)*11/312;lower=380+(x-506)*4/312
  path(a,f'Vertical-{k:02d}-upper',[at(y),at(upper)])
  path(a,f'Vertical-{k:02d}-lower',[at(lower),at(yy)])
b=view('02-Balcony-Elevation',90,86.96)
path(b,'Roof-cap',[(425,96),(661,43),(680,52)])
path(b,'Balcony-left',[(155,222),(343,185),(343,280),(155,305),(155,222)])
path(b,'Balcony-right',[(422,178),(669,131),(670,245),(422,277),(422,178)])
for k,points in enumerate([[(210,315),(202,518)],[(259,307),(253,520)],
 [(324,296),(317,526)],[(390,292),(389,529)],[(457,282),(458,535)],
 [(609,266),(609,538)],[(692,253),(699,539)]],1):path(b,f'Ground-vertical-{k:02d}',points)
path(b,'Side-sloping-upper',[(870,142),(785,437)])
path(b,'Side-sloping-lower',[(776,469),(761,526)])
template=(W/'LEDEasy-Suruchi-Trial/baseline/Shipped-ST4K.dxf').read_bytes().decode('latin1').splitlines()
pairs=list(zip(template[::2],template[1::2]))
es=next(i for i in range(len(pairs)-1) if pairs[i][0].strip()=='0' and pairs[i][1]=='SECTION' and pairs[i+1][1]=='ENTITIES')
ee=next(i for i in range(es+2,len(pairs)) if pairs[i][0].strip()=='0' and pairs[i][1]=='ENDSEC')
for d in views:
 ox=math.floor(min(p[0] for q in d['paths'] for p in q['points'])/3)
 oy=math.floor(min(p[1] for q in d['paths'] for p in q['points'])/3)
 cells={}
 for q in d['paths']:
  for p0,p1 in zip(q['points'],q['points'][1:]):
   n=math.ceil(math.dist(p0,p1)/2)
   for j in range(n+1):
    x,y=[p0[i]+(p1[i]-p0[i])*j/n for i in range(2)]
    # Flag is foreground content, not a pixel effect. Withhold obscured samples.
    # Foreground flag is masked only in presentation; keep the concealed run.
    gx,gy=round(x/3)-ox,round(y/3)-oy
    if (gx,gy) not in cells:cells[gx,gy]=dict(gx=gx,gy=gy,source_x=x,source_y=y,zones=[])
    if q['id'] not in cells[gx,gy]['zones']:cells[gx,gy]['zones'].append(q['id'])
 rows=sorted(cells.values(),key=lambda r:(r['gx'],r['gy']))
 width=max(r['gx'] for r in rows)+2;height=max(r['gy'] for r in rows)+2
 port=1;count=0
 for gx in sorted({r['gx'] for r in rows}):
  group=[r for r in rows if r['gx']==gx]
  if count+len(group)>1000:port+=1;count=0
  for r in group:
   count+=1;r.update(port=port,port_index=count,video_x=r['gx']+1,video_y=r['gy']+1)
 assert port<=4
 d.update(width=width,height=height,samples=rows,total=len(rows),scale_image_pixels_per_cell=3)
 entities=[];handle=0xF0000
 def entity(kind,subclass,props):
  global handle
  entities.extend([(0,kind),(5,format(handle,'X')),(330,'1F'),(100,'AcDbEntity'),(8,'0'),(100,subclass),*props]);handle+=1
 def xy(r):return r['gx']*10+850,(height-2-r['gy'])*10+1600
 def line(p,q):entity('LINE','AcDbLine',[(10,p[0]),(20,p[1]),(30,0),(11,q[0]),(21,q[1]),(31,0)])
 for p in range(1,port+1):
  group=[r for r in rows if r['port']==p]
  for r in group:
   x,y=xy(r);entity('CIRCLE','AcDbCircle',[(10,x),(20,y),(30,0),(40,1.2)])
  for r,s in zip(group,group[1:]):line(xy(r),xy(s))
  x,y=xy(group[0]);lead=(x,height*10+1650);line(lead,(x,y))
  entity('MTEXT','AcDbMText',[(10,lead[0]-1),(20,lead[1]+2),(30,0),(40,2),(41,20),(71,1),(72,5),(1,f'C1-P{p}'),(73,1),(44,1.0)])
 out=[]
 for code,value in pairs[:es+2]+entities+pairs[ee:]:
  code=int(str(code).strip());out.extend([f'{code:3d}',f'{int(value):6d}' if code in [71,72,73] else str(value)])
 (R/(d['name']+'-Import.dxf')).write_bytes(('\r\n'.join(out)+'\r\n').encode('latin1'))
 with (R/(d['name']+'-Pixel-Map.csv')).open('w',newline='') as f:
  wr=csv.writer(f);wr.writerow(['virtual_port','port_index','video_x','video_y','reference_x','reference_y','zones'])
  for r in rows:wr.writerow([r['port'],r['port_index'],r['video_x'],r['video_y'],r['source_x'],r['source_y'],';'.join(r['zones'])])
 print(d['name'],width,height,len(rows),{p:sum(r['port']==p for r in rows) for p in range(1,port+1)})
(R/'reference-layouts.json').write_text(json.dumps(views,indent=2))
