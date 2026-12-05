import os,sys
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[_R+'/art',_R+'/trailer']
import sys,json,subprocess,math,numpy as np
from PIL import Image
from multiprocessing import Pool
import tj
SR=48000; FPS=60
# clip, start, dur, zoom, (cx,cy) in 960x540, card, music
E=[('plank',.4,2.4,1.5,(330,350),None,'a'),
 ('ladder',1.0,3.0,1,None,None,'a'),
 ('rocks',.4,2.3,1.5,(470,340),None,'a'),
 ('river',.0,2.3,1,None,None,'a'),
 ('river',5.0,1.8,1.5,(420,380),None,'a'),
 ('cart',.2,3.8,1.5,(450,370),'Ба ниёзманд даст деҳ.',None),
 ('mason',1.0,3.4,1,None,None,'b'),
 ('lift',3.0,3.8,1,None,None,'b'),
 ('marsh',1.8,3.4,1.5,(500,350),None,None),
 ('washer',.8,2.4,1,None,None,'c'),
 ('wash',2.2,2.8,1.5,(520,370),None,'c'),
 ('lantern',1.0,3.4,1,None,None,None),
 ('chime',1.2,3.8,1.5,(480,360),None,None),
 ('fire',1.8,3.4,2,(360,390),'Шаби хомӯш.',None),
 ('fish',1.0,4.0,2,(430,370),None,None),
 ('eat',1.2,3.6,2,(420,390),None,None),
 ('eat',16.2,3.6,1.5,(520,370),'Луқмаро тақсим кун.',None),
 ('turtle',.6,2.8,1,None,None,'d'),
 ('ride',0.0,2.2,1,None,'Некӣ гум намешавад.','d'),
 ('ride',6.6,4.4,1,None,None,'d'),
 ('flow',2.6,3.2,1,None,None,'d'),
 ('tree',1.6,2.2,1.5,(520,360),None,'d'),
 ('tree',7.4,2.8,1,None,None,'d'),
 ('colossus',6.2,4.6,1,None,None,None)]
T=[0]
for e in E: T.append(T[-1]+int(round(e[2]*FPS)))
N=T[-1]
def frame(i):
    k=max(j for j in range(len(E)) if T[j]<=i); n,s,d,z,c,card,_=E[k]; L=T[k+1]-T[k]; lf=i-T[k]
    cnt=json.load(open(f'cap/{n}/ev.json'))['n']
    im=Image.open(f'cap/{n}/{min(cnt-1,int(s*60)+lf):05d}.jpg').convert('RGB')
    if z!=1:
        u=lf/L; zz=z*(1+.05*u); w,h=960/zz,540/zz
        x=min(max(c[0]-w/2,0),960-w); y=min(max(c[1]-h/2,0),540-h)
        im=im.resize((960,540),Image.NEAREST,box=(x,y,x+w,y+h))
    im=im.convert('RGBA')
    if card: tj.card(im,lf/60,.35,d-.1,card)
    f=0; w=7
    if lf<w: f=1-lf/w
    if L-lf<=w: f=max(f,1-(L-lf-1)/w)
    # cuts inside one mood stay hard; the mood changes dip to dark
    prev=E[k-1][6] if k else 'x'; nxt=E[k+1][6] if k+1<len(E) else 'x'
    if lf<w and prev==E[k][6] and E[k][6]: f=0
    if L-lf<=w and nxt==E[k][6] and E[k][6]: f=0
    if f>0: tj.overlay(im,'0c0814',f)
    return im.convert('RGB').tobytes()
# ---------- sound ----------
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).copy()
C={}
def snd(n):
    if n not in C: C[n]=load(f'ep1/web/a/snd/{n}.mp3')
    return C[n]
def add(m,x,t,v=1):
    a=int(t*SR)
    if a<0: x=x[-a:];a=0
    b=min(len(m),a+len(x))
    if b>a: m[a:b]+=x[:b-a]*v
def lp(x,fc):
    f=np.fft.rfft(x,axis=0); fr=np.fft.rfftfreq(len(x),1/SR)
    return np.fft.irfft(f/(1+(fr/fc)**4)[:,None],len(x),axis=0).astype(np.float32)
