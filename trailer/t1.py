# Trailer 1 — opening of «Ҷӯйи бобо». 30 s, no gameplay, no text burned in (captions are drawn by the game, so they follow the language).
# python3 t1.py test 1 5 9 ..   -> contact sheet     python3 t1.py render out.mp4 [audio.wav]
import os,sys,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw
import tj
from tj import ease,lerp,zoom,overlay,put,C,A,B
FPS=30; END=30.0; N=int(END*FPS); BAR=64
def clamp(v,a,b): return max(a,min(b,v))
def big(im): return im if im.size==(960,540) else im.resize((960,540),Image.NEAREST)
# ---- the closing shot: the spring lake at sunrise, hero and cat from behind
def sI_clean(t):
    import render as R1
    c=R1.scene1(min(3.7,t*.62+.2))
    tj.man(c,408,254,tj.flip(A.hero(2,'idle',t)),True); tj.puss(c,372,258,A.cat('sit',t),True)
    overlay(c,'ffb870',.10*ease(t/1.2))
    return c
def shot_valley(t):  return zoom(tj.valley(t+.4,70+ease(t/4.2)*58,1.0,0.0,tj.life_happy),1.22+.08*ease(t/4.2),250,200)
def shot_dry(t):     return zoom(tj.sC(t),1.26+.1*ease(t/5.0),170+t*6,200)
def shot_hill(t):    return zoom(tj.sE(t+1.4),1.7+.35*ease(t/4.6),258,176)
def shot_leave(t):   return zoom(tj.sF(t+.3),1.0+.14*ease(t/2.8),250-t*28,190)
def shot_giant(t):   return zoom(tj.sH(t+.8),1.0+.10*ease(t/8.0),300,150)
def shot_title(t):   return zoom(sI_clean(t),1.12-.12*ease(t/5.2),236,150)
# name, function, start, duration
SH=[('valley',shot_valley,0.0,4.3),('dry',shot_dry,4.1,5.1),('hill',shot_hill,9.0,4.4),('leave',shot_leave,13.2,2.9),
    ('giant',shot_giant,15.9,8.2),('title',shot_title,23.9,6.1)]
def grade(im,t,k):
    a=np.asarray(im.convert('RGB'),np.float32)
    h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w]
    r=np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2)); vig=1-.42*np.clip(r-.55,0,1)**1.4
    a*=vig[...,None]
    a=(a-128)*1.06+128                               # a little more contrast
    if k=='dry': a[...,0]*=1.03; a[...,2]*=.95
    rng=np.random.default_rng(int(t*FPS)); a+=rng.normal(0,2.6,a.shape[:2])[...,None]   # film grain
    a=np.clip(a,0,255).astype(np.uint8)
    a[:BAR]=0; a[h-BAR:]=0                             # cinemascope bars
    return a
def flash(a,u):
    if u>0: a[:]=np.clip(a.astype(np.float32)*(1-u)+255*u,0,255).astype(np.uint8)
def frame(i):
    t=i/FPS; live=[]
    for k,(n,fn,s,d) in enumerate(SH):
        if s-.22<=t<s+d+.0: live.append((n,fn,s,d,k))
    pick=live[-1] if len(live)>1 and t<live[-1][2]+.22 else live[0] if len(live)==1 else live[-1]
    # dissolve: while the next shot is in its first .22 s the previous one fades out
    if len(live)>1:
        a,b=live[0],live[1]; u=ease((t-(b[2]-.22))/.22)
        fa=big(a[1](clamp(t-a[2],0,a[3]+.3))); fb=big(b[1](clamp(t-b[2],0,b[3]))) if t>=b[2] else big(b[1](0))
        im=Image.blend(fa.convert('RGB'),fb.convert('RGB'),u); nm=b[0]
    else:
        n,fn,s,d,k=pick; im=big(fn(clamp(t-s,0,d+.3))).convert('RGB'); nm=n
    arr=grade(im,t,nm)
    if abs(t-16.4)<.1: flash(arr,(1-abs(t-16.4)/.1)*.55)            # the giant opens his eyes
    f=0
    if t<.8: f=1-t/.8
    if t>END-.7: f=(t-(END-.7))/.7
    if f>0: arr=(arr*(1-f)).astype(np.uint8)
    return arr
def raw(i): return frame(i).tobytes()
if __name__=='__main__':
    if sys.argv[1]=='test':
        ts=[float(v) for v in sys.argv[2:]]; W=2
        S=Image.new('RGB',(W*960,540*((len(ts)+W-1)//W)))
        for n,t in enumerate(ts): S.paste(Image.fromarray(frame(int(t*FPS))),((n%W)*960,(n//W)*540))
        S.save('/tmp/claude-0/s/174577653463/scratchpad/t1_test.png')
    else:
        out=sys.argv[2]; aud=sys.argv[3] if len(sys.argv)>3 else None
        cmd=f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 960x540 -r {FPS} -i - '+(f'-i {aud} ' if aud else '')+f'-c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p '+('-c:a aac -b:a 160k -shortest ' if aud else '')+f'-movflags +faststart {out}'
        p=subprocess.Popen(cmd,shell=True,stdin=subprocess.PIPE)
        with Pool(os.cpu_count()) as pool:
            for b in pool.imap(raw,range(N),chunksize=4): p.stdin.write(b)
        p.stdin.close(); assert p.wait()==0
