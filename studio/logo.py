# 5-second pixel studio splash: "Jasurbek Xoliqulov Game Industry"
import os,sys,subprocess,math,random,wave
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from font import G,text_px
OUT=sys.argv[1] if len(sys.argv)>1 else 'studio.mp4'
W,H,FPS,DUR=240,135,30,5.0
SC=4
rng=random.Random(5)
stars=[(rng.randrange(W),rng.randrange(0,86),rng.random()*6.28,rng.choice([1,1,2])) for _ in range(70)]
def hexc(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))
def lerp(a,b,t):return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
SKY=[hexc(c) for c in ('#0b0a1e','#1a1442','#3a2260','#7a3a70')]
GOLD=hexc('#ffd06a');GOLD2=hexc('#ffb040');DARK=hexc('#5a2a1c');LIGHT=hexc('#fff4c0')
# J emblem: big pixel J (letter scaled 3x) with a 1px outline + bevel, inside a rounded badge
J=G['J'];JS=6
jpix=[(c*JS+dx,r*JS+dy) for r,row in enumerate(J) for c,v in enumerate(row) if v=='1' for dx in range(JS) for dy in range(JS)]
JW,JH=5*JS,7*JS
CX,CY=W//2,36
jx0,jy0=CX-JW//2,CY-JH//2
order=sorted(range(len(jpix)),key=lambda i:(jpix[i][1],jpix[i][0]))
line1,w1,_=text_px('JASURBEK XOLIQULOV');line2,w2,_=text_px('GAME INDUSTRY',2)
# horizon hills silhouette
hill=[int(120-10*math.sin(x/23.0)-6*math.sin(x/9.0+1)-4*math.cos(x/41.0)) for x in range(W)]
bayer=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0
def sky(img,t):
    a=np.zeros((H,W,3),np.uint8)
    for y in range(H):
        f=min(1,y/112)*2.9;i=min(2,int(f));fr=f-i
        for x in range(W):
            tt=fr+ (bayer[y%4,x%4]-0.5)*0.55
            a[y,x]=SKY[i+1] if tt>0.5 else SKY[i]
    img[:]=a
