# audio for ig.py: game menu music + the game's own sounds, synced to the 30 s cut.  python3 ig_mix.py out.wav
import os,sys,subprocess,numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/ep1/web/a/snd/'
SR=48000; DUR=30.0; N=int(SR*DUR); mix=np.zeros((N,2)); rng=np.random.default_rng(3)
def load(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',R+n+'.mp3','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
def add(x,t,v=1.0,fi=0,fo=0,dur=None):
    x=x.copy()
    if dur: x=x[:int(dur*SR)]
    if fi: k=min(len(x),int(fi*SR)); x[:k]*=np.linspace(0,1,k)[:,None]
    if fo: k=min(len(x),int(fo*SR)); x[-k:]*=np.linspace(1,0,k)[:,None]
    i=int(t*SR); n=min(len(x),N-i)
    if n>0: mix[i:i+n]+=x[:n]*v
def steps(t0,t1,dt,kind,v=.5):
    t=t0; i=0
    while t<t1: add(load(f'step_{kind}{i%3}'),t,v*rng.uniform(.8,1.1)); t+=dt; i+=1
# music: menu loop, crossfaded, swelling to the title
m=load('menu'); add(m,0,.5,fi=1.0); add(m,22.4,.5,fi=2.0)
mix[:]*=np.minimum(1,np.linspace(0,1,N)[:,None]*0+1)
# ambience
add(load('forest'),0,.35,fi=.8,fo=1.5,dur=11); add(load('forest'),9.5,.3,fo=1.5,dur=5); add(load('river'),11.6,.5,fi=.5,fo=1.2,dur=4.8)
add(load('rumble'),16.2,.45,fi=1,fo=2,dur=6); add(load('grove'),23.2,.35,fi=1,fo=2.5,dur=6.8)
# gameplay
steps(3.5,5.3,.3,'grass',.4); steps(5.55,6.9,.2,'grass',.55)
add(load('meow'),5.9,.6)
add(load('jump'),7.1,.5); add(load('jump'),7.45,.7); add(load('land'),8.05,.7)
steps(8.65,8.95,.22,'rock',.5); add(load('jump'),8.9,.5); add(load('land'),9.75,.6); steps(9.9,10.35,.25,'rock',.45)
add(load('slide'),10.4,.6,dur=1.5,fo=.2)
add(load('splash2'),12.45,.7); add(load('creak'),12.0,.35,dur=1.2); add(load('splash'),12.7,.35)
add(load('drag'),14.05,.55,dur=1.3,fo=.2); add(load('thud'),15.3,.5); steps(15.55,16.15,.22,'wood',.5)
# giant + title
add(load('v_giant'),17.1,.7); add(load('good'),19.75,.5)
for k,t in enumerate((24.1,24.4,24.7,25.0)): add(load(f'note{k}'),t,.45,dur=1.6,fo=.5)
add(load('bell'),25.2,.5); add(load('meow2'),27.2,.5)
# master: fade out, soft limit
mix*=np.minimum(1,np.minimum(DUR-np.arange(N)/SR,10)/1.4)[:,None]
mix=np.tanh(mix*1.1)/np.tanh(1.1); mix*=.89/max(1e-9,np.abs(mix).max())
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-',sys.argv[1]],input=mix.astype(np.float32).tobytes(),check=True)
