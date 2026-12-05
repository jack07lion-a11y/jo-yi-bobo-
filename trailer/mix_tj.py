import os,sys
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[_R+'/art',_R+'/trailer']
import glob,subprocess,math,numpy as np
from scipy.signal import butter,sosfilt,lfilter
SR=48000; END=54.8; N=int(SR*END)
rng=np.random.default_rng(7)
M=os.environ.get('MUSIC','music.mp3')  # music track, not in the repo
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
def lib(key): return load([p for p in glob.glob(os.environ.get('SFX_DIR','sfx_in')+'/**/*.mp3',recursive=True) if key in p.split('/')[-1]][0])
mix=np.zeros((N,2))
def add(x,t,v=1.0,pan=0.0):
    if x.ndim==1: x=np.stack([x*min(1,1-pan),x*min(1,1+pan)],1)
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n>0: mix[i:i+n]+=x[:n]*v
def T(d): return np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'bandpass',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'highpass',fs=SR,output='sos')
    else: s=butter(o,hi,'lowpass',fs=SR,output='sos')
    return sosfilt(s,x,axis=0)
def noise(d): return rng.standard_normal(int(d*SR))
def norm(x): return x/(np.abs(x).max()+1e-9)
def env(x,a=.01,r=.1):
    n=len(x); e=np.ones(n); na=min(n,int(a*SR)); nr=min(n,int(r*SR))
    e[:na]*=np.linspace(0,1,na); e[n-nr:]*=np.linspace(1,0,nr); return x*(e if x.ndim==1 else e[:,None])
def lfo(d,f,seed):
    r=np.random.default_rng(seed); k=int(d*f)+3; return np.interp(T(d)*f,np.arange(k),r.random(k))
# ---- nature ----
def wind(d,seed,tone=500):
    out=[]
    for ch in range(2):
        n=noise(d); a=filt(n,120,tone); b=filt(n,tone,tone*2.6)
        x=a*(.4+lfo(d,.8,seed+ch))+b*lfo(d,1.3,seed+9+ch)**2*.8; out.append(x)
    return env(norm(np.stack(out,1)),.5,.6)
def chirp():
    k=rng.integers(2,6); parts=[]
    base=rng.uniform(2600,4800)
    for i in range(k):
        d=rng.uniform(.035,.09); t=T(d); f=base*(1+rng.uniform(-.3,.4)*t/d+.12*np.sin(t*rng.uniform(80,200)))
        parts.append(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**2); parts.append(np.zeros(int(rng.uniform(.015,.06)*SR)))
    return np.concatenate(parts)
def birds(t0,t1,rate,v):
    t=t0+.1
    while t<t1-.4:
        add(chirp(),t,v*rng.uniform(.4,1),rng.uniform(-.7,.7)); t+=rng.exponential(1/rate)
def river(d,seed):
    out=np.stack([norm(filt(noise(d),300,2600))*(.6+.4*lfo(d,5,seed+c))*.35 for c in range(2)],1)
    for _ in range(int(d*38)):
        dd=rng.uniform(.015,.05); t=T(dd); f=rng.uniform(400,1500)*(1+t/dd*rng.uniform(.4,1.2))
        b=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/dd*4)*rng.uniform(.04,.22); i=rng.integers(0,len(out)-len(b)); p=rng.uniform(0,1); out[i:i+len(b),0]+=b*(1-p); out[i:i+len(b),1]+=b*p
    return env(out,.25,.4)
def meow(p=1.0,d=.55):
    t=T(d); u=t/d
    f=p*np.interp(u,[0,.25,.6,1],[520,780,690,430])*(1+.012*np.sin(2*np.pi*22*t))
    ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(k*ph)*a for k,a in ((1,1),(2,.7),(3,.5),(4,.25),(5,.15),(6,.08)))
    a=filt(x,700,1500); b=filt(x,1800,3200); w=np.interp(u,[0,.3,1],[.2,1,.1])
    y=x*.25+a*w*1.2+b*(1-w)*.6
    return norm(y*np.interp(u,[0,.12,.5,1],[0,1,.85,0])**1.3)
def bell():
    t=T(.5); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in ((3150,9),(4720,13),(6230,18)))/3
def quack():
    d=.14; t=T(d); f=np.linspace(430,300,len(t)); x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)); return norm(filt(x,600,1900))*np.sin(np.pi*t/d)
