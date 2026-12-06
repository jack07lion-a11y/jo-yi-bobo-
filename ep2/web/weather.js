'use strict';
/* Episode 2: the rain is the grief of the boy. Rain, wind, lightning, leaves, puddles, swaying trees and living water. */
const Wx={rain:0,wind:0,target:{rain:0,wind:0,fog:0,storm:0},fog:0,storm:0,flash:0,bolt:null,boltT:6,rings:[],leaves:[],drips:[],kind:'leaf',frozen:false,gust:0,gustT:3,veil:null,hang:null};
function weather(o){Object.assign(Wx.target,o)}
function weatherNow(o){Object.assign(Wx.target,o);Wx.rain=Wx.target.rain;Wx.wind=Wx.target.wind;Wx.fog=Wx.target.fog;Wx.storm=Wx.target.storm}
function weatherReset(){Wx.rings.length=0;Wx.leaves.length=0;Wx.drips.length=0;Wx.bolt=null;Wx.flash=0;Wx.frozen=false;Wx.kind='leaf';Wx.hang=null;weatherNow({rain:0,wind:0,fog:0,storm:0})}
const gustAmt=()=>Wx.frozen?0:Wx.wind*(.55+.45*Math.sin(G.t*.7)+Math.max(0,Math.sin(G.t*.23+2))*.7+Wx.gust);
/* ---------- update ---------- */
function weatherStep(dt){
  const k=Math.min(1,dt*.6),T=Wx.target;Wx.rain+=(T.rain-Wx.rain)*k;Wx.wind+=(T.wind-Wx.wind)*k;Wx.fog+=(T.fog-Wx.fog)*k;Wx.storm+=(T.storm-Wx.storm)*k;
  Wx.gustT-=dt;if(Wx.gustT<0){Wx.gustT=rnd(3,8);Wx.gust=Math.max(Wx.gust,rnd(.3,1)*(.4+Wx.wind))}Wx.gust=Math.max(0,Wx.gust-dt*.35);
  if(Wx.frozen)return;
  /* lightning */
  Wx.flash=Math.max(0,Wx.flash-dt*2.6);if(Wx.bolt){Wx.bolt.t+=dt;if(Wx.bolt.t>.34)Wx.bolt=null}
  if(Wx.storm>.2){Wx.boltT-=dt;if(Wx.boltT<0){Wx.boltT=rnd(4,10)/(.4+Wx.storm);strike()}}
  /* ground rings: raindrops hitting the earth near the walker */
  if(Wx.rain>.04){const n=Wx.rain*dt*70,vw=W/Cam.z;for(let i=0;i<n;i++){if(Math.random()>n-i&&i>0)break;const x=Cam.x+rnd(-10,vw+10),f=floorAt(x,0,0),w=waterAt(x);let y=f?f.y:228;if(w)y=w[2];
      if(Wx.rings.length<160)Wx.rings.push({x,y:y+rnd(0,w?8:5),a:0,life:rnd(.35,.6),r:rnd(2,5)})}}
  for(let i=Wx.rings.length-1;i>=0;i--){const r=Wx.rings[i];r.a+=dt;if(r.a>r.life)Wx.rings.splice(i,1)}
  /* leaves, petals, sand: carried by the wind field */
  const vw=W/Cam.z,want=Wx.kind==='none'?0:Math.min(60,(Wx.wind*70+Wx.rain*14)|0);
  if(Wx.leaves.length<want&&Math.random()<dt*(10+Wx.wind*30)){const side=Wx.wind>.35?1:0;Wx.leaves.push({x:Cam.x+(side?vw+20:rnd(0,vw)),y:side?rnd(30,200):rnd(-20,40),vx:0,vy:rnd(14,30),rot:rnd(0,6.3),vr:rnd(-4,4),ph:rnd(0,6.3),s:rnd(.8,1.7),c:Math.random()*4|0,life:14})}
  const g=gustAmt();for(let i=Wx.leaves.length-1;i>=0;i--){const l=Wx.leaves[i];l.life-=dt;l.ph+=dt*rnd(2,5);
    l.vx+=(-(40+g*170)*(Wx.kind==='sand'?1.6:1)+Math.sin(l.ph)*30-l.vx)*dt*1.4;l.vy+=((Wx.kind==='sand'?4:18+Math.cos(l.ph*.8)*18)-l.vy)*dt*1.2;l.x+=l.vx*dt;l.y+=l.vy*dt;l.rot+=l.vr*dt*(1+g);
    const f=floorAt(l.x,l.y-4,2);if(l.life<0||l.x<Cam.x-80||l.y>300||(f&&l.y>=f.y-1&&Wx.kind!=='sand')){Wx.leaves.splice(i,1)}}
  /* drips off the hero while it rains */
  if(Wx.rain>.2&&!P.hidden&&Math.random()<dt*Wx.rain*3)Wx.drips.push({x:P.x+rnd(-8,8),y:P.y-rnd(16,60),vy:0,life:1});
  for(let i=Wx.drips.length-1;i>=0;i--){const d=Wx.drips[i];d.vy+=360*dt;d.y+=d.vy*dt;if(d.y>=P.y||d.life<0){Wx.rings.push({x:d.x,y:P.y,a:0,life:.4,r:2});Wx.drips.splice(i,1)}else d.life-=dt}
  if(Wx.rain>.05&&Math.abs(P.vx)>30&&P.st==='walk'&&Math.random()<dt*Wx.rain*6&&!waterAt(P.x))Wx.rings.push({x:P.x+rnd(-8,8),y:P.y+1,a:0,life:.45,r:3.4});
}
function strike(){const vw=W/Cam.z,x=Cam.x+rnd(vw*.15,vw*.9),pts=[[x,-10]];let cx_=x,cy=-10;while(cy<150){cy+=rnd(14,30);cx_+=rnd(-22,22);pts.push([cx_,cy])}
  Wx.bolt={pts,t:0,x};Wx.flash=1;const d=rnd(.3,2.4);setTimeout(()=>{if(!paused&&Z)Snd.play(['thunder','thunder2','thunder3'][Math.random()*3|0],rnd(.5,1),rnd(.85,1.1),rnd(-.5,.5))},d*1000);Cam.shake=Math.max(Cam.shake,.0)}
