# ~20 s interludes between parts of episode one: real game frames, quiet captions, ambient sound only.
import os,sys,subprocess,time,shutil,asyncio
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
FPS=20
CLIPS={
 'river':{'amb':['river','forest'],'sc':[('camp',200,'{}',5,'Ҷӯй хушк шуд, деҳа ташна монд.'),('mason',300,'{}',5,'Ҳар қадам — як кори хуб.'),('marsh',200,'{}',5,'Ботлоқ роҳро танг кард.'),('washer',200,'{}',5,'Аммо дастҳо ёфт мешаванд.')]},
 'cave':{'amb':['cave','water'],'sc':[('lake',200,'{}',5,'Дар торикӣ ҳам роҳ ҳаст.'),('spring',300,'{}',5,'Овози об наздик мешавад.'),('spring',1500,'{}',5,'Ва пеш аз субҳ — тӯфон наздик аст.'),('spring',900,'{}',5,'Ёвар қадам мемонад.')]},
}
async def one(name,c):
    d='clips/fr_'+name;shutil.rmtree(d,ignore_errors=True);os.makedirs(d);n=0
    srv=subprocess.Popen([sys.executable,'-m','http.server','8771','-d','web'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
    try:
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':960,'height':540})
            await pg.goto('http://localhost:8771/index.html');await pg.wait_for_selector('.main',timeout=60000)
            for z,x,fl,secs,cap in c['sc']:
                await pg.evaluate("Save.data.slots[0]={zone:%r,x:%d,flags:%s,time:0,updated:Date.now()};start(0);paused=true;document.querySelectorAll('.gear,#gear,.hud').forEach(e=>e.style.display='none')"%(z,x,fl))
                await pg.evaluate("window.say=async()=>{};window.ask=async()=>0;window.think=()=>{};for(let i=0;i<90;i++)step(1/60)")
                N=int(secs*FPS)
                for i in range(N):
                    await pg.evaluate("In.keys={ArrowRight:1};for(let k=0;k<3;k++)step(1/60);hint=null;banner=null;render(1/60);1")
                    a=min(1,i/10,(N-i)/10)
                    await pg.evaluate("""(([t,a])=>{let c=document.getElementById('cap');if(!c){c=document.createElement('div');c.id='cap';c.style.cssText='position:fixed;left:0;right:0;bottom:34px;text-align:center;color:#f6ecd6;font:600 30px serif;text-shadow:0 2px 6px #000;pointer-events:none;z-index:99';document.body.appendChild(c)}c.textContent=t;c.style.opacity=a})(%s)"""%str([cap,a]).replace("'",'"'))
                    await pg.screenshot(path=f'{d}/{n:05d}.png');n+=1
            await b.close()
    finally: srv.terminate()
    T=n/FPS;A='web/a/snd/'
    ins=[];fl=[]
    for k,s in enumerate(c['amb']): ins+=['-stream_loop','-1','-i',A+s+'.mp3']
    mix=''.join(f'[{k+1}:a]volume=.6[a{k}];' for k in range(len(c['amb'])))+''.join(f'[a{k}]' for k in range(len(c['amb'])))+f'amix=inputs={len(c["amb"])}:duration=longest:normalize=0,afade=t=in:d=1,afade=t=out:st={T-1.5}:d=1.5[a]'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',d+'/%05d.png']+ins+['-filter_complex',mix,'-map','0:v','-map','[a]','-c:v','libx264','-pix_fmt','yuv420p','-crf','28','-vf','scale=768:432','-r','20','-t',str(T),f'web/a/clip_{name}.mp4'],check=True)
    shutil.rmtree(d,ignore_errors=True);print(name,T,'s')
async def main():
    for k in (sys.argv[1:] or CLIPS): await one(k,CLIPS[k])
asyncio.run(main())
