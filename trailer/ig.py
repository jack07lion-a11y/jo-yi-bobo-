# «Ҷӯйи бобо» — 30 s vertical (9:16) gameplay trailer for Instagram, built from the game's real sprites.
#   python3 ig.py test t1 t2 ..   -> ig_test.png contact sheet   |   python3 ig.py render out_silent.mp4
import os,sys
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[_R+'/art',_R+'/trailer']
import math,subprocess,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import tj
tj.TITLE=Image.new('RGBA',(2,2),(0,0,0,0)); tj.F11=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',1)
tj.key=lambda *a,**k:None  # touch game: no keyboard hint
FPS=30; DUR=30.0; N=int(FPS*DUR); W,H=1080,1920
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F11=ImageFont.truetype(SANS,11)
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
# ---- timeline: (global start, length, kind, local offset) ----
SEG=[(0.0,3.0,'D',0.2),(3.0,2.4,'F',0.3),(5.4,10.8,'G',0.0),(16.2,7.2,'H',2.6),(23.4,6.6,'I',0.0)]
CAPS=[(0.4,2.9,'','Дарё хушк шуд…'),(3.1,5.3,'','Сарчашмаро ту ёб'),
 (5.5,6.9,'→','Бидав'),(6.95,8.55,'↑','Ҷаҳид'),(8.65,10.35,'↑','Боло шав'),(10.45,11.85,'↘','Лағз'),
 (11.95,13.75,'','Бо гурба аз дарё гузар'),(13.85,16.1,'←','Кашида гузар'),
 (16.5,19.6,'','Нигаҳбони азими кӯҳ'),(19.9,23.0,'','Ҳар қарор муҳим аст'),(26.0,30.0,'','Ба зудӣ')]
# camera keyframes: global time, centre x (960-space), crop width
_K=[(0,340,640),(3.0,330,560),(3.0,600,760),(5.4,600,760),(5.4,440,640),(6.9,540,640),(6.9,400,640),(7.45,560,640),(8.0,650,640),(8.6,700,640),
 (8.6,560,600),(10.4,560,600),(10.4,400,700),(11.9,700,700),(11.9,470,700),(13.8,490,700),(13.8,340,720),(15.0,470,720),(16.2,640,720),(16.2,560,800),(23.4,560,800),(23.4,480,860),(30,480,860)]
KT=[k[0] for k in _K]; KC=[k[1] for k in _K]; KW=[k[2] for k in _K]
def scene(t):
    for s,d,k,o in SEG:
        if t<s+d or k=='I':
            lt=t-s+o
            if k=='F': return tj.render_scene('F',tj.sF,lt),lt
            if k=='H': return tj.render_scene('H',tj.sH,lt),lt
            fn={'D':tj.sD,'C':tj.sC,'G':tj.sG,'I':tj.sI}[k]; c=fn(lt)
            if c.size!=(960,540): c=c.resize((960,540),Image.NEAREST)
            return c,lt
FC=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf',76)
FL=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',150)
def arrow_icon(kind,sz=64,col=(255,208,96,255)):
    im=Image.new('RGBA',(sz*4,sz*4),(0,0,0,0)); d=ImageDraw.Draw(im); c=sz*2; L=sz*1.5; h=sz*.9; w=sz*.42
    pts=[(-L,-w),(L-h,-w),(L-h,-h),(L,0),(L-h,h),(L-h,w),(-L,w)]
    ang={'→':0,'←':180,'↑':-90,'↘':45}[kind]; ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    d.polygon([(c+x*ca-y*sa,c+x*sa+y*ca) for x,y in pts],fill=col)
    return im.resize((sz,sz),Image.LANCZOS)