/* ---------- sound that follows the weather ---------- */
function weatherSound(extra=[]){const r=Wx.rain,L=clamp(1-r*2.4,0,1)*(r>.02?1:0),Hh=clamp((r-.62)*3,0,1),M=r>.02?clamp(1-Math.abs(r-.5)*2.2,0,1):0;
  Snd.loop('rainL',L*.8);Snd.loop('rainM',M*.9);Snd.loop('rainH',Hh);for(const [n,v] of extra)Snd.loop(n,v)}
/* ---------- drawing ---------- */
function drawRainSheet(par,n,len,spd,al,wd,seed){
  const s=SC*Cam.z,sp=W*SC+260,lean=-(Wx.wind*(.5+gustAmt()*.7))*(len*.9);const vx=lean*spd/len*1.0;
  cx.strokeStyle=`rgba(205,224,246,${al})`;cx.lineWidth=wd;cx.beginPath();
  const off=Cam.x*par*SC;
  for(let i=0;i<n;i++){const x=(((i*97.31+seed*31+G.t*vx-off)%sp)+sp)%sp-130,y=((i*61.73+seed*53+G.t*spd)%(600+len))-len;cx.moveTo(x,y);cx.lineTo(x+lean,y+len)}
  cx.stroke()}
function drawWeatherBack(){ /* far rain, behind the ground */
  if(Wx.frozen||Wx.rain<.02)return;const r=Wx.rain;cx.save();drawRainSheet(.04,Math.round(70*r),18,420,.16+.1*r,1.5,1);drawRainSheet(.08,Math.round(60*r),24,520,.2+.1*r,1.6,2);cx.restore()}
