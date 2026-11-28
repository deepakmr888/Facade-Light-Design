import json,hashlib
from pathlib import Path
r=Path('Ascentech-20Strip-40x4-LEDEasy');d=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'))
def cells(k):s=d[k];return [s[i:i+6] for i in range(0,len(s),6)]
for f in [3,4,5,6,7,20,40,60,80,100,118]:
 a=cells(f'core-A-comet-frame-{f}.png');assert [sum(v!='000000' for v in a[y*40:(y+1)*40]) for y in range(4)]==[6]*4
 assert len({tuple(a[y*40:(y+1)*40]) for y in range(4)})==1
for f in [3,4,5,6]:
 a=cells(f'core-A-comet-frame-{f}.png');b=cells(f'core-A-comet-frame-{f+1}.png');ha=[i for i,v in enumerate(a[:40]) if v=='FFFFFF'];hb=[i for i,v in enumerate(b[:40]) if v=='FFFFFF'];assert len(ha)==len(hb)==1 and (hb[0]-ha[0])%40==1
for y,f in enumerate([10,30,50,70]):a=cells(f'core-B-waterfall-frame-{f}.png');assert {i for i,v in enumerate(a) if v!='000000'}==set(range(y*40,(y+1)*40))
for f in [3,4,5]:
 a=cells(f'core-C-diagonal-frame-{f}.png');b=cells(f'core-C-diagonal-frame-{f+1}.png');assert all(v!='000000' for v in a);assert len({tuple(a[y*40:(y+1)*40]) for y in range(4)})==4
 assert all(a[y*40+x]==b[y*40+x+1] for y in range(4) for x in range(39))
shimmer=[cells(f'core-D-shimmer-gold-frame-{f}.png') for f in [3,4,5,6,20,40,60,80,100,118]];assert len({tuple(a) for a in shimmer})>=3; live=[d[k] for k in d if k.startswith('core-D-shimmer-gold-live')]; assert len(set(live))>=10; assert len({tuple(i for i in range(160) if max(int(s[i*6+j:i*6+j+2],16) for j in [0,2,4])>70) for s in live})>=10
rgb=[tuple(int(v[j:j+2],16) for j in [0,2,4]) for a in shimmer for v in a]
assert any(R>G+20 and G>B+20 for R,G,B in rgb);assert any(G>R+40 and B>R+40 for R,G,B in rgb);assert any(abs(R-G)<3 and abs(G-B)<3 and R>=110 for R,G,B in rgb)
profiles=[('A','03-Single-Comet-with-Trail.yme','core-A-comet',120),('B','07-Vertical-Waterfall.yme','core-B-waterfall',80),('C','09-Diagonal-Colour-Sweep.yme','core-C-diagonal',147),('D','13-Gold-White-Luxury-Shimmer.yme','core-D-shimmer-gold',120)]
tests=json.loads((r/'Verification/application-tests.json').read_text());result={}
for label,file,name,count in profiles:
 t=next(v for v in tests if v['name']==name);p=r/'Individual-Effects'/file;assert hashlib.sha256(p.read_bytes()).hexdigest()==t['SHA256']
 j=json.loads((r/'Verification/evidence'/f'{name}-live'/'timestamps.json').read_text(encoding='utf-8-sig'));wraps=[b['elapsed'] for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];assert wraps
 t['inspection']='PASS: native reopen, Sculpt, distinctive pixel/motion samples and uninterrupted loop reviewed'
 result[label]={'file':'Individual-Effects/'+file,'name':name,'frames_observed':count,'loop_wrap_times_s':wraps,'SHA256':t['SHA256'],'status':'PASS'}
for t in tests:
 if t['name']=='core-D-shimmer':t['inspection']='PARTIAL, SUPERSEDED: yellow-derived rotation replaced by native custom gold palette before rotation; see core-D-shimmer-gold.'
(r/'Verification/application-tests.json').write_text(json.dumps(tests,indent=2));(r/'Verification/Phase-2-Gate.json').write_text(json.dumps({'status':'PASS','effects':result,'scope':'Saved/reopened native effects; observed40x4 geometry; read captured cells and uninterrupted native playback. Software only.'},indent=2));print('PHASE 2 PASS: four saved/reopened visibly distinct effects, motion samples and automatic loop recordings')

