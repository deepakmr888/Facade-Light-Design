"""Fixed-board settings shared by the desktop UI and native authoring bridge."""
from pathlib import Path
import re,json
ROOT=Path(__file__).resolve().parent
LIBRARY=ROOT.parent/'LED-Board-12x10-LEDEasy-20261102'
COLOURS={'Red':(255,0,0),'Cyan':(0,230,255),'Gold':(255,180,35),'White':(230,230,230)}
PATTERNS=('Scroll left','Scroll right','Bounce','Wave glide','Step & pause','Typewriter','Readable pages')
BACKGROUNDS=('Animated with pattern','Solid colour','Black')
EXPORT_MODES=('Controller + LEDEasy design','Controller program only')
TEXT_COLOUR_CORRECTIONS=('Standard RGB','Swap green/blue on text')
FLOWS={'Text only':None,
 'White columns right':'01-White-Columns-Right.yme',
 'Cyan columns left':'02-Cyan-Columns-Left.yme',
 'Blue waterfall':'03-Blue-Waterfall-Down.yme',
 'Gold rows up':'04-Gold-Rows-Up.yme',
 'Diagonal rainbow':'05-Diagonal-Rainbow.yme',
 'Cyan comet':'06-Cyan-Comet.yme',
 'Symmetric waves':'07-Symmetric-Waves.yme',
 'Gentle breathing':'08-Gentle-Breathing.yme'}
def normalise(data):
 text=' '.join(str(data.get('text','')).split())
 if not text:raise ValueError('Enter a message first.')
 if len(text)>120:raise ValueError('Use up to 120 characters per message.')
 if any(not 32<=ord(c)<=126 for c in text):raise ValueError('This version supports English letters, numbers and basic punctuation.')
 if data.get('uppercase',True):text=text.upper()
 colour=data.get('colour','#00e6ff');flow=data.get('flow','Text only')
 if colour in COLOURS:colour='#%02x%02x%02x'%COLOURS[colour]
 if not re.fullmatch(r'#[0-9a-fA-F]{6}',str(colour)):raise ValueError('Choose a text colour using the colour window.')
 background_colour=data.get('background_colour','#153d66')
 if not re.fullmatch(r'#[0-9a-fA-F]{6}',str(background_colour)):raise ValueError('Choose a valid background colour.')
 pattern=data.get('pattern','Scroll left');background=data.get('background','Animated with pattern')
 if pattern not in PATTERNS or background not in BACKGROUNDS:raise ValueError('Choose a listed running pattern and background.')
 try:speed=int(data.get('speed',10))
 except (ValueError,TypeError):raise ValueError('Choose a speed between 5 and 30.')
 if not 5<=speed<=30:raise ValueError('Choose a speed between 5 and 30.')
 export_mode=data.get('export_mode',EXPORT_MODES[0])
 if export_mode not in EXPORT_MODES:raise ValueError('Choose a listed output option.')
 correction=data.get('text_colour_correction',TEXT_COLOUR_CORRECTIONS[0])
 if correction not in TEXT_COLOUR_CORRECTIONS:raise ValueError('Choose a listed text colour correction.')
 return dict(text=text,colour=colour.lower(),pattern=pattern,background=background,background_colour=background_colour.lower(),speed=speed,uppercase=True,width=12,height=10,start='top-right',route='row-serpentine',font='Compact 3x9 capitals (wide glyphs where needed)',export_mode=export_mode,text_colour_correction=correction)
def address(x,y):return y*12+(12-x if y%2==0 else x+1)
def legacy_glyph_columns(text):
 glyphs=json.loads((ROOT/'glyphs.json').read_text())
 glyphs.update({'!':['00100']*5+['00000','00100'],'.':['00000']*6+['00100'],'-':['00000']*3+['11111']+['00000']*3,'?':['01110','10001','00001','00010','00100','00000','00100']})
 symbols={
  '"':['01010','01010','01010','00000','00000','00000','00000'],
  '#':['01010','11111','01010','01010','11111','01010','00000'],
  '$':['00100','01111','10100','01110','00101','11110','00100'],
  '%':['11001','11010','00100','01000','10110','00110','00000'],
  '&':['01100','10010','10100','01000','10101','10010','01101'],
  "'":['00100','00100','01000','00000','00000','00000','00000'],
  '(':['00010','00100','01000','01000','01000','00100','00010'],
  ')':['01000','00100','00010','00010','00010','00100','01000'],
  '*':['00000','10101','01110','11111','01110','10101','00000'],
  '+':['00000','00100','00100','11111','00100','00100','00000'],
  ',':['00000','00000','00000','00000','00100','00100','01000'],
  '/':['00001','00010','00010','00100','01000','01000','10000'],
  ':':['00000','00100','00100','00000','00100','00100','00000'],
  ';':['00000','00100','00100','00000','00100','00100','01000'],
  '<':['00010','00100','01000','10000','01000','00100','00010'],
  '=':['00000','00000','11111','00000','11111','00000','00000'],
  '>':['01000','00100','00010','00001','00010','00100','01000'],
  '@':['01110','10001','10111','10101','10111','10000','01110'],
  '[':['01110','01000','01000','01000','01000','01000','01110'],
  '\\':['10000','01000','01000','00100','00010','00010','00001'],
  ']':['01110','00010','00010','00010','00010','00010','01110'],
  '^':['00100','01010','10001','00000','00000','00000','00000'],
  '_':['00000','00000','00000','00000','00000','00000','11111'],
  '`':['01000','00100','00010','00000','00000','00000','00000'],
  '{':['00010','00100','00100','01000','00100','00100','00010'],
  '|':['00100']*7,
  '}':['01000','00100','00100','00010','00100','00100','01000'],
  '~':['00000','00000','01001','10110','00000','00000','00000']}
 glyphs.update(symbols)
 blank=['00000']*7;columns=[[0]*10 for _ in range(12)]
 for c in text.upper():
  g=glyphs.get(c,blank)
  for x in range(5):columns.append([0]+[int(g[y][x]) for y in range(7)]+[0,0])
  columns.append([0]*10)
 return columns+[[0]*10 for _ in range(12)]

def glyph_columns(text,padded=True):
 from compact_font import GLYPHS
 columns=[]
 for index,c in enumerate(text.upper()):
  if index:columns.append([0]*10)
  if c==' ':columns.extend([[0]*10 for _ in range(2)]);continue
  glyph=GLYPHS.get(c)
  if glyph:
   columns.extend([[int(row[x]) for row in glyph]+[0] for x in range(len(glyph[0]))])
  else:
   # Retain the existing punctuation library, stretching seven rows to nine.
   old=legacy_glyph_columns(c)[12:17]
   columns.extend([[col[1+y] for y in (0,1,1,2,3,4,5,5,6)]+[0] for col in old])
 return ([[0]*10 for _ in range(12)]+columns+[[0]*10 for _ in range(12)]) if padded else columns
