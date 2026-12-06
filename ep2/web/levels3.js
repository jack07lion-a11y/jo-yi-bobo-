'use strict';
/* Episode two: the rain.  The boy loses his grandfather and goes to look for the water of eternal life. */

/* ============ 1. the field: the last good day ============ */
LEVELS.field={init(z){
  weatherNow({rain:0,wind:.3,fog:0,storm:0});Wx.kind='petal';z.tint='rgba(255,224,160,.07)';
  const sh=[{every:6,n:'chirp',v:.3},{every:9,n:'chirp2',v:.28}];
  let bx=1580,state=flag('f_state')||'work',lean=false,ph=0;
  const hoe=()=>{const w=Math.sin(G.t*2.2)*.5;line(bx+18,gy(bx)-34,bx+30+w*10,gy(bx)-3,2,'#6c4a2c');line(bx+26+w*10,gy(bx)-5,bx+38+w*10,gy(bx)-1,3,'#9aa4a8')};
  z.mid=()=>{ /* wheat: swaying in the wind, drawn in rows */
    for(let x=1380;x<1980;x+=7){const h=22+((x*13)%9),sw=Math.sin(G.t*1.6+x*.07)*(2+gustAmt()*5);line(x,230,x+sw,230-h,1.6,['#d8b84c','#c8a43c','#e8c85c'][x%3]);line(x+sw,230-h,x+sw+1,230-h-5,2,'#f0d878')}};
  z.over=()=>{
    const f=Math.floor(G.t*(lean&&Math.abs(P.vx)>1?9:0)+0);
    if(state==='work'){critter('bobo','idle',6,bx,gy(bx),true);hoe()}
    else if(state==='down')spr('bobo','kneel',G.t*3|0,bx,gy(bx)+2,true,{rot:-1.46});
    else if(state==='lean')spr('bobo',Math.abs(P.vx)>1?'walk':'idle',Math.abs(P.vx)>1?P.dist/26|0:G.t*5|0,P.x-P.face*26,P.y,P.face>0,{rot:.1*(P.face>0?1:-1)})};
  const bobo=add({g:'tap',x:bx,r:70,off:true,when:()=>state==='down',run(){cut(async()=>{P.pose='kneel';await wait(.7);P.pose=null;await say(speak(bx,120),'Маро… ба хона бибар, ҷонам. Оҳиста…','v_old');state='lean';lean=true;z.speed=.5;bobo.off=true;Cat.busy=true;catGo(2300,true).then(()=>{Cat.pose='front'})})},
    update(){if(state==='down'&&near(bx,90)&&free())hintAt('tap',bx,176,'Ба бобо ламс кун')}});
  const tr=triggers([{x:260,fn:()=>cut(async()=>{await say(me,'Бобоҷон дар киштзор аст. Мурғонҳо ҳам аз шодӣ хондан гирифтанд.');await catSay('Мяв!')})},
    {x:1180,fn:()=>cut(async()=>{state='work';Cam.focus={x:bx-60,y:0};await wait(.8);await say(speak(bx,110),'Ёвар, писарам! Бингар, имсол гандум чӣ хел қад кашидааст.','v_old');await say(me,'Бобоҷон, офтоб баланд шуд. Каме дар соя нишинед.');
        await say(speak(bx,110),'Нишастан ба пире мерасад, ки умре кор накардааст. Ман ҳоло дар ин замин…','v_old');state='work';await wait(.6);Snd.play('thud',.5,1.5);
        await say(speak(bx,110),'Оҳ… дилам…','v_old');state='down';bobo.off=false;Snd.play('thud',.8);Cam.shake=.4;dust(bx,gy(bx),12);await wait(.8);Cam.focus=null;
        await say(me,'Бобо! Бобоҷон!');await catSay('Мяв! Мяв!');Snd.play('meow3',.9)})}]);
  /* the walk home with the old man on the shoulder */
  let said=0;
  z.update=()=>{ambient([['steppe',.55]]);oneShots(sh);tr();
    if(lean){if(P.x>1900&&said<1){said=1;cut(async()=>{await say(speak(P.x-30,100),'Ёвар… ин замин… ҳамаи некие, ки кардем, дар ӯ мемонад.','v_old');await say(me,'Гап назанед, бобоҷон. Нафас гиред.')})}
      if(P.x>2180&&said<2){said=2;cut(async()=>{await say(speak(P.x-30,100),'Дарвоза… наздик шуд. Ту хуб бачае…','v_old')})}
      if(lean&&free())hintPad('right','Бобо ба ту такя кардааст. Оҳиста рав');
      if(P.x>2300&&!z.leaving){lean=false;z.leaving=true;cut(async()=>{await wait(.4);await say(speak(P.x-30,100),'Маро… ба хонаи дарун…','v_old');nextZone()})}}};
  z.onCat=()=>{if(free()){catSay('Мяв!');return true}return false};
}};

