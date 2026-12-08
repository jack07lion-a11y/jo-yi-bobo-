'use strict';
/* Episode two: «Номаи шаҳри хомӯш» — seven places in a desert city that fell silent */
ORDER.push('e1','e2','e3','e4','e5','e6','e7');
const MELODY=[1,2,0,2];
let still=0;
const gust=()=>Math.sin(G.t*.9)>.25;
/* listening: stand still and the world draws its hidden sounds as rings */
function listenTick(dt){const ok=P.vx===0&&!dlg&&!P.lock&&P.st==='walk'&&!In.x&&!held();still=ok?still+dt:Math.max(0,still-dt*3);return clamp((still-1.2)/.8,0,1)}
function listenDraw(a,srcs){if(a<=0)return;cx.fillStyle=`rgba(20,16,56,${a*.42})`;cx.fillRect(0,0,W*SC,540);
  for(const s of srcs){if(s.on&&!s.on())continue;for(let k=0;k<3;k++){const u=((G.t*.55+k/3)%1),r=(8+u*70)*Cam.z*SC;cx.strokeStyle=`rgba(255,226,150,${a*(1-u)*.85})`;cx.lineWidth=3;cx.beginPath();cx.arc(sx(s.x),sy(s.y),r,0,7);cx.stroke()}
    cx.fillStyle=`rgba(255,240,190,${a*.9})`;cx.beginPath();cx.arc(sx(s.x),sy(s.y),4*Cam.z*SC,0,7);cx.fill()}}
function friend(name,rowMove,rowStay,off,k=1,fps=14){const o={x:P.x-off,face:1,d:0};return add({draw(){const tx=P.x-off*P.face;const dx=tx-o.x;if(Math.abs(dx)>6){o.x+=Math.sign(dx)*Math.min(Math.abs(dx),(Math.abs(dx)>60?112:58)*G.dt*1.1);o.d+=Math.abs(dx)>0?G.dt*60:0;o.face=Math.sign(dx)}
  const m=Math.abs(dx)>6;spr(name,m?rowMove:rowStay,m?Math.floor(o.d/43*16):Math.floor(G.t*5),o.x,gy(o.x),o.face<0,{k})}})}
function owlFly(y0,sp){add({front:true,draw(){const x=Cam.x+((G.t*sp)%(W/Cam.z+200))-100;spr('owl','fly',G.t*10|0,x,y0+Math.sin(G.t*1.3)*12,false)}})}
function markObj(x,y,i,seqRef,onTap){const o=add({g:'tap',x,y:228,r:34,when:()=>seqRef.on,run(){onTap(i)},draw(){const lit=o.lit>G.t;cx.save();cx.globalCompositeOperation='lighter';const g=cx.createRadialGradient(sx(x),sy(y),0,sx(x),sy(y),(lit?40:18)*Cam.z*SC);g.addColorStop(0,lit?'rgba(255,230,150,.95)':'rgba(255,214,130,.45)');g.addColorStop(1,'rgba(255,200,100,0)');cx.fillStyle=g;cx.beginPath();cx.arc(sx(x),sy(y),(lit?40:18)*Cam.z*SC,0,7);cx.fill();cx.restore();box(x-3,y-8,6,12,lit?'#fff4c0':'#e8c088');box(x-5,y+3,10,3,'#c8a070')}});o.lit=0;return o}
async function playMelody(marks,notes){for(const n of notes){marks[n].lit=G.t+.6;Snd.play('note'+n,.9);await wait(.7)}}
function endCard(z,t0,lines){return()=>{const t=G.t-t0();const a=clamp(t/1.5,0,1);cx.save();cx.fillStyle=`rgba(10,8,20,${a*.9})`;cx.fillRect(0,0,W*SC,540);cx.textAlign='center';cx.textBaseline='middle';cx.globalAlpha=clamp((t-1)/1.5,0,1);cx.fillStyle='#ffe4a8';cx.font=FONT(36);cx.fillText(lines[0],W,200);cx.fillStyle='#d8ccd8';cx.font=FONT(20);cx.fillText(lines[1],W,262);cx.fillText(lines[2],W,300);cx.restore()}}

