'use strict';
/* Episode one: eleven places on the road to the lost water */
const ORDER=['road','gorge','caravan','river','camp','mason','marsh','washer','cave','lake','spring'];
const near=(x,r=40)=>Math.abs(P.x-x)<r;
const free=()=>!P.lock&&!dlg&&P.st==='walk';
async function cut(fn){P.lock++;P.crouch=false;P.vx=0;try{await fn()}finally{P.lock=Math.max(0,P.lock-1)}}
function triggers(list){return()=>{for(const t of list)if(!t.done&&P.x>=t.x&&free()&&!G.swim){t.done=true;t.fn()}}}
const add=o=>(Z.objs.push(o),o);
const hintAt=(type,x,y,text)=>setHint(type,x,y,text);
const hintPad=(type,text)=>setHint(type,Cam.x+(type==='tap'?W*.5:96)/Cam.z,Cam.y+(H-76)/Cam.z,text);
const gy=x=>{const f=floorAt(x,0,0)||floorAt(x,200,400);return f?f.y:228};
function exitAt(x){if(P.x>x&&!Z.leaving&&free())nextZone()}
function catSay(t){return say(cat_,t,'meow2')}
function birdFriend(){if(!flag('bird'))return;const x=P.x-34*P.face+Math.sin(G.t*1.3)*26,y=P.y-108+Math.sin(G.t*3.1)*9;spr('bird','fly',G.t*14|0,x,y,Math.cos(G.t*1.3)<0);if(Math.random()<G.dt*.08)Snd.play('chirp',.25)}
function ambient(list){for(const [n,v] of list)Snd.loop(n,v)}
function oneShots(list){ /* distant life now and then */ for(const o of list){o.t=(o.t??o.every*Math.random())-G.dt;if(o.t<0){o.t=o.every*(.6+Math.random());Snd.play(o.n,o.v,.9+Math.random()*.2,Math.random()*2-1)}}}
const stepsOnce=(key,fn)=>{if(!Z[key]){Z[key]=1;fn()}};
/* a thing that can be picked up and carried */
function pickup(name,x,opts={}){const o=add({g:'tap',x,r:44,name,off:false,when:()=>!P.carry,run(){o.off=true;P.carry=name;Snd.play('rope',.6);P.x=P.x;opts.on&&opts.on()},draw(){img(name,o.x,gy(o.x)+3)},update(){if(near(o.x,52)&&!P.carry&&free())hintAt('tap',o.x,gy(o.x)-34,opts.text||'Ламс кун — бардор')}});return o}

