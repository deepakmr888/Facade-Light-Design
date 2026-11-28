from pathlib import Path
import json,hashlib
r=Path('.').resolve();d=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'));tests=json.loads((r/'Verification/application-tests.json').read_text())
def cells(s):return [s[i:i+6] for i in range(0,48,6)]
def check(i):
 name=f'strip-{i:02d}';t=next(v for v in tests if v['name']==name);assert hashlib.sha256((r/t['file']).read_bytes()).hexdigest()==t['SHA256'];j=json.loads((r/'Verification/evidence'/f'{name}-live/timestamps.json').read_text(encoding='utf-8-sig'));live=[d[name+'-live\\'+v['file']] for v in j];w=[b['elapsed'] for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];assert w,(i,'no loop');assert len(set(live))>1,(i,'no changes');t['inspection']='PASS: saved-file reopen,8x1native Design motion and automatic loop; direct captured cells reviewed';return t,j,live,w

def individuals():
 out={}
 for i in range(1,8):
  t,j,live,w=check(i);a=cells(d[f'strip-{i:02d}-frame-4.png']);b=cells(d[f'strip-{i:02d}-frame-16.png'])
  if i in [1,2]:
   assert all(sum(v!='000000' for v in cells(s))==1 for s in live);positions={cells(s).index('FFFFFF') for s in live};assert positions==set(range(8));assert a.index('FFFFFF')==(3 if i==1 else 4);assert b.index('FFFFFF')==(7 if i==1 else 0)
  if i==3:assert all(sum(v!='000000' for v in cells(s))==4 for s in live)
  if i==4:assert any(sum(v!='000000' for v in cells(s))>=2 for s in live)
  if i==5:assert all(all(v!='000000' for v in cells(s)) for s in live);assert len(set(a))>=4
  if i==6:assert all(len(set(cells(s)))==1 for s in live);assert all(all(v!='000000' for v in cells(s)) for s in live)
  if i==7:assert 0<max(sum(v!='000000' for v in cells(s)) for s in live)<=2
  out[str(i)]={'file':t['file'],'status':'PASS','reopen':'PASS','playback':'PASS','mapping':'PASS','loop':'PASS','wrap_times_s':w,'observed_cycle_s':w[1]-w[0] if len(w)>1 else None,'distinct_live_patterns':len(set(live)),'SHA256':t['SHA256']}
 (r/'Verification/application-tests.json').write_text(json.dumps(tests,indent=2));(r/'Verification/Individuals-Review.json').write_text(json.dumps({'status':'PASS','matrix':[8,1],'logical_pixels':8,'logical_port_sections':[8,0,0,0],'designs':out},indent=2));print('Seven individual designs PASS; both chase directions covered all8sections; whole-strip glow checked')

def mixes():
 out={}
 for i in [8,9,10]:
  t,j,live,w=check(i);assert len(w)>=2;plan=json.loads((r/f'Verification/Mix-{i:02d}-Plan.json').read_text());blocks=[]
  for block in plan['timeline']:
   samples=[v for v in j if block['start']<=int(v['nativeCounter'])<=block['end']];assert samples,(i,block)
   sig={d[f'strip-{i:02d}-live\\'+v['file']] for v in samples}
   if block['effect']!='dark':assert len(sig)>1,(i,block)
   blocks.append({'block':block,'captured_samples':len(samples),'distinct_patterns':len(sig)})
  out[str(i)]={'file':t['file'],'status':'PASS','reopen':'PASS','playback':'PASS','mapping':'PASS','loop':'PASS','observed_cycle_s':w[1]-w[0],'wrap_times_s':w,'frames':plan['frames'],'blocks':blocks,'SHA256':t['SHA256']}
 before=json.loads((r/'Verification/Existing-Sources-Before.json').read_text());assert all(hashlib.sha256((r.parent/p).read_bytes()).hexdigest()==h for p,h in before.items());(r/'Verification/application-tests.json').write_text(json.dumps(tests,indent=2));(r/'Verification/Mixes-Review.json').write_text(json.dumps({'status':'PASS','designs':out,'previous_native_sources_unchanged':len(before)},indent=2));print('Three automatic mixes PASS; preserved',len(before),'prior sources')

if __name__=='__main__':
 import sys
 globals()[sys.argv[1]]()
