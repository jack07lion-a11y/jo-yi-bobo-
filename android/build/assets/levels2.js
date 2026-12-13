'use strict';
/* Episode one, second half: the guardian wakes */
ORDER.push('storm','body','dam','home');
const COLO_EYES=[[214,202],[338,200]];
/* the mountain giant: x is his middle, y his lowest edge */
function colossus(x,y,k,o={}){img('colo',x,y,{k,a:o.a});const open=o.open??1;
  for(const [ex,ey] of COLO_EYES){const X=x+(ex-280)*k,Y=y-(460-ey)*k,r=31*k,blink=open<.5||((G.t+1.3)%5.4)<.14;
    if(open<.5){line(X-r,Y,X,Y+r*.25,3*k,'#857d9e');line(X,Y+r*.25,X+r,Y,3*k,'#857d9e')}else eye(X,Y,r,{blink,lid:'#6c6486',iris:o.iris||'#e8a83c',look:o.look})}}
const held=()=>!!In.keys.e||[...In.ps.values()].some(p=>p.hold);
const giantAt=(x,y)=>({x,y});
function card(t,title,sub){const a=clamp(Math.min(t/1.2,(5-t)/1),0,1);if(a<=0)return;cx.save();cx.globalAlpha=a;cx.fillStyle='rgba(10,8,20,.6)';cx.fillRect(0,168,W*SC,150);cx.textAlign='center';cx.textBaseline='middle';cx.fillStyle='#ffe4a8';cx.font=FONT(44);cx.fillText(title,W,222);cx.fillStyle='#d8ccd8';cx.font=FONT(22);cx.fillText(sub,W,278);cx.restore()}

/* ============ 12. the storm on the ridge ============ */
LEVELS.storm={init(z){
  let t0=0,flash=0,next=4,gT=0,gusting=false,warned=false,pushed=0;
  const GUST=[[180,505],[1080,1500]];
  const inGust=()=>GUST.some(([a,b])=>P.x>a&&P.x<b);
  const rolls=[0,1].map(i=>({x:2330+i*260,wait:i*1.9,r:0}));
  z.behind=()=>{};
  z.mid=()=>{const a=clamp((P.x-700)/500,0,1);if(a>0){const bx=Cam.x*.72+520;colossus(bx,262+Math.sin(G.t*.7)*3,.52,{a:a*.92,iris:'#e84830',open:P.x>1100?1:0})}};
  add({draw(){stack(992,196,232,26,3);stack(1074,196,232,26,6)}});
  z.over=dt=>{
    /* rain */
    cx.strokeStyle='rgba(170,196,232,.5)';cx.lineWidth=2;cx.beginPath();const lean=gusting?-26:-9;for(let i=0;i<150;i++){const x=((i*97.3+G.t*(gusting?-520:-130))%(W*SC+80)+W*SC+80)%(W*SC+80)-20,y=(i*61.7+G.t*820)%600-40;cx.moveTo(x,y);cx.lineTo(x+lean,y+26)}cx.stroke();
    if(warned||gusting){cx.strokeStyle=`rgba(232,240,255,${gusting?.55:.28})`;cx.beginPath();for(let i=0;i<22;i++){const x=W*SC-((i*211+G.t*(gusting?1500:620))%(W*SC+300)),y=60+(i*83)%380;cx.moveTo(x,y);cx.quadraticCurveTo(x+50,y-7,x+(gusting?150:80),y+2)}cx.stroke()}
    if(gusting&&Math.random()<.6)parts.push({x:Cam.x+W/Cam.z,y:rnd(90,225),vx:rnd(-420,-280),vy:rnd(-20,30),life:1.4,c:['#8c7c4c','#5c6c40','#a8885c'][Math.random()*3|0],r:rnd(1.4,3)});
    if(P.x>1640)for(const b of rolls)if(b.wait<=0&&b.x>1560)img('rock1',b.x,231-Math.abs(Math.sin(b.x/19))*4,{k:.72,ay:.5,rot:b.r});
    birdFriend()};
  z.screen=()=>{if(flash>0){cx.fillStyle=`rgba(220,230,255,${flash*.6})`;cx.fillRect(0,0,W*SC,540)}cx.fillStyle='rgba(12,16,34,.16)';cx.fillRect(0,0,W*SC,540);if(!flag('stormCard'))return;card(G.t-t0,'Қисми дуюм','Нигаҳбони хоб')};
  const tr=triggers([{x:0,fn:()=>{if(!flag('stormCard')){t0=G.t;setFlag('stormCard');cut(async()=>{await wait(5);await say(me,'Тӯфон хест! Деви кӯҳ бедор шуд.');await catSay('Мяв…');await say(me,'Бояд ба наздаш расем. Бо ӯ гап мезанам.')})}}},
    {x:1120,fn:()=>cut(async()=>{Snd.play('roar',.9,.55);Cam.shake=1.2;await say(giantAt(P.x+180,60),'КӢ ОН ҶОСТ?! ҲЕҶ ЧИЗ НАМЕШУНАВАМ!','v_giant');await say(me,'Ӯ фарёди маро намешунавад. Наздиктар меравем.')})},
    {x:1660,fn:()=>cut(async()=>{Snd.play('rumble',1);Cam.shake=1;await say(me,'Сангҳо аз боло ғелон шуда меоянд! Аз болояшон меҷаҳам.')})}]);
  const sh=[{every:8,n:'thunder',v:.35}];
  z.update=()=>{ambient([['rain',.75],['gorge',gusting?.95:.3],['pass',0]]);tr();
    next-=G.dt;flash=Math.max(0,flash-G.dt*2.4);if(next<0){next=rnd(6,11);flash=1;const d=rnd(.4,1.1);setTimeout(()=>{if(Z===z&&!paused)Snd.play('thunder',rnd(.6,1),rnd(.85,1.1),rnd(-.6,.6))},d*1000)}
    /* gusts: crouch or be thrown back */
    if(free()||gusting)gT+=G.dt;const c=gT%6.4,was=gusting;warned=inGust()&&c>2.8&&c<4.2;gusting=inGust()&&c>=4.2&&c<6.2&&!P.lock&&!dlg;
    if(warned&&!z.sw){z.sw=1;Snd.play('swish',.9,.5)}if(!warned)z.sw=0;
    if(gusting&&!was)Snd.play('swish',1,.35);
    if(gusting&&!P.crouch&&P.st==='walk'){const nx=P.x-96*G.dt,f=floorAt(nx,P.y);if(f&&Math.abs(f.y-P.y)<14&&!wallAt(nx-7,P.y)){P.x=nx;P.y=f.y}if(++pushed===40)think('Шамол мебарад! Хам шав.')}else pushed=0;
    if((warned||gusting)&&free()&&!P.crouch)hintAt('down',P.x+50,150,'Шамол меояд! Ба поён каш — хам шав');
    else if(P.crouch&&!gusting&&!warned&&inGust()&&free())hintAt('up',P.x+50,150,'Шамол ором шуд. Ба боло каш — рост шав');
    /* rolling stones */
    if(P.x>1700&&!P.lock&&!dlg){for(const b of rolls){if(b.wait>0){if(b.wait>G.dt||!rolls.some(q=>q!==b&&q.wait<=0&&q.x>Math.min(2390,P.x+420)-200)){b.wait-=G.dt}if(b.wait<=0){b.x=Math.min(2390,P.x+420);b.over=false;Snd.play('rumble',.5,1.4)}continue}
        b.x-=108*G.dt;b.r-=G.dt*7;if(Math.random()<.2)dust(b.x+10,228,1);const d=Math.abs(b.x-P.x);
        if(P.st==='arc'&&d<16)b.over=true;
        if(d<12&&P.st==='walk'&&!b.over&&P.x<2262){Snd.play('thud',.8);Cam.shake=.5;Z.safe=1710;rolls.forEach((q,i)=>{q.x=2400;q.wait=1.2+i*2});respawn();think('Вақте ки санг наздик шуд, ба боло каш.')}
        else if(b.x<1590){b.wait=2;b.x=2400}}
      const n=rolls.find(b=>b.wait<=0&&!b.over&&b.x-P.x>14&&b.x-P.x<70);if(n&&P.x<2262&&P.st==='walk')hintAt('up',P.x+40,150,'Ба боло каш — ҷаҳ!')}
    if(free()&&P.x>470&&P.x<515)hintAt('up',P.x+46,140,'Ба боло каш — баро');
    if(P.x>960&&P.x<1000&&free())hintAt('up',P.x+46,130,'Ба боло каш — ҷаҳ');
    for(const c of [420,720,1100,1710,2300])if(Math.abs(P.x-c)<6&&P.st==='walk'){checkpoint(c);if(c<1700)Z.safe=undefined}
    exitAt(2370)};
  z.onCat=()=>{if(free()){catSay('Мяв! Мяв!');gT=2.8;return true}return false};
}};

