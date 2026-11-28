from pathlib import Path
import json,hashlib
r=Path(__file__).parent
raw=json.loads((r/'screen-pixels.json').read_text(encoding='utf-8-sig'))
def pix(key):
 s=raw[key];return [s[i:i+6] for i in range(0,len(s),6)]
def rgb(v):return tuple(int(v[i:i+2],16) for i in (0,2,4))
ref=pix('ocean-frame-3.png');mask={i for i,c in enumerate(ref) if c in ('00EBFF','F5F5FF')};background=set(range(1536))-mask
results={'scope':'Analysis of actual LEDEasy screen captures, not proprietary YME decoding','foreground_pixels':len(mask),'background_pixels':len(background),'stationary':{},'recordings':{},'native_file_hashes':{},'preserved_originals':{}}
for prefix in ('ocean','gradient','sparkle'):
 keys=sorted(k for k in raw if k.startswith(prefix+'-frame-'))
 checks=[]
 for k in keys:
  a=pix(k);checks.append({'screenshot':k,'foreground_identical':all(a[i]==ref[i] for i in mask),'illuminated_background_pixels':sum(a[i]!='000000' for i in background),'background_RGBs':sorted(set(a[i] for i in background))})
 assert checks and all(j['foreground_identical'] and j['illuminated_background_pixels']==1275 for j in checks)
 results['stationary'][prefix]={'checks':checks,'distinct_sampled_background_patterns':len({tuple(pix(k)[i] for i in sorted(background)) for k in keys})}
for prefix in ('foreground-edit','background-dim'):
 checks=[]
 for k in sorted(k for k in raw if k.startswith(prefix+'-frame-')):
  a=pix(k);o=pix(k.replace(prefix,'ocean'))
  if prefix=='foreground-edit':
   check={'screenshot':k,'background_unchanged':all(a[i]==o[i] for i in background),'cyan_pixels_recoloured':sum(a[i]=='DCF5FF' for i in mask),'white_pixels_retained':sum(a[i]=='F5F5FF' for i in mask)}
   assert check['background_unchanged'] and check['cyan_pixels_recoloured']==115 and check['white_pixels_retained']==146
  else:
   check={'screenshot':k,'text_unchanged':all(a[i]==o[i] for i in mask),'background_RGB_halved':all(rgb(a[i])==tuple(round(v*.5) for v in rgb(o[i])) for i in background)}
   assert check['text_unchanged'] and check['background_RGB_halved']
  checks.append(check)
 assert checks;results[prefix]=checks
a,b,c=(pix('scroll-background-frame-'+str(fr)+'.png') for fr in (95,96,97))
results['scroll_mask_shifts_left_one_column']=all((b[y*96+x]=='00EBFF')==(a[y*96+x+1]=='00EBFF') and (c[y*96+x]=='00EBFF')==(b[y*96+x+1]=='00EBFF') for y in range(16) for x in range(95))
assert results['scroll_mask_shifts_left_one_column']
results['scroll_samples']={}
for k in sorted(k for k in raw if k.startswith('scroll-background-frame-')):
 a=pix(k);nontext=[i for i,v in enumerate(a) if v!='00EBFF'];assert all(a[i]!='000000' for i in nontext)
 results['scroll_samples'][k]={'text_pixels':1536-len(nontext),'illuminated_nontext_pixels':len(nontext),'top_left_background_RGB':a[0]}
for folder in ('test01-final-live','ocean-live','gradient-live','sparkle-live','scroll-background-live','foreground-edit-live','background-dim-live','premium-live'):
 j=json.loads((r/'evidence'/folder/'timestamps.json').read_text(encoding='utf-8-sig'))
 wraps=[{'previous_counter':a['frame'],'counter':b['frame'],'elapsed_s':b['elapsed'],'image':b['file']} for a,b in zip(j,j[1:]) if int(b['frame'])<int(a['frame'])]
 assert wraps
 results['recordings'][folder]={'capture_count':len(j),'elapsed_first_to_last_s':j[-1]['elapsed']-j[0]['elapsed'],'wraps':wraps,'counter_read_timing':'Immediately after screen capture; may differ by a frame from image'}
for prefix,total,bounds in [('test01-final',620,[100,320,420,520,620]),('premium',620,[100,320,420,520,620])]:
 folder=prefix+'-live' if prefix!='premium' else 'premium-live';j=json.loads((r/'evidence'/folder/'timestamps.json').read_text(encoding='utf-8-sig'))
 groups=[[] for _ in bounds]
 for item in j:
  v=int(item['frame']);phase=next((i for i,bound in enumerate(bounds) if v<bound),len(bounds)-1);groups[phase].append(item)
 assert all(groups)
 results[prefix+'_automatic_phases']=[{'phase':i+1,'captured_samples':len(g),'example':g[len(g)//2]['file']} for i,g in enumerate(groups)]
 if prefix=='premium':
  sample_checks={}
  for k in sorted(k for k in raw if k.startswith('premium-frame-')):
   a=pix(k);text={i for i,v in enumerate(a) if max(rgb(v))>=160}
   sample_checks[k]={'bright_text_pixels':len(text),'nonblack_pixels':sum(v!='000000' for v in a),'bright_pixels_outside_fitted_text_mask':len(text-mask)}
  results['premium_sample_checks']=sample_checks
for f in r.glob('TEST-*.yme'):results['native_file_hashes'][f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
originals=list((r.parent/'LEDEasy-Text-Library-20261028-140958'/'programs').glob('*.yme'))
for f in originals:
 same=hashlib.sha256(f.read_bytes()).digest()==hashlib.sha256((r/'baseline'/f.name).read_bytes()).digest();assert same;results['preserved_originals'][str(f.relative_to(r.parent))]=same
expected={'Deepak-Fixed.yme':'C09C61D220604556767D2CFB79A9ECA7C3B302E820E0D14FE6C8D64CA0EC58C0','Deepak-Scroll.yme':'DFA5D1572AD738DB747C1FD3586FA45F32EFCEE5B9F151C6E156D231D5A17B09'}
for name,want in expected.items():
 f=r.parent/'LEDEasy-Name-Prototype-20261028'/name;same=hashlib.sha256(f.read_bytes()).hexdigest().upper()==want;assert same;results['preserved_originals'][str(f.relative_to(r.parent))]=same
for name in ('AGENTS.md','PROJECT_CONTEXT.md','TASKS.md'):
 same=(r.parent/name).read_bytes()==(r/'baseline'/name).read_bytes();assert same;results['preserved_originals'][name]=same
(r/'Verification-Data.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print('PASS: stationary foreground masks, illuminated changing backgrounds, selective edits, RTL shifts, all recording wraps, all original hashes')
print('Recordings:',{k:len(v['wraps']) for k,v in results['recordings'].items()})
print('Premium sample checks:',results['premium_sample_checks'])