def step(kind='grass'):
    d=.13; t=T(d)
    low=np.sin(2*np.pi*rng.uniform(70,105)*t)*np.exp(-t*45)
    if kind=='grass': hi=norm(filt(noise(d),1400,5200))*np.exp(-t*34)*np.minimum(1,t/.012)*.55
    else: hi=norm(filt(noise(d),700,3200))*np.exp(-t*55)*.7
    return low*.8+hi
def steps(t0,t1,per,v,kind='grass'):
    t=t0
    while t<t1: add(step(kind),t+rng.uniform(-.012,.012),v*rng.uniform(.75,1),rng.uniform(-.15,.15)); t+=per
def thud(f=75,d=.45):
    t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+np.exp(-t*30)))/SR)*np.exp(-t*11)+norm(filt(noise(d),None,900))*np.exp(-t*22)*.5
def splash(d=.7,big=1.0):
    t=T(d); x=norm(filt(noise(d),500,6500))*np.minimum(1,t/.015)*np.exp(-t*7/big)
    for _ in range(26):
        dd=.03; tt=T(dd); i=rng.integers(int(.05*SR),len(x)-len(tt)); x[i:i+len(tt)]+=np.sin(2*np.pi*np.cumsum(rng.uniform(600,1800)*(1+tt/dd))/SR)*np.exp(-tt*130)*.35
    return x
def swish(d=.45,lo=300,hi=1800):
    t=T(d); return norm(filt(noise(d),lo,hi))*np.sin(np.pi*t/d)**2
def gravel(d):
    x=norm(filt(noise(d),250,1800))*.45*(.6+.4*lfo(d,14,3))
    for _ in range(int(d*110)):
        dd=.018; tt=T(dd); i=rng.integers(0,len(x)-len(tt)); x[i:i+len(tt)]+=filt(noise(dd),1200,6000)*np.exp(-tt*300)*rng.uniform(.2,.9)
    return env(x,.08,.2)
def drag(d):
    x=norm(filt(noise(d),110,900)); sq=np.sin(2*np.pi*np.cumsum(180+90*lfo(d,7,5))/SR)
    am=.35+.65*(lfo(d,22,6)>.45)
    return env(x*am+filt(sq*lfo(d,4,8)**3,200,1400)*.5,.08,.12)
def grind(d,seed):
    x=norm(filt(noise(d),50,520))*(.25+lfo(d,16,seed)**2)+norm(filt(noise(d),900,2600))*(lfo(d,38,seed+1)>.8)*.18
    return env(x,.15,.25)
def rumble(d):
    t=T(d); x=np.sin(2*np.pi*36*t)+.7*np.sin(2*np.pi*43.4*t)+.45*np.sin(2*np.pi*65.5*t)*lfo(d,.7,4)
    br=norm(np.cumsum(noise(d))-0); br=norm(filt(br,28,160))
    return env(norm(x*.5+br*1.4)*(.6+.4*np.sin(2*np.pi*.58*t)),1.4,1.2)
def hum(d,f=62):
    t=T(d); ff=f*(1+.06*np.sin(np.pi*t/d*2)+.012*np.sin(2*np.pi*5*t)); ph=2*np.pi*np.cumsum(ff)/SR
    x=sum(np.sin(k*ph)/k for k in range(1,14))
    y=filt(x,None,260)+filt(x,320,520)*1.6+filt(x,800,1000)*.5
    return norm(y)*np.sin(np.pi*t/d)**1.4
# ---- speech bubbles: soft syllable blips, one pitch per voice ----
def blip(f):
    d=.062; t=T(d); ff=f*rng.uniform(.88,1.16); ph=2*np.pi*ff*t*(1+t*rng.uniform(-1.5,1.5))
    x=np.sin(ph)+.45*np.sin(2*ph)+.22*np.sin(3*ph)
    return filt(x,None,2400)*np.sin(np.pi*t/d)**1.5/1.5
def talk(t,text,f,v=.14,pan=0):
    add(lib('Button 1')[:int(.25*SR)],t,.16,pan)
    for i in range(0,len(text),3):
        if text[i] not in ' .,!?…\n': add(blip(f),t+.12+i/30,v,pan)
# ---- gentle strings and plucks for the quiet part ----
def pluck(f,d=1.8):
    n=int(d*SR); p=int(SR/f); buf=rng.uniform(-1,1,p); buf=filt(buf,None,3800,1)
    x=np.zeros(n); x[:p]=buf
    a=np.zeros(p+2); a[0]=1; a[p]=-.4975; a[p+1]=-.4975
    x=lfilter([1],a,x)
    return env(norm(x),.002,.4)
