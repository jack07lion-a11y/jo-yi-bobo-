'use strict';
/* world, hero, cat, camera, speech, drawing */
const H=270, SC=2;
let W=480, cv, cx;
const P={x:80,y:228,vx:0,vy:0,face:1,st:'walk',anim:'idle',dist:0,t:0,lock:0,crouch:false,pose:null,hidden:false};
const Cat={x:40,y:228,face:1,anim:'sit',dist:0,busy:false,arc:null,goal:null,res:null};
let Z=null;                      // running zone
const Cam={x:0,y:0,z:1,zt:1,shake:0,focus:null};
let waiters=[], parts=[], dlg=null, grab=null, hint=null, fade={a:1,t:0,speed:1.4}, banner=null;
const wait=s=>{const e=G.t+s;return until(()=>G.t>=e)};
const until=c=>new Promise(res=>waiters.push({c,res}));
const flag=k=>G.slot.flags[k], setFlag=(k,v=1)=>{G.slot.flags[k]=v;persist()};
function persist(){ if(!G.slot)return; G.slot.updated=Date.now(); Save.commit() }
function checkpoint(x){ if(Z&&(G.slot.x===undefined||Math.abs(G.slot.x-x)>1||G.slot.zone!==Z.name)){G.slot.zone=Z.name;G.slot.x=Math.round(x);persist()} }
/* ---------- terrain ---------- */
function surfaces(x){const out=[];for(const s of Z.segs){if(x>=s[0]&&x<s[1])out.push({y:s[2]+(s[3]-s[2])*(x-s[0])/(s[1]-s[0]),m:s[4],terrain:true,s})}
  for(const o of Z.solids){if(!o.off&&x>=o.x0&&x<o.x1)out.push({y:typeof o.y==='function'?o.y():o.y,m:o.m||'wood',o})}return out}
function floorAt(x,y,step=11){let b=null;for(const s of surfaces(x))if(s.y>=y-step&&(!b||s.y<b.y))b=s;return b}
function wallAt(x,y){let b=null;for(const s of surfaces(x))if((s.terrain||s.o.solid)&&s.y<y-11&&(!b||s.y<b.y))b=s;return b}
const waterAt=x=>Z.water.find(w=>x>=w[0]&&x<w[1]);
const blockAt=(a,b)=>Z.blocks.find(k=>!k.off&&b>=k.x0&&a<=k.x1);
/* ---------- hero ---------- */
function jumpTo(x1,y1,h=34,dur){const x0=P.x,y0=P.y;dur=dur||clamp(.32+Math.abs(x1-x0)/330,.36,.8);P.st='arc';P.arc={x0,y0,x1,y1,h,dur,t:0};Snd.play('jump',.5,rnd(.95,1.08))}
function climbTo(x1,y1){const dir=Math.sign(x1-P.x)||P.face;P.face=dir;P.st='climb';P.arc={x0:P.x,y0:P.y,x1,y1,t:0,dur:Math.max(.55,(P.y-y1)/52)};Snd.play('rope',.5)}
const rnd=(a,b)=>a+Math.random()*(b-a);
function findLanding(dir){ let e=null; for(let d=0;d<=62;d+=2){const f=floorAt(P.x+dir*d,P.y);if(!f||f.y>P.y+15){e=d;break}} if(e===null)return null;
  for(let d=e+4;d<=e+128;d+=2){const x=P.x+dir*d,f=floorAt(x,P.y,50);if(f&&f.y<=P.y+90&&!wetFloor(x,f.y)){ let w=0;while(w<60){const g=floorAt(x+dir*w,f.y,4);if(!g||Math.abs(g.y-f.y)>6)break;w+=2}
      const lx=x+dir*(w<56?w/2:16),lf=floorAt(lx,f.y,14); if(lf&&Math.abs(lx-P.x)<=112)return{x:lx,y:lf.y} }}
  return {far:true} }