function drawWeatherFront(dt){
  const vw=W/Cam.z,r=Wx.rain;
  if(Wx.frozen){drawHang();return}
  /* wind-blown leaves, petals and sand */
  const cols=Wx.kind==='sand'?['#e8cc90','#c8a468','#f4e0b0','#b8945c']:Wx.kind==='petal'?['#ffd8e0','#ffb8c8','#ffffff','#ffe8a0']:Wx.kind==='ash'?['#fff0b0','#ffd860','#fffbe0','#ffe890']:['#6c8a3a','#a3a845','#c08c3c','#7c5c30'];
  for(const l of Wx.leaves){const X=sx(l.x),Y=sy(l.y),s=Cam.z*SC*l.s;cx.save();cx.translate(X,Y);if(Wx.kind==='sand'){cx.fillStyle=cols[l.c];cx.globalAlpha=.7;cx.fillRect(0,0,2*Cam.z*SC,1.4*Cam.z*SC)}else{cx.rotate(l.rot);cx.scale(1,Math.abs(Math.cos(l.ph*.7))*.8+.2);cx.fillStyle=cols[l.c];if(Wx.kind==='petal'||Wx.kind==='ash'){cx.globalAlpha=.8;cx.beginPath();cx.ellipse(0,0,1.7*s,.9*s,0,0,7);cx.fill()}else{cx.fillRect(-2.6*s,-1.4*s,5.2*s,2.8*s);cx.fillStyle='rgba(0,0,0,.25)';cx.fillRect(-2.6*s,0,5.2*s,.6*s)}}cx.restore()}
  /* near rain sheets: the heavy ones in front of the hero */
  if(r>.02){cx.save();drawRainSheet(.4,Math.round(90*r),34,820,.34+.2*r,2,3);drawRainSheet(.9,Math.round(34*r),52,1100,.42+.2*r,2.6,4);cx.restore()}
  /* fog banks drifting with the wind */
  if(Wx.fog>.02){cx.save();for(let i=0;i<5;i++){const x=(((i*410+G.t*(10+i*5)*(.6+Wx.wind)-Cam.x*.3)%(W*SC+800))+W*SC+800)%(W*SC+800)-400;const g=cx.createRadialGradient(x,360+i*20,0,x,360+i*20,380);g.addColorStop(0,`rgba(200,214,224,${.22*Wx.fog})`);g.addColorStop(1,'rgba(200,214,224,0)');cx.fillStyle=g;cx.fillRect(x-400,120,800,420)}cx.restore()}
}
function drawGroundRain(){ /* rings and drips: they live on the ground, before the hero is drawn over them */
  cx.save();cx.lineWidth=1.4;for(const r of Wx.rings){const u=r.a/r.life,rr=(1.5+u*r.r*2.6)*Cam.z*SC;cx.strokeStyle=`rgba(224,238,255,${(1-u)*.65})`;cx.beginPath();cx.ellipse(sx(r.x),sy(r.y),rr,rr*.34,0,0,7);cx.stroke()}
  for(const d of Wx.drips){cx.fillStyle='rgba(220,236,255,.8)';cx.fillRect(sx(d.x),sy(d.y),1.4*Cam.z*SC,3*Cam.z*SC)}cx.restore()}
function drawSky(){ /* lightning and flashes over the far layers */
  if(Wx.bolt){const b=Wx.bolt,a=Math.max(0,1-b.t/.34);cx.save();cx.lineCap='round';cx.lineJoin='round';for(const [w,c] of [[9,`rgba(190,210,255,${.25*a})`],[4,`rgba(230,240,255,${.7*a})`],[1.8,`rgba(255,255,255,${a})`]]){cx.strokeStyle=c;cx.lineWidth=w;cx.beginPath();b.pts.forEach(([x,y],i)=>i?cx.lineTo(sx(x),sy(y)):cx.moveTo(sx(x),sy(y)));cx.stroke()}cx.restore()}}
