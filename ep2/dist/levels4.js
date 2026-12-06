'use strict';
/* Episode two, the road: rain, mill, grove, ravine, cliff */
/* the hoopoe that follows once the riddle is answered */
function hoopoeFriend(){if(flag('hoopoe')!==1)return;const x=P.x+P.face*30+Math.sin(G.t*1.1)*22,y=P.y-120+Math.sin(G.t*2.7)*9;spr('hoopoe','fly',G.t*12|0,x,y,Math.cos(G.t*1.1)*P.face<0);if(Math.random()<G.dt*.05)Snd.play('hoopoe',.2,rnd(.95,1.1))}
/* darkness with a hole of light around the hero (a lamp, fireflies, a candle) */
let DARK=null;
function drawDark(r,a=.93,tint='6,8,18'){if(!DARK){DARK=document.createElement('canvas')}if(DARK.width!==W*SC){DARK.width=W*SC;DARK.height=540}const q=DARK.getContext('2d');q.globalCompositeOperation='source-over';q.clearRect(0,0,DARK.width,540);q.fillStyle=`rgba(${tint},${a})`;q.fillRect(0,0,DARK.width,540);q.globalCompositeOperation='destination-out';
  const lights=Z.lights?Z.lights():[];lights.unshift({x:P.x,y:P.y-40,r});for(const l of lights){const X=sx(l.x),Y=sy(l.y),R=l.r*Cam.z*SC*(1+.03*Math.sin(G.t*9+l.x));const g=q.createRadialGradient(X,Y,R*.1,X,Y,R);g.addColorStop(0,'rgba(0,0,0,1)');g.addColorStop(.6,'rgba(0,0,0,.65)');g.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=g;q.beginPath();q.arc(X,Y,R,0,7);q.fill()}
  cx.drawImage(DARK,0,0)}
const oil=()=>N('oil')-N('oilUsed');
function useOil(n=1){setFlag('oilUsed',N('oilUsed')+n)}