/* ============ 1. the road at dawn: learn to listen ============ */
LEVELS.e1={init(z){
  z.sand=1;let rev=false;
  const src=[{x:1420,y:214,on:()=>!flag('shard')}];
  owlFly(60,18);
  const sh=add({g:'tap',x:1420,y:228,r:50,when:()=>rev&&!flag('shard'),run(){setFlag('shard');sh.off=true;Snd.play('good',.8);sparkle(1420,205,30,'#ffe0a0');cut(async()=>{await say(me,'Пораи зангӯла! Ҳанӯз садо дорад.');await catSay('Мяв!');await say(me,'Пас шаҳр зангӯла дошт. Бояд ин порароро ба он ҷо баранам.')})},
    draw(){if(flag('shard'))return;const a=.5+.4*Math.sin(G.t*4);if(rev)box(1415,213,10,6,`rgba(255,230,160,${a})`);box(1416,218,8,3,'#8a6c4c')},
    update(){if(rev&&!flag('shard')&&near(1420,60)&&free())hintAt('tap',1420,196,'Ламс кун — бардор')}});
  z.over=dt=>{const a=listenTick(dt);if(a>.6&&!rev&&near(1420,420)){rev=true;Snd.play('note1',.5)}z.la=a;birdFriend()};
  z.screen=()=>{listenDraw(z.la||0,src)};
  const tr=triggers([{x:60,fn:()=>cut(async()=>{await wait(.6);await say(me,'Бобо нома хонд ва рангаш парид. Дар биёбон шаҳре хомӯш шудааст.');await catSay('Мяв…');await say(me,'Мо меравем. Ту ҳам меоӣ, ҳамроҳ?')})},
    {x:1000,fn:()=>think('Андаке биист… ва гӯш деҳ.')}]);
  z.tick=()=>{tr();if(!flag('shard')&&P.x>2150){P.x=2150;if(!z.warn){z.warn=1;think('Чизе дар рег садо дод… бист ва гӯш деҳ.')}}else exitAt(2200)};
  Snd.loop('steppe',.12);
},update(){Z.tick()}};

/* ============ 2. the well of the caravan: the camel, and the wind ============ */
LEVELS.e2={init(z){
  z.sand=1;let rev=false;z.gust=gust;
  const src=[{x:1010,y:200,on:()=>!flag('camel')}];
  const cam=add({g:'tap',x:960,y:228,r:70,when:()=>!flag('camel')&&flag('well'),run(){setFlag('camel');cut(async()=>{await say(me,'Шутур, ту ҳам ташнаӣ? Биё, бо мо биё.');Snd.play('bray',.6);await say(me,'Роҳ дароз аст — ӯ борамро мебардорад.')})}});
  const well=add({g:'tap',x:1010,y:228,r:60,when:()=>rev&&!flag('well'),run(){setFlag('well');cut(async()=>{Snd.play('rope',.8);await wait(1);Snd.play('splash2',.6);await say(me,'Дар қаъри чоҳ ҳанӯз каме об ҳаст!');await catSay('Мяв!')})},
    update(){if(rev&&!flag('well')&&near(1010,70)&&free())hintAt('tap',1010,170,'Ламс кун')}});
  add({draw(){if(!flag('camel'))spr('camel','kneel',G.t*3|0,930,229,false)}});
  let cf=null;z.camel=()=>{if(flag('camel')&&!cf)cf=friend('camel','walk','kneel',70,1)};
  if(flag('camel'))z.camel();
  z.glide=(x,dir)=>{if(dir>0&&x>1380&&x<1520){if(gust())return{x:1740,y:196,h:84,dur:1.7};think('Бод нест… бист ва интизор шав.');return{x:x,y:P.y,h:16,dur:.35}}};
  z.over=dt=>{const a=listenTick(dt);if(a>.6&&!rev&&near(1010,300)){rev=true;Snd.play('note0',.5)}z.la=a;z.camel();
    if(P.x>1380&&P.x<1540&&free()){if(gust())hintPad('up','Бод аст! Ҳозир ҷаҳиш кун');else hintPad('tap','Интизор шав…')}
    if(gust()&&P.x>1300&&P.x<1740)for(let i=0;i<2;i++)parts.push({x:1500+rnd(-60,60),y:rnd(150,230),vx:rnd(60,140),vy:rnd(-40,-10),life:1,c:'#fff0c0',r:1.4})};
  z.screen=()=>{listenDraw(z.la||0,src)};
  const tr=triggers([{x:40,fn:()=>cut(async()=>{await say(me,'Чоҳи корвон… Хушк аст.');think('Гӯш деҳ: шояд оби чоҳ ҳанӯз зинда бошад.')})},
    {x:1300,fn:()=>cut(async()=>{await say(me,'Шамол дара бурдааст. Вақте бод барояд, ҷаҳиш кунам — ҷомаам бодбон мешавад.')})}]);
  z.tick=()=>{tr();exitAt(2450)};Snd.loop('steppe',.1);
},update(){Z.tick()}};

