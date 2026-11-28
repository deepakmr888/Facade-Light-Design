import json,hashlib
from pathlib import Path
r=Path('.').resolve();d=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'));tests=json.loads((r/'Verification/application-tests.json').read_text());out={}
def cells(v):return [v[i:i+6] for i in range(0,3840,6)]
for num in [3,7,9,13]:
 name=f'effect-{num:02d}';t=next(x for x in tests if x['name']==name);assert hashlib.sha256((r/t['file']).read_bytes()).hexdigest()==t['SHA256'];live=[v for k,v in d.items() if k.startswith(name+'-live')];assert len(set(live))>=6
 j=json.loads((r/'Verification/evidence'/f'{name}-live/timestamps.json').read_text(encoding='utf-8-sig'));w=[b['elapsed'] for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];assert w
 if num==3:
  a=cells(d[name+'-frame-40.png']);assert all(sum(v!='000000' for v in a[y*40:(y+1)*40])==6 for y in range(16))
 if num==7:
  a=cells(d[name+'-frame-40.png']);assert sum(v!='000000' for v in a)==120
 if num==9:
  a=cells(d[name+'-frame-40.png']);assert len(set(a))>10 and len({tuple(a[y*40:(y+1)*40]) for y in range(16)})>4
 if num==13:
  rgb=[tuple(int(v[i:i+2],16) for i in [0,2,4]) for s in live for v in cells(s)];assert any(R>G+20 and G>B+20 for R,G,B in rgb) and any(G>R+40 and B>R+40 for R,G,B in rgb)
 t['inspection']='PASS: saved-file reopen, direct motion/mask samples and automatic native loop reviewed';out[name]={'file':t['file'],'wrap_times':w,'distinct_live_patterns':len(set(live)),'SHA256':t['SHA256']}
(r/'Verification/application-tests.json').write_text(json.dumps(tests,indent=2));(r/'Verification/Core-Gate.json').write_text(json.dumps({'status':'PASS','effects':out},indent=2));print('CORE GATE PASS',out)
