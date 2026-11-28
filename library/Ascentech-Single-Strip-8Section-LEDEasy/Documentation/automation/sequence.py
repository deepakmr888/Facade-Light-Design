import native_ui as n,time
R=n.ROOT

def copy_frames(start,end,repeat=1):
 n.clear_area();n.click(32,60);h=n.find('frame copy');n.edit(h,890,516,end);n.edit(h,890,460,start);n.checked(h,759,595,repeat!=1)
 if repeat!=1:n.edit(h,930,597,repeat)
 n.click(1119,450,h)

def paste(start,cover=False,times=1,direction='original'):
 n.click(110,58);h=n.find('block paste');n.click(770,472 if cover else 433,h);n.edit(h,1050,435,start);n.edit(h,1050,466,times);n.click(761,{'original':534,'opposite':567,'horizontal':600,'vertical':633}[direction],h);n.click(1116,556,h);time.sleep(.3)
 n.log('native-block-paste',start=start,cover=cover,times=times,direction=direction)

if __name__=='__main__':
 h=n.find('block paste');n.click(1116,620,h)
 n.open_project(R/'baseline/06-Gentle-Neon-Pulse.yme');n.save_as('TEST-01-Automatic-Mixed-Show.yme')
 for source,end in [('05-Typewriter.yme',100),('03-Multicolour-Text.yme',100),('02-Right-to-Left-Scrolling.yme',220),('01-Static-Cyan-White.yme',100)]:
  n.open_project(R/'baseline'/source);copy_frames(1,end)
  n.open_project(R/'TEST-01-Automatic-Mixed-Show.yme');paste(1);n.save_as('TEST-01-Automatic-Mixed-Show.yme');print('Prepended',source,flush=True)
 copy_frames(1,1,25);paste(1);n.save_as('TEST-01-Automatic-Mixed-Show.yme')
 n.open_project(R/'TEST-01-Automatic-Mixed-Show.yme');n.seek(50);n.screenshot('test01-reopened-static')
