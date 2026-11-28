import json,base64
from pathlib import Path
R=Path(__file__).resolve().parents[1];data=json.loads((R/'reference-layouts.json').read_text())
for d in data:d['rgb']=base64.b64encode((R/'deliverables'/(d['name']+'-Rebuilt.rgb')).read_bytes()).decode()
template=(R/'scripts/comparison-template.html').read_text();(R/'Compare.html').write_text(template.replace('__PAYLOAD__',json.dumps(data,separators=(',',':'))),encoding='utf-8');print('Comparison artifact prepared')