const wetFloor=(x,y)=>{const w=waterAt(x);return w&&y>w[2]+4};
function swipeUp(){
  if(P.lock||P.st!=='walk'||G.swim)return;
  const dir=In.x?Math.sign(In.x):P.face; P.face=dir;
  if(P.crouch){const b=blockAt(P.x-8,P.x+8);if(!b||b.type!=='low'){P.crouch=false}return}
  for(let d=4;d<=46;d+=2){const w=wallAt(P.x+dir*d,P.y);if(w){ if(P.y-w.y<=56){climbTo(P.x+dir*(d+12),w.y);Z.used.climb=1}else{jumpTo(P.x,P.y,22);Z.tooHigh&&Z.tooHigh()}return}}
  const L=findLanding(dir);
  if(L&&!L.far){Z.used.jump=1;jumpTo(L.x,L.y,30+Math.abs(L.x-P.x)*.14);return}
  if(L&&L.far){jumpTo(P.x,P.y,20);think('Хеле дур аст…');return}
  const nx=P.x+dir*34,f=floorAt(nx,P.y);
  if(f&&f.y<P.y+15&&!blockAt(Math.min(P.x,nx),Math.max(P.x,nx))&&!wallAt(nx,P.y))jumpTo(nx,f.y,24);else jumpTo(P.x,P.y,24);
}
function swipeDown(){ if(P.lock||P.st!=='walk'||G.swim)return; if(P.crouch)return; P.crouch=true; Snd.play('rope',.35,.7) }
function updateHero(dt){
  P.t+=dt;
  if(Z.noPhysics)return;
  if(G.swim){swimHero(dt);return}
  if(P.st==='arc'||P.st==='climb'){const a=P.arc;a.t+=dt;const u=Math.min(1,a.t/a.dur);
    if(P.st==='arc'){P.x=lerp(a.x0,a.x1,u);P.y=lerp(a.y0,a.y1,u)-Math.sin(u*Math.PI)*a.h}
    else{const k=Math.min(1,u/.78);P.y=lerp(a.y0,a.y1,k)-(u>.78?Math.sin((u-.78)/.22*Math.PI)*6:0);P.x=u<.7?a.x0+(a.x1-a.x0)*.12*k:lerp(a.x0+(a.x1-a.x0)*.12,a.x1,(u-.7)/.3);if(Math.floor(a.t*4)!==Math.floor((a.t-dt)*4))Snd.play('step_rock'+(Math.random()*3|0),.5)}
    if(u>=1){P.st='walk';P.y=a.y1;P.x=a.x1;P.landT=.16;const f=floorAt(P.x,P.y);if(f){const w=waterAt(P.x);Snd.play(w&&f.y>w[2]?'splash2':'land',.55);dust(P.x,P.y,8)}} return}
  if(P.st==='fall'){P.vy+=620*dt;P.y+=P.vy*dt;P.x+=P.vx*dt*.7;const f=floorAt(P.x,P.y-P.vy*dt,2);if(f&&P.y>=f.y){P.y=f.y;P.st='walk';P.landT=.2;Snd.play('land',.7);dust(P.x,P.y,12)}if(P.y>340)respawn();return}
  if(P.st==='slide'){const f=floorAt(P.x,P.y,30);P.x+=P.face*(In.y>.4?190:140)*dt;const g=floorAt(P.x,P.y,30);if(g){P.y=g.y;if(g.m!=='s'){P.st='walk';P.landT=.2;Snd.play('land',.5)}}Snd.loop('slide',P.st==='slide'?.55:0,'fx',.1);if(Math.random()<.7)dust(P.x-P.face*10,P.y,2);return}
  P.landT=Math.max(0,(P.landT||0)-dt);
  let ix=(P.lock||dlg)?0:In.x; if(P.auto!==undefined&&P.auto!==null){const d=P.auto.x-P.x; if(Math.abs(d)<3){P.auto.res();P.auto=null;ix=0}else ix=Math.sign(d)*.8}
  let v=0; if(ix){v=Math.sign(ix)*(Math.abs(ix)>1.12?112:58*clamp(Math.abs(ix)+.35,.55,1))}
  if(P.crouch)v=clamp(v,-30,30); const here=floorAt(P.x,P.y), wh=waterAt(P.x); const wading=wh&&P.y>wh[2]; if(wading)v*=.55; if(here&&here.m==='m')v*=.82;
  if(grab){v=clamp(v,-30,30)}
  if(Z.speed)v*=Z.speed;
  P.vx=v; if(v&&!grab)P.face=Math.sign(v);
  P.edge=false;
  if(v){let nx=P.x+v*dt; nx=clamp(nx,10,Z.w-4);
    const b=blockAt(Math.min(P.x,nx)-(v<0?7:0),Math.max(P.x,nx)+(v>0?7:0));
    if(b&&!(b.type==='low'&&P.crouch)&&((v>0&&P.x<(b.x0+b.x1)/2)||(v<0&&P.x>(b.x0+b.x1)/2))){nx=P.x;P.blocked=b}else P.blocked=null;
    const probe=nx+Math.sign(v)*7;
    if(wallAt(probe,P.y)){nx=P.x;P.atWall=true}else P.atWall=false;
    let f=floorAt(nx,P.y), p=floorAt(probe,P.y);
    if(nx!==P.x){ if(!p||wetDeep(probe,p.y)||(!p.terrain&&0)){ nx=P.x;P.edge=true }
      else if(p.y>P.y+16){ if(p.y-P.y<=100&&!wetFloor(probe,p.y)){P.st='fall';P.vy=-40;P.x=probe;P.y-=1;return} else {nx=P.x;P.edge=true} }
      f=floorAt(nx,P.y); if(f){const moved=Math.abs(nx-P.x);P.x=nx;P.dist+=moved;P.y=f.y} }
  } else {P.blocked=null;P.atWall=false; const f=floorAt(P.x,P.y,14); if(f)P.y=f.y; else{P.st='fall';P.vy=0}}
  const s=floorAt(P.x,P.y);
  if(s&&s.m==='s'&&s.s&&s.s[3]>s.s[2]+20&&(P.face>0)&&P.x>s.s[0]+8&&P.x<s.s[1]-14&&!P.lock&&v>=0&&!grab){P.st='slide';P.crouch=false;return}
  /* footsteps follow the picture */
  const cyc=Math.abs(P.vx)>90?56:P.crouch?30:43, ph=Math.floor(P.dist/cyc*2);
  if(ph!==P.ph){P.ph=ph;if(s&&v){const w=waterAt(P.x);const m=w&&P.y>w[2]?'water':({g:'grass',r:'rock',s:'gravel',m:'mud',c:'cave',b:'water',d:'gravel',f:'wood',k:'rock',wood:'wood',rock:'rock'})[s.m]||'grass';Snd.play('step_'+m+(Math.random()*3|0),P.crouch?.2:Math.abs(v)>90?.6:.4,rnd(.92,1.1));if(m==='grass'&&Math.abs(v)>90)dust(P.x,P.y,2,'#9ab060');if(m==='water')splashFx(P.x,w[2],4)}}
}
const wetDeep=(x,y)=>{const w=waterAt(x);return w&&y>w[2]+20};
function heroFrame(){
  const fr=(n,fps)=>[n,Math.floor(P.t*fps)];
  if(P.pose)return typeof P.pose==='function'?P.pose():fr(P.pose,P.poseFps||6);
  if(G.swim)return['swim',Math.floor(P.t*(In.x||In.y?9:3.5))];
  if(P.st==='climb')return['climb',Math.floor(P.arc.t*11)];
  if(P.st==='arc'){const u=P.arc.t/P.arc.dur;return u>.9?['land',1]:['jump',Math.min(4,u*5|0)]}
  if(P.st==='fall')return['jump',4]; if(P.st==='slide')return['slide',0];
  if(grab){if(!P.vx)return['push',1];return[Math.sign(P.vx)===P.face?'push':'pull',Math.floor(P.t*8)]}
  if(P.carry){return['carry',P.vx?Math.floor(P.dist/34*8):1]}
  if(P.landT>0&&!P.vx)return['land',P.landT>.08?0:1];
  if(P.crouch)return['crouch',P.vx?Math.floor(P.dist/30*8):1];
  if(Math.abs(P.vx)>90)return['run',Math.floor(P.dist/56*16)];
  if(P.vx)return['walk',Math.floor(P.dist/43*16)];
  return fr('idle',5);
}
function walkHero(x){P.crouch=false;return new Promise(res=>{P.auto={x,res}})}
/* ---------- swimming ---------- */
function swimHero(dt){
  const lock=P.lock||dlg; let ix=lock?0:In.x, iy=lock?0:In.y; const l=Math.hypot(ix,iy); if(l>1){ix/=l;iy/=l}
  P.vx=lerp(P.vx,ix*72,dt*4);P.vy=lerp(P.vy,iy*66+(!iy&&!lock?-6:0),dt*4); if(ix)P.face=Math.sign(ix);
  let nx=clamp(P.x+P.vx*dt,12,Z.w-12), ny=P.y+P.vy*dt;
  const top=Z.water[0]?Z.water[0][2]+12:90; const floor=x=>{const f=surfaces(x)[0];return f?f.y:470};
  if(ny>floor(nx)-6){ if(floor(nx)-6<P.y-4){nx=P.x;P.vx=0;ny=P.y} else ny=floor(nx)-6 }
  if(Z.name==='lake'&&(nx<175||nx>1525)&&ny>floor(nx)-6)nx=P.x;
  ny=clamp(ny,top,468); P.x=clamp(nx,172,1528);P.y=ny;
  if((ix||iy)&&Math.floor(P.t*1.5)!==Math.floor((P.t-dt)*1.5))Snd.play('splash2',.14,rnd(.45,.6));
  if(Math.random()<dt*3)parts.push({x:P.x+P.face*24,y:P.y-30,vx:rnd(-5,5),vy:-26,life:2,c:'#d8f4ff',r:rnd(1,2),o:1});
}
/* ---------- cat ---------- */
function catGo(x,run){Cat.busy=true;return new Promise(res=>{Cat.goal={x,run};Cat.res=res})}
function catHop(x1,y1,h=30){return new Promise(res=>{Cat.busy=true;Cat.arc={x0:Cat.x,y0:Cat.y,x1,y1,h,t:0,dur:.55,res};Snd.play('meow3',.35)})}
function catFree(){Cat.busy=false;Cat.goal=null}
function updateCat(dt){
  Cat.t=(Cat.t||0)+dt;
  if(G.swim){const tx=P.x-P.face*52,ty=P.y+8;if(!Cat.busy){Cat.x=lerp(Cat.x,tx,dt*2);Cat.y=lerp(Cat.y,ty,dt*2);Cat.face=Math.sign(P.x-Cat.x)||1;Cat.anim='walk';Cat.dist+=dt*30}return}
  if(Cat.arc){const a=Cat.arc;a.t+=dt;const u=Math.min(1,a.t/a.dur);Cat.x=lerp(a.x0,a.x1,u);Cat.y=lerp(a.y0,a.y1,u)-Math.sin(u*Math.PI)*a.h;Cat.anim='run';Cat.face=Math.sign(a.x1-a.x0)||Cat.face;if(u>=1){Cat.arc=null;a.res&&a.res()}return}
  let tx,run=false;
  if(Cat.goal){tx=Cat.goal.x;run=Cat.goal.run}else if(Cat.busy){Cat.anim=Cat.pose||'sit';return}
  else{tx=P.x-P.face*36; if(Math.abs(P.x-Cat.x)<62&&!P.vx){Cat.anim=(Math.floor(G.t/9)%3===2)?'front':'sit';const f=floorAt(Cat.x,Cat.y,14);if(f&&!wetDeep(Cat.x,f.y)){Cat.y=f.y;Cat.face=Math.sign(P.x-Cat.x)||1;return}} run=Math.abs(tx-Cat.x)>70}
  const d=tx-Cat.x;
  if(!Cat.goal&&(Math.abs(d)>360||Math.abs(Cat.y-P.y)>150)&&P.st==='walk'){const f=floorAt(P.x-P.face*30,P.y,20);Cat.x=f?P.x-P.face*30:P.x;Cat.y=P.y;return}
  if(Math.abs(d)<4){if(Cat.goal){Cat.goal=null;const r=Cat.res;Cat.res=null;Cat.anim='sit';r&&r()}else{Cat.anim='sit';const f=floorAt(Cat.x,Cat.y,60);if(!f&&P.st==='walk'){Cat.x=P.x;Cat.y=P.y}else if(f&&Math.abs(f.y-Cat.y)>10)catHop2(Cat.x,f.y)}return}
  const dir=Math.sign(d);Cat.face=dir;const sp=run?140:Math.min(70,Math.abs(d)*3+14);const nx=Cat.x+dir*sp*dt;const f=floorAt(nx,Cat.y,12);
  if(!f||f.y>Cat.y+14||wallAt(nx+dir*6,Cat.y)||wetDeep(nx,f.y)){ /* leap to the next footing */
    for(let k=12;k<=190;k+=4){const x=Cat.x+dir*k,g=floorAt(x,Cat.y,120);if(g&&!wetFloor(x,g.y)&&(k>20||Math.abs(g.y-Cat.y)>10)&&!wallAt(x+dir*4,g.y)){catHop2(x+dir*8,(floorAt(x+dir*8,g.y,16)||g).y);return}}
    if(Cat.goal){Cat.x=Cat.goal.x;const g=floorAt(Cat.x,Cat.y,200);if(g)Cat.y=g.y}else if(P.st==='walk'){Cat.anim='sit'} return}
  Cat.x=nx;Cat.y=f.y;Cat.dist+=sp*dt;Cat.anim=sp>90?'run':'walk';
}
function catHop2(x,y){Cat.arc={x0:Cat.x,y0:Cat.y,x1:x,y1:y,h:26+Math.abs(Cat.y-y)*.25,t:0,dur:.5,res:null}}
/* ---------- speech ---------- */
function say(who,text,voice='v_yovar'){return new Promise(res=>{P.crouch=false;dlg={who,text,voice,t:0,n:0,res,opts:null};Snd.play('page',.4)})}
function ask(who,text,opts,voice='v_giant'){return new Promise(res=>{dlg={who,text,voice,t:0,n:0,res,opts,rects:[]};Snd.play('page',.4)})}
function think(text){banner={text,t:0,dur:2.6,head:true}}
const me=()=>({x:P.x,y:P.y-86}), cat_=()=>({x:Cat.x,y:Cat.y-48});
function wrap(text,max){const out=[];for(const part of text.split('\n')){let l='';for(const w of part.split(' ')){const t=l?l+' '+w:w;if(cx.measureText(t).width>max&&l){out.push(l);l=w}else l=t}out.push(l)}return out}
function rr(x,y,w,h,r){cx.beginPath();cx.moveTo(x+r,y);cx.arcTo(x+w,y,x+w,y+h,r);cx.arcTo(x+w,y+h,x,y+h,r);cx.arcTo(x,y+h,x,y,r);cx.arcTo(x,y,x+w,y,r);cx.closePath()}
const FONT=s=>`600 ${s}px "Noto Sans",Roboto,"DejaVu Sans",system-ui,sans-serif`;
const sx=x=>(x-Cam.x)*Cam.z*SC, sy=y=>(y-Cam.y)*Cam.z*SC;
function drawDialog(dt){
  if(!dlg)return; const d=dlg; d.t+=dt; const n=Math.min(d.text.length,Math.floor(d.t*34)); if(n>d.n){if(Math.floor(n/4)>Math.floor(d.n/4)&&n<d.text.length)Snd.play(d.voice,.5,rnd(.9,1.12));d.n=n}
  const who=typeof d.who==='function'?d.who():d.who; cx.font=FONT(21);
  const lines=wrap(d.text,Math.min(430,W*SC-80)); const w=Math.max(...lines.map(l=>cx.measureText(l).width))+36, h=lines.length*27+22;
  let ow=0,oh=0; if(d.opts){cx.font=FONT(20);ow=Math.max(...d.opts.map(o=>cx.measureText(o).width))+48;oh=d.opts.length*52+10;cx.font=FONT(21)}
  const px=who?sx(who.x):W, py=who?sy(who.y):150; let x=clamp(px-w/2,14,W*SC-w-14), y=clamp(py-h-18,14,540-h-oh-14);
  cx.fillStyle='#281a2c';rr(x+4,y+5,w,h,14);cx.fill();cx.fillStyle='#fffaec';rr(x,y,w,h,14);cx.fill();cx.lineWidth=2.5;cx.strokeStyle='#281a2c';cx.stroke();
  const tx=clamp(px,x+24,x+w-24);cx.beginPath();cx.moveTo(tx-11,y+h-1);cx.lineTo(tx-3,y+h+15);cx.lineTo(tx+12,y+h-1);cx.fillStyle='#fffaec';cx.fill();
  cx.fillStyle='#2c1c2e';cx.textBaseline='top';let left=n;lines.forEach((l,i)=>{cx.fillText(l.slice(0,Math.max(0,left)),x+18,y+13+i*27);left-=l.length+1});
  if(n>=d.text.length&&!d.opts&&d.t%1<.6){cx.fillStyle='#c8783c';cx.beginPath();cx.moveTo(x+w-24,y+h-14);cx.lineTo(x+w-12,y+h-14);cx.lineTo(x+w-18,y+h-7);cx.fill()}
  if(d.opts&&n>=d.text.length){d.rects=[];cx.font=FONT(20);const ox=clamp(W-ow/2,14,W*SC-ow-14);let yy=Math.min(540-oh-6,Math.max(y+h+24,300));
    d.opts.forEach((o,i)=>{const r=[ox,yy+i*52,ow,44];d.rects.push(r);cx.fillStyle='rgba(36,24,44,.93)';rr(...r,12);cx.fill();cx.strokeStyle='#e0b46e';cx.lineWidth=2;cx.stroke();cx.fillStyle='#fff4dc';cx.textAlign='center';cx.fillText(o,ox+ow/2,r[1]+11);cx.textAlign='left'})}
}
function tapDialog(p){const d=dlg;if(d.n<d.text.length){d.t=99;return}
  if(d.opts){const X=p.key?-1:p.x*SC,Y=p.key?-1:p.y*SC;let i=(d.rects||[]).findIndex(r=>X>=r[0]&&X<=r[0]+r[2]&&Y>=r[1]-4&&Y<=r[1]+r[3]+4);if(p.key)i=d.auto??0;if(i<0)return;dlg=null;Snd.play('page',.6,1.3);d.res(i);return}
  if(d.t<.35)return; dlg=null;d.res()}