/* ============ 13. on the shoulder of the mountain ============ */
LEVELS.body={init(z){
  let T=0,phase=0,loose=0,free_=!!flag('ear');
  const G_={x:1720,y:236,k:.75};
  const ear={x:G_.x+(96-280)*G_.k,y:G_.y-(460-232)*G_.k};
  z.mid=()=>{const lift=Math.sin(G.t*.8)*3+(phase===2?Math.sin(G.t*34)*3:0);
    colossus(G_.x,G_.y+lift,G_.k,{open:free_||P.x>1180?1:0,iris:free_?'#e8a83c':'#e84830'});
  };
  /* his arm and shoulder are the road we climb */
  const top=x=>{const f=surfaces(x).find(s=>s.terrain);return f?f.y:150};
  add({draw(){const im=IMG.skin_l;if(!im)return;const pat=PAT.skin_l||(PAT.skin_l=cx.createPattern(im,'repeat')),s=Cam.z*SC;const X0=Math.max(262,Cam.x-20),X1=Math.min(z.w,Cam.x+W/Cam.z+20);if(X1<=X0)return;
    const path=d=>{cx.beginPath();cx.moveTo(sx(X0),sy(420));for(let x=X0;x<=X1+7;x+=7){const q=Math.min(x,z.w-1),edge=clamp((q-262)/70,0,1);cx.lineTo(sx(q),sy(top(q)+2+d+Math.sin(q/23)*1.4+(1-edge)*50))}cx.lineTo(sx(X1+7),sy(420));cx.closePath()};
    path(0);pat.setTransform(new DOMMatrix([s,0,0,s,sx(0),sy(0)]));cx.fillStyle=pat;cx.fill();
    for(const [d,c] of [[16,'rgba(24,18,40,.22)'],[38,'rgba(24,18,40,.3)'],[66,'rgba(24,18,40,.4)']]){path(d);cx.fillStyle=c;cx.fill()}
    for(let x=Math.floor(X0/9)*9;x<X1;x+=9){if(x<300)continue;const y=top(x)+3;box(x,y-1,8,1.6,'#a49cc4');if((x*7)%11<5)box(x+2,y-3-(x%3),5,3,['#4c6c44','#6c8c4c','#94a85c'][x%3]);box(x+(x*13)%9,y+12+(x*29)%52,2+x%3,1.4,x%2?'#2c2640':'#8c84ac')}
    /* deep creases at the wrist, elbow and neck */
    for(const x0 of [380,610,870,1140,1330])for(let k=0;k<5;k++)line(x0+k*k*1.2,top(x0)+6+k*11,x0+4+k*k*1.4+(k%2)*5,top(x0)+16+k*11,2.2-k*.3,'#241e38')}});
  const spl=add({g:'hold',grab:true,side:1,gap:46,x:free_?1420:ear.x-8,min:ear.x-110,max:ear.x-8,r:56,off:free_,when:()=>!free_&&flag('earSeen'),
    draw(){const out=ear.x-8-spl.x,y=Math.min(142,ear.y+out*.5);for(const [dx,dy,a,b] of [[0,0,30,-3],[-6,0,-24,-18],[-14,1,-30,12],[8,-2,24,-20]]){line(spl.x+dx,y+dy,spl.x+dx+a,y+dy+b,dx?4:11,'#2c1c18');line(spl.x+dx,y+dy-1,spl.x+dx+a,y+dy+b-1,dx?2.4:7,'#7c5434')}},
    moved(){if(spl.x<=ear.x-96){grab=null;Snd.loop('drag',0,'fx',.05);spl.off=true;free_=true;setFlag('ear');Snd.play('creak',1);Snd.play('thud',.8);dust(spl.x,150,24,'#a8885c');hear()}},
    update(){if(!free_&&flag('earSeen')&&Math.abs(P.x-spl.x-46)<66&&!P.lock&&!dlg){if(grab)hintPad('left','Танаи хушкро аз гӯшаш берун каш');else hintAt('hold',spl.x+14,118,'Нигоҳ дор ва ба чап каш')}}});
  add({draw(){if(free_){line(1396,148,1448,141,10,'#2c1c18');line(1396,147,1448,140,6.4,'#7c5434');line(1420,144,1428,128,3,'#7c5434')}}});
  async function hear(){await cut(async()=>{await wait(.8);Snd.play('hum2',1);Cam.zt=.68;Cam.focus={x:1600,y:0};await wait(1.6);
    await say(giantAt(1640,50),'Оҳ… Садо! Баъди сад сол боз садо мешунавам.','v_giant');
    await say(me,'Салом, бобои кӯҳӣ. Деҳаи мо ташна аст. Шумо обро бастаед?');
    await say(giantAt(1640,50),'Ман обро надуздидаам, писар. Ман онро нигоҳ дошта истодаам.','v_giant');
    await say(giantAt(1640,50),'Шабе кӯҳ фурӯ ғалтид. Пушти он кӯли калон ҷамъ шуд. Агар якбора мерехт, деҳаҳоро мебурд.','v_giant');
    await say(me,'Пас шумо бо пушти худ пеши селро гирифтед?');
    await say(giantAt(1640,50),'Мунтазир будам, ки касе биёяд ва роҳи обро кушояд. Мунтазир шудаму хобам бурд.','v_giant');
    await say(giantAt(1640,50),'Танаи хушк ба гӯшам даромад. Ҳар кӣ фарёд кард, нашунидам. Ӯ маро бад пиндошт.','v_giant');
    await catSay('Мяв…');await say(me,'Мо ҳам аввал чунин фикр кардем. Моро бубахшед.');
    for(;;){const a=await ask(giantAt(1640,40),'Акнун ту омадӣ. Чӣ кор мекунӣ?',['Шуморо якбора аз ин ҷо мехезонам','Дарвозаҳои кӯҳнаро як-як мекушоям','Ба деҳа бармегардам']);
      if(a===1)break;Snd.play('bad',.7);await say(giantAt(1640,50),a===0?'Он гоҳ сел якбора ба деҳаат мерасад. Андеша кун.':'Ва деҳа ташна мемонад? Боз андеша кун.','v_giant')}
    setFlag('plan');Snd.play('good',.8);await say(giantAt(1640,50),'Оқилона. Кори бузург бо сабр мешавад. Ба тӯғон рав, аз паи ман.','v_giant');Cam.zt=1;Cam.focus=null})}
  z.over=()=>{birdFriend()};
  const tr=triggers([{x:200,fn:()=>{if(!free_)cut(async()=>{await say(me,'Ин роҳ… дасти ӯст! Мо болои деви кӯҳ меравем.');await say(me,'Вақте нафас кашад, бояд маҳкам шавам.');await catSay('Мяв!')})}},
    {x:1250,fn:()=>{if(!free_)cut(async()=>{Cam.zt=.68;Cam.focus={x:1600,y:0};Snd.play('roar',.8,.55);await wait(1);await say(giantAt(1640,50),'НАМЕШУНАВАМ! КӢСТ, КИ БОЛОИ МАН РОҲ МЕРАВАД?','v_giant');await catGo(1420,true);Cat.face=1;Snd.play('meow',.9);await wait(.4);Snd.play('meow3',.8);await say(me,'Мушак чизеро дид… Дар гӯшаш танаи дарахти хушк дармондааст!');setFlag('earSeen');catFree();Cam.zt=1;Cam.focus=null})}}]);
  z.update=()=>{ambient([['pass',.8],['rain',free_?0:.12],['gorge',phase===2?.8:.1]]);tr();
    const zone=!free_&&P.x>340&&P.x<1180;
    if(zone&&(free()||phase)){T+=G.dt;if(phase===0&&T>4.4){phase=1;T=0;Snd.play('hum',.9,.5);Snd.play('rumble',.5,.8)}
      else if(phase===1){Cam.shake=.12;if(!held())hintPad('hold','Ангуштро нигоҳ дор — маҳкам шав');if(T>1.8){phase=2;T=0;loose=0;Snd.play('rumble',1)}}
      else if(phase===2){Cam.shake=.55;if(held()){P.pose=()=>['kneel',0];z.cling=1;loose=Math.max(0,loose-G.dt)}else{if(z.cling){P.pose=null;z.cling=0}loose+=G.dt;hintPad('hold','Нигоҳ дор! Меафтӣ!');const nx=P.x-70*G.dt,f=floorAt(nx,P.y,16);if(f&&P.st==='walk'&&!wallAt(nx-7,P.y)){P.x=nx;P.y=f.y}
          if(loose>1.25){loose=0;phase=0;T=0;Z.safe=P.x>920?920:P.x>580?580:200;respawn();think('Вақти ларзиш ангуштро нигоҳ дор.')}}
        if(T>2.1){phase=0;T=0;if(z.cling){P.pose=null;z.cling=0}}}}
    else if(phase){phase=0;T=0;if(z.cling){P.pose=null;z.cling=0}}
    if(free()&&((P.x>510&&P.x<555)))hintAt('up',P.x+30,110,'Ба боло каш — баро');
    if(!free_&&P.x>1560&&!z.s){z.s=1;think('Пеш аз ҳама ӯ бояд маро шунавад.')}
    if(!flag('plan')&&P.x>1880){P.x=1880;if(free_&&!P.lock&&!z.again){z.again=1;hear()}}
    for(const c of [200,580,920,1230])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c);
    exitAt(1960)};
  z.onCat=()=>{if(!free_&&flag('earSeen')&&free()){catGo(spl.x+20,true).then(()=>{Snd.play('meow',.9);catFree()});return true}return false};
}};

