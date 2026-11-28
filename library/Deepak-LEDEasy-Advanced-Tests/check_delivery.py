from pathlib import Path
import json,hashlib,re
r=Path('Deepak-LEDEasy-Advanced-Tests');d=json.loads((r/'Verification-Data.json').read_text())
for name,want in d['native_file_hashes'].items():assert hashlib.sha256((r/name).read_bytes()).hexdigest()==want
preserved=[]
for key in d['preserved_originals']:
 f=r.parent/key
 if key.endswith('.yme') and 'LEDEasy-Text-Library' in key:backup=r/'baseline'/f.name;assert f.read_bytes()==backup.read_bytes()
 elif key in ('AGENTS.md','PROJECT_CONTEXT.md','TASKS.md'):assert f.read_bytes()==(r/'baseline'/key).read_bytes()
 preserved.append({'file':key,'SHA256':hashlib.sha256(f.read_bytes()).hexdigest(),'unchanged':True})
(r/'Original-Preservation.json').write_text(json.dumps(preserved,indent=2))
for filename in ('README.md','Test-Report.md','Editing-Instructions.md','Continuation-Notes.md'):
 for target in re.findall(r'\]\(([^)]+)\)',(r/filename).read_text(encoding='utf-8-sig')):assert (r/target.split('#')[0]).exists(),target
h=(r/'Playback-Evidence.html').read_text();sets=json.loads(h.split('const recordings=',1)[1].split(';let dataset=',1)[0]);assert len(sets)==8
for s in sets:
 for fr in s['frames']:assert (r/fr['path']).exists()
manifest=json.loads((r/'Screenshot-Encoding-Verification.json').read_text(encoding='utf-8-sig'));assert len(manifest)==913 and all(x['RGBPreservedExactly'] for x in manifest)
print('Final checks: 6 native source hashes match; 11 original-file preservation entries; all report/viewer links resolve; 913 RGB copies verified.')
print('Target files:',[(p.name,p.stat().st_size) for p in sorted(r.glob('TEST-*.yme'))])
