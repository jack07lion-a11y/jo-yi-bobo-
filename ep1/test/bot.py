import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # paths below are relative to ep1/
import asyncio,subprocess,sys,time,json
from playwright.async_api import async_playwright
BOT=r"""
window.B={log:[],shots:0};
const FP={key:true,x:-1,y:-1,sx:-1,sy:-1,moved:0};
B.ev=(k,extra={})=>In.q.push(Object.assign({k,p:FP},extra));
B.choice=0;
B.tick=async(n=1)=>{for(let i=0;i<n;i++){if(dlg){B.dc=(B.dc||0)+1;if(B.dc%20===0){if(dlg.opts)dlg.auto=typeof B.choice==='function'?B.choice(dlg):B.choice;B.ev('tap')}}step(1/60);render(1/60);for(let j=0;j<6;j++)await 0;}};
B.sec=async s=>B.tick(Math.round(s*60));
B.till=async(c,max=20)=>{for(let i=0;i<max*60;i++){if(c())return true;await B.tick()}return false};
B.idle=async(max=60)=>{let ok=0;return B.till(()=>{if(free()||(G.swim&&!P.lock&&!dlg))ok++;else ok=0;return ok>20},max)};
B.go=async(x,max=60,run=true)=>{const z=Z.name;let cool=0;for(let i=0;i<max*60;i++){cool--;if(Z.name!==z)return true;const d=x-P.x;if(Math.abs(d)<5&&P.st==='walk'&&!P.lock){In.keys={};await B.tick(2);return true}
  In.keys={};if(!P.lock&&!dlg){In.keys[d>0?'ArrowRight':'ArrowLeft']=1;if(run&&Math.abs(d)>40)In.keys.Shift=1;
   if(cool<0&&P.st==='walk'){if(P.blocked&&P.blocked.type==='low'&&!P.crouch){B.ev('down_swipe');cool=30}else if(P.edge||P.atWall){B.ev('up');cool=40}}}
  await B.tick()}In.keys={};B.log.push('go fail '+Z.name+' to '+x+' at '+Math.round(P.x)+','+Math.round(P.y)+' st '+P.st+' lock '+P.lock);return false};
B.ok=(c,msg)=>{if(!c)B.log.push('FAIL '+msg+' @'+Z.name+' '+Math.round(P.x)+','+Math.round(P.y)+' lock '+P.lock+' dlg '+(dlg&&dlg.text))};
B.tap=async(w=1)=>{B.ev('tap');await B.sec(w)};
B.drag=async(dir,c,max=20)=>{const p={key:true,x:-1,y:-1,sx:-1,sy:-1,moved:0};In.q.push({k:'hold',p});await B.tick(3);const g=!!grab;In.keys={[dir>0?'ArrowRight':'ArrowLeft']:1};await B.till(()=>c()||!grab,max);In.keys={};In.q.push({k:'release',p});await B.sec(.5);return g};
window.f=flag;
B.zones={
 async road(){await B.idle();await B.go(1050);await B.idle();await B.go(1120);B.ok(await B.drag(1,()=>false,6),'grab log');B.ok(f('logX')>1250,'log pushed '+f('logX'));await B.go(1500);B.ok(P.y<=162,'on ledge');await B.go(1850);await B.idle();await B.go(1872);await B.tap();await B.idle();await B.go(1905);B.ev('up');await B.sec(1);await B.idle();B.ok(f('bird'),'bird saved');await B.go(2895,90)},
 async gorge(){await B.idle();await B.go(1250);await B.idle();await B.go(1285);B.ok(await B.drag(1,()=>f('plank'),20),'grab plank');B.ok(f('plank'),'plank placed');await B.idle();await B.go(1830);await B.idle();await B.go(1900);Z.onCat();await B.sec(1);await B.idle(40);B.ok(f('ladder'),'ladder');await B.go(1946);B.ev('up');await B.sec(3);B.ok(P.y<140,'up ladder');await B.go(2520,60);await B.idle();Z.safe=undefined;for(const x of [2590,2650,2730,2800]){await B.go(x)}await B.go(2895,60)},
 async caravan(){await B.go(705);await B.sec(1);await B.idle(60);B.ok(f('cart')==='help','accepted');await B.go(520);await B.tap();B.ok(P.carry==='boughs','pick1');await B.go(880);await B.tap(1.5);await B.idle();B.ok(f('boughs')===1,'placed1');await B.go(1215);Z.onCat();await B.sec(1);await B.idle(30);B.ok(f('b2found'),'found2');await B.go(1262);await B.tap();B.ok(P.carry==='boughs','pick2');await B.go(880);await B.tap(1.5);await B.idle();B.ok(f('boughs')===2,'placed2');await B.go(862);await B.tap(1.5);for(let i=0;i<40&&Z.pushing;i++){B.ev('rub');await B.sec(.15)}await B.sec(3);await B.idle(60);B.ok(f('rope'),'rope');await B.go(1990,60)},
 async river(){await B.idle();In.keys={ArrowRight:1};await B.till(()=>Z.boarded,15);In.keys={};await B.till(()=>Z.riding,60);B.ok(Z.riding,'boarded');
   let ok=await B.till(()=>{if(!dlg&&Z.riding&&Math.random()<.04){}return !Z.riding},4);
   const R=[[620,1],[800,0],[940,2],[1080,1],[1230,0],[1230,1],[1420,2],[1560,1],[1560,0],[1750,2],[1900,0],[1900,2],[2080,1],[2240,0],[2240,1],[2400,2],[2780,1],[2930,0],[2930,2],[3100,1],[3260,0],[3260,1],[3400,2]];let lane=1,jd=0,last=0;for(let i=0;i<600&&Z.riding;i++){const rx=P.x;if(rx<last-200){lane=1;B.log.push("restart at "+last)}last=rx;jd--;if(rx>2500&&rx<2570&&jd<=0){B.ev('up');jd=20}else if(!(rx>2450&&rx<2592)){const bad=l=>R.some(r=>r[1]===l&&r[0]>rx-34&&r[0]<rx+120);if(bad(lane)){const n=[0,1,2].filter(l=>!bad(l)).sort((a,b)=>Math.abs(a-lane)-Math.abs(b-lane))[0];if(n!==undefined){while(lane<n){B.ev('down_swipe');lane++}while(lane>n){B.ev('up');lane--}}}}await B.sec(.1)}
   await B.till(()=>!Z.riding,120);await B.idle(30);B.ok(P.x>3500,'landed');await B.go(3795,20)},
 async camp(){await B.idle();await B.go(420);await B.tap();await B.go(750);Z.onCat();await B.sec(1);await B.idle();await B.go(772);await B.tap();await B.go(1500);await B.tap();B.ok(f('sticks')===3,'sticks '+f('sticks'));await B.go(664);await B.tap(2);for(let i=0;i<30&&Z.rubbing===true;i++){B.ev('rub');await B.sec(.12)}await B.idle(30);B.ok(f('fire'),'fire');await B.go(956);await B.tap(1.5);for(let i=0;i<600&&Z.fishing;i++){if(Z.fishing.s==='bite'){B.ev('tap');await B.sec(.5)}else await B.sec(.1)}await B.idle(20);B.ok(f('fish')===2,'fish');await B.go(670);await B.tap(2);const p={key:true,x:-1,y:-1,moved:0};In.q.push({k:'hold',p});await B.sec(2.8);In.q.push({k:'release',p});await B.till(()=>Z.stars,80);B.ok(Z.stars,'stars');for(let i=0;i<9&&Z.stars;i++){B.ev('tap');await B.sec(.3)}const z=Z.name;await B.till(()=>Z.name!==z,40);B.ok(f('ate'),'ate')},
 async mason(){await B.idle();await B.go(660);await B.sec(1);await B.idle(60);for(const [h,s] of [[210,848],[430,884],[690,812]]){await B.go(h);await B.tap();B.ok(!!P.carry,'pick '+h);await B.go(s);await B.tap(1)}await B.idle(40);B.ok(f('bridge'),'bridge');await B.go(1440,60);await B.sec(1);B.in=0;await B.go(1480,5);await B.sec(8);await B.idle(30);B.ok(f('lifted'),'lifted');await B.go(2095,40)},
 async marsh(){await B.idle();await B.go(400,30,false);for(let x of [473,553,633,713,793]){B.ev('up');await B.sec(.75)}await B.go(880,20,false);B.ok(P.x>855,'crossed stones');await B.go(1200);await B.sec(1);await B.idle();await B.go(1500,60,false);await B.sec(.5);Z.onCat();await B.sec(1);await B.idle(30);B.ok(f('calm'),'calm');await B.go(1880);await B.go(2495,40)},
 async washer(){await B.idle();B.choice=d=>{const t=d.text;return t.includes('кам намешавад')?1:t.includes('шинондӣ')?2:0};await B.go(610);await B.sec(1);await B.idle(90);B.ok(f('riddles'),'riddles');for(const x of [1010,1140,1270]){await B.go(x-30);for(let i=0;i<20;i++){B.ev('rub');await B.sec(.15)}await B.sec(.5)}await B.idle(40);B.ok(f('leaf'),'leaf');B.choice=0;await B.go(1495,30)},
 async cave(){await B.idle();await B.go(240);await B.sec(1);await B.idle(40);B.ok(f('light')==='all','light');await B.go(890);await B.sec(1);await B.idle(30);await B.sec(5);const CH=[930,978,1026,1074];for(const k of [2,0,3,1,2]){P.x=CH[k];await B.tick(3);B.ev('tap');await B.sec(.5)}await B.idle(20);B.ok(f('door'),'door');await B.go(1425);await B.sec(1);await B.idle();await B.go(1470);Z.onCat();await B.sec(1);await B.idle(20);await B.go(1700,20);const p={key:true,x:-1,y:-1,moved:0};In.q.push({k:'hold',p});await B.sec(1);await B.idle(30);In.q.push({k:'release',p});B.ok(f('coop'),'coop');await B.go(2090,40);await B.sec(1);await B.idle(40);if(!f('fox'))for(let i=0;i<3;i++){await B.go(2128);await B.tap(1.5)}B.ok(f('rubble')>=3,'rubble');await B.go(2395,30)},
 async lake(){await B.idle();await B.go(135,10);await B.sec(1);await B.till(()=>G.swim&&!P.lock,40);B.ok(G.swim,'swim');
   B.swim=async(x,y,max=40)=>{const ok=await B.till(()=>{if(dlg||P.lock){In.keys={};return false}In.keys={};if(x-P.x>8)In.keys.ArrowRight=1;if(x-P.x<-8)In.keys.ArrowLeft=1;if(y-P.y>8)In.keys.ArrowDown=1;if(y-P.y<-8)In.keys.ArrowUp=1;return Math.hypot(x-P.x,y-P.y)<18},max);In.keys={};B.ok(ok,'swim to '+x+','+y);};
   await B.swim(480,300);await B.swim(520,390);await B.sec(2);await B.swim(600,390);await B.tap(1);B.ok(f('sharp'),'sharp');await B.swim(780,300);await B.till(()=>!P.lock&&!dlg&&Z.found,20);await B.idle(20);await B.swim(880,320);await B.tap(1);await B.sec(5);if(!f('rope'))for(let i=0;i<20;i++){B.ev('rub');await B.sec(.2)}await B.idle(20);B.ok(f('boulder'),'boulder');await B.swim(1250,330);await B.sec(2);await B.swim(1030,340);for(let i=0;i<4;i++){await B.tap(.6)}await B.sec(3);await B.till(()=>Z.ride===2&&!P.lock,60);B.ok(f('wheel'),'wheel');await B.go(1699,20)},
 async spring(){await B.idle();await B.go(700);await B.sec(1);await B.idle();for(let i=0;i<3;i++){const x=[806,852,898][i];await B.go(x+40,20);B.ok(await B.drag(-1,()=>f('rk'+i),12),'grab rock'+i);B.ok(f('rk'+i),'rock'+i);await B.idle(20)}await B.go(972);await B.tap(1);await B.idle();for(let i=0;i<40&&!f('flow');i++){B.ev('circle',{d:1.2});await B.sec(.12)}await B.sec(3);await B.idle(40);B.ok(f('flow'),'flow');await B.go(1136);for(let i=0;i<14;i++){B.ev('rub');await B.sec(.15)}B.ok(f('dug'),'dug');await B.sec(1);const p={key:true,x:-1,y:-1,moved:0};In.q.push({k:'hold',p});await B.sec(6);In.q.push({k:'release',p});await B.sec(2);await B.idle(60);B.ok(f('tree'),'tree');B.ended=false;G.onEnd=()=>{B.ended=true};await B.go(1650,40);await B.till(()=>B.ended,60);B.ok(B.ended,'ending')},
 async storm(){B.hits=0;const th=window.think;window.think=t=>{if(t.includes('санг'))B.hits++;th(t)};await B.idle(40);B.choice=0;const dodge=async(x)=>{const z=Z.name;for(let i=0;i<90*60;i++){if(Z.name!==z)return true;if(Math.abs(P.x-x)<6&&P.st==='walk'&&!P.lock){In.keys={};return true}In.keys={};
     if(!P.lock&&!dlg&&P.st==='walk'){const h=hint&&hint.f>=G.frame-2?hint.text:'';if(h.includes('хам шав')&&!P.crouch)B.ev('down_swipe');else if(h.includes('рост шав')&&P.crouch)B.ev('up');else if(P.x>1700&&h.includes('ҷаҳ!')){B.ev('up')}else if(!P.crouch&&(P.edge||P.atWall))B.ev('up');In.keys[x>P.x?'ArrowRight':'ArrowLeft']=1}await B.tick()}const R=[];B.log.push('storm hits '+B.hits+' lock '+P.lock+' st '+P.st+' dlg '+(dlg&&dlg.text)+' h '+(hint&&hint.text)+' crouch '+P.crouch);B.log.push('storm fail at '+Math.round(P.x)+','+Math.round(P.y));return false};
   await dodge(1700);await dodge(2395)},
 async body(){await B.idle();const walk=async(x)=>{for(let i=0;i<120*60;i++){if(Z.name!=='body')return true;if(Math.abs(P.x-x)<6&&P.st==='walk'&&!P.lock){In.keys={};return true}In.keys={};const h=hint&&hint.f>=G.frame-2?hint.text:'';if(h.includes('аҳкам')||h.includes('Меафтӣ')){In.keys.e=1}else if(!P.lock&&!dlg){In.keys[x>P.x?'ArrowRight':'ArrowLeft']=1;if(P.edge||P.atWall)B.ev('up')}await B.tick()}B.log.push('body fail at '+Math.round(P.x));return false};
   await walk(1320);await B.sec(1);await B.idle(60);B.ok(f('earSeen'),'earSeen');B.choice=1;await walk(Math.round(1556));B.ok(await B.drag(-1,()=>f('ear'),12),'grab splinter');B.ok(f('ear'),'ear');await B.sec(1);await B.idle(120);B.ok(f('plan'),'plan');await B.go(1990,40)},
 async dam(){await B.idle();await B.go(430,40);await B.idle(30);for(let i=0;i<14;i++){B.ev('rub');await B.sec(.2)}await B.sec(.6);B.ev('up');await B.sec(1);await B.idle(40);B.ok(f('gates')===1,'g1 '+f('gates'));await B.go(840,30);for(let i=0;i<24&&(f('gates')||0)<2;i++){B.ev('circle',{d:1.2});await B.sec(.1)}await B.sec(1);await B.idle(120);B.ok(f('gates')===2&&f('helped'),'g2 '+f('gates')+f('helped'));await B.go(1224,30);Z.onCat();await B.sec(1);await B.idle(40);B.ok(f('peg'),'peg');await B.go(1224,20);const p={key:true,x:-1,y:-1,moved:0};In.q.push({k:'hold',p});await B.sec(4);In.q.push({k:'release',p});await B.sec(1);await B.idle(60);B.ok(f('gates')===3,'g3 '+f('gates'));await B.go(1890,40)},
 async home(){await B.idle();await B.go(1530,90);await B.idle(40);B.ok(await B.drag(-1,()=>f('garden'),12),'grab stone');B.ok(f('garden'),'garden');await B.sec(1);await B.idle(40);let ended=false;G.onEnd=()=>{ended=true};await B.go(2160,30);await B.sec(2);await B.till(()=>ended,90);B.ok(ended&&f('done'),'ended')},
};
"""
async def main():
    only=sys.argv[1:] 
    srv=subprocess.Popen([sys.executable,'-m','http.server','8766','-d','web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':844,'height':390})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8766/index.html'); await pg.wait_for_selector('.main',timeout=60000)
        await pg.evaluate(BOT)
        await pg.evaluate("Save.data.slots[0]={zone:'road',flags:{},time:0,updated:Date.now()};start(0);paused=true")
        order=['road','gorge','caravan','river','camp','mason','marsh','washer','cave','lake','spring','storm','body','dam','home']
        total=0
        for i,z in enumerate(order):
            if only and z not in only: continue
            if await pg.evaluate("Z.name")!=z: await pg.evaluate(f"enterZone('{z}',0)")
            t0=await pg.evaluate("G.t")
            try:
                await asyncio.wait_for(pg.evaluate(f"B.zones.{z}()"),timeout=240)
                if i<14:
                    await pg.evaluate("B.sec(2.5)")
            except Exception as e: errs.append(z+': '+str(e)[:300])
            r=await pg.evaluate("({z:Z.name,t:G.t,log:B.log.splice(0)})")
            await pg.screenshot(path=f'test/after_{z}.png')
            total+=r['t']-t0
            print(z,'-> now',r['z'],'sim %.0fs'%(r['t']-t0),r['log'][:8],errs[:4],flush=True); errs.clear()
        print('bot total sim minutes',total/60)
        await b.close()
    srv.kill()
asyncio.run(main())