/* ============ 14. the old dam and the friends who came back ============ */
LEVELS.dam={init(z){
  const GX=[430,830,1230];let open=flag('gates')||0,level=0,mud=0,spin=0,peg=!!flag('peg'),lift=0,helped=!!flag('helped');
  const lift_=[open>0?1:0,open>1?1:0,open>2?1:0];level=open;
  const wy=()=>118+level*22;
  const poly=(pts,c)=>{cx.fillStyle=c;cx.beginPath();pts.forEach(([x,y],i)=>i?cx.lineTo(sx(x),sy(y)):cx.moveTo(sx(x),sy(y)));cx.closePath();cx.fill()};
  const wall=[];{let s=7;const R=()=>(s=(s*16807)%2147483647)/2147483647;for(let y=188;y<228;y+=10)for(let x=150+(y%20?0:13);x<1560;){const w=18+R()*20;wall.push([x,y,w,['#6c6470','#7c7280','#5c5462','#847a84'][R()*4|0],R()]);x+=w}}
  const pawn={t:helped?9:-1};
  z.mid=()=>{colossus(1040,282-level*6-(open>2?clamp(G.t-(z.rise||G.t),0,4)*16:0),.56,{iris:'#e8a83c'});
    /* the held lake */
    const y=wy();if(y<189){poly([[150,y],[1560,y],[1560,189],[150,189]],'rgba(46,128,168,.9)');for(let x=150;x<1550;x+=12)box(x,y+Math.sin(x/19+G.t*2.2)*1.4,8,1.5,'#cdf2ff');for(let i=0;i<70;i++)box(152+(i*131+G.t*(5+i%7))%1396,y+5+(i*17)%Math.max(4,185-y),5+i%6,1,'rgba(190,236,250,.45)')}
    if(flag('turtle')&&open===2&&pawn.t>0){const u=clamp(pawn.t/2.5,0,1);spr('turtle','swim',G.t*5|0,lerp(1700,1340,ease(u)),y+26,true,{k:.55})}
    /* the dam: course upon course of old stone */
    box(146,188,1418,42,'#2c2430');for(const [x,y2,w,c,q] of wall){box(x+1,y2+1,w-2,8,c);box(x+2,y2+1,w-5,1.4,'#a49aa4');if(q>.82)box(x+3,y2+6,w*.5,3,'#5c7440')}
    box(142,185,1426,4,'#9c929c')};
  function gate(i){const x=GX[i],u=lift_[i];box(x-27,128,54,100,'#2c2430');box(x-23,132,46,96,'#4c4452');
    if(u>0){box(x-17,152,34,76,'#1c1824');box(x-15,160,30,68,'rgba(64,176,214,.92)');for(let k=0;k<12;k++)box(x-13+(k*11)%26,160+(k*23+G.t*160)%66,2.4,8,'#e0f8ff');if(Math.random()<.5)splashFx(x+rnd(-14,14),227,1)}
    const dy=-u*52;box(x-17,152+dy,34,76-u*52,'#7c5434');for(let k=0;k<4;k++)box(x-17+k*9,152+dy,1.4,76-u*52,'#4c3020');for(const yy of [160,200])if(yy+dy>100&&yy<228-u*0)box(x-18,yy+dy,36,4,'#4c4048');
    box(x-31,122,62,10,'#8c8290');box(x-31,122,62,2,'#bcb2bc');
    /* the old sign over each gate */
    disc(x,106,15,'#2c2430');disc(x,106,13,'#b0a6a0');if(i===0){box(x-6,101,10,10,'#3c8cb0');box(x+4,103,3,5,'#3c8cb0');box(x-6,101,10,2,'#d8f4ff')}else if(i===1){box(x-1.5,107,3,9,'#6c4428');disc(x,102,7,'#4c8c44');disc(x-3,100,3,'#8cbc54')}else for(let k=0;k<3;k++)for(let q=0;q<16;q+=2)box(x-8+q,99+k*6+Math.sin(q/2.5)*2,2.4,2,'#2c6c98');
    if(i===0&&open<1&&mud<9){for(let k=0;k<26-mud*3;k++)disc(x-15+(k*13)%31,156+(k*29)%68,4+k%4,k%2?'#5c4430':'#6c5438')}
    if(i===1){const a=spin,cxw=x+32,cyw=188;disc(cxw,cyw,13,'#2c2430');disc(cxw,cyw,10,'#8c8290');disc(cxw,cyw,6,'#4c4452');for(let k=0;k<4;k++)line(cxw,cyw,cxw+Math.cos(a+k*1.571)*16,cyw+Math.sin(a+k*1.571)*16,3,'#c8a468')}
    if(i===2){const by=164-u*52;box(x-34,by,68,8,'#8a5c38');box(x-34,by,68,2,'#c8945c');if(!peg)line(x+30,by-8,x+30,by+12,5,'#d8c49c')}}
  add({draw(){stack(236,196,228,40,4);box(220,190,32,22,'#b0a6a0');box(222,192,28,18,'#8c8290');for(let k=0;k<4;k++)box(225,195+k*4,20-k%2*5,1.4,'#3c3440')}});
  add({draw(){gate(0);gate(1);gate(2)}});
  add({g:'tap',x:236,r:40,run(){cut(async()=>{await say(me,'Бар санг навиштаанд:');await say({x:236,y:170},'«Аввал ташнаро деҳ, баъд боғро, баъд дарёро».','page');await say(me,'Пиёла — ташна. Дарахт — боғ. Мавҷ — дарё.')})},update(){if(open<3&&near(236,46)&&free())hintAt('tap',236,164,'Хатти сангро хон')}});
  function wrong(){Snd.play('bad',.8);Snd.play('splash',.8);Cam.shake=.7;splashFx(P.x,200,26);think('Об якбора зӯр меорад! Хатти сангро хон.')}
  async function opened(i){await cut(async()=>{P.pose=null;Z.holding=null;Snd.play('grind',1,.7);Snd.play('splash',1);let t=0;await until(()=>{t+=G.dt;lift_[i]=Math.min(1,t/1.6);level=i+Math.min(1,t/2.2);return t>2.2});open=i+1;level=open;setFlag('gates',open);Snd.play('good',.9);
    if(i===0)await say(me,'Ҷӯйчаи аввал равон шуд. Ҳар ташнае, ки дар поён аст, менӯшад.');
    if(i===1){await say(giantAt(1060,70),'Боғҳо об гирифтанд. Аммо… пуштам хаста шуд. Тӯғон меларзад!','v_giant');await rescue()}
    if(i===2){z.rise=G.t;Snd.play('rumble',1,.6);Cam.shake=1.6;Cam.zt=.66;Cam.focus={x:1100,y:0};await wait(4);Snd.play('hum2',1);
      await say(giantAt(1060,30),'Бархостам! Бори сад сола аз пуштам афтод.','v_giant');await say(me,'Об оҳиста меравад. Ҳеҷ кас зиён намедид.');
      await say(giantAt(1060,30),'Нигоҳбони танҳо хаста мешавад. Ту танҳо наомадӣ — некиҳоят бо ту омаданд.','v_giant');await say(giantAt(1060,30),'Рав. Об пеш аз ту ба хонаат роҳ меёбад.','v_giant');Cam.zt=1;Cam.focus=null}})}
  async function rescue(){Snd.play('creak',1);Snd.play('rumble',1);Cam.shake=1.4;Cam.zt=.7;Cam.focus={x:960,y:0};z.crack=G.t;await wait(1.8);await catSay('Мяв!!!');await say(me,'Агар девор шиканад, ҳама чиз вайрон мешавад! Ёрӣ деҳед!');
    pawn.t=0;Snd.play('hum',1,.8);await wait(1.8);await say({x:760,y:110},'Он ки барои дигарон пул монд, танҳо намемонад.','v_giant');
    Snd.play('v_tree',1);await wait(.6);await say({x:1150,y:100},'Ту навдаамро аз хор халос кардӣ. Ана, решаҳои ман!','v_tree');
    if(flag('turtle')){Snd.play('turtle',1);await wait(.4);await say(me,'Сангпушт ҳам омад! Ӯ рахнаро мебандад.')}
    if(flag('bird')){Snd.play('chirp2',1);sparkle(P.x,P.y-110,18);await say(me,'Ҳатто ҳамон чӯҷа бо галааш омадааст…')}
    await wait(.6);z.crack=0;setFlag('helped');helped=true;Snd.play('good',1);await say(me,'Девор истод. Некие, ки кардам, ба ман баргашт.');Cam.zt=1;Cam.focus=null}
  /* gate one: wash the mud off, then pull the door up */
  z.onRub=()=>{if(P.lock||dlg)return;if(near(GX[0],60)&&open===0&&mud<9){mud++;P.face=Math.sign(GX[0]-P.x)||1;P.pose=()=>['push',mud];z.pz=.45;Snd.play('rub',.7,.8);dust(GX[0]+rnd(-12,12),rnd(170,220),5,'#7c5c3c');if(mud>=9){P.pose=null;Snd.play('good',.6);think('Лой тоза шуд.')}}};
  add({g:'up',x:GX[0],r:44,when:()=>open===0&&mud>=9,run(){opened(0)},update(){if(open===0&&near(GX[0],60)&&free()){if(mud<9)hintAt('rub',GX[0],176,'Чапу рост каш — лойро тоза кун');else hintAt('up',GX[0]+10,150,'Ба боло каш — дарвозаро бардор')}}});
  z.onCircle=d=>{if(P.lock||dlg||!near(GX[1]+10,64)||open>1)return;spin+=d;z.sum=(z.sum||0)+Math.abs(d);P.pose=()=>['push',Math.floor(z.sum*2)];z.pz=.4;if(Math.random()<.18)Snd.play('grind',.5,1.1);
    if(open===0){if(z.sum>3){z.sum=0;P.pose=null;wrong()}return}if(z.sum>15){z.sum=0;P.pose=null;opened(1)}};
  add({g:'hold',x:GX[2]-6,r:56,noJoy:true,when:()=>open<3,start(){if(open<2){wrong();return}if(!peg){think('Меха баланд аст. Дастам намерасад.');return}z.pull=1;P.face=1;P.pose='up';Snd.play('creak',.9)},end(){z.pull=0;if(P.pose==='up')P.pose=null},
    update(){if(open===2&&near(GX[2]-6,60)&&!P.lock&&!dlg){if(!peg)hintAt('tap',Cat.x,Cat.y-26,'Мушакро ламс кун');else if(!z.pull)hintAt('hold',GX[2],150,'Нигоҳ дор — чӯбро боло каш')}}});
  z.onCat=()=>{if(open===2&&!peg&&near(GX[2],130)&&free()){cut(async()=>{await catGo(GX[2]+54,true);await catHop(GX[2]+30,164,34);Snd.play('creak',.8);await wait(.5);peg=true;setFlag('peg');Snd.play('thud',.6,1.4);dust(GX[2]+30,170,8);await catHop(GX[2]+52,228,26);catFree();await say(me,'Мехро кашид! Офарин, ёри ман.')});return true}return false};
  const hand=(from,mid,to,flip,img_)=>{limb(img_==='treehand'?'skin_w':'skin_s',from,mid,[to[0]+(flip?-1:1)*230*.36,to[1]-47*.36],52,23,{moss:70,edge:img_==='treehand'?'#241812':undefined,cols:img_==='treehand'?['#2c5c34','#4c8c40','#84b04c','#c8d868']:undefined});img(img_,to[0],to[1],{k:.36,ax:130/430,ay:92/260,flip})};
  z.over=dt=>{if(pawn.t>=0){pawn.t+=dt;const u=ease(clamp(pawn.t/1.6,0,1)),a=helped&&open>2?clamp(1-(G.t-(z.rise||G.t))/2,0,1):1;if(a>0){cx.save();cx.globalAlpha=a;
        hand([120,-230],[560,-40],[lerp(420,690,u),lerp(-40,186,u)],true,'masonhand');if(pawn.t>1.8){const v=ease(clamp((pawn.t-1.8)/1.6,0,1));hand([1760,-250],[1320,-40],[lerp(1420,1020,v),lerp(-40,188,v)],false,'treehand')}cx.restore()}}
    if(z.crack){for(const x of [680,1010]){let px=x,py=186;for(let k=0;k<9;k++){const nx=x+Math.sin(k*4.7+x)*4+Math.sin(k*1.9)*5,ny=py+4.6;line(px,py,nx,ny,3-k*.24,'#0c080e');if(k%3===1)line(nx,ny,nx+(k%2?11:-12),ny+3+k%4,1.3,'#0c080e');px=nx;py=ny}if(pawn.t<3)for(let i=0;i<2;i++)parts.push({x:px+rnd(-5,5),y:py-14,vx:rnd(-50,50),vy:rnd(-60,0),g:260,life:.6,c:'#c8f0ff',r:rnd(1,2.2)})}}
    birdFriend();if(flag('bird')&&pawn.t>3.4&&open===2)for(let i=0;i<5;i++)spr('bird','fly',(G.t*14|0)+i,880+Math.cos(G.t*1.4+i*1.3)*(90+i*14),96+Math.sin(G.t*2.1+i)*22,Math.sin(G.t*1.4+i*1.3)>0)};
  const tr=triggers([{x:130,fn:()=>{if(open<1)cut(async()=>{Cam.zt=.7;Cam.focus={x:700,y:0};await wait(2);await say(giantAt(1040,50),'Се дарвозаи пир. Усто ба сангаш тартибро навиштааст.','v_giant');Cam.zt=1;Cam.focus=null})}}]);
  z.update=()=>{ambient([['pass',.5],['water',open?clamp(.25+open*.22,0,.85):.14],['river',open>2?.6:0],['rain',0]]);tr();
    if(z.pz){z.pz-=G.dt;if(z.pz<=0){z.pz=0;if(typeof P.pose==='function')P.pose=null}}
    if(z.pull&&open===2){z.pull+=G.dt;lift_[2]=Math.min(.35,(z.pull-1)*.2);Cam.shake=.08;if(z.pull>2.6){z.pull=0;P.pose=null;opened(2)}}else if(open===2&&!P.lock)lift_[2]=0;
    if(open===2&&!helped&&!P.lock&&!dlg&&!z.res){z.res=1;pawn.t=-1;cut(rescue)}
    if(near(GX[1]+10,64)&&open<2&&free())hintAt('circle',GX[1]+32,170,'Ангуштро давр занон гардон');
    if(open<3&&P.x>1420){P.x=1420;if(!z.s){z.s=1;think('Аввал ҳар се дарвозаро мекушоям.')}}else if(P.x<1390)z.s=0;
    for(const c of [150,560,960,1320])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c);
    exitAt(1870)};
}};

