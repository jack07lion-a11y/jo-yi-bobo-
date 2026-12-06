import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # paths are relative to ep2/
import asyncio,subprocess,sys,time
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
B.skip=async()=>{for(let i=0;i<6;i++){B.ev('tap');await B.sec(.4)}};
window.FL=flag;
B.hold=async(sec)=>{const p={key:true,x:-1,y:-1,sx:-1,sy:-1,moved:0};In.q.push({k:'hold',p});await B.sec(sec);In.q.push({k:'release',p});await B.sec(.5)};
B.at=async(x,n=1,w=1)=>{await B.go(x,60);await B.idle(40);for(let i=0;i<n;i++){await B.tap(w);await B.idle(60)}};
B.rub=async(n)=>{for(let i=0;i<n;i++){B.ev('rub');await B.sec(.15)}};
B.zones={
 async field(){await B.idle();await B.go(1200,60);await B.idle(90);await B.go(1540,30,false);await B.idle();await B.tap(1);await B.idle(90);await B.go(2400,150,false);await B.till(()=>Z.name!=='field',30)},
 async bed(){await B.till(()=>Z.name!=='bed',200)},
 async grave(){await B.idle();await B.go(1700,80);await B.idle(60);await B.rub(24);await B.idle(40);B.ev('down_swipe');await B.sec(3);await B.idle(40);for(let i=0;i<6;i++){await B.tap(.8)}await B.tap(1.5);await B.idle(40);await B.hold(4.5);await B.idle(60);B.ok(FL('g_stage')===2,'dua');await B.go(90,60);await B.tap(1);await B.idle(60);await B.till(()=>Z.name!=='grave',30)},
 async rainroad(){await B.idle();await B.go(1700,80);await B.idle(60);await B.go(1900,30);await B.rub(14);await B.idle(90);B.ok(FL('hoopoeFree'),'freed');await B.go(3200,120)},
 async mill(){await B.idle();await B.go(1480,60);for(let i=0;i<2;i++){await B.go(1530+i*40,20);await B.drag(-1,()=>FL('x'),8)}await B.idle(60);await B.go(1640,20);for(let i=0;i<80;i++){B.ev('circle',{d:.5});await B.sec(.1)}await B.idle(90);B.ok(FL('millFixed'),'mill fixed');B.choice=0;await B.go(1700,20);await B.idle(120);await B.go(2500,100)},
 async grove(){await B.idle();await B.at(1200);await B.idle(60);await B.at(1450);await B.go(1950,60);await B.go(1940,10);await B.drag(1,()=>FL('cub'),12);await B.idle(90);await B.go(3000,100)},
 async ravine(){await B.idle();await B.go(500,40);await B.tap();await B.idle(60);await B.tap();await B.idle(120);B.ok(FL('crossed'),'crossed');await B.go(2650,150)},
 async cliff(){await B.idle();await B.go(2500,200)},
 async dunes(){await B.idle();await B.go(1860,80);await B.tap();await B.idle(90);await B.go(2290,80);await B.go(2700,60,false);B.ev('down_swipe');await B.go(2850,80);await B.idle(120);await B.go(3450,200)},
 async ruins(){await B.idle();await B.go(700,60);await B.tap();await B.idle(40);await B.go(1230,60);await B.tap(1);await B.tap(1);await B.idle(30);await B.go(1500,40);await B.tap();await B.idle(30);await B.go(1900,60);await B.idle(30);await B.tap(1);await B.idle(120);await B.go(3100,200)},
 async alchemy(){await B.idle();await B.at(1130);await B.idle(90);await B.at(1360);await B.idle(120);await B.go(2200,120)},
 async valley(){await B.idle();await B.go(1450,120);await B.idle(60);await B.tap(1);await B.idle(120);await B.go(3100,150)},
 async tree(){await B.idle();await B.at(1330);await B.idle(150);await B.go(1700,60);await B.tap(1);await B.idle(200);await B.go(2500,150)},
 async oasis(){await B.idle();await B.go(1100,60);await B.idle(120);for(let i=0;i<3;i++){await B.go(1990+i*60,40);await B.drag(-1,()=>FL('hut')>i,10)}await B.idle(80);await B.go(1680,40);await B.tap();await B.idle(60);await B.go(1500,40);await B.idle(300)}
};
0;
"""
async def main():
    only=sys.argv[1:]
    srv=subprocess.Popen([sys.executable,'-m','http.server','8767','-d','web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':844,'height':390})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
        await pg.goto('http://localhost:8767/index.html'); await pg.wait_for_selector('.main',timeout=60000)
        await pg.evaluate(BOT)
        await pg.evaluate("Save.data.slots[0]={zone:'field',flags:{},time:0,updated:Date.now()};start(0);paused=true")
        order=['field','bed','grave','rainroad','mill','grove','ravine','cliff','dunes','ruins','alchemy','valley','tree','oasis']
        total=0
        for z in order:
            if only and z not in only: continue
            if await pg.evaluate("Z.name")!=z: await pg.evaluate(f"enterZone('{z}',0)")
            t0=await pg.evaluate("G.t")
            try: await asyncio.wait_for(pg.evaluate(f"B.zones.{z}()"),timeout=300)
            except Exception as e: errs.append(z+': '+str(e)[:300])
            r=await pg.evaluate("({z:Z.name,t:G.t,log:B.log.splice(0),flags:JSON.stringify(G.slot&&G.slot.flags)})")
            await pg.screenshot(path=f'test/after_{z}.png')
            total+=r['t']-t0
            print(z,'-> now',r['z'],'sim %.0fs'%(r['t']-t0),r['log'][:6],errs[:4],flush=True); errs.clear()
        print('bot total sim minutes',total/60)
        await b.close()
    srv.kill()
asyncio.run(main())
