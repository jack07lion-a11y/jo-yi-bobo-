'use strict';
/* menu, three save slots, settings, about, the one button in the corner */
let state='load', paused=false, rot=false, box_={x:0,y:0,w:1,h:1};
const stage=$('#stage'), ui=$('#ui');
cv=$('#cv'); cx=cv.getContext('2d');
function layout(){const iw=innerWidth,ih=innerHeight;rot=ih>iw;const sw=rot?ih:iw,sh=rot?iw:ih;
  stage.style.width=sw+'px';stage.style.height=sh+'px';stage.style.transform=rot?`translateX(${iw}px) rotate(90deg)`:'none';
  stage.style.setProperty('--u',(sh/100)+'px');
  W=clamp(Math.round(H*sw/sh),400,640);if(cv.width!==W*SC){cv.width=W*SC;cv.height=H*SC}
  const k=Math.min(sw/W,sh/H);box_={w:W*k,h:H*k,x:(sw-W*k)/2,y:(sh-H*k)/2};
  Object.assign(cv.style,{width:box_.w+'px',height:box_.h+'px',left:box_.x+'px',top:box_.y+'px'})}
addEventListener('resize',layout);layout();
function mapPt(e){let x=e.clientX,y=e.clientY;if(rot){const t=x;x=y;y=innerWidth-t}return[(x-box_.x)/box_.w*W,(y-box_.y)/box_.h*H]}
function goFull(){try{const d=document.documentElement;if(!document.fullscreenElement&&d.requestFullscreen&&matchMedia('(pointer:coarse)').matches)d.requestFullscreen().then(()=>screen.orientation&&screen.orientation.lock&&screen.orientation.lock('landscape').catch(()=>{})).catch(()=>{})}catch(e){}}
const el=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!==undefined)e.textContent=T(text);return e};
function btn(text,fn,cls){const b=el('button',cls,text);b.onclick=()=>{Snd.init();Snd.play('page',.5);fn()};return b}
function screen_(cls){ui.innerHTML='';const s=el('div','scr '+(cls||''));ui.appendChild(s);return s}
/* ---------- main menu ---------- */
const slots=()=>Save.data.slots;
const lastSlot=()=>{let b=-1;slots().forEach((s,i)=>{if(s&&(b<0||s.updated>slots()[b].updated))b=i});return b};
function menu(){state='menu';paused=false;Save.purge();const s=screen_('main');s.appendChild(el('h1','', 'Ҷӯйи бобо'));
  const i=lastSlot();if(i>=0)s.appendChild(btn('Идомаи бозӣ',()=>play(i),'first'));
  s.appendChild(btn('Бозии нав',slotScreen,i<0?'first':''));s.appendChild(btn(EP2.title,ep2Screen,''));s.appendChild(btn('Танзимот',()=>settings(menu)));s.appendChild(btn('Дар бораи мо',about))}
const fmtTime=s=>{const m=Math.floor((s.time||0)/60);return m<1?'Нав оғоз шуд':'Вақти бозӣ: '+m+' дақиқа'};
const fmtDate=t=>{const d=new Date(t);return String(d.getDate()).padStart(2,'0')+'.'+String(d.getMonth()+1).padStart(2,'0')+'.'+d.getFullYear()};
function slotScreen(){state='slots';Save.purge();const s=screen_('dim');s.appendChild(el('h2','','Ҷойҳои нигоҳдорӣ'));const row=el('div','row');s.appendChild(row);
  slots().forEach((sl,i)=>{const c=el('div','slot');c.appendChild(el('b','',['Ҷойи якум','Ҷойи дуюм','Ҷойи сеюм'][i]));
    if(!sl){c.appendChild(el('small','','Холӣ'));c.appendChild(btn('Оғоз кун',()=>newGame(i),'first'))}
    else{const info=el('small','',fmtTime(sl)+' · '+fmtDate(sl.updated));c.appendChild(info);
      if(sl.flags.done)info.textContent+=sl.flags.part2?' · То охир расид':' · Давомаш омад!';
      if(sl.deleteAt){const left=Math.max(1,Math.ceil((sl.deleteAt-Date.now())/DAY));const w=el('small','warn','Баъди '+left+' рӯз нест мешавад. То он вақт бозӣ кардан мумкин.');c.appendChild(w)}
      c.appendChild(btn('Идома',()=>play(i),'first'));
      if(sl.deleteAt)c.appendChild(btn('Баргардондан',()=>{delete sl.deleteAt;sl.changed=Date.now();Save.commit();slotScreen()},'back'));
      else c.appendChild(btn('Нест кардан',()=>askDelete(i),'del'))}
    row.appendChild(c)});
  s.appendChild(btn('Бозгашт',menu,'plain'))}
