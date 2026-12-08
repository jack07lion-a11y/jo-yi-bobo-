# small synthesiser shared by the trailers: plucked dutar-like strings, pads, swells, heartbeat; plus the game's own sound files
import os,glob,subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng=np.random.default_rng(11)
class Mix:
    def __init__(s,dur): s.N=int(dur*SR); s.m=np.zeros((s.N,2))
    def add(s,x,t,v=1.0,pan=0.0):
        if x.ndim==1: x=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1)
        i=int(t*SR)
        if i<0: x=x[-i:]; i=0
        n=min(len(x),s.N-i)
        if n>0: s.m[i:i+n]+=x[:n]*v
    def save(s,path,peak=.89):
        m=s.m; m=np.tanh(m*1.1)/np.tanh(1.1); m=m/(np.abs(m).max()+1e-9)*peak
        pcm=(m*32767).astype('<i2'); import wave
        w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
def tt(d): return np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'bandpass',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'highpass',fs=SR,output='sos')
    else: s=butter(o,hi,'lowpass',fs=SR,output='sos')
    return sosfilt(s,x,axis=0)
def noise(d): return rng.standard_normal(int(d*SR))
def env(x,a=.01,r=.1):
    n=len(x); e=np.ones(n); na=min(n,int(a*SR)); nr=min(n,int(r*SR))
    e[:na]*=np.linspace(0,1,max(na,1)); e[n-nr:]*=np.linspace(1,0,max(nr,1)); return x*(e if x.ndim==1 else e[:,None])
def curve(d,pts):
    """volume curve through (time,value) points"""
    t=tt(d); xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; return np.interp(t,xs,ys)
def pluck(f,d=2.2,bright=.5,decay=.9965):
    n=int(SR/f); buf=rng.uniform(-1,1,n)*bright+np.sin(np.arange(n)/n*2*np.pi)*(1-bright)
    out=np.empty(int(d*SR)); 
    for i in range(len(out)):
        j=i%n; out[i]=buf[j]; buf[j]=decay*.5*(buf[j]+buf[(j+1)%n])
    return env(filt(out,60,6000),.002,.3)
def pad(freqs,d,v=.2):
    t=tt(d); x=0
    for f in freqs:
        for dt in (-.4,0,.5): x=x+np.sin(2*np.pi*(f+dt)*t)+.4*np.sin(4*np.pi*(f+dt)*t)
    return filt(x,70,2500)*v/ (len(freqs)*3)
def swell(d,lo=300,hi=3000,v=.5):
    x=filt(noise(d),lo,hi)*curve(d,[(0,0),(d*.85,1),(d,0)]); return x*v
def boom(d=2.4,f=48,v=1.0):
    t=tt(d); x=np.sin(2*np.pi*(f+60*np.exp(-t*6))*t)*np.exp(-t*2.2); return x*v
def heart(v=1.0):
    t=tt(.35); return np.sin(2*np.pi*55*t)*np.exp(-t*16)*v
def lib(key,gain=1.0):
    p=glob.glob(_R+'/ep1/web/a/snd/'+key+'*.mp3')[0]
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).astype(np.float64)*gain
def loop_to(x,d):
    n=int(d*SR); k=int(np.ceil(n/len(x))); y=np.tile(x,k)[:n]; return y
# D dorian pentatonic-ish scale (Hz)
D={'D2':73.4,'A2':110,'D3':146.8,'F3':174.6,'G3':196,'A3':220,'C4':261.6,'D4':293.7,'F4':349.2,'G4':392,'A4':440,'C5':523.3,'D5':587.3,'E4':329.6,'E5':659}