def pad(freqs,d):
    t=T(d); out=np.zeros((len(t),2))
    for f in freqs:
        for c,det in enumerate((.997,1.003)):
            ph=2*np.pi*f*det*t+.3*np.sin(2*np.pi*4.6*t)
            out[:,c]+=np.sin(ph)+.28*np.sin(2*ph)+.12*np.sin(3*ph)
    return env(norm(out),min(1.2,d/3),min(1.4,d/3))
def nt(s): return 440*2**((s-69)/12)
# ---------- timeline ----------
m=load(M)
def cut(a,b,fi=.02,fo=.5): return env(m[int(a*SR):int(b*SR)].copy(),fi,fo)
# music: opening under the village, then thins out as the river dies
a=cut(0,9.9,.6,2.0); k=int(8.0*SR); lp=filt(a,None,700); w=np.clip((np.arange(len(a))-k)/(1.2*SR),0,1)[:,None]; a=a*(1-w)+lp*w
add(a,0,.40)
add(lib('Airy Sweep Intro'),0,.35)
# A hill
add(wind(8.6,1,420),0,.07); birds(0,4.6,2.4,.10)
add(meow(1.08),1.2,.20,.4); add(bell(),1.35,.05,.4); steps(1.4,3.2,.2,.07); add(meow(.96,.4),3.55,.17,-.1)
# B village
add(river(4.8,11),4.3,.34); birds(4.6,8.2,1.4,.07)
for t,p in ((5.2,.3),(5.38,.32),(6.7,.1),(7.5,-.1),(7.66,-.08)): add(quack(),t,.075,p)
steps(4.8,7.9,.19,.06)
add(lib('Swish Tail'),4.4,.3)
# C the river dies
r=river(4.0,12); r*=np.interp(np.arange(len(r))/SR,[0,.6,3.3,4],[1,1,0,0])[:,None]; add(r,8.4,.34)
add(wind(8.9,21,700),8.4,.13)
add(pad([nt(45),nt(52),nt(57),nt(60)],6.0),8.6,.13)
add(lib('Tension Riser')[-int(1.45*SR):],8.2+1.45-1.45,.28); add(lib('Impact Low Boom'),9.65,.5)
talk(10.9,'Модарҷон, ташнаам…',470,.13,-.35); talk(12.45,'Дарё хушк шуд…',150,.17,.35)
for t,s in ((10.2,69),(11.6,67),(12.9,64)): add(pluck(nt(s)),t,.10,.2)
# D lookout
add(lib('Deep Whoosh'),13.6,.35); add(wind(3.4,31,620),13.7,.3)
add(pad([nt(41),nt(48),nt(57),nt(64)],4.2),13.6,.13)
for t,s in ((14.2,69),(14.75,72),(15.3,76),(16.0,74)): add(pluck(nt(s),2.2),t,.15,-.15)
add(meow(.82,.7),15.55,.12,.2)
# E grandfather and grandson
add(wind(8.6,41,380),16.7,.06); birds(16.9,24.8,.8,.055)
for st,ch in ((16.8,[45,52,60,64]),(19.4,[41,48,57,60]),(21.9,[43,50,59,62])): add(pad([nt(c) for c in ch],3.2),st,.085)
for i,s in enumerate((69,72,71,69,64,67,69,65,69,72,74,71,67,71,74,76)): add(pluck(nt(s-0),1.6),16.95+i*.47+(.06 if i%2 else 0),.085,.25 if i%2 else -.25)
talk(16.8+.9,'Писарам, оби деҳа хушк шуда истодааст.',135,.17,-.3)
talk(16.8+3.3,'Ман пир шудам. Сарчашмаро ту ёб.',128,.17,-.3)
talk(16.8+6.05,'Хуб, бобоҷон. Меравам!',255,.15,.3)
add(lib('Sparkle'),23.7,.16); add(meow(1.15,.35),24.35,.13,.4)
# F departure: the road theme begins
road=np.concatenate([cut(0,14.6,.35,.6)])
add(cut(0,14.9,.3,.9),24.75,.50)
add(lib('Airy Sweep Intro'),24.6,.4); add(swish(.35,600,3000),25.2,.22); add(thud(110,.25),25.45,.18)
talk(25.3,'Сафарат бехатар!',135,.17,.3)
steps(25.65,27.55,.37,.2); add(meow(1.2,.35),25.85,.14); add(bell(),26.0,.05)
birds(24.8,27.6,1.6,.07)
# G the road
G=27.6; starts=[0,1.5,3.2,5.0,6.5,8.4]
for s in starts: add(lib('Swish Short'),G+s-.12,.42)
steps(G+.05,G+1.45,.25,.3)
g=G+1.5
steps(g,g+.5,.25,.28,'rock'); add(swish(.6,350,2200),g+.55,.28); add(meow(1.35,.22),g+.22,.12); add(thud(80),g+1.16,.38); add(gravel(.35),g+1.18,.16); steps(g+1.35,g+1.68,.24,.25,'rock')
g=G+3.2
for i in range(5): add(step('rock'),g+.08+i*.23,.34); add(gravel(.12),g+.14+i*.23,.09)
add(swish(.3,300,1500),g+.32,.18); add(thud(95,.3),g+1.36,.3); steps(g+1.45,g+1.78,.33,.22)
g=G+5.0
add(gravel(1.5),g,.4,-.1); add(swish(1.4,200,900),g,.15)
g=G+6.5
add(river(1.95,51),g,.4); add(splash(.8),g,.2)
for s in (.15,1.0,1.72): add(swish(.4,350,1500),g+s,.22,-.3); add(splash(.3,.5),g+s+.18,.09,-.3)
add(splash(.45,.7),g+.55,.2,.35); add(splash(.6),g+1.15,.2,.5)
g=G+8.4
add(lib('Click Double'),g+.22,.55); add(drag(1.25),g+.28,.34); 
for i in range(5): add(step('rock'),g+.35+i*.26,.2)
add(thud(62,.6),g+1.52,.6); add(gravel(.3),g+1.55,.18); add(lib('Confirm Tap'),g+1.6,.35); steps(g+1.85,g+2.75,.34,.25); add(meow(1.1,.3),g+1.62,.11)
# H the giant
H=38.8
add(lib('Deep Impact'),H-.1,.35)
add(rumble(12.0),H,.30); add(wind(11.8,61,340),H,.09)
steps(H+.05,H+2.3,.37,.19)
for t0,v in ((.12,.55),(1.85,.62),(5.9,.85)):
    add(lib('Impact Deep Hit'),H+t0-.02,v*.6); add(thud(46,.9),H+t0,v); add(gravel(.55),H+t0+.03,.2,.35)
