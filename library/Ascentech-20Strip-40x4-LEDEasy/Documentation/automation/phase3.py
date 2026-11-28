from workbench import *
from sequence import copy_frames,paste
from verify import verify
import hashlib,json
info=json.loads((R/'Verification/Phase-2-Gate.json').read_text());assert info['status']=='PASS';effects=info['effects'];dest='Mixed-Shows/Ascentech-Mixed-Show-01.yme'
open_stopped(R/effects['D']['file']);n.clear_area();n.save_as(dest)
for label in ['C','B','A']:
 e=effects[label];open_stopped(R/e['file']);copy_frames(1,e['frames_observed']);open_stopped(R/dest);paste(1);n.save_as(dest);print('Prepended core',label,flush=True)
for e in effects.values():assert hashlib.sha256((R/e['file']).read_bytes()).hexdigest()==e['SHA256']
verify(dest,'mixed-01',50,[20,60,118,122,150,178,198,202,240,280,340,345,350,375,410,450,465])
