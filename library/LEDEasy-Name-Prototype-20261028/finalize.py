import csv,hashlib,json,runpy,struct,zlib
from pathlib import Path
R=Path(__file__).parent; W=R.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest().upper()
prior=[]
for src in [W/'LEDEasy-Suruchi-Trial/baseline/prior-yme-hashes.json',W/'LEDEasy-Suruchi-Trial/evidence/native-file-hashes.json']:
    for rec in json.loads(src.read_text(encoding='utf-8-sig')):
        p=Path(rec['Path']);prior.append({'path':str(p),'matches_recorded_hash':sha(p)==rec['Hash'],'sha256':sha(p)})
assert all(x['matches_recorded_hash'] for x in prior)
assert sha(R/'Deepak-Scroll.yme')==sha(R/'baseline/Deepak-Scroll-before-fixed.yme')
rows=[]
for port in (1,2):
    for localrow in range(8):
        for col in range(96):
            rows.append({'logical_port':port,'ordinal_on_port':localrow*96+col+1,'column':col+1 if localrow%2==0 else 96-col,'row':(port-1)*8+localrow+1})
assert len({(r['column'],r['row']) for r in rows})==1536
assert {(r['column'],r['row']) for r in rows}=={(x,y) for x in range(1,97) for y in range(1,17)}
with (R/'Logical-Mapping-Review.csv').open('w',newline='') as f:
    cw=csv.DictWriter(f,fieldnames=list(rows[0]));cw.writeheader();cw.writerows(rows)
v=runpy.run_path(str(R/'validate-preview.py'));grid=v['grid'];png=v['png']
fs=[grid(R/'evidence/scroll-frames'/f'{i:03}.png') for i in range(219)]
fixed=grid(R/'evidence/fixed-frames/050.png')
# Actual text ribbon observed at the right edge as the native scroll advances.
ribbon=[[fs[i][y][95] for i in range(219)] for y in range(16)]
def image(path,pattern,scale=7):
    width=len(pattern[0])*scale;height=len(pattern)*scale
    raw=b''.join(b'\0'+b''.join((b'\xff\x00\x00' if a else b'\0\0\0')*scale for a in row) for row in pattern for _ in range(scale))
    def block(tag,b):return struct.pack('>I',len(b))+tag+b+struct.pack('>I',zlib.crc32(tag+b)&0xffffffff)
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+block(b'IHDR',struct.pack('>IIBBBBB',width,height,8,2,0,0,0))+block(b'IDAT',zlib.compress(raw))+block(b'IEND',b''))
image(R/'evidence/Observed-Scroll-Text.png',ribbon)
image(R/'evidence/Observed-Fixed-Text.png',fixed)
report={'software':'LEDEasy 6.8.8, About dialog verified (2020/08/08). EXE FileVersion 2.5.16.0 differs.','mapping':{'dimensions':[96,16],'total':1536,'ports':{'1':768,'2':768},'method':'Native Module Set, width96 height8, top-left, return(row), H/V space0; placed at X1/Y1 and X1/Y9 on selected ports.','audit_csv':'Derived review table from observed Module Set parameters, not a native export or controller file.','missing_expected_cells':0,'duplicate_expected_cells':0,'application_evidence':'Sculpt-Mapping-Final.png: reopened 96x16, total1536, port768+768, full nonoverlapping top/bottom serpentine rectangles; duplicate options unchecked.','limits':'No proprietary mapping-container decode, electrical test or actual hardware verification.'},'scroll':json.loads((R/'evidence/scroll-validation.json').read_text()),'fixed':json.loads((R/'evidence/fixed-validation.json').read_text()),'output_preview':'Both reopened sources show actual mapped text in Output playback; initial black views were not final results.','sources':{p.name:{'bytes':p.stat().st_size,'sha256':sha(p)} for p in R.glob('*.yme')},'prior_projects':prior,'preservation_limits':'Historical hashes verify nine prior LEDEasy files; no xLights/MADRIX projects opened or edited. Instruction/context baseline copied before work. LEDEasy automatically updated its existing INI recent-file preference during native saving; a pre-task INI copy was not captured, so global preferences are not claimed byte-identical.','no_hardware_export':True}
(R/'evidence/final-validation.json').write_text(json.dumps(report,indent=2))
recipe={'text':"Deepak's AI Workshop",'font':'Arial','size':9,'form':'normal','space':0,'colour':'#FF0000','position':0,'direction':'left','step':1,'repeat_count':1,'scroll_width_percent':100,'fixed_width_percent':70,'playback_speed':25,'native_scroll_timeline_label':220,'native_fixed_timeline_label':100,'editing':'YME contains editable native frames; do not assume it retains live text objects. Regenerate changed text through Effect Text. Fixed uses repetition of one fitted native text frame.'}
(R/'Text-Recipe.json').write_text(json.dumps(recipe,indent=2))
print(json.dumps({'prior_files_verified':len(prior),'mapping_cells':len(rows),'sources':report['sources']},indent=2))
