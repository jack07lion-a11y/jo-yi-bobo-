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
# ---------- sound (chiptune) ----------
SR=44100;N=int(SR*DUR);aud=np.zeros(N)
def tone(f,t0,dur,vol,kind='sq',vib=0):
    i0=int(t0*SR);n=int(dur*SR);tt=np.arange(n)/SR
    ph=2*np.pi*(f*tt+vib*np.sin(tt*30)*0.002*f)
    w=np.sign(np.sin(ph)) if kind=='sq' else (2*((f*tt)%1)-1 if kind=='saw' else np.sin(ph))
    if kind=='pul':w=np.where(np.sin(ph)>0.5,1.0,-1.0)
    env=np.minimum(1,tt/0.004)*np.exp(-tt*(3.5/dur))
    e=min(len(aud),i0+n)
    if e>i0:aud[i0:e]+=vol*(w*env)[:e-i0]
def noise(t0,dur,vol,lp=0.2):
    i0=int(t0*SR);n=int(dur*SR);r=np.random.default_rng(3).standard_normal(n)
    y=np.zeros(n);a=lp
    for i in range(1,n):y[i]=y[i-1]+a*(r[i]-y[i-1])
    env=np.exp(-np.arange(n)/SR*(5/dur))
    e=min(N,i0+n);aud[i0:e]+=vol*(y*env)[:e-i0]
# rising arpeggio while pixels fall (0.5-1.55)
notes=[392,494,587,784,988,1175,1568]
for k in range(21):
    f=[262,330,392,523,659,784,1047][k%7]*(1+(k//7)*0.0)
    tone(f*(1+0.0),0.5+k*0.05,0.09,0.11,'pul')
# impact at 1.6
for i in range(40):
    f=140*math.exp(-i/14);pass
ti=np.arange(int(0.4*SR))/SR;kick=np.sin(2*np.pi*(55*ti+ 90*(1-np.exp(-ti*18))/18*18/18))*np.exp(-ti*9)
i0=int(1.6*SR);aud[i0:i0+len(kick)]+=0.55*kick
noise(1.6,0.35,0.35,0.5)
# chime chord
for f,dl in ((784,0),(988,.04),(1175,.08),(1568,.12)):
    tone(f,1.62+dl,1.4,0.12,'sine');tone(f*2,1.62+dl,0.8,0.04,'sine')
# glint zing
for k in range(8):tone(1800+k*260,1.65+k*0.05,0.12,0.05,'sq')
# typing blips
ti_=2.0
for k in range(0,int(1.1/0.045)):tone(1500+(k%3)*120,2.0+k*0.045,0.03,0.07,'sq')
for k in range(0,int(0.9/0.05)):tone(1200+(k%3)*100,3.15+k*0.05,0.03,0.06,'sq')
# final resolve chord 3.9
for f in (523,659,784,1047):tone(f,3.95,0.9,0.09,'pul');tone(f/2,3.95,0.9,0.05,'sine')
tone(1568,4.0,0.8,0.06,'sine')
# fade out
fo=np.ones(N);k=int(0.4*SR);fo[-k:]=np.linspace(1,0,k)
aud=np.tanh(aud*1.2)*0.85*fo
ws=os.path.splitext(OUT)[0]+'.wav'
with wave.open(ws,'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((aud*32767).astype('<i2').tobytes())
# ---------- video ----------
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W*SC}x{H*SC}','-r',str(FPS),'-i','-','-i',ws,
  '-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-c:a','aac','-b:a','128k','-t',str(DUR),'-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n in range(int(DUR*FPS)):p.stdin.write(frame(n).tobytes())
p.stdin.close();p.wait();os.remove(ws)
print('ok',OUT)
