import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # paths below are relative to ep1/
import asyncio,subprocess,sys,time
from playwright.async_api import async_playwright
async def main():
    srv=subprocess.Popen([sys.executable,'-m','http.server','8765','-d','web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        pg=await b.new_page(viewport={'width':844,'height':390},has_touch=True,is_mobile=True,device_scale_factor=2)
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type in('error','warning') else None)
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_selector('.main',timeout=60000)
        await pg.wait_for_timeout(800); await pg.screenshot(path='test/menu.png')
        await pg.click('text=Бозии нав'); await pg.screenshot(path='test/slots.png')
        await pg.click('text=Оғоз кун'); await pg.wait_for_timeout(1500); await pg.screenshot(path='test/intro.png')
        await pg.evaluate("document.querySelector('#vid').onended()")
        for z in ['road','gorge','caravan','river','camp','mason','marsh','washer','cave','lake','spring']:
            await pg.evaluate(f"G.slot.flags.introDone=1;enterZone('{z}',0)"); await pg.wait_for_timeout(1600)
            await pg.screenshot(path=f'test/z_{z}.png')
        await b.close()
    srv.kill(); print('\n'.join(errs[:30]) or 'no errors')
asyncio.run(main())