/* ---------- gesture teacher: a ghost fingertip beside the thing ---------- */
function setHint(type,x,y,text){hint={type,x,y,text,f:G.frame}}
function drawHint(){
  if(!hint||hint.f<G.frame-1||dlg)return; const h=hint,t=G.t%1.5/1.5; let X=clamp(sx(h.x),70,W*SC-70),Y=clamp(sy(h.y),70,470),dx=0,dy=0,press=0;
  const u=ease(Math.min(1,t/.7));
  if(h.type==='right')dx=u*64-32; if(h.type==='left')dx=32-u*64; if(h.type==='up')dy=34-u*68; if(h.type==='down')dy=u*68-34; if(h.type==='tap'){press=t%.5<.2?1:0} if(h.type==='hold')press=1;
  if(h.type==='rub')dx=Math.sin(G.t*11)*30; if(h.type==='circle'){dx=Math.cos(G.t*4)*28;dy=Math.sin(G.t*4)*28} if(h.type==='drag'){press=t<.25?1:0;dx=t<.25?-30:ease((t-.25)/.6)*70-30} if(h.type==='move'){dx=Math.sin(G.t*2.4)*40;dy=Math.cos(G.t*3.1)*24}
  cx.save();cx.globalAlpha=h.type==='tap'||h.type==='hold'?.95:Math.min(1,3*(1-Math.max(0,t-.75)*4))*.95;
  if(h.type!=='tap'&&h.type!=='hold'){cx.strokeStyle='rgba(255,248,220,.35)';cx.lineWidth=14;cx.lineCap='round';cx.beginPath();cx.moveTo(X+dx*.2,Y+dy*.2);cx.lineTo(X+dx,Y+dy);cx.stroke()}
  X+=dx;Y+=dy; if(press||h.type==='hold'){cx.strokeStyle='#fff6d8';cx.lineWidth=3;cx.beginPath();cx.arc(X,Y,20+(h.type==='hold'?(G.t*30)%16:6),0,7);cx.stroke()}
  cx.translate(X,Y);cx.rotate(-.5);cx.fillStyle='#fff4dc';cx.strokeStyle='#2c1c2e';cx.lineWidth=3;rr(-8,-6,16,40,8);cx.stroke();cx.fill();rr(-13,24,28,24,10);cx.stroke();cx.fill();cx.restore();
  if(h.text){cx.save();cx.font=FONT(18);const w=cx.measureText(h.text).width;const bx=clamp(sx(h.x)-w/2,16,W*SC-w-16),by=Math.min(505,clamp(sy(h.y),70,470)+62);cx.fillStyle='rgba(30,20,38,.78)';rr(bx-12,by-6,w+24,32,10);cx.fill();cx.fillStyle='#fff4dc';cx.textBaseline='top';cx.fillText(h.text,bx,by);cx.restore()}
}
/* ---------- particles ---------- */
function dust(x,y,n=6,c='#d8c49c'){for(let i=0;i<n;i++)parts.push({x:x+rnd(-8,8),y:y-rnd(0,3),vx:rnd(-22,22),vy:rnd(-24,-4),g:50,life:rnd(.25,.6),c,r:rnd(1,2.4)})}
function splashFx(x,y,n=14){for(let i=0;i<n;i++)parts.push({x:x+rnd(-8,8),y,vx:rnd(-40,40),vy:rnd(-110,-20),g:300,life:rnd(.3,.8),c:Math.random()<.5?'#e8fcff':'#8cd4e8',r:rnd(1,2)})}
function sparkle(x,y,n=24,c='#fff0a8'){for(let i=0;i<n;i++){const a=rnd(0,6.3),v=rnd(10,60);parts.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-20,g:20,life:rnd(.5,1.3),c,r:rnd(1,2),glow:1})}}
function drawParts(dt){for(let i=parts.length-1;i>=0;i--){const p=parts[i];p.life-=dt;if(p.life<=0){parts.splice(i,1);continue}p.vy+=(p.g||0)*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;cx.globalAlpha=Math.min(1,p.life*3);cx.fillStyle=p.c;const r=p.r*Cam.z*SC;if(p.o){cx.strokeStyle=p.c;cx.lineWidth=1.5;cx.beginPath();cx.arc(sx(p.x),sy(p.y),r,0,7);cx.stroke()}else cx.fillRect(sx(p.x)-r/2,sy(p.y)-r/2,r,r)}cx.globalAlpha=1}
/* ---------- sprites ---------- */
function spr(name,row,i,x,y,flip,o={}){const m=DATA.sprites[name],im=IMG[name];if(!m||!im)return;const r=m.rows[row],f=((i%r[1])+r[1])%r[1],k=(o.k||1)*Cam.z*SC;cx.save();cx.translate(sx(x),sy(y));if(o.rot)cx.rotate(o.rot);if(flip)cx.scale(-1,1);if(o.a!==undefined)cx.globalAlpha=o.a;cx.drawImage(im,f*m.w,r[0]*m.h,m.w,m.h,-m.ax*k,-m.ay*k,m.w*k,m.h*k);cx.restore()}
function img(name,x,y,o={}){const im=IMG[name];if(!im)return;const k=(o.k||1)*Cam.z*SC,w=im.width,h=im.height,ax=o.ax??.5,ay=o.ay??1;cx.save();cx.translate(sx(x),sy(y));if(o.rot)cx.rotate(o.rot);if(o.flip)cx.scale(-1,1);if(o.a!==undefined)cx.globalAlpha=o.a;cx.drawImage(im,-w*ax*k,-h*ay*k,w*k,h*k);cx.restore()}
/* one smooth arm from the body to the hand, so that no giant's hand ever floats alone */
const PAT={}, MOSSC=['#3c5c34','#5c7c3c','#86a048','#b0bc5c'];
function limb(skin,a,m,b,w0,w1,o={}){const im=IMG[skin];if(!im)return;const N=22,L=[],R=[],C=[],s=Cam.z*SC;
  for(let i=0;i<=N;i++){const u=i/N,v=1-u,x=v*v*a[0]+2*v*u*m[0]+u*u*b[0],y=v*v*a[1]+2*v*u*m[1]+u*u*b[1],dx=v*(m[0]-a[0])+u*(b[0]-m[0]),dy=v*(m[1]-a[1])+u*(b[1]-m[1]),l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l,w=lerp(w0,w1,u)/2*(1+.07*Math.sin(u*9.4));
    const up=ny>0?-1:1;C.push([x,y,nx*up,ny*up,w]);L.push([x+nx*up*w,y+ny*up*w]);R.push([x-nx*up*w,y-ny*up*w])}
  const path=()=>{cx.beginPath();L.forEach((p,i)=>i?cx.lineTo(sx(p[0]),sy(p[1])):cx.moveTo(sx(p[0]),sy(p[1])));const e=C[N];cx.quadraticCurveTo(sx(e[0]+(b[0]-m[0])*.12),sy(e[1]+(b[1]-m[1])*.12),sx(R[N][0]),sy(R[N][1]));for(let i=N-1;i>=0;i--)cx.lineTo(sx(R[i][0]),sy(R[i][1]));cx.closePath()};
  cx.save();path();cx.strokeStyle=o.edge||'#1e262a';cx.lineWidth=2.4*s;cx.lineJoin='round';cx.stroke();
  const pat=PAT[skin]||(PAT[skin]=cx.createPattern(im,'repeat'));pat.setTransform(new DOMMatrix([s,0,0,s,sx(a[0]),sy(a[1])]));cx.fillStyle=pat;cx.fill();cx.clip();
  const band=(k,w,c)=>{cx.beginPath();C.forEach((p,i)=>{const X=sx(p[0]+p[2]*p[4]*k),Y=sy(p[1]+p[3]*p[4]*k);i?cx.lineTo(X,Y):cx.moveTo(X,Y)});cx.strokeStyle=c;cx.lineWidth=w*s;cx.lineCap='round';cx.stroke()};
  band(-.85,w1*.42,'rgba(10,10,20,.34)');band(.55,w1*.2,o.light||'rgba(200,220,190,.25)');
  if(o.moss)for(let i=0;i<o.moss;i++){const p=C[1+(i*7)%(N-2)],k=.45+((i*37)%50)/100,j=((i*53)%17)-8;disc(p[0]+p[2]*p[4]*k+j,p[1]+p[3]*p[4]*k,1.2+(i%4)*.6,(o.cols||MOSSC)[i%4])}
  cx.restore()}
