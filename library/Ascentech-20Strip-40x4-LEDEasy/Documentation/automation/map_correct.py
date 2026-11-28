import native_ui as n
for row in range(1,4):
 n.click(120,210+16*row);n.u.keybd_event(17,0,0,0);n.click(878,552+10*row);n.u.keybd_event(17,0,2,0)
 h=n.find('LineSizeFrm');n.edit(h,928,455,40);n.edit(h,928,484,1);n.click(935,519,h);n.click(877,595,h);n.screenshot('native-row-'+str(row+1));n.log('native-row-created',row=row+1,port=row+1,width=40,height=1,order='one-way(row), top-left',gesture='Add menu > one-way(row), Ctrl+click origin, LineSizeFrm dimensions, OK')
n.save_as('Base-Mapping/Ascentech-40x4-Base.yme');n.open_project(n.ROOT/'Base-Mapping/Ascentech-40x4-Base.yme');n.click(213,14);n.screenshot('mapping-final-reopened');n.click(281,14);n.click(111,100);n.screenshot('design-empty-40x4')
