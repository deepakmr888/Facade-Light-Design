import native_ui as n,time
for row in range(4):
 n.click(120,210+16*row);n.focus(n.MAIN);n.u.keybd_event(17,0,0,0)
 for col in range(1 if row==0 else 0,40):
  n.u.SetCursorPos(578+col*10,372+row*10);time.sleep(.015);n.u.mouse_event(2,0,0,0,0);time.sleep(.015);n.u.mouse_event(4,0,0,0,0);time.sleep(.025)
 n.u.keybd_event(17,0,2,0);n.log('native-add-row',logical_row=row+1,columns=40,method='Ctrl+click native Sculpt grid, left to right');n.screenshot('row-'+str(row+1)+'-added');print('Added row',row+1,flush=True)
n.edit(n.MAIN,38,1020,40);n.edit(n.MAIN,105,1020,4);n.click(218,1020);n.screenshot('mapping-40x4-first');n.save_as('Base-Mapping/Ascentech-40x4-Base.yme');n.open_project(n.ROOT/'Base-Mapping/Ascentech-40x4-Base.yme');n.click(213,14);n.screenshot('mapping-reopened')
