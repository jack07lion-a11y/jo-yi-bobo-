'use strict';
/* Episode two, the far lands: dunes, ruins, alchemy, valley, tree, oasis */
const kid=()=>flag('child')===1;

/* ============ 9. the dunes: sand, a lost child, the cloud that follows ============ */
LEVELS.dunes={init(z){
  weatherNow({rain:0,wind:.75,fog:.05,storm:0});Wx.kind='sand';z.tint='rgba(120,80,30,.1)';z.sim=false;
  const CX=1900,SX=2480;let met=!!flag('childMet'),given=!!flag('child'),storm=false,stormDone=!!flag('stormDone'),crouchT=0,bloom=0,mother=false;
  const scorp={x:1150,d:1,hit:false};
  z.mid=()=>{
    critter('camel',P.x>560?'walk':'idle',4,560,gy(560),false);
    for(const [x,f] of [[820,1],[1500,0],[2200,1]])critter('lizard','run',((G.t*.4+x)%4<.5)?10:0,x,gy(x)+1,f);
    scorp.x+=scorp.d*18*G.dt;if(scorp.x>1280||scorp.x<1020)scorp.d*=-1;critter('scorpion','walk',6,scorp.x,gy(scorp.x)+1,scorp.d<0);
    if(!met||!given){critter('man','boy',4,CX,gy(CX),false,{k:.8})}
    if(mother){critter('mother','sad',5,3060,gy(3060),true)}
    if(given&&bloom>0){for(let k=0;k<30;k++){const x=2900+k*17;const h=bloom*(6+k%5*3);line(x,gy(x),x+Math.sin(G.t+k)*2,gy(x)-h,1.8,k%4?'#78a840':'#e8c868')}}};
  z.over=()=>{hoopoeFriend();
    if(storm){const a=clamp(Math.sin((P.x-2300)/500*Math.PI),0,1);cx.fillStyle=`rgba(190,150,90,${.55*a})`;cx.fillRect(0,0,W*SC,540)}};
  const child=add({g:'tap',x:CX,r:90,when:()=>!given,run(){cut(async()=>{const C=()=>speak(CX,gy(CX)-80);
      if(!met){met=true;setFlag('childMet',1);await say(C(),'Ту кистӣ? Ман ба хонаам роҳ намеёбам… борони зардро шамол бурд.','v_gardener');await say(me,'Борони зард?');await say(C(),'Рег. Ман ташнаю гуруснаам.','v_gardener')}
      const b=N('bread');
      if(b>0){const i=await ask(C(),'…',['Нони худамро ба ӯ медиҳам.','Нон ба худам лозим аст.'],'v_gardener');
        if(i===0){setFlag('bread',b-1);setFlag('child',1);given=true;child.off=true;Snd.play('good',.6);await say(C(),'Ташаккур! Модарам гуфта буд: кӣ нон диҳад, ӯро роҳ ёбад.','v_gardener');await say(me,'Биё, бо ҳам меравем.')}
        else{setFlag('child',2);await say(me,'Бубахш… роҳ дур аст.');await say(C(),'Хайр… ман интизор мешавам.','v_gardener')}}
      else{await say(me,'Нону обам нест… Ман ёрӣ намедонам.');await say(C(),'Ман ҳам интизор мешавам…','v_gardener');setFlag('child',2)}})},
    update(){if(!given&&near(CX,100)&&free())hintAt('tap',CX,gy(CX)-90,'Кӯдак. Ламс кун')}});
  const tr=triggers([{x:200,fn:()=>cut(async()=>{await say(me,'Рег то ба уфуқ. Борон дигар нест, аммо дар ман ҳанӯз меборад.');if(flag('kit')===3)await say(me,'Нони бобо бо ман аст. Хушкӣ кам мешавад.')})},
    {x:600,fn:()=>cut(async()=>{await catSay('Мяв…');await say(me,'Шутур, ту танҳо чӣ мекунӣ? Соҳибат куҷост?')})},
    {x:1000,fn:()=>cut(async()=>{await say(me,'Каждум! Аз канораш гузарам. Оҳиста.')})},
    {x:2300,fn:()=>{storm=true;weather({wind:1.3});Z.speed=.55;think('Тӯфон! Ба поён каш ва интизор шав.')}}]);
  z.update=()=>{weatherSound([['desert',.6]]);tr();
    if(Math.abs(P.x-scorp.x)<20&&!scorp.hit&&P.y>=gy(P.x)-2&&!P.lock){scorp.hit=true;Snd.play('thud',.4);P.vy=-160;setTimeout(()=>{scorp.hit=false},1500)}
    if(storm&&!stormDone){if(P.crouch){crouchT+=G.dt;Z.speed=.18}else{Z.speed=.55}
      if(free()&&P.x>2300&&P.x<2800)hintAt('down',P.x+40,130,'Ба поён каш — аз тӯфон пинҳон шав');
      if(P.x>2800){stormDone=true;storm=false;setFlag('stormDone',1);Z.speed=0;cut(async()=>{weather({wind:.5});await wait(1);Snd.play('thunder2',.5);weather({rain:.25});Wx.kind='leaf';z.tint='rgba(36,52,76,.1)';await say(speak(P.x+40,40),'Абри Гирён аз паи ту омад… ва ин ҷо борон боред.','v_rain');bloom=1;Snd.play('growth',.7);await say(me,'Гиряам сабзаро ҷон дод.');
        if(kid()){mother=true;await say(speak(3060,gy(3060)-100),'Фарзандам! Ту чӣ тавр ёфт шудӣ?','v_mother');await say(speak(P.x,P.y-100),'Бо нон ва меҳрубонӣ.','v_gardener');await say(speak(3060,gy(3060)-100),'Ба ту ҳамеша қарздорам, мусофир. Агар ёрӣ хоҳӣ, ҳамаҷо ҷамъ мешавем.','v_mother');setFlag('motherHelp',1)}
        else await say(me,'Ва он кӯдак… ман кӯдакро ёфта натавонистам. Шояд ӯ худ роҳ ёфт.')})}}
    if(bloom>0&&bloom<1.6)bloom+=G.dt*.15;exitAt(3340);
    oneShots([{every:12,n:'camel',v:.25},{every:9,n:'sniff',v:.15}])};
  z.onCat=()=>{if(free()){catSay('Мяв!');return true}return false};
  if(stormDone){weather({rain:.25,wind:.5});Wx.kind='leaf';bloom=1.4;if(kid())mother=true}
}};