for s,d in ((.5,1.1),(2.1,1.1),(3.7,1.2),(5.0,.9),(6.4,.8),(7.7,.9),(9.3,.9)): add(grind(d,int(s*10)),H+s,.19,.35)
add(lib('Whoosh Rise Long'),H+1.95,.55); add(lib('Deep Whoosh'),H+2.45,.55)
add(pad([nt(33),nt(40),nt(45),nt(46)],5.5),H+2.4,.15)
add(meow(.72,.5),H+2.35,.2,-.3); add(swish(.25,900,3500),H+2.5,.15,-.3)
add(hum(2.2,58),H+3.2,.34,.35)
talk(H+3.5,'Ин… кист?',255,.17,-.3)
add(hum(1.8,70),H+5.25,.22,.35)
talk(H+6.15,'Раҳмат!',265,.18,-.2)
add(hum(1.5,84),H+7.05,.27,.35)
for i,s in enumerate((57,64,69)): add(pluck(nt(s),2.4),H+7.0+i*.22,.17,.1)
steps(H+6.75,H+7.15,.33,.22); steps(H+7.15,H+9.7,.25,.2); steps(H+9.75,H+11.7,.27,.17); add(wind(.01 if False else 1.4,70,800),H+10.2,.1)
add(lib('Airy Sweep Intro'),H+10.65,.45); birds(H+9.9,H+11.8,3,.09)
# I title
I=50.6
add(env(m[int(21.0*SR):int((21.0+4.45)*SR)].copy(),.35,1.3),I-.25,.50)
add(lib('Grand Hit'),I+.48,.6); add(lib('Sparkle'),I+.75,.3); add(lib('Button 1'),I+1.72,.3)
add(river(4.2,81),I,.12); birds(I,END-.3,2,.08); add(meow(1.1,.45),I+2.5,.18,.5); add(bell(),I+2.62,.05,.5)
mix*=1
mix=filt(mix,28,None,2)
mix/=max(1,np.abs(mix).max()/1.6)
mix=np.tanh(mix*1.05)/1.05
mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
mix.astype(np.float32).tofile('tj_raw.f32')
base=['ffmpeg','-hide_banner','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','tj_raw.f32']
import json,re
r=subprocess.run(base+['-af','loudnorm=I=-15:TP=-1.2:LRA=14:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
af=f"loudnorm=I=-15:TP=-1.2:LRA=14:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000"
subprocess.run(base+['-v','error','-af',af,'-c:a','aac','-b:a','192k','audio_tj.m4a'],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-i','audio_tj.m4a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print(r[-500:])