/* ============ 4. the rainy road: the hoopoe ============ */
LEVELS.rainroad={init(z){
  weatherNow({rain:.5,wind:.55,fog:.25,storm:.25});Wx.kind='leaf';z.tint='rgba(36,46,70,.14)';
  const BX=1930;let freed=!!flag('hoopoeFree'),rub=0,said=0,riddled=!!flag('hoopoe');
  z.blocks.push({x0:1296,x1:1330,type:'low'});
  z.mid=()=>{ /* the fallen branch and the thorn bush where the bird is caught */
    const y=gy(1312);img('log',1312,y-26,{k:1.1,rot:-.06,ay:.5});for(let k=0;k<6;k++)line(1296+k*7,y-30,1292+k*8+(k%2)*6,y-44-k%3*4,1.6,'#4c6a34');
    if(!freed||dlg){for(let k=0;k<26;k++){const a=k*2.4,r=8+k%5*3;line(BX+Math.cos(a)*r,gy(BX)-12+Math.sin(a)*r*.7,BX+Math.cos(a)*(r+10),gy(BX)-14+Math.sin(a)*(r+10)*.6,2.2,k%3?'#5c4a38':'#8c6a48')}}
    if(!freed)critter('hoopoe','trap',4,BX,gy(BX)-3,false)};
  z.over=()=>{hoopoeFriend()};
  const tr=triggers([{x:400,fn:()=>cut(async()=>{await say(me,'Борон ҳамчунон меборад. Гӯё осмон ҳам аз ғами ман нахоҳад бозист.');await catSay('Мяв-мяв!');await say(me,'Донӣ, мушак, ту аз об бадат меояд. Бубахш.')})},
    {x:1220,fn:()=>cut(async()=>{await say(me,'Шохи калон роҳро баст. Аз зери он хазида мегузарам.')})},
    {x:1700,fn:()=>cut(async()=>{Snd.play('hoopoe',.7);await wait(1);await say(me,'Ин чӣ садо? Паррандае аст… дар байни хорҳо мондааст.');Cam.focus={x:BX-60,y:0};await wait(1.2);Cam.focus=null})}]);
  const free_=add({g:'tap',x:BX,r:70,when:()=>!freed,run(){if(near(BX,70))cut(async()=>{await say(me,'Ором шав, парранда. Ман хорҳоро оҳиста мебардорам.')})},update(){if(!freed&&near(BX,90)&&free()&&rub<8)hintAt('rub',BX-20,150,'Ангуштро оҳиста чапу рост соб — хорҳоро бардор')}});
  z.onRub=()=>{if(!freed&&near(BX,100)&&free()){rub+=1;Snd.play('rub',.4,.8+rub*.05);if(Math.random()<.4)Snd.play('hoopoe',.25,.9);if(rub>=9){freed=true;setFlag('hoopoeFree');cut(async()=>{Snd.play('chirp2',.8);sparkle(BX,gy(BX)-26,24);await wait(1.2);await meetHoopoe()})}}};
  async function meetHoopoe(){const H=()=>speak(P.x+40,gy(P.x)-120);z.hf=1;
    await say(H(),'Ташаккур, мусофири ғамгин! Ман Ҳудҳудам, хабарбари роҳҳо.','v_hoopoe');
    await say(me,'Ман Ёвар. Ба оби ҷовидонӣ меравам. Бобоям мурд, ман намехоҳам касе дигар бимирад.');
    await say(H(),'Роҳи ҷовид дур аст. Ҳар касе, ки аз ман роҳ пурсад, аввал чистонамро мегӯяд.','v_hoopoe');
    const i=await ask(H(),'Ман ҳар рӯз кам мешавам, аммо ҳеҷ кас намебинад. Ман чӣ ҳастам?',['Об','Умр','Соя'],'v_hoopoe');
    if(i===1){setFlag('hoopoe',1);setFlag('wise',N('wise')+1);Snd.play('good',.6);await say(H(),'Дуруст! Умр. Он ба ту ҳам, ба бобоят ҳам омонат буд. Ман бо ту меравам.','v_hoopoe')}
    else{setFlag('hoopoe',2);Snd.play('bad',.4);await say(H(),'Не. Он умр аст. Ҳар нафас як қадам аз он мебарад. Ман бо ту намеравам, лекин роҳро пурсида меравӣ.','v_hoopoe')}
    await say(H(),'Пеш аз ту осиёбе ҳаст. Пири осиёбон ҳанӯз ҳам гап мезанад.','v_hoopoe');riddled=true}
  z.update=()=>{weatherSound([['rainwood',.35]]);tr();exitAt(3120);
    if(P.x>400&&P.x<640&&Math.random()<.003)Snd.play('thunder',.5);
    if(free()&&P.x>1230&&P.x<1290&&!P.crouch)hintAt('down',1262,170,'Ба поён каш — аз зери шох бигзар');
    if(P.x>1980&&!riddled&&freed&&free()){}};
  z.onCat=()=>{if(free()){catSay('Мяв!');return true}return false};
  if(freed)Wx.kind='leaf';
  z.safe=1100;
}};