/* ============ 10. the ruins: a city whose king ran from death ============ */
LEVELS.ruins={init(z){
  weatherNow({rain:.12,wind:.15,fog:.4,storm:0});Wx.kind='none';z.tint='rgba(20,16,36,.25)';z.sim=false;
  const read=new Set(),GATE=2060;let owlDone=!!flag('gowl'),gate=owlDone,lit=0;
  const murals=[[760,0,'Дар лавҳа: подшоҳ дар болои тахт, зери пояш мардум саф кашидаанд. Дар паси ӯ — соя.'],[1560,1,'Дар лавҳа: подшоҳ ба кӯҳҳо мегурезад ва соя паси ӯ меравад.'],[2380,2,'Дар лавҳа: шаҳр холӣ. Танҳо тахт, ва рӯи он санги хокистарӣ.']];
  z.lights=()=>[{x:1280,y:170,r:44*(lit/2)},{x:2260,y:150,r:40*(lit/2)}];
  z.mid=()=>{
    for(const [x,k] of murals){img('mural'+k,x,gy(x)-96,{k:1,ay:.5})}
    for(const [x,k] of [[420,0],[1060,1],[1950,2],[2800,3]])img('statue'+k,x,gy(x)+2,{k:1.1,ay:1});
    img('sundial',1280,gy(1280)+2,{k:1,ay:1});
    img('gowl'+(owlDone?1:0),GATE-150,gy(GATE)-4,{k:1.1,ay:1});
    if(!gate){line(GATE,gy(GATE)-120,GATE,gy(GATE),22,'#40384c');line(GATE+4,gy(GATE)-120,GATE+4,gy(GATE),6,'#2c2634')}};
  z.over=()=>{hoopoeFriend();const k=flag('kit')===1&&oil()>0;const r=k?110+oil()*16:(lit>=1?80:62);drawDark(r,.9,'6,4,16')};
  murals.forEach(([x,k,t])=>add({g:'tap',x,r:80,when:()=>!read.has(k),run(){cut(async()=>{read.add(k);await say(me,t);if(read.size===3){await say(me,'Подшоҳ аз марг гурехт ва ҳамаашро гум кард. Гурехтан кӯмак накард.');setFlag('knowsDeath',1)}})},
    update(){if(!read.has(k)&&near(x,100)&&free())hintAt('tap',x,gy(x)-100,'Нақш. Ламс кун')}}));
  /* the sundial: turn it to the right hour to light the old lanterns */
  const sd=add({g:'tap',x:1280,r:70,when:()=>lit<2,run(){cut(async()=>{lit++;Snd.play('chime',.6,.9+lit*.1);sparkle(1280,gy(1280)-40,18);await say(me,lit<2?'Соатро чарх додам. Чароғе дар девор даргирифт.':'Чароғи дувум низ даргирифт. Роҳ рӯшан шуд.')})},
    update(){if(lit<2&&near(1280,90)&&free())hintAt('tap',1280,gy(1280)-70,'Соати офтобӣ. Ламс кун')}});
  const owl=add({g:'tap',x:GATE-150,r:90,when:()=>!owlDone,run(){cut(async()=>{const O=()=>speak(GATE-150,gy(GATE)-130);Snd.play('owl',.5,.6);await wait(1);
      await say(O(),'Ман нигаҳбони дарвозаам. Ҳазор сол интизор будам.','v_owl');
      await say(O(),'Ҷавоб деҳ: Ман ҳамеша меравам, ҳеҷ гоҳ барнагардам. Ҳама чиз ба ман тобеъ аст. Подшоҳ ҳам, фақир ҳам. Ман кистам?','v_owl');
      const i=await ask(O(),'…',['Вақт','Ҷавонӣ','Дарё'],'v_owl');
      if(i===0){setFlag('gowl',1);setFlag('wise',N('wise')+1);Snd.play('good',.6);await say(O(),'Дуруст. Вақт ҳама чизро мегирад. Подшоҳ бо вақт ҷанг кард ва мағлуб шуд.','v_owl')}
      else{setFlag('gowl',2);Snd.play('bad',.4);await say(O(),'Не. Вақт буд. Аммо ту ба ҳар ҳол бигзар: ҷавоб бояд пас аз гузаштан ёфта шавад.','v_owl')}
      owlDone=true;gate=true;owl.off=true;Snd.play('rumble',.7);Cam.shake=.4;await wait(1)})},
    update(){if(!owlDone&&near(GATE-150,110)&&free())hintAt('tap',GATE-150,gy(GATE)-120,'Бум-нигаҳбон. Ламс кун')}});
  const tr=triggers([{x:100,fn:()=>cut(async()=>{await say(me,'Шаҳри харобот… Ҳар санг ҳикоят дорад.');if(flag('kit')===1&&oil()>0)await say(me,'Чароғам ба ман хидмат мекунад.');else await say(me,'Торик аст. Бе чароғ роҳи тангест.')})},
    {x:2400,fn:()=>cut(async()=>{await say(me,'Подшоҳ чизеро ёфтан хост, ки ҳеҷ кас наёфт. Мисли ман…');await say(me,'Балки ман ҳам ҳамон роҳро меравам.')})}]);
  z.update=()=>{weatherSound([['ruinamb',.6]]);tr();
    if(!gate&&P.x>GATE-14){P.x=GATE-14;if(free())think('Дарвоза баста аст. Бум суол дорад.')}
    exitAt(2940)};
  z.onCat=()=>{if(free()){catSay('Мяв.');return true}return false};
  if(flag('kit')===1&&oil()>0&&!flag('ruinOil')){setFlag('ruinOil',1);useOil(1)}
}};