const BUSH={};
function bush(x,y,w,h,cols,seed){const key=[w,h,cols,seed].join();let c=BUSH[key];if(!c){c=BUSH[key]=document.createElement('canvas');c.width=w+12;c.height=h+10;const q=c.getContext('2d');let s=seed*7919+13;const R=()=>(s=(s*16807)%2147483647)/2147483647;
    const leaf=(lx,ly,col)=>{q.fillStyle=col;const d=R()<.5?1:-1;q.fillRect(lx|0,ly|0,3,2);q.fillRect((lx+d)|0,(ly-1)|0,2,1);q.fillRect((lx+1-d)|0,(ly+2)|0,2,1)};
    q.strokeStyle='#3c2c24';q.lineWidth=2;for(let i=0;i<5;i++){q.beginPath();q.moveTo(c.width/2+(R()-.5)*8,c.height-2);q.lineTo(c.width/2+(R()-.5)*w*.8,c.height-4-R()*h*.8);q.stroke()}
    const n=w*h/6|0;for(let i=0;i<n;i++){const a=R()*Math.PI*2,r=Math.sqrt(R()),lx=c.width/2+Math.cos(a)*r*w/2*(1+.12*Math.sin(a*5+seed)),ly=c.height-5-h/2+Math.sin(a)*r*h/2*(1+.15*Math.sin(a*7));
      const t=(i/n)*.55+(1-(ly/c.height))*.45+(R()-.5)*.2;leaf(lx,Math.min(c.height-4,ly),cols[Math.max(0,Math.min(cols.length-1,t*cols.length|0))])}
    for(let i=0;i<5;i++){q.fillStyle=cols[cols.length-1];q.fillRect(8+R()*(w-6)|0,4+R()*h*.6|0,1,1)}}
  cx.drawImage(c,sx(x-c.width/2),sy(y-c.height+3),c.width*Cam.z*SC,c.height*Cam.z*SC)}