/* ============ 3. the salt flats: the first answered song ============ */
LEVELS.e3={init(z){
  z.sand=1;const seq={on:false,pos:0,done:false};let marks=[];
  const gate=z.blocks.push({x0:1640,x1:1660})&&z.blocks[z.blocks.length-1];
  const X=[820,960,1100];
  async function tapMark(i){if(seq.done||P.lock)return;marks[i].lit=G.t+.4;Snd.play('note'+i,.9);if(MELODY[seq.pos]===i){seq.pos++;if(seq.pos>=MELODY.length)solved()}else{seq.pos=0;Snd.play('bad',.4);await wait(.5);cut(async()=>{await wait(.4);await playMelody(marks,MELODY)})}}
  marks=X.map((x,i)=>markObj(x,196,i,seq,tapMark));
  async function solved(){seq.done=true;seq.on=false;await cut(async()=>{await wait(.8);Snd.play('hum',.8);z.woke=true;sparkle(1500,170,40,'#ffe8b0');await wait(1.6);await say({x:1500,y:150},'Суруди маро шунидӣ… Касе ҳанӯз мешунавад!','v_woman');
    await say({x:1500,y:150},'Мо аз садои худ метарсем: зангӯлаи шаҳр шикаст, нигаҳбони он ҳам нест шуд. Аз он рӯз ҳама хомӯшем.','v_woman');
    await say(me,'Ман порае аз он зангӯла ёфтам. Онро ба шаҳр мебарам.');await say({x:1500,y:150},'Роҳ аз дарвоза мегузарад. Бо суруд мекушоям.','v_woman');gate.off=true;Snd.play('grind',.8);Cam.shake=.6;setFlag('salt')})}
  add({draw(){const fr=z.woke?'folk':'stone';spr(fr,'k0',G.t*3|0,1500,229,true,{k:1.5});if(!gate.off){for(let i=0;i<6;i++){const y=228-i*12;box(1636,y-12,28,12,i%2?'#e8e4e0':'#d4d0dc');box(1636,y-12,28,2,'#fff')}}}});
  z.over=()=>{if(seq.on&&!seq.done&&free()&&near(960,160))hintAt('tap',960,170,'Ҳамон суруд бо тартиб ламс кун');birdFriend()};
  const tr=triggers([{x:560,fn:()=>cut(async()=>{await say(me,'Ин чӣ садо? Касе суруд мехонад…');seq.on=true;await playMelody(marks,MELODY)})}]);
  z.tick=()=>{tr();if(seq.on&&!seq.done&&P.x<700){}exitAt(2350)};
  Snd.loop('steppe',.08);
},update(){Z.tick()}};

/* ============ 4. the sea of dunes: sand-surf by moonlight ============ */
LEVELS.e4={init(z){
  z.sand=1;owlFly(70,26);
  const fe=add({g:'tap',x:2690,y:228,r:70,when:()=>!flag('fennec'),run(){setFlag('fennec');cut(async()=>{await say(me,'Рӯбоҳи хурд! Ту роҳро медонӣ?');Snd.play('yip',.8);await catSay('Мяв!')})},
    draw(){if(!flag('fennec'))spr('fennec','sit',G.t*4|0,2690,229,true,{k:1.2})},update(){if(!flag('fennec')&&near(2690,80)&&free())hintAt('tap',2690,180,'Ламс кун')}});
  let ff=null;z.ff=()=>{if(flag('fennec')&&!ff)ff=friend('fennec','run','sit',44,1.2)};z.ff();
  const tr=triggers([{x:40,fn:()=>cut(async()=>{await say(me,'Шаб афтод. Теппаҳо мисли мавҷ мераванд.');think('Аз теппа ба поён ғел хӯр — регсавор шав!')})},
    {x:1000,fn:()=>think('Боло баромадан душвор, поён омадан зудтар.')}]);
  z.over=()=>{z.ff();if(P.st==='slide'&&Math.random()<.5)parts.push({x:P.x-P.face*8,y:P.y-2,vx:rnd(-40,-10),vy:rnd(-30,-6),life:.6,c:'#c8b8e0',r:1.6})};
  z.tick=()=>{tr();exitAt(3250)};Snd.loop('night',.18);
},update(){Z.tick()}};

