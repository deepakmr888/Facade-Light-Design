"""Inspect native SD export in an isolated workspace copy; never use a physical card."""
from pathlib import Path
import ctypes as c
import hashlib
import json
import shutil
import sys
import time

ROOT=Path(__file__).resolve().parent
APP=ROOT.parent/'LED-Daily-Text-App'
sys.path.insert(0,str(APP))
import worker
import native_ui as n

for name in ('evidence','baseline'):(ROOT/name).mkdir(exist_ok=True)
n.ROOT=ROOT
source=APP/'outputs/native-v3-20261103-155531/Animation.yme'
target=ROOT/'Inspection-Copy.yme'
assert not target.exists()
shutil.copy2(source,target)
assert hashlib.sha256(source.read_bytes()).digest()==hashlib.sha256(target.read_bytes()).digest()
worker.attach()
n.save_as('Session-Before-Inspection.yme')
worker.stopped_open(target)
n.click(362,15)
n.click(774,76)
time.sleep(.3)
records=[]
for h in n.wins():
 children=[]
 for ch in n.wins(h):
  cl=c.create_unicode_buffer(100);n.u.GetClassNameW(ch,cl,100)
  r=worker.w.RECT();n.u.GetWindowRect(ch,c.byref(r))
  children.append(dict(handle=ch,cls=cl.value,text=n.title(ch),rect=[r.left,r.top,r.right,r.bottom]))
 records.append(dict(handle=h,title=n.title(h),children=children))
(ROOT/'evidence/native-dialog.json').write_text(json.dumps(records,indent=2))
worker.capture('native-sd-dialog')
print(json.dumps(records,indent=2))