function box(x,y,w,h,c){cx.fillStyle=c;cx.fillRect(sx(x),sy(y),w*Cam.z*SC,h*Cam.z*SC)}
function disc(x,y,r,c){cx.fillStyle=c;cx.beginPath();cx.arc(sx(x),sy(y),Math.max(0,r*Cam.z*SC),0,7);cx.fill()}
function line(x0,y0,x1,y1,w,c){cx.strokeStyle=c;cx.lineWidth=w*Cam.z*SC;cx.lineCap='round';cx.beginPath();cx.moveTo(sx(x0),sy(y0));cx.lineTo(sx(x1),sy(y1));cx.stroke()}
function glow(x,y,r,c,a){const X=sx(x),Y=sy(y),R=r*Cam.z*SC,g=cx.createRadialGradient(X,Y,0,X,Y,R);g.addColorStop(0,`rgba(${c},${a})`);g.addColorStop(1,`rgba(${c},0)`);cx.save();cx.globalCompositeOperation='lighter';cx.fillStyle=g;cx.fillRect(X-R,Y-R,R*2,R*2);cx.restore()}
function eye(x,y,r,o={}){ /* a huge living eye that watches the hero */
  const lid=o.lid||'#5c6a68';if(o.blink){disc(x,y,r*.9,lid);line(x-r,y+2,x+r,y+4,3,'#2c2430');return}
  cx.fillStyle='#262c34';cx.beginPath();cx.ellipse(sx(x),sy(y),(r+2)*Cam.z*SC,(r*.8+2)*Cam.z*SC,0,0,7);cx.fill();cx.fillStyle='#f4ecd6';cx.beginPath();cx.ellipse(sx(x),sy(y),r*Cam.z*SC,r*.8*Cam.z*SC,0,0,7);cx.fill();
  const t=o.look||{x:P.x,y:P.y-50},dx=t.x-x,dy=t.y-y,l=Math.hypot(dx,dy)||1,gx=x+dx/l*r*.5,gy=y+dy/l*r*.4;disc(gx,gy,r*.3,o.iris||'#c8862c');disc(gx,gy,r*.16,'#181018');disc(gx-r*.1,gy-r*.12,r*.07,'#fff');
  cx.fillStyle=lid;cx.beginPath();cx.ellipse(sx(x),sy(y),(r+2)*Cam.z*SC,(r*.8+2)*Cam.z*SC,0,Math.PI*1.18,Math.PI*1.82);cx.fill()}
/* ---------- background ---------- */
const SKY={forest:['#5c86c4','#a4c0e4','#f4d4bc'],gorge:['#5478b4','#98b0d4','#f0c8a4'],steppe:['#6c98d0','#b8d0e8','#fce4b4'],river:['#5890cc','#a8d0e8','#f8dcc0'],night:['#080c26','#141e48','#34346a'],
 marsh:['#586870','#8c9c9c','#b8c0b4'],grove:['#6c8cc0','#d4c4c8','#ffd8a4'],cave:['#0c0a18','#18142c','#241c38'],deep:['#2c94b0','#125a7c','#061c34'],pass:['#4c70b8','#d8a8b0','#ffc884'],
 storm:['#0e101e','#2a2e44','#585c70'],giant:['#524888','#c4889c','#ffc690'],dawn:['#2c3874','#a47498','#f8b886'],village:['#5c8cd0','#b8d4ec','#ffe4bc']};
const LAY={forest:[['m1',.05],['m2',.11],['f1',.22],['forest',.45]],gorge:[['m1',.05],['m2',.1],['spires',.28],['spires2',.5]],steppe:[['m1',.05],['m2',.1],['f1',.2],['hills',.4]],
 river:[['m1',.05],['m2',.12],['f1',.34],['forest',.55]],night:[['m1',.05],['m2',.1],['forest',.32],['forest2',.56]],marsh:[['m1',.04],['swamp',.24],['swamp2',.5]],
 grove:[['m1',.05],['f1',.2],['forest',.36],['forest2',.58]],cave:[['cave1',.28],['cave2',.56]],deep:[['deep1',.3],['deep2',.6]],pass:[['m1',.04],['m2',.09],['f1',.18],['hills',.36]],
 storm:[['m1',.04],['m2',.09],['spires',.28],['spires2',.5]],giant:[['m1',.04],['m2',.09],['f1',.2]],dawn:[['m1',.05],['m2',.1],['f1',.22]],village:[['m1',.05],['m2',.1],['f1',.22],['forest',.45]]};
/* haze that fades in softly: never a hard flat band across the sky */
/* a stack of rough boulders: whatever hangs in the air gets something real to rest on */
function stack(x,top,bot,w,seed){let y=bot+4,i=0;const s=()=>Cam.z*SC;while(y>top+2){let h=19+(i*13+seed*5)%12;if(y-h<top+14)h=y-top;const t=(bot-y)/(bot-top+1),hw=w*(.66-.24*t)+((i*7+seed)%6-3),ox=x+((i*17+seed*3)%11-5);
    const blob=(g,c)=>{cx.fillStyle=c;cx.beginPath();for(let k=0;k<10;k++){const a=k/10*Math.PI*2,j=1+.16*Math.sin(k*2.7+i*3+seed),X=sx(ox+Math.cos(a)*(hw-g)*j-g*.2),Y=sy(y-h/2+Math.sin(a)*(h/2+3-g)*j-g*.4);k?cx.lineTo(X,Y):cx.moveTo(X,Y)}cx.closePath();cx.fill()};
    blob(0,'#2c2228');blob(1.4,i%2?'#645248':'#74625a');blob(5,i%2?'#7c6a5c':'#8c7a68');box(ox-hw*.5,y-h+1,hw*.8,1.8,'#bca890');box(ox-hw*.2,y-h*.45,hw*.5,1.3,'#4c3c40');box(ox+hw*.25,y-h*.75,2,h*.35,'#52423e');if((i+seed)%2)box(ox-hw*.7,y-h+3,6,2.4,'#6c8a3a');y-=h-2;i++}}
