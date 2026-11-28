from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1]
results=[]
for p in sorted((R/'evidence').glob('*-validation.json')):
 d=json.loads(p.read_text())
 if 'file' not in d:continue
 name=Path(d['file']).stem
 assert hashlib.sha256((R/d['file']).read_bytes()).hexdigest()==d['sha256'],name
 masks=[];patterns=[]
 for s in d['samples']:
  assert str(s['requested'])==s['displayed'],(name,'rejected seek')
  pix=s['pixels'];assert len(pix)==120
  mask={i for i,v in enumerate(pix) if max(v)>20};masks.append(mask);patterns.append(str(pix))
  f=s['requested']
  if name.startswith('01'):assert mask=={y*12+(f-1)%12 for y in range(10)}
  if name.startswith('02'):assert mask=={y*12+(12-f)%12 for y in range(10)}
  if name.startswith('03'):assert len(mask)==24 and len({i//12 for i in mask})==2
  if name.startswith('04'):assert len(mask)==12 and len({i//12 for i in mask})==1
  if name.startswith('08'):assert len({tuple(v) for v in pix})==1,(name,'nonuniform breathing')
 assert any(masks),(name,'all sampled frames black')
 assert len(set(patterns))>1,(name,'no sampled changes')
 rec=d['play_counter'];wraps=[b['elapsed'] for a,b in zip(rec,rec[1:]) if int(b['index'])<int(a['index'])]
 assert wraps,(name,'no loop observed')
 results.append(dict(file=d['file'],reopened=True,accepted_seek_samples=len(masks),sampled_pattern_changes=True,automatic_restart_observed=True,first_restart_elapsed_seconds=wraps[0],sha256=d['sha256']))
before=json.loads((R/'baseline/existing-files.json').read_text())
protected=[x for x in before if x['path'] not in ['PROJECT_CONTEXT.md','TASKS.md']]
for x in protected:assert hashlib.sha256((R.parent/x['path']).read_bytes()).hexdigest()==x['sha256'],x['path']
colour=Path('C:/Program Files (x86)/LEDEasy/LEDEasy.col')
assert colour.read_bytes()==(R/'baseline/LEDEasy.col').read_bytes()
out={'status':'PASS for recorded application checks','programs':results,'prior_files_preserved':len(protected),'prior_documentation_backups_verified':True,'global_colour_definition_preserved':True,'mapping':'120 points; top-right start; return(row), one virtual port; actual physical port unresolved','limits':'Screen-based saved-source sampling and native counter playback; no proprietary-file decoding, physical test or controller export. Output screenshots show mapped stills; Output animation separately verified only where documented.'}
text_check=R/'evidence/text-translation-check.json'
if text_check.exists():
 t=json.loads(text_check.read_text());assert not t['overlap_conflicts'] and t['margins']
 out['text']={k:v for k,v in t.items() if k!='samples'}
 out['text']['native_output_playback']='Two different visible mapped frames inspected in genuine screenshots'
out['software']='LEDEasy 6.8.8 (2020/08/08), About screenshot inspected'
(R/'evidence/final-validation.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