base=np.zeros((H,W,3),np.uint8);sky(base,0)
def frame(n):
    t=n/FPS
    im=Image.fromarray(base.copy());d=ImageDraw.Draw(im)
    # stars twinkle
    fade=min(1,t/0.6)
    for x,y,ph,s in stars:
        b=0.5+0.5*math.sin(t*3+ph)
        c=lerp(hexc('#3a3a70'),hexc('#ffffff'),b*fade)
        d.rectangle([x,y,x+s-1,y+s-1],fill=c)
    # distant glow behind logo
    for r,cc in ((34,'#2a1a50'),(24,'#3a2266')):
        pass
    # hills
    for x in range(W):
        d.line([x,hill[x],x,H],fill=hexc('#120c24'))
        d.point((x,hill[x]),fill=hexc('#2a1c48'))
    for x in range(8,W,19):
        h=hill[x]-6-(x*7)%5
        d.polygon([(x,h),(x-3,hill[x]),(x+3,hill[x])],fill=hexc('#0a0618'))
    # J assembly: pixels rain in 0.5..1.55s, lock with flash at 1.6
    t0,t1=0.5,1.55
    nfill=len(jpix)
    for k,i in enumerate(order):
        st=t0+(t1-t0)*k/nfill
        px,py=jpix[i]
        fx,fy=jx0+px,jy0+py
        if t<st:continue
        dt=t-st;fall=max(0,1-dt/0.28)
        y=fy-int(60*fall*fall);x=fx+int(((i*37)%11-5)*fall*3)
        col=GOLD if (px//JS+py//JS)%2==0 else GOLD2
        if t>1.6 and py<JS: col=LIGHT if t<1.75 else col
        d.rectangle([x,y,x,y],fill=col)
    # after lock: outline + bevel
    if t>=1.58:
        S=set((jx0+px,jy0+py) for px,py in jpix)
        for (x,y) in S:
            for ox,oy in ((1,0),(-1,0),(0,1),(0,-1)):
                if (x+ox,y+oy) not in S:d.point((x+ox,y+oy),fill=DARK)
        for (x,y) in S:
            if (x,y+1) not in S or (x+1,y) not in S: d.point((x,y),fill=GOLD2)
            if (x,y-1) not in S or (x-1,y) not in S: d.point((x,y),fill=LIGHT)
        # glint sweep
        g=(t-1.6)/0.5
        if 0<=g<=1:
            gx=int(jx0-8+g*(JW+16))
            for (x,y) in S:
                if abs((x+y*0.6)-gx)<2:d.point((x,y),fill=(255,255,255))
        # sparkles around
        for k in range(6):
            ph=(t*1.3+k*0.37)%1.0
            sx=CX+int(math.cos(k*1.7)*22);sy=CY+int(math.sin(k*2.3)*20)
            if ph<0.3:
                r=1 if ph<0.15 else 2
                d.line([sx-r,sy,sx+r,sy],fill=LIGHT);d.line([sx,sy-r,sx,sy+r],fill=LIGHT)
    # flash
    if 1.58<=t<1.72:
        a=1-(t-1.58)/0.14
        ov=Image.new('RGB',(W,H),(255,240,200));im=Image.blend(im,ov,0.45*a);d=ImageDraw.Draw(im)
    # text line 1 typed 2.0..3.2s
    def typed(px,w,y,start,dur,col,sh):
        # reveal by column
        n=int(min(1,max(0,(t-start)/dur))*w)
        x0=CX-w
        for x,yy in px:
            if x<n:
                d.rectangle([x0+2*x,y+2*yy+2,x0+2*x+1,y+2*yy+3],fill=sh)
        for x,yy in px:
            if x<n:
                d.rectangle([x0+2*x,y+2*yy,x0+2*x+1,y+2*yy+1],fill=col)
        return n
    typed(line1,w1,66,2.0,1.1,LIGHT,DARK)
    typed(line2,w2,92,3.15,0.9,GOLD,DARK)
    # rule line
    if t>3.0:
        L=int(min(1,(t-3.0)/0.5)*100)
        d.line([CX-L,84,CX+L,84],fill=GOLD2)
    # fade out
    if t>4.55:
        a=min(1,(t-4.55)/0.45);ov=Image.new('RGB',(W,H),(0,0,0));im=Image.blend(im,ov,a)
    return im.resize((W*SC,H*SC),Image.NEAREST)
# ---------- sound: bouncy 8-bit fanfare (square lead, pulse harmony, triangle bass, noise drums) ----------
SR=44100;N=int(SR*DUR);aud=np.zeros(N)
NOTE={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def fr(n):  # 'G5' / 'F#4' / 'Bb3'
    k=NOTE[n[0]];o=int(n[-1]);m=n[1:-1]
    k+= 1 if m=='#' else (-1 if m=='b' else 0)
    return 440*2**((12*(o+1)+k-69)/12)
def osc(kind,f,n,duty=.5):
    t=np.arange(n)/SR;ph=(f*t)%1
    if kind=='tri':return 4*np.abs(ph-.5)-1
    return np.where(ph<duty,1.0,-1.0)
def note(n,t0,dur,vol,kind='sq',duty=.5,rel=.03,vib=0):
    f=fr(n) if isinstance(n,str) else n
    L=int((dur+rel)*SR);i0=int(t0*SR)
    if i0>=N:return
    w=osc(kind,f,L,duty)
    t=np.arange(L)/SR
    env=np.minimum(1,t/0.003)*np.where(t<dur,np.exp(-t*(2.2 if kind!='tri' else 0.8)),np.exp(-dur*2.2)*np.maximum(0,1-(t-dur)/rel))
    e=min(N,i0+L);aud[i0:e]+=vol*(w*env)[:e-i0]
def drum(kind,t0):
    i0=int(t0*SR)
    if kind=='k':
        n=int(.16*SR);t=np.arange(n)/SR;y=np.sin(2*np.pi*(150*t-600*t*t))*np.exp(-t*22)*.9
    elif kind=='s':
        n=int(.13*SR);t=np.arange(n)/SR;y=(np.random.default_rng(int(t0*1000)).uniform(-1,1,n))*np.exp(-t*26)*.45
    else:
        n=int(.04*SR);t=np.arange(n)/SR;y=(np.random.default_rng(int(t0*1000)+1).uniform(-1,1,n))*np.exp(-t*90)*.2
    e=min(N,i0+n);aud[i0:e]+=y[:e-i0]*.8
B=.2   # eighth note
# 0.5-1.55: rising power-up arpeggios while the pixels fall
run=[('C4','E4','G4','C5','E5','G5','C6'),('F4','A4','C5','F5','A5','C6'),('G4','B4','D5','G5','B5','D6','G6')]
t=.5
for g,grp in enumerate(run):
    for i,n in enumerate(grp):
        note(n,t,.07,.16,'sq',.25);t+=1.05/20
# 1.6: big hit (C major stab + crash + kick)
for n,v in (('C4',.13),('E4',.13),('G4',.13),('C5',.13),('E5',.13),('G5',.13)):note(n,1.6,.28,v,'sq',.5)
note('C3',1.6,.4,.3,'tri');drum('k',1.6)
n_=int(.5*SR);tt=np.arange(n_)/SR;i0=int(1.6*SR);aud[i0:i0+n_]+=np.random.default_rng(9).uniform(-1,1,n_)*np.exp(-tt*7)*.3
# 1.95 -> 3.95 : the hook (original, in C major), bass and drums
T0=1.95
lead=[('G5',1),('E5',1),('G5',1),('C6',2),('A5',1),('F5',1),('A5',1),('D6',2),('G5',1),('E5',1),('D5',1),('E5',1),('G5',1),('A5',1),('B5',1),('D6',1)]
t=T0
for n,d in lead:
    note(n,t,d*B*.85,.15,'sq',.5);t+=d*B
harm=[('E5',1),('C5',1),('E5',1),('G5',2),('F5',1),('D5',1),('F5',1),('A5',2),('E5',1),('C5',1),('B4',1),('C5',1),('E5',1),('F5',1),('G5',1),('B5',1)]
t=T0
for n,d in harm:
    note(n,t,d*B*.7,.075,'sq',.25);t+=d*B
bass=['C3','G3','C3','G3','F2','C3','F2','C3','C3','G3','G2','D3','G2','D3','G2','D3']
for i,n in enumerate(bass):note(n,T0+i*B,B*.9,.3,'tri')
for i in range(16):
    tt_=T0+i*B
    if i%4==0:drum('k',tt_)
    if i%4==2:drum('s',tt_)
    drum('h',tt_);drum('h',tt_+B/2)
# 3.95: resolve with a rising "ta-da" flourish
for k,n in enumerate(('G5','C6','E6')):note(n,3.95+k*.07,.12,.12,'sq',.25)
for n,v in (('C5',.12),('E5',.12),('G5',.12),('C6',.1)):note(n,4.15,.55,v,'sq',.5,rel=.2)
note('C3',4.15,.7,.3,'tri',rel=.2);drum('k',4.15)
fo=np.ones(N);k=int(.35*SR);fo[-k:]=np.linspace(1,0,k)
aud=np.clip(aud*.9,-.85,.85)*fo
ws=os.path.splitext(OUT)[0]+'.wav'
with wave.open(ws,'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((aud*32767).astype('<i2').tobytes())
# ---------- video ----------
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W*SC}x{H*SC}','-r',str(FPS),'-i','-','-i',ws,
  '-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-c:a','aac','-b:a','128k','-t',str(DUR),'-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n in range(int(DUR*FPS)):p.stdin.write(frame(n).tobytes())
p.stdin.close();p.wait();os.remove(ws)
print('ok',OUT)
