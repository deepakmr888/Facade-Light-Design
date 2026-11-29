'use strict';
const duration = 56;
const output = document.querySelector('#picture');
const ctx = output.getContext('2d', {alpha:false});
const scene = document.createElement('canvas');
scene.width=1920; scene.height=1080;
const gl = scene.getContext('webgl', {alpha:false, antialias:true, preserveDrawingBuffer:true});
const error = document.querySelector('#errors');
const seek = document.querySelector('#seek');
const timer = document.querySelector('#time');
const playButton = document.querySelector('#play');
const renderToken = new URLSearchParams(location.search).get('render');
function submitRender(path,body){
  const query=new URLSearchParams({token:renderToken||''});
  return fetch(path+'?'+query,{method:'POST',body});
}
const front = 13.35;
const rear = -13.35;
const H = 6;
const saffron=[1,.25,.025], white=[.77,.88,1], green=[.018,1,.28];
const clamp=(n,a=0,b=1)=>Math.max(a,Math.min(b,n));
const smooth=(a,b,n)=>{const x=clamp((n-a)/(b-a));return x*x*(3-2*x);};
const mix=(a,b,t)=>a.map((x,i)=>x+(b[i]-x)*t);
const mul=(a,t)=>a.map(x=>x*t);
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const dot=(a,b)=>a.reduce((sum,x,i)=>sum+x*b[i],0);
const norm=a=>mul(a,1/Math.hypot(...a));
const faces=[];
function wall(id,area,a,b,y,h,washers,piers,floods,style,phase){
  faces.push({id,area,a,b,y,h,washers,piers,floods,style,phase,length:Math.hypot(b[0]-a[0],b[1]-a[1])});
}
wall('FG','Front',[-3.3,front],[3.3,front],0,H,4,6,4,'front',0);
const sides=[
  ['EF',[3.3,front],[3.3,4.15],10,8,2,'arch'],
  ['DE',[3.3,4.15],[11.4,4.15],8,3,2,'wing'],
  ['CD',[11.4,4.15],[11.4,.65],3,2,2,'plain'],
  ['BC',[11.4,.65],[15,.65],4,2,1,'wing'],
  ['AB',[15,.65],[15,rear],13,5,3,'wing']
];
for(const [i,[id,a,b,washers,piers,floods,style]] of sides.entries()){
  const p=.055+i*.043;
  wall('R-'+id,id==='EF'?'Arch Area':'Side Area',a,b,0,H,washers,piers,floods,style,p);
  wall('L-'+id,id==='EF'?'Arch Area':'Side Area',[-a[0],a[1]],[-b[0],b[1]],0,H,washers,piers,floods,style,1-p);
}
wall('BACK','Base Back',[15,rear],[-15,rear],0,H,30,15,2,'rear',.37);
const upperZ=-1.55, upperRear=-11.84;
wall('TOP-F','Roof Top',[-7.6,upperZ],[7.6,upperZ],H,4,18,4,2,'roof',.04);
wall('TOP-R','Roof Top',[7.6,upperZ],[8,upperRear],H,4,11,4,2,'roof',.23);
wall('TOP-B','Top Back',[8,upperRear],[-8,upperRear],H,4,16,8,2,'roof',.42);
wall('TOP-L','Roof Top',[-8,upperRear],[-7.6,upperZ],H,4,11,4,2,'roof',.76);
const fixtures=faces.flatMap(face=>Array.from({length:face.washers},(_,i)=>{
  const u=(i+.5)/face.washers;
  return {id:face.id+'-W'+String(i+1).padStart(2,'0'),face:face.id,area:face.area,row:1,position:u,offsetMetres:+(u*face.length).toFixed(3)};
}));
const labelTime=[[0,'Front'],[7,'Left-front'],[14,'Left'],[21,'Left-rear'],[28,'Back'],[35,'Right-rear'],[42,'Right'],[49,'Right-front'],[56,'Front']];
const cueInfo=[
  [0,10,'Tricolour Reveal'],
  [10,24,'Tricolour Ribbon'],
  [24,40,'Centred Sweep'],
  [40,56,'Tricolour Finale']
];
const cycle=(x)=>x-Math.floor(x);
function tri(x){
  const v=cycle(x)*3;
  const segment=Math.min(2,Math.floor(v));
  const palette=[saffron,white,green,saffron];
  return mix(palette[segment],palette[segment+1],smooth(.52,.98,v-segment));
}
function paint(face,u,t){
  const roof=face.y>0;
  const base=!roof;
  const x=face.a[0]+(face.b[0]-face.a[0])*u;
  const z=face.a[1]+(face.b[1]-face.a[1])*u;
  const path=face.phase+(u-.5)*face.length/110;
  const reveal=base ? mul(green,.51+.33*smooth(.4,4,t)) :
    mul(mix(roof?saffron:white,tri(.72+path*2),smooth(2,9,t)),.56+.25*smooth(2,8,t));
  const ribbon=base ? mix(mul(tri(path*2.6-t*.073+.18),.79),mul(green,.67),.09) :
    mul(tri(path*2.6-t*.073),.78);
  const band=Math.atan2(Math.abs(x),Math.abs(z)+3)/1.57;
  const wave=cycle(t*.127-band*.74);
  const pulse=Math.exp(-Math.pow((wave-.49)/.12,2));
  const sweep=mix(base?mul(tri(.64+band*1.45-t*.111),.76):mul(roof?saffron:tri(.33+band*1.8),.73),mul(white,.89),pulse*(base?.61:.82));
  const finalRun=base?mul(tri(path*2.2-t*.105+.17),.83):
    mul(tri(path*2.2-t*.105),.86);
  const held=mul(base?green:roof?saffron:mix(white,tri(path*1.8+.27),.42),.76);
  let colour=mix(reveal,ribbon,smooth(8.5,11.5,t));
  colour=mix(colour,sweep,smooth(22,26,t));
  colour=mix(colour,finalRun,smooth(38,42,t));
  return mix(colour,held,smooth(49,54,t));
}
function shader(type,source){
  const s=gl.createShader(type);gl.shaderSource(s,source);gl.compileShader(s);
  if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));
  return s;
}
function program(){
  const p=gl.createProgram();
  gl.attachShader(p,shader(gl.VERTEX_SHADER,`
    attribute vec3 aPosition; attribute vec2 aUV;
    uniform mat4 uMatrix;
    varying vec2 vUV; varying vec3 vWorld;
    void main(){vUV=aUV;vWorld=aPosition;gl_Position=uMatrix*vec4(aPosition,1.0);}
  `));
  gl.attachShader(p,shader(gl.FRAGMENT_SHADER,`
    precision mediump float;
    varying vec2 vUV; varying vec3 vWorld;
    uniform sampler2D uTexture;
    uniform float uKind,uWidth,uHeight,uTop,uPiers,uFloods;
    uniform vec3 uColor,uAccent;
    uniform float uWasherCount;
    uniform vec3 uWasherColor[30];
    uniform float uPierX[16];
    vec3 row(float x){
      vec3 sum=vec3(0.0); float weight=0.0;
      for(int i=0;i<30;i++){
        float n=float(i);
        if(n<uWasherCount){
          float d=x*uWasherCount-n-0.5;
          float w=exp(-1.85*d*d);
          sum+=w*uWasherColor[i];weight+=w;
        }
      }
      return sum/max(0.55,weight);
    }
    float roundedLight(vec2 uv, float n){
      float q=abs(fract(uv.x*n)-.5);
      return exp(-78.0*q*q);
    }
    float pierLight(vec2 uv){
      float cone=0.0;
      float width=.12+.30*uv.y;
      for(int i=0;i<16;i++){
        if(float(i)<uPiers){
          float d=(uv.x-uPierX[i])*uWidth/width;
          cone=max(cone,exp(-1.9*d*d));
        }
      }
      float throwHeight=1.0-smoothstep(.74,.97,uv.y);
      return cone*throwHeight*mix(.91,.42,uv.y);
    }
    void main(){
      vec4 tex=texture2D(uTexture,vUV);
      if(tex.a<.24)discard;
      vec3 stone=tex.rgb;
      vec3 color=uColor;
      if(uKind<.5){
        float y=vUV.y;
        vec3 light=row(vUV.x)*mix(1.01,.69,y);
        float accent=pierLight(vUV);
        float flood=roundedLight(vUV,max(1.0,uFloods))*(.09+.09*y)*step(.1,uFloods);
        float trimY=uTop>.5?.93:.95;
        float trimGlow=exp(-18.0*abs(y-trimY))*.115+exp(-28.0*abs(y-.83))*.065;
        vec3 trim=uTop>.5?vec3(1.0,.31,.06):vec3(.72,.85,1.0);
        color=stone*(vec3(.19,.21,.24)+light*1.22+uAccent*flood+trim*trimGlow);
        vec3 accentColor=mix(uAccent,vec3(1.0),.19);
        color=mix(color,stone*(accentColor*1.45+vec3(.25)),accent*.77);
      }else if(uKind<1.5){
        color=stone*uColor;
      }else if(uKind<2.5){
        color=uColor;
      }else if(uKind<3.5){
        vec2 p=vWorld.xz;
        float g=min(abs(fract(p.x*.62)-.5),abs(fract(p.y*.62)-.5));
        float grout=smoothstep(.002,.014,g);
        float n=fract(sin(dot(floor(p*.62),vec2(9.73,41.63)))*188.31);
        float shadow=clamp((length(p*vec2(.69,.84))-8.0)/13.0,.26,1.0);
        vec3 city=vec3(.11,.135,.164)*(shadow*(.70+.22*n)+.20*grout);
        float wash=exp(-.23*abs(abs(p.x)-15.8))*smoothstep(-15.0,-12.0,p.y)*(1.0-smoothstep(1.0,4.0,p.y));
        float nearFront=exp(-.27*abs(p.y-15.0))*exp(-.12*abs(p.x));
        color=mix(city+vec3(.010,.067,.047)*(wash+nearFront),vec3(.022,.037,.066),smoothstep(45.0,125.0,length(p)));
      }else{
        color=tex.rgb*uColor;
      }
      gl_FragColor=vec4(pow(clamp(color,0.0,1.0),vec3(.89)),1.0);
    }
  `));
  gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));
  return p;
}
const meshes=[];
let locations;
function texture(canvas){
  const t=gl.createTexture();
  gl.bindTexture(gl.TEXTURE_2D,t);
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,canvas);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  return t;
}
function tile(width,height){
  const c=document.createElement('canvas'); c.width=width;c.height=height;return c;
}
function random(seed){
  return ()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296;};
}
function rock(face){
  const c=tile(768,256), g=c.getContext('2d'), rng=random(Math.round(face.length*1000+face.phase*100));
  g.fillStyle='#756e63';g.fillRect(0,0,768,256);
  const courses=face.style==='roof'?13:19;
  const rh=256/courses;
  const stoneWidth=768/Math.max(5,face.length*1.85);
  for(let j=0;j<courses;j++){
    for(let i=-1;i*stoneWidth<768;i++){
      const tone=Math.floor(151+rng()*33);
      g.fillStyle='rgb('+tone+','+(tone-7)+','+(tone-14)+')';
      const x=i*stoneWidth+(j%2)*stoneWidth*.52;
      g.fillRect(x,j*rh+1,stoneWidth-1,rh-1);
      g.fillStyle='rgba(245,227,196,.22)';g.fillRect(x,j*rh+1,stoneWidth-1,1);
    }
  }
  for(let i=0;i<4200;i++){
    g.fillStyle=rng()<.5?'rgba(248,236,201,.10)':'rgba(18,14,13,.10)';
    g.fillRect(rng()*768,rng()*256,rng()*4+1,.8);
  }
  function aperture(x,y,w,h,arch=true){
    const trace=(margin)=>{
      g.beginPath();
      g.moveTo(x-margin,y+h+margin);g.lineTo(x-margin,y+h*.31);
      if(arch)g.bezierCurveTo(x-margin,y-margin,x+w+margin,y-margin,x+w+margin,y+h*.31);
      else {g.lineTo(x-margin,y-margin);g.lineTo(x+w+margin,y-margin);g.lineTo(x+w+margin,y+h*.31);}
      g.lineTo(x+w+margin,y+h+margin);g.closePath();
    };
    trace(6);g.fillStyle='#b3a28a';g.fill();
    trace(1);g.fillStyle='#201f23';g.fill();
    g.fillStyle='#3a3740';g.fillRect(x+3,y+h*.41,w-6,2.4);
    g.fillRect(x+w/2-.9,y+h*.41,1.8,h*.58);
    g.fillStyle='#8b8173';g.fillRect(x-4,y+h,w+8,2.5);
  }
  if(face.style==='front'){
    aperture(329,77,110,168);
    aperture(157,95,59,129);aperture(552,95,59,129);
    for(const k of [31,115,260,483,625,709]){
      g.fillStyle='#c4b8a5';g.fillRect(k,33,24,214);g.fillRect(k-4,34,32,5);g.fillRect(k-5,244,34,5);
      g.fillStyle='#928571';g.fillRect(k+22,39,3,204);
      for(let y=51;y<238;y+=11)g.fillRect(k,y,23,1.2);
    }
  }else if(face.style==='arch'){
    aperture(257,80,254,171);
    aperture(80,120,80,116); aperture(609,120,80,116);
  }else if(face.style==='roof'){
    g.fillStyle='#b0a28d';g.fillRect(0,15,768,50);
    const n=Math.max(5,Math.round(face.length*.75));
    for(let i=0;i<n;i++){
      const x=(i+.5)*768/n;
      g.beginPath();g.ellipse(x,42,Math.min(12,220/face.length),9,0,0,7);
      g.fillStyle='#29221e';g.fill();
    }
  }else{
    const n=Math.max(1,Math.round(face.length/3.2));
    for(let i=0;i<n;i++){
      const x=(i+.5)*768/n;
      const w=Math.min(75,275/n);
      aperture(x-w*.5,118,w,102,face.style==='rear'||i%3!==1);
      if(face.length>7)aperture(x-w*.35,63,w*.70,28,false);
    }
  }
  g.fillStyle='rgba(220,210,187,.35)';g.fillRect(0,17,768,7);g.fillRect(0,247,768,9);
  return texture(c);
}
let neutral;
function mesh(points,kind,color,tex=neutral,face=null,uv=null,source=null){
  const map=uv||[[0,0],[1,0],[1,1],[0,1]];
  const indices=points.length===3?[0,1,2]:[0,1,2,0,2,3];
  const data=new Float32Array(indices.flatMap(i=>[...points[i],...map[i]]));
  const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);
  meshes.push({buffer,length:indices.length,kind,color,tex,face,source});
}
function flat(x1,z1,x2,z2,y,kind,color){
  mesh([[x1,y,z1],[x2,y,z1],[x2,y,z2],[x1,y,z2]],kind,color);
}
function panel(a,b,y,h,kind,color,tex=neutral,face=null){
  mesh([[a[0],y,a[1]],[b[0],y,b[1]],[b[0],y+h,b[1]],[a[0],y+h,a[1]]],kind,color,tex,face);
}
function box(x1,z1,x2,z2,y,h,color){
  flat(x1,z1,x2,z2,y+h,1,color);
  const p=[[x1,z1],[x2,z1],[x2,z2],[x1,z2]];
  for(let i=0;i<4;i++)panel(p[i],p[(i+1)%4],y,h,1,mul(color,i%2?.76:.9));
}
function faceOffset(f,amount){
  let normal=norm([f.b[1]-f.a[1],0,f.a[0]-f.b[0]]);
  if(f.id==='FG'||f.id==='BACK'||f.id.startsWith('TOP-')||f.id.startsWith('R-'))normal=mul(normal,-1);
  return [[f.a[0]+normal[0]*amount,f.a[1]+normal[2]*amount],[f.b[0]+normal[0]*amount,f.b[1]+normal[2]*amount]];
}
function pierOffsets(face){
  return face.id==='FG'?[43/768,127/768,272/768,495/768,637/768,721/768]:
    Array.from({length:face.piers},(_,i)=>(i+.5)/face.piers);
}
function beam(a,b,width,color,source=null){
  const forward=norm(b.map((x,i)=>x-a[i]));
  const axis=Math.abs(forward[1])>.9?[0,0,1]:[0,1,0];
  const n=mul(norm(cross(forward,axis)),width/2), m=mul(norm(cross(forward,n)),width/2);
  for(const u of [n,m]){
    mesh([a.map((x,i)=>x-u[i]),b.map((x,i)=>x-u[i]),b.map((x,i)=>x+u[i]),a.map((x,i)=>x+u[i])],2,color,neutral,null,null,source);
  }
}
function sign(){
  const c=tile(512,128),g=c.getContext('2d');
  g.fillStyle='#5a1d0b';g.fillRect(6,9,500,110);
  g.lineWidth=4;g.strokeStyle='#ff9b43';g.strokeRect(6,9,500,110);
  g.font='800 76px system-ui';g.textAlign='center';g.textBaseline='middle';
  g.shadowColor='#ff6109';g.shadowBlur=15;g.fillStyle='#ffb05c';g.fillText('RSAOMI',256,66);
  const a=[-7.82,-9.3],b=[-7.65,-3.4];
  panel(a,b,10.35,1.34,4,[1,1,1],texture(c));
  beam([a[0],9.88,a[1]],[a[0],10.5,a[1]],.07,[.27,.24,.19]);
  beam([b[0],9.88,b[1]],[b[0],10.5,b[1]],.07,[.27,.24,.19]);
}
function architecture(){
  const c=tile(2,2),g=c.getContext('2d');g.fillStyle='white';g.fillRect(0,0,2,2);neutral=texture(c);
  flat(-150,-150,150,150,-.035,3,[1,1,1]);
  flat(-15,rear,15,.65,H,1,[.26,.27,.275]);
  flat(-11.4,.65,11.4,4.15,H,1,[.26,.27,.275]);
  flat(-3.3,4.15,3.3,front,H,1,[.28,.28,.28]);
  mesh([[-7.6,10,upperZ],[7.6,10,upperZ],[8,10,upperRear],[-8,10,upperRear]],1,[.34,.32,.30]);
  flat(-7.55,upperRear+.25,7.55,upperZ-.25,10.012,1,[.25,.258,.27]);
  for(const f of faces){
    panel(f.a,f.b,f.y,f.h,0,[1,1,1],rock(f),f);
    const [a,b]=faceOffset(f,.035),[aa,bb]=faceOffset(f,.068);
    const top=f.y>0;
    panel(a,b,f.y+.14,.23,1,top?[.25,.22,.20]:[.27,.26,.25]);
    panel(a,b,f.y+f.h-(top?.72:.71),.11,1,[.37,.31,.26]);
    panel(a,b,f.y+f.h-(top?.15:.09),.15,1,[.44,.38,.32]);
    const colour=top?[1,.43,.105]:[.81,.93,1];
    panel(aa,bb,f.y+f.h-(top?.15:.18),.052,2,colour);
    panel(aa,bb,f.y+f.h-(top?.76:.67),.047,2,colour);
    if(f.id==='FG'){
      panel(a,b,H-.66,.47,1,[.53,.55,.58]);
      panel(aa,bb,H-.64,.055,2,[.84,.94,1]);
    }
    const [pierStart,pierEnd]=faceOffset(f,.17);
    for(const u of pierOffsets(f)){
      const x=pierStart[0]+(pierEnd[0]-pierStart[0])*u;
      const z=pierStart[1]+(pierEnd[1]-pierStart[1])*u;
      beam([x,f.y+.07,z],[x,f.y+.15,z],.079,[.23,.25,.25]);
      beam([x,f.y+.15,z],[x,f.y+.18,z],.047,f.y>0?[1,.57,.24]:[.31,1,.54]);
    }
    const [p,q]=faceOffset(f,.28);
    const y=f.y+.09;
    for(let i=0;i<f.washers;i++){
      const u=(i+.5)/f.washers;
      // A compact icon shows the position. It is not the housing footprint.
      const half=Math.min(.46,.40*f.length/f.washers)/f.length;
      const position=(s,h)=>[p[0]+(q[0]-p[0])*s,h,p[1]+(q[1]-p[1])*s];
      beam(position(u-half,y),position(u+half,y),.071,[.29,.30,.31]);
      beam(position(u-half,y+.043),position(u+half,y+.043),.027,[1,1,1],{face:f,u});
    }
  }
  for(let i=0;i<5;i++)box(-4.85+i*.14,front-.08,4.85-i*.14,front+1.9-i*.32,.008,.11*(i+1),[.27,.18,.16]);
  const top=[0,7.53,front+.05],a=[-3.39,H,front+.05],b=[3.39,H,front+.05];
  mesh([a,b,top],1,[.75,.31,.105]);
  mesh([[a[0],a[1],front+.01],top,[0,6.45,front-1.9]],1,[.41,.24,.12]);
  mesh([[b[0],b[1],front+.01],top,[0,6.45,front-1.9]],1,[.39,.20,.10]);
  beam(a,top,.045,[1,.49,.11]);beam(top,b,.045,[1,.49,.11]);
  const crest=tile(256,256), cg=crest.getContext('2d');
  cg.beginPath();cg.moveTo(58,22);cg.lineTo(198,22);cg.lineTo(180,166);cg.quadraticCurveTo(128,232,76,166);cg.closePath();
  cg.fillStyle='#501b17';cg.fill();cg.strokeStyle='#dcb278';cg.lineWidth=7;cg.stroke();
  cg.font='bold 104px serif';cg.textAlign='center';cg.textBaseline='middle';cg.fillStyle='#f5d2a1';cg.fillText('Ψ',128,107);
  panel([-.43,front+.071],[.43,front+.071],6.44,.83,4,[1,1,1],texture(crest));
  const pole=[0,front-.13];
  beam([0,7.46,pole[1]],[0,12.1,pole[1]],.037,[.53,.56,.53]);
  for(const [lo,hi,color] of [[7.68,9.14,[.11,1,.57]],[9.14,10.58,[.92,1,1]],[10.58,12.04,[1,.54,.11]]]){
    beam([0,lo,pole[1]],[0,hi,pole[1]],.051,color);
  }
  sign();
}
function lookAt(eye,target){
  const z=norm(eye.map((x,i)=>x-target[i])),x=norm(cross([0,1,0],z)),y=cross(z,x);
  return [x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,eye),-dot(y,eye),-dot(z,eye),1];
}
function perspective(fov,aspect,near,far){
  const f=1/Math.tan(fov/2), n=1/(near-far);
  return [f/aspect,0,0,0,0,f,0,0,0,0,(far+near)*n,-1,0,0,2*far*near*n,0];
}
function multiply(a,b){
  return new Float32Array(Array.from({length:16},(_,i)=>{const col=i>>2,row=i%4;return [0,1,2,3].reduce((sum,k)=>sum+a[row+4*k]*b[4*col+k],0);}));
}
function camera(t){
  const theta=-2*Math.PI*t/duration;
  const raised=smooth(8,19,t)*(1-smooth(40,53,t));
  const tilt=.15+.105*raised+.024*Math.sin(theta*2);
  const distance=44+2.5*raised;
  const targetY=4.4+1.35*raised;
  return {eye:[Math.sin(theta)*Math.cos(tilt)*distance,targetY+Math.sin(tilt)*distance,Math.cos(theta)*Math.cos(tilt)*distance],target:[0,targetY,0]};
}
const washerBuffer=new Float32Array(90);
const pierBuffer=new Float32Array(16);
function sendWashers(face,t){
  washerBuffer.fill(0);
  const total=face.washers;
  for(let i=0;i<total;i++)washerBuffer.set(paint(face,(i+.5)/total,t),i*3);
}
function drawModel(t){
  const loc=locations;
  const {eye,target}=camera(t);
  const matrix=multiply(perspective(.65,scene.width/scene.height,.25,330),lookAt(eye,target));
  gl.uniformMatrix4fv(loc.uMatrix,false,matrix);
  gl.clearColor(.032,.050,.084,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  for(const m of meshes){
    gl.bindBuffer(gl.ARRAY_BUFFER,m.buffer);
    gl.vertexAttribPointer(loc.aPosition,3,gl.FLOAT,false,20,0);
    gl.vertexAttribPointer(loc.aUV,2,gl.FLOAT,false,20,12);
    gl.bindTexture(gl.TEXTURE_2D,m.tex);
    gl.uniform1f(loc.uKind,m.kind);
    gl.uniform3fv(loc.uColor,m.source?mix(paint(m.source.face,m.source.u,t),[1,1,1],.35):m.color);
    if(m.face){
      const f=m.face;
      gl.uniform1f(loc.uTop,f.y>0?1:0);
      gl.uniform1f(loc.uPiers,f.piers);gl.uniform1f(loc.uFloods,f.floods);
      gl.uniform1f(loc.uWidth,f.length);
      pierBuffer.fill(0);pierBuffer.set(pierOffsets(f));
      gl.uniform1fv(loc.uPierX,pierBuffer);
      gl.uniform1f(loc.uWasherCount,f.washers);
      gl.uniform3fv(loc.uAccent,f.y>0?saffron:green);
      sendWashers(f,t);
      gl.uniform3fv(loc.uWasherColor,washerBuffer);
    }
    gl.drawArrays(gl.TRIANGLES,0,m.length);
  }
}
function draw(t){
  drawModel(t);ctx.drawImage(scene,0,0);
  const vignette=ctx.createRadialGradient(960,530,380,960,535,1160);
  vignette.addColorStop(0,'rgba(5,12,22,0)');vignette.addColorStop(1,'rgba(5,12,22,.58)');
  ctx.fillStyle=vignette;ctx.fillRect(0,0,1920,1080);
  const edge=ctx.createLinearGradient(0,0,0,210);
  edge.addColorStop(0,'rgba(7,13,23,.92)');edge.addColorStop(1,'rgba(7,13,23,0)');
  ctx.fillStyle=edge;ctx.fillRect(0,0,1920,210);
  const foot=ctx.createLinearGradient(0,875,0,1080);
  foot.addColorStop(0,'rgba(7,13,23,0)');foot.addColorStop(1,'rgba(7,13,23,.94)');
  ctx.fillStyle=foot;ctx.fillRect(0,875,1920,205);
  const x=960+30*Math.sin(t*Math.PI/14);
  const y=551+13*Math.sin(t*Math.PI/7);
  ctx.save();
  ctx.font='600 55px system-ui';
  ctx.textAlign='center';
  ctx.textBaseline='middle';
  ctx.shadowColor='rgba(8,18,26,.32)';
  ctx.shadowBlur=9;
  ctx.fillStyle='rgba(247,251,255,.36)';
  ctx.fillText('Lenspoint India Pvt. Ltd.',x,y);
  ctx.restore();
}
let position=0,frameId=0,playing=false;
function show(t){
  position=t;seek.value=t;draw(t);
  timer.value='0:'+String(Math.floor(t)).padStart(2,'0')+' / 0:56';
}
function stop(){
  cancelAnimationFrame(frameId);playing=false;playButton.textContent='Play';
}
function play(){
  if(playing)stop();
  if(position>=duration)position=0;
  playing=true;playButton.textContent='Pause';
  const start=performance.now()-position*1000;
  return new Promise(resolve=>{
    let last=0;
    function update(now){
      if(!playing){resolve();return;}
      const t=Math.min(duration,(now-start)/1000);
      if(now-last>31||t===duration){show(t);last=now;}
      if(t<duration)frameId=requestAnimationFrame(update);
      else{stop();resolve();}
    }
    frameId=requestAnimationFrame(update);
  });
}
function cueMap(){
  return {
    project:'RSAOMI / Project-001', duration, fixtureCount:fixtures.length,
    note:'One illustrated washer row at the foot of each wall face, one colour per whole bar. The 20 Hz CSV uses logical RGBW fixture order. Symbols do not represent housing footprints; confirm clear run lengths, fixture housing size and control addresses before installation.',
    playback:cueInfo.map(([start,end,name])=>({start,end,name})),
    views:labelTime.map(([seconds,angle])=>({seconds,angle})),
    fixedLighting:{mode:'fixed-colour groups hold during orbit. Pier beams are shown as narrow upward throws.',piers:81,floods:34,whiteProfileMetres:233.2,saffronProfileMetres:127},
    faceSchedule:faces.map(({id,area,length,washers})=>({id,area,lengthMetres:+length.toFixed(3),rows:1,washers})),
    fixtures:fixtures.map(f=>{
      const face=faces.find(v=>v.id===f.face);
      return {...f,sampleRgb:[0,6,11,17,23,29,35,41,48,56].map(t=>({t,rgb:paint(face,f.position,t).map(v=>Math.round(clamp(v)*255))}))};
    })
  };
}
function cueFrames(){
  const csv=['TimeSeconds,'+fixtures.map(f=>['R','G','B','W'].map(ch=>f.id+'_'+ch).join(',')).join(',')];
  const byId=new Map(faces.map(f=>[f.id,f]));
  for(let frame=0;frame<=duration*20;frame++){
    const t=frame/20;
    const values=fixtures.flatMap(f=>{
      const rgb=paint(byId.get(f.face),f.position,t);
      const w=Math.min(...rgb);
      return [...rgb.map(v=>v-w),w].map(v=>Math.round(clamp(v)*255));
    });
    csv.push(t.toFixed(2)+','+values.join(','));
  }
  return csv.join('\r\n')+'\r\n';
}
try{
  if(!gl)throw Error('WebGL is unavailable in this browser.');
  const p=program();gl.useProgram(p);
  locations={};
  for(const name of ['aPosition','aUV']){
    locations[name]=gl.getAttribLocation(p,name);gl.enableVertexAttribArray(locations[name]);
  }
  for(const name of ['uMatrix','uTexture','uKind','uTop','uPiers','uFloods','uColor','uAccent','uWasherCount','uWasherColor','uWidth','uPierX']){
    const uniformName=['uWasherColor','uPierX'].includes(name)?name+'[0]':name;
    locations[name]=gl.getUniformLocation(p,uniformName);
  }
  gl.uniform1i(locations.uTexture,0);
  gl.enable(gl.DEPTH_TEST);
  architecture();show(0);
  playButton.onclick=()=>playing?stop():play();
  seek.oninput=()=>{stop();show(Number(seek.value));};
  for(const [seconds,label] of labelTime.slice(0,-1)){
    const button=document.createElement('button');
    button.textContent=label;button.onclick=()=>{stop();show(seconds);};
    document.querySelector('#views').append(button);
  }
  window.rsaomi={show,play,cueMap,fixtureCount:fixtures.length,glError:()=>gl.getError()};
  window.captureRSAOMI=async()=>{
    stop();show(0);
    const type=['video/mp4;codecs=avc1.420034','video/mp4'].find(x=>MediaRecorder.isTypeSupported(x));
    if(!type)throw Error('MP4 capture unavailable');
    const rec=new MediaRecorder(output.captureStream(30),{mimeType:type,videoBitsPerSecond:7500000});
    const chunks=[];
    rec.ondataavailable=e=>{if(e.data.size)chunks.push(e.data);};
    const finished=new Promise((resolve,reject)=>{
      rec.onstop=async()=>{
        try{
          const blob=new Blob(chunks,{type});
          const file=await submitRender('/save-video',blob);
          const map=await submitRender('/save-map',JSON.stringify(cueMap(),null,2));
          const frames=await submitRender('/save-cues',cueFrames());
          if(!file.ok||!map.ok||!frames.ok)throw Error('Export failed: '+file.status+', '+map.status+', '+frames.status);
          resolve({bytes:blob.size,fixtureCount:fixtures.length});
        }catch(e){reject(e);}
      };
    });
    rec.start(500);await play();rec.stop();return finished;
  };
  if(renderToken){
    playButton.disabled=true;
    seek.disabled=true;
    document.querySelectorAll('#views button').forEach(button=>button.disabled=true);
    error.textContent='Recording the MP4. Keep this browser tab visible.';
    window.captureRSAOMI().then(()=>{
      error.textContent='Render submitted. The terminal verifies and saves the files.';
    }).catch(reportError);
  }
}catch(e){reportError(e);}

function reportError(e){
  error.textContent=e.message;
  console.error(e);
  if(renderToken)submitRender('/render-error',String(e.message)).catch(()=>{});
}