def caption(t0,t1,arrow,text,t):
    u=min((t-t0)/.25,(t1-t)/.2,1)
    if u<=0: return None
    tw=int(FC.getlength(text)); ic=84 if arrow else 0; gap=22 if arrow else 0; pw=tw+ic+gap+90; ph=140
    im=Image.new('RGBA',(pw+40,ph+40),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([20,20,pw+20,ph+20],radius=70,fill=(18,12,26,150))
    im=im.filter(ImageFilter.GaussianBlur(0)); d=ImageDraw.Draw(im)
    x=20+45
    if arrow: im.alpha_composite(arrow_icon(arrow,ic),(x,20+(ph-ic)//2)); x+=ic+gap
    d.text((x+2,20+ph//2+3),text,font=FC,fill=(0,0,0,120),anchor='lm')
    d.text((x,20+ph//2),text,font=FC,fill=(255,250,238,255),anchor='lm')
    a=np.array(im); a[...,3]=(a[...,3]*ease(u)).astype(np.uint8); return Image.fromarray(a),int((1-ease(u))*30)
def make_logo():
    sc=FL; t='Ҷӯйи бобо'; w=int(sc.getlength(t))+60; h=230
    base=Image.new('L',(w,h),0); ImageDraw.Draw(base).text((30,h//2),t,font=sc,fill=255,anchor='lm')
    out=Image.new('RGBA',(w,h),(0,0,0,0))
    sh=Image.new('RGBA',(w,h),(0,0,0,0)); sh.putalpha(base.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*.7))); out.alpha_composite(sh,(0,8))
    st=base.filter(ImageFilter.MaxFilter(13)); out.alpha_composite(Image.merge('RGBA',[Image.new('L',(w,h),v) for v in (58,30,18)]+[st]))
    g=np.zeros((h,w,4),np.uint8); yy=np.linspace(0,1,h)[:,None]
    for k,(a0,a1) in enumerate(((255,236),(246,168),(210,70))): g[...,k]=(a0+(a1-a0)*yy).astype(np.uint8)
    g[...,3]=np.asarray(base); out.alpha_composite(Image.fromarray(g))
    return out
LOGO=make_logo()
def frame(i):
    t=i/FPS; src,lt=scene(t)
    w=float(np.interp(t,KT,KW)); cx=float(np.interp(t,KT,KC)); cx=max(w/2,min(960-w/2,cx)); box=(cx-w/2,0,cx+w/2,540); fh=int(540*W/w)
    fg=np.asarray(src.convert('RGB').resize((W,fh),Image.BICUBIC,box=box)).astype(np.float32); y0=int(900-fh/2); y1=y0+fh
    def edge(rows):
        r=Image.fromarray(np.repeat(rows.mean(0,keepdims=True),8,0).astype(np.uint8)).filter(ImageFilter.GaussianBlur(260)); return np.asarray(r)[4].astype(np.float32)
    top=edge(fg[:6]); bot=edge(fg[-6:]); cv=np.zeros((H,W,3),np.float32)
    yt=np.arange(0,y0)[:,None,None]/max(1,y0); cv[:y0]=top[None]*(.38+.62*yt**.8)
    yb=np.arange(0,H-y1)[:,None,None]/max(1,H-y1); cv[y1:]=bot[None]*(.8-.62*yb**.7)
    m=np.ones((fh,1,1),np.float32); f=110; m[:f,0,0]=np.linspace(0,1,f)**1.5; m[-f:,0,0]=np.linspace(1,0,f)**1.5
    cv[y0:y1]=cv[y0:y1]*(1-m)+fg*m
    vy=np.linspace(-1,1,H)[:,None,None]; cv*=1-.18*vy**2
    out=Image.fromarray(np.clip(cv,0,255).astype(np.uint8)).convert('RGBA')
    # brand + captions
    if 2.8<t<23.4:
        la=ease(min((t-2.8)/.5,(23.4-t)/.4)); l=np.array(LOGO); l[...,3]=(l[...,3]*la).astype(np.uint8); l=Image.fromarray(l); l=l.resize((int(l.width*.8),int(l.height*.8)),Image.LANCZOS); out.alpha_composite(l,((W-l.width)//2,200))
    if t>=23.4:
        la=ease((t-24.0)/.7)
        if la>0:
            l=np.array(LOGO); l[...,3]=(l[...,3]*la).astype(np.uint8); l=Image.fromarray(l); l=l.resize((int(l.width*1.2),int(l.height*1.2)),Image.LANCZOS); out.alpha_composite(l,((W-l.width)//2,int(300-(1-la)*20)))
    for t0,t1,ar,tx in CAPS:
        r=caption(t0,t1,ar,tx,t)
        if r:
            im,dy=r; y=1400+dy
            if tx=='Ба зудӣ': y=1480+dy
            out.alpha_composite(im,((W-im.width)//2,y-20))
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
