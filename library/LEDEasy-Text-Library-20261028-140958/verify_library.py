"""Reopen native programs and capture actual LEDEasy Design playback."""
import time,json,sys
from pathlib import Path
import native_ui as n
R=Path(__file__).parent
jobs=[
 ('01','01-Static-Cyan-White.yme',[1,50,98]),
 ('02','02-Right-to-Left-Scrolling.yme',[25,75,95,96,97,145,195,218]),
 ('03','03-Multicolour-Text.yme',[10,50,80]),
 ('04','04-Fade-In-Out.yme',[1,5,10,19,30,50,80,90,95,98]),
 ('05','05-Typewriter.yme',[1,10,26,34,38,46,58,70,78,90,98]),
 ('06','06-Gentle-Neon-Pulse.yme',[1,10,25,40,50,70,90,98])]
result=json.loads((R/'verification-performed.json').read_text()) if len(sys.argv)>1 and (R/'verification-performed.json').exists() else []
for prefix,name,frames in jobs:
 if len(sys.argv)>1 and prefix not in sys.argv[1:]:continue
 result=[item for item in result if item['program']!=name]
 n.open_project(R/'programs'/name);n.clear_area();time.sleep(.4)
 n.click(213,14);time.sleep(.4);n.u.RedrawWindow(n.MAIN,0,0,0x185);time.sleep(.3);n.screenshot('verify-'+prefix+'-mapping')
 n.click(281,14);n.click(111,100)
 for frame in frames:
  n.seek(frame);time.sleep(.4);n.screenshot(f'verify-{prefix}-frame-{frame:03}')
 n.click(1212,1017);started=time.monotonic()
 for i,delay in enumerate(([2,4,4] if prefix=='02' else [1.1,1.7,2.1])):
  time.sleep(delay);n.screenshot(f'verify-{prefix}-playing-{i+1}')
 elapsed=time.monotonic()-started;n.click(1212,1017)
 result.append({'program':name,'opened_existing_saved_file':True,'mapping_screenshot':'verify-'+prefix+'-mapping.png','seek_positions_requested':frames,'playback_elapsed_s':elapsed,'screenshots':'Direct LEDEasy screen captures, not independently generated previews','inspection_status':'Await image and pixel inspection'})
 (R/'verification-performed.json').write_text(json.dumps(result,indent=2))
 print('REOPENED/PLAYED',name,round(elapsed,2),flush=True)