/* ============ 11. the alchemist's cave: a parrot that remembers ============ */
LEVELS.alchemy={init(z){
  weatherNow({rain:0,wind:0,fog:.1,storm:0});Wx.kind='none';z.tint='rgba(40,24,12,.18)';z.sim=false;
  let met=!!flag('parrotMet'),notes=!!flag('notes'),has=flag('parrot')===1;
  z.lights=()=>[{x:1400,y:150,r:60},{x:520,y:150,r:40}];
  z.mid=()=>{img('alchtable',1400,gy(1400)+2,{k:1.2,ay:1});
    for(let k=0;k<4;k++){const x=1360+k*22;glow(x,gy(x)-80-Math.sin(G.t*2+k)*2,18,'255,170,70',.18)}
    if(!has)critter('parrot',(met&&Math.sin(G.t*2)>.5)?'talk':'idle',5,1180,gy(1180)-52,true)};
  z.over=()=>{hoopoeFriend();if(has)critter('parrot','idle',5,P.x-26*P.face,P.y-86+Math.sin(G.t*3)*2,P.face>0);drawDark(130+(flag('kit')===1?oil()*10:0),.78,'20,10,6')};
  add({g:'tap',x:1180,r:80,when:()=>!met,run(){cut(async()=>{met=true;setFlag('parrotMet',1);const R=()=>speak(1180,gy(1180)-120);Snd.play('squawk',.6);await wait(.6);
      await say(R(),'Яна як соат! Як соат дигар! Кимиё нопадид намешавад!','v_parrot');
      await say(me,'Ин суханонро соҳибат гуфта буд?');
      await say(R(),'Яна як соат… Тухми ҷовид дар ҳамин лаҳза аст… ҳамин… ҳамин…','v_parrot');
      await say(me,'Вай то охирин нафас интизор буд. Ва ҳамон суханро такрор мекард.');
      const i=await ask(R(),'…',['Парранда, бо ман биё.','Ту ин ҷо монӣ.'],'v_parrot');
      if(i===0){setFlag('parrot',1);has=true;Snd.play('good',.5);await say(R(),'Роҳ! Роҳ! Борон!','v_parrot');await say(me,'Шояд ту дар роҳ ҳамроҳи хуб бошӣ.')}
      else{setFlag('parrot',2);await say(me,'Бо хайр, парранда.')}})},
    update(){if(!met&&near(1180,100)&&free())hintAt('tap',1180,gy(1180)-110,'Тӯтӣ. Ламс кун')}});
  add({g:'tap',x:1400,r:80,when:()=>!notes,run(){cut(async()=>{notes=true;setFlag('notes',1);await say(me,'Дафтари алхимик. Саҳифаҳо пур аз ҳисобу тарҳ.');
      await say(me,'«Барои ҷовид: оби ҳаёт, намаки хок, ва ҷони касе, ки ҳеҷ гоҳ намемирад.»');
      await say(me,'Касе нест, ки намирад. Ӯ дарёфт: рецепт худ ночиз аст.');
      await say(me,'Дар охир навишта: «Ман ёфтам, ки чӣ намедонам.»');
      setFlag('knowsDeath',1);if(flag('owl')===1||flag('gowl')===1)await say(me,'Ҳама чиз як ҷавоб медиҳад. Аммо дилам намехоҳад бовар кунад.')})},
    update(){if(!notes&&near(1400,100)&&free())hintAt('tap',1400,gy(1400)-90,'Дафтар. Ламс кун')}});
  const tr=triggers([{x:100,fn:()=>cut(async()=>{await say(me,'Ғор бо бӯйи гиёҳ ва хок. Касе ин ҷо умре гузаронда.')})}]);
  z.update=()=>{weatherSound([['ruinamb',.35]]);tr();exitAt(2040)};
  z.onCat=()=>{if(free()){catSay('Мяв.');return true}return false};
}};

