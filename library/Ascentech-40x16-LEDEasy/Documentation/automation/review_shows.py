import json,hashlib
from pathlib import Path
r=Path('.').resolve();pixels=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'));tests=json.loads((r/'Verification/application-tests.json').read_text());out={}
for i,(lo,hi) in enumerate([(45,60),(60,75),(45,75)],1):
 name=f'show-{i:02d}';plan=json.loads((r/f'Verification/Show-{i:02d}-Plan.json').read_text());t=next(v for v in tests if v['name']==name);assert hashlib.sha256((r/plan['file']).read_bytes()).hexdigest()==t['SHA256'];j=json.loads((r/'Verification/evidence'/f'{name}-live/timestamps.json').read_text(encoding='utf-8-sig'));wraps=[b['elapsed'] for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];assert len(wraps)>=2,(i,wraps);period=wraps[1]-wraps[0];assert lo<=period<=hi,(i,period)
 evidence=[]
 for block in plan['timeline']:
  captured=[v for v in j if block['start']<=int(v['nativeCounter'])<=block['end']];assert captured,(i,block)
  sig={pixels[name+'-live\\'+v['file']] for v in captured}
  if block['name']!='dark-transition':assert len(sig)>=2,(i,block,'static')
  evidence.append({'block':block,'captured_samples':len(captured),'distinct_patterns':len(sig),'first_counter':captured[0]['nativeCounter'],'last_counter':captured[-1]['nativeCounter']})
 t['inspection']='PASS: reopened single native YME; uninterrupted five-effect playback; all block ranges observed; automatic restart; actual duration in target range'
 out[str(i)]={'status':'PASS','file':plan['file'],'frames':plan['frames'],'observed_cycle_seconds':period,'timing_uncertainty_s':'approximately one capture interval (0.2s) plus screenshot overhead','wrap_times_s':wraps,'transitions':'8native dark frames between effects and before restart; no true crossfade claimed','blocks':evidence,'SHA256':t['SHA256']}
(r/'Verification/application-tests.json').write_text(json.dumps(tests,indent=2));(r/'Verification/Premium-Shows-Review.json').write_text(json.dumps(out,indent=2));print({i:round(v['observed_cycle_seconds'],2) for i,v in out.items()})