/* ============ 2. the room: the last words ============ */
LEVELS.bed={init(z){
  weatherNow({rain:0,wind:.1,fog:0,storm:0});Wx.kind='none';z.w=640;z.noPhysics=true;z.noHero=true;z.noFront=true;z.sim=false;P.hidden=true;Cat.hidden=true;
  let alive=true,lamp=1,rainOn=0,sit='sit',cry=0,ox=0;
  const R=(a,b,c,d,col)=>box(ox+a,b,c,d,col);
  z.behind=()=>{ox=Math.max(0,(W-560)/2)};
  z.mid=()=>{ox=Math.max(0,(W-560)/2);const warm=.55+.45*lamp;
    box(0,0,W,270,'#2a1c22');
    for(let x=0;x<W;x+=14)box(x,0,13,236,['#4c3226','#56382a','#46301f'][(x/14|0)%3]);for(let y=0;y<236;y+=20)box(0,y,W,1.2,'rgba(20,10,8,.4)');
    box(0,226,W,60,'#3c2618');for(let x=0;x<W;x+=24)box(x,226,1,44,'rgba(10,6,4,.4)');
    /* window with rain and the evening */
    R(70,34,86,78,'#1c1814');R(75,39,76,68,rainOn>0?'#2c3650':'#5c4a58');
    if(rainOn>0){cx.save();cx.beginPath();cx.rect(sx(ox+75),sy(39),76*Cam.z*SC,68*Cam.z*SC);cx.clip();cx.strokeStyle='rgba(205,224,246,.5)';cx.lineWidth=1.6;cx.beginPath();for(let i=0;i<24;i++){const x=ox+78+((i*37+G.t*40)%72),y=40+((i*29+G.t*190)%70);cx.moveTo(sx(x),sy(y));cx.lineTo(sx(x-3),sy(y+9))}cx.stroke();cx.restore();for(let i=0;i<5;i++){const x=ox+80+i*14,y=((G.t*(8+i*2)+i*20)%66)+42;R(x-ox,y,1.4,5,'rgba(220,236,255,.6)')}}
    R(70,72,86,2.4,'#1c1814');R(112,34,2.4,78,'#1c1814');R(66,110,94,5,'#6c4a34');
    /* shelf, jug, a calendar and the prayer cloth on the wall */
    R(330,70,120,5,'#6c4a34');R(345,52,16,18,'#8c5a3a');R(375,56,10,14,'#b8905c');R(420,48,18,22,'#8c5a3a');R(250,60,34,50,'#e8dcc0');R(254,64,26,6,'#a83c3c');R(254,76,26,2,'#8c7c64');R(254,82,26,2,'#8c7c64');
    for(let y=96;y<110;y+=3)R(500,y,40,1.4,'#3c6a5c');R(498,92,44,22,'rgba(20,50,40,.2)');
    /* the rug */
    R(170,228,230,30,'#7c3c3c');R(176,232,218,22,'#a85c44');for(let k=0;k<11;k++)R(182+k*19,236,10,3,'#e8c870');
    /* lamp glow on everything */
    glow(ox+440,150,200,'255,200,110',.28*lamp);glow(ox+280,190,160,'255,190,100',.18*lamp);
    /* the bed, breathing; after the last breath it keeps still */
    spr('bed','lie',alive?(G.t*1.6|0):0,ox+280,226,false);
    /* the stool, the lamp */
    R(420,196,40,5,'#6c4a34');R(424,201,5,28,'#4c3224');R(452,201,5,28,'#4c3224');R(434,178,24,18,'#b87c34');R(437,168,18,12,'rgba(255,230,140,'+(.4+.55*lamp)+')');R(443,172,6,7,'rgba(255,255,220,'+lamp+')');
    spr('hero',sit,G.t*5|0,ox+170,236,false);spr('cat','sit',G.t*5|0,ox+384,242,true);
    if(cry>0)for(let i=0;i<2;i++){const u=(G.t*.6+i*.5)%1;box(ox+178,206+u*22,1.6,3,`rgba(190,220,255,${1-u})`)}};
  z.update=()=>{ambient([[rainOn>0?'rainM':'rainL',rainOn>0?.5:.0],['frozen',.0]]);z.cap&&0;Snd.loop('steppe',0)};
  z.screen=()=>{cx.fillStyle='rgba(8,6,16,.18)';cx.fillRect(0,0,W*SC,540)};
  z.start=()=>cut(async()=>{
    fade.t=0;await wait(1.2);const B=speak(ox+280-20,110),Y=()=>speak(ox+170,150);
    await say(Y(),'Бобоҷон, табиб меояд. Каме тоқат кунед.');
    await say(B,'Табиб не, писарам. Вақти ман расид. Ҳар касро вақте ҳаст.','v_old');
    const i=await ask(Y(),'…',['«Не! Шумо маро танҳо намемонед!»','«Ман ҳама чизамро медиҳам, танҳо нараванд!»','«Бобоҷон, ман чӣ кор кунам?»'],'v_yovar');setFlag('wish',i+1);
    if(i===0)await say(B,'Ту танҳо нестӣ, ҷонам. Касе, ки некӣ кардааст, дар дили мардум зинда мемонад.','v_old');
    if(i===1)await say(B,'Умр ба ивази чиз нест, писарам. Он омонат буд. Ҳамин қадар ба ман дода буданд.','v_old');
    if(i===2)await say(B,'Он чи ба мардум нафъ мерасонад, ҳамон ба ту мемонад. Аз роҳи некӣ гум нашав.','v_old');
    await say(B,'Ин тухми зардолуи боғи мост. Агар рӯзе ҷойи осуда ёфтӣ, бинишон. Мо намонем ҳам, соя ва мева мемонад.','v_old');
    setFlag('seeds',3);Snd.play('good',.4);sparkle(ox+215,190,14,'#ffe8a0');await wait(1);
    await say(Y(),'Ман ҳаргиз фаромӯш намекунам, бобоҷон.');
    await say(B,'Мушакатро нигоҳ дор. Ва… ҳар вақт гирякунон нишаст, ёд кун: ҳар чизе ки ғамро кам мекунад, пешвоз бигир.','v_old');
    await wait(1);rainOn=1;Snd.play('rain',.0);Snd.play('thunder2',.35,1.2);await wait(1.5);
    await caption('Бобо калимаи шаҳодатро бар забон овард.',3.4);
    Snd.play('heartbeat',.7);await wait(1.8);Snd.play('heartbeat',.5,.8);await wait(2.6);Snd.play('heartbeat',.3,.7);await wait(3.4);
    alive=false;lamp=.55;cry=1;sit='kneel';Snd.play('meow',.35,.7);await wait(2.4);
    await catSay('Мяв…');await wait(1.2);
    await blackText(['Бобо ба раҳмати Худо рафт.','Ёвар ҳамон шаб то субҳ дар назди ӯ нишаст.'],2.6);
    nextZone()})}};