/* ============ 15. the way home ============ */
LEVELS.home={init(z){
  let stone=!!flag('garden'),bloom=stone?1:0,head=Math.max(flag('head')||0,0),endT=0;
  const stop=()=>stone?z.w:1470;
  const rk=add({g:'hold',grab:true,side:1,gap:44,x:stone?1404:1486,min:1402,max:1486,r:56,when:()=>!stone&&head>=1460,draw(){img('rock2',rk.x,236,{k:1.25})},
    moved(){if(rk.x<=1410){grab=null;Snd.loop('drag',0,'fx',.05);stone=true;setFlag('garden');Snd.play('thud',.8);Snd.play('splash',.8);thanks()}},
    update(){if(!stone&&head>=1460&&Math.abs(P.x-rk.x-44)<70&&!P.lock&&!dlg){if(grab)hintPad('left','Сангро аз роҳи ҷӯй дур каш');else hintAt('hold',rk.x,200,'Нигоҳ дор ва ба чап каш')}}});
  async function thanks(){await cut(async()=>{await wait(1.2);bloom=.01;Snd.play('good',1);sparkle(1620,150,46,'#ffd0e8');await wait(2);await say({x:1590,y:150},'Дарахти ман! Ду сол боз гул накарда буд. Раҳмат, бачам.','v_old');await say(me,'Ҷӯй аз пеши боғи шумо мегузарад. Танҳо як санг роҳашро баста буд.')})}
  const BX=2310;
  z.behind=()=>{};
  add({draw(){ /* the old man's apricot that wakes with the water */
    line(1620,230,1616,176,8,'#5c3c2c');for(const [dx,dy] of [[-30,-66],[26,-70],[-8,-92],[36,-46],[-38,-42]]){line(1617,184,1620+dx*.8,228+dy*.9,3.4,'#5c3c2c');if(bloom>0){const r=Math.min(1,bloom);for(let i=0;i<22;i++)disc(1620+dx+Math.cos(i*2.4)*((i%5)*4+3)*r,228+dy+Math.sin(i*2.4)*((i%4)*3.4+2)*r,2.6*r,['#ffd8e8','#fff4f8','#f0a8c8','#7cac4c'][i%4])}}}});
  add({draw(){spr('donkey','idle',G.t*5|0,560,226);spr('woman','happy',G.t*5|0,630,227,P.x<630);spr('man','child',G.t*(head>960?9:4)|0,970,227-(head>960?Math.abs(Math.sin(G.t*6))*5:0),false);spr('man','boy',G.t*(head>960?9:4)|0,1030,227-(head>960?Math.abs(Math.sin(G.t*6+2))*5:0),true);
    spr('man','idle',G.t*4|0,1588,227,P.x<1588);
    for(let i=0;i<46;i++)disc(2250+(i*37)%150,229+(i*13)%7,5+i%3,['#4c6c34','#6c8c3c','#88a448'][i%3]);box(2284,214,74,7,'#8a5c38');box(2284,214,74,2,'#c8945c');box(2290,221,6,10,'#5c3c24');box(2346,221,6,10,'#5c3c24');
    spr('bobo','idle',G.t*5|0,BX+26,227,P.x<BX+26)}});
  z.over=()=>{ /* the ariq runs beside the road, the water leading the way home */
    const x0=Math.max(0,Cam.x-10),x1=Math.min(head,Cam.x+W/Cam.z+10);box(x0,243,W/Cam.z+30,11,'#4c3428');box(x0,242,W/Cam.z+30,2,'#8c6c4c');
    if(x1>x0){box(x0,245,x1-x0,8,'rgba(52,160,200,.95)');for(let x=Math.floor(x0/13)*13;x<x1-8;x+=13)box(x+(G.t*40)%13,246+(x%3),6,1.3,'#e0f8ff');if(head<stop())for(let i=0;i<2;i++)parts.push({x:x1,y:247,vx:rnd(0,40),vy:rnd(-50,-10),g:200,life:.4,c:'#d8f8ff',r:rnd(1,2)})}
    birdFriend()};
  z.screen=()=>{if(!endT)return;const t=G.t-endT,a=clamp(t/1.5,0,1);cx.save();cx.fillStyle=`rgba(10,8,20,${a*.9})`;cx.fillRect(0,0,W*SC,540);cx.textAlign='center';cx.textBaseline='middle';
    if(t<13){cx.globalAlpha=clamp(Math.min(t-1,13-t),0,1);cx.fillStyle='#ffe4a8';cx.font=FONT(32);cx.fillText('Дафтари некиҳо',W,52);const L=deeds();cx.font=FONT(18);L.forEach((d,i)=>{cx.globalAlpha=clamp(Math.min(t-1.2-i*.45,13-t),0,1);cx.fillStyle='#fff4dc';cx.fillText('✦ '+d,W,100+i*Math.min(34,390/L.length))})}
    else{const b=clamp((t-13)/1.5,0,1);cx.globalAlpha=b;cx.fillStyle='#ffe4a8';cx.font=FONT(38);cx.fillText('Қисми якум ба охир расид',W,200);cx.fillStyle='#d8ccd8';cx.font=FONT(21);cx.fillText('Эпизоди дуюм: «Номаи шаҳри хомӯш» — ба зудӣ',W,276);cx.fillText('Ҷӯйи бобо',W,340)}cx.restore()};
  async function reunion(){await cut(async()=>{head=z.w;await walkHero(BX-30);P.face=1;await wait(.6);await say({x:BX+26,y:140},'Ёвар… Писарам! Пагоҳӣ садои об шунидаму фаҳмидам: меоӣ.','v_old');P.pose='kneel';await wait(.8);await say(me,'Бобоҷон, сарчашмаро ёфтам. Нигаҳбонаш бад набуд — танҳо монда буд.');await say({x:BX+26,y:140},'Бисёр касро танҳо аз он бад мепиндоранд, ки сухани ӯро нашунидаанд.','v_old');await say(me,'Ва онҳое, ки дар роҳ ёрӣ додам, маро танҳо нагузоштанд.');await say({x:BX+26,y:140},'Умри мо кӯтоҳ аст, писарам. Обе, ки ту кушодӣ, баъди ману ту низ равон мемонад.','v_old');P.pose='sit';Snd.play('purr',1);await catGo(BX-58,false);Cat.pose='sit';await wait(2);
    await say({x:BX+26,y:140},'Дирӯз мусофире нома овард. Дар шаҳре дур… ҳама хомӯш шудаанд.','v_old');await catSay('Мяв?');await say(me,'Пагоҳ дар ин бора гап мезанем, бобоҷон. Имрӯз бо шумо менишинам.');await wait(1);setFlag('done');setFlag('part2');endT=G.t;Snd.play('good',.9);await wait(21);G.onEnd&&G.onEnd()})}
  const tr=triggers([{x:130,fn:()=>cut(async()=>{await say(me,'Деҳаи мо! Об аз паси ман… не, пеш аз ман меравад.')})},
    {x:500,fn:()=>cut(async()=>{await say({x:630,y:165},flag('cart')==='done'?'Ту аробаамро аз лой баровардӣ. Имрӯз харам аз ҷӯйи ту об нӯшид!':'Об омад! Харам баъди бисёр рӯз сер об нӯшид.','v_woman')})},
    {x:920,fn:()=>cut(async()=>{Snd.play('splash2',.8);await say({x:1000,y:175},'Об! Об! Акаҷон, бингар, чӣ хел хунук!','v_child')})},
    {x:1340,fn:()=>{if(!stone)cut(async()=>{await say({x:1590,y:150},'Ба ҳама об расид, ба боғи ман не…','v_old');await say(me,'Бибинам, чӣ роҳашро гирифтааст.')})}}]);
  const sh=[{every:6,n:'chirp',v:.35},{every:9,n:'chirp2',v:.25},{every:23,n:'bray',v:.18}];
  z.update=()=>{ambient([['grove',.8],['water',head>P.x-200?.4:0],['river',0],['pass',0]]);oneShots(sh);tr();
    head=Math.min(stop(),Math.max(head,Math.min(P.x+170,head+150*G.dt)));if(bloom>0&&bloom<1)bloom=Math.min(1,bloom+G.dt*.5);
    if(!stone&&P.x>1720){P.x=1720;if(!z.s){z.s=1;think('Боғи он мӯйсафед ташна монд.')}}else if(P.x<1690)z.s=0;
    if(stone&&P.x>2140&&!z.fin&&free()){z.fin=1;reunion()}
    if(P.x>2250)P.x=Math.min(P.x,z.fin?P.x:2250);
    for(const c of [130,760,1200,1880])if(Math.abs(P.x-c)<6&&P.st==='walk')checkpoint(c)};
},start(z){}};
/* what the traveller has done, told back to him */
function deeds(){const F=(G.slot&&G.slot.flags)||{};return[[F.bird,'Чӯҷаро ба лонааш баргардондӣ'],[F.cart==='done','Аробаи занро аз лой баровардӣ'],[F.fox,'Луқмаатро бо тӯлаи гурусна тақсим кардӣ'],[F.bridge,'Бо устои кӯҳӣ барои мардум пул гузоштӣ'],[F.calm,'Махлуқи ботлоқро аз дард халос кардӣ'],[F.leaf,'Дар кори дарахти пир ёрӣ додӣ'],[F.turtle,'Сангпуштро аз банд раҳоӣ додӣ'],[F.tree,'Дар лаби чашма ниҳол шинондӣ'],[F.ear,'Сухани нигаҳбонро шунидӣ ва ӯро ҳам шунавонидӣ'],[F.gates,'Бо сабр оби кӯлро кушодӣ'],[F.garden,'Ба боғи мӯйсафед об расондӣ']].filter(d=>d[0]).map(d=>d[1])}
