import ast,struct,sys,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
tree=ast.parse((R.parent/'LEDEasy-Suruchi-Trial/scripts/prepare.py').read_text())
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ('chunk','listing','video')],type_ignores=[]),'verified-avi-writer','exec'))
d=json.loads((R/'reference-layouts.json').read_text())[int(sys.argv[1])-1]
width,height=d['width'],d['height'];stride=(width*3+3)&~3;raw=bytearray(stride*height)
for y in range(height):
 for x in range(width):
  off=(height-1-y)*stride+x*3;raw[off:off+3]=bytes([240,y+20,x+20])
video(R/(d['name']+'-Calibration.avi'),width,height,[bytes(raw)]*100)