/* ============ 5. the mill: a wheel stopped by the flood ============ */
LEVELS.mill={init(z){
  weatherNow({rain:.38,wind:.3,fog:.12,storm:.1});Wx.kind='leaf';z.tint='rgba(40,50,70,.08)';z.flow=70;
  const MX=1760,WX=1640;let freed=!!flag('millFixed'),clear=0,crank=0,turned=!!flag('millFixed'),spin=0,miller=false,met=!!flag('millMet');
  const logs=[0,1].map(i=>({x:1500+i*34,y:236,r:-.1+i*.5,gone:freed}));
  /* the wheel is stuck: two logs are caught on it. Hold and pull each one out. */
  logs.forEach((L,i)=>{const o=add({g:'hold',grab:true,x:L.x,min:L.x-300,max:L.x+10,gap:46,r:70,off:L.gone,
      moved(){L.x=o.x},drop(){if(o.x<1300&&!L.gone){L.gone=true;o.off=true;clear++;Snd.play('splash',.6);if(clear>=2)turnIt()}},
      draw(){if(!L.gone)img('log',o.x,gy(o.x)+8-(o.x>1360?0:0),{k:1,rot:L.r,ay:.5})},
      update(){if(!L.gone&&near(o.x,95)&&free()&&!freed)hintAt('hold',o.x,200,'Ангуштро нигоҳ дор ва ба чап каш — бревнаро бардор')}});o.x=L.x});
  async function turnIt(){await cut(async()=>{await say(me,'Чарх озод шуд! Аммо ҷунбидан намехоҳад…');turned=true})}
  z.onCircle=(d)=>{if(turned&&!freed&&near(WX,140)&&free()){crank+=Math.abs(d);spin+=Math.abs(d)*2;if(Math.floor(crank*3)!==Math.floor((crank-Math.abs(d))*3))Snd.play('wheelcreak',.4,1+crank*.02);if(crank>12){freed=true;setFlag('millFixed');cut(async()=>{Snd.play('mill',.8);Snd.play('good',.5);await wait(1.4);await meet()})}}};
  async function meet(){miller=true;const M=()=>speak(MX-90,120);
    await say(M(),'Худоро шукр! Чарх боз давр зад! Се рӯз боз, ман ин лой ва бревнаҳоро нокарда будам.','v_miller');
    await say(me,'Бобоҷон, шумо танҳо ҳастед?');
    await say(M(),'Хонумам бо ин осиёб умр ба сар бурд. Рафт… ду сол пеш. Ман чарх давр мезанам, то ки хомӯшӣ нашунавам.','v_miller');
    await say(M(),'Ту ба куҷо?','v_miller');await say(me,'Ман оби ҷовидонӣ меҷӯям. Бобоям…');
    await say(M(),'Мефаҳмам. Пеш аз он чистонамро ҷавоб деҳ, ҷавон.','v_miller');
    const i=await ask(M(),'Чӣ чиз ҳар қадар диҳӣ, зиёд мешавад?',['Тилло','Дониш','Об'],'v_miller');
    if(i===1){setFlag('miller',1);setFlag('wise',N('wise')+1);Snd.play('good',.6);await say(M(),'Ҳа, дониш ва некӣ. Кӣ дод, нопадид нашуд. Ин нонро бигир.','v_miller')}
    else{setFlag('miller',2);Snd.play('bad',.4);await say(M(),'Не, ҷавон. Ин дониш аст: кӣ ба дигарон дод, зиёд шуд. Ҳамаш як, нонро бигир.','v_miller')}
    const j=await ask(M(),'Ду нон дорам. Ҳардуро мегирӣ?',['Ҳардуро мегирам, роҳ дур аст.','Якеро мегирам, дигаре барои ту.'],'v_miller');
    if(j===0){setFlag('bread',N('bread')+2);await say(M(),'Хайр, бигир. Нони тоза хуб аст.','v_miller')}
    else{setFlag('bread',N('bread')+1);setFlag('shared',1);await say(M(),'Туро ба куҷо мебарад? Дили ту нону намак аст. Ва тавба: роҳ дур аст, лекин бе пурсиш гузаштан кори нест.','v_miller')}
    setFlag('mill',1);setFlag('millMet',1);await say(M(),'Дар регзор чоҳе ҳаст. Агар гум шудӣ, аз паси рӯшноии бомдод рав.','v_miller')}
  z.mid=()=>{
    img('mill',MX+90,gy(MX)+6,{k:1.3,ay:1});
    /* the wheel with water: it turns when freed */
    const rot=freed?G.t*1.4:spin;const wX=WX,wY=gy(WX)-64;img('wheel2',wX,wY+48,{k:1.6,rot:rot,ay:.5});
    if(freed&&Math.random()<.4)parts.push({x:wX+rnd(-20,20),y:wY+90,vx:rnd(-20,20),vy:rnd(-40,10),g:300,life:.7,c:'#d8f4ff',r:1.6});
    if(freed){for(let k=0;k<3;k++)parts.push({x:wX+rnd(-30,30),y:wY+8,vx:rnd(-10,10),vy:rnd(0,30),g:200,life:.5,c:'rgba(220,240,255,.8)',r:1.4})}};
  z.over=()=>{logs.forEach((L,i)=>{});if(miller||freed)critter('miller','idle',5,MX-70,gy(MX-70),true);hoopoeFriend();
    if(!freed&&turned&&near(WX,160)&&free())hintAt('circle',WX,160,'Ангушт гирд давр деҳ — чархро ҷунбон')};
  const tr=triggers([{x:200,fn:()=>cut(async()=>{await say(me,'Овози об баланд шуд. Дарё сел ояд, гӯё…')})},{x:1100,fn:()=>cut(async()=>{await say(me,'Осиёбе! Аммо чархаш намегардад, чизе дар байнаш мондааст.');if(flag('hoopoe')===1)await say(speak(P.x+30,P.y-130),'Бревнаҳоро бардор — чарх озод мешавад!','v_hoopoe')})}]);
  z.update=()=>{weatherSound([['torrent',.55+(freed?.1:0)],['mill',freed?.5:0]]);tr();if(freed&&!dlg)exitAt(2460);else if(P.x>2000&&!freed)think('Аввал осиёбро ҷунбон.')};
  z.onCat=()=>{if(free()){catSay('Мяв!');return true}return false};
}};

