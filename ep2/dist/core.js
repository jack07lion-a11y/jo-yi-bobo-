'use strict';
/* assets, sound, saves, touch */
const G={t:0,dt:0};
const $=s=>document.querySelector(s);
const clamp=(v,a,b)=>v<a?a:v>b?b:v, lerp=(a,b,u)=>a+(b-a)*clamp(u,0,1), ease=u=>{u=clamp(u,0,1);return u*u*(3-2*u)};
const IMG={}; let DATA=null, PACK={img:{},snd:{}};
function loadImg(n){return new Promise(r=>{const i=new Image();i.onload=()=>{IMG[n]=i;r()};i.onerror=()=>{console.error('img',n);r()};i.src=PACK.img[n]?'data:image/png;base64,'+PACK.img[n]:'a/'+n+'.png'})}
/* one-time download with real progress (0 → 100 %), kept in the browser cache so later starts need no network */
const DL={total:0,done:0,cache:null,vids:{},ver:'v1',cb:()=>{}};
const IDBS={db:null,open(){return new Promise(r=>{try{const q=indexedDB.open('joyi-dl',1);q.onupgradeneeded=()=>q.result.createObjectStore('f');q.onsuccess=()=>{this.db=q.result;r(true)};q.onerror=()=>r(false)}catch(e){r(false)}})},
 get(k){return new Promise(r=>{try{const q=this.db.transaction('f').objectStore('f').get(DL.ver+'|'+k);q.onsuccess=()=>r(q.result||null);q.onerror=()=>r(null)}catch(e){r(null)}})},
 put(k,b){return new Promise(r=>{try{const q=this.db.transaction('f','readwrite').objectStore('f').put(b,DL.ver+'|'+k);q.onsuccess=()=>r(true);q.onerror=()=>r(false)}catch(e){r(false)}})},
 purge(){return new Promise(r=>{try{const st=this.db.transaction('f','readwrite').objectStore('f');const q=st.openCursor();q.onsuccess=()=>{const c=q.result;if(c){if(!String(c.key).startsWith(DL.ver+'|'))c.delete();c.continue()}else r()};q.onerror=()=>r()}catch(e){r()}})}};
async function dlOpen(){try{DL.cache=await caches.open('joyi-'+DL.ver);for(const k of await caches.keys())if(k.startsWith('joyi-')&&k!=='joyi-'+DL.ver)await caches.delete(k)}catch(e){DL.cache=null}if(!DL.cache&&await IDBS.open()){DL.idb=true;await IDBS.purge()}}
async function dlGet(url,size){
  if(DL.cache){try{const m=await DL.cache.match(url);if(m){DL.done+=size;DL.cb();return m}}catch(e){}}
  if(DL.idb){const b=await IDBS.get(url);if(b){DL.done+=size;DL.cb();return new Response(b,{headers:{'content-type':b.type}})}}
  const r=await fetch(url);if(!r.ok)throw new Error(url);const type=r.headers.get('content-type')||'';const parts=[];let got=0;
  if(r.body&&r.body.getReader){const rd=r.body.getReader();for(;;){const {done,value}=await rd.read();if(done)break;parts.push(value);got+=value.length;DL.done+=value.length;DL.cb()}}
  else{const b=await r.arrayBuffer();parts.push(new Uint8Array(b));got=b.byteLength;DL.done+=got;DL.cb()}
  if(got<size){DL.done+=size-got;DL.cb()}
  const blob=new Blob(parts,{type});if(DL.cache){try{await DL.cache.put(url,new Response(blob,{headers:{'content-type':type}}))}catch(e){}}if(DL.idb)await IDBS.put(url,blob);
  return new Response(blob,{headers:{'content-type':type}})}
