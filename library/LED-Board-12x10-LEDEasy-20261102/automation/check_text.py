from build_board import *
from workbench import seek
samples=[]
for f in [1,7,13,19,25,31,37]:
 seek(f);samples.append({'frame':f,'pixels':snapshot_pixels()})
 if f in (13,25):n.screenshot('text-reading-frame-'+str(f))
canvas={};conflicts=[]
for s in samples:
 for i,p in enumerate(s['pixels']):
  key=(i%12+s['frame']-1,i//12);v=p[0]>50 and p[1]<50 and p[2]<50
  if key in canvas and canvas[key]!=v:conflicts.append(key)
  canvas[key]=v
assert not conflicts,conflicts
points=[key for key,v in canvas.items() if v];ys=sorted({y for x,y in points})
assert points and min(ys)>0 and max(ys)<9,ys
x0=min(x for x,y in points);x1=max(x for x,y in points)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{(x1-x0+5)*20}" height="240" viewBox="0 0 {x1-x0+5} 12"><rect width="100%" height="100%" fill="#07111f"/>'
svg+=''.join(f'<rect x="{x-x0+2}" y="{y+1}" width="0.9" height="0.9" fill="#ff3434"/>' for x,y in points)
(R/'evidence/Observed-HELLO-Text.svg').write_text(svg+'</svg>')
(R/'evidence/text-translation-check.json').write_text(json.dumps({'word_entered':'HELLO','font':'Arial','font_size':7,'native_frames':42,'accepted_frames':[s['frame'] for s in samples],'overlap_conflicts':conflicts,'lit_rows_zero_based':ys,'margins':True,'samples':samples,'scope':'Reconstruction from actual Design screen cells with six-column overlaps; no proprietary-file decoding'},indent=2))
# Demonstrate actual mapped Output playback, without opening SD export.
n.click(362,14);n.click(110,102);n.click(692,78);time.sleep(1.3);n.screenshot('text-output-playing-A');time.sleep(1.1);n.screenshot('text-output-playing-B');n.click(692,78)
n.click(281,14);n.click(1819,16);n.screenshot('application-about')
print('Native text windows shift six columns at six-frame intervals, overlap matches, vertical margins preserved.',ys)