/* ============ 6. the night grove: owl, mole, hedgehog, the cub ============ */
LEVELS.grove={init(z){
  weatherNow({rain:.32,wind:.18,fog:.45,storm:.0});Wx.kind='leaf';z.tint='rgba(10,20,36,.28)';
  const CX=1880;let cubFree=!!flag('cub'),owlDone=!!flag('owlDone'),mole=!!flag('moleMet'),rock={x:CX+60},fireflies=[];
  for(let i=0;i<26;i++)fireflies.push({x:rnd(0,3000),y:rnd(80,220),p:rnd(0,6),s:rnd(.4,1.1)});
  z.lights=()=>fireflies.filter(f=>Math.abs(f.x-P.x)<260).map(f=>({x:f.x+Math.sin(G.t*f.s+f.p)*20,y:f.y,r:26}));
  const hogs=[{x:700,d:1,t:0},{x:2300,d:-1,t:0}];
  z.mid=()=>{for(const f of fireflies){const x=f.x+Math.sin(G.t*f.s+f.p)*20,y=f.y+Math.cos(G.t*f.s*.8+f.p)*9;glow(x,y,10,'216,255,112',.5);disc(x,y,1.2,'#e8ff90')}
    for(const h of hogs){h.x+=h.d*14*G.dt*(h.curl?0:1);if(h.x>2900||h.x<400)h.d*=-1;h.curl=Math.abs(P.x-h.x)<64;spr('hedgehog',h.curl?'curl':'walk',G.t*8|0,h.x,gy(h.x),h.d<0)}
    /* the owl on its bough */
    critter('owl','sit',5,1260,gy(1260)-92,true);img('boughs',1230,gy(1260)-92,{k:2.4,ay:.5,a:.0});
    /* the mole at its hill */
    img('mound',1500,gy(1500)+2,{k:.5,ay:.8});if(!mole||near(1500,200))critter('mole','idle',5,1500,gy(1500)-8,true);
    /* the rock on the little fox cub */
    if(!cubFree){img('rock1',rock.x,gy(rock.x)+4,{k:1.7,ay:.9});critter('fox','sit',4,CX,gy(CX)+1,false,{k:.55})}
    if(cubFree){critter('fox','sit',4,CX-30,gy(CX),false,{k:.55});critter('fox','sit',4,CX+60,gy(CX),true)}};
  z.over=()=>{hoopoeFriend();
    if(!N('oilOff')&&oil()<=0&&!flag('kit')===false){}
    const r=flag('kit')===1&&oil()>0?130+oil()*18:96;drawDark(r,.86,'4,10,22')};
  /* the cub: pull the rock off with a long hold */
  const rk=add({g:'hold',grab:true,x:rock.x,min:CX+60,max:CX+260,gap:48,r:80,off:cubFree,
    moved(){rock.x=rk.x},drop(){if(rk.x>CX+170&&!cubFree){cubFree=true;rk.off=true;setFlag('cub',1);cut(async()=>{Snd.play('yip',.9);await wait(.8);await say(speak(CX,150),'Ки-ки!','v_fox');await say(speak(CX+60,150),'Ташаккур, мусофир. Бача ҳамаи шаб нолид.','v_fox');await say(me,'Роҳат боз бошад.');setFlag('foxHelp',1)})}},
    draw(){},update(){if(!cubFree&&near(rock.x,100)&&free())hintAt('hold',rock.x,190,'Нигоҳ дор ва ба рост каш — санги бачаро бардор')}});
  const tr=triggers([{x:260,fn:()=>cut(async()=>{await say(me,'Шаби торик. Чашмонам чизеро намебинанд.');if(flag('kit')===1&&oil()>0){Snd.play('ignite',.7);await say(me,'Чароғро даргирондам.')}else if(flag('kit')!==1){await say(me,'Чароғ надорам. Аз сӯи оташпарчаҳо меравам.')}})},
    {x:1000,fn:()=>cut(async()=>{await say(me,'Хорпуштаки хурд… Гӯё аз ман наметарсад.')})}]);
  /* the owl's question */
  const owl=add({g:'tap',x:1260,r:90,when:()=>!owlDone,run(){cut(async()=>{const O=()=>speak(1260,gy(1260)-170);await say(O(),'Ҳу-ҳу! Мусофир, ту ба чӣ меравӣ?','v_owl');await say(me,'Ман ҷовидро меҷӯям.');
      await say(O(),'Ман ҳикмати шабро медонам. Ҷавоб деҳ: Ҳама онро дӯст медоранд, аммо ҳама аз он мегурезанд. Ӯ ҳамаро гирифта меравад. Ман кистам?','v_owl');
      const i=await ask(O(),'…',['Хоб','Марг','Беморӣ'],'v_owl');
      if(i===1){setFlag('owl',1);setFlag('wise',N('wise')+1);setFlag('knowsDeath',1);Snd.play('good',.6);await say(O(),'Ту медонӣ, ва бо вуҷуди ин меравӣ. Ин ҷасорат аст ё хавф. Вақт нишон медиҳад.','v_owl')}
      else if(i===0){setFlag('owl',2);Snd.play('bad',.4);await say(O(),'Хоб ҳам як навъ марги хурд аст. Аммо ҷавоби ман дигар аст… ту худат хоҳӣ донист.','v_owl')}
      else{setFlag('owl',3);Snd.play('bad',.4);await say(O(),'Беморӣ ранҷ аст, на он. Ҷавобро худат ёфта мефаҳмӣ.','v_owl')}
      setFlag('owlDone',1);owlDone=true;owl.off=true;await say(O(),'Аз паси ман бирав: пеш аз субҳ ба охири бешазор мерасӣ.','v_owl')})},
    update(){if(!owlDone&&near(1260,100)&&free())hintAt('tap',1260,gy(1260)-120,'Бум дар шох. Ламс кун')}});
  /* the mole asks for light: a trade the player makes with the lamp */
  const mo=add({g:'tap',x:1500,r:80,when:()=>!mole,run(){cut(async()=>{const M=()=>speak(1500,gy(1500)-60);await say(M(),'Чу-чу! Ту чароғ дорӣ? Чашмонам аз торикӣ ҳам мебинанд, аммо рӯшноӣ зебост.','v_owl');
      if(flag('kit')===1&&oil()>0){const i=await ask(M(),'Ба ман каме равған бидеҳ, то чароғи хонаамро даргиронам?',['Мидиҳам.','Не, ба ман ҳам лозим аст.'],'v_owl');
        if(i===0){useOil(1);setFlag('lampShared',1);Snd.play('good',.5);await say(M(),'Ташаккур! Ман ин равғанро дар ёдам нигоҳ медорам.','v_owl');await say(me,'Ёрӣ додан ба дигарон нурро зиёд мекунад, на кам.')}
        else{setFlag('lampShared',0);await say(M(),'Хуб… Ту ҳам роҳи дароз дорӣ.','v_owl')}}
      else await say(M(),'Туро чароғ нест… Хайр, роҳат бехатар.','v_owl');
      setFlag('moleMet',1);mole=true;mo.off=true})},
    update(){if(!mole&&near(1500,100)&&free())hintAt('tap',1500,gy(1500)-50,'Кӯрмуш. Ламс кун')}});
  z.update=()=>{weatherSound([['rainwood',.55]]);tr();ambient([]);oneShots([{every:8,n:'owl',v:.3},{every:7,n:'frog',v:.2},{every:12,n:'sniff',v:.2}]);exitAt(2940)};
  z.onCat=()=>{if(free()){catSay('Мяв.');return true}return false};
}};