async function dlAll(progress){
  let man={};try{man=await (await fetch('manifest.json',{cache:'no-cache'})).json();try{localStorage.setItem('joyi-man',JSON.stringify(man))}catch(e){}}catch(e){try{man=JSON.parse(localStorage.getItem('joyi-man')||'{}')}catch(e2){}}
  const files=['data.json','img.json','snd.json'].concat(Object.keys(man).filter(k=>k.endsWith('.mp4')));
  DL.ver=man._v||'v1';DL.total=files.reduce((s,f)=>s+(man[f]||1e5),0);await dlOpen();
  DL.cb=()=>progress(Math.min(.97,DL.done/DL.total));
  const first=DL.idb?!(await IDBS.get('img.json')):(!DL.cache||!(await DL.cache.match('img.json')));const note=$('#loadnote');if(note&&first)note.textContent='Бозӣ як бор боргирӣ мешавад ('+Math.round(DL.total/1048576)+' МБ), баъд бе интернет кор мекунад.';
  const res={};for(const f of files)res[f]=await dlGet(f,man[f]||1e5);
  for(const f of files)if(f.endsWith('.mp4'))DL.vids[f]=URL.createObjectURL(await res[f].blob());
  return res}
async function pack(k){try{if(DL.res&&DL.res[k+'.json'])PACK[k]=await DL.res[k+'.json'].json();else{const r=await fetch(k+'.json');if(r.ok)PACK[k]=await r.json()}}catch(e){}}
function soundBytes(n){const s=PACK.snd[n];if(!s)return fetch('a/snd/'+n+'.mp3').then(r=>r.arrayBuffer());const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return Promise.resolve(u.buffer)}
async function loadAll(progress){
  try{DL.res=await dlAll(progress)}catch(e){DL.res=null}
  DATA=DL.res&&DL.res['data.json']?await DL.res['data.json'].json():await (await fetch('data.json')).json();progress(.98);await Promise.all([pack('img'),pack('snd')]);progress(1);
  const names=Object.keys(DATA.sprites).concat(
   ['log','plank','rock0','rock1','rock2','stick','apple','boughs','nest','slab','rocks3','gravestone','mound','shroud','spade','lamp','rope','pouch','loaf','lantern','seed','fruit','mill','hut1','hut2','treegiant','sundial','alchtable','statue0','statue1','statue2','statue3','gowl0','gowl1','mural0','mural1','mural2','wheel2','raingiant',
    'm1','m2','f1','front','cloud0','cloud1','cloud2','cloud3','cloud4','cloud5','forest','forest2','spires','spires2','hills','swamp','swamp2','cave1','cave2','dunes1','dunes2','dunes3','ruin1','ruin2','vfar1','vfar2','cwall1','cwall2','gmist']);
  for(const z in DATA.zones) names.push('g_'+z,'d_'+z);
  const u=[...new Set(names)]; let k=0;
  await Promise.all(u.map(n=>loadImg(n).then(()=>progress(.98+.02*(++k/u.length)))));
}
/* ---------- sound ---------- */
const Snd={ctx:null,buf:{},loops:{},vol:{nature:.9,fx:.9,music:.7},
  init(){ if(this.ctx){this.ctx.resume();return} const C=window.AudioContext||window.webkitAudioContext; if(!C)return; this.ctx=new C();
    this.bus={}; for(const k of ['nature','fx','music']){const g=this.ctx.createGain();g.gain.value=this.vol[k];g.connect(this.ctx.destination);this.bus[k]=g}
    this.muffle=this.ctx.createBiquadFilter();this.muffle.type='lowpass';this.muffle.frequency.value=20000;this.bus.fx.disconnect();this.bus.fx.connect(this.muffle);this.muffle.connect(this.ctx.destination);
    this.ctx.resume(); },
  setVol(k,v){this.vol[k]=v;if(this.bus)this.bus[k].gain.value=v},
  get(n){ if(!this.ctx)return Promise.resolve(null); if(!this.buf[n]) this.buf[n]=soundBytes(n).then(a=>new Promise((ok,no)=>this.ctx.decodeAudioData(a,ok,no))).catch(e=>{console.warn(n,e);return null}); return this.buf[n]},
  play(n,v=1,rate=1,pan=0){ this.get(n).then(b=>{ if(!b)return; const s=this.ctx.createBufferSource();s.buffer=b;s.playbackRate.value=rate; const g=this.ctx.createGain();g.gain.value=v; s.connect(g); let o=g; if(pan&&this.ctx.createStereoPanner){const p=this.ctx.createStereoPanner();p.pan.value=clamp(pan,-1,1);g.connect(p);o=p} o.connect(this.bus.fx); s.start()})},
  /* a looping bed whose loudness the game steers */
  loop(n,v,bus='nature',tau=.7){ if(!this.ctx)return; let L=this.loops[n];
    if(!L){ if(v<=0)return; L=this.loops[n]={g:this.ctx.createGain(),v:0}; L.g.gain.value=0; L.g.connect(this.bus[bus]); this.get(n).then(b=>{if(!b)return;const s=this.ctx.createBufferSource();s.buffer=b;s.loop=true;s.loopStart=.03;s.loopEnd=b.duration-.03;s.connect(L.g);s.start();L.s=s}) }
    if(Math.abs(L.v-v)>.004){L.v=v;L.g.gain.setTargetAtTime(v,this.ctx.currentTime,tau)} },
  quiet(){for(const n in this.loops)this.loop(n,0,'nature',.3)}
};
/* ---------- saves: three slots, kept in the account and on the phone ---------- */
const DAY=864e5, KEY='joyi-bobo-ep2-save-v1';
const Save={data:{slots:[null,null,null],set:{nature:.9,fx:.9,music:.7},at:0},doc:null,busy:false,again:false,
  local(){try{const v=JSON.parse(localStorage.getItem(KEY));if(v&&v.slots)return v}catch(e){}return null},
  async init(){ const l=this.local(); if(l)this.data=l; this.purge();
    this.ready=(async()=>{ try{ if(!window.claude||!window.claude.use)return; const [db,user]=await Promise.all([window.claude.use('db'),window.claude.use('user')]); if(!db||!user)return; const id=await user.id(); if(!id)return;
      const doc=db.doc('data/users/'+id+'/joyi'); const s=await doc.get(); const d=s&&s.exists?s.data():null; const r=d&&d.json?JSON.parse(d.json):null;
      this.doc=doc; if(r&&r.slots){this.merge(r);this.purge();this.localPut();if(G.onSave)G.onSave()} if(this.data.at&&(!r||r.at!==this.data.at))this.push(); }catch(e){console.warn('db',e)} })(); },
  /* each slot keeps whichever copy was played last, so a fresh phone never wipes the account */
  merge(r){const newerSet=r.at>this.data.at;this.data.slots=this.data.slots.map((a,i)=>{const b=r.slots[i];if(!a)return b;if(!b)return a;if(a===G.slot)return a;const ta=Math.max(a.updated||0,a.changed||0),tb=Math.max(b.updated||0,b.changed||0);return tb>ta?b:a});if(newerSet){this.data.set=r.set;this.data.at=r.at}},
  localPut(){try{localStorage.setItem(KEY,JSON.stringify(this.data))}catch(e){}},
  commit(){this.data.at=Date.now();this.localPut();this.push()},
  async push(){ if(!this.doc)return; if(this.busy){this.again=true;return} this.busy=true; try{await this.doc.set({json:JSON.stringify(this.data),at:this.data.at})}catch(e){console.warn('db set',e)} this.busy=false; if(this.again){this.again=false;this.push()} },
  purge(){let ch=false;this.data.slots.forEach((s,i)=>{if(s&&s.deleteAt&&Date.now()>=s.deleteAt){this.data.slots[i]=null;ch=true}});if(ch)this.localPut()}
};
/* ---------- touch: no buttons, the whole screen is the control ---------- */
const In={ps:new Map(),joy:null,x:0,y:0,q:[],keys:{},
  init(el,map){ this.map=map;
    el.addEventListener('pointerdown',e=>{e.preventDefault();Snd.init();const [x,y]=map(e);try{el.setPointerCapture(e.pointerId)}catch(_){}
      const p={id:e.pointerId,x,y,sx:x,sy:y,ax:x,ay:y,t:performance.now(),hist:[[x,y,performance.now()]],moved:0,hold:false,used:false,ang:null,circ:0,rubDir:0,rubX:x};this.ps.set(p.id,p);
      this.q.push({k:'down',p})});
    el.addEventListener('pointermove',e=>{const p=this.ps.get(e.pointerId);if(!p)return;e.preventDefault();const [x,y]=map(e),now=performance.now();const dx=x-p.x,dy=y-p.y;p.x=x;p.y=y;
      p.moved=Math.max(p.moved,Math.hypot(x-p.sx,y-p.sy)); p.hist.push([x,y,now]); while(p.hist.length>1&&now-p.hist[0][2]>220)p.hist.shift();
      if(Math.hypot(dx,dy)>1.5){const a=Math.atan2(dy,dx);if(p.ang!==null){let d=a-p.ang;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;if(Math.abs(d)<1.6){p.circ+=d;this.q.push({k:'circle',p,d})}}p.ang=a}
      if(Math.abs(x-p.rubX)>10){const s=Math.sign(x-p.rubX);if(p.rubDir&&s!==p.rubDir)this.q.push({k:'rub',p});p.rubDir=s;p.rubX=x}
      const h=p.hist[0],vx=x-h[0],vy=y-h[1];
      if(Math.abs(vy)>26&&Math.abs(vy)>Math.abs(vx)*1.15){this.q.push({k:vy<0?'up':'down_swipe',p});p.hist=[[x,y,now]];p.ay=y;p.used=true}
      this.q.push({k:'move',p,dx,dy})});
    const end=e=>{const p=this.ps.get(e.pointerId);if(!p)return;this.ps.delete(e.pointerId);const dur=performance.now()-p.t;
      if(this.joy===p)this.joy=null; this.q.push({k:'release',p}); if(!p.hold&&!p.used&&p.moved<11&&dur<420)this.q.push({k:'tap',p})};
    el.addEventListener('pointerup',end);el.addEventListener('pointercancel',end);
    addEventListener('keydown',e=>{if(e.repeat)return;this.keys[e.key]=1;const m={ArrowUp:'up',ArrowDown:'down_swipe'}[e.key];const p={x:-1,y:-1,sx:-1,sy:-1,key:true,moved:0};if(m)this.q.push({k:m,p});if(e.key===' ')this.q.push({k:'tap',p});if(e.key==='e'){this.q.push({k:'hold',p});this.ekey=p}if(e.key==='r')this.q.push({k:'rub',p});if(e.key==='c')this.q.push({k:'circle',p,d:1.2})});
    addEventListener('keyup',e=>{delete this.keys[e.key];if(e.key==='e'&&this.ekey){this.q.push({k:'release',p:this.ekey});this.ekey=null}});
  },
  /* called every frame: long presses and the unseen joystick */
  update(){const now=performance.now();
    for(const p of this.ps.values()){
      if(!p.hold&&!p.used&&p.moved<11&&now-p.t>330&&this.joy!==p){p.hold=true;this.q.push({k:'hold',p})}
      if(!this.joy&&Math.abs(p.x-p.ax)>12&&Math.abs(p.x-p.ax)>Math.abs(p.y-p.sy)*.55&&!p.noJoy){this.joy=p;p.used=true}
      if(!this.joy&&G.swim&&p.moved>12&&!p.noJoy){this.joy=p;p.used=true}
    }
    const j=this.joy; this.x=0;this.y=0;
    if(j){let d=j.x-j.ax; if(Math.abs(d)>70){j.ax=j.x-Math.sign(d)*70;d=j.x-j.ax} this.x=Math.abs(d)<7?0:d/45;
      let e=j.y-j.sy; if(Math.abs(e)>60){j.sy=j.y-Math.sign(e)*60;e=j.y-j.sy} this.y=Math.abs(e)<8?0:e/40}
    const k=this.keys; if(k.ArrowRight)this.x=k.Shift?1.6:.8; if(k.ArrowLeft)this.x=k.Shift?-1.6:-.8; if(G.swim){if(k.ArrowUp)this.y=-1;if(k.ArrowDown)this.y=1}
  },
  drop(){this.ps.clear();this.joy=null;this.q.length=0;this.x=this.y=0}
};