/* ============ 5. the ruined inn: a lantern and a shadow ============ */
LEVELS.e5={init(z){
  z.sand=1;const SX=1100,DOOR=1450;let okT=0,open=false;const door=z.blocks.push({x0:DOOR-10,x1:DOOR+10})&&z.blocks[z.blocks.length-1];
  const sdx=()=>SX+(SX-P.x)*.9;
  z.ff=null;if(flag('fennec'))friend('fennec','run','sit',44,1.2);
  z.behind=()=>{box(380,70,1400,158,'#43385e');box(380,70,1400,6,'#6a5c90');for(let i=0;i<14;i++)box(380+i*100,76,2,150,'rgba(20,14,40,.35)');
    /* the glyph of the door and the shadow */
    const al=open?.0:.45+.25*Math.sin(G.t*2);cx.save();cx.strokeStyle=`rgba(255,214,130,${al})`;cx.lineWidth=3*Cam.z*SC;cx.beginPath();cx.arc(sx(DOOR),sy(120),28*Cam.z*SC,Math.PI,0);cx.lineTo(sx(DOOR+28),sy(170));cx.lineTo(sx(DOOR-28),sy(170));cx.closePath();cx.stroke();cx.restore();
    const x=sdx(),k=1.7;cx.fillStyle='rgba(6,4,18,.8)';cx.beginPath();cx.ellipse(sx(x),sy(150-30*k+14),9*k*Cam.z*SC,11*k*Cam.z*SC,0,0,7);cx.fill();cx.beginPath();cx.moveTo(sx(x-12*k),sy(210));cx.lineTo(sx(x-8*k),sy(150));cx.lineTo(sx(x+8*k),sy(150));cx.lineTo(sx(x+12*k),sy(210));cx.fill()};
  add({draw(){spr('stone','k1',0,SX,229,false,{k:1.5});if(!open){box(DOOR-10,160,20,68,'#6a4c38');box(DOOR-10,160,20,3,'#a8805c');box(DOOR+3,190,4,4,'#e8c070')}}});
  z.over=dt=>{const near_=Math.abs(sdx()-DOOR)<14;okT=near_&&!open?okT+dt:0;if(okT>1&&!open){open=true;door.off=true;Snd.play('grind',.8);Snd.play('good',.7);Cam.shake=.5;cut(async()=>{await say(me,'Дар кушода шуд! Сояи ҳайкал калиди он будааст.');await catSay('Мяв!')})}
    /* the lantern in his hand */
    const lx=P.x+P.face*14,ly=P.y-44;cx.save();cx.globalCompositeOperation='lighter';const g=cx.createRadialGradient(sx(lx),sy(ly),0,sx(lx),sy(ly),50*Cam.z*SC);g.addColorStop(0,'rgba(255,220,140,.55)');g.addColorStop(1,'rgba(255,200,100,0)');cx.fillStyle=g;cx.beginPath();cx.arc(sx(lx),sy(ly),50*Cam.z*SC,0,7);cx.fill();cx.restore();box(lx-3,ly-4,6,8,'#ffd890');box(lx-4,ly-6,8,2,'#6a4a34');
    if(P.x>380&&P.x<1000&&!open&&free()&&!z.hint1){z.hint1=1;think('Чароғ ба девор сояи ҳайкалро меафканад. Бо чароғ ҷой иваз кун.')}
    birdFriend()};
  z.screen=()=>{ /* dark inn: only the lantern lights the way */
    if(!z.dk||z.dk.width!==W*SC){z.dk=document.createElement('canvas');z.dk.width=W*SC;z.dk.height=540}const d=z.dk.getContext('2d');d.globalCompositeOperation='source-over';d.clearRect(0,0,z.dk.width,540);d.fillStyle='rgba(8,6,24,.55)';d.fillRect(0,0,z.dk.width,540);d.globalCompositeOperation='destination-out';
    const g=d.createRadialGradient(sx(P.x),sy(P.y-44),10,sx(P.x),sy(P.y-44),170*Cam.z*SC/2);g.addColorStop(0,'rgba(0,0,0,.95)');g.addColorStop(1,'rgba(0,0,0,0)');d.fillStyle=g;d.fillRect(0,0,z.dk.width,540);cx.drawImage(z.dk,0,0)};
  const tr=triggers([{x:40,fn:()=>cut(async()=>{await say(me,'Корвонсарои кӯҳна… Дар торикӣ чароғро фурӯзон кардам.');await catSay('Мяв.')})}]);
  z.tick=()=>{tr();exitAt(2250)};Snd.loop('night',.14);
},update(){Z.tick()}};