/* ============ 12. the frozen valley: a village stopped in a moment of rain ============ */
LEVELS.valley={init(z){
  weatherNow({rain:.5,wind:0,fog:.15,storm:0});Wx.frozen=true;z.gray=.55;z.tint='rgba(120,150,190,.12)';hangRain(180,0,3000,0,230);
  let woke=!!flag('village'),done=!!flag('valleyDone'),WX=1500;
  const folks=[[320,'man','idle'],[760,'woman','sad'],[1180,'mother','idle'],[1900,'gardener','idle'],[2330,'woman','happy'],[2680,'man','boy']];
  if(woke){Wx.frozen=false;z.gray=0}
  z.mid=()=>{
    for(const [x,n,r] of folks){const fr=woke?(G.t*5|0):0;spr(n,r,fr,x,gy(x),x%2>0)}
    img('stick',WX,gy(WX)-8,{k:.9,ay:1,a:woke?0:1});
    if(!woke){glow(WX,gy(WX)-14,30,'255,255,255',.3)}
    else{for(let k=0;k<7;k++)line(WX-24+k*8,gy(WX),WX-24+k*8,gy(WX)-20-k%3*8,2.2,'#84b050')}};
  z.over=()=>{hoopoeFriend()};
  const tr=triggers([{x:120,fn:()=>cut(async()=>{await say(me,'Ин чӣ? Қатраҳои борон дар ҳаво истодаанд…');await say(me,'Касе ҳаракат намекунад. Гӯё вақт ин ҷо ба хоб рафтааст.')})},
    {x:900,fn:()=>cut(async()=>{await say(me,'Ин одамон зиндаанд, аммо сангу шудаанд. Чӣ тавр бедор кунам?');if(flag('hoopoe')===1)await say(speak(P.x+40,P.y-140),'Санги чоҳи хушк… дар назди он тухм бикор!','v_hoopoe')})}]);
  add({g:'tap',x:WX,r:90,when:()=>!woke&&N('seeds')>0,run(){cut(async()=>{const i=await ask(me,'Ман се тухм дорам: аз бобо. Яке аз он ин ҷо мешинонам?',['Ҳа, мешинонам.','Не, нигоҳ медорам.'],'v_yovar');
      if(i===0){setFlag('seeds',N('seeds')-1);P.pose=()=>['kneel',2];await wait(1.2);P.pose=null;Snd.play('growth',.8);sparkle(WX,gy(WX)-20,24);
        woke=true;setFlag('village',1);Wx.frozen=false;weather({rain:.3,wind:.3});z.gray=0;Snd.play('good',.7);await say(me,'Ва қатраи аввал афтод…');await wait(1)}
      else await say(me,'Не… шояд баъдтар.')})},
    update(){if(!woke&&near(WX,100)&&free())hintAt('tap',WX,gy(WX)-80,'Тухм шинонидан. Ламс кун')}});
  z.update=()=>{if(woke&&!done){done=true;setFlag('valleyDone',1);cut(async()=>{weatherSound([['rainL',.5]]);await say(speak(WX+80,gy(WX)-90),'Вақт гузашт! Мо ҳазор сол интизор будем.','v_gardener');await say(speak(WX+80,gy(WX)-90),'Ту қатраеро шинондӣ, ки то абад ҷорист. Шукр!','v_gardener');await say(me,'Умри ҷовид ин нест. Он дар кори нек аст.')})}
    weatherSound([['frozen',woke?.15:.5],['rainL',woke?.45:0]]);tr();
    if(woke){if(!dlg)exitAt(2940)}else if(P.x>2000){P.x=2000;if(free())think(N('seeds')>0?'Вақт ҳанӯз ҳам ист. Бояд чизе кунам.':'Тухм надорам. Ҳеҷ чиз карда наметавонам.')}};
  z.onCat=()=>{if(free()){catSay('Мяв.');return true}return false};
  if(N('seeds')<=0&&!woke){woke=false}
}};

