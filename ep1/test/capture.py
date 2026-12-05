import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # paths below are relative to ep1/
import asyncio,subprocess,sys,time,json,base64,os
from playwright.async_api import async_playwright
BOT=open('test/bot.py').read().split('BOT=r"""')[1].split('"""')[0]
HOOK=r"""
window.REC={on:false,n:0,max:0,ev:[],loops:{}};
window.drawDialog=function(dt){if(!dlg)return;dlg.t+=dt;dlg.n=Math.min(dlg.text.length,Math.floor(dlg.t*80))};
window.drawHint=function(){};
Snd.play=function(n,v=1,rate=1,pan=0){if(REC.on&&n!=='page'&&!/^v_/.test(n))REC.ev.push([REC.n,'p',n,v,rate,pan])};
Snd.loop=function(n,v,bus='nature',tau=.7){const o=REC.loops[n]||0;if(Math.abs(o-v)>.004){REC.loops[n]=v;if(REC.on)REC.ev.push([REC.n,'l',n,v,tau,bus])}};
Snd.quiet=function(){for(const n in REC.loops)Snd.loop(n,0,'nature',.3)};
B.tick=async(n=1)=>{for(let i=0;i<n;i++){if(dlg){B.dc=(B.dc||0)+1;if(B.dc%45===0){if(dlg.opts)dlg.auto=typeof B.choice==='function'?B.choice(dlg):B.choice;B.ev('tap')}}banner=null;step(1/60);banner=null;render(1/60);
 if(REC.on){await window.saveShot(REC.n,cx.canvas.toDataURL('image/jpeg',.97).slice(23));REC.n++;if(REC.n>=REC.max){REC.on=false;throw 'DONE'}}
 for(let j=0;j<6;j++)await 0;}};
REC.start=sec=>{REC.n=0;REC.max=Math.round(sec*60);REC.ev=[];for(const n in REC.loops)REC.ev.push([0,'l',n,REC.loops[n],.05,'nature']);REC.on=true};
window.KP=()=>({key:true,x:-1,y:-1,moved:0});
void 0;
"""
F={'wheel':1,'rk0':1,'rk1':1,'rk2':1,'wheelIn':1}
def J(d): return json.dumps(d)
C={
 'plank':('gorge',1250,None,{},"await B.idle();await B.go(1285)",6,"const p=KP();In.q.push({k:'hold',p});await B.sec(.3);In.keys={ArrowRight:1};await B.sec(8)"),
 'ladder':('gorge',1870,None,{'plank':1},"await B.idle();await B.go(1900)",9,"Z.onCat();await B.sec(1);await B.idle(20);await B.go(1946);B.ev('up');await B.sec(8)"),
 'rocks':('gorge',2540,None,{'plank':1,'ladder':1},"await B.idle();Z.safe=undefined",7,"for(const x of [2590,2650,2730,2800,2890]){await B.go(x)}await B.sec(4)"),
 'cart':('caravan',862,None,{'cart':'help','boughs':2},"await B.sec(1);await B.idle(20)",9,"await B.tap(1);for(let i=0;i<40&&Z.pushing;i++){B.ev('rub');await B.sec(.15)}await B.sec(8)"),
 'river':('river',150,None,{},"In.keys={ArrowRight:1};await B.till(()=>Z.boarded,15);In.keys={};await B.till(()=>Z.riding,60);await B.sec(6)",8,"await B.sec(1.2);B.ev('down_swipe');await B.sec(1.5);B.ev('up');await B.sec(1.5);B.ev('up');await B.sec(5)"),
 'fire':('camp',664,None,{'sticks':3,'s1':1,'s2':1,'s3':1,'bush':1},"await B.sec(1);await B.idle(20)",8,"await B.tap(1.2);for(let i=0;i<30&&Z.rubbing===true;i++){B.ev('rub');await B.sec(.12)}await B.sec(8)"),
 'fish':('camp',956,None,{'sticks':3,'fire':1,'s1':1,'s2':1,'s3':1,'bush':1},"await B.sec(1);await B.idle(20)",16,"await B.tap(1);for(let i=0;i<600&&Z.fishing;i++){if(Z.fishing.s==='bite'){await B.sec(.25);B.ev('tap');await B.sec(.6)}else await B.sec(.1)}await B.sec(10)"),
 'eat':('camp',670,None,{'sticks':3,'fire':1,'fish':2,'s1':1,'s2':1,'s3':1,'bush':1},"await B.sec(1);await B.idle(20)",22,"await B.tap(2);const p=KP();In.q.push({k:'hold',p});await B.sec(2.8);In.q.push({k:'release',p});B.choice=0;await B.till(()=>Z.stars,60);await B.sec(8)"),
 'mason':('mason',812,None,{'set0':1,'set1':1},"await B.sec(1);await B.idle(60);await B.go(690);await B.tap();await B.go(805)",10,"await B.go(812);await B.tap(1);await B.sec(10)"),
 'lift':('mason',1380,None,{'bridge':1,'set0':1,'set1':1,'set2':1},"await B.sec(.5);await B.idle()",14,"await B.go(1440,3);await B.sec(1);await B.go(1480,5);await B.sec(12)"),
 'marsh':('marsh',1400,None,{'bird':1},"await B.sec(.5);await B.idle();await B.go(1470,20,false)",9,"await B.go(1500,5,false);await B.sec(.6);Z.onCat();await B.sec(9)"),
 'washer':('washer',590,None,{},"await B.sec(.5);await B.idle();B.choice=1",10,"await B.go(610);await B.sec(12)"),
 'wash':('washer',980,None,{'riddles':1},"await B.sec(.5);await B.idle()",8,"for(const x of [1010,1140]){await B.go(x-30);for(let i=0;i<20;i++){B.ev('rub');await B.sec(.15)}}await B.sec(4)"),
 'lantern':('cave',200,None,{},"await B.sec(.5);await B.idle()",12,"await B.go(240);await B.sec(14)"),
 'chime':('cave',890,None,{'light':'all'},"await B.sec(.5);await B.idle();await B.go(930);await B.sec(1);await B.idle(30);await B.sec(5)",9,"const CH=[930,978,1026,1074];for(const k of [2,0,3,1,2]){P.x=CH[k];await B.tick(3);B.ev('tap');await B.sec(.6)}await B.sec(6)"),
 'turtle':('lake',100,None,{'rope':1},"await B.idle();await B.go(135,10);await B.sec(1);await B.till(()=>G.swim&&!P.lock,40);P.x=640;P.y=300;await B.sec(.3)",11,"In.keys={ArrowRight:1};await B.sec(1.2);In.keys={};await B.sec(12)"),
 'ride':('lake',1100,None,{'rope':1,'sharp':1,'boulder':1,'found':1},"await B.idle();await B.go(135,10);await B.sec(1);await B.till(()=>G.swim&&!P.lock,40);P.x=900;P.y=250;await B.sec(2.5);await B.idle(40);P.x=1030;P.y=340;await B.sec(1);await B.idle(20)",16,"for(let i=0;i<4;i++){await B.tap(.6)}await B.sec(3);await B.till(()=>Z.ride===2&&!P.lock,60);await B.sec(14)"),
 'flow':('spring',972,None,F,"await B.sec(.5);await B.idle()",12,"await B.tap(1);await B.idle(10);for(let i=0;i<40&&!flag('flow');i++){B.ev('circle',{d:1.2});await B.sec(.12)}await B.sec(12)"),
 'tree':('spring',1136,None,dict(F,flow=1,dug=1),"await B.sec(.5);await B.idle()",12,"const p=KP();In.q.push({k:'hold',p});await B.sec(6);In.q.push({k:'release',p});await B.sec(8)"),
 'colossus':('spring',1560,150,dict(F,flow=1,dug=1,tree=1),"await B.sec(.5);await B.idle()",14,"await B.go(1640,6);await B.sec(14)"),
}
async def main():
    only=sys.argv[1:] or list(C)
    srv=subprocess.Popen([sys.executable,'-m','http.server','8768','-d','web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name in only:
            z,x,y,fl,prep,secs,act=C[name]
            pg=await b.new_page(viewport={'width':960,'height':540})
            errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            d=f'../trailer/cap/{name}'; os.makedirs(d,exist_ok=True)
            def fr(n,s,d=d): open(f'{d}/{n:05d}.jpg','wb').write(base64.b64decode(s))
            await pg.expose_function('saveShot',fr)
            await pg.goto('http://localhost:8768/index.html'); await pg.wait_for_selector('.main',timeout=60000)
            await pg.evaluate(BOT+HOOK)
            await pg.evaluate("Save.data.slots[0]={zone:'road',flags:{},time:0,updated:Date.now()};start(0);paused=true")
            fl=dict(fl,introDone=1)
            await pg.evaluate(f"G.slot.flags={J(fl)};enterZone('{z}',{x});"+(f"P.y={y};" if y else ''))
            try:
                await asyncio.wait_for(pg.evaluate(f"(async()=>{{{prep};REC.start({secs});{act};}})().catch(e=>{{if(e!=='DONE')throw e}})"),timeout=200)
            except Exception as e: errs.append(str(e)[:300])
            r=await pg.evaluate("({n:REC.n,ev:REC.ev,w:cx.canvas.width,h:cx.canvas.height})")
            json.dump(r,open(f'{d}/ev.json','w'))
            print(name,r["n"],await pg.evaluate("B.log.slice(0,3)"),errs[:2],flush=True)
            await pg.close()
        await b.close()
    srv.kill()
asyncio.run(main())
