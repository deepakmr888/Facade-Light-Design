import json
from pathlib import Path
from collections import Counter
r=Path(__file__).parent;d=json.loads((r/'screen-pixels.json').read_text(encoding='utf-8-sig'))
def p(s):return [s[i:i+6] for i in range(0,len(s),6)]
ref=p(d['ocean-frame-3.png']);mask={i for i,c in enumerate(ref) if c in ('00EBFF','F5F5FF')}
for k,v in sorted(d.items()):
 if k.startswith('sparkle-frame'):
  cells=p(v);print(k,'text exact',all(cells[i]==ref[i] for i in mask),'starcells',[(i%96,i//96) for i,c in enumerate(cells) if c=='508296'],Counter(cells).most_common(4))
for name in ['test01-clean-live','ocean-live','gradient-live','sparkle-live']:
 j=json.loads((r/'evidence'/name/'timestamps.json').read_text(encoding='utf-8-sig'));print(name,'wraps',[(a['frame'],b['frame'],round(b['elapsed'],2)) for a,b in zip(j,j[1:]) if int(b['frame'])<int(a['frame'])])
