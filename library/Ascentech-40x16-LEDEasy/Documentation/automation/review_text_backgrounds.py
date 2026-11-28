import json,hashlib,collections
from pathlib import Path
r=Path('.').resolve();d=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'));tests=json.loads((r/'Verification/application-tests.json').read_text());out={}
def cells(s):return [tuple(int(s[i+j:i+j+2],16) for j in [0,2,4]) for i in range(0,3840,6)]
def foreground(a):return {i for i,v in enumerate(a) if max(v)>100}
for number in [22,23,24]:
 name=f'text-bg-{number}';rec=next(v for v in tests if v['name']==name);assert hashlib.sha256((r/rec['file']).read_bytes()).hexdigest()==rec['SHA256']
 for frame in [40,100,160]:
  a=cells(d[f'{name}-frame-{frame}.png']);original=cells(d[f'text-40x16-frame-{frame}.png']);assert foreground(a)==foreground(original),(number,frame,'glyph mask');assert all(max(v)<=45 for i,v in enumerate(a) if i not in foreground(a));assert all(max(a[i])>=190 for i in foreground(a))
 j=json.loads((r/'Verification/evidence'/f'{name}-live/timestamps.json').read_text(encoding='utf-8-sig'));wraps=[b['elapsed'] for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];assert len(wraps)>=2;live=[cells(d[name+'-live\\'+v['file']]) for v in j]
 backgrounds={v for a in live for v in a if max(v)<=45};assert len(backgrounds)>=4,(number,'background static');fg_colours={v for a in live for v in a if max(v)>100};assert len(fg_colours)>1 if number!=22 else len(fg_colours)==1
 rec['inspection']='PASS: native saved-file reopen/playback/loop; unchanged glyph masks at40/100/160; changing dim backgrounds; foreground contrast retained'
 out[str(number)]={'file':rec['file'],'frames':205,'reopen':'PASS','playback':'PASS','mapping':'PASS','text_mask_and_vertical_clipping':'PASS, sampled against verified source','changing_background':'PASS','loop':'PASS','observed_cycle_s':wraps[1]-wraps[0],'wrap_times_s':wraps,'background_RGB_values_observed':sorted(backgrounds),'foreground_RGB_values_observed':sorted(fg_colours),'SHA256':rec['SHA256']}
name='text-bg-show';rec=next(v for v in tests if v['name']==name);assert hashlib.sha256((r/rec['file']).read_bytes()).hexdigest()==rec['SHA256'];j=json.loads((r/'Verification/evidence'/f'{name}-live/timestamps.json').read_text(encoding='utf-8-sig'));wraps=[b['elapsed'] for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];assert len(wraps)>=2
for number,frame,source_frame in [(22,40,39),(23,245,39),(24,450,40)]:assert d[f'{name}-frame-{frame}.png']==d[f'text-bg-{number}-frame-{source_frame}.png']
blocks=[]
for a,b in [(1,205),(206,410),(411,615)]:
 sig={d[name+'-live\\'+v['file']] for v in j if a<=int(v['nativeCounter'])<=b};assert len(sig)>10;blocks.append({'range':[a,b],'distinct_patterns':len(sig)})
rec['inspection']='PASS: one615-frame native timeline, three automatic text/background blocks, two recorded restarts'
before=json.loads((r/'Verification/Text-Addition-Before.json').read_text());assert all(hashlib.sha256((r/p).read_bytes()).hexdigest()==h for p,h in before.items())
(r/'Verification/application-tests.json').write_text(json.dumps(tests,indent=2));result={'status':'PASS','date':'2026-10-29','scope':'Native frame-based coordinated changes. Stepped background/foreground phases, not live reactive layers or continuous per-frame fades.','effects':out,'sampler':{'file':rec['file'],'frames':615,'status':'PASS','observed_cycle_s':wraps[1]-wraps[0],'wrap_times_s':wraps,'blocks':blocks,'SHA256':rec['SHA256']},'existing_sources_unchanged':len(before)};(r/'Verification/Text-Background-Review.json').write_text(json.dumps(result,indent=2));print('Three text/background designs and automatic sampler PASS; preserved',len(before),'existing sources')
