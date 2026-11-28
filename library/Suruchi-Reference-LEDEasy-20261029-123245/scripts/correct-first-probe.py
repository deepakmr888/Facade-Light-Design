import json,subprocess,struct,hashlib
import native_ui as n
from ui_extra import stop
R=n.ROOT;p=R/'evidence/native-validation.json';reports=json.loads(p.read_text());(R/'evidence/native-validation-initial-grid-probe.json').write_bytes(p.read_bytes())
d=json.loads((R/'reference-layouts.json').read_text())[0];cal=json.loads((R/'evidence/calibration-01-mapping.json').read_text());raw=(R/'deliverables'/(d['name']+'.rgb')).read_bytes();size=d['total']*3
n.open_project(R/'01-Suruchi-Vertical-Elevation.yme');stop();n.click(111,100);checks=[]
for frame in [1000,2000]:
 n.seek(frame)
 name=f'first-corrected-{frame}'
 subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(R/'scripts/capture-bmp.ps1'),'-Name',name],check=True,creationflags=0x08000000)
 b=(R/'evidence'/(name+'.bmp')).read_bytes();off=struct.unpack_from('<I',b,10)[0];w,h=struct.unpack_from('<ii',b,18);stride=(w*3+3)&~3
 def pixel(x,y):
  o=off+(h-1-int(y))*stride+int(x)*3;return tuple(b[o:o+3][::-1])
 def gray(p):return p[0]==p[1]==p[2] and 70<=p[0]<=200
 xs=[x for x in range(240,1800) if gray(pixel(x,133))];x0,x1=min(xs),max(xs)
 # Use an interior column: the top border can extend a pixel beyond a side edge.
 ys=[y for y in range(133,934) if gray(pixel((x0+x1)//2,y))];y0,y1=min(ys),max(ys)
 coords=sorted({(q['native_x'],q['native_y'])for q in cal})
 observed={key:pixel(x0+(key[0]+.5)*(x1-x0+1)/d['width'],y0+(key[1]+.5)*(y1-y0+1)/d['height'])for key in coords}
 candidates=[]
 for delta in [-2,-1,0,1,2]:
  exp={};f=frame+delta
  for i,q in enumerate(cal):
   key=q['native_x'],q['native_y'];rgb=tuple(raw[f*size+i*3:f*size+i*3+3])
   if key not in exp or sum(rgb)>sum(exp[key]):exp[key]=rgb
  candidates.append(dict(source_frame=f,exact_matches=sum(observed[k]==exp[k]for k in coords)))
 best=max(candidates,key=lambda q:q['exact_matches']);checks.append(dict(native_seek=frame,compared_cells=len(coords),best=best,candidates=candidates,grid_screen=[x0,y0,x1,y1],observed_sha256=hashlib.sha256(bytes(c for key in coords for c in observed[key])).hexdigest()));print(checks[-1])
reports[0]['excluded_initial_pixel_probes']='Initial rectangle detection followed a one-pixel top-border overhang and underestimated grid height; those samples are retained in native-validation-initial-grid-probe.json and are excluded. Corrected probe uses an interior column and a single bitmap capture.'
reports[0]['design_pixel_samples']=checks;reports[0]['grid_screen']=checks[0]['grid_screen'];p.write_text(json.dumps(reports,indent=2))
n.click(1212,1017)