function drawFlash(){if(Wx.flash>0){cx.fillStyle=`rgba(214,226,255,${Wx.flash*.45})`;cx.fillRect(0,0,W*SC,540)}}
/* a frozen moment: raindrops hanging in the air, shining, each one a tiny star */
function drawHang(){if(!Wx.hang)return;cx.save();for(const d of Wx.hang){if(d.x<Cam.x-20||d.x>Cam.x+W/Cam.z+20)continue;const X=sx(d.x),Y=sy(d.y),tw=.6+.4*Math.sin(G.t*1.4+d.p);cx.fillStyle=`rgba(228,240,255,${.5*tw+.25})`;cx.fillRect(X,Y,1.6*Cam.z*SC,d.l*Cam.z*SC);cx.fillStyle=`rgba(255,255,255,${.7*tw})`;cx.fillRect(X,Y,1.6*Cam.z*SC,2*Cam.z*SC)}cx.restore()}
function hangRain(n,x0,x1,y0,y1){Wx.hang=[];for(let i=0;i<n;i++)Wx.hang.push({x:rnd(x0,x1),y:rnd(y0,y1),l:rnd(5,12),p:rnd(0,6.3)})}
/* ---------- puddles: dark mirrors that wake up in the rain ---------- */
function puddlesFor(z){const out=[],seed=z.name.length*17;let x=140+seed%90;while(x<z.w-120){const f=floorAt(x,0,0),w=waterAt(x);if(f&&!w&&(f.m==='g'||f.m==='m')&&Math.abs((floorAt(x+30,0,0)||f).y-f.y)<2)out.push({x,w:28+((x*7)%34),y:f.y});x+=170+((x*13)%140)}return out}
function drawPuddles(){if(!Z.puddles)Z.puddles=puddlesFor(Z);const r=Wx.rain;if(r<.05&&!Z.dryPuddles)return;const a=Math.min(1,r*2.2);
  for(const p of Z.puddles){if(p.x<Cam.x-60||p.x>Cam.x+W/Cam.z+60)continue;const X=sx(p.x),Y=sy(p.y+3),R=p.w*(.6+.4*Math.min(1,r*3))*Cam.z*SC;cx.save();cx.globalAlpha=.8*a;const g=cx.createLinearGradient(0,Y-8,0,Y+8);g.addColorStop(0,'rgba(120,150,184,.8)');g.addColorStop(1,'rgba(60,84,116,.85)');cx.fillStyle=g;cx.beginPath();cx.ellipse(X,Y,R,R*.18,0,0,7);cx.fill();
    cx.strokeStyle='rgba(235,245,255,.5)';cx.lineWidth=1.2;cx.beginPath();cx.ellipse(X,Y-.8,R*.9,R*.14,0,Math.PI*1.1,Math.PI*1.8);cx.stroke();
    if(Math.abs(P.x-p.x)<p.w*.6&&P.st==='walk'&&Math.abs(P.vx)>20&&P.y>=p.y-2){const k=(G.t*6)%1;cx.strokeStyle=`rgba(235,245,255,${(1-k)*.8})`;cx.beginPath();cx.ellipse(sx(P.x),Y,(4+k*14)*Cam.z*SC,(1+k*3)*Cam.z*SC,0,0,7);cx.stroke()}cx.restore()}}
/* ---------- trees that bend: the baked decor is cut into rows and every row leans a little more than the one below ---------- */
function drawDecorSway(di){
  const s=Cam.z*SC,g=gustAmt(),h=di.height,x0=Math.max(0,Math.floor(Cam.x-70)),x1=Math.min(di.width,Math.ceil(Cam.x+W/Cam.z+70));if(x1<=x0)return;
  if(g<.02||Wx.frozen){cx.drawImage(di,x0,0,x1-x0,h,sx(x0),sy(0),(x1-x0)*s,h*s);return}
  const ROW=5;for(let y=0;y<h;y+=ROW){const top=Math.max(0,(236-y)/236),amp=(Math.sin(G.t*1.9+y*.02)*.6+.9)*g*3.4*top*top;cx.drawImage(di,x0,y,x1-x0,ROW,sx(x0-amp),sy(y),(x1-x0)*s,ROW*s+.5)}}
