import native_ui as n,time,subprocess,json,sys
from ui_extra import open_stopped,stop
R=n.ROOT

def seek(frame):
 n.seek(frame);n.key(13);n.key(9);time.sleep(.25)

def verify(filename,prefix,seconds=12,frames=(3,18,32,46,59,72,85,98)):
 open_stopped(R/'baseline/01-Static-Cyan-White.yme');open_stopped(R/filename)
 n.click(213,14);n.click(281,14);n.click(213,14);n.screenshot(prefix+'-sculpt');n.click(281,14);n.click(111,100)
 for frame in frames:seek(frame);n.screenshot(prefix+'-frame-'+str(frame))
 subprocess.run([sys.executable,str(R/'play.py'),prefix+'-live',str(seconds)],check=True)
 n.log('verified-reopened-program',file=filename,prefix=prefix,seconds=seconds,samples=list(frames))

if __name__=='__main__':verify(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 12)