/* ============ 7. the ravine: the old tortoise and the broken bridge ============ */
LEVELS.ravine={init(z){
  weatherNow({rain:.62,wind:.5,fog:.3,storm:.45});Wx.kind='leaf';z.tint='rgba(26,36,60,.14)';z.flow=110;
  const TX=520;let talked=!!flag('tortoise'),riding=false,rx=TX,crossed=false,rope=flag('kit')===2;
  z.sim=true;
  /* the tortoise as a floating platform in the river */
  const shell={x0:0,x1:0,y:236,m:'rock',solid:false,off:true};z.solids.push(shell);
  z.mid=()=>{ /* the bridge: only the stumps and a few boards are left */
    for(const x of [596,624,1244,1270]){img('plank',x,gy(x)+4,{k:.3,rot:x<900?.8:-.8,ay:.5})}
    for(let k=0;k<3;k++)img('plank',640+k*34,248+k*10,{k:.5,rot:.3,ay:.5,a:.7});
    if(!riding)critter('tortoise',talked?'talk':'walk',talked?3:2,rx,gy(rx)+(rx>640&&rx<1240?10:0),false,{k:1.1});
    if(riding)critter('tortoise','walk',4,rx,252,false,{k:1.1});
    /* frogs on the lily stones, a heron in the reeds */
    for(const [x,r] of [[720,1],[900,0],[1100,1]])critter('frog',((G.t*.3+x)%3<.6)?'croak':'hop',6,x,238,r);
    critter('heron','idle',5,1330,gy(1330)+2,true)};
  z.over=()=>{hoopoeFriend();if(riding){}};
  const talk=add({g:'tap',x:TX,r:100,when:()=>!talked,run(){cut(async()=>{const T=()=>speak(rx,gy(rx)-90);Snd.play('turtle2',.7);await wait(1.4);
      await say(T(),'Мусофир… Ман се садсола. Дӯстонам ҳама рафтанд.','v_tortoise');
      await say(me,'Бобоҷон, шумо чӣ тавр зинда мондед?');
      await say(T(),'Бо сабр. Аммо як чиз пурсам: агар ба ту ҳазор сол умр диҳанд ва ҳама наздикони ту дар назарат мемиранд, ин армуғон аст ё озмоиш?','v_tortoise');
      const i=await ask(T(),'…',['Армуғон','Азоб','Намедонам'],'v_tortoise');setFlag('tortoise',i+1);talked=true;
      if(i===0)await say(T(),'Ҷавони хушбин. Лекин ман дидам: ҳар рӯз вақте дӯсте мерафт, як пораи дилам ӯро пайравӣ мекард.','v_tortoise');
      if(i===1)await say(T(),'Пас ту ҳам бидонӣ. Бисёриҳо ҷовидро меҷӯянд. Кам касе аз он хушнуд шуд.','v_tortoise');
      if(i===2)await say(T(),'Ҳамин ҷавоби ростин. Ҳикмат аз донистани нодониста оғоз меёбад.','v_tortoise');
      await say(T(),'Ту ба он тарафи дарё меравӣ? Ба пушти ман биншин.','v_tortoise')})},
    update(){if(!talked&&near(TX,120)&&free())hintAt('tap',TX,140,'Сангпушт. Ламс кун')}});
  const ride=add({g:'tap',x:TX,r:110,when:()=>talked&&!riding&&!crossed,run(){cut(async()=>{P.pose=null;await say(me,'Ба шумо биншинам?');riding=true;Snd.play('splash2',.6);await wait(.6);P.hidden=false;z.ride=true;
      const x0=rx;await until(()=>{rx+=40*G.dt;P.x=rx;P.y=190;P.face=1;if(Math.random()<.2)splashFx(rx+20,246,3);return rx>=1260});
      riding=false;P.y=gy(1270);P.x=1280;z.ride=false;crossed=true;setFlag('crossed',1);await say(speak(rx,170),'Ба роҳат раво. Ёд дор: ҳар чизе, ки аз мо мегузарад, нишонаи мо мемонад.','v_tortoise')})},
    update(){if(talked&&!riding&&!crossed&&near(TX,120)&&free())hintAt('tap',TX,170,'Ламс кун — ба пушти сангпушт биншин')}});
  /* with a rope there is another way: swing across from the post */
  const swing=add({g:'up',x:630,r:70,when:()=>rope&&!crossed&&!riding,run(){cut(async()=>{Snd.play('rope',.8);P.pose=()=>['jump',2];const x0=P.x,y0=P.y,t0=G.t;await until(()=>{const u=Math.min(1,(G.t-t0)/1.8);P.x=lerp(x0,1250,u);P.y=lerp(y0,gy(1250),u)-Math.sin(u*Math.PI)*70;return u>=1});P.pose=null;crossed=true;setFlag('crossed',1);await say(me,'Ресмон кор кард!')})},
    update(){if(rope&&!crossed&&near(630,90)&&free())hintAt('up',630,150,'Ба боло каш — бо ресмон ба он тараф ҷаҳ')}});
  const tr=triggers([{x:100,fn:()=>cut(async()=>{await say(me,'Дарё аз борон баланд шудааст. Пул шикастааст.');if(!rope)await say(me,'Он сангпушти калон… ӯро бедор кунам?')})},{x:1500,fn:()=>cut(async()=>{await say(me,'Ёзда сола, чӣ дидаам… Одам ҳамеша интизор аст, ки дар он тарафи дарё хушбахтӣ бошад.')})}]);
  z.update=()=>{weatherSound([['torrent',.8]]);tr();exitAt(2540);if(free()&&P.x<540&&!talked)hintAt('tap',TX,140,'Сангпуштро бедор кун')};
  z.onCat=()=>{if(free()){catSay('Мяв!');return true}return false};
  if(flag('crossed'))crossed=true;
}};