/* ---------- living water: a height field per pool, disturbed by rain, steps and splashes ---------- */
function waterInit(){for(const w of Z.water){const n=Math.ceil((w[1]-w[0])/4)+2;w.h=new Float32Array(n);w.v=new Float32Array(n)}}
function waterDisturb(x,amp){for(const w of Z.water){if(x<w[0]||x>w[1]||!w.h)continue;const i=Math.round((x-w[0])/4);for(let k=-2;k<=2;k++)if(w.h[i+k]!==undefined)w.h[i+k]+=amp*(1-Math.abs(k)/3)}}
function waterStep(dt){const sub=Math.min(3,Math.ceil(dt*60));for(const w of Z.water){const h=w.h;if(!h)continue;if(Wx.rain>.05)for(let k=0;k<Wx.rain*3;k++)if(Math.random()<dt*40)h[(Math.random()*h.length)|0]+=rnd(.6,1.6);
    if(P.y>w[2]+2&&P.x>w[0]&&P.x<w[1]&&Math.abs(P.vx)>10)h[Math.round((P.x-w[0])/4)]+=Math.sin(G.t*14)*.5;
    for(let s=0;s<sub;s++){for(let i=1;i<h.length-1;i++)w.v[i]+=((h[i-1]+h[i+1])*.5-h[i])*.34;for(let i=0;i<h.length;i++){w.v[i]*=.985;h[i]=Math.max(-4,Math.min(4,h[i]+w.v[i]*.9))}}}}
function drawWater2(){for(const w of Z.water){const x0=Math.max(w[0],Cam.x-10),x1=Math.min(w[1],Cam.x+W/Cam.z+10);if(x1<=x0)continue;
    const dusk=Z.biome==='dusk'||Z.biome==='dawn',col=Z.biome==='rain'||Z.biome==='rainforest'?'rgba(52,86,106,.82)':Z.biome==='ravine'?'rgba(40,74,96,.86)':dusk?'rgba(70,100,140,.78)':'rgba(34,136,170,.74)';
    const s=Cam.z*SC,depth=Z.biome==='ravine'?300:40;cx.fillStyle=col;cx.beginPath();cx.moveTo(sx(x0),sy(w[2]+depth));
    for(let x=Math.floor(x0/4)*4;x<=x1+4;x+=4){const i=Math.round((x-w[0])/4),hh=(w.h&&w.h[i]||0)+Math.sin(x/21+G.t*1.6)*.8+Math.sin(x/9-G.t*2.4)*.4;cx.lineTo(sx(x),sy(w[2]+hh))}cx.lineTo(sx(x1+4),sy(w[2]+depth));cx.closePath();cx.fill();
    cx.fillStyle='rgba(8,36,56,.35)';cx.fillRect(sx(x0),sy(w[2]+14),(x1-x0)*s,depth*s);
    cx.strokeStyle='rgba(225,246,255,.65)';cx.lineWidth=1.3;cx.beginPath();for(let x=Math.floor(x0/4)*4;x<=x1+4;x+=4){const i=Math.round((x-w[0])/4),hh=(w.h&&w.h[i]||0)+Math.sin(x/21+G.t*1.6)*.8+Math.sin(x/9-G.t*2.4)*.4;x===Math.floor(x0/4)*4?cx.moveTo(sx(x),sy(w[2]+hh)):cx.lineTo(sx(x),sy(w[2]+hh))}cx.stroke();
    if(Z.flow)for(let i=0;i<(x1-x0)/10;i++){const x=w[0]+((i*37.1+G.t*Z.flow*(1+i%5*.2))%(w[1]-w[0]));if(x>x0&&x<x1)box(x,w[2]+3+(i*7)%20,5+i%6,1,'rgba(200,236,248,.55)')}}}
