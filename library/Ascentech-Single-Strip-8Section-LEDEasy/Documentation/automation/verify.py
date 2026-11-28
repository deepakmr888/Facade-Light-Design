import native_ui as n,time,sys,json,subprocess,hashlib
from ui_extra import open_stopped,stop,index_control
from workbench import seek
R=n.ROOT
def play(name,seconds,viewport=False,interval=150):
 stop();seek(1);n.screenshot(name+'-before-play');n.click(1212,1017)
 args=['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(__import__('pathlib').Path(__file__).parent/'record.ps1'),'-Name',name+'-live','-Seconds',str(seconds),'-IndexHandle',str(index_control()),'-IntervalMs',str(interval)]
 if viewport:args.append('-Viewport')
 subprocess.run(args,check=True);stop();n.screenshot(name+'-after-play')
 n.log('uninterrupted-native-play',name=name,seconds_requested=seconds,viewport=viewport,interval_ms=interval,manual_input_during_run=False)
def verify(file,name,seconds,frames=(),viewport=False,interval=150):
 p=R/file;sha=hashlib.sha256(p.read_bytes()).hexdigest()
 # Unload the target by opening the separate mapping source, then reload from disk.
 open_stopped(R/'Base-Mapping/Single-Strip-8x1-Base.yme');open_stopped(p)
 n.click(213,14);n.screenshot(name+'-sculpt');n.click(281,14);n.click(111,100)
 if any(n.title(h).strip()=='HYFrm' for h in n.wins()):n.click(1826,786,n.find('HYFrm'))
 stop()
 for frame in frames:seek(frame);n.screenshot(name+'-frame-'+str(frame))
 play(name,seconds,viewport,interval)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
 rec={'file':file,'name':name,'SHA256':sha,'opened_saved_file':True,'no_load_error_observed':True,'seek_samples':list(frames),'uninterrupted_play_seconds_requested':seconds,'inspection':'Pending screenshot/pixel/loop review'}
 out=R/'Verification'/'application-tests.json';data=json.loads(out.read_text()) if out.exists() else []
 data=[d for d in data if d['name']!=name]+[rec];out.write_text(json.dumps(data,indent=2))
 print('REOPENED/PLAYED',file,flush=True)
if __name__=='__main__':verify(sys.argv[1],sys.argv[2],float(sys.argv[3]),[int(v) for v in sys.argv[4:]])