function ep2Screen(){state='slots';Save.purge();const s=screen_('dim');s.appendChild(el('h2','',EP2.title));s.appendChild(el('p','',EP2.pick));const row=el('div','row');s.appendChild(row);
  slots().forEach((sl,i)=>{const c=el('div','slot');c.appendChild(el('b','',['Ҷойи якум','Ҷойи дуюм','Ҷойи сеюм'][i]));c.appendChild(el('small','',sl?fmtTime(sl)+' · '+fmtDate(sl.updated):'Холӣ'));c.appendChild(btn(EP2.start,()=>startEp2(i),'first'));row.appendChild(c)});
  s.appendChild(btn('Бозгашт',menu,'plain'))}
function startEp2(i){goFull();Snd.init();let s=slots()[i];if(s&&s.zone&&s.zone[0]==='e'&&s.flags.ep2)return play(i);if(!s)s=slots()[i]={zone:'e1',flags:{},time:0,updated:Date.now()};s.flags.ep2=1;s.zone='e1';delete s.x;delete s.deleteAt;Save.commit();intro(()=>start(i),'t4','trailer4.mp4')}
function askDelete(i){const s=screen_('dim'),c=el('div','card');s.appendChild(c);c.appendChild(el('b','','Ту аллакай ин бозиро бозӣ кардаӣ.'));
  c.appendChild(el('p','','Ҳозир нест карда намешавад. Агар тасдиқ кунӣ, тахминан баъди 10 рӯз нест мешавад. То он рӯз метавонӣ бозӣ кунӣ ё онро баргардонӣ.'));
  const r=el('div','row');c.appendChild(r);r.appendChild(btn('Не, нигоҳ дор',slotScreen,'first'));
  r.appendChild(btn('Баъди 10 рӯз нест кун',()=>{slots()[i].deleteAt=Date.now()+10*DAY;slots()[i].changed=Date.now();Save.commit();slotScreen()},'del'))}
/* ---------- settings, guide, about ---------- */
function settings(back,inGame){const s=screen_('dim'),c=el('div','card');s.appendChild(c);c.appendChild(el('h2','','Танзимот'));
  const lr=el('div','row');lr.appendChild(el('b','',UI('lang')+':'));for(const [code,nm] of LANGS)lr.appendChild(btn(nm,()=>{Save.data.set.lang=code;setLang(code);Save.commit();settings(back,inGame)},code===LANG?'first':'plain'));c.appendChild(lr);
  for(const [k,name] of [['nature','Садои табиат'],['fx','Садои қадам ва мавҷудот'],['music','Мусиқӣ']]){const l=el('label','',name),r=el('input');r.type='range';r.min=0;r.max=100;r.value=Math.round(Save.data.set[k]*100);
    r.oninput=()=>{Save.data.set[k]=r.value/100;Snd.setVol(k,r.value/100)};r.onchange=()=>{Save.commit();if(k==='fx'){Snd.init();Snd.play('meow',.8)}};
    if(rot){r.addEventListener('pointerdown',e=>slide(e,r));r.addEventListener('pointermove',e=>{if(e.buttons)slide(e,r)});r.style.pointerEvents='auto'}
    l.appendChild(r);c.appendChild(l)}
  const note=el('p','','Дар ин нусха мусиқӣ ҳанӯз нест — танҳо садои табиат.');note.style.cssText='opacity:.7;font-size:.85em';c.appendChild(note);
  const row=el('div','row');c.appendChild(row);row.appendChild(btn('Тарзи идора',()=>guide(()=>settings(back,inGame)),'plain'));if(inGame)row.appendChild(btn('Дафтари некиҳо',()=>journal(()=>settings(back,inGame)),'plain'));
  row.appendChild(btn(inGame?'Идомаи бозӣ':'Бозгашт',back,'first'));if(inGame)row.appendChild(btn('Ба меню баромадан',toMenu,'plain'))}
