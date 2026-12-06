# usage: python3 test/shot.py zone x seconds out.png [flagsJSON] [js to run before]
import os,sys,asyncio,subprocess,time,json
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
zone=sys.argv[1]; x=float(sys.argv[2]); secs=float(sys.argv[3]); out=sys.argv[4]; flags=sys.argv[5] if len(sys.argv)>5 else '{}'; pre=sys.argv[6] if len(sys.argv)>6 else ''
async def main():
    srv=subprocess.Popen([sys.executable,'-m','http.server','8772','-d','web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':844,'height':390},device_scale_factor=1)
            errs=[]; pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type in('error',) else None)
            await pg.goto('http://localhost:8772/index.html'); await pg.wait_for_selector('.main',timeout=60000)
            await pg.evaluate("Save.data.slots[0]={zone:%r,x:%d,flags:%s,time:0,updated:Date.now()};start(0)"%(zone,x,flags))
            await pg.wait_for_timeout(300)
            if pre: await pg.evaluate(pre)
            await pg.evaluate("window.__tick=async n=>{paused=true;for(let i=0;i<n;i++){step(1/60);render(1/60);if(i%30==0)await 0}paused=false}")
            await pg.evaluate("__tick(%d)"%int(secs*60))
            await pg.screenshot(path=out)
            for e in errs[:8]: print(e)
            await b.close()
    finally: srv.terminate()
asyncio.run(main())
