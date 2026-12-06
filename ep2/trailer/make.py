# Episode-two trailer: captures the real game frame by frame, then ffmpeg joins them with rain sound.
import os,sys,asyncio,subprocess,time,shutil
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
FPS=20
# zone, start x, flags, seconds, walk direction (0 stand), caption
SC=[('field',1100,'{}',3.5,1,'Бобо чун дарахте буд — соя медод.'),
    ('grave',1500,'{"g_stage":2}',3.5,0,'Ва рӯзе рафт.'),
    ('rainroad',300,'{}',4.5,1,'Борон… дар дили ман меборад.'),
    ('grove',300,'{"kit":1,"oil":3}',4,1,'Ман ҷовидро меҷӯям.'),
    ('cliff',1200,'{}',4,1,'Чистонҳо роҳро мебанданд.'),
    ('dunes',2200,'{"stormDone":0}',4,1,'Ҳар посух — таъсири худро дорад.'),
    ('valley',900,'{}',3.5,1,'Вақт ҳам меистад…'),
    ('tree',1300,'{}',3,1,'Ҳар ҷон маргро хоҳад чашид.'),
    ('oasis',1100,'{"hut":3}',3.5,1,'Аммо нек мемонад.')]
async def main():
    shutil.rmtree('trailer/fr',ignore_errors=True);os.makedirs('trailer/fr')
    srv=subprocess.Popen([sys.executable,'-m','http.server','8773','-d','web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
    n=0
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':960,'height':540})
            await pg.goto('http://localhost:8773/index.html');await pg.wait_for_selector('.main',timeout=60000)
            for z,x,fl,secs,d,cap in SC:
                await pg.evaluate("Save.data.slots[0]={zone:%r,x:%d,flags:%s,time:0,updated:Date.now()};start(0);paused=true;document.querySelectorAll('.gear,#gear,.hud').forEach(e=>e.style.display='none')"%(z,x,fl))
                await pg.evaluate("window.say=async()=>{};window.ask=async()=>0;window.think=()=>{};for(let i=0;i<90;i++)step(1/60)")
                for i in range(int(secs*FPS)):
                    await pg.evaluate("In.keys=%s;for(let k=0;k<3;k++){step(1/60);}render(1/60);1"%("{ArrowRight:1}" if d else "{}"))
                    a=min(1,i/10,(int(secs*FPS)-i)/10)
                    await pg.evaluate("""(([t,a])=>{let c=document.getElementById('cap');if(!c){c=document.createElement('div');c.id='cap';c.style.cssText='position:fixed;left:0;right:0;bottom:34px;text-align:center;color:#f6ecd6;font:600 30px serif;text-shadow:0 2px 6px #000;pointer-events:none;z-index:99';document.body.appendChild(c)}c.textContent=t;c.style.opacity=a})(%s)"""%str([cap,a]).replace("'",'"'))
                    await pg.screenshot(path='trailer/fr/%05d.png'%n);n+=1
            # title card
            await pg.evaluate("""document.getElementById('cap').style.display='none';const t=document.createElement('div');t.style.cssText='position:fixed;inset:0;background:#0a0814;color:#ffe4a8;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 64px serif;z-index:100';t.innerHTML='Ҷӯйи бобо<div style="font-size:28px;color:#d8ccd8;margin-top:14px">Эпизоди дуюм · Борон</div>';document.body.appendChild(t)""")
            for i in range(3*FPS):
                await pg.screenshot(path='trailer/fr/%05d.png'%n);n+=1
            await b.close()
    finally: srv.terminate()
    print('frames',n)
asyncio.run(main())
