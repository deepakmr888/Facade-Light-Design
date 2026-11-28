from pathlib import Path
import json,hashlib
r=Path('.').resolve();j=json.loads((r/'Verification/evidence/mixed-core-live/timestamps.json').read_text(encoding='utf-8-sig'));w=[b['elapsed'] for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];assert len(w)>=2 and 20<w[1]-w[0]<30
d=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'));blocks={'comet':[1,120],'waterfall':[121,216],'diagonal':[217,363],'shimmer':[364,483]};seen={}
for label,(a,b) in blocks.items():
 sig={d['mixed-core-live\\'+v['file']] for v in j if a<=int(v['nativeCounter'])<=b};assert len(sig)>3;seen[label]=len(sig)
t=json.loads((r/'Verification/application-tests.json').read_text());rec=next(v for v in t if v['name']=='mixed-core');assert hashlib.sha256((r/rec['file']).read_bytes()).hexdigest()==rec['SHA256'];rec['inspection']='PASS: four distinct automatic frame blocks and two restarts; actual recorded cycle in target range'
(r/'Verification/application-tests.json').write_text(json.dumps(t,indent=2));out={'status':'PASS','frames':483,'observed_cycle_seconds':w[1]-w[0],'wrap_times_s':w,'blocks':blocks,'distinct_live_patterns_per_block':seen,'SHA256':rec['SHA256']};(r/'Verification/Mixed-Core-Gate.json').write_text(json.dumps(out,indent=2));print(out)