def audio():
    dur=N/60; M=int(dur*SR)
    amb=np.zeros((M,2),np.float32)
    for k,(n,s,d,*_) in enumerate(E):
        ev=json.load(open(f'cap/{n}/ev.json'))['ev']; L=int((T[k+1]-T[k])/60*SR); t0=T[k]/60
        pre=int(.12*SR); seg=np.zeros((L+SR,2),np.float32)
        for e in ev:
            if e[1]!='p': continue
            t=e[0]/60-s
            if not -.05<=t<(L/SR): continue
            _,_,name,v,rate,pan=e
            try: x=snd(name)
            except Exception: continue
            if abs(rate-1)>.01:
                idx=np.arange(0,len(x)-1,rate); x=np.stack([np.interp(idx,np.arange(len(x)),x[:,c]) for c in (0,1)],1).astype(np.float32)
            x=x*np.array([min(1,1-pan),min(1,1+pan)],np.float32)
            add(seg,x,max(0,t),v*.9)
        if n in('turtle','ride') and s<8: seg=lp(seg,2600)
        names={e[2] for e in ev if e[1]=='l'}
        for name in names:
            pts=[(e[0]/60,e[3]) for e in ev if e[1]=='l' and e[2]==name]
            step=480; g=np.zeros((L+pre)//step+2); cur=0
            for t,v in pts:
                if t<=s: cur=v
            for j in range(len(g)):
                t=s-pre/SR+j*step/SR
                tv=cur
                for tt,v in pts:
                    if s<tt<=t: tv=v
                g[j]=tv if j==0 else g[j-1]+(tv-g[j-1])*.12
            if g.max()<.01: continue
            x=snd(name); st=(k*7919*37)%len(x)
            y=np.tile(x,(L//len(x)+3,1))[st:st+L]
            env=np.interp(np.arange(L)+pre,np.arange(len(g))*step,g).astype(np.float32)
            seg[:L]+=y*env[:,None]*.9
        e=np.ones(len(seg),np.float32); f=int(.09*SR); e[:f]=np.linspace(0,1,f); e[L:L+f*3]=np.linspace(1,0,f*3); e[L+f*3:]=0
        quietshot = E[k][6] is None
        add(amb,seg*e[:,None],t0,1.25 if quietshot else .8)
    mus=load(os.environ.get('MUSIC','music.mp3'))
    print('music',len(mus)/SR)
    mm=np.zeros((M,2),np.float32)
    src={'a':30.0,'b':52.0,'c':12.0,'d':66.0}
    k=0
    while k<len(E):
        g=E[k][6]; j=k
        while j+1<len(E) and E[j+1][6]==g: j+=1
        if g:
            a,b=T[k]/60,T[j+1]/60; L=int((b-a)*SR); off=int((src[g]%max(1,len(mus)/SR-(b-a)-1))*SR)
            x=mus[off:off+L].copy(); L=len(x)
            fi=int(.3*SR); fo=int((.12 if g in'ac' else .9)*SR)
            x[:fi]*=np.linspace(0,1,fi)[:,None]; x[-fo:]*=np.linspace(1,0,fo)[:,None]
            x*=.16/max(1e-4,np.sqrt((x**2).mean()))
            add(mm,x,a)
        k=j+1
    return amb+mm
if __name__=='__main__':
    if sys.argv[1]=='test':
        S=Image.new('RGB',(1920,270*((len(E)+3)//4)))
        for k in range(len(E)):
            S.paste(Image.frombytes('RGB',(960,540),frame((T[k]+T[k+1])//2)).resize((480,270)),((k%4)*480,(k//4)*270))
        S.save('c6.png'); print(N/60)
    else:
        p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 960x540 -r 60 -i - -c:v libx264 -preset veryfast -crf 8 -pix_fmt yuv444p mont960.mp4'.split(),stdin=subprocess.PIPE)
        with Pool(2) as pool:
            for b in pool.imap(frame,range(N),chunksize=8): p.stdin.write(b)
        p.stdin.close(); assert p.wait()==0
        amb=audio()
        base=np.fromfile('tj2_raw.f32',np.float32).reshape(-1,2)
        cut=int(50.35*SR); ov=int(.25*SR)
        a=base[:cut].copy(); a[-ov:]*=np.linspace(1,0,ov)[:,None]
        total=int((50.6+N/60+4.2)*SR); out=np.zeros((total,2),np.float32)
        add(out,a,0); ref=np.sqrt((base**2).mean()); r=np.sqrt((amb**2).mean())
        amb*=min(2.5,ref*.95/r); amb=np.tanh(amb)
        add(out,amb,50.6)
        t=base[cut:].copy(); t[:ov]*=np.linspace(0,1,ov)[:,None]; add(out,t,50.6+N/60-.25)
        out=np.tanh(out*1.02)/1.02
        out.astype(np.float32).tofile('v2_raw.f32'); print('dur',total/SR,'ref',ref,'amb',r)
