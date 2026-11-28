import json,hashlib
from pathlib import Path
r=Path('.').resolve();d=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'))
def masks(prefix):
 return [{i for i in range(640) if v[6*i:6*i+6]!='000000'} for k,v in d.items() if k.startswith(prefix)]
rows=masks('diag-rows-live');assert rows and all(len(v)==40 and len({i//40 for i in v})==1 for v in rows);assert set.union(*rows)==set(range(640))
points=masks('diag-point-final-live')+masks('diag-point-final-frame')+masks('diag-point-live')+[v for v in masks('diag-point-supplement-frame') if v]+masks('diag-point-probe-frame');assert points and all(len(v)==1 and min(v)<40 for v in points);seen=set.union(*points);assert len(seen)==40
all_on=masks('diag-all-corrected-live');assert all_on and all(v==set(range(640)) for v in all_on)
strips=masks('diag-strips-live');assert strips and all(len(v)==128 and all(sum(y*40+x in v for x in range(40))==8 for y in range(16)) for v in strips)
loops={}
for name in ['diag-rows','diag-point-final','diag-strips','text-40x16']:
 j=json.loads((r/'Verification/evidence'/f'{name}-live/timestamps.json').read_text(encoding='utf-8-sig'));w=[b['elapsed'] for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];assert w;loops[name]=w
before=json.loads((r/'Verification/preserved-sources.json').read_text());assert all(hashlib.sha256((r.parent/p).read_bytes()).hexdigest()==h for p,h in before.items())
out={'status':'PASS','matrix':[40,16],'pixels':640,'logical_port_sections':[320,320,0,0],'native_route':'one-way(row), top-left','row_scan_all_640_covered_once_per_row':True,'moving_point_columns_seen':sorted(seen),'moving_point_all_40_seen':len(seen)==40,'eight_column_band_all_rows':True,'loop_wrap_times_s':loops,'existing_sources_unchanged':len(before),'scope':'Native Sculpt counts/placement plus direct Design screenshot masks. Derived numbering, not proprietary-file decoding or hardware validation.'}
(r/'Verification/Foundation-Gate.json').write_text(json.dumps(out,indent=2));print(out)