function veil(y,c,a){const g=cx.createLinearGradient(0,y,0,y+150);g.addColorStop(0,`rgba(${c},0)`);g.addColorStop(1,`rgba(${c},${a})`);cx.fillStyle=g;cx.fillRect(0,y,W*SC,540-y)}
function drawBack(){
  const b=Z.sky||Z.biome,s=SKY[Z.biome],g=cx.createLinearGradient(0,0,0,540);g.addColorStop(0,s[0]);g.addColorStop(.5,s[1]);g.addColorStop(.85,s[2]);cx.fillStyle=g;cx.fillRect(0,0,W*SC,540);
  if(STORMY.includes(Z.biome))stormClouds();
  if(Z.biome==='night'){for(let i=0;i<110;i++){const x=(i*173.3)%(W*SC),y=(i*97.7)%330;cx.globalAlpha=.35+.5*Math.abs(Math.sin(G.t*(.5+i%5*.23)+i));cx.fillStyle=i%7?'#fff':'#ffe0a0';cx.fillRect(x,y,i%11?2:4,i%11?2:4)}cx.globalAlpha=1;cx.fillStyle='#f4ecd0';cx.beginPath();cx.arc(W*SC*.8,86,30,0,7);cx.fill()}
  if(['forest','steppe','river','pass','gorge','grove','giant','dawn','village'].includes(Z.biome)){for(let i=0;i<6;i++){const im=IMG['cloud'+i];if(!im)continue;const k=2*(1+(Cam.z-1)*.1);const x=((i*263+G.t*(4+i)-Cam.x*.05)%(W+260)+W+260)%(W+260)-150;cx.drawImage(im,x*SC,(14+(i*37)%90)*k,im.width*k,im.height*k)}}
  if(Z.biome==='deep'){cx.save();cx.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const x=((i*310-Cam.x*.5)%1400+1400)%1400-200+Math.sin(G.t*.4+i)*40;cx.fillStyle='rgba(140,230,255,.05)';cx.beginPath();cx.moveTo(x,0);cx.lineTo(x+70,0);cx.lineTo(x+250,540);cx.lineTo(x+120,540);cx.fill()}cx.restore()}
  for(const [n,p] of LAY[Z.biome]){const im=IMG[n];if(!im)continue;const k=(1+(Cam.z-1)*(.25+p*.75))*SC,tw=im.width*k,th=im.height*k;let dy=540-th; if(Z.biome==='deep')dy=-(Cam.y*p+210*(1-p))*k+0; else if(n==='m1')dy+=0;
    let off=Cam.x*p*k+ (n==='m1'?60:0), i=Math.floor(off/tw); for(let x=i*tw-off;x<W*SC;x+=tw,i++){if(i&1){cx.save();cx.translate(x+tw,dy);cx.scale(-1,1);cx.drawImage(im,0,0,tw+1,th);cx.restore()}else cx.drawImage(im,x,dy,tw+1,th)}
    if(n==='f1'&&Z.biome!=='forest'){const y0=dy+175*k;const g2=cx.createLinearGradient(0,y0,0,540);g2.addColorStop(0,'#5f6e4c');g2.addColorStop(1,Z.biome==='pass'||Z.biome==='steppe'?'#8c7c4c':'#3c5438');cx.fillStyle=g2;cx.fillRect(0,y0,W*SC,540-y0)}
    if(Z.biome==='storm')veil(Math.max(0,dy+th*.1),'14,18,36',.3);
    if(Z.biome==='night'&&n!=='forest2')veil(Math.max(0,dy+th*.12),'16,22,70',.34)}
  if(Z.biome==='deep'){const wy=sy(Z.water[0][2]);if(wy>0){const g3=cx.createLinearGradient(0,wy-260,0,wy);g3.addColorStop(0,'#5c86c4');g3.addColorStop(1,'#f4d4bc');cx.fillStyle=g3;cx.fillRect(0,0,W*SC,wy);for(const n of ['m1','m2']){const im=IMG[n],tw=im.width*SC;let off=Cam.x*(n==='m1'?.05:.12)*SC,i=Math.floor(off/tw);for(let x=i*tw-off;x<W*SC;x+=tw){cx.drawImage(im,0,0,im.width,190,x,wy-380,tw+1,380)}}}}
  if(Z.biome==='marsh')veil(110,'190,204,196',.24);
  {const k={rain:.42,rainforest:.5,ravine:.42,cliffrain:.42,dusk:.1}[Z.biome];if(k){cx.fillStyle=`rgba(28,38,58,${k*(.6+.4*Math.max(Wx.rain,Wx.target.rain))})`;cx.fillRect(0,0,W*SC,540)}}
}
function drawWater(){for(const w of Z.water){if(Z.name==='lake'){cx.fillStyle='rgba(30,130,170,.20)';cx.fillRect(sx(w[0]),sy(w[2]),(w[1]-w[0])*Cam.z*SC,600);for(let x=w[0];x<w[1];x+=9)box(x,w[2]+Math.sin(x/17+G.t*2)*2,8,2,'#d8f8ff');continue}
    const x0=Math.max(w[0],Cam.x-10),x1=Math.min(w[1],Cam.x+W/Cam.z+10);if(x1<=x0)continue;const col=Z.biome==='marsh'?'rgba(54,86,70,.84)':Z.biome==='night'?'rgba(20,54,96,.66)':'rgba(34,136,170,.74)';
    box(x0,w[2],x1-x0,40,col);box(x0,w[2]+16,x1-x0,24,'rgba(8,40,60,.4)');for(let x=Math.floor(x0/7)*7;x<x1-6;x+=7)box(x,w[2]+Math.sin(x/13+G.t*3)*1.2,6,1.4,'rgba(220,250,255,.8)');
    for(let i=0;i<(x1-x0)/14;i++){const x=w[0]+((i*47.7+G.t*(14+i%9*3)*(Z.biome==='marsh'?.2:1))%(w[1]-w[0]));if(x>x0&&x<x1-8)box(x,w[2]+5+(i*13)%30,4+i%7,1,'rgba(180,230,240,.55)')}}}
function drawBanks(){if(Z.name!=='camp')return;const poly=(pts,c)=>{cx.fillStyle=c;cx.beginPath();pts.forEach(([x,y],i)=>i?cx.lineTo(sx(x),sy(y)):cx.moveTo(sx(x),sy(y)));cx.closePath();cx.fill()};
  for(const w of Z.water)for(const [e,d] of [[w[0],1],[w[1],-1]]){const P_=(a)=>a.map(([u,v])=>[e+d*u,v]);
    poly(P_([[-2,229],[9,230],[17,234],[24,236],[27,242],[22,247],[24,256],[15,264],[17,280],[-2,280]]),'#1c2c30');poly(P_([[-2,229],[8,231],[14,235],[21,238],[18,245],[19,254],[10,263],[11,280],[-2,280]]),'#2c4234');
    for(let k=0;k<16;k++)box(e+d*(1+k*7%13),236+k*11%34,d*3,1.6,k%3?'#3c5240':'#18282c');
    for(const [u,v,r] of [[19,238,5],[9,252,3.6],[25,247,3]]){disc(e+d*u,v+1,r,'#101c24');disc(e+d*u-.5,v,r*.86,'#44545a');box(e+d*u-r*.6,v-r*.6,r,1.3,'#7c8c8c')}
    for(let k=0;k<11;k++){const u=-3+k*2.2,y=229+Math.max(0,u-8)*.45;line(e+d*u,y+1,e+d*(u+(k%3-1)*2.5),y-4-k*5%8,1.2,['#4c6c58','#2c4c4c','#5c8464'][k%3])}}}
