# «Ҷӯйи бобо» — 30 s vertical (9:16) gameplay trailer for Instagram, built from the game's real sprites.
#   python3 ig.py test t1 t2 ..   -> ig_test.png contact sheet   |   python3 ig.py render out_silent.mp4
import os,sys
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[_R+'/art',_R+'/trailer']
import math,subprocess,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import tj
tj.key=lambda *a,**k:None  # touch game: no keyboard hint
FPS=30; DUR=30.0; N=int(FPS*DUR); W,H=1080,1920
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F11=ImageFont.truetype(SANS,11)
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
# ---- timeline: (global start, length, kind, local offset) ----
SEG=[(0.0,3.0,'C',1.7),(3.0,2.4,'F',0.3),(5.4,10.8,'G',0.0),(16.2,7.2,'H',2.6),(23.4,6.6,'I',0.0)]
CAPS=[(0.4,2.9,'','Дарё хушк шуд…'),(3.1,5.3,'','Сарчашмаро ту ёб'),
 (5.5,6.9,'→','Бидав'),(6.95,8.55,'↑','Ҷаҳид'),(8.65,10.35,'↑','Боло шав'),(10.45,11.85,'↘','Лағз'),
 (11.95,13.75,'','Бо гурба аз дарё гузар'),(13.85,16.1,'←','Кашида гузар'),
 (16.5,19.6,'','Нигаҳбони азими кӯҳ'),(19.9,23.0,'','Ҳар қарор муҳим аст'),(26.0,30.0,'','Ба зудӣ')]
# camera keyframes: global time, centre x (960-space), crop width
_K=[(0,480,720),(3.0,480,720),(3.0,600,760),(5.4,600,760),(5.4,440,640),(6.9,540,640),(6.9,400,640),(7.45,560,640),(8.0,650,640),(8.6,700,640),
 (8.6,560,600),(10.4,560,600),(10.4,400,700),(11.9,700,700),(11.9,470,700),(13.8,490,700),(13.8,340,720),(15.0,470,720),(16.2,640,720),(16.2,560,800),(23.4,560,800),(23.4,480,860),(30,480,860)]
KT=[k[0] for k in _K]; KC=[k[1] for k in _K]; KW=[k[2] for k in _K]
def scene(t):
    for s,d,k,o in SEG:
        if t<s+d or k=='I':
            lt=t-s+o
            if k=='F': return tj.render_scene('F',tj.sF,lt),lt
            if k=='H': return tj.render_scene('H',tj.sH,lt),lt
            fn={'C':tj.sC,'G':tj.sG,'I':tj.sI}[k]; c=fn(lt)
            if c.size!=(960,540): c=c.resize((960,540),Image.NEAREST)
            return c,lt
def caption(t0,t1,arrow,text,t):
    u=min((t-t0)/.22,(t1-t)/.18,1)
    if u<=0: return None
    s=5 if len(text)>16 else 6
    im=Image.new('RGBA',(190,20),(0,0,0,0)); d=ImageDraw.Draw(im); d.fontmode='1'
    full=(arrow+' ' if arrow else '')+text; w=int(d.textlength(full,font=F11))
    x=(190-w)//2
    if arrow:
        d.text((x,3),arrow,font=F11,fill=(255,208,96,255),stroke_width=1,stroke_fill=(44,28,40,255)); x+=int(d.textlength(arrow+' ',font=F11))
    d.text((x,3),text,font=F11,fill=(255,250,236,255),stroke_width=1,stroke_fill=(44,28,40,255))
    big=im.resize((190*s,20*s),Image.NEAREST); a=np.array(big); a[...,3]=(a[...,3]*ease(u)).astype(np.uint8)
    return Image.fromarray(a),int((1-ease(u))*30)
LOGO=tj.TITLE.resize((tj.TITLE.width*3,tj.TITLE.height*3),Image.NEAREST)
def frame(i):
    t=i/FPS; src,lt=scene(t)
    # blurred backdrop from the same frame
    bg=src.convert('RGB').crop((330,0,630,540)).resize((54,96),Image.BOX).filter(ImageFilter.GaussianBlur(2)).resize((W,H),Image.BICUBIC)
    a=np.asarray(bg).astype(np.float32)*.42; yy=np.linspace(-1,1,H)[:,None,None]; a*=1-.35*yy**2
    out=Image.fromarray(a.astype(np.uint8)).convert('RGBA')
    # foreground, slow push-in
    w=float(np.interp(t,KT,KW)); cx=float(np.interp(t,KT,KC)); cx=max(w/2,min(960-w/2,cx)); box=(cx-w/2,0,cx+w/2,540); fh=int(540*W/w)
    fg=src.convert('RGB').resize((W,fh),Image.BICUBIC,box=box).convert('RGBA')
    y0=int(900-fh/2)
    d=ImageDraw.Draw(out); d.rectangle([0,y0-6,W,y0+fh+5],fill=(20,12,28,255)); d.line([0,y0-6,W,y0-6],fill=(224,180,110,255),width=3); d.line([0,y0+fh+5,W,y0+fh+5],fill=(224,180,110,255),width=3)
    out.alpha_composite(fg,(0,y0))
    # brand + captions
    if 2.8<t<23.4:
        la=ease(min((t-2.8)/.5,(23.4-t)/.4)); l=np.array(LOGO); l[...,3]=(l[...,3]*la).astype(np.uint8); out.alpha_composite(Image.fromarray(l),((W-LOGO.width)//2,215))
    for t0,t1,ar,tx in CAPS:
        r=caption(t0,t1,ar,tx,t)
        if r:
            im,dy=r; y=1440+dy
            if tx=='Ба зудӣ': y=1500+dy
            out.alpha_composite(im,((W-im.width)//2,y))
    # dips between segments, intro / outro fade
    f=0
    if t<.4: f=1-t/.4
    for s,dd,k,o in SEG[1:]:
        e=abs(t-s); f=max(f,1-e/.14) if e<.14 else f
    if t>DUR-.6: f=max(f,(t-(DUR-.6))/.6)
    if f>0: out.alpha_composite(Image.new('RGBA',(W,H),(12,8,20,int(255*min(1,f)))))
    return out.convert('RGB')
def raw(i): return frame(i).tobytes()
if __name__=='__main__':
    if sys.argv[1]=='test':
        ts=[float(v) for v in sys.argv[2:]]; S=Image.new('RGB',(540*len(ts),960))
        for n,t in enumerate(ts): S.paste(frame(int(t*FPS)).resize((540,960),Image.BOX),(n*540,0))
        S.save('ig_test.png')
    else:
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
        with Pool(4) as pool:
            for b in pool.imap(raw,range(N),chunksize=4): p.stdin.write(b)
        p.stdin.close(); assert p.wait()==0