/* ============ 13. the golden tree: the gardener ============ */
LEVELS.tree={init(z){
  weatherNow({rain:.06,wind:.2,fog:.2,storm:0});Wx.kind='ash';z.tint='rgba(255,196,96,.08)';z.sim=false;
  const TX=1760,GX=1360;let met=!!flag('gardenerMet'),fruit=!!flag('fruitTaken');
  z.mid=()=>{img('treegiant',TX,gy(TX)+4,{k:1.4,ay:1});glow(TX,gy(TX)-220,220,'255,200,90',.22+Math.sin(G.t)*.04);
    if(!fruit)for(let k=0;k<5;k++)img('fruit',TX-60+k*30,gy(TX)-250+k%2*22,{k:.9,ay:.5});
    critter('gardener','idle',5,GX,gy(GX),false)};
  z.over=()=>{hoopoeFriend()};
  const g=add({g:'tap',x:GX,r:90,when:()=>!met,run(){cut(async()=>{met=true;setFlag('gardenerMet',1);const G_=()=>speak(GX,gy(GX)-100);
      await say(G_(),'Салом, ҷавон. Ин дарахтро ман ҳазор сол обёрӣ мекунам.','v_gardener');
      await say(me,'Ин… оби ҷовидонӣ?');
      await say(G_(),'Мева. Касе, ки мехӯрад, намемирад. Лекин…','v_gardener');
      const w=flag('wish');
      if(w===1)await say(G_(),'Бобои ту ба ту гуфта буд: «Нек бош.» Ман шунидам. Ҳар касе, ки охирин суханашро нек гӯяд, роҳи дароз дорад.','v_gardener');
      else if(w===2)await say(G_(),'Бобои ту ба ту дуои дароз гуфта буд, ки нигоҳ дорӣ. Ман шунидам.','v_gardener');
      else await say(G_(),'Бобоят хоҳиши охирини худро ба ту гуфт. Ман аз дарахт шунидам.','v_gardener');
      if(flag('owl')===1||flag('knowsDeath'))await say(G_(),'Ту аллакай медонӣ, ки марг ҳақ аст. Бо вуҷуди ин омадӣ.','v_gardener');
      if(flag('tortoise'))await say(G_(),'Сангпуште, ки ту бо ӯ суҳбат кардӣ, дӯсти ман буд. Ӯ ҳамеша мегуфт: «Умри дароз бесабр нест.»','v_gardener');
      await say(G_(),'Меваро бигир. Лекин дар дасти ту чӣ мешавад — худат бубин.','v_gardener')})},
    update(){if(!met&&near(GX,100)&&free())hintAt('tap',GX,gy(GX)-110,'Боғбон. Ламс кун')}});
  add({g:'tap',x:TX,r:130,when:()=>met&&!fruit,run(){cut(async()=>{fruit=true;setFlag('fruitTaken',1);Snd.play('growth',.5);await wait(.8);sparkle(TX,gy(TX)-210,24,'#ffe090');
      await say(me,'Мева дар дастам… гарм аст.');
      Wx.kind='ash';weather({wind:.5});await wait(1.2);Snd.play('earth',.6);
      await say(me,'Мева хокистар шуд. Дар дастам.');
      await say(speak(GX,gy(GX)-100),'Ҳар чизе, ки ҷовид бошад, ҷовид намеравад. Фақат нек мемонад.','v_gardener');
      await caption('«Ҳар ҷон маргро хоҳад чашид.»',4);
      await say(me,'Бобоям рафт. Ман ҳам хоҳам рафт. Ва ҳамаи мо.');
      await say(me,'Ман ба хона барнамегардам. Дар ҷои оромӣ як кулба мебарорам.');setFlag('knowsDeath',1);
      if(flag('wish')){await say(me,'Бобо мегуфт: «'+(flag('wish')===1?'Нек бош':flag('wish')===2?'Дуо кун':'Ёд гир')+'». Акнун мефаҳмам.')}
      Z.ready=true})},
    update(){if(met&&!fruit&&near(TX,140)&&free())hintAt('tap',TX,gy(TX)-140,'Мева. Ламс кун')}});
  const tr=triggers([{x:120,fn:()=>cut(async()=>{await say(me,'Ин ҷо хокистар мисли барф мерезад. Нарм… зебо…')})}]);
  z.update=()=>{weatherSound([['goldamb',.6]]);tr();exitAt(2340)};
  z.onCat=()=>{if(free()){catSay('Мяв.');return true}return false};
  if(fruit)Z.ready=true;
}};

