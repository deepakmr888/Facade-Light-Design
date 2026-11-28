import json
from pathlib import Path
r=Path(__file__).parent;d=json.loads((r/'verified-screen-pixels.json').read_text(encoding='utf-8-sig'))
def pix(k):
 s=d[k];return [s[i:i+6] for i in range(0,len(s),6)]
for k in sorted(d):
 if 'playing' in k:continue
 p=pix(k);a={i for i,c in enumerate(p) if c!='000000'}
 print(k,len(a),sorted({p[i] for i in a}))
a=pix('verify-02-frame-095');b=pix('verify-02-frame-096');c=pix('verify-02-frame-097')
print('RTL visible shift',all(b[y*96+x]==a[y*96+x+1] and c[y*96+x]==b[y*96+x+1] for y in range(16) for x in range(95)))
