# shared trailer engine: shots with dissolves, cinemascope bars, grain, vignette.  See t2.py for a user.
import os,sys,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from PIL import Image
import tj
from tj import ease,lerp,zoom,overlay,C,A,B
FPS=30; BAR=64
def clamp(v,a,b): return max(a,min(b,v))
def big(im): return im if im.size==(960,540) else im.resize((960,540),Image.NEAREST)
class Trailer:
    def __init__(s,shots,end,tint=None,flashes=(),vig=.42,dip=.8):
        s.SH=shots; s.END=end; s.N=int(end*FPS); s.tint=tint or {}; s.flashes=flashes; s.vig=vig; s.dip=dip
    def grade(s,im,t,k):
        a=np.asarray(im.convert('RGB'),np.float32); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w]
        r=np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2)); a*=(1-s.vig*np.clip(r-.55,0,1)**1.4)[...,None]
        a=(a-128)*1.06+128
        m=s.tint.get(k)
        if m: a*=np.array(m,np.float32)
        a+=np.random.default_rng(int(t*FPS)).normal(0,2.6,a.shape[:2])[...,None]
        a=np.clip(a,0,255).astype(np.uint8); a[:BAR]=0; a[h-BAR:]=0; return a
    def frame(s,i):
        t=i/FPS; live=[(n,fn,st,d) for n,fn,st,d in s.SH if st-.22<=t<st+d]
        if len(live)>1 and t<live[-1][2]+.22:
            a,b=live[0],live[1]; u=ease((t-(b[2]-.22))/.22)
            fa=big(a[1](clamp(t-a[2],0,a[3]+.3))); fb=big(b[1](clamp(t-b[2],0,b[3]))) if t>=b[2] else big(b[1](0))
            im=Image.blend(fa.convert('RGB'),fb.convert('RGB'),u); nm=b[0]
        else:
            n,fn,st,d=live[-1]; im=big(fn(clamp(t-st,0,d+.3))).convert('RGB'); nm=n
        arr=s.grade(im,t,nm)
        for ft in s.flashes:
            if abs(t-ft)<.1: arr=np.clip(arr.astype(np.float32)*(1-(1-abs(t-ft)/.1)*.55)+255*(1-abs(t-ft)/.1)*.55,0,255).astype(np.uint8)
        f=0
        if t<s.dip: f=1-t/s.dip
        if t>s.END-.7: f=(t-(s.END-.7))/.7
        if f>0: arr=(arr*(1-f)).astype(np.uint8)
        return arr
    def raw(s,i): return s.frame(i).tobytes()
def run(tr,name):
    global _TR; _TR=tr
    if sys.argv[1]=='test':
        ts=[float(v) for v in sys.argv[2:]]; W=2; S=Image.new('RGB',(W*960,540*((len(ts)+W-1)//W)))
        for n,t in enumerate(ts): S.paste(Image.fromarray(tr.frame(int(t*FPS))),((n%W)*960,(n//W)*540))
        S.save(f'/tmp/claude-0/s/174577653463/scratchpad/{name}_test.png')
    else:
        out=sys.argv[2]; aud=sys.argv[3] if len(sys.argv)>3 else None
        cmd=f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 960x540 -r {FPS} -i - '+(f'-i {aud} ' if aud else '')+'-c:v libx264 -preset slow -crf 29 -pix_fmt yuv420p '+('-c:a aac -b:a 96k -shortest ' if aud else '')+f'-movflags +faststart {out}'
        p=subprocess.Popen(cmd,shell=True,stdin=subprocess.PIPE)
        with Pool(os.cpu_count()) as pool:
            for b in pool.imap(_raw,range(tr.N),chunksize=4): p.stdin.write(b)
        p.stdin.close(); assert p.wait()==0
_TR=None
def _raw(i): return _TR.raw(i)