function slide(e,r){e.preventDefault();const b=r.getBoundingClientRect();r.value=Math.round(clamp((e.clientY-b.top)/b.height,0,1)*100);r.oninput();clearTimeout(r.t);r.t=setTimeout(()=>r.onchange(),300)}
function journal(back){const s=screen_('dim'),c=el('div','card');s.appendChild(c);c.appendChild(el('h2','','Дафтари некиҳо'));const L=deeds();
  if(!L.length)c.appendChild(el('p','','Ҳоло холӣ аст. Дар роҳ ба ҳар кӣ ёрӣ диҳӣ, ин ҷо навишта мешавад.'));for(const d of L)c.appendChild(el('p','','✦ '+d));
  c.appendChild(btn('Бозгашт',back,'first'))}
function guide(back){const s=screen_('dim'),c=el('div','card');s.appendChild(c);c.appendChild(el('h2','','Тарзи идора'));
  for(const [a,b] of [['Маҳкам шудан','вақте замин меларзад, ангуштро беҳаракат нигоҳ дор.'],['Роҳ рафтан','ангуштро ба экран гузор ва ба чап ё рост каш. Дуртар кашӣ — медавад.'],['Ҷаҳидан ва баромадан','ба боло каш. Назди чуқурӣ, харсанг ё нардбон худаш дуруст меҷаҳад.'],['Хам шудан','ба поён каш.'],['Тела додан ва кашидан','назди чиз ангуштро нигоҳ дор, баъд ба чап ё рост каш.'],['Гирифтан ва истифода','кӯтоҳ ламс кун.'],['Ёрии мушак','мушакро ламс кун.'],['Ҳаракатҳои махсус','соиш (чапу рост), давр задан, нигоҳ доштан — дар лаҳзааш даст нишон дода мешавад.'],['Шиноварӣ','ангуштро ба ҳар сӯ каш.']]){const p=el('p');p.appendChild(el('b','',a+': '));p.appendChild(document.createTextNode(b));c.appendChild(p)}
  c.appendChild(btn('Фаҳмидам',back,'first'))}
function about(){const s=screen_('dim'),c=el('div','card');s.appendChild(c);c.appendChild(el('h2','','Дар бораи мо'));
  for(const [a,b] of [['Офаранда','Ҷасурбек. Ғоя, сюжет ва роҳбарии бозӣ аз ӯст. Бозӣ бо ёрии Claude сохта мешавад.'],['Дар бораи бозӣ','саёҳати пикселӣ дар бораи некӣ, сабр ва ҳамроҳӣ.'],['Сюжет','Ҷӯйи деҳа хушк шуд. Ёвар бо мушаки зиракаш аз паи маҷрои холӣ ба роҳ мебарояд, то бифаҳмад, ки обро чӣ бастааст.'],['Ҳолат','Эпизоди якум пурра шуд: роҳ ба сарчашма ва «Нигаҳбони хоб» — тӯфон, деви кӯҳ, тӯғони пир ва бозгашт ба хона. Эпизоди дуюм дар роҳ аст.']]){const p=el('p');p.appendChild(el('b','',T(a)+': '));p.appendChild(document.createTextNode(T(b)));c.appendChild(p)}
  const r=el('div','row');c.appendChild(r);r.appendChild(btn(UI('legal'),legal,'plain'));r.appendChild(btn('Бозгашт',menu,'first'))}
