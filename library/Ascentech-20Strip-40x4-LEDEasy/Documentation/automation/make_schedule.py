import csv,json
from pathlib import Path
r=Path('Ascentech-20Strip-40x4-LEDEasy');rows=[]
for row in range(4):
 for col in range(40):
  strip=row*5+col//8+1;section=col%8+1;led=(strip-1)*48+(section-1)*6+1
  rows.append({'logical_pixel_id':row*40+col+1,'display_row_top_to_bottom':row+1,'display_column_left_to_right':col+1,'strip_id':f'S{strip:02}','strip_in_row':col//8+1,'section_in_strip':section,'logical_section_placeholder':row+1,'section_local_index':col+1,'x_centre_m_derived_from_brief':(col+.5)/8,'y_m':'UNDEFINED','physical_LED_first':led,'physical_LED_last':led+5})
assert len(rows)==160 and len({(v['display_row_top_to_bottom'],v['display_column_left_to_right']) for v in rows})==160
assert {v['strip_id'] for v in rows}=={f'S{i:02}' for i in range(1,21)}
with (r/'Documentation/Logical-Pixel-and-Strip-Schedule.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
(r/'Documentation/Physical-Assumptions.json').write_text(json.dumps({'provided_by_user':{'strips':20,'strip_length_m':1,'physical_LEDs_per_strip':48,'logical_sections_per_strip':8,'physical_LEDs_per_section':6,'rows':4,'strips_per_row':5},'derived':{'logical_matrix':[40,4],'logical_pixels':160,'physical_LEDs':960,'installed_length_m':20,'row_width_m':5,'logical_section_width_m':.125},'unverified':['vertical row spacing','controller model','physical port assignment/capacity','IC protocol','power/current/injection','RGB versus RGBW'],'native_mapping':'Four virtual logical port sections of40, left-to-right; not a physical controller proposal.'},indent=2))
