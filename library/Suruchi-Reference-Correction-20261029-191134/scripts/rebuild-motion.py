"""Fit editable spatial motion curves, rejecting static window contamination.
Observed RGB is input evidence, not four-channel LED output or photometry.
"""
import json,math,bisect,statistics,colorsys,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1]
layouts=json.loads((R/'reference-layouts.json').read_text());summary=[]
def pct(a,p):return sorted(a)[min(len(a)-1,int((len(a)-1)*p))]
def position(points,x,y):
 best=(1e20,0);along=0;total=sum(math.dist(a,b)for a,b in zip(points,points[1:]))
 for a,b in zip(points,points[1:]):
  dx,dy=b[0]-a[0],b[1]-a[1];ln=math.hypot(dx,dy);t=max(0,min(1,((x-a[0])*dx+(y-a[1])*dy)/(ln*ln)))
  dd=math.hypot(x-a[0]-t*dx,y-a[1]-t*dy)
  if dd<best[0]:best=(dd,(along+t*ln)/total)
  along+=ln
 return best[1]
def simplify(nodes,error=14):
 def rec(a,b):
  if b-a<=1:return [a,b]
  ua,ca=nodes[a];ub,cb=nodes[b];worst=-1;wi=0
  for i in range(a+1,b):
   u,col=nodes[i];f=(u-ua)/(ub-ua)if ub>ua else 0;e=max(abs(col[k]-(ca[k]+f*(cb[k]-ca[k])))for k in range(3))
   if e>worst:worst=e;wi=i
  return rec(a,wi)[:-1]+rec(wi,b)if worst>error else [a,b]
 ids=rec(0,len(nodes)-1) if len(nodes)>1 else [0]
 return [[round(nodes[i][0],4),*nodes[i][1]]for i in ids]
def palette(cols):
 bright=[c for c in cols if max(c)>35]
 if not bright:return [0,0,0]
 colorful=[c for c in bright if max(c)-min(c)>max(c)*.22]
 use=colorful if len(colorful)>=len(bright)*.28 else bright
 # A robust common colour removes gaps caused by grazing the edge of a core.
 c=[pct([q[k]for q in use],.7)for k in range(3)];gain=min(1.6,255/max(1,max(c)))
 return [min(255,round(v*gain))for v in c]
for number,d in enumerate(layouts,1):
 source=(R/'deliverables'/(d['name']+'.rgb')).read_bytes();N=d['total'];size=N*3;frames=len(source)//size
 metrics=[]
 for i in range(N):
  samples=[source[f*size+i*3:f*size+i*3+3]for f in range(5,frames,5)]
  lo=[pct([c[k]for c in samples],.02)for k in range(3)];hi=[pct([c[k]for c in samples],.95)for k in range(3)]
  span=sum(max(0,hi[k]-lo[k])for k in range(3));quality=min(1,span/200)*(1-min(.85,sum(lo)/700))
  gain=min(3,255/max(60,max(hi)))
  metrics.append(dict(low=lo,high=hi,quality=quality,gain=gain))
 groups=[]
 for path in d['paths']:
  rows=sorted([(position(path['points'],q['source_x'],q['source_y']),i)for i,q in enumerate(d['samples'])if path['id']in q['zones']])
  vertical=number==2 or path['id'].startswith('Vertical')
  valid=[(u,i)for u,i in rows if metrics[i]['quality']>.25 and max(metrics[i]['high'])>70]
  if len(valid)<2:valid=sorted(rows,key=lambda p:metrics[p[1]]['quality'],reverse=True)[:max(2,len(rows)//3)];valid.sort()
  groups.append(dict(id=path['id'],rows=rows,valid=valid,vertical=vertical))
 out=bytearray(len(source));model=(R/'deliverables'/(d['name']+'-motion-model.jsonl')).open('w')
 pathstats={g['id']:dict(samples=len(g['rows']),trusted=len(g['valid']),mode='moving spatial curve' if g['vertical'] else 'coherent run colour')for g in groups}
 for f in range(frames):
  ff=max(f,3);frame_record={'frame':f,'time_s':f/25,'runs':{}}
  for g in groups:
   vals=[]
   for u,i in g['valid']:
    c=source[ff*size+i*3:ff*size+i*3+3];m=metrics[i]
    # Subtract a measured dark floor only where a genuine off state was seen.
    base=m['low']if g['vertical'] and sum(m['low'])<120 else [0,0,0]
    col=[min(255,round(max(0,c[k]-base[k])*(m['gain']if g['vertical']else 1)))for k in range(3)]
    if g['vertical']and max(col)<35:col=[0,0,0]
    vals.append((u,col))
   if not g['vertical']:
    color=palette([q[1]for q in vals]);knots=[[0,*color],[1,*color]]
   else:knots=simplify(vals)
   frame_record['runs'][g['id']]=knots
   us=[q[0]for q in knots]
   for u,i in g['rows']:
    j=max(0,min(len(knots)-2,bisect.bisect_right(us,u)-1));a,b=knots[j],knots[min(j+1,len(knots)-1)]
    t=max(0,min(1,(u-a[0])/(b[0]-a[0])))if b[0]>a[0]else 0
    col=bytes(round(a[k]+t*(b[k]-a[k]))for k in range(1,4));off=f*size+i*3
    if sum(col)>=sum(out[off:off+3]):out[off:off+3]=col
  model.write(json.dumps(frame_record,separators=(',',':'))+'\n')
 model.close();(R/'deliverables'/(d['name']+'-Rebuilt.rgb')).write_bytes(out)
 summary.append(dict(name=d['name'],frames=frames,paths=pathstats,source_sha256=hashlib.sha256(source).hexdigest(),rebuilt_sha256=hashlib.sha256(out).hexdigest(),changed_sample_values=sum(a!=b for a,b in zip(source,out)),rejected_static_or_weak_points=sum(m['quality']<=.25 for m in metrics)))
 print(d['name'],'frames',frames,'trusted',sum(m['quality']>.25 for m in metrics),'/',N,flush=True)
(R/'evidence/motion-rebuild.json').write_text(json.dumps(summary,indent=2))
(R/'Effect-Recipe.json').write_text(json.dumps({'fps':25,'method':'Per-run spatial RGB curves fitted to observed motion; temporal dark-floor rejection; unreliable nodes interpolated; outline colours coherent per run','independent_W':False,'brightness_gain':1.0,'spatial_error_tolerance_RGB':14,'motion_curves':'deliverables/*-motion-model.jsonl','editing':'Knots are [normalised distance,R,G,B]. Edit positions to change head width/tail length, RGB to change colour; edit frame/time for delays. Recompile and import new media; these are not native live effect layers.','geometry_changes':['Remove the false balcony gap from left-hand continuous runs','Use perspective-specific fascia interruptions on remaining verticals','3-image-pixel grid instead of4; retain concealed line behind foreground flag']},indent=2))
