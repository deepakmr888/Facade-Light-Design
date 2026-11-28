"""Daily text launcher for the fixed 12x10 board. Standard-library Windows app."""
import tkinter as tk
from tkinter import ttk,messagebox,colorchooser
from pathlib import Path
import json,threading,queue,subprocess,sys,datetime,os,uuid
from model import ROOT,PATTERNS,BACKGROUNDS,EXPORT_MODES,TEXT_COLOUR_CORRECTIONS,normalise
from renderer import Animation

class App:
 def __init__(self,root):
  self.root=root;root.title('Daily LED Text • 12 × 10');root.geometry('1000x950+450+15');root.minsize(960,900)
  (ROOT/'outputs').mkdir(exist_ok=True)
  root.configure(bg='#101827');self.queue=queue.Queue();self.busy=False;self.last_folder=ROOT/'outputs';self.offset=0
  style=ttk.Style(root);style.theme_use('clam')
  style.configure('TFrame',background='#101827');style.configure('TLabel',background='#101827',foreground='#e5edf7',font=('Segoe UI',11))
  style.configure('TCheckbutton',background='#101827',foreground='#dbeafe',font=('Segoe UI',10))
  style.configure('TButton',font=('Segoe UI',11),padding=9);style.configure('TCombobox',padding=5)
  frame=ttk.Frame(root,padding=26);frame.pack(fill='both',expand=True)
  ttk.Label(frame,text='A new message. The same LED board.',font=('Segoe UI',23,'bold')).pack(anchor='w')
  ttk.Label(frame,text='12 columns × 10 rows  ·  Top-right input  ·  Existing directions retained',foreground='#94a9c2').pack(anchor='w',pady=(5,18))
  self.text=tk.StringVar(value='ASCENTECH');self.colour=tk.StringVar(value='#780000');self.pattern=tk.StringVar(value='Scroll left');self.background=tk.StringVar(value='Black');self.background_colour=tk.StringVar(value='#153d66');self.speed=tk.IntVar(value=10);self.upper=tk.BooleanVar(value=True);self.export_mode=tk.StringVar(value=EXPORT_MODES[0])
  self.text_colour_correction=tk.StringVar(value=TEXT_COLOUR_CORRECTIONS[0])
  ttk.Label(frame,text="Today's message").pack(anchor='w')
  self.entry=ttk.Entry(frame,textvariable=self.text,font=('Segoe UI',19));self.entry.pack(fill='x',pady=(6,7));self.entry.focus_set()
  ttk.Label(frame,text='Narrow, tall capitals based on the readable board test.',foreground='#94a9c2',font=('Segoe UI',9)).pack(anchor='w')
  options=ttk.Frame(frame);options.pack(fill='x',pady=13)
  for col,(label,var,values,width) in enumerate([('Running pattern',self.pattern,list(PATTERNS),23),('Background',self.background,list(BACKGROUNDS),25)]):
   ttk.Label(options,text=label).grid(row=0,column=col,sticky='w',padx=(0,20))
   box=ttk.Combobox(options,textvariable=var,values=values,state='readonly',width=width);box.grid(row=1,column=col,sticky='w',padx=(0,20),pady=5)
  colours=ttk.Frame(frame);colours.pack(fill='x',pady=(0,10))
  self.text_colour_button=tk.Button(colours,text='Text colour…',command=lambda:self.choose_colour(self.colour),bg=self.colour.get(),fg='#07111f',font=('Segoe UI',11),padx=15,pady=7);self.text_colour_button.pack(side='left')
  self.background_colour_button=tk.Button(colours,text='Background tint…',command=lambda:self.choose_colour(self.background_colour),bg=self.background_colour.get(),fg='white',font=('Segoe UI',11),padx=15,pady=7);self.background_colour_button.pack(side='left',padx=12)
  ttk.Label(colours,text='Preview FPS').pack(side='left',padx=(22,4))
  self.speed_slider=tk.Scale(colours,from_=5,to=30,resolution=1,orient='horizontal',variable=self.speed,length=280,bg='#101827',fg='#e5edf7',highlightthickness=0,troughcolor='#34465f',activebackground='#67e8f9',font=('Segoe UI',10));self.speed_slider.pack(side='left')
  self.capacity=tk.StringVar();self.explain=ttk.Label(frame,textvariable=self.capacity,foreground='#94a9c2',wraplength=850);self.explain.pack(anchor='w')
  self.canvas=tk.Canvas(frame,width=860,height=245,bg='#060d18',highlightthickness=1,highlightbackground='#334155');self.canvas.pack(fill='x',pady=(14,5))
  ttk.Label(frame,text='The same 100 RGB frames feed the preview, controller file and LEDEasy design.',foreground='#8da2ba',font=('Segoe UI',9)).pack(anchor='w')
  export_row=ttk.Frame(frame);export_row.pack(fill='x',pady=(10,0))
  ttk.Label(export_row,text='Create').pack(side='left',padx=(0,12))
  ttk.Combobox(export_row,textvariable=self.export_mode,values=EXPORT_MODES,state='readonly',width=34).pack(side='left')
  correction_row=ttk.Frame(frame);correction_row.pack(fill='x',pady=(7,0))
  ttk.Label(correction_row,text='Text colour correction').pack(side='left',padx=(0,12))
  ttk.Combobox(correction_row,textvariable=self.text_colour_correction,values=TEXT_COLOUR_CORRECTIONS,state='readonly',width=28).pack(side='left')
  ttk.Label(correction_row,text='LED text only; background preserved',foreground='#94a9c2',font=('Segoe UI',9)).pack(side='left',padx=10)
  actions=ttk.Frame(frame);actions.pack(fill='x',pady=15)
  self.generate_button=ttk.Button(actions,text='Generate files',command=self.generate);self.generate_button.pack(side='left')
  ttk.Button(actions,text='Open output folder',command=self.open_folder).pack(side='left',padx=9)
  ttk.Button(actions,text='Open last design',command=self.open_design).pack(side='left')
  ttk.Button(actions,text='Help',command=lambda:os.startfile(str(ROOT/'README.md'))).pack(side='right')
  self.status=tk.StringVar(value='Ready. LEDEasy will open when needed.');ttk.Label(frame,textvariable=self.status,wraplength=820).pack(anchor='w')
  ttk.Label(frame,text='Copy generated 01_1.led manually with controller power OFF. Keep 1903 / P-01.\nUse controller SPEED buttons for actual playback speed. The existing dark interval may remain.',foreground='#f4cf80',font=('Segoe UI',10)).pack(anchor='w',pady=(12,5))
  self.history=tk.StringVar(value='');ttk.Label(frame,textvariable=self.history,foreground='#94a9c2',wraplength=820,font=('Segoe UI',9)).pack(anchor='w',pady=4)
  for v in [self.text,self.colour,self.pattern,self.background,self.background_colour]:v.trace_add('write',lambda *_:self.reset_preview())
  self.reset_preview()
  root.protocol('WM_DELETE_WINDOW',self.close);self.tick();self.poll();self.refresh_history()
 def settings(self):return dict(text=self.text.get(),colour=self.colour.get(),pattern=self.pattern.get(),background=self.background.get(),background_colour=self.background_colour.get(),speed=self.speed.get(),uppercase=True,export_mode=self.export_mode.get(),text_colour_correction=self.text_colour_correction.get())
 def choose_colour(self,variable):
  _,value=colorchooser.askcolor(color=variable.get(),parent=self.root,title='Choose LED colour')
  if value:variable.set(value.lower())
 def reset_preview(self):
  self.offset=0;data=self.settings();data['text']=' '.join(data['text'].upper().split())
  try:
   if data['text']:data=normalise(data)
   self.animation=Animation(data)
   if data['pattern']=='Readable pages':self.capacity.set('Two complete letters held per page; text brightness capped and background dimmed. Up to 20 characters.')
   else:self.capacity.set(f'{self.animation.source_count}/100 positions used. Longer cycles must be shortened; no text is cut off.')
  except ValueError as e:self.animation=None;self.capacity.set(str(e))
  self.text_colour_button.configure(bg=self.colour.get(),fg='black' if sum(int(self.colour.get()[i:i+2],16) for i in (1,3,5))>380 else 'white')
  self.background_colour_button.configure(bg=self.background_colour.get())
 def tick(self):
  pixels=self.animation.frame(self.offset) if self.animation else [(0,0,0)]*120
  self.offset=(self.offset+1)%100
  self.canvas.delete('all');size=22;ox=350;oy=12
  for y in range(10):
   for x in range(12):
    colour='#%02x%02x%02x'%pixels[y*12+x];self.canvas.create_rectangle(ox+x*size,oy+y*size,ox+x*size+19,oy+y*size+19,fill=colour,outline='')
  self.canvas.create_text(ox+12*size+32,oy+10,text='← IN',fill='#f4cf80',anchor='w',font=('Segoe UI',9))
  self.canvas.create_text(25,65,text=self.pattern.get(),fill='#dbeafe',anchor='w',font=('Segoe UI',16,'bold'))
  self.canvas.create_text(25,100,text=self.background.get(),fill='#94a9c2',anchor='w',font=('Segoe UI',10))
  self.canvas.create_text(25,145,text='120 logical pixels\nOne unchanged wiring path',fill='#8da2ba',anchor='w',font=('Segoe UI',10))
  try:delay=round(1000/int(self.speed.get()))
  except ValueError:delay=100
  self.root.after(delay,self.tick)
 def generate(self):
  if self.busy:return
  try:data=normalise(self.settings());Animation(data)
  except ValueError as e:messagebox.showerror('Check your message',str(e));return
  token=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')+'-'+uuid.uuid4().hex[:6]
  requests=ROOT/'requests';requests.mkdir(exist_ok=True);request=requests/(token+'.json');request.write_text(json.dumps(data,indent=2))
  job=ROOT/'outputs'/token;self.busy=True;self.generate_button.configure(state='disabled');self.status.set('Preparing controller output'+(' and LEDEasy design. Let LEDEasy finish before using its controls.' if data['export_mode']==EXPORT_MODES[0] else '.'))
  if data['export_mode']==EXPORT_MODES[0]:self.root.after(450,self.root.iconify)
  def work():
   try:
    proc=subprocess.Popen([sys.executable.replace('pythonw.exe','python.exe'),str(ROOT/'worker.py'),str(request),str(job)],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8',errors='replace',creationflags=0x08000000)
    had_error=False
    for line in proc.stdout:
     try:
      event=json.loads(line);had_error=had_error or event.get('event')=='error';self.queue.put(event)
     except json.JSONDecodeError:pass
    errors=proc.stderr.read();code=proc.wait()
    if code and not had_error:self.queue.put({'event':'failed','folder':str(job),'message':errors[-1200:] or 'Generation stopped. Check the output folder and result.json for completed files.'})
   except Exception as e:self.queue.put({'event':'failed','message':str(e)})
  threading.Thread(target=work,daemon=True).start()
 def poll(self):
  try:
   while True:
    msg=self.queue.get_nowait();event=msg.get('event')
    if event=='progress':self.status.set(msg['message'])
    if event in ('done','error','failed'):
     self.busy=False;self.generate_button.configure(state='normal');self.root.deiconify();self.root.lift()
     if event=='done':self.last_folder=Path(msg['folder']);self.status.set(msg.get('message','Files saved.'));self.refresh_history()
     else:
      if msg.get('folder'):self.last_folder=Path(msg['folder'])
      self.status.set(msg.get('message','Generation stopped.'));messagebox.showerror('Generation needs attention',msg.get('message','Generation stopped.'))
  except queue.Empty:pass
  self.root.after(120,self.poll)
 def refresh_history(self):
  jobs=sorted((ROOT/'outputs').glob('*/result.json'),key=lambda p:p.stat().st_mtime)
  if jobs:
   d=json.loads(jobs[-1].read_text());self.last_folder=jobs[-1].parent;self.history.set('Last saved: '+d['request']['text']+'  ·  '+d['request'].get('pattern',d['request'].get('flow','Text')))
 def open_folder(self):os.startfile(str(self.last_folder))
 def open_design(self):
  project=self.last_folder/'Animation.yme'
  if project.exists():
   try:os.startfile(str(project))
   except OSError:messagebox.showinfo('Open LEDEasy design','Open this file from LEDEasy using File > Open:\n'+str(project))
  else:messagebox.showinfo('LEDEasy design','Choose Controller + LEDEasy design when generating to create Animation.yme.')
 def close(self):
  if self.busy:messagebox.showinfo('Still generating','Let the LEDEasy generation finish before closing this app.');return
  self.root.destroy()

if __name__=='__main__':
 root=tk.Tk();app=App(root);root.mainloop()
