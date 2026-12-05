import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # paths below are relative to ep1/
import asyncio,subprocess,sys,time,json
from playwright.async_api import async_playwright
BOT=open('test/bot.py').read().split('BOT=r"""')[1].split('"""')[0]
async def run(S,out):
    srv=subprocess.Popen([sys.executable,'-m','http.server','8771','-d','web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1028,'height':540})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8771/index.html'); await pg.wait_for_selector('.main',timeout=60000); await pg.evaluate(BOT+"\n;0")
        await pg.evaluate("Save.data.slots[0]={zone:'road',flags:{},time:0,updated:Date.now()};start(0);paused=true")
        from PIL import Image,ImageDraw
        ims=[]
        for i,(z,x,fl,act) in enumerate(S):
            await pg.evaluate(f"G.slot.flags={json.dumps(dict(fl,introDone=1))};enterZone('{z}',{x});B.dc=0;B.choice=0")
            try: await asyncio.wait_for(pg.evaluate(f"(async()=>{{{act};render(0)}})()"),timeout=80)
            except Exception as e: errs.append(str(e)[:200])
            await pg.screenshot(path=f'/tmp/fx{i}.png'); im=Image.open(f'/tmp/fx{i}.png').resize((514,270)); ImageDraw.Draw(im).text((2,2),f'{i} {z} {x}',fill='yellow'); ims.append(im)
            print(i,z,errs[:2],await pg.evaluate('[B.log.splice(0),P.x,!!dlg,P.lock,Cam.y,Cam.z]'),flush=True); errs.clear()
        S2=Image.new('RGB',(1542,272*((len(ims)+2)//3)),'red')
        for i,im in enumerate(ims): S2.paste(im,((i%3)*515,(i//3)*272))
        S2.save(out)
        await b.close()
    srv.kill()
