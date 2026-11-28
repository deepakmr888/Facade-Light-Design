import native_ui as n
n.click(213,14);n.click(281,14);n.click(213,14);n.screenshot('test01-sculpt');n.click(281,14);n.click(111,100)
for i in [124,125,126,224,225,226,344,345,346,444,445,446,544,545,546,644,645,646,700,740]:
 n.seek(i);n.screenshot('test01-seek-'+str(i))
n.click(690,72);n.screenshot('scene-controls')
