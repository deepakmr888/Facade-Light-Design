from pathlib import Path
import json
r=Path(__file__).parent
sets=[]
for label,folder in [('Automatic mixed show','test01-final-live'),('Ocean','ocean-live'),('Stars','sparkle-live'),('Gradient','gradient-live'),('Scrolling over Ocean','scroll-background-live'),('Foreground colour edit','foreground-edit-live'),('Background dim edit','background-dim-live'),('Premium combined show','premium-live')]:
 p=r/'evidence'/folder/'timestamps.json'
 if p.exists():
  frames=json.loads(p.read_text(encoding='utf-8-sig'))
  for f in frames:
   f['path']='evidence-rgb/'+folder+'/'+f['file'];assert (r/f['path']).exists()
  sets.append({'label':label,'frames':frames})
html='''<!doctype html><meta charset="utf-8"><title>Actual LEDEasy playback evidence</title>
<style>body{font:16px system-ui;background:#111;color:#eee;margin:24px}img{display:block;max-width:100%;height:auto;border:1px solid #555;margin-top:16px}button,select,input{font:inherit;margin:6px}input{width:45%}</style>
<h1>Recorded LEDEasy screen captures</h1><p>These are actual screen captures from uninterrupted LEDEasy playback, displayed as opaque RGB copies with every captured colour value preserved, sampled at approximately2.4 screenshots/second. This viewer displays the captured images at their recorded times. It does not render or simulate an LED effect. Open the YME in LEDEasy for native playback.</p><p>The native frame counter in the images and the captured counter reading below provide loop evidence. Counter reads occur just after the screenshot, so may differ by a frame. These recordings do not certify25fps presentation smoothness.</p>
<select id="show"></select><button id="toggle">Play recording</button><button id="reset">Reset</button><input id="seek" type="range" min="0" step="0.01"><span id="info"></span><img id="shot" alt="Actual LEDEasy screenshot">
<script>const recordings=DATA;let dataset=0,time=0,playing=false,last=0;const select=document.querySelector('#show'),slider=document.querySelector('#seek'),img=document.querySelector('#shot'),info=document.querySelector('#info');recordings.forEach((d,i)=>{let o=document.createElement('option');o.value=i;o.textContent=d.label;select.append(o)});function paint(){const f=recordings[dataset].frames;slider.max=f.at(-1).elapsed;slider.value=time;let frame=f[0];for(const candidate of f){if(candidate.elapsed>time)break;frame=candidate}if(img.getAttribute('src')!==frame.path)img.src=frame.path;info.textContent=time.toFixed(2)+'s; captured native counter '+frame.frame}select.onchange=()=>{dataset=+select.value;time=0;paint()};slider.oninput=()=>{time=+slider.value;paint()};document.querySelector('#toggle').onclick=()=>{playing=!playing;document.querySelector('#toggle').textContent=playing?'Pause recording':'Play recording';last=performance.now()};document.querySelector('#reset').onclick=()=>{time=0;paint()};function tick(now){if(playing){time+=(now-last)/1000;if(time>recordings[dataset].frames.at(-1).elapsed){playing=false;document.querySelector('#toggle').textContent='Play recording'}paint()}last=now;requestAnimationFrame(tick)}paint();requestAnimationFrame(tick);</script>'''.replace('DATA',json.dumps(sets))
(r/'Playback-Evidence.html').write_text(html,encoding='utf-8')
print('Evidence viewer:',len(sets),'recordings')



