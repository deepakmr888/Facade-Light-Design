"""Compare reopened native Design pixels with source RGB, and observe restart."""
import json,time,sys,hashlib
from pathlib import Path
import native_ui as n
from ui_extra import stop,index_control
R=n.ROOT
layouts=json.loads((R/'reference-layouts.json').read_text())
reports=[]
for number,d in enumerate(layouts,1):
 file=R/('01-Suruchi-Vertical-Elevation.yme' if number==1 else '02-Suruchi-Balcony-Elevation.yme')
 n.open_project(file);stop();n.click(111,100)
 dc=n.u.GetDC(0)
 def pixel(x,y):
  p=n.gdi.GetPixel(dc,int(x),int(y));return (p&255,(p>>8)&255,(p>>16)&255)
 def gray(p):return p[0]==p[1]==p[2] and 70<=p[0]<=200
 xs=[x for x in range(240,1800) if gray(pixel(x,133))];x0,x1=min(xs),max(xs)
 ys=[y for y in range(133,934) if gray(pixel(x0,y))];y0,y1=min(ys),max(ys)
 raw=(R/'deliverables'/(d['name']+'.rgb')).read_bytes();size=d['total']*3
 calibration=json.loads((R/'evidence'/f'calibration-{number:02d}-mapping.json').read_text())
 coords=sorted({(q['native_x'],q['native_y']) for q in calibration});samples=[]
 def expected(frame):
  out={}
  for i,q in enumerate(calibration):
   key=(q['native_x'],q['native_y']);rgb=tuple(raw[frame*size+i*3:frame*size+i*3+3])
   if key not in out or sum(rgb)>sum(out[key]):out[key]=rgb
  return out
 for frame in ([50,500,1000,1500,2000] if number==1 else [50,250,751,1250,1750,2100]):
  n.seek(frame)
  observed={key:pixel(x0+(key[0]+.5)*(x1-x0+1)/d['width'],y0+(key[1]+.5)*(y1-y0+1)/d['height']) for key in coords}
  candidates=[]
  for delta in [-2,-1,0,1,2]:
   exp=expected(frame+delta);matches=sum(observed[k]==exp[k] for k in coords)
   candidates.append(dict(source_frame=frame+delta,exact_matches=matches))
  best=max(candidates,key=lambda q:q['exact_matches'])
  samples.append(dict(native_seek=frame,compared_cells=len(coords),best=best,candidates=candidates,observed_sha256=hashlib.sha256(bytes(c for key in coords for c in observed[key])).hexdigest()))
  if frame in [1000,751,1750]:n.screenshot(f'verified-{number:02d}-seek-{frame}')
 n.u.ReleaseDC(0,dc)
 # Restart check begins near the end; this is not a full-cycle wall-time measurement.
 end=len(raw)//size;n.seek(end-30);control=index_control();n.click(1212,1017);counter=[];t0=time.monotonic()
 for k in range(35):counter.append([round(time.monotonic()-t0,3),n.title(control)]);time.sleep(.1)
 stop();restart=any(int(b[1])<int(a[1]) for a,b in zip(counter,counter[1:]) if a[1].isdigit() and b[1].isdigit())
 n.click(363,14);n.screenshot(f'final-{number:02d}-mapped-output')
 reports.append(dict(file=file.name,source_frames=end,native_last_index=end-1,grid=[d['width'],d['height']],unique_raster_cells=len(coords),virtual_points=d['total'],calibration_max_distance=max(q['distance']for q in calibration),design_pixel_samples=samples,tail_restart_observed=restart,counter=counter,grid_screen=[x0,y0,x1,y1]))
(R/'evidence/native-validation.json').write_text(json.dumps(reports,indent=2))
print(json.dumps([{k:v for k,v in q.items()if k not in ['counter','design_pixel_samples']} for q in reports],indent=2))
print('Pixel comparisons',[(q['file'],[(s['native_seek'],s['best']['exact_matches'],s['compared_cells'],s['best']['source_frame'])for s in q['design_pixel_samples']])for q in reports])