/* ============ 14. the oasis: the rain stops, a hut is raised ============ */
LEVELS.oasis={init(z){
  weatherNow({rain:.1,wind:.1,fog:.1,storm:0});Wx.kind='petal';z.tint='rgba(255,176,120,.06)';z.sim=true;z.flow=20;
  const HX=1500;let built=N('hut'),carry=[0,1,2].map(i=>({x:2000+i*60,done:i<built})),planted=!!flag('planted'),ended=false,sun=0,arrived=false;
  const planks=carry.map((c,i)=>add({g:'hold',grab:true,x:c.x,min:HX+30,max:c.x+10,gap:44,r:70,off:c.done,
    moved(){c.x=planks[i].x},drop(){if(planks[i].x<HX+110&&!c.done){c.done=true;planks[i].off=true;built++;setFlag('hut',built);Snd.play('thud',.7);if(built>=3)finish()}},
    draw(){if(!c.done)img('plank',planks[i].x,gy(c.x)+2,{k:.7,rot:.1,ay:.5})},
    update(){if(!c.done&&near(planks[i].x,90)&&free()&&built<3)hintAt('hold',planks[i].x,gy(c.x)-30,'Нигоҳ дор ва ба чап каш — тахтаро бар хонаҷо бибар')}}));
  async function finish(){await cut(async()=>{await wait(.6);Snd.play('good',.6);await say(me,'Кулба тайёр шуд.');await catSay('Мур-мур…');});}
  z.mid=()=>{
    img(built>=3?'hut2':'hut1',HX,gy(HX)+2,{k:1.6,ay:1,a:built>0?1:.0});
    if(built===0)for(const x of [HX-40,HX+40])line(x,gy(x),x,gy(x)-40,3,'#7c5c30');
    if(planted){const y=gy(HX+180);for(let k=0;k<4;k++)line(HX+180,y,HX+180+k*2-3,y-14-k*6-sun*8,2,'#84b050');if(sun>1){disc(HX+181,y-44,4,'#e8a838')}}
    if(arrived){if(flag('hoopoe')===1){}if(flag('cub'))critter('fox','sit',4,HX-120,gy(HX-120),false,{k:.6});if(flag('motherHelp'))critter('mother','idle',5,HX+260,gy(HX+260),true);if(flag('tortoise'))critter('tortoise','talk',3,HX+330,gy(HX+330),true,{k:.8});if(flag('parrot')===1){}}};
  z.over=()=>{hoopoeFriend();
    /* the rainbow, once the sun has risen */
    const a=clamp(sun-.4,0,.5);if(a>0){cx.save();cx.globalAlpha=a*.5;const cols=['#e84c4c','#f0a050','#f4e460','#6cc86c','#5ca8e8','#8c6ce0'];for(let k=0;k<6;k++){cx.strokeStyle=cols[k];cx.lineWidth=7*Cam.z*SC;cx.beginPath();cx.arc(sx(HX-100),sy(260),(240-k*8)*Cam.z*SC,Math.PI*1.08,Math.PI*1.92);cx.stroke()}cx.restore()}};
  add({g:'tap',x:HX+180,r:80,when:()=>!planted&&built>=3&&N('seeds')>0,run(){cut(async()=>{const i=await ask(me,'Тухми охирини бобо. Инро дар назди кулба мешинонам?',['Ҳа.','Бигзор.'],'v_yovar');
      if(i===0){setFlag('seeds',N('seeds')-1);planted=true;setFlag('planted',1);Snd.play('growth',.8);sparkle(HX+180,gy(HX+180)-10,20);await say(me,'Бобо мегуфт: «Дарахте шинон, ки баъд аз тарки ту соя диҳад.» Мешинонам.')}
      })},update(){if(!planted&&built>=3&&near(HX+180,90)&&free())hintAt('tap',HX+180,gy(HX+180)-50,'Тухм шинонидан. Ламс кун')}});
  const tr=triggers([{x:200,fn:()=>cut(async()=>{weather({rain:.02,wind:.05});Snd.play('hum',.4);await say(me,'Борон оромтар шуд…');await say(me,'Ин ҷо ором аст. Оби ҷӯй, барги баланд, ва осмони тоза.');if(flag('hoopoe')===1)await say(speak(P.x+30,P.y-140),'Ин ҷо сулҳ аст. Ту ҷои худро ёфтӣ.','v_hoopoe')})},
    {x:1000,fn:()=>cut(async()=>{arrived=true;weather({rain:0,wind:.05});await wait(1.2);await say(me,'Осмон кушод шуд.');await say(me,'Бобо, ман намедонам охир чӣ шавад. Аммо ту ба ман чӣ диҳӣ — намак, нон, тухм ва ёди нек. Ман он ҳамаро бо худ мебарам.');
      if(built<3)think('Бо тахтаҳо хонаҷое бино кун. Тахтаҳо рост аст.')})}]);
  z.update=()=>{weatherSound([['dawnamb',.7]]);tr();ambient([]);if(Wx.rain<.05&&sun<2)sun+=G.dt*.1;
    if(!ended&&built>=3&&(planted||N('seeds')<=0)&&near(HX,200)&&free()){ended=true;endCard()}};
  async function endCard(){await cut(async()=>{await wait(1.5);const w=N('wise');weather({rain:0,wind:.1});await say(me,'Ман ин ҷо мемонам. Бо мушакам.');await catSay('Мур.');
      const d=deeds();await blackText(['Ҳар ҷон маргро хоҳад чашид.','Аммо нек — ҳатто баъд аз рафтан — боқӣ мемонад.',w>=3?'Ту ҳикмати роҳро фаҳмидӣ.':'Роҳ ту ро ҳикмат омӯхт.'].concat(d.slice(0,4)),3);
      await blackText(['Эпизоди дуюм ба охир расид.','Эпизоди сеюм — ба зудӣ.'],3.6);setFlag('done',1);G.toMenu()})}
  z.onCat=()=>{if(free()){catSay('Мур-мур.');return true}return false};
}};
