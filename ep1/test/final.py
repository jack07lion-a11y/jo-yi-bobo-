import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # paths below are relative to ep1/
import subprocess,sys,time,asyncio
from playwright.async_api import async_playwright
async def main():
    srv=subprocess.Popen([sys.executable,'-m','http.server','8768','-d','dist'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':844,'height':390});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
        await pg.goto('http://localhost:8768/index.html');await pg.wait_for_selector('.main',timeout=60000)
        print(await pg.evaluate("(()=>{Save.data.slots[0]={zone:'spring',flags:{done:1,bird:1,tree:1},time:900,updated:Date.now()};play(0);return [Z.name,G.slot.flags,Object.keys(IMG).filter(k=>['colo','treehand','g_storm','d_home'].includes(k))]})()"))
        await pg.wait_for_timeout(2500);await pg.screenshot(path='test/mig.png')
        await pg.evaluate("paused=true;settings(resume,true)");await pg.get_by_text('Дафтари некиҳо').click();await pg.wait_for_timeout(300);await pg.screenshot(path='test/journal.png')
        print(errs);await b.close()
    srv.kill()
asyncio.run(main())
