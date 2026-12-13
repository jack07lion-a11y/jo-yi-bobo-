# Pixel-art launcher icon: layers on a 216 grid (adaptive icon: bg + fg), plus flattened legacy icon
import os,sys,math,random
import numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from font import G
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ep1','web','a')
OUT=sys.argv[1]
N=216
def hx(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))
bayer=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0
# ---- background ----
NH=N+24;bg=Image.new('RGBA',(N,NH));px=bg.load()
cols=[hx(c) for c in ('#241e5c','#4a2f80','#a8487a','#ff8a5c','#ffcf86')]
for y in range(NH):
    f=min(1,y/130)*4;i=min(3,int(f));fr=f-i
    for x in range(N):
        tt=fr+(bayer[y%4,x%4]-.5)*.6
        px[x,y]=cols[i+1]+(255,) if tt>.5 else cols[i]+(255,)
d=ImageDraw.Draw(bg)
rng=random.Random(2)
for _ in range(26):
    x,y=rng.randrange(N),rng.randrange(0,60);d.point((x,y),fill=hx('#ffeec8'))
# sun with dithered halo
SX,SY=108,100
for y in range(NH):
    for x in range(N):
        r=math.hypot(x-SX,y-SY)
        if r<30:px[x,y]=hx('#fff2b8')+(255,)
        elif r<44 and bayer[y%4,x%4]<(44-r)/14*0.9:px[x,y]=hx('#ffe08a')+(255,)
# mountains (far, mid)
def ridge(pts,col,snow=None):
    poly=[(0,NH)]+pts+[(N,NH)];d.polygon(poly,fill=col)
far=[(0,120),(30,92),(48,104),(78,70),(100,98),(132,80),(160,60),(190,94),(216,84)]
ridge(far,hx('#6e4a8c'))
for (a,b),(c,e) in zip(far,far[1:]):pass
# snow caps
for px0,py0 in ((78,70),(160,60)):
    d.polygon([(px0,py0),(px0-9,py0+14),(px0-4,py0+11),(px0,py0+16),(px0+5,py0+11),(px0+10,py0+15)],fill=hx('#f4e8f0'))
ridge([(0,132),(40,116),(70,126),(110,108),(150,124),(190,110),(216,122)],hx('#4a3a78'))
ridge([(0,146),(50,134),(100,142),(150,132),(216,142)],hx('#2e5a58'))
# pines on mid hill
for x,y,h in ((12,140,16),(24,142,12),(180,136,15),(196,138,18),(206,140,12),(60,138,10)):
    d.polygon([(x,y-h),(x-h//3-1,y),(x+h//3+1,y)],fill=hx('#173e40'))
# meadow
d.rectangle([0,146,N,NH],fill=hx('#3f8a4a'))
for y in range(146,NH):
    for x in range(N):
        if (x*7+y*13)%11==0 and y>150:px[x,y]=hx('#52a058')+(255,)
d.line([0,146,N,146],fill=hx('#7ac268'))
# stream ribbon from horizon to bottom-left
for y in range(146,NH):
    t=(y-146)/46
    cxr=165-t*80+math.sin(t*5)*6
    w=3+t*13
    for x in range(int(cxr-w),int(cxr+w)):
        c=hx('#4aa6e0');
        if x<cxr-w+2 or (x*3+y)%17==0: c=hx('#9ee0ff')
        if x>cxr+w-3: c=hx('#2c78b8')
        if 0<=x<N:px[x,y]=c+(255,)
# ---- foreground ----
fg=Image.new('RGBA',(N,N),(0,0,0,0))
hero=Image.open(os.path.join(A,'hero.png')).crop((390,0,520,120));cat=Image.open(os.path.join(A,'cat.png')).crop((0,0,72,58))
hero=hero.crop(hero.getbbox());cat=cat.crop(cat.getbbox())
def shadow(im,cx,y,w):
    dd=ImageDraw.Draw(im)
    dd.rectangle([cx-w//2,y,cx+w//2,y+2],fill=(20,40,30,150))
GY=138
shadow(fg,92,GY,34);shadow(fg,138,GY-1,34)
fg.paste(hero,(92-hero.width//2,GY+1-hero.height),hero)
fg.paste(cat,(142-cat.width//2,GY-cat.height+1),cat)
fd=ImageDraw.Draw(fg)
# grass tufts
for x,y in ((70,140),(116,143),(168,141),(52,145)):
    for dx,h in ((-2,3),(0,5),(2,3)):fd.line([x+dx,y,x+dx,y-h],fill=hx('#7ac268'))
# bottom band with gold line and J (corner)
fd.rectangle([0,150,N,N],fill=hx('#1c1238'))
fd.rectangle([0,150,N,151],fill=hx('#ffc65a'));fd.line([0,152,N,152],fill=hx('#a8642c'))
T="ҶӮЙИ БОБО"
CY9={'Ҷ':["00000","10001","10001","10001","01111","00001","00001","00001","00011"],
'Ӯ':["01110","10001","10001","10001","01111","00001","10001","01110","00000"],
'Й':["01010","10001","10011","10011","10101","11001","11001","10001","00000"],
'И':["00000","10001","10011","10011","10101","11001","11001","10001","00000"],
'Б':["00000","11111","10000","10000","11110","10001","10001","11110","00000"],
'О':["00000","01110","10001","10001","10001","10001","10001","01110","00000"],' ':["00000"]*9}
SCL=2;gap=1
wtot=(len(T)*(5+gap)-gap)*SCL;x0=(N-wtot)//2;y0=158
S=set();x=x0
for ch in T:
    for r,row in enumerate(CY9[ch]):
        for c,v in enumerate(row):
            if v=='1':
                for dx in range(SCL):
                    for dy in range(SCL):S.add((x+c*SCL+dx,y0+r*SCL+dy))
    x+=(5+gap)*SCL
for (x,y) in S:
    for ox,oy in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(0,2)):
        if (x+ox,y+oy) not in S:fd.point((x+ox,y+oy),fill=hx('#5a2a1c'))
for (x,y) in S:
    c=hx('#ffd06a')
    if (x,y-1) not in S:c=hx('#fff4c0')
    elif (x,y+1) not in S:c=hx('#ffa83c')
    fd.point((x,y),fill=c)
# small pixel stars on band
for x,y in ():fd.point((x,y),fill=hx('#ffeec8'))
bg=bg.crop((0,22,N,N+22));flat=Image.alpha_composite(bg,fg)
os.makedirs(OUT,exist_ok=True)
bg.save(OUT+'/bg216.png');fg.save(OUT+'/fg216.png');flat.save(OUT+'/flat216.png')