/* ============ 8. the cliff: the weeping cloud ============ */
LEVELS.cliff={init(z){
  weatherNow({rain:.8,wind:.7,fog:.3,storm:.75});Wx.kind='leaf';z.tint='rgba(20,28,50,.18)';z.flow=140;z.vcam=true;
  let gi=0,echo=!!flag('echoed'),said=false;
  const GX=2080;
  z.behind=()=>{ /* the cloud's face rises behind the ridge as you climb */
    const a=clamp((P.x-1100)/900,0,.85);if(a>0)img('raingiant',Cam.x+W*.55,150+Math.sin(G.t*.5)*4,{k:1.9,a:a,ay:.55})};
  z.mid=()=>{ /* wet rock streams: ropes of water running down the wall */
    for(let i=0;i<9;i++){const x=300+i*260;line(x,20,x+3,gy(x)||228,1.5,'rgba(210,234,248,.45)')}};
  z.over=()=>{hoopoeFriend();if(gi>0){const a=clamp((P.x-1700)/380,0,1);for(const sd of [-1,1]){const X=Cam.x+W*.55+sd*42,Y=82;for(let k=0;k<6;k++)parts.push({x:X+rnd(-4,4),y:Y+k*3,vx:0,vy:rnd(40,140),g:500,life:.8,c:'#d8ecff',r:1.6})}}};
  const tr=triggers([{x:100,fn:()=>cut(async()=>{await say(me,'Деворҳои ин кӯҳ ба вазиши об шуда. Бо эҳтиёт бояд баромад.');if(flag('hoopoe')===1)await say(speak(P.x+30,P.y-130),'Аз чап рав — санг хушктар аст!','v_hoopoe')})},
    {x:1200,fn:()=>cut(async()=>{await say(me,'Аз ин ҷо оввоз мебарояд. Метавонам садо диҳам.');echo=false;Z.canEcho=true})},
    {x:1960,fn:()=>cut(async()=>{gi=1;Snd.play('rumble',.8);Cam.shake=.8;await wait(1.4);await giant()})}]);
  /* echo: a call into the ravine returns unlike itself */
  z.onTap=(p)=>{if(Z.canEcho&&!flag('echoed')&&P.x>1180&&P.x<1500&&free()&&!dlg){setFlag('echoed',1);cut(async()=>{await say(me,'Ҳей! Касе ҳаст?!');Snd.play('hum2',.5,.7);await wait(1.8);await say(speak(P.x+200,60),'…ҳаст… ҳаст… ҳаст…','v_echo');await say(me,'Кӣ?');await say(speak(P.x+200,60),'…дар… дили… ту…','v_echo');await say(me,'Ман ҳеҷ чиз намефаҳмам.');})}};
  async function giant(){const G_=()=>speak(Cam.x+W*.55,60);
    await say(G_(),'Кист, ки зери борони ман меравад?','v_rain');
    await say(me,'Ман Ёварам. Ман ба оби ҷовидонӣ меравам.');
    await say(G_(),'Ман Абри Гирёнам. Ман гиря мекунам, чунки замин ташна аст. Ту чаро гиря мекунӣ?','v_rain');
    const i=await ask(G_(),'…',['Ман гиря намекунам.','Бобоям мурд.','Намедонам.'],'v_rain');setFlag('admit',i+1);
    if(i===1){weather({rain:.55,wind:.45,storm:.4});await say(G_(),'Гиряи ту мисли борони ман аст: ҳар қатра ба чизе мерасад. Ғам беҳуда нест, агар аз он чизе сабз шавад.','v_rain')}
    else if(i===0){weather({rain:.9,wind:.8,storm:.9});Snd.play('thunder3',.8);await say(G_(),'Ту дурӯғ мегӯӣ. Борон дар ту аст, на дар ман.','v_rain')}
    else{await say(G_(),'Пас аз он ки фаҳмидӣ, бигӯ.','v_rain')}
    await say(G_(),'Пеш аз ту ҳам касоне бо ҳамин мақсад рафтанд. Ба регзор бирав. Он тарафи он шаҳри харобот аст.','v_rain');
    await say(me,'Харобот?');await say(G_(),'Шаҳре, ки подшоҳаш аз марг гурехт. Ҳамаро худат хоҳӣ дид.','v_rain')}
  z.update=()=>{weatherSound([['rainH',0],['torrent',.35]]);tr();exitAt(2340);
    for(const [a,b] of [[460,520],[1080,1120],[1680,1720]])if(free()&&P.x>a-20&&P.x<b)hintAt('up',P.x+40,120,'Ба боло каш — баро')};
  z.onCat=()=>{if(free()){catSay('Мяв!');return true}return false};
}};