function legal(){const s=screen_('dim'),c=el('div','card');s.appendChild(c);c.appendChild(el('h2','',UI('legal')));
  for(const [a,b] of LT().legal){const p=el('p');const h=el('b');h.textContent=a+'. ';p.appendChild(h);p.appendChild(document.createTextNode(b));c.appendChild(p)}
  c.appendChild(btn('Бозгашт',about,'first'))}
/* ---------- playing ---------- */
const GEAR='<svg viewBox="0 0 24 24"><path d="M10.3 2h3.4l.5 2.6 1.6.7 2.2-1.5 2.4 2.4-1.5 2.2.7 1.6 2.6.5v3.4l-2.6.5-.7 1.6 1.5 2.2-2.4 2.4-2.2-1.5-1.6.7-.5 2.6h-3.4l-.5-2.6-1.6-.7-2.2 1.5-2.4-2.4 1.5-2.2-.7-1.6L2 13.9v-3.4L4.600 10l.7-1.600L3.800 6.200l2.4-2.400 2.2 1.500 1.400-.700zM12 8.600a3.400 3.400 0 100 6.8 3.400 3.400 0 000-6.800z"/></svg>';
function hud(){ui.innerHTML='';const g=el('button');g.id='gear';g.setAttribute('aria-label',T('Танзимот'));g.innerHTML=GEAR;
  g.onclick=()=>{Snd.play('page',.5);paused=true;In.drop();letGo();Snd.quiet();settings(resume,true)};ui.appendChild(g)}
function letGo(){if(grab){const o=grab.o;grab=null;if(o.sol)o.sol.off=false;o.drop&&o.drop(o)}if(Z&&Z.holding){const o=Z.holding.o;Z.holding=null;o.end&&o.end(o)}}
function resume(){paused=false;In.drop();hud()}
function toMenu(){persist();Snd.quiet();state='menu';paused=false;G.slot=null;menu()}
G.toMenu=toMenu;
function start(i){state='game';paused=false;G.slotIndex=i;G.slot=slots()[i];hud();const z=G.slot.zone||'road';G.t=G.t||0;enterZone(z,G.slot.x||0)}
function play(i){goFull();Snd.init();const s=slots()[i];if(!s)return newGame(i);if(s.flags.done&&!s.flags.ep2){if(!s.flags.part2){delete s.flags.done;s.flags.part2=1;s.zone='storm'}else{s.flags={introSeen:1};s.zone='road'}delete s.x}start(i)}
function newGame(i){goFull();Snd.init();slots()[i]={zone:'road',flags:{},time:0,updated:Date.now()};Save.commit();intro(()=>start(i))}
function intro(done,key='t1',file='trailer1.mp4'){state='intro';Snd.quiet();ui.innerHTML='';const v=el('video');v.id='vid';v.src='a/'+file;v.playsInline=true;v.setAttribute('playsinline','');v.preload='auto';v.volume=clamp(Save.data.set.fx,0,1);
  const cap=el('div','cap');cap.id='cap';const tl=el('div','ttl');tl.id='ttl';
  let over=false;const end=()=>{if(over)return;over=true;clearInterval(iv);v.pause();done()};v.onended=end;v.onerror=end;ui.appendChild(v);ui.appendChild(cap);ui.appendChild(tl);
  const cues=CUES[key]||[],ttl=TITLES[key];let shown=null;
  const iv=setInterval(()=>{const t=v.currentTime;let c=cues.find(q=>t>=q[0]&&t<q[1]);const k=c?CT(c[2]):'';if(k!==shown){shown=k;cap.textContent=k;cap.style.opacity=k?1:0}
    if(ttl&&t>=ttl.at&&!tl.firstChild){tl.appendChild(el('h1','',ttl.main?CT(ttl.main):T('Ҷӯйи бобо')));tl.appendChild(el('p','',CT(ttl.sub)));tl.classList.add('on')}},100);
  let skip=null;v.onclick=()=>{if(v.paused){v.play();return}if(skip)return;skip=btn('Гузаштан',end,'plain');skip.id='skip';ui.appendChild(skip);setTimeout(()=>{if(skip){skip.remove();skip=null}},3200)};
  const p=v.play();if(p)p.catch(()=>{v.muted=true;v.play().catch(end)})}
