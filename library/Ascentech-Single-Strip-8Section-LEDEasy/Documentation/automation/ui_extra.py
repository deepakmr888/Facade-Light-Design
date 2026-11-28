import native_ui as n,time
from ctypes import wintypes as w

def index_control():
 for ch in n.wins(n.MAIN):
  r=w.RECT();n.u.GetWindowRect(ch,n.c.byref(r));cl=n.c.create_unicode_buffer(80);n.u.GetClassNameW(ch,cl,80)
  if 'edit' in cl.value.lower() and r.left<=1360<r.right and r.top<=1013<r.bottom:return ch
 raise RuntimeError('index field not found')
def stop():
 h=index_control();a=n.title(h);time.sleep(.3)
 if n.title(h)!=a:n.click(1212,1017)
def open_stopped(path):n.open_project(path);stop()
if __name__=='__main__':
 n.click(1826,786,n.find('HYFrm'));stop();open_stopped(n.ROOT/'baseline/01-Static-Cyan-White.yme')
 from sequence import copy_frames
 copy_frames(1,100)
 n.delete_frames(1,None)
 n.click(348,75);h=n.find('HYFrm');n.click(1694,598,h);n.click(1550,475,h);n.edit(h,1845,742,100);n.screenshot('native-bg-setup');n.click(1627,786,h);n.click(1826,786,h);n.screenshot('native-bg-only')
 from sequence import paste
 paste(1,True);n.screenshot('native-cover-text-result')
