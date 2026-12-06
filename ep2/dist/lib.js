'use strict';
/* Episode two: shared helpers for the levels */
const ORDER=['field','bed','grave','rainroad','mill','grove','ravine','cliff','dunes','ruins','alchemy','valley','tree','oasis'];
const near=(x,r=40)=>Math.abs(P.x-x)<r;
const free=()=>!P.lock&&!dlg&&P.st==='walk';
async function cut(fn){P.lock++;P.crouch=false;P.vx=0;try{await fn()}finally{P.lock=Math.max(0,P.lock-1)}}
function triggers(list){return()=>{for(const t of list)if(!t.done&&P.x>=t.x&&free()&&!G.swim){t.done=true;t.fn()}}}
const add=o=>(Z.objs.push(o),o);
const hintAt=(type,x,y,text)=>setHint(type,x,y,text);
const hintPad=(type,text)=>setHint(type,Cam.x+(type==='tap'?W*.5:96)/Cam.z,Cam.y+(H-76)/Cam.z,text);
const gy=x=>{const f=floorAt(x,0,0)||floorAt(x,200,400);return f?f.y:228};
function exitAt(x){if(P.x>x&&!Z.leaving&&free())nextZone()}
const catSay=t=>say(cat_,t,'meow2');
const ambient=list=>{for(const [n,v] of list)Snd.loop(n,v)};
function oneShots(list){for(const o of list){o.t=(o.t??o.every*Math.random())-G.dt;if(o.t<0){o.t=o.every*(.6+Math.random());Snd.play(o.n,o.v,.9+Math.random()*.2,Math.random()*2-1)}}}
const N=(k,d=0)=>flag(k)||d;
const speak=(x,y)=>({x,y});               // a speech anchor
const LEVELS={};
/* a creature that lives in the picture: name, row, frames-per-second, position, flip */
function critter(name,row,fps,x,y,flip,o={}){spr(name,row,Math.floor((G.t+(o.ph||0))*fps),x,y,flip,o)}
/* ask a question and remember what the player chose: every answer is written into the saved flags, and later places read it */
async function pick(who,text,opts,flagKey,voice='v_yovar'){const i=await ask(who,text,opts,voice);if(flagKey)setFlag(flagKey,i+1);return i}
/* a quiet card across the screen */
function card(t,title,sub){const a=clamp(Math.min(t/1.2,(5-t)/1),0,1);if(a<=0)return;cx.save();cx.globalAlpha=a;cx.fillStyle='rgba(10,8,20,.6)';cx.fillRect(0,168,W*SC,150);cx.textAlign='center';cx.textBaseline='middle';cx.fillStyle='#ffe4a8';cx.font=FONT(44);cx.fillText(title,W,222);cx.fillStyle='#d8ccd8';cx.font=FONT(22);cx.fillText(sub,W,278);cx.restore()}
/* black screen with a line of words (time passes, thoughts) */
async function blackText(lines,hold=2.4){const t0=G.t;Z.black={lines,t0,hold};await wait(.9);for(let i=0;i<lines.length;i++){Z.black.i=i;await wait(hold)}Z.black=null}
function drawBlack(){const b=Z.black;if(!b)return;const t=G.t-b.t0;cx.save();cx.globalAlpha=clamp(t/.9,0,1);cx.fillStyle='#08060e';cx.fillRect(0,0,W*SC,540);cx.restore();
  if(b.i!==undefined){const u=(G.t-b.t0-.9)%b.hold;cx.save();cx.globalAlpha=clamp(Math.min(u/.7,(b.hold-u)/.7),0,1);cx.fillStyle='#f4e8d0';cx.font=FONT(26);cx.textAlign='center';cx.textBaseline='middle';cx.fillText(b.lines[b.i],W,270);cx.restore()}}
/* the walk of an old man leaning on the boy */
function boboLean(x,y,face,ph,rot=.08){spr('bobo','walk',ph,x,y,face<0,{rot:rot*face})}
function deeds(){const F=(G.slot&&G.slot.flags)||{};return[[F.hoopoeFree,'Ҳудҳудро аз хорбуттаҳо раҳо кардӣ'],[F.mill,'Бо пири осиёбон чархи осиёбро ҷунбондӣ'],[F.cub,'Тӯлаи рӯбоҳро аз байни санг баровардӣ'],[F.tortoise,'Бо сангпушти пир суҳбат кардӣ'],[F.child,'Кӯдаки гумшударо дар регзор ёфтӣ ва нони худро бо ӯ тақсим кардӣ'],[F.lampShared,'Чароғатро бо кӯрмуш тақсим кардӣ'],[F.village,'Деҳаи замони истодаро бедор кардӣ'],[F.planted,'Тухми зардолуро шинондӣ']].filter(x=>x[0]).map(x=>x[1])}

/* a quiet subtitle at the bottom of the picture */
async function caption(text,d=3){Z.cap={text,t0:G.t,d};await wait(d);Z.cap=null}
function drawCaption(){const c=Z&&Z.cap;if(!c)return;const t=G.t-c.t0,a=clamp(Math.min(t/.6,(c.d-t)/.6),0,1);cx.save();cx.globalAlpha=a;cx.font=FONT(22);const w=cx.measureText(c.text).width;cx.fillStyle='rgba(12,8,20,.7)';rr(W-w/2-20,452,w+40,40,12);cx.fill();cx.fillStyle='#f6ecd6';cx.textBaseline='middle';cx.textAlign='center';cx.fillText(c.text,W,473);cx.restore()}
