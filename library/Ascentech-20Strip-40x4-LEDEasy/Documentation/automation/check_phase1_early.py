import json
from pathlib import Path
r=Path('Ascentech-20Strip-40x4-LEDEasy');d=json.loads((r/'Verification/screen-pixels.json').read_text(encoding='utf-8-sig'))
def p(s):return [s[i:i+6] for i in range(0,len(s),6)]
for k in sorted(d):
 if k.startswith('map-moving-frame'):
  a=p(d[k]);print(k,[(i%40,i//40,v) for i,v in enumerate(a) if v!='000000'])
seen=set();bad=[]
for k,s in d.items():
 if k.startswith('map-moving-live'):
  lit=[i for i,v in enumerate(p(s)) if v!='000000']
  if len(lit)!=1 or lit[0]//40!=0:bad.append((k,lit))
  else:seen.add(lit[0]%40)
print('Moving live columns',len(seen),sorted(seen),'bad',bad[:5])
for name in ['map-rows','map-moving']:
 j=json.loads((r/'Verification/evidence'/f'{name}-live'/'timestamps.json').read_text(encoding='utf-8-sig'));wrap=[(a['nativeCounter'],b['nativeCounter'],round(b['elapsed'],3)) for a,b in zip(j,j[1:]) if int(b['nativeCounter'])<int(a['nativeCounter'])];print(name,'captures',len(j),'wraps',wrap)