/* ============ 6. the gate of the city: the chorus ============ */
LEVELS.e6={init(z){
  z.sand=1;const seq={on:false,pos:0,done:false};let marks=[];const gate=z.blocks.push({x0:1640,x1:1660})&&z.blocks[z.blocks.length-1];
  const FX=[900,1150,1400];let woke=false,wt=0;
  if(flag('fennec'))friend('fennec','run','sit',44,1.2);if(flag('camel'))friend('camel','walk','kneel',70,1);
  async function tapMark(i){if(seq.done||P.lock)return;marks[i].lit=G.t+.4;Snd.play('note'+i,.9);if(MELODY[seq.pos]===i){seq.pos++;if(seq.pos>=MELODY.length)solved()}else{seq.pos=0;Snd.play('bad',.4);await wait(.5);cut(async()=>{await wait(.4);await playMelody(marks,MELODY)})}}
  marks=FX.map((x,i)=>markObj(x,150,i,seq,tapMark));
  async function solved(){seq.done=true;seq.on=false;await cut(async()=>{await wait(.5);woke=true;wt=G.t;Snd.play('hum',.9);Snd.play('hum2',.7);sparkle(1150,150,50,'#ffe8b0');await wait(2.2);
    await say({x:1150,y:130},'Мо ба ёд овардем… суруд ҳамеша дар мо буд!','v_woman');await say({x:1400,y:130},'Овози якто мешканад, аммо овози бисёр зангӯларо нигоҳ медорад.','v_old');
    await say(me,'Пас ҳамааш якҷоя мехонем.');gate.off=true;Snd.play('grind',.9);Cam.shake=.8;setFlag('chorus')})}
  add({draw(){for(let i=0;i<3;i++){const fr=woke?'folk':'stone';spr(fr,'k'+i,woke?G.t*5|0:0,FX[i],229+(woke?-Math.abs(Math.sin(G.t*4+i))*3:0),i===0,{k:1.5})}
    if(!gate.off){box(1636,70,32,158,'#7a5c48');for(let i=0;i<8;i++)box(1636,76+i*19,32,3,'#5a4030');box(1668,70,6,158,'#a8805c')}
    for(let i=0;i<6;i++){const x=1800+i*130;spr(woke&&gate.off?'folk':'stone','k'+i%3,woke?G.t*4+i|0:0,x,229+(woke&&gate.off?-Math.abs(Math.sin(G.t*4+i))*3:0),i%2,{k:1.5})}}});
  z.over=()=>{if(seq.on&&!seq.done&&free()&&near(1150,200))hintAt('tap',1150,170,'Суруди шунидаатро бо тартиб ламс кун');birdFriend()};
  const tr=triggers([{x:40,fn:()=>cut(async()=>{await say(me,'Дарвозаи шаҳр! Ҳама ҷо мисли санг истодаанд…')})},
    {x:640,fn:()=>cut(async()=>{await say(me,'Мардум мехоҳанд суруд хонанд, аммо метарсанд.');seq.on=true;await playMelody(marks,MELODY)})}]);
  z.tick=()=>{tr();exitAt(2650)};Snd.loop('steppe',.06);
},update(){Z.tick()}};