/* ============ 3. the hill: the burial, the rain begins, the door is locked ============ */
LEVELS.grave={init(z){
  weatherNow({rain:0,wind:.25,fog:0,storm:0});Wx.kind='leaf';z.tint='rgba(255,170,120,.08)';z.safe=0;
  const GX=1740;let dug=0,laid=false,filled=0,stone=false,dua=false,sentOff=false,proc=0,stage=flag('g_stage')||0,doorOpen=false,kitDone=!!flag('kit');
  const sh=[{every:7,n:'chirp',v:.25}];
  /* the procession: four men with the bier, the women, walking up the hill */
  const FOLK=[[0,'man'],[1,'man'],[2,'woman'],[3,'man'],[4,'woman']];
  let px=360;
  z.mid=()=>{
    for(const [k,who] of FOLK){const x=px-60-k*30,y=gy(x);if(x<GX+90)spr(who,who==='man'?'idle':'sad',G.t*4+k|0,Math.min(x,GX+70+k*26),gy(Math.min(x,GX+70+k*26)),false)}
    if(stage<2){const bx=px+10,by=gy(bx)-24;img('shroud',bx,by,{k:.9});line(bx-40,by+1,bx-40,gy(bx),1.6,'#6c4a2c');line(bx+40,by+1,bx+40,gy(bx),1.6,'#6c4a2c')}
    /* the grave */
    const gx=GX,gy_=gy(gx);box(gx-30,gy_-1,60,2,'#4c3424');if(dug>0){const d=Math.min(18,dug*2.2);box(gx-22,gy_,44,d,'#241810');box(gx-22,gy_,44,3,'#4c3424')}
    if(laid&&filled<6)img('shroud',gx,gy_+16-(filled>0?0:0),{k:.45,a:filled>=3?0:1});
    if(filled>0)img('mound',gx,gy_+4,{k:.5+filled*.07,ay:.8});
    if(stone)img('gravestone',gx+6,gy_+3,{k:.8});
    if(laid&&dua){glow(gx,gy_-30,90,'255,230,160',.2+.1*Math.sin(G.t*2))}};
  const house=add({g:'tap',x:90,r:60,off:true,when:()=>stage>=2&&!kitDone,run(){doorChoice()}});
  async function doorChoice(){await cut(async()=>{
    await say(me,'Ин хонаи мо буд. Ва ҳоло хонаи ман ҳам нест. Бобо мегуфт: «Дунё як меҳмонхона аст».');
    await say(me,'Не. Ман бобоямро аз даст намедиҳам. Касе ҳаст, ки ҷовидонӣ медонад. Ман ӯро меёбам.');
    const i=await pick(me,'Дар халта чӣ мегирам?',['Чароғи равғанӣ — шаби торик дар роҳ мехоҳад.','Ресмони дароз — кӯҳу дара дар пеш аст.','Нон ва мавиз — гуруснагӣ аз ҳама тезтар меояд.'],'kit');
    if(i===2)setFlag('bread',2);else setFlag('bread',1);
    if(i===0)setFlag('oil',3);
    Snd.play('rope',.7);await wait(.8);await say(me,'Мушак, меравем.');await catSay('Мяв.');
    Snd.play('lock',.9);await wait(1);setFlag('boboHome',1);kitDone=true;house.off=true;nextZone()})}
  const tr=triggers([{x:100,fn:()=>{if(stage===0)cut(async()=>{Cam.zt=1;await caption('Рӯзи дафн.',2.6);await say(me,'Тамоми деҳа омад. Бобо ҳамаро дӯст медошт.')})}},
    {x:1520,fn:()=>{if(stage===0)cut(async()=>{await say(me,'Бояд қабри боборо ман ҳам кофам. Охирин хизмате, ки карда метавонам.');await say(cat_(),'Мяв…','meow2')})}}]);
  /* the procession moves with the boy, never leaving him behind */
  z.update=()=>{ambient([['steppe',stage>=1?.0:.3],['goldamb',0],[Wx.rain>.1?'rainM':'rainL',Wx.rain>.02?clamp(Wx.rain*2,0,.8):0]]);oneShots(sh);tr();
    if(stage===0){const target=Math.min(GX-30,P.x+130);if(px<target&&!dlg)px+=Math.min(55*G.dt,target-px);else if(px>target+30)px-=0}
    /* dig with the spade: rub */
    if(stage===0&&near(GX,120)&&free()&&dug<8)hintAt('rub',GX,176,'Ангуштро чапу рост соб — бел зан');
    if(stage===1&&dug>=8&&!laid&&near(GX,120)&&free())hintAt('down',GX,150,'Ба поён каш — боборо оҳиста бигзор');
    if(laid&&filled<6&&near(GX,120)&&free())hintAt('tap',GX,188,'Ламс кун — хок рез');
    if(filled>=6&&!stone&&near(GX,120)&&free())hintAt('tap',GX,150,'Ламс кун — санг гузор');
    if(stone&&!dua&&near(GX,100)&&free())hintAt('hold',GX,150,'Нигоҳ дор — барои бобо дуо хон')};
  z.onRub=()=>{if(stage===0&&near(GX,130)&&free()&&dug<8){dug+=.5;Snd.play('dig',.6,1+dug*.02);dust(GX+rnd(-16,16),gy(GX),3,'#7c5840');P.pose='kneel';clearTimeout(z.pt);z.pt=setTimeout(()=>{P.pose=null},350);
      if(dug>=8){dug=8;stage=1;setFlag('g_stage',1);P.pose=null;cut(async()=>{await say(me,'Қабр тайёр аст.');await say(me,'Бобоҷон…');Snd.play('cloth',.6);await wait(1)})}}};
  const lay=add({g:'down',x:GX,r:130,off:false,when:()=>stage===1&&!laid,run(){cut(async()=>{P.pose='kneel';Snd.play('cloth',.8);await wait(1.2);laid=true;stage=1;P.pose=null;await wait(.8);await say(me,'Бобоҷон, дар ин замини худатон хуфтед.');})}});
  const fill=add({g:'tap',x:GX,r:130,when:()=>laid&&filled<6,run(){filled++;Snd.play('earth',.7,1+filled*.03);dust(GX+rnd(-14,14),gy(GX),8,'#6c4830');P.pose='kneel';clearTimeout(z.pt);z.pt=setTimeout(()=>{P.pose=null},320)}});
  const sto=add({g:'tap',x:GX,r:130,when:()=>filled>=6&&!stone,run(){cut(async()=>{P.pose='kneel';await wait(.6);stone=true;Snd.play('thud',.6,.8);dust(GX+6,gy(GX),10,'#8c8478');P.pose=null;await wait(.6)})}});
  const pray=add({g:'hold',x:GX,r:110,noJoy:true,when:()=>stone&&!dua,
    start(o){o.t0=G.t;P.pose='up';Snd.loop('hum3',.4,'fx',.3)},end(o){P.pose=null;Snd.loop('hum3',0,'fx',.3);if(G.t-o.t0>3.2&&!dua)finishDua()}});
  async function finishDua(){dua=true;stage=2;house.off=false;setFlag('g_stage',2);Snd.play('good',.5);Z.holding=null;await cut(async()=>{P.pose=null;await wait(.8);
      await caption('Ёвар барои бобо дуо хонд. Ҳама дастҳоро ба дуо бардоштанд.',3.6);
      weather({rain:.55,wind:.5,storm:.3});Snd.play('thunder',.4);await wait(2);
      await say(me,'Обу ҳаво тағйир ёфт… Гӯё осмон ҳам мегиряд.');await say(me,'Бояд ба хона баргардам.');
      for(const [,w] of FOLK){}px=GX+2000;z.speed=1;
      await wait(.6)})}
  z.onCat=()=>{if(free()){catSay('Мяв…');return true}return false};
  z.screen=()=>{if(stage>=2&&!kitDone&&near(90,260)&&free())hintAt('tap',90,150,'Ба дар ламс кун')};
  if(stage>=2){px=GX+2000;weatherNow({rain:.55,wind:.5,storm:.3});dug=8;laid=true;filled=6;stone=true;dua=true;house.off=false}
}};
