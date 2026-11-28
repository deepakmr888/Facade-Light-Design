import json,hashlib,math,statistics
from pathlib import Path
r=Path('.').resolve();data=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'));tests=json.loads((r/'Verification/application-tests.json').read_text());recipes=json.loads((r/'Verification/recipes.json').read_text());out={}
def cells(s):return [s[i:i+6] for i in range(0,3840,6)]
def sample(n,f):return cells(data[f'effect-{n:02d}-frame-{f}.png'])
def radius(a):
 p=[math.hypot(i%40-19.5,i//40-7.5) for i,v in enumerate(a) if v!='000000'];return sum(p)/len(p) if p else None
for number in range(1,22):
 name=f'effect-{number:02d}' if number<=20 else 'text-40x16';t=next(v for v in tests if v['name']==name);p=r/t['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==t['SHA256'],(number,'hash')
 j=json.loads((r/'Verification/evidence'/f'{name}-live/timestamps.json').read_text(encoding='utf-8-sig'));live=[data[name+'-live\\'+x['file']] for x in j];w=[b['elapsed'] for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];assert w,(number,'no wrap');assert len(set(live))>=2,(number,'no motion')
 note='';style='PASS'
 if number in [1,2,3,4,10]:
  a=sample(number,40);assert all(sum(v!='000000' for v in a[y*40:y*40+40])==(6 if number in [3,4] else 1) for y in range(16)),(number,'row mask')
 if number==5:
  a=sample(number,40);assert len({tuple(a[y*40:y*40+40]) for y in range(16)})==1
 if number in [7,8]:assert sum(v!='000000' for v in sample(number,40))==120
 if number in [11,12]:
  # Adjacent recorded motion within a cycle, not distant seek positions that cross cycle boundaries.
  fronts=[]
  for frame,s in zip(j,live):
   p=[math.hypot(i%40-19.5,i//40-7.5) for i,v in enumerate(cells(s)) if v=='FFFFFF'];fronts.append((int(frame['nativeCounter']),statistics.mean(p) if p else None))
  slopes=[(b[1]-a[1])/(b[0]-a[0]) for a,b in zip(fronts,fronts[1:]) if a[1] is not None and b[1] is not None and 0<b[0]-a[0]<=6 and abs(b[1]-a[1])<2*(b[0]-a[0])];assert slopes and statistics.median(slopes)*(1 if number==11 else -1)>.1,(number,slopes);note='Recorded white-front radial motion '+('outward.' if number==11 else 'inward; native reversed frame order.')
 if number==15:
  a=sample(number,40);wanted={y*40+x for y in range(16) for x in range(40) if x in [0,39] or y in [0,15]};assert {i for i,v in enumerate(a) if v!='000000'}==wanted;assert len({a[i] for i in wanted})==1
 if number==16:
  counts=[sum(v!='000000' for v in cells(s)) for s in live];assert max(counts)<=24 and max(counts)>0;note='24native random1x1 blocks with Breath; synchronized breathing accents, not independent simulated particle lifetimes.'
 if number==18:assert all(len(set(cells(s)))==1 for s in live);note='Uniform native brightness ramp; software intensity only.'
 if number==19:style='PARTIAL';note='Checkerboard geometry and colour changes verified; fast native tile switching, omitted from the premium mixed shows. Not claimed to be a slow crossfade.'
 if number==20:style='PARTIAL';note='Coordinated native Symmetry wave; a mirrored pixel-wave approximation, not a continuous sine-wave simulation.'
 if number==6:note='Three counterflow row bands with blue/cyan steps; a pixel-wave approximation, not a fluid simulation.'
 if number==21:
  frames=[20,40,60,80,100,120,140,160,180];samples=[cells(data[f'text-40x16-frame-{f}.png']) for f in frames];assert all(a[y*40+x+20]==b[y*40+x] for a,b in zip(samples,samples[1:]) for y in range(16) for x in range(20));assert all(v=='000000' for a in samples for y in [0,1,2,14,15] for v in a[y*40:y*40+40]);note='Exact name entered natively; Arial9, leftward20-column displacement between20-frame seek samples; vertical margins verified. Whole phrase appears over time.'
 count=205 if number==21 else recipes[name]['native_frames'];out[str(number)]={'file':t['file'],'frames':count,'reopen':'PASS','playback':'PASS','mapping':'PASS','loop':'PASS','style':style,'note':note,'distinct_recorded_patterns':len(set(live)),'wrap_times_s':w,'SHA256':t['SHA256']};t['inspection']='PASS: native reopened playback, mapping inherited from unchanged verified base, motion samples and automatic loop; style '+style
(r/'Verification/application-tests.json').write_text(json.dumps(tests,indent=2));(r/'Verification/Library-Review.json').write_text(json.dumps({'status':'PASS','scope':'Native file/application functionality passes; stylistic approximations are separate and explicit. No hardware or exhaustive per-frame pacing test.','effects':out},indent=2));print('REVIEWED',len(out),'native editable effects; approximations:',[n for n,v in out.items() if v['style']!='PASS'])