G.onEnd2=()=>{const s=G.slot;if(s){s.zone='e1';delete s.x;for(const k of ['bellFixed','shard','well','camel','fennec','salt','chorus','ep2end'])delete s.flags[k]}persist();Snd.quiet();intro(()=>menu(),'t5','trailer5.mp4')};
G.onEnd=()=>{persist();Snd.quiet();intro(()=>intro(()=>{persist();menu()},'t3','trailer3.mp4'),'t2','trailer2.mp4')};
G.onSave=()=>{if(state==='menu')menu();else if(state==='slots')slotScreen()};
/* ---------- the living picture behind the menu ---------- */
function menuArt(dt){G.t+=dt;cx.imageSmoothingEnabled=false;const g=cx.createLinearGradient(0,0,0,540);g.addColorStop(0,'#40549c');g.addColorStop(.55,'#d894a0');g.addColorStop(.85,'#ffc884');cx.fillStyle=g;cx.fillRect(0,0,W*SC,540);
  for(let i=0;i<5;i++){const im=IMG['cloud'+i];const x=((i*263+G.t*(5+i))%(W+260))-150;cx.drawImage(im,x*SC,(18+(i*37)%80)*2,im.width*2,im.height*2)}
  for(const [n,sp] of [['m1',1.5],['m2',3],['f1',6],['forest',11]]){const im=IMG[n],tw=im.width*2,off=G.t*sp+200;let i=Math.floor(off/tw);for(let x=i*tw-off;x<W*SC;x+=tw,i++){if(i&1){cx.save();cx.translate(x+tw,540-im.height*2);cx.scale(-1,1);cx.drawImage(im,0,0,tw+1,im.height*2);cx.restore()}else cx.drawImage(im,x,540-im.height*2,tw+1,im.height*2)}}
  cx.drawImage(IMG.g_road,0,200,Math.min(520,W),70,0,452-56,Math.min(520,W)*2,140);if(W>520)cx.drawImage(IMG.g_road,0,200,W-520,70,1040,396,(W-520)*2,140);
  Cam.x=0;Cam.y=0;Cam.z=1;const hx=W*.72;spr('hero','sit',G.t*3|0,hx,232,true);spr('cat','sit',G.t*5|0,hx-44,232,false)}
/* ---------- loop ---------- */
let last=performance.now();
function frame(now){const dt=Math.min(.05,(now-last)/1000);last=now;
  if(state==='game'){if(!paused){step(dt);render(dt)}}else if(state==='menu'||state==='slots'){menuArt(dt);Snd.loop('forest',.5);Snd.loop('water',.12)}
  requestAnimationFrame(frame)}
document.addEventListener('visibilitychange',()=>{if(!Snd.ctx)return;if(document.hidden){Snd.ctx.suspend();if(state==='game'&&G.slot)persist()}else{Snd.ctx.resume();last=performance.now()}});
addEventListener('pagehide',()=>{if(G.slot)persist()});
(async()=>{Save.init();setLang(Save.data.set.lang||'tg');Object.assign(Snd.vol,Save.data.set);
  await loadAll(p=>{const i=$('#bar i');if(i)i.style.width=(p*100)+'%'});
  Promise.resolve(Save.ready).then(()=>{Object.assign(Snd.vol,Save.data.set);setLang(Save.data.set.lang||'tg');if(state==='menu')menu()});
  if(window.claude&&window.claude.use){const t=$('#load');if(t)t.firstChild.textContent=T('Бозии ту кушода мешавад…');await Promise.race([Save.ready,new Promise(r=>setTimeout(r,7000))]);Object.assign(Snd.vol,Save.data.set)}
  In.init(cv,mapPt);
  menu();requestAnimationFrame(frame)})();