const LEVELS={
/* ============ 1. the road out of the village ============ */
road:{init(z){
  const first=!flag('introDone');
  const sh=[{every:7,n:'chirp',v:.35},{every:11,n:'chirp2',v:.3}];
  /* the log that makes the ledge reachable */
  const sol={x0:0,x1:0,y:200,m:'wood',solid:true};z.solids.push(sol);
  const log=add({g:'hold',grab:true,gap:46,x:flag('logX')||1175,min:1090,max:1267,r:66,sol,draw(){img('log',log.x,230)},
    moved(){sol.x0=log.x-31;sol.x1=log.x+31},drop(){setFlag('logX',Math.round(log.x))},
    update(){sol.x0=log.x-31;sol.x1=log.x+31;if(log.x<1255&&P.x<1300&&Math.abs(P.x-log.x)<80&&free()){if(grab)hintPad(P.x<log.x?'right':'left','Танаро то назди харсанг тела деҳ');else hintAt('hold',log.x,206,'Ангуштро нигоҳ дор ва каш')}}});
  /* the fallen chick */
  const nx=1898,ny=136;let chickT=0;
  const chick=add({g:'tap',x:1872,r:44,off:!!flag('bird'),when:()=>!z.chickHeld,run(){cut(async()=>{P.pose='kneel';await wait(.7);P.pose=null;z.chickHeld=1;chick.off=true;Snd.play('chirp',.7);await say(me,'Натарс, хурдакак. Лонаат дар болост.')})},
    draw(){spr('bird','sit',G.t*3|0,chick.x,229)},update(){chickT-=G.dt;if(chickT<0&&Math.abs(P.x-chick.x)<320){chickT=2.2;Snd.play('chirp',.45,1.25,(chick.x-P.x)/300)}if(near(chick.x,56)&&free())hintAt('tap',chick.x,208,'Ламс кун')}});
  const tree=add({g:'up',x:1908,r:52,when:()=>z.chickHeld,run(){cut(async()=>{z.noPhysics=true;P.face=1;P.pose=()=>['climb',G.t*9|0];Snd.play('rope',.6);let t=0;const x0=P.x;await until(()=>{t+=G.dt;P.x=lerp(x0,1912,t);P.y=lerp(228,188,t/1.4);return t>1.4});P.pose='up';z.chickHeld=0;setFlag('bird');Snd.play('chirp2',.8);sparkle(nx,ny-6,20);await wait(1.2);P.pose=()=>['climb',G.t*9|0];t=0;await until(()=>{t+=G.dt;P.y=lerp(188,228,t);return t>1});P.pose=null;P.y=228;z.noPhysics=false;Snd.play('chirp',.8);await say({x:nx,y:ny-20},'Чиқ-чиқ! Чиққ!','chirp');await say(me,'Модараш хурсанд шуд. Некӣ ҳеҷ гоҳ гум намешавад.')})},
    update(){if(z.chickHeld&&near(1908,60)&&free())hintAt('up',1920,150,'Ба боло каш — ба дарахт баро')}});
  add({draw(){img('nest',nx,ny+4);if(flag('bird'))spr('bird','sit',G.t*2|0,nx,ny-4,true)}});
  z.mid=()=>{};
  z.over=()=>{if(z.chickHeld)spr('bird','sit',G.t*4|0,P.x+P.face*12,P.y-44,P.face<0);birdFriend()};
  const tr=triggers([
    {x:0,fn:()=>{if(first)cut(async()=>{await wait(1.3);await catSay('Мяв!');await say(me,'Рафтем, дӯстам. Бояд бифаҳмем, ки чаро ҷӯй хушк шуд.');await say(me,'Бобо гуфт: «Аз паи маҷрои холӣ боло рав».');setFlag('introDone')})}},
    {x:1050,fn:()=>{if(!flag('logX'))cut(async()=>{await say(me,'Харсанг баланд аст… Дастам намерасад.');await catSay('Мяв.');await say(me,'Он танаи афтодаро мебинӣ? Ба кор меояд.')})}},
    {x:1790,fn:()=>{if(!flag('bird'))cut(async()=>{Snd.play('chirp',.9,1.3);await say(me,'Садои кӣ? Чӯҷае аз лона афтодааст.')})}}]);
  z.update=()=>{ambient([['forest',.75],['water',clamp(1-Math.abs(P.x-2200)/500,0,1)*.5],['river',0]]);oneShots(sh);tr();
    if(first&&!z.moved){if(P.x>150)z.moved=1;else if(free())hintPad('right','Ангуштро ба тарафи чапи экран гузор ва каш')}
    if(flag('introDone')&&P.x>150&&P.x<330&&free()&&!flag('ranTip')){hintPad('right','Дуртар кашӣ — медавад');if(P.vx>90)setFlag('ranTip')}
    if(free()&&((P.x>478&&P.x<522)||(P.x>858&&P.x<902)))hintAt('up',P.x+46,170,'Ба боло каш — ҷаҳ');
    if(free()&&((sol.x1>P.x&&sol.x0-P.x<34&&P.y>215)||(P.y<215&&P.y>190&&P.x>1240&&P.x<1300)))hintAt('up',P.x+30,140,'Ба боло каш — баро');
    if(free()&&P.x>2060&&P.x<2300&&P.edge)hintAt('up',P.x+40,170,'Аз санг ба санг ҷаҳ');
    if(P.x>1300&&P.x<1800)Z.safe=1360;else Z.safe=undefined;
    for(const c of [650,1050,1420,2000,2360])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c);
    exitAt(2870)};
  z.onCat=()=>{if(!flag('logX')&&P.x>950&&P.x<1300){think('Мушак ба тана менигарад.');catGo(log.x-30,true).then(catFree);return true}if(z.chickHeld){think('Мушак ба шохаи дарахт менигарад.');return true}return false};
}},
/* ============ 2. the narrow gorge ============ */
gorge:{init(z){
  z.blocks.push({x0:648,x1:736,type:'low'});
  add({draw(){stack(630,112,176,30,2);stack(757,100,176,28,5)}});
  add({front:true,draw(){const a=[626,104],b=[760,92];line(a[0],a[1],b[0],b[1],25,'#4c3022');line(a[0],a[1]-3,b[0],b[1]-3,17,'#8a5c38');line(a[0]+8,a[1]-8,b[0]-8,b[1]-8,3,'#b8885a');disc(b[0],b[1],12,'#d8ac74');disc(b[0],b[1],7,'#b0824c');line(690,96,708,70,7,'#6a4428')}});
  /* plank over the chasm */
  const bridge={x0:1494,x1:1620,y:228,m:'wood',off:!flag('plank')};z.solids.push(bridge);
  const pl=add({g:'hold',grab:true,side:-1,gap:84,x:flag('plank')?1556:1330,min:1260,max:1566,r:100,off:false,when:()=>!flag('plank'),draw(){img('plank',pl.x,229+(flag('plank')?4:0),{ay:.7})},
    moved(){if(pl.x>=1550){grab=null;Snd.loop('drag',0,'fx',.05);setFlag('plank');pl.x=1556;bridge.off=false;Snd.play('thud',.8);Cam.shake=.4;think('Пул тайёр!')}},
    update(){if(!flag('plank')&&Math.abs(P.x-pl.x)<110&&free()){if(grab)hintPad('right','Тахтаро то болои ҷарӣ тела деҳ');else hintAt('hold',pl.x,206,'Нигоҳ дор ва каш')}}});
  /* the ledge: only the cat can reach it */
  const ladder={on:!!flag('ladder'),len:flag('ladder')?1:0};
  add({draw(){if(!ladder.on)return;const L=104*ladder.len;for(const dx of [-8,8])line(1954+dx,126,1954+dx,126+L,2.4,'#c8a468');for(let y=134;y<126+L;y+=11)line(1946,y,1962,y,2.6,'#8a6438')}});
  add({g:'up',x:1946,r:40,when:()=>ladder.len>=1&&P.y>200,run(){climbTo(1980,128);Cat.busy=false},update(){if(ladder.len>=1&&P.y>200&&near(1946,50)&&free())hintAt('up',1930,150,'Ба боло каш — аз нардбон баро')}});
  function dropLadder(){if(ladder.on||z.catJob)return;z.catJob=1;cut(async()=>{await catGo(1918,true);await catHop(1944,174,30);await catHop(1978,128,44);Snd.play('meow',.9);await wait(.5);ladder.on=true;Snd.play('rope',.9);Snd.play('creak',.6);let t=0;await until(()=>{t+=G.dt;ladder.len=Math.min(1,t/.8);return t>.8});setFlag('ladder');Cat.face=-1;await say(me,'Офарин! Бе ту ман ин ҷо мемондам.');z.catJob=0})}
  /* falling stones */
  const falls=[2615,2692,2768].map((x,i)=>({x,p:i*1.05,y:-40,hit:false}));
  z.over=()=>{for(const f of falls){const k=((G.t+f.p)%3.1)/3.1;if(P.x>2420&&P.x<2860){const gyy=228;if(k<.62){cx.globalAlpha=.18+k*.6;cx.fillStyle='#181018';cx.beginPath();cx.ellipse(sx(f.x),sy(gyy),(6+k*22)*Cam.z*SC,4*Cam.z*SC,0,0,7);cx.fill();cx.globalAlpha=1}
        if(k>.4&&k<.66){f.y=lerp(-30,222,Math.pow((k-.4)/.24,2));img('rock1',f.x,f.y+8,{rot:0});f.hit=false}
        if(k>=.66&&k<.8){img('rock1',f.x,230,{a:1-(k-.66)/.14});if(!f.hit){f.hit=true;Snd.play('thud',.65,1.1,(f.x-P.x)/260);dust(f.x,228,16);if(Math.abs(P.x-f.x)<22&&P.y>200&&!Z.respawning){Cam.shake=.5;Z.safe=2530;respawn();think('Эҳтиёт! Аввал сояро нигоҳ кун.')}}}}}
    birdFriend()};
  const tr=triggers([
    {x:200,fn:()=>cut(async()=>{await say(me,'Маҷрои хушк ба даруни дара меравад.')})},
    {x:1250,fn:()=>{if(!flag('plank'))cut(async()=>{await say(me,'Чӣ ҷарии чуқур! Ҷаҳида намешавад.')})}},
    {x:1820,fn:()=>{if(!flag('ladder'))cut(async()=>{await say(me,'Ин девор барои ман баланд аст…');await catSay('Мяв! Мяв!')})}},
    {x:2480,fn:()=>cut(async()=>{Snd.play('rumble',.8);Cam.shake=.8;await say(me,'Сангҳо меафтанд. Шитоб накунам — сояашон пештар намоён мешавад.')})}]);
  const sh=[{every:9,n:'chirp2',v:.2},{every:17,n:'rumble',v:.14}];
  z.update=()=>{ambient([['gorge',.8],['forest',0]]);oneShots(sh);tr();
    if(free()){if(P.x>354&&P.x<400&&P.y>200)hintAt('up',414,140,'Ба боло каш — баро');
      if(P.x>590&&P.x<660&&!P.crouch)hintAt('down',660,120,'Ба поён каш — хам шав');
      if(P.x>1460&&P.x<1500&&!flag('plank')&&!grab)think('Бе пул намешавад.');
      if(!flag('ladder')&&P.x>1830&&P.x<1960)hintAt('tap',Cat.x,Cat.y-26,'Мушакро ламс кун')}
    if(P.crouch&&((P.x>762&&P.face>0)||(P.x<622&&P.face<0&&P.x>560)))P.crouch=false;
    for(const c of [440,900,1240,1640,1990,2530])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c);
    exitAt(2870)};
  z.onCat=()=>{if(!flag('ladder')&&P.x>1720&&P.x<1960&&free()){dropLadder();return true}return false};
}},
/* ============ 3. the cart in the mud ============ */
caravan:{init(z){
  const done=()=>flag('cart')==='done';
  const cart={x:done()?1070:912,rock:0};
  let placed=flag('boughs')||0;
  add({draw(){const jig=cart.rock*Math.sin(G.t*30)*1.4,y=done()?228:236;img('cart',cart.x+jig,y-4);img('wheel',cart.x-20+jig,y-17,{ay:.5,rot:cart.x*.06+jig*.02});img('wheel',cart.x+26+jig,y-17,{ay:.5,rot:cart.x*.06});
    for(let i=0;i<placed&&!done();i++)img('boughs',cart.x-30+i*46,240)}});
  add({draw(){spr('donkey','idle',G.t*5|0,cart.x+92,228);spr('woman',done()?'happy':'sad',G.t*5|0,cart.x+150,229,P.x<cart.x+150)}});
  const wom=()=>({x:cart.x+150,y:156});
  async function meet(){await cut(async()=>{Snd.play('bray',.8);await say(wom,'Эй писарам! Аробаам дар лой монд. Харак танҳо кашида наметавонад.','v_woman');
    const a=await ask(wom,'Ту ёрӣ медиҳӣ?',['«Албатта, ёрӣ медиҳам»','«Маро бубахш, шитоб дорам»'],'v_woman');
    if(a===0){setFlag('cart','help');await say(me,'Аввал зери чарх шох мегузорем, то нағелад.')}else{setFlag('cart','pass');await say(wom,'Майлаш… Роҳат сафед бошад.','v_woman')}})}
  add({g:'tap',x:1062,r:70,when:()=>!flag('cart')||flag('cart')==='pass',run(){if(flag('cart')==='pass')cut(async()=>{setFlag('cart','help');await say(me,'Ман баргаштам. Биё, ёрӣ медиҳам.');await say(wom,'Дуои неки ман бо ту.','v_woman')});else meet()},update(){if(flag('cart')==='pass'&&near(1062,70)&&free())hintAt('tap',1062,150,'Ламс кун — ёрӣ деҳ')}});
  const need=()=>flag('cart')==='help'&&!done();
  const b1=pickup('boughs',520,{});b1.when=()=>need()&&!P.carry;b1.off=!!flag('b1');
  const b2=pickup('boughs',1262,{});b2.off=!flag('b2found')||!!flag('b2');b2.when=()=>need()&&!P.carry;
  const u1=b1.update,u2=b2.update;b1.update=()=>{if(need())u1()};b2.update=()=>{if(need())u2()};
  add({draw(){ /* the bush that hides the second bundle */ if(!flag('b2found')){bush(1252,228,40,30,['#34482c','#4c6430','#6c8a3a','#8a9c44','#b0bc5c'],3);bush(1276,228,32,22,['#34482c','#4c6430','#5c7434','#8a9c44'],8)}}});
  add({g:'tap',x:880,r:56,when:()=>need()&&P.carry==='boughs',run(){cut(async()=>{P.pose='kneel';await wait(.8);P.pose=null;P.carry=null;placed++;setFlag('boughs',placed);setFlag(b1.off&&!flag('b1')?'b1':'b2');Snd.play('rope',.7);
      if(placed<2)await say(me,flag('b2found')?'Боз як даста лозим.':'Боз як даста лозим. Мушак, ту чизе мебинӣ?');else await say(me,'Тайёр! Акнун аз қафо меҷунбонем.')})},update(){if(need()&&P.carry==='boughs'&&near(880,70)&&free())hintAt('tap',888,206,'Зери чарх гузор')}});
  let heave=0;
  add({g:'tap',x:862,r:50,when:()=>need()&&placed>=2&&!P.carry&&!z.pushing,run(){z.pushing=true;P.lock++;heave=0;walkHero(868).then(()=>{P.face=1;P.pose=()=>['push',(heave*3|0)+(cart.rock>.2?G.t*8|0:0)]})},update(){if(need()&&placed>=2&&near(862,60)&&free()&&!z.pushing)hintAt('tap',884,200,'Аз қафо тела деҳ')}});
  z.input=e=>{if(!z.pushing||dlg)return false;if(e.k==='rub'){heave=Math.min(14,heave+1);cart.rock=1;if(heave%2===0){Snd.play('creak',.6,.8+heave*.03);splashFx(cart.x-20,238,5)}if(heave%5===0)Snd.play('bray',.5)}return true};
  async function freed(){z.pushing=false;Snd.play('slide',.7);Snd.play('cheer',.4);let t=0;const x0=cart.x,h0=P.x;await until(()=>{t+=G.dt;cart.x=x0+158*ease(t/1.8);P.x=h0+60*ease(t/1.2);return t>1.8});setFlag('cart','done');P.pose=null;P.y=228;
    await say(wom,'Баракалло! Ту бекор наомадӣ.','v_woman');await say(wom,'Ин ресмони мустаҳкам ва нони гармро гир. Дар роҳ ба кор меояд.','v_woman');setFlag('rope');Snd.play('good',.8);think('Ту ресмон гирифтӣ.');await wait(.4);await say(me,'Ташаккур, холаҷон!');P.lock=Math.max(0,P.lock-1)}
  /* apricots */
  for(const tx of [300,1850]){let n=0;add({g:'tap',x:tx,r:34,when:()=>!P.carry&&n<2,run(){n++;cut(async()=>{P.pose='up';Snd.play('swish',.7);for(let i=0;i<14;i++)parts.push({x:tx+rnd(-34,34),y:rnd(130,160),vx:rnd(-14,14),vy:rnd(0,30),g:130,life:.9,c:'#ffa43c',r:3});await wait(.9);P.pose='eat';Snd.play('eat',.9);await wait(1.6);P.pose=null;think('Зардолуи ширин!')})},update(){if(n<1&&near(tx,40)&&free())hintAt('tap',tx,150,'Дарахтро ламс кун')}})}
  const tr=triggers([{x:700,fn:()=>{if(!flag('cart'))meet()}},{x:80,fn:()=>cut(async()=>{await say(me,'Дашти фарох. Ва он ҷо касе мадад мехоҳад.')})}]);
  const sh=[{every:14,n:'bray',v:.18},{every:8,n:'chirp2',v:.2}];
  z.update=()=>{ambient([['steppe',.8],['gorge',0]]);oneShots(sh);tr();cart.rock=Math.max(0,cart.rock-G.dt*2.5);
    if(z.pushing){if(heave>0)heave=Math.max(0,heave-G.dt*.9);if(heave>=11){heave=-1e9;freed()}else{hintPad('rub','Ангуштро пай дар пай чапу рост каш');}}
    if(P.x>1900&&flag('cart')==='help'&&!z.warned){z.warned=1;think('Аробаи хола ҳанӯз дар лой аст…')}
    for(const c of [420,1180,1600])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c);
    exitAt(1968)};
  z.over=()=>{birdFriend();if(z.pushing&&heave>0){const X=sx(cart.x)-70,Y=sy(150);cx.fillStyle='rgba(30,20,38,.6)';rr(X,Y,140,12,6);cx.fill();cx.fillStyle='#ffd860';rr(X+2,Y+2,136*clamp(heave/11,0.02,1),8,4);cx.fill()}};
  z.onCat=()=>{if(need()&&!flag('b2found')&&free()){cut(async()=>{await catGo(1262,true);Snd.play('meow',.9);for(let i=0;i<3;i++){dust(1262,222,10,'#8a9c44');Snd.play('swish',.5);await wait(.3)}setFlag('b2found');b2.off=false;await say(me,'Зиёд зирак! Дар паси бутта шох будааст.');catFree()});return true}return false};
}},
/* ============ 4. down the swift river ============ */
river:{init(z){
  const LANE=[234,249,264];let mid=0,lane=1,on=false,rx=252,ry=249,hits=0,jt=0,got=0,inv=0,over=false;
  const rocks=[[620,1],[800,0],[940,2],[1080,1],[1230,0],[1230,1],[1420,2],[1560,1],[1560,0],[1750,2],[1900,0],[1900,2],[2080,1],[2240,0],[2240,1],[2400,2],[2780,1],[2930,0],[2930,2],[3100,1],[3260,0],[3260,1],[3400,2]];
  const apples=[[520,0],[710,2],[1000,0],[1340,1],[1660,2],[1980,1],[2320,2],[2700,0],[2860,2],[3180,2],[3350,0]].map(a=>({x:a[0],l:a[1],got:false}));
  const FALL=2575;
  function board(){cut(async()=>{await say(me,'Роҳ танҳо бо об аст. Он амад моро мебарад.');await say(me,'Ангуштро боло ё поён кашам — амад мегардад.');await catSay('Мяяв…');
    await walkHero(228);z.noPhysics=true;P.st='walk';Snd.play('jump',.6);let t=0;await until(()=>{t+=G.dt;P.x=lerp(228,262,t/.5);P.y=lerp(226,249,t/.5)-Math.sin(clamp(t/.5,0,1)*3.14)*22;return t>.5});Snd.play('splash',.6);Cat.hidden=true;on=true;rx=262;z.noPhysics=true;P.hidden=true;P.face=1;z.riding=true});}
  function restart(){over=true;fade.t=1;fade.speed=3;const back=rx>2650?2640:rx>1500?1480:262;wait(.6).then(()=>{rx=back;lane=1;hits=0;apples.forEach(a=>{if(a.x>back&&a.got){a.got=false;got--}});over=false;fade.t=0;think('Боз кӯшиш мекунем. Сангро пештар бин!')})}
  async function land(){on=false;z.riding=false;P.lock++;Snd.play('thud',.6);let t=0;await until(()=>{t+=G.dt;P.x=lerp(3535,3590,t/.55);P.y=lerp(ry,226,t/.55)-Math.sin(clamp(t/.55,0,1)*3.14)*26;P.hidden=false;return t>.55});P.pose=null;z.noPhysics=false;P.y=226;Cat.hidden=false;Cat.x=3560;Cat.y=226;setFlag('apples',got);
    await say(me,got>5?'Расидем! Ва себ ҳам бисёр ҷамъ шуд.':'Расидем! Мушак, ту тар нашудӣ?');await catSay('Пф-ф…');P.lock--;checkpoint(3590)}
  z.input=e=>{if(!on||dlg)return false;if(e.k==='up'){if(rx>FALL-100&&rx<FALL+16&&jt<=0){jt=.75;Snd.play('jump',.8);Snd.play('splash2',.6)}else if(lane>0){lane--;Snd.play('swish',.5)}}else if(e.k==='down_swipe'){if(lane<2){lane++;Snd.play('swish',.5,.85)}}return true};
  z.update=()=>{const k=on?1:0;ambient([['river',.55+.35*k],['water',.3*k],['steppe',0]]);Snd.loop('roar',0);
    if(!on&&!z.riding&&P.x>150&&P.x<400&&free()&&!z.boarded){z.boarded=1;board()}
    if(on&&!over){const dt=dlg?0:G.dt;rx+=dt*(rx>2430&&rx<2600?150:96);inv-=dt;jt-=dt;ry=lerp(ry,LANE[lane],dt*9);P.x=rx;P.y=ry;P.t+=0;Cam.focus={x:rx+W*.18,y:0};
      if((rx>1480&&mid<1)||(rx>2640&&mid<2)){mid=rx>2640?2:1;hits=0}
      if(Math.random()<dt*9)splashFx(rx-40,ry+4,2);
      for(const [x,l] of rocks)if(Math.abs(x-rx)<30&&l===lane&&inv<=0&&jt<=0){inv=1.4;hits++;Cam.shake=.5;Snd.play('thud',.8);Snd.play('splash',.7);splashFx(x,ry,20);if(hits>=3){restart()}else think(hits===1?'Эҳтиёт! Амад ба санг хӯрд.':'Амад аз ҳам меравад — боз як зарба бас!')}
      for(const a of apples)if(!a.got&&Math.abs(a.x-rx)<24&&a.l===lane){a.got=true;got++;Snd.play('bell',.5,1+got*.04);sparkle(a.x,LANE[a.l]-22,10,'#ff9070')}
      if(rx>FALL+8&&rx<FALL+22&&jt<=0&&inv<=0){inv=1.6;hits++;Cam.shake=.8;Snd.play('splash',1);splashFx(FALL,ry,40);if(hits>=3)restart();else think('Дар назди шаршара ба боло каш!')}
      if(rx>FALL-230&&rx<FALL-20)hintAt('up',rx+90,150,'Ҳозир — ба боло каш!');else if(rx<700)hintPad('up','Боло ё поён каш — амадро гардон');
      if(rx>3535){Cam.focus=null;land()}}
    exitAt(3770)};
  z.over=()=>{
    for(let y=232;y<272;y+=6)for(let i=0;i<6;i++){const x=Cam.x+((i*97+y*13-G.t*70)%(W+80)+W+80)%(W+80)-40;if(x>240&&x<3560)box(x,y+Math.sin(G.t*4+i)*1.2,9,1,'rgba(230,252,255,.45)')}
    for(let y=214;y<272;y+=3){const x=FALL+Math.sin(y*.3+G.t*13)*3;box(x-5,y,13,2,'rgba(240,255,255,.8)');box(x+10,y+1,7,2,'rgba(190,235,250,.6)')}
    const things=[];for(const [x,l] of rocks)things.push([LANE[l],()=>{img('rock'+(x%3),x,LANE[l]+9,{k:.95});box(x-24,LANE[l]+5+Math.sin(G.t*5+x)*1,48,2,'rgba(235,252,255,.85)')}]);
    for(const a of apples)if(!a.got)things.push([LANE[a.l],()=>img('apple',a.x,LANE[a.l]-16+Math.sin(G.t*3+a.x)*3)]);
    const bx=on?rx:262,by=on?ry-Math.sin(clamp(jt/.75,0,1)*3.14)*(jt>0?38:0):249;
    if(z.riding||(!on&&rx<300&&!z.landed))things.push([ (on?ry:249)+.1,()=>{if(on&&inv>0&&Math.floor(G.t*12)%2)cx.globalAlpha=.55;for(let i=-1;i<2;i++)img('log',bx+i*38,by+12+Math.sin(G.t*4+i)*1.2,{k:.72});
      if(on){spr('cat','sit',G.t*5|0,bx+36,by-2);spr('hero','raft',G.t*(8)|0,bx-8,by+2)}cx.globalAlpha=1}]);
    things.sort((a,b)=>a[0]-b[0]);for(const t of things)if(true)t[1]();birdFriend()};
  if(P.x>3000){rx=3600;z.boarded=1}
}},
/* ============ 5. a night by the fire ============ */
camp:{init(z){
  const st=()=>flag('night')||0;let sticks=flag('sticks')||0,light=flag('fire')?1:0,rubs=0;
  const FX=700;
  const mk=(x,key)=>{const o=add({g:'tap',x,r:40,off:!!flag(key),run(){o.off=true;setFlag(key);sticks++;setFlag('sticks',sticks);Snd.play('rope',.6);Snd.play('swish',.4);think(sticks<3?'Ҳезум: '+sticks+' аз 3':'Ҳезум бас аст. Ба ҷойи гулхан!')},draw(){img('stick',o.x,gy(o.x)+3,{k:1.2});if(Math.sin(G.t*3+x)>.9)sparkle(o.x,gy(o.x)-6,1)},update(){if(near(o.x,46)&&free())hintAt('tap',o.x,gy(o.x)-30,'Ҳезумро бардор')}});return o};
  mk(420,'s1');mk(1500,'s3');const s2=mk(772,'s2');if(!flag('bush'))s2.off=true;
  add({draw(){if(!flag('bush')){bush(764,229,40,30,['#122428','#1c3436','#28483e','#3c6450','#5c846c'],5);bush(790,229,30,20,['#122428','#1c3436','#28483e','#4c745c'],11)}}});
  /* fire */
  add({draw(){for(const [dx,a] of [[-15,'#5c4c4c'],[-6,'#6c5c58'],[7,'#54444c'],[16,'#64544c']])disc(FX+dx,228,5,a);if(sticks>=3||light){img('stick',FX-3,229,{rot:.3});img('stick',FX+5,229,{flip:true,rot:-.2})}
    if(light){const t=G.t;for(let i=0;i<16;i++){const u=((t*1.7+i*.137)%1),x=FX+Math.sin(i*5+t*3)*9*(1-u),y=225-u*(24+i%5*4)*light,r=(1-u)*5.6*light;disc(x,y,r,u<.3?'#fff2a8':u<.62?'#ffa030':'#e0481c')}if(Math.random()<G.dt*7)parts.push({x:FX+rnd(-6,6),y:214,vx:rnd(-9,9),vy:rnd(-50,-22),life:rnd(.6,1.6),c:'#ffc860',r:1.4,glow:1})}}});
  add({g:'tap',x:FX-36,r:52,when:()=>!light&&sticks>=3&&!z.rubbing,run(){z.rubbing=true;P.lock++;walkHero(FX-34).then(()=>{P.face=1;P.pose=()=>['kneel',rubs]})},update(){if(!light&&sticks>=3&&near(FX-36,60)&&free()&&!z.rubbing)hintAt('tap',FX,200,'Гулхан созем')}});
  z.onRub=()=>{};
  async function lit(){light=1;setFlag('fire');Snd.play('ignite',1);sparkle(FX,218,30,'#ffb040');z.rubbing=false;P.pose='kneel';await wait(1.4);P.pose=null;await say(me,'Оташ даргирифт! Акнун шикамро фикр кунем.');P.lock--}
  /* fishing */
  let fish=flag('fish')||0,bob=null;
  add({g:'tap',x:956,r:40,when:()=>light&&fish<2&&!flag('ate')&&!z.fishing,run(){z.fishing={s:'wait',t:rnd(2,4)};P.lock++;walkHero(958).then(()=>{P.face=1;P.pose=()=>['fish',!z.fishing?0:z.fishing.s==='bite'?G.t*16|0:z.fishing.s==='pull'?3:0];Snd.play('swish',.7);bob={x:1056,y:232};wait(.4).then(()=>{Snd.play('splash2',.5)})})},
    update(){if(light&&fish<2&&!flag('ate')&&near(956,52)&&free()&&!z.fishing)hintAt('tap',990,200,'Моҳӣ бигир')}});
  async function caught(){const f=z.fishing;f.s='pull';Snd.play('splash',.9);splashFx(bob.x,232,24);let t=0;f.fx=bob.x;f.fy=232;await until(()=>{t+=G.dt;f.fx=lerp(1056,962,t/.7);f.fy=232-Math.sin(clamp(t/.7,0,1)*3.14)*80-t*30;return t>.7});fish++;setFlag('fish',fish);Snd.play('good',.7);
    if(fish<2){think('Яке шуд! Боз яктои дигар.');z.fishing={s:'wait',t:rnd(2,4)};bob={x:rnd(1036,1080),y:232};Snd.play('swish',.6)}else{z.fishing=null;bob=null;P.pose=null;think('Ду моҳӣ! Ба сӯи оташ.');P.lock--}}
  /* cooking */
  let cook=0,cooking=false;
  add({g:'tap',x:FX-30,r:48,when:()=>light&&fish>=2&&!flag('ate')&&!z.cooking,run(){z.cooking='wait';P.lock++;walkHero(FX-46).then(()=>{P.face=1;P.pose='sit'})},update(){if(light&&fish>=2&&!flag('ate')&&near(FX-30,60)&&free()&&!z.cooking)hintAt('tap',FX,196,'Моҳиро пазем')}});
  async function feast(){z.cooking='eat';Snd.play('good',.8);P.pose='sit';await wait(1);P.pose=()=>['eat',G.t*4|0];for(let i=0;i<4;i++){Snd.play('eat',.95,rnd(.9,1.1));await wait(1.5)}
    P.pose='sit';Snd.play('purr',.9);await say(me,'Алҳол ҳеҷ таоме аз ин ширинтар набуд.');
    await wait(.6);Snd.play('yip',.8,1.1,.7);z.fox={x:1000,tx:752};await until(()=>z.fox.x<=753);Snd.play('yip',.6);await say(me,'Тӯлаи рӯбоҳ… Гурусна менамояд.');
    const a=await ask(me,'Чӣ кунам?',['«Биё, нисфи моҳӣ аз они ту»','«Ин танҳо ба худам мерасад»'],'v_yovar');
    if(a===0){setFlag('fox');Snd.play('eat',.8,1.3);await wait(1.2);Snd.play('yip',.8,1.25);sparkle(752,205,18,'#ffb870');await say(me,'Бихӯр. Ризқи туро ҳам дода шудааст.')}else{await wait(.5);Snd.play('yip',.4,.8);z.fox.leave=1;await say(me,'…Ӯ сарашро хам карда рафт.')}
    setFlag('ate');if(!flag('fox'))z.fox.leave=1;
    await catSay('Мррр…');await say(me,'Ситораҳоро бин. Бобо мегуфт: онҳо роҳро нишон медиҳанд.');z.stars={n:0};z.cooking=false}
  const STARS=[[200,150],[285,128],[368,150],[452,184],[466,272],[596,300],[622,200]];
  const sp=i=>{const s=STARS[i];return[s[0]+(W*SC-820)/2,s[1]]};
  async function sleep(){z.sleeping=true;Snd.play('good',1);await wait(1.2);await say(me,'Ҳафт бародарон! Пас шимол он тараф аст — маҷро ҳам аз он сӯ меояд.');z.stars=null;P.pose='look';await wait(1.5);await say(me,'Шаб ба хайр, мушак.');fade.t=1;fade.speed=.6;Snd.play('purr',.9);await wait(3.4);Snd.play('chirp',.8);Snd.play('chirp2',.6);await wait(1);P.pose=null;setFlag('night',1);Z.leaving=false;nextZone()}
  z.input=e=>{
    if(dlg)return false;
    if(z.rubbing){if(e.k==='rub'){rubs++;Snd.play('rub',.7,rnd(.9,1.15));parts.push({x:FX+rnd(-4,4),y:222,vx:rnd(-20,20),vy:rnd(-30,-5),life:.5,c:'#ffd070',r:1.3,glow:1});if(rubs%4===0)dust(FX,220,4,'#a8a8b0');if(rubs>=14){z.rubbing='lit';lit()}}return true}
    if(z.fishing){const f=z.fishing;if(e.k==='tap'&&bob){if(f.s==='bite'){caught()}else if(f.s==='wait'){f.t=rnd(2,3.5);Snd.play('splash2',.4);think('Барвақт! Интизор шав, то пӯкак ғӯта занад.')}}return true}
    if(z.cooking==='wait'){if(e.k==='hold'){cooking=true;cook=0}if(e.k==='release'&&cooking){cooking=false;if(cook<2.2){think('Ҳанӯз хом аст.')}else if(cook<=3.9){feast()}else{think('Андаке сӯхт! Боз кӯшиш кун.');Snd.play('bad',.7)}cook=0}return true}
    if(z.stars&&!z.sleeping&&!z.cooking){const p=e.p;if(e.k==='tap'||e.k==='move'){const s=sp(z.stars.n);if(p.key||Math.hypot(p.x*SC-s[0],p.y*SC-s[1])<34){z.stars.n++;Snd.play('note'+(z.stars.n%4),.7,1+z.stars.n*.05);if(z.stars.n>=7)sleep()}}return true}
    return false};
  const tr=triggers([{x:130,fn:()=>{if(!light)cut(async()=>{await say(me,'Офтоб нишаст. Шабро ҳамин ҷо мегузаронем.');await say(me,'Аввал ҳезуми хушк лозим.')})}}]);
  const sh=[{every:12,n:'hum',v:.1}];
  z.update=()=>{tr();ambient([['night',.8],['fire',light?clamp(1-Math.abs(P.x-FX)/600,.12,.95):0],['water',clamp(1-Math.abs(P.x-1080)/420,0,1)*.55],['river',0]]);oneShots(sh);
    const f=z.fishing;if(f&&bob&&!dlg){f.t-=G.dt;if(f.s==='wait'&&f.t<0){f.s='bite';f.t=1.15;Snd.play('splash2',.9,1.2);splashFx(bob.x,232,10)}else if(f.s==='bite'){if(f.t<0){f.s='wait';f.t=rnd(1.8,3.6);think('Гурехт! Боз интизор мешавем.')}else hintAt('tap',bob.x,196,'Ҳозир ламс кун!')}}
    if(z.rubbing===true)hintAt('rub',FX,184,'Тез-тез чапу рост соиш деҳ');
    if(z.cooking==='wait'){if(cooking){cook+=G.dt;if(Math.floor(cook*3)!==Math.floor((cook-G.dt)*3))Snd.play('rub',.25,.5)}else hintPad('hold','Ангуштро нигоҳ дор; тиллоӣ шуд — сар деҳ')}
    const fx=z.fox;if(fx){if(fx.leave){fx.x+=G.dt*50;if(fx.x>1000)z.fox=null}else fx.x=Math.max(752,fx.x-G.dt*55)}
    if(free()&&sticks<3&&P.x>720&&P.x<830&&!flag('bush'))hintAt('tap',Cat.x,Cat.y-26,'Мушакро ламс кун');
    if(flag('ate')&&!z.stars&&!z.sleeping&&free()&&P.x<1200)z.stars={n:0};
    if(P.x>1840&&!flag('ate')){P.x=1840;if(!z.said){z.said=1;think('Дар торикӣ роҳ рафтан хатарнок аст.')}}
    for(const c of [350,620,900])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c)};
  z.over=()=>{if(light){glow(FX,212,150+Math.sin(G.t*11)*5,'255,150,60',.36);glow(FX,220,50,'255,220,140',.3)}
    const fx=z.fox;if(fx)spr('fox',!fx.leave&&fx.x<=753?'sit':'walk',G.t*9|0,fx.x,229,!fx.leave);
    if(bob&&z.fishing&&z.fishing.s!=='pull'){const d=z.fishing.s==='bite'?3+Math.sin(G.t*30)*3:Math.sin(G.t*3);line(P.x+30,P.y-52,bob.x,bob.y-4+d,.6,'#d8d8e8');disc(bob.x,bob.y-2+d,3.4,'#f04838');disc(bob.x,bob.y-5+d,2,'#fff')}
    if(z.fishing&&z.fishing.s==='pull')spr('fish','a',G.t*20|0,z.fishing.fx,z.fishing.fy,true,{rot:Math.sin(G.t*22)*.5});
    for(let i=0;i<fish&&!flag('ate')&&!z.cooking;i++)spr('fish',i?'b':'a',0,FX+54+i*18,224,false,{k:.6,rot:1.4});
    birdFriend()};
  z.screen=()=>{
    if(z.cooking==='wait'){const c=cooking?cook:0,col=c<1.1?'#9ab4c0':c<2.2?'#d8b890':c<=3.9?'#f0a830':'#4c3024';cx.fillStyle='rgba(30,20,38,.72)';rr(W-130,40,260,110,16);cx.fill();spr_ui('fish',col,W,96);cx.fillStyle='#584858';rr(W-110,128,220,9,4);cx.fill();cx.fillStyle='#f0b040';rr(W-110+220*2.2/5,128,220*1.7/5,9,3);cx.fill();cx.fillStyle='#fff';cx.fillRect(W-110+220*Math.min(1,c/5)-2,123,4,19)}
    if(z.stars){cx.fillStyle='rgba(6,8,30,.82)';cx.fillRect(0,0,W*SC,540);for(let i=0;i<60;i++){cx.fillStyle='rgba(255,255,255,.6)';cx.fillRect((i*191)%(W*SC),(i*83)%500,2,2)}
      cx.strokeStyle='#ffe8a0';cx.lineWidth=3;cx.beginPath();for(let i=0;i<z.stars.n;i++){const s=sp(i);i?cx.lineTo(...s):cx.moveTo(...s)}cx.stroke();
      STARS.forEach((_,i)=>{const s=sp(i),on=i<z.stars.n,nxt=i===z.stars.n,r=on?9:nxt?8+Math.sin(G.t*6)*3:5;const g=cx.createRadialGradient(s[0],s[1],0,s[0],s[1],r*3);g.addColorStop(0,'rgba(255,240,180,.9)');g.addColorStop(1,'rgba(255,240,180,0)');cx.fillStyle=g;cx.fillRect(s[0]-30,s[1]-30,60,60);cx.fillStyle='#fffbe8';cx.beginPath();cx.arc(s[0],s[1],r*.6,0,7);cx.fill()});
      if(z.stars.n===0){cx.font=FONT(20);cx.textAlign='center';cx.fillStyle='#fff4dc';cx.fillText('Ситораҳоро яке-яке ламс кун',W,440);cx.textAlign='left';const a=sp(0),b=sp(1),u=(G.t*.8)%1;cx.fillStyle='rgba(255,244,220,.8)';cx.beginPath();cx.arc(lerp(a[0],b[0],u),lerp(a[1],b[1],u),11,0,7);cx.fill()}}};
  z.onCat=()=>{if(!flag('bush')&&free()&&P.x>600&&P.x<900){cut(async()=>{await catGo(776,true);for(let i=0;i<3;i++){dust(772,220,8,'#28483e');Snd.play('swish',.5);await wait(.28)}Snd.play('meow',.9);setFlag('bush');s2.off=!!flag('s2');catFree()});return true}return false};
}},
/* ============ 6. the stone mason ============ */
mason:{init(z){
  const SOCK=[[812,2],[848,0],[884,1]];let done=!!flag('bridge');
  const slab={x0:896,x1:1074,y:228,m:'rock',off:!done};z.solids.push(slab);
  const G_={x:1215,up:done?1:0,blink:0};let slabY=done?228:-80;
  const stones=[0,1,2].map(i=>{const home=[210,430,690][i];const o=pickup('shape'+i,home,{text:'Сангро бардор'});if(flag('set'+i))o.off=true;o.i=i;return o});
  const filled=()=>[0,1,2].filter(i=>flag('set'+i)).length;
  add({draw(){if(done)return;const s=Cam.z*SC;for(const [dy,pad,c] of [[0,0,'#241c28'],[1.5,1.5,'#7c7488'],[4,4,'#625a72']]){cx.fillStyle=c;cx.beginPath();cx.roundRect(sx(790+pad),sy(196+dy),(116-pad*2)*s,(44-dy)*s,7*s);cx.fill()}box(796,198,104,1.6,'#a49cb4');for(let i=0;i<22;i++)box(795+i*37%102,201+i*23%32,3+i%3,1.4,i%2?'#524a62':'#8c849c');box(792,232,14,3,'#5c7c3c');box(884,233,18,3,'#6c8a3a');
    for(const [x,k] of SOCK){img('hole'+k,x,234,{k:.8,ay:.8});if(flag('set'+k))img('shape'+k,x,234,{k:.8,ay:.8});if(flag('set'+k))glow(x,222,26,'255,210,120',.35)}}});
  add({g:'tap',x:848,r:64,when:()=>!done&&!!P.carry,run(){const k=P.carry.slice(5)|0;let best=SOCK.reduce((a,b)=>Math.abs(b[0]-P.x)<Math.abs(a[0]-P.x)?b:a);
      if(best[1]===k){P.carry=null;setFlag('set'+k);Snd.play('grind',.8);Snd.play('note'+k,.7);sparkle(best[0],218,16);if(filled()===3)build()}else{Snd.play('bad',.7);think('Ин ҷо ҷояш нест. Шаклашро нигоҳ кун.')}},
    update(){if(!done&&P.carry&&near(848,80)&&free()){const k=P.carry.slice(5)|0,s=SOCK.find(s=>s[1]===k);hintAt('tap',P.x,170,'Дар назди ҷойи ҳамшакл ламс кун')}}});
  /* put a stone down elsewhere */
  z.onTap=p=>{if(P.carry&&free()&&!near(848,70)){const k=P.carry.slice(5)|0;const o=stones[k];o.x=clamp(P.x+P.face*24,40,780);o.off=false;P.carry=null;Snd.play('thud',.4)}else if(p.key&&z.onCat)z.onCat()};
  async function build(){await cut(async()=>{done=true;Snd.play('rumble',1);Cam.zt=.7;Cam.focus={x:985,y:0};await wait(1);z.hand=1;let t=0;Snd.play('grind',1,.7);await until(()=>{t+=G.dt;slabY=lerp(-80,228,ease(t/2.2));return t>2.2});slab.off=false;setFlag('bridge');Cam.shake=.8;Snd.play('thud',1,.7);dust(900,228,30);dust(1070,228,30);await wait(.6);z.hand=2;
    await say({x:1185,y:70},'Роҳ аз як санг сар мешавад, писар.','v_giant');await say({x:1185,y:70},'Пуле, ки барои дигарон монад, баъди ту ҳам хизмат мекунад.','v_giant');await say(me,'Ташаккур, устои бузург!');Cam.zt=1;Cam.focus=null;z.hand=0})}
  let lift=null;
  async function raise(){await cut(async()=>{Cam.zt=.78;await walkHero(1452);Snd.play('rumble',.8);lift={x:1452,y:330};let t=0;await until(()=>{t+=G.dt;lift.y=lerp(330,236,ease(t/1.2));return t>1.2});await say({x:1380,y:80},'Девор баланд аст. Биё, бар кафи ман нишин.','v_giant');await catHop(1476,226,20);z.noPhysics=true;Cat.busy=true;Snd.play('grind',.8,.6);t=0;P.pose='idle';
    await until(()=>{t+=G.dt;const u=ease(t/2.4);lift.x=lerp(1452,1500,u);lift.y=lerp(236,150,u);P.x=lift.x-6;P.y=lift.y-6;Cat.x=lift.x+24;Cat.y=lift.y-6;return t>2.4});P.pose=null;z.noPhysics=false;climbTo(1552,150);await catHop(1530,150,22);catFree();setFlag('lifted');checkpoint(1560);t=0;await until(()=>{t+=G.dt;lift.y=lerp(150,340,ease(t/1.4));return t>1.4});lift=null;Cam.zt=1})}
  z.mid=()=>{const a=clamp((P.x-430)/260,0,1)*(P.x>1750?clamp(1-(P.x-1750)/150,0,1):1);if(a<=0)return;G_.up=lerp(G_.up,P.x>640||done?1:0,G.dt*1.5);const y=268+(1-ease(G_.up))*170+Math.sin(G.t*.8)*2;img('mason',G_.x,y,{k:.5});
    const bl=G.t%5<.14;const ex=G_.x-310*.5,ey=y-540*.5;eye(ex+234*.5,ey+198*.5,18,{blink:bl,lid:'#6c7a70'});eye(ex+356*.5,ey+190*.5,15,{blink:bl,lid:'#5c6a68'})};
  /* the hand is always joined to his shoulder by the same long arm */
  const arm=(gx,gy,k,flip)=>{const d=flip?-1:1,ex=gx+d*236*k,ey=gy-48*k,s=[G_.x+66,166+(1-ease(G_.up))*170],m=[(ex+s[0])/2+(flip?20:50),Math.max(ey,s[1])+58];limb('skin_s',s,m,[ex-d*8,ey+2],54,29,{moss:80});img('masonhand',gx,gy,{k,ax:130/430,ay:92/260,flip})};
  let away=0;
  z.over=()=>{if(z.hand===1){away=1;arm(1040,slabY+16,.4,false)}else if(away>0&&z.hand===2){away=Math.max(0,away-G.dt*.7);arm(lerp(1190,1040,away),lerp(330,slabY+16,away),.4,false)}if(slabY>-70){img('slab',985,slabY+27,{k:1.68,ay:1})}if(lift)arm(lift.x+2,lift.y-4,.36,true);birdFriend()};
  const tr=triggers([{x:650,fn:()=>{if(!done)cut(async()=>{Snd.play('rumble',1);Cam.shake=1.2;Cam.zt=.7;Cam.focus={x:960,y:0};await wait(2.4);Snd.play('hum2',.8);await say({x:1185,y:70},'Кӣ дар роҳи ман қадам мезанад?','v_giant');await say(me,'Ман Ёварам. Паи оби гумшудаи деҳаам меравам.');await say({x:1185,y:70},'Пулам шикаст. Се санг бояд ҳар яке ба ҷойи худ нишинад.','v_giant');Cam.zt=1;Cam.focus=null})}}]);
  const sh=[{every:10,n:'chirp',v:.22},{every:13,n:'hum3',v:.1}];
  z.update=()=>{ambient([['forest',.55],['gorge',.35],['night',0],['fire',0],['water',0]]);oneShots(sh);tr();
    if(!done&&P.x>820&&P.edge&&free())think('Пул нест. Аввал сангҳоро ҷо ба ҷо кун.');
    if(P.x>1424&&P.x<1500&&P.y>200&&!lift&&free()&&done)raise();
    for(const c of [180,640,1100,1700])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c);
    exitAt(2070)};
  if(P.x>1500)G_.up=1;
  z.onCat=()=>{if(!done&&P.x<800){const s=stones.find(s=>!s.off);if(s&&!P.carry){catGo(s.x+24,true).then(()=>{Snd.play('meow',.8);catFree()});return true}}return false};
}},
/* ============ 7. the misty marsh ============ */
marsh:{init(z){
  const SINK=[[620,646],[780,806]];let stand=0,noise=0,stir=0,calm=!!flag('calm');
  const BX=1520;
  add({draw(){const awake=stir>0||z.roar>0;spr('thorn',awake?'awake':'sleep',awake?G.t*6|0:G.t*1.4|0,BX+30,236,false,{k:.92});if(!awake&&Math.floor(G.t/1.3)%3===0)for(let i=0;i<3;i++){const u=(G.t*.7+i*.33)%1;cx.globalAlpha=1-u;cx.fillStyle='#e8f0e8';cx.font=FONT(14+i*4);cx.fillText('z',sx(BX+130+u*26),sy(190-u*40));cx.globalAlpha=1}}});
  z.over=()=>{if(flag('bird'))for(const s of SINK)if(Math.abs(P.x-s[0])<200){spr('bird','fly',G.t*16|0,s[0]+13+Math.sin(G.t*5)*5,196+Math.sin(G.t*8)*4,false);if(P.x<s[0])hintAt('tap',s[0]+13,180,'Паранда: ин санг мелағжад!')}
    for(const s of SINK)if(Math.sin(G.t*2.3+s[0])>.6){disc(s[0]+4+(G.t*20%18),241,1.6,'#c0e0d0')}
    for(let i=0;i<7;i++){const w=300,x=Cam.x+((i*170+G.t*(9+i*2)-Cam.x*.35)%(W+w*2)+W+w*2)%(W+w*2)-w;const y=150+i*17;const g=cx.createRadialGradient(sx(x),sy(y),0,sx(x),sy(y),w);g.addColorStop(0,'rgba(210,224,214,.2)');g.addColorStop(1,'rgba(210,224,214,0)');cx.fillStyle=g;cx.save();cx.translate(sx(x),sy(y));cx.scale(1,.26);cx.translate(-sx(x),-sy(y));cx.fillRect(sx(x)-w,sy(y)-w,w*2,w*2);cx.restore()}
    if(flag('bird'))birdFriend();
    if(!calm&&P.x>1300&&P.x<1740){const X=sx(BX+20)-70,Y=sy(112);cx.fillStyle='rgba(30,20,38,.6)';rr(X,Y,140,12,6);cx.fill();cx.fillStyle=noise>.65?'#e84838':'#a8d868';rr(X+2,Y+2,Math.max(4,136*clamp(noise,0,1)),8,4);cx.fill();cx.font=FONT(15);cx.fillStyle='#fff4dc';cx.fillText('Хоби дев',X+34,Y-10)}};
  async function wakeUp(){noise=0;stir=0;z.roar=1.6;Snd.play('roar',1);Cam.shake=1.2;P.lock++;await wait(1);Z.safe=1190;respawn();await wait(.9);P.lock=Math.max(0,P.lock-1);think('Ӯ бедор шуд! Оҳиста, бе давидан.')}
  const tr=triggers([{x:120,fn:()=>cut(async()=>{await say(me,'Ботлоқи туманнок… Сангҳоро эҳтиёт интихоб мекунем.')})},
    {x:1220,fn:()=>{if(!calm)cut(async()=>{Snd.play('snore',1);Cam.focus={x:1520,y:0};await wait(1.6);await say(me,'Ҳсс! Махлуқи хордор хуфтааст.');await say(me,'Бояд оҳиста гузарем. Давидан мумкин не.');Cam.focus=null})}}]);
  let sn=0;
  z.update=()=>{ambient([['marsh',.85],['forest',0],['gorge',0]]);tr();z.roar=Math.max(0,(z.roar||0)-G.dt);
    const dist=Math.abs(P.x-BX);sn-=G.dt;if(!calm&&dist<460&&sn<0&&!z.roar){sn=3.4;Snd.play('snore',clamp(1-dist/520,.1,.8),1,(BX-P.x)/300)}
    let onSink=P.st==='walk'&&P.y>200&&SINK.find(s=>P.x>=s[0]-2&&P.x<=s[1]+2);if(onSink&&!dlg){stand+=G.dt;if(Math.random()<G.dt*14)splashFx(P.x,240,3);Cam.shake=Math.max(Cam.shake,stand*.25);if(stand>1.15){stand=0;Snd.play('splash',1);splashFx(P.x,238,36);Z.safe=390;respawn();think('Санг ғӯтид! Дар он наист.')}}else stand=0;
    if(free()&&P.edge&&((P.x>380&&P.x<870)||(P.x>1880&&P.x<1990)))hintAt('up',P.x+40,170,'Ба боло каш — ҷаҳ');
    if(!calm&&P.x>1330&&P.x<1700&&!dlg&&!Z.respawning&&!z.roar){const v=Math.abs(P.vx);noise+=G.dt*(v>70?1.5:v>40?.07:v>5?-.12:-.3);if(P.st==='arc')noise+=G.dt*.8;noise=clamp(noise,0,1.1);
      if(P.x>1480&&!z.stirred){z.stirred=1;stir=6;Snd.play('hum2',.7,.7);Snd.play('roar',.35,.7)}
      if(stir>0){stir-=G.dt;hintAt('tap',Cat.x,Cat.y-26,'Мушакро ламс кун!');noise+=G.dt*(v>5?.2:.05);if(stir<=0){noise=1.2}}
      if(noise>=1){z.stirred=0;wakeUp()}}
    if(P.x>1700&&!calm&&z.stirred&&stir<=0){calm=true;setFlag('calm')}
    for(const c of [390,890,1190,1760,2040])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c);
    exitAt(2470)};
  z.onCat=()=>{if(stir>0){const back=P.x;cut(async()=>{stir=0;await catGo(BX+104,false);Snd.play('purr',1);for(let i=0;i<3;i++){sparkle(BX+118,190,8,'#ff9cb0');await wait(.8)}Snd.play('snore',.8);noise=0;calm=true;setFlag('calm');await say(me,'Оромаш кардӣ… Меҳрубонӣ ҳатто хорро нарм мекунад.');catFree()});return true}return false};
}},
/* ============ 8. the washer of trees ============ */
washer:{init(z){
  let solved=!!flag('riddles');let washed=flag('washed')||0;
  const wall={x0:896,x1:912,type:'wall',off:solved};z.blocks.push(wall);
  const FX=760,face=()=>({x:FX,y:74});
  let rise=solved?1:0;
  z.mid=()=>{rise=lerp(rise,P.x>420||solved?1:0,G.dt*1.2);const k=.62,y=262+(1-ease(rise))*230+Math.sin(G.t*.7)*3;img('washer',FX,y,{k});if(rise>.5){const e=DATA.sprites.washer.eyes,x0=FX-260*k,y0=y-440*k,bl=G.t%6<.16;for(const [ex,ey,r] of e)eye(x0+ex*k,y0+ey*k,r*k*.62,{blink:bl,lid:'#6c4c38',iris:'#5c9c40'})}};
  const trees=[1010,1140,1270].map((x,i)=>({x,clean:i<washed?1:0,r:0}));
  add({draw(){for(const t of trees){spr('sapling','g',1,t.x,230,t.x%2,{k:1.75});const d=1-t.clean;if(d>0){cx.globalAlpha=.78*d;for(let i=0;i<46;i++)disc(t.x+Math.sin(i*7.3)*32*(.4+((i*13)%10)/16),150+((i*29)%52),4+i%4,i%3?'#a8906c':'#c4ac84');cx.globalAlpha=1}if(t.clean>=1&&Math.random()<G.dt*1.5)sparkle(t.x+rnd(-26,26),rnd(140,190),2,'#d8ffb0')}}});
  const Q=[['Он чист, ки ҳар чӣ диҳӣ, кам намешавад?',['Тилло','Илм','Нон'],1,'Рост! Донишро бахшӣ — афзун мешавад.'],
    ['Меваи дарахте, ки шинондӣ, ба кӣ мерасад?',['Танҳо ба худат','Ба ҳеҷ кас','Ба ҳар раҳгузар'],2,'Рост! Ва ҳар луқмаи онҳо барои ту некӣ мемонад.'],
    ['Паҳлавони ҳақиқӣ кист?',['Он ки ҳангоми хашм худро нигоҳ медорад','Он ки ҳамаро меафтонад','Он ки баландтар дод мезанад'],0,'Рост! Нерӯи калон дар дили ором аст.']];
  async function riddles(){await cut(async()=>{Snd.play('creak',1,.6);Cam.zt=.74;Cam.focus={x:700,y:0};await wait(2);await say(face,'Ман дарахтшӯям. Чанг ба баргҳои ман нишаст, чунки об нест.','v_tree');await say(face,'Пеш аз гузаштан се саволи маро ҷавоб деҳ.','v_tree');
    let i=flag('q')||0;while(i<3){const q=Q[i];const a=await ask(face,q[0],q[1],'v_tree');if(a===q[2]){Snd.play('good',.9);sparkle(FX,120,30,'#d8ffb0');await say(face,q[3],'v_tree');i++;setFlag('q',i)}else{Snd.play('bad',.8);await say(face,'Не… Шитоб накун. Боз андеша кун.','v_tree')}}
    solved=true;wall.off=true;setFlag('riddles');await say(face,'Роҳ кушода аст. Аммо… ин се ниҳоли чангзадаро мебинӣ?','v_tree');Cam.zt=1;Cam.focus=null})}
  let active=null,hand=0;
  z.onRub=p=>{if(!solved||P.lock)return;const t=trees.find(t=>t.clean<1&&Math.abs(P.x-t.x)<62);if(!t)return;t.r++;t.clean=Math.min(1,t.r/12);P.pose='up';P.face=t.x>P.x?1:-1;z.pz=.35;Snd.play('swish',.5,rnd(.9,1.2));splashFx(t.x+rnd(-24,24),rnd(150,180),4);
    if(t.clean>=1){washed++;setFlag('washed',washed);Snd.play('good',.8);sparkle(t.x,160,26,'#d8ffb0');P.pose=null;if(washed===3)reward()}};
  async function reward(){await cut(async()=>{Cam.zt=.8;await say(face,'Ҳо-о… Нафас кашидан осон шуд.','v_tree');hand=.001;Snd.play('creak',.8,.7);await wait(1.8);setFlag('leaf');Snd.play('bell',.9);await say(face,'Ин барги тарро гир. Зери об нафасатро дарозтар мекунад.','v_tree');await say(me,'Ташаккур!');hand=0;Cam.zt=1})}
  z.over=()=>{if(hand>0){hand=Math.min(1,hand+G.dt*.7);const hx=lerp(FX+170,P.x-104,ease(hand)),e=[hx-98,P.y-94],s=[FX+96,150];limb('skin_w',s,[(s[0]+e[0])/2,Math.min(s[1],e[1])-40],[e[0]+8,e[1]+3],46,52,{edge:'#241812',light:'rgba(220,190,140,.25)',moss:36,cols:['#3c7a40','#5c9a48','#8cbc50','#2c5a38']});img('washhand',hx,P.y+2,{k:.82,ax:.5,ay:.8,flip:true});if(hand>.8){P.face=-1;disc(P.x-34,P.y-52,5,'#7cc850');glow(P.x-34,P.y-52,28,'190,255,140',.6)}}birdFriend()};
  const tr=triggers([{x:600,fn:()=>{if(!solved)riddles()}},{x:100,fn:()=>cut(async()=>{await say(me,'Ин бешаи хомӯш… Гӯё касе моро тамошо мекунад.')})}]);
  const sh=[{every:11,n:'creak',v:.22},{every:8,n:'chirp2',v:.18}];
  z.update=()=>{ambient([['grove',.85],['marsh',0]]);oneShots(sh);tr();if(z.pz){z.pz-=G.dt;if(z.pz<=0){z.pz=0;if(P.pose==='up')P.pose=null}}
    if(solved&&washed<3&&free()){const t=trees.find(t=>t.clean<1&&Math.abs(P.x-t.x)<62);if(t)hintAt('rub',t.x,160,'Чапу рост каш — баргро шӯй')}
    if(P.x>1380&&washed<3&&!z.w){z.w=1;think('Ниҳолҳо ҳанӯз чангзадаанд…')}
    for(const c of [300,940,1300])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c);
    exitAt(1470)};
}},
/* ============ 9. the dark cave ============ */
cave:{init(z){
  let lamp=flag('light')||'';const LAMPS=[520,760,1010,1260,1540,1780,2120,2330];
  /* chimes and the stone door */
  const SEQ=[2,0,3,1,2],CH=[930,978,1026,1074];let got=0,playing=false,lit=[0,0,0,0],door=flag('door')?1:0;
  const doorB={x0:1172,x1:1204,type:'wall',off:!!flag('door')};z.blocks.push(doorB);
  add({draw(){CH.forEach((x,i)=>{const l=lit[i];img('chime'+i,x,230,{k:1+l*.12});if(l>0)glow(x,200,52,['120,180,255','230,140,230','130,230,150','255,200,100'][i],l*.75)})}});
  add({front:true,draw(){const h=130*(1-door);if(h<2)return;box(1170,98-door*40,36,h,'#4c4458');box(1174,102-door*40,10,h-8,'#6c6280');for(let i=0;i<4&&i*30<h-20;i++)box(1180,112+i*30-door*40,22,3,'#2c2638')}});
  async function melody(){if(playing)return;playing=true;got=0;await wait(.4);for(const k of SEQ.slice(0,flag('door')?0:5)){lit[k]=1;Snd.play('note'+k,.95);await wait(.65)}playing=false}
  /* the cat holds the gate, then you hold it for the cat */
  const gateB={x0:1608,x1:1636,type:'wall',off:!!flag('coop')};z.blocks.push(gateB);let gate=flag('coop')?1:0,catOn=false,lever=false;
  add({draw(){box(1488,226-(catOn?0:3),30,5,'#a89c70');if(catOn)glow(1503,224,30,'255,220,120',.4);line(1700,228,1700+(lever?14:-12),196,5,'#c0a468');disc(1700+(lever?14:-12),195,5,'#e8604c')}});
  add({front:true,draw(){const h=130*(1-gate);if(h<2)return;for(let x=1610;x<1636;x+=8)box(x,98,4,h,'#8c8498');box(1606,96,34,6,'#6c6280')}});
  add({g:'hold',x:1700,r:44,noJoy:true,when:()=>catOn&&P.x>1640,start(){lever=true;Snd.play('creak',.9);cut(async()=>{Snd.play('meow2',.8);Cat.pose=null;catOn=false;await catGo(1668,true);catFree();setFlag('coop');gateB.off=true;lever=false;await say(me,'Ту маро гузарондӣ, ман туро. Ҳамроҳӣ ҳамин аст.')})},end(){if(!flag('coop'))lever=false},update(){if(catOn&&P.x>1640&&P.x<1750&&free())hintAt('hold',1700,180,'Дастакро нигоҳ дор')}});
  /* the low tunnel */
  z.blocks.push({x0:1862,x1:2040,type:'low'});
  add({front:true,draw(){cx.fillStyle='#17121f';cx.beginPath();const pts=[[1836,0],[2066,0],[2058,96],[2040,122],[2006,112],[1968,128],[1930,114],[1896,130],[1864,118],[1842,92]];pts.forEach((p,i)=>i?cx.lineTo(sx(p[0]),sy(p[1])):cx.moveTo(sx(p[0]),sy(p[1])));cx.fill()}});
  /* the rubble */
  let clear=flag('rubble')||0;const rubB={x0:2150,x1:2196,type:'wall',off:clear>=3};z.blocks.push(rubB);
  add({draw(){if(clear<3){const n=3-clear;if(n>0)img('rocks3',2174,232,{k:1.35});if(n>1)img('rock0',2168,196,{k:1.25});if(n>2)img('rock2',2180,170,{k:1.2})}}});
  add({g:'tap',x:2128,r:46,when:()=>clear<3&&!flag('fox')&&!z.lifting,run(){z.lifting=1;cut(async()=>{P.pose='push';P.face=1;Snd.play('grind',.8);await wait(.9);clear++;setFlag('rubble',clear);Snd.play('thud',.8);dust(2166,220,24);P.pose=null;if(clear>=3){rubB.off=true;await say(me,'Уф… Роҳ кушода шуд.')}z.lifting=0})},update(){if(clear<3&&!flag('fox')&&near(2128,56)&&free())hintAt('tap',2160,150,'Санг бардор')}});
  async function foxHelps(){await cut(async()=>{z.fox={x:P.x-170};Snd.play('yip',.9,1.2,-.6);await until(()=>z.fox.x>=2126);await say(me,'Ин ҳамон тӯлаи рӯбоҳ! Аз паи мо омадааст.');while(clear<3){for(let i=0;i<3;i++){dust(2164,224,14);Snd.play('swish',.6);await wait(.3)}clear++;Snd.play('thud',.7)}setFlag('rubble',3);rubB.off=true;Snd.play('yip',.8,1.3);await say(me,'Як луқма нон додам — як роҳ кушод.');z.fox.go=1})}
  const keeper=()=>({x:356,y:96});let handY=-200;
  async function meetKeeper(){await cut(async()=>{Snd.play('hum3',.9);z.keeper=1;await wait(1.6);await say(keeper,'Ман фонусбони торикиям. Равшанӣ мехоҳӣ?','v_water');const a=await ask(keeper,'Барои кӣ фурӯзон кунам?',['«Роҳро равшан кун, то дигарон ҳам бинанд»','«Танҳо пеши пои худамро равшан кун»'],'v_water');
    lamp=a===0?'all':'me';setFlag('light',lamp);Snd.play('ignite',.9);Snd.play('good',.7);await say(keeper,a===0?'Чароғе, ки барои раҳгузар мемонад, туро низ равшан мекунад.':'Майлаш. Равшании хурд ба ту.','v_water');z.keeper=2})}
  z.onTap=p=>{if(playing||door||!(P.x>890&&P.x<1130)){if(p.key&&z.onCat)z.onCat();return}let i=CH.findIndex(x=>Math.abs(p.x-sx(x)/SC)<22*Cam.z&&p.y>sy(150)/SC);if(p.key)i=CH.reduce((b,x,k)=>Math.abs(x-P.x)<Math.abs(CH[b]-P.x)?k:b,0);if(i<0)return;lit[i]=1;Snd.play('note'+i,.95);
    if(i===SEQ[got]){got++;if(got===SEQ.length){setFlag('door');doorB.off=true;cut(async()=>{await wait(.5);Snd.play('good',1);Snd.play('grind',1,.6);Cam.shake=1;let t=0;await until(()=>{t+=G.dt;door=Math.min(1,t/2);return t>2})})}}else{got=0;Snd.play('bad',.7);think('Не он тавр. Боз бишунав.');wait(1).then(melody)}};
  let drip=0;
  const tr=triggers([{x:230,fn:()=>{if(!lamp)meetKeeper()}},{x:880,fn:()=>{if(!door)cut(async()=>{await say(me,'Булӯрҳо суруд мехонанд… Агар ҳамон тартиб ламс кунам, шояд дар кушода шавад.');await melody()})}},
    {x:1420,fn:()=>{if(!flag('coop'))cut(async()=>{await say(me,'Панҷара… ва дар замин санги фишор. Вазни ман дар ин ҷо монад, кӣ мегузарад?')})}},
    {x:2080,fn:()=>{if(clear<3){if(flag('fox'))foxHelps();else cut(async()=>{await say(me,'Роҳ бо санг баста шудааст.')})}}}]);
  z.update=()=>{ambient([['cave',.85],['grove',0],['marsh',0]]);tr();lit=lit.map(l=>Math.max(0,l-G.dt*1.8));drip-=G.dt;if(drip<0){drip=rnd(1.5,4);Snd.play('step_water0',.2,rnd(1.4,2),rnd(-1,1))}
    if(!door&&P.x>890&&P.x<1130&&free()&&!playing){hintAt('tap',CH[SEQ[got]],150,got?'':'Булӯрҳоро бо тартиби суруд ламс кун');hint.x=1002;if(!z.re)z.re=G.t+14;if(G.t>z.re){z.re=G.t+14;melody()}}
    if(!flag('coop')){const g=catOn||lever?1:0;gate=clamp(gate+(g?1:-1)*G.dt*1.6,0,1);gateB.off=gate>.85||(P.x>1600&&P.x<1646);if(catOn&&free()&&P.x>1540&&P.x<1600)hintAt('right',1650,170,'Гузар, то мушак нигоҳ медорад');if(!catOn&&!Cat.busy&&free()&&P.x>1400&&P.x<1600)hintAt('tap',Cat.x,Cat.y-26,'Мушакро ламс кун')}else gate=1;
    if(free()&&P.x>1800&&P.x<1868&&!P.crouch)hintAt('down',1870,150,'Ба поён каш — хам шав');if(P.crouch&&((P.x>2064&&P.face>0)||(P.x<1836&&P.face<0&&P.x>1780)))P.crouch=false;
    if(free()&&P.y>200&&((P.x>664&&P.x<700)))hintAt('up',720,150,'Ба боло каш');
    const f=z.fox;if(f){f.x+=G.dt*(f.go?120:f.x<2126?90:0);if(f.x>2460)z.fox=null}
    for(const c of flag('coop')?[440,880,1260,1730,2230]:[440,880,1260])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c);
    exitAt(2370)};
  z.over=()=>{if(z.fox)spr('fox','walk',G.t*12|0,z.fox.x,229)};
  let dark;
  z.screen=()=>{if(!dark){dark=document.createElement('canvas')}if(dark.width!==W*SC){dark.width=W*SC;dark.height=540}const c=dark.getContext('2d');c.globalCompositeOperation='source-over';c.clearRect(0,0,dark.width,540);c.fillStyle='rgba(5,3,14,.86)';c.fillRect(0,0,dark.width,540);c.globalCompositeOperation='destination-out';
    const hole=(x,y,r,a=1)=>{const g=c.createRadialGradient(sx(x),sy(y),0,sx(x),sy(y),r*SC*Cam.z);g.addColorStop(0,`rgba(0,0,0,${a})`);g.addColorStop(.55,`rgba(0,0,0,${a*.75})`);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,0,dark.width,540)};
    hole(P.x+P.face*20,P.y-40,(lamp==='all'?150:lamp==='me'?112:96)+Math.sin(G.t*9)*3);hole(Cat.x,Cat.y-16,44,.7);if(lamp==='all')for(const x of LAMPS)hole(x,120,96+Math.sin(G.t*7+x)*4,.9);CH.forEach((x,i)=>hole(x,206,36+lit[i]*50,.55+lit[i]*.45));if(handY>-190)hole(356,handY+150,110);
    cx.drawImage(dark,0,0);if(lamp==='all')for(const x of LAMPS){glow(x,120,34,'255,190,100',.55);disc(x,120+Math.sin(G.t*9+x),3.2,'#fff0b0')}
    handY=lerp(handY,z.keeper===1?-6:-220,G.dt*1.6);if(handY>-210){limb('skin_l',[640,handY-330],[560,handY-60],[444,handY+21],58,66,{edge:'#1c1828',light:'rgba(190,180,230,.18)'});img('lhand',372,handY+176,{k:.95,ay:1});glow(334,handY+142,66,'255,210,120',.5)}
    if(lamp)glow(P.x+P.face*18,P.y-36,24,'255,200,110',.35);drawHint();drawDialog(0)};
  z.onCat=()=>{if(!flag('coop')&&!catOn&&P.x>1360&&P.x<1600&&free()){cut(async()=>{await catGo(1502,true);catOn=true;Cat.busy=true;Cat.pose='sit';Snd.play('creak',.9);Snd.play('grind',.6);await say(me,'Офарин, ҳамон ҷо биист!')});return true}if(catOn){think('Мушак панҷараро нигоҳ дошта истодааст.');return true}if(!door&&P.x>890&&P.x<1130){melody();return true}return false};
}},
/* ============ 10. under the lake ============ */
lake:{init(z){
  let air=1,freedT=!!flag('turtle'),sharp=!!flag('sharp'),boulder=flag('boulder')?1:0,cuts=0,rock=0;
  const T={x:1030,y:368},B={x:940,y:336};
  const KNOT=[[950,372],[1000,330],[1075,336],[1105,392]];const cutK=[false,false,false,false];
  const VENT=[[520,418],[1250,408]];
  add({draw(){for(const [x,y] of VENT){disc(x,y+8,12,'#2c4850');if(Math.random()<G.dt*14)parts.push({x:x+rnd(-6,6),y,vx:rnd(-4,4),vy:rnd(-60,-34),life:rnd(1.4,2.6),c:'#d8f8ff',r:rnd(2,3.4),o:1});glow(x,y-26,46,'150,240,255',.22)}
    if(!sharp){const y=gy2(604);img('rock2',604,y+4,{k:.6,rot:-.5});if(Math.sin(G.t*4)>.7)sparkle(604,y-12,1,'#fff')}}});
  const gy2=x=>{const f=surfaces(x)[0];return f?f.y:430};
  const st=add({g:'tap',x:604,r:52,ry:90,gy:420,off:sharp,run(){sharp=true;st.off=true;setFlag('sharp');Snd.play('bell',.6);think('Санги тез! Ба кор меояд.')},update(){if(!sharp&&Math.hypot(P.x-604,P.y-gy2(604)+20)<80&&!P.lock)hintAt('tap',604,gy2(604)-34,'Санги тезро гир')}});
  async function dive(){P.lock++;await say(me,'Роҳ аз зери кӯл мегузарад.');if(flag('leaf'))await say(me,'Барги тар бо ман аст. Нафасам дарозтар мерасад.');await catSay('Мяв!?');await say(me,'Натарс, ту ҳам шиновари хуб ҳастӣ.');jumpAbs()}
  function jumpAbs(){let t=0;z.noPhysics=true;Snd.play('jump',.7);P.pose='jump';until(()=>{t+=G.dt;P.x=lerp(140,212,t/.7);P.y=lerp(70,128,t/.7)-Math.sin(clamp(t/.7,0,1)*3.14)*34;return t>.7}).then(()=>{P.pose=null;z.noPhysics=false;G.swim=true;P.lock=Math.max(0,P.lock-1);Snd.play('splash',1);splashFx(P.x,86,34);Cat.x=186;Cat.y=124;Cam.sy=undefined})}
  async function findT(){P.lock++;Snd.play('turtle',1);Cam.focus={x:1010,y:340};await wait(1.6);await say({x:1100,y:300},'Уҳ-ҳ… Сад сол боз ин тӯр ва ин харсанг маро нигоҳ медоранд.','turtle');await say(me,'Сабр кун. Ман ёрӣ медиҳам.');Cam.focus=null;P.lock--}
  async function pullRock(){P.lock++;await say(me,'Ресмони холаҷон! Ба харсанг мебандам.');Snd.play('rope',1);z.rope=1;await wait(.5);Snd.play('grind',1,.8);let t=0;await until(()=>{t+=G.dt;boulder=ease(t/2.4);P.x=lerp(900,820,t/2.4);P.y=lerp(318,300,t/2.4);P.face=-1;return t>2.4});z.rope=0;setFlag('boulder');Snd.play('thud',1,.6);Cam.shake=.7;P.lock--;think('Харсанг ғелид!')}
  async function release(){freedT=true;setFlag('turtle');P.lock++;Snd.play('turtle',1,1.1);Snd.play('good',1);Cam.zt=.78;Cam.focus={x:1040,y:330};sparkle(1030,350,60,'#c0fff0');await wait(1.4);await say({x:1110,y:290},'Озод шудам! Некии ту дар оби чуқур ҳам гум нашуд.','turtle');await say({x:1110,y:290},'Инро сад сол нигоҳ доштам: чархи сангии сарчашма.','turtle');setFlag('wheel');Snd.play('bell',1);await say({x:1110,y:290},'Бар пушти ман нишин. Туро мебарорам.','turtle');await ride()}
  async function ride(){z.ride=1;z.noPhysics=true;G.swim=false;P.pose='sit';Cam.zt=.8;const x0=T.x,y0=T.y;let t=0;Snd.play('turtle',.8);await until(()=>{t+=G.dt;const u=ease(t/7);T.x=lerp(x0,1420,u);T.y=lerp(y0,142,u)+Math.sin(t*1.6)*6;P.x=T.x-30;P.y=T.y-38;Cat.x=T.x+30;Cat.y=T.y-48;Cat.busy=true;Cam.focus={x:T.x,y:T.y-30};air=1;if(Math.random()<G.dt*16)parts.push({x:T.x-130,y:T.y+rnd(-20,30),vx:-20,vy:rnd(-20,-6),life:2,c:'#d8f8ff',r:rnd(1,3),o:1});return t>7});
    t=0;P.pose='jump';Snd.play('splash',1);const hx=P.x,hy=P.y;await until(()=>{t+=G.dt;P.x=lerp(hx,1572,t/.8);P.y=lerp(hy,70,t/.8)-Math.sin(clamp(t/.8,0,1)*3.14)*40;return t>.8});P.pose=null;z.noPhysics=false;P.y=70;P.face=1;Cat.x=1548;Cat.y=70;catFree();Cam.zt=1;Cam.focus=null;z.ride=2;checkpoint(1575);Snd.play('turtle',.6,.9);await say(me,'Хайр, пири дарё!');P.lock=Math.max(0,P.lock-1)}
  z.input=e=>{if(dlg||P.lock||!G.swim||freedT)return false;const p=e.p;
    if(boulder<1&&!flag('rope')&&e.k==='rub'&&Math.hypot(P.x-B.x,P.y-B.y)<120){rock++;z.jig=1;Snd.play('grind',.35,1.2);if(rock>=14){setFlag('boulder');Snd.play('thud',1,.6);Cam.shake=.8;let t=0;until(()=>{t+=G.dt;boulder=ease(t/1.2);return t>1.2});boulder=.01;think('Харсанг ғелид!')}return true}
    if(e.k==='tap'){if(boulder<=0&&flag('rope')&&Math.hypot(P.x-B.x,P.y-B.y)<120){pullRock();return true}
      if(boulder>=1){const i=KNOT.findIndex((k,i)=>!cutK[i]&&(p.key?Math.hypot(P.x-k[0],P.y-k[1])<130:Math.hypot(p.x-sx(k[0])/SC,p.y-sy(k[1])/SC)<28&&Math.hypot(P.x-k[0],P.y-k[1])<150));if(i>=0){if(!sharp){think('Гиреҳ сахт аст. Санги тез лозим.');return true}cutK[i]=true;cuts++;Snd.play('rope',.9,1.4);sparkle(KNOT[i][0],KNOT[i][1],14,'#fff');if(cuts>=4)release();return true}}}
    return false};
  z.mid=()=>{};
  z.over=()=>{z.jig=Math.max(0,(z.jig||0)-G.dt*3);const ride=z.ride;if(ride!==2||T.x>0){if(ride!==2)spr('turtle','swim',freedT?G.t*6|0:G.t*1.2|0,T.x,T.y+(freedT?0:Math.sin(G.t)*2),false,{k:.8})}
    if(z.ride===1){spr('hero','sit',G.t*3|0,P.x,P.y,false);spr('cat','sit',G.t*4|0,Cat.x,Cat.y,true)}
    if(!freedT){cx.globalAlpha=.9;for(let i=0;i<7;i++){const x=905+i*36;if(cutK[Math.min(3,i>>1)]&&cuts>1&&i%2)continue;line(x,300+Math.abs(i-3)*8,x+(i-3)*14,428,1.6,'#c8b88c')}for(let j=0;j<4;j++)if(cuts<4)line(916,322+j*28,1130-(cuts*8),316+j*30+Math.sin(j)*6,1.4,'#c8b88c');cx.globalAlpha=1;
      if(boulder>=1)KNOT.forEach((k,i)=>{if(!cutK[i]){disc(k[0],k[1],5,'#f0dc9c');glow(k[0],k[1],18+Math.sin(G.t*6+i)*4,'255,240,170',.5)}})}
    const bx=lerp(B.x,800,boulder)+Math.sin(G.t*40)*(z.jig||0)*2,by=lerp(B.y,424,boulder);img('rock0',bx,by+30,{k:2.1,rot:boulder*2.2*(boulder<1?1:0)});if(z.rope)line(P.x,P.y-30,bx,by,2,'#e0c080')};
  z.screen=()=>{cx.fillStyle='rgba(10,70,110,.13)';cx.fillRect(0,0,W*SC,540);if(G.swim){if(air<.55){const a=(1-air/.55);const g=cx.createRadialGradient(W,270,60+160*(1-a),W,270,W*1.05);g.addColorStop(0,'rgba(0,8,24,0)');g.addColorStop(1,`rgba(0,8,24,${a*.95})`);cx.fillStyle=g;cx.fillRect(0,0,W*SC,540)}
      const n=Math.ceil(air*6);if(air<.92)for(let i=0;i<n;i++){cx.strokeStyle='#d8f8ff';cx.lineWidth=2.5;cx.beginPath();cx.arc(sx(P.x-20+i*9),sy(P.y-62)+Math.sin(G.t*4+i)*3,7,0,7);cx.stroke()}}drawHint();drawDialog(0)};
  const tr=triggers([{x:112,fn:()=>{if(!freedT&&P.x<200)dive()}}]);
  z.update=()=>{const under=G.swim||z.ride===1;ambient([['deep',under?.9:.25],['water',under?0:.45],['cave',0]]);if(Snd.muffle)Snd.muffle.frequency.value=under?1700:20000;tr();
    if(G.swim){if(!dlg&&!P.lock)air-=G.dt/(flag('leaf')?75:48);const surf=P.y<=100,vent=VENT.some(([x,y])=>Math.abs(P.x-x)<46&&P.y<y+20&&P.y>y-110);if(surf||vent){if(air<.7)Snd.play('splash2',.35,1.4);air=Math.min(1,air+G.dt*.9)}
      if(air<=0){air=1;fade.t=1;fade.speed=3;P.lock++;wait(.6).then(()=>{P.y=100;P.vy=0;fade.t=0;P.lock--;think('Нафас тамом шуд! Аз ҳубобҳо ё аз рӯи об нафас гир.')})}
      if(!z.tip){z.tip=1;wait(.5).then(()=>think('Ангуштро ба ҳар сӯ каш — шино кун.'))}
      if(!P.lock){if(P.x<400&&!z.moved){hintPad('move','Ба ҳар тараф каш — шино кун');if(P.x>330)z.moved=1}
        if(!freedT&&P.x>760&&!z.found){z.found=1;findT()}
        if(!freedT&&z.found){if(boulder<=0&&Math.hypot(P.x-B.x,P.y-B.y)<120){if(flag('rope'))hintAt('tap',B.x,B.y-30,'Ресмонро банд');else hintAt('rub',B.x,B.y-40,'Чапу рост каш — харсангро ҷунбон')}
          else if(boulder>=1){const i=cutK.indexOf(false);if(i>=0){if(!sharp)hintAt('tap',604,gy2(604)-30,'Санги тез он тараф аст');else hintAt('tap',KNOT[i][0],KNOT[i][1],'Гиреҳро бур')}}}
        if(air<.35&&!z.warnA){z.warnA=1;think('Ҳаво кам монд! Ба ҳубобҳо наздик шав.')}if(air>.8)z.warnA=0}}
    exitAt(1685)};
  if(freedT){z.ride=2;P.x=Math.max(P.x,1560);P.y=70}else if(flag('boulder'))boulder=1;
  z.onRespawn=()=>{};
},start(z){const y=P.x>1500||P.x<165?70:P.y;P.y=y;if(!flag('turtle')){P.x=70;P.y=70}else{P.y=70;Cat.y=70;Cat.x=P.x-24}}},
/* ============ 11. the high spring ============ */
spring:{init(z){
  let flow=flag('flow')?1:0,turn=0,wheelIn=!!flag('wheelIn'),grow=flag('tree')?3:0,dug=flag('dug')?1:0,water=0;
  const SP=852,WX=1006,TX=1160;
  const moved=i=>!!flag('rk'+i);
  const rocks=[[806,-1],[852,-1],[898,-1]].map(([x0],i)=>{const o=add({g:'hold',grab:true,side:1,gap:40,x:moved(i)?[672,708,744][i]:x0,min:[668,704,740][i],max:x0,r:48,when:()=>!moved(i)&&(i===0||moved(i-1)),draw(){img('rock'+i,o.x,207,{k:1.15})},
      moved(){if(o.x<=x0-92){grab=null;Snd.loop('drag',0,'fx',.05);setFlag('rk'+i);Snd.play('thud',.8);dust(o.x,204,20);if(i===2)cut(async()=>{await say(me,'Ана! Чашмаи хурд аз зери сангҳо намоён шуд.');await say(me,'Вале ҷои чархаш холӣ аст.')})}},
      update(){if(!moved(i)&&(i===0||moved(i-1))&&Math.abs(P.x-o.x-30)<60&&free()){if(grab)hintPad('left','Сангро ба тарафи чап каш');else hintAt('hold',o.x,184,'Нигоҳ дор ва ба чап каш')}}});return o});
  const clear=()=>moved(0)&&moved(1)&&moved(2);
  add({draw(){disc(SP,206,13,'#3c3440');disc(SP,205,9,clear()?'#4cc0e0':'#2c2430');if(clear())for(let i=0;i<4;i++){const u=(G.t*1.6+i*.25)%1;disc(SP+Math.sin(i*3)*5,204-u*(flow?30:6),2*(1-u),'#d8f8ff')}
    box(WX-22,196,44,10,'#6c6070');line(WX,204,WX,176,6,'#7c6c70');if(wheelIn){img('stonewheel',WX,176,{ay:.5,rot:turn})}else{disc(WX,176,6,'#3c3440')}}});
  add({g:'tap',x:WX-34,r:56,when:()=>clear()&&!wheelIn,run(){cut(async()=>{P.face=1;P.pose='up';await wait(.6);wheelIn=true;setFlag('wheelIn');Snd.play('grind',.9);Snd.play('thud',.7);P.pose=null;await say(me,'Чархи пири дарё маҳз ба ҳамин ҷо будааст!')})},update(){if(clear()&&!wheelIn&&near(WX-34,66)&&free())hintAt('tap',WX,150,'Чархи сангиро гузор')}});
  z.onCircle=(d)=>{if(!wheelIn||flow||P.lock||Math.abs(P.x-WX+30)>70)return;turn+=d;z.sum=(z.sum||0)+Math.abs(d);z.ck=(z.ck||0)+Math.abs(d);P.pose=()=>['push',Math.floor(z.sum*2)];z.pz=.4;if(z.ck>1.3){z.ck=0;Snd.play('grind',.6,.8+z.sum*.02);dust(WX,196,4)}if(z.sum>17){flow=.01;P.pose=null;open()}};
  async function open(){await cut(async()=>{setFlag('flow');Snd.play('rumble',1);Cam.shake=1.4;await wait(1);Snd.play('splash',1);Snd.play('good',1);Cam.zt=.82;await until(()=>flow>=1);await say(me,'Об! Об омад!');await catSay('Мяв-мяв!');await say(me,'Ин танҳо як чашмаи хурд аст. Аммо ба ҳар кӣ гузарад, ташнагиаш мешиканад.');Cam.zt=1;await say(me,'Бобо мегуфт: дар лаби об ниҳол шинон.')})}
  add({draw(){if(dug){disc(TX,206,11,'#5c4030')}if(grow>0)spr('sapling','g',Math.min(2,Math.floor(grow-1+.01)),TX,206,false,{k:.9+Math.min(grow,3)*.17})}});
  let digN=0;
  z.onRub=()=>{if(!flow||dug||P.lock||!near(TX-24,56))return;digN++;P.pose=()=>['kneel',digN];z.pz=.5;Snd.play('rub',.6,.7);dust(TX,204,6,'#8c6c4c');if(digN>=10){dug=1;setFlag('dug');P.pose=null;Snd.play('good',.7);think('Чуқурча тайёр. Акнун об деҳ.')}};
  add({g:'hold',x:TX-26,r:56,noJoy:true,when:()=>dug&&grow<3,start(){water=1;P.face=1;P.pose='kneel';grow=Math.max(grow,1)},end(){water=0;if(P.pose==='kneel')P.pose=null},update(){if(dug&&grow<3&&near(TX-26,60)&&!P.lock&&!dlg&&!water)hintAt('hold',TX,180,'Нигоҳ дор — ниҳолро об деҳ')}});
  async function bloom(){await cut(async()=>{water=0;if(Z.holding)Z.holding=null;P.pose=null;setFlag('tree');Snd.play('good',1);sparkle(TX,150,50,'#d8ffb0');await wait(1);
    z.trav=[{r:'idle',x:430,tx:962},{r:'child',x:395,tx:930}];Cam.focus={x:960,y:0};Cam.zt=.9;Snd.play('step_grass1',.6);await until(()=>z.trav.every(t=>t.x>=t.tx));await wait(.6);Snd.play('splash2',.8);await wait(1.4);Snd.play('splash2',.6,1.2);sparkle(950,170,24,'#ffe8a0');await wait(1.6);
    await say(me,'Онҳо номи маро намедонанд…');await say(me,'Лозим ҳам нест. Об равон асту дарахт мерӯяд — некӣ боқӣ мемонад.');Cam.focus=null;Cam.zt=1})}
  const COL={y:150,wake:0};
  z.mid=()=>{const k=1.5,a=clamp((P.x-1300)/300,0,1);if(a>0){img('colossus',2020,196+Math.sin(G.t*.9)*3,{k,a});if(COL.wake){eye(2020-150*k+140*k,196-150*k+57*k,10,{lid:'#4c4668',iris:'#e84830'});eye(2020-150*k+184*k,196-150*k+56*k,9,{lid:'#4c4668',iris:'#e84830'})}}};
  async function finale(){await cut(async()=>{await walkHero(1700);P.face=1;Snd.play('hum',.9,.6);Cam.zt=.62;Cam.focus={x:1830,y:0};await wait(3);Snd.play('rumble',1,.7);Snd.play('snore',1,.6);Cam.shake=1;await wait(2);await say(me,'Он… кӯҳ нест. Ӯ дар болои худи сарчашмаи калон хуфтааст!');COL.wake=1;Snd.play('roar',1,.6);Cam.shake=2;await wait(2.2);await catSay('Фшш!');await say(me,'Натарс. То ҳоло ҳар кӣ дидем, бо некӣ роҳ кушод. Рафтем.');setFlag('part2');await wait(.6);Snd.play('rumble',1,.8);Cam.shake=1.6;await wait(1.2);nextZone();await wait(30)})}
  const flowers=Array.from({length:70},(_,i)=>[660+(i*97)%660,(i*53)%22,['#ffd860','#ff8cb0','#c0a0ff','#fff0e0'][i%4]]);
  z.over=()=>{if(flow>0){const x1=Math.max(SP-lerp(0,SP-90,flow),90),x2=SP+lerp(0,1318-SP,flow);box(SP-6,204,x2-SP+6,5,'rgba(70,190,230,.9)');for(let x=SP;x<x2;x+=13)box(x+(G.t*34%13),205,5,1.4,'#e8fcff');
      for(const [a,b,y0,y1] of [[500,640,228,204]]){const u=clamp((flow-.35)*1.8,0,1);if(u>0){line(SP,206,640,206,4,'rgba(70,190,230,.85)');line(640,206,lerp(640,500,u),lerp(206,230,u),4,'rgba(70,190,230,.85)');if(u>=1)line(500,230,120,230,4,'rgba(70,190,230,.8)')}}
      if(flow>.9)for(const [x,y,c] of flowers)if((flow>=1))disc(x,203-(y%7),1.8,c)}
    if(water){for(let i=0;i<2;i++)parts.push({x:P.x+22,y:P.y-26,vx:rnd(8,26),vy:rnd(-20,0),g:160,life:.4,c:'#a8e8ff',r:1.6})}
    if(z.trav)for(const t of z.trav){const mv=t.x<t.tx;spr('man',t.r,mv?G.t*10|0:G.t*4|0,t.x,204+(t.x<640?lerp(24,0,(t.x-500)/140):0)-(mv?Math.abs(Math.sin(G.t*9+t.tx))*2:0),false)}
    birdFriend()};
  z.screen=()=>{if(z.end){const a=clamp((G.t-z.end)/1.5,0,1);cx.fillStyle=`rgba(10,8,20,${a*.88})`;cx.fillRect(0,0,W*SC,540);cx.globalAlpha=a;cx.textAlign='center';cx.textBaseline='middle';cx.fillStyle='#ffe4a8';cx.font=FONT(46);cx.fillText('Сафар давом дорад…',W,236);cx.fillStyle='#d8ccd8';cx.font=FONT(21);cx.fillText('Ҷӯйи бобо',W,306);cx.textAlign='left';cx.textBaseline='top';cx.globalAlpha=1}};
  const tr=triggers([{x:170,fn:()=>{if(!clear())cut(async()=>{await say(me,'Ин ҷо замин намнок аст… Сарчашма наздик!')})}},{x:640,fn:()=>{if(!clear())cut(async()=>{Snd.play('v_water',.8);await say(me,'Зери ин сангҳо садои об меояд.')})}}]);
  const sh=[{every:10,n:'chirp',v:.2}];
  z.update=()=>{ambient([['pass',.8],['water',flow?clamp(1-Math.abs(P.x-900)/800,.15,.8):clear()?.12:0],['deep',0]]);if(Snd.muffle)Snd.muffle.frequency.value=20000;oneShots(sh);tr();
    if(flow>0&&flow<1)flow=Math.min(1,flow+G.dt*.45);if(z.pz){z.pz-=G.dt;if(z.pz<=0){z.pz=0;if(typeof P.pose==='function')P.pose=null}}
    if(water&&grow<3){grow+=G.dt*.55;if(Math.floor(grow*2)!==Math.floor((grow-G.dt*.55)*2))Snd.play('splash2',.4,1.5);if(grow>=3){grow=3;bloom()}}
    if(wheelIn&&!flow&&free()&&Math.abs(P.x-WX+30)<70)hintAt('circle',WX,150,'Ангуштро давр занон гардон');
    if(flow>=1&&!dug&&free()&&near(TX-24,56))hintAt('rub',TX,170,'Чапу рост каш — замин кан');
    if(z.trav)for(const t of z.trav)t.x=Math.min(t.tx,t.x+G.dt*(t.r==='child'?118:124));
    if(P.x>1330&&!flag('tree')){P.x=1330;if(!z.s){z.s=1;think(flow?'Аввал ниҳол шинонам.':'Аввал чашмаро кушоям.')}}else if(P.x<1300)z.s=0;
    if(P.x>1610&&!z.fin&&free()){z.fin=1;finale()}
    for(const c of [420,980,1260])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c)};
}}
};
/* a fish portrait for the cooking card */
function spr_ui(name,tint,x,y){const m=DATA.sprites[name],im=IMG[name];const c=spr_ui.c||(spr_ui.c=document.createElement('canvas'));c.width=m.w;c.height=m.h;const g=c.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(im,0,0,m.w,m.h,0,0,m.w,m.h);g.globalCompositeOperation='source-atop';g.globalAlpha=.72;g.fillStyle=tint;g.fillRect(0,0,m.w,m.h);cx.drawImage(c,x-m.w*2,y-m.h*2,m.w*4,m.h*4);cx.strokeStyle='#c8945c';cx.lineWidth=6;cx.beginPath();cx.moveTo(x-110,y+4);cx.lineTo(x+110,y+4);cx.globalCompositeOperation='destination-over';cx.stroke();cx.globalCompositeOperation='source-over'}
