import native_ui as n,time
for p in ('03','04','06'):
 f=next((n.ROOT/'programs').glob(p+'*.yme'));n.open_project(f);n.click(213,14);time.sleep(.5);n.u.RedrawWindow(n.MAIN,0,0,0x185);time.sleep(.5);n.screenshot('verify-'+p+'-mapping')
n.click(281,14);n.click(111,100);n.seek(50)
