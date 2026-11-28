"""Reuse the workspace's verified uncompressed-AVI writer."""
import ast,struct,json,hashlib,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]
tree=ast.parse((R.parent/'LEDEasy-Suruchi-Trial/scripts/prepare.py').read_text())
selected=ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ('chunk','listing','video')],type_ignores=[])
exec(compile(selected,'existing-avi-writer','exec'))
for number,d in enumerate(json.loads((R/'reference-layouts.json').read_text()),1):
 if '--view' in sys.argv and number!=int(sys.argv[sys.argv.index('--view')+1]):continue
 name=d['name']+('-Diagnostic' if '--diagnostic' in sys.argv else '')
 p=R/'deliverables'/(name+'-Rebuilt.rgb')
 if not p.exists():continue
 rgb=p.read_bytes();size=d['total']*3;assert len(rgb)%size==0
 width,height=d['width'],d['height'];stride=(width*3+3)&~3
 aligned='--aligned' in sys.argv
 calibrated='--calibrated' in sys.argv
 calibration=json.loads((R/'evidence'/f'calibration-{number:02d}-mapping.json').read_text()) if calibrated else None
 minx=min(q['gx'] for q in d['samples']);miny=min(q['gy'] for q in d['samples'])
 def frames():
  for k in range(len(rgb)//size):
   raw=bytearray(stride*height)
   for i,q in enumerate(d['samples']):
    x,y=(calibration[i]['native_x'],calibration[i]['native_y']) if calibrated else ((q['gx']-minx,q['gy']-miny) if aligned else (q['video_x'],q['video_y']))
    off=(height-1-y)*stride+x*3
    pixel=rgb[k*size+i*3:k*size+i*3+3]
    if sum(pixel)>sum(raw[off:off+3]):raw[off:off+3]=pixel[::-1]
   yield bytes(raw)
 # Writer requires a sized collection. Sparse source RGB remains the audit source.
 class Frames:
  def __len__(self):return len(rgb)//size
  def __iter__(self):return frames()
 video(R/(name+('-R2-Calibrated' if calibrated else '-Aligned' if aligned else '')+'.avi'),width,height,Frames())
 print(name,'frames',len(rgb)//size,'dimensions',width,height,'source SHA256',hashlib.sha256(rgb).hexdigest())
