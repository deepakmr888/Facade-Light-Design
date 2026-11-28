"""Offline encoder for the owner's physically tested fixed100-frame T-8000ACC profile.

Not the incompatible native LEDMagic exporter. Never accesses removable media.
"""
from pathlib import Path
import hashlib
import json

ROOT=Path(__file__).resolve().parent
FRAME_BYTES=24576
FRAME_COUNT=100
TEMPLATE_SHA='25aaeecdc6e07e0749395327c7cbed83d9b769cc2552759c048c1d663a9662ba'
ADDITION=122
PERMUTATION=247

def node_at(index):
 y,x=divmod(index,12)
 return y*12+(11-x if y%2==0 else x)

def decode_board(encoded):
 planes=bytes((encoded[i^PERMUTATION]-ADDITION)&255 for i in range(FRAME_BYTES))
 if not set(planes)<={0,255}:raise ValueError('Controller outputs do not mirror each other.')
 if any(planes[120*24:]):raise ValueError('Unexpected data beyond the120-node board.')
 return [tuple(sum((planes[node_at(i)*24+c*8+b]&1)<<(7-b) for b in range(8)) for c in range(3)) for i in range(120)]

def encode_frame(pixels):
 if len(pixels)!=120:raise ValueError('A frame must contain exactly120 RGB nodes.')
 planes=bytearray(FRAME_BYTES)
 for i,color in enumerate(pixels):
  if len(color)!=3 or any(type(v) is not int or not 0<=v<=255 for v in color):raise ValueError('RGB values must be integers from0to255.')
  for c,value in enumerate(color):
   for b in range(8):planes[node_at(i)*24+c*8+b]=255 if value&(1<<(7-b)) else 0
 return bytes((planes[i^PERMUTATION]+ADDITION)&255 for i in range(FRAME_BYTES))

def controller_frame(animation,index):
 """Apply optional correction to the actual glyph mask; never transform backgrounds."""
 pixels=animation.frame(index)
 if animation.settings.get('text_colour_correction','Standard RGB')=='Swap green/blue on text':
  pixels=pixels.copy()
  for node in animation.text_mask(index):
   r,g,b=pixels[node];pixels[node]=(r,b,g)
 return pixels

def write_program(path,animation):
 path=Path(path)
 if path.exists():raise FileExistsError('A controller program already exists in this output folder.')
 template=(ROOT/'assets/controller-template.bin').read_bytes()
 if hashlib.sha256(template).hexdigest()!=TEMPLATE_SHA:raise ValueError('Controller template integrity check failed.')
 if animation.count!=FRAME_COUNT:raise ValueError('This controller profile requires exactly100frames.')
 header,trailer=template[:512],template[512:]
 assert len(trailer)==20480 and trailer==bytes(20480)
 assert int.from_bytes(header[12:14],'big')==FRAME_COUNT
 frames=[controller_frame(animation,i) for i in range(FRAME_COUNT)]
 output=header+b''.join(encode_frame(frame) for frame in frames)+trailer
 assert len(output)==2478592
 # Verify the exact data to be written, including all ports and unused nodes.
 for f,pixels in enumerate(frames):
  start=512+f*FRAME_BYTES
  if decode_board(output[start:start+FRAME_BYTES])!=pixels:raise ValueError('Controller frame verification failed.')
 with path.open('xb') as stream:stream.write(output)
 if path.read_bytes()!=output:raise OSError('Controller program readback failed.')
 return dict(file=str(path),sha256=hashlib.sha256(output).hexdigest(),bytes=len(output),frames=FRAME_COUNT,
             compared_node_ports=96000,all8outputs_mirrored=True,unused_nodes_black=True,
             original_header_timing_and_zero_trailer_preserved=True,
             text_colour_correction=animation.settings.get('text_colour_correction','Standard RGB'),
             correction_scope='Foreground text mask only; background wire data untouched',
             profile='Owner-tested T-8000ACC /1903 /120RGB /top-right row-serpentine',
             method='Derived offline encoder matching physically passed compact-scroll program',
             source_positions=animation.source_count,all_source_positions_retained=True,
             hardware_speed='Use the controller SPEED buttons; app FPS does not set its S-code.',
             loop_interval='Existing dark interval accepted; no seamless-loop change.')

def write_preview(path,animation):
 frames=[animation.frame(i) for i in range(animation.count)]
 html='''<!doctype html><meta charset="utf-8"><title>LED board preview</title>
<style>body{background:#111827;color:white;font:18px system-ui;max-width:900px;margin:30px auto}canvas{width:100%;background:black}button,input{margin:12px;font:inherit}</style>
<h1>12 × 10 program preview</h1><p>Exact logical RGB frames used in both exports. Physical sections are wider than these cells. The controller's dark interval is not simulated.</p>
<canvas id="c" width="720" height="500"></canvas><button id="play">Pause</button><input id="seek" type="range" min="0" max="99" value="0"><span id="frame"></span>
<script>const frames=FRAMES,ctx=document.querySelector('#c').getContext('2d'),seek=document.querySelector('#seek');let f=0,play=true;function draw(){ctx.fillStyle='#000';ctx.fillRect(0,0,720,500);frames[f].forEach((v,i)=>{ctx.fillStyle=`rgb(${v.join(',')})`;ctx.fillRect(i%12*60+2,Math.floor(i/12)*50+2,56,46)});seek.value=f;document.querySelector('#frame').textContent=(f+1)+'/100'}document.querySelector('#play').onclick=()=>{play=!play;document.querySelector('#play').textContent=play?'Pause':'Play'};seek.oninput=()=>{f=+seek.value;draw()};setInterval(()=>{if(play){f=(f+1)%100;draw()}},DELAY);draw();</script>'''
 Path(path).write_text(html.replace('FRAMES',json.dumps(frames,separators=(',',':'))).replace('DELAY',str(round(1000/animation.settings['speed']))),encoding='utf-8')