/* ============ 7. the bell tower ============ */
LEVELS.e7={init(z){
  z.sand=1;let t0=0,water=0;z.gust=gust;
  if(flag('fennec'))friend('fennec','run','sit',44,1.2);
  const BX=1700;
  z.glide=(x,dir)=>{if(dir>0&&x>980&&x<1000){return{x:1090,y:100,h:20,dur:.5}}};
  add({draw(){ /* the bell */
    box(BX-90,44,180,8,'#6a4a34');box(BX-3,50,6,22,'#4c3428');const sw=Math.sin(G.t*.8)*(t0?0:.02);
    cx.save();cx.translate(sx(BX),sy(72));cx.rotate(sw);const s=Cam.z*SC;cx.fillStyle='#a8743c';cx.beginPath();cx.moveTo(-8*s,0);cx.quadraticCurveTo(-12*s,26*s,-34*s,50*s);cx.lineTo(34*s,50*s);cx.quadraticCurveTo(12*s,26*s,8*s,0);cx.closePath();cx.fill();cx.fillStyle='#d8a860';cx.fillRect(-26*s,38*s,10*s,10*s);cx.fillStyle='#6a4426';cx.fillRect(-34*s,48*s,68*s,4*s);
    if(!flag('bellFixed')){cx.strokeStyle='#2c1e1c';cx.lineWidth=2*s;cx.beginPath();cx.moveTo(10*s,6*s);cx.lineTo(4*s,24*s);cx.lineTo(14*s,36*s);cx.lineTo(8*s,50*s);cx.stroke()}else{cx.fillStyle='#ffe8a8';cx.fillRect(2*s,10*s,3*s,34*s)}cx.restore()}});
  const bellT=add({g:'tap',x:BX,y:100,r:90,when:()=>!flag('bellFixed')&&!z.busy,run(){z.busy=true;fix()},update(){if(!z.busy&&!flag('bellFixed')&&near(BX,100)&&free())hintAt('tap',BX,60,'Ламс кун')}});
  async function fix(){await cut(async()=>{await say(me,'Зангӯла шикастааст. Ман порааш дорам… аммо танҳо ин кифоя нест.');await catSay('Мяв!');
    await say(me,'Бигзор шаҳр бихонад. Ҳама якҷоя!');for(const n of MELODY){Snd.play('note'+n,1);await wait(.55)}sparkle(BX,90,40,'#ffe8b0');await wait(.6);setFlag('bellFixed');t0=G.t;Snd.play('bell',1);Cam.shake=1.2;
    await wait(1.5);Snd.play('hum',1);Snd.play('hum2',.8);Snd.play('hum3',.6);Snd.play('cheer',.5);await wait(3);Snd.play('water',.9);for(let i=0;i<40;i++){water=Math.min(1,water+.03);await wait(.1)}
    await wait(2);setFlag('ep2end');G.endT2=G.t})}
  z.over=()=>{if(water>0){for(let i=0;i<3;i++)parts.push({x:BX-60+rnd(0,120),y:96,vx:rnd(-10,10),vy:rnd(20,60),g:200,life:1.1,c:'#a8e8f8',r:rnd(1,2)});box(0,222-water*10,Z.w,10,`rgba(70,170,210,${water*.6})`)}
    birdFriend()};
  z.screen=()=>{if(!G.endT2)return;const t=G.t-G.endT2,a=clamp(t/1.5,0,1);cx.save();cx.fillStyle=`rgba(10,8,20,${a*.92})`;cx.fillRect(0,0,W*SC,540);cx.textAlign='center';cx.textBaseline='middle';cx.globalAlpha=clamp((t-1)/1.2,0,1);cx.fillStyle='#ffe4a8';cx.font=FONT(36);cx.fillText('Қисми дуюм ба охир расид',W,200);cx.fillStyle='#d8ccd8';cx.font=FONT(21);cx.fillText('Шаҳр боз суруд мехонад — об ба ҷӯй бармегардад.',W,262);cx.restore();if(t>9&&!z.fin){z.fin=1;G.onEnd2&&G.onEnd2()}};
  const tr=triggers([{x:40,fn:()=>cut(async()=>{await say(me,'Бурҷи зангӯла. Бояд ба боло бароем.')})}]);
  z.tick=()=>{tr()};Snd.loop('steppe',.06);
},update(){Z.tick()}};
/* menu texts for episode two */
const EP2={title:'Эпизоди дуюм',start:'Оғоз кун',pick:'Эпизоди дуюмро дар кадом ҷой бозӣ мекунӣ?'};