const STORMY=['rain','rainforest','ravine','cliffrain','dusk'];
Object.assign(SKY,{meadow:['#5c8cd0','#b8d4ec','#ffe4bc'],room:['#2c2030','#3c2c3c','#4c3848'],dusk:['#30346c','#b4688c','#ffb06c'],rain:['#363e50','#58667a','#8896a2'],rainforest:['#141c2a','#24383e','#44585a'],ravine:['#2c364a','#4c5c72','#788a98'],cliffrain:['#242c3c','#44505e','#78889a'],desert:['#6cacdc','#e8dcb4','#ffdc9c'],ruin:['#5c5470','#a4887e','#ecb48c'],frozen:['#908a74','#bcb498','#dcd2b0'],golden:['#486a58','#c4b672','#ffe8a0']});
Object.assign(LAY,{meadow:[['m1',.05],['m2',.11],['f1',.22],['forest',.45]],room:[],dusk:[['m1',.05],['m2',.11],['f1',.22],['forest',.45]],rain:[['m1',.05],['m2',.11],['f1',.22],['forest',.45]],rainforest:[['forest',.2],['forest2',.5]],ravine:[['spires',.22],['spires2',.45]],cliffrain:[['spires',.2],['spires2',.42]],desert:[['dunes1',.08],['dunes2',.22],['dunes3',.45]],ruin:[['ruin2',.12],['ruin1',.32]],frozen:[['m1',.05],['vfar2',.14],['vfar1',.36]],golden:[['m2',.08],['f1',.2],['forest',.4],['gmist',.7]]});
/* drifting storm clouds: soft grey masses, thicker the heavier it rains */
function stormClouds(){const d=.35+Wx.rain*.5;for(let i=0;i<9;i++){const x=(((i*340-G.t*(6+i%4*3)*(.6+Wx.wind)-Cam.x*.04*SC)%(W*SC+700))+W*SC+700)%(W*SC+700)-300,y=30+(i*53)%150,r=170+(i*29)%110;const g=cx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(40,48,66,${d})`);g.addColorStop(.6,`rgba(60,70,90,${d*.5})`);g.addColorStop(1,'rgba(60,70,90,0)');cx.fillStyle=g;cx.fillRect(x-r,y-r*.6,r*2,r*1.2)}}
function drawTint(){if(Z.tint){cx.fillStyle=Z.tint;cx.fillRect(0,0,W*SC,540)}if(Z.gray){cx.save();cx.globalCompositeOperation='saturation';cx.fillStyle=`rgba(128,128,128,${Z.gray})`;cx.fillRect(0,0,W*SC,540);cx.restore()}
  const v=cx.createRadialGradient(W,300,W*.5,W,300,W*1.15);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,`rgba(8,10,20,${.28+Wx.rain*.2})`);cx.fillStyle=v;cx.fillRect(0,0,W*SC,540)}
function drawAmbient(dt){const b=Z.biome,vw=W/Cam.z;const add=o=>parts.length<260&&parts.push(o);
  if((b==='forest'||b==='gorge'||b==='steppe'||b==='pass'||b==='grove'||b==='giant'||b==='dawn'||b==='village')&&Math.random()<dt*3)add({x:Cam.x+rnd(0,vw+80),y:rnd(20,160),vx:rnd(-30,-8),vy:rnd(8,22),life:6,c:['#ffd860','#e89c40','#b8d060','#fff0c0'][Math.random()*4|0],r:rnd(1.2,2.4)});
  if((b==='night'||b==='marsh')&&Math.random()<dt*3.5)add({x:Cam.x+rnd(0,vw),y:rnd(130,225),vx:rnd(-8,8),vy:rnd(-8,6),life:rnd(2,5),c:b==='night'?'#d8ff80':'#a0f0d0',r:1.6,glow:1});
  if(b==='cave'&&Math.random()<dt*2)add({x:Cam.x+rnd(0,vw),y:rnd(0,40),vx:0,vy:20,g:240,life:1,c:'#8cc8f0',r:1.4});
  if(b==='deep'&&Math.random()<dt*7)add({x:Cam.x+rnd(0,vw),y:Cam.y+rnd(100,300),vx:rnd(-3,3),vy:rnd(-22,-8),life:5,c:'#a8e8f8',r:rnd(.8,1.8),o:1})}
function drawPits(){if(Z.biome==='deep'||Z.name==='river')return;const seg=Z.segs;for(let i=0;i<seg.length-1;i++){const a=seg[i],b=seg[i+1],x0=a[1],x1=b[0];if(x1-x0<8||waterAt((x0+x1)/2))continue;const y0=Math.min(a[3],b[2]);const g=cx.createLinearGradient(0,sy(y0),0,sy(y0+46));g.addColorStop(0,'rgba(44,30,34,.9)');g.addColorStop(1,'#0c080e');cx.fillStyle=g;cx.fillRect(sx(x0)-1,sy(a[3]+3),(x1-x0)*Cam.z*SC+2,600);
    for(let k=0;k<9;k++){box(x0-1,a[3]+3+k*8,3+(k*7)%6,7,k%2?'#6c5a50':'#8a7464');box(x1-3-(k*5)%6,b[2]+3+k*8,4+(k*5)%6,7,k%2?'#54443e':'#7a6458')}}}
/* ---------- one frame ---------- */
function drawWorld(dt){
  drawBack();drawSky();drawWeatherBack();
  Z.behind&&Z.behind(dt);
  const s=Cam.z*SC,gi=IMG['g_'+Z.name],di=IMG['d_'+Z.name];
  if(di)drawDecorSway(di);
  drawPits();
  Z.mid&&Z.mid(dt);
  if(gi)cx.drawImage(gi,sx(0),sy(0),gi.width*s,gi.height*s);
  drawPuddles();
  for(const o of Z.objs)if(!o.off&&o.draw&&!o.front)o.draw(o);
  /* shadows, cat, hero */
  if(!G.swim&&P.st==='walk'&&!P.hidden&&!Z.noHero){cx.fillStyle='rgba(16,22,30,.32)';cx.beginPath();cx.ellipse(sx(P.x),sy(P.y),15*s,3*s,0,0,7);cx.fill()}
  if(!Z.noHero){
    const cf=Cat.anim==='run'?Math.floor(Cat.dist/50*16):Cat.anim==='walk'?Math.floor(Cat.dist/30*16):Math.floor((Cat.t||0)*5);
    if(!Cat.hidden)spr('cat',Cat.anim,cf,Cat.x,Cat.y+(G.swim?0:0),Cat.face<0&&Cat.anim!=='front'&&Cat.anim!=='back',{rot:G.swim?Math.sin(G.t*3)*.1:0});
    if(!P.hidden){const [r,i]=heroFrame();spr('hero',r,i,P.x,P.y+(waterAt(P.x)&&!G.swim&&P.y>waterAt(P.x)[2]+2?1:0),P.face<0&&r!=='back');
      if(P.carry){const c=P.carry;img(c,P.x+P.face*22,P.y-34,{ay:.5,k:c.startsWith('shape')?.8:1})}}
  }
  (Z.sim?drawWater2():drawWater());drawBanks();drawGroundRain();
  for(const o of Z.objs)if(!o.off&&o.draw&&o.front)o.draw(o);
  Z.over&&Z.over(dt);
  drawAmbient(dt);drawParts(dt);drawWeatherFront(dt);
  if(!Z.noFront){const im=IMG.front;if(im&&Z.biome!=='cave'&&Z.biome!=='deep'){const k=(1+(Cam.z-1))*SC,tw=im.width*k;let off=Cam.x*1.5*k;for(let x=-(off%tw);x<W*SC;x+=tw)cx.drawImage(im,x,540-im.height*k+22*k,tw,im.height*k)}}
  drawTint();drawFlash();
  Z.screen&&Z.screen(dt);drawBlack();drawCaption();
}
function camera(dt){
  Cam.z+=(Cam.zt-Cam.z)*Math.min(1,dt*(Cam.zt<Cam.z?1.7:1.2));
  const vw=W/Cam.z,vh=H/Cam.z; let f=Cam.focus; let tx=f?f.x-vw/2:P.x-vw*(P.face>0?.38:.62); const zw=Z.w;
  tx=clamp(tx,0,Math.max(0,zw-vw)); Cam.sx=Cam.sx===undefined?tx:Cam.sx+(tx-Cam.sx)*Math.min(1,dt*2.6); Cam.x=clamp(Cam.sx,0,Math.max(0,zw-vw));
  if(Z.vcam){const ty=clamp((f?f.y:P.y)-vh*.7,-200,H-vh);Cam.sy=Cam.sy===undefined?ty:Cam.sy+(ty-Cam.sy)*Math.min(1,dt*3);Cam.y=clamp(Cam.sy,-200,H-vh)}else if(Z.biome==='deep'){const ty=clamp((f?f.y:P.y-34)-vh*.52,-80,480-vh);Cam.sy=Cam.sy===undefined?ty:Cam.sy+(ty-Cam.sy)*Math.min(1,dt*3);Cam.y=clamp(Cam.sy,-80,480-vh)}else Cam.y=H-vh;
  if(Cam.shake>0){Cam.shake-=dt;Cam.x+=Math.sin(G.t*70)*Cam.shake*5}
}
/* ---------- zone changes ---------- */
async function enterZone(name,x){
  waiters=[];parts=[];dlg=null;grab=null;hint=null;banner=null;In.drop();
  const d=DATA.zones[name];
  Z={name,w:d.w,biome:d.biome,segs:d.segs.map(a=>a.slice()),water:d.water.map(a=>[a[0],a[1],a[2]]),solids:[],blocks:[],objs:[],used:{},amb:{},loops:[],sim:true,puddles:null};weatherReset();waterInit();
  Object.assign(P,{x:x||60,vx:0,vy:0,face:1,st:'walk',pose:null,carry:null,lock:0,crouch:false,auto:null,hidden:false,landT:0});
  G.swim=false;Cam.z=Cam.zt=1;Cam.focus=null;Cam.sx=undefined;Cam.sy=undefined;Cam.shake=0;
  const f=floorAt(P.x,0,0)||{y:228};P.y=f.y;
  Object.assign(Cat,{x:P.x-30,y:P.y,face:1,anim:'sit',busy:false,goal:null,arc:null,hidden:false,pose:null});
  const c=floorAt(Cat.x,P.y,60);if(c)Cat.y=c.y;
  G.slot.zone=name;if(!x)G.slot.x=undefined;
  Snd.quiet();
  LEVELS[name].init(Z);
  checkpoint(P.x);
  fade={a:1,t:0,speed:1.1};
  LEVELS[name].start&&LEVELS[name].start(Z);Z.start&&Z.start();
}
async function nextZone(){if(Z.leaving)return;Z.leaving=true;P.lock=1;fade.t=1;fade.speed=1.6;const i=ORDER.indexOf(Z.name);await wait(.8);enterZone(ORDER[i+1],0)}
async function respawn(){if(Z.respawning)return;Z.respawning=true;fade.t=1;fade.speed=3;P.lock++;P.hidden=true;P.st='walk';P.y=228;await wait(.55);const x=Z.safe||G.slot.x||60;P.x=x;const f=floorAt(x,0,0);P.y=f?f.y:228;P.hidden=false;P.lock--;P.st='walk';Cat.x=x-26;Cat.y=P.y;Cat.arc=null;fade.t=0;Z.respawning=false;Z.onRespawn&&Z.onRespawn()}
/* ---------- gestures to actions ---------- */
function nearest(g){let b=null,bd=1e9;for(const o of Z.objs){if(o.off||o.g!==g||(o.when&&!o.when()))continue;const d=Math.abs(P.x-o.x);if(d<(o.r||40)&&d<bd&&Math.abs(P.y-(o.gy??o.y??P.y))<(o.ry||90)){b=o;bd=d}}return b}
function input(){
  while(In.q.length){const e=In.q.shift(),p=e.p;
    if(Z.input&&Z.input(e))continue;
    if(dlg){if(e.k==='tap')tapDialog(p);continue}
    if(P.lock&&!Z.freeInput)continue;
    if(e.k==='up'){const o=nearest('up');if(o){o.run(o)}else swipeUp()}
    else if(e.k==='down_swipe'){const o=nearest('down');if(o)o.run(o);else swipeDown()}
    else if(e.k==='tap'){const o=nearest('tap');const onCat=!p.key&&Math.hypot(p.x-sx(Cat.x)/SC,p.y-sy(Cat.y-22)/SC)<34*Cam.z;
      if(onCat&&!Cat.hidden){Snd.play(['meow','meow2','meow3'][Math.random()*3|0],.7);if(Z.onCat&&Z.onCat())continue;Snd.play('purr',.7);sparkle(Cat.x,Cat.y-38,8,'#ff9cb0')}
      else if(o)o.run(o);else if(Z.onTap)Z.onTap(p);else if(p.key&&Z.onCat)Z.onCat()}
    else if(e.k==='hold'){const o=nearest('hold');if(o){p.noJoy=!!o.noJoy;if(o.grab){const sd=o.side||-(Math.sign(o.x-P.x)||1);grab={o,p,off:-sd*Math.max(o.gap||44,Math.abs(o.x-P.x))};if(o.gap&&o.side)grab.off=-sd*o.gap;P.x=o.x-grab.off;if(o.sol)o.sol.off=true;P.face=Math.sign(o.x-P.x)||1;P.crouch=false;Snd.play('rope',.5)}else{Z.holding={o,p};o.start&&o.start(o)}}}
    else if(e.k==='release'){if(grab&&grab.p===p){const o=grab.o;grab=null;if(o.sol)o.sol.off=false;Snd.loop('drag',0,'fx',.05);o.drop&&o.drop(o)}if(Z.holding&&Z.holding.p===p){const o=Z.holding.o;Z.holding=null;o.end&&o.end(o)}}
    else if(e.k==='rub'){Z.onRub&&Z.onRub(p)}
    else if(e.k==='circle'){Z.onCircle&&Z.onCircle(e.d,p)}
  }
}
function step(dt){
  G.dt=dt;G.t+=dt;G.frame=(G.frame||0)+1;G.slot.time=(G.slot.time||0)+dt;
  In.update();input();
  updateHero(dt);
  if(grab){const o=grab.o;const nx=clamp(P.x+grab.off,o.min??-1e9,o.max??1e9);const moved=Math.abs(nx-o.x);o.x=nx;P.x=nx-grab.off;Snd.loop('drag',moved>.05?.6:0,'fx',.08);if(moved>.05&&Math.random()<.3)dust(o.x,P.y,2);o.moved&&o.moved(o)}
  updateCat(dt);
  for(const o of Z.objs)if(!o.off&&o.update)o.update(o,dt);
  Z.update&&Z.update(dt);weatherStep(dt);Z.sim&&waterStep(dt);
  for(let i=waiters.length-1;i>=0;i--){const w=waiters[i];if(w&&w.c()){waiters.splice(i,1);w.res()}}
  camera(dt);
}
function render(dt){
  cx.imageSmoothingEnabled=false;drawWorld(dt);drawHint();drawDialog(dt);
  if(banner){banner.t+=dt;if(banner.t>banner.dur)banner=null;else if(!dlg){cx.save();cx.globalAlpha=Math.min(1,banner.t*4,(banner.dur-banner.t)*3);cx.font=FONT(20);const w=cx.measureText(banner.text).width;const X=banner.head?clamp(sx(P.x)-w/2,16,W*SC-w-16):W-w/2,Y=banner.head?clamp(sy(P.y-100),16,480):60;cx.fillStyle='rgba(30,20,38,.8)';rr(X-14,Y-8,w+28,36,12);cx.fill();cx.fillStyle='#fff4dc';cx.textBaseline='top';cx.fillText(banner.text,X,Y-1);cx.restore()}}
  fade.a+=clamp(fade.t-fade.a,-dt*fade.speed,dt*fade.speed);if(fade.a>0){cx.fillStyle=`rgba(8,6,16,${fade.a})`;cx.fillRect(0,0,W*SC,540)}
}
