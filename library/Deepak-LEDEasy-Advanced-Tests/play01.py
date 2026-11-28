import native_ui as n,time,subprocess
n.seek(1);n.click(1212,1017)
subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(n.ROOT/'record.ps1'),'-Name','test01-uninterrupted','-Seconds','32'],check=True)
n.click(1212,1017);n.log('uninterrupted-play',seconds=32,name='test01')
