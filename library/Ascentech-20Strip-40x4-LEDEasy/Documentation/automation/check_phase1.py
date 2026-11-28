import json,hashlib
from pathlib import Path
r=Path('Ascentech-20Strip-40x4-LEDEasy');d=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'))
def lit(k):return {i for i in range(160) if d[k][i*6:i*6+6]!='000000'}
for row,f in enumerate([10,30,50,70]):assert lit(f'map-rows-frame-{f}.png')==set(range(row*40,(row+1)*40))
assert lit('map-rows-frame-90.png')==set(range(160))
groups=[]
for g in range(20):
 row,s=divmod(g,5);expected={row*40+s*8+i for i in range(8)};actual=lit(f'map-strips-frame-{5+g*10}.png');assert actual==expected,(g,actual,expected);groups.append({'strip':f'S{g+1:02}','row':row+1,'columns':[s*8+1,s*8+8],'observed_lit_pixels':len(actual)})
assert len(set().union(*(lit(f'map-strips-frame-{5+g*10}.png') for g in range(20))))==160
seen=set();samples=0
for k in d:
 if k.startswith('map-moving-live'):
  a=lit(k);assert len(a)==1 and max(a)<40,(k,a);seen|=a;samples+=1
assert seen==set(range(40))
loops={}
for name in ['map-rows','map-moving','map-strips']:
 a=json.loads((r/'Verification/evidence'/f'{name}-live'/'timestamps.json').read_text(encoding='utf-8-sig'));wraps=[{'from':p['nativeCounter'],'to':q['nativeCounter'],'elapsed_s':q['elapsed']} for p,q in zip(a,a[1:]) if int(q['nativeCounter'])<int(p['nativeCounter'])];assert wraps;loops[name]={'captures':len(a),'wraps':wraps}
old=json.loads((r/'Verification/deepak-before.json').read_text(encoding='utf-8-sig'))
for f in old:assert hashlib.sha256(Path(f['Path']).read_bytes()).hexdigest().upper()==f['Hash']
result={'status':'PASS','matrix':[40,4],'native_sculpt_total':160,'native_logical_port_counts':[40,40,40,40],'row_sequence_and_all_test':'PASS','strip_group_tests':groups,'strip_coverage_unique_logical_cells':160,'duplicate_expected_cells':0,'missing_expected_cells':0,'moving_pixel_live_samples':samples,'moving_pixel_columns_observed':sorted(x+1 for x in seen),'loops':loops,'Deepak_files_unchanged':len(old),'scope':'Native Sculpt counts and geometry, native saved/reopened Design frame diagnostics and pixel reading of actual screenshots; CSV derived from UI authoring parameters. No controller/hardware address decode or physical test.'}
(r/'Verification/Phase-1-Gate.json').write_text(json.dumps(result,indent=2));print('PHASE 1 PASS:',samples,'live single-pixel samples; all40 columns;20 groups cover160 unique cells; all3 diagnostic loops; preserved',len(old),'Deepak YME files')
