import sys, math, random, numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont
from art import *
FPS=30
def paste(c,s,x,y): c.alpha_composite(s,(int(round(x)),int(round(y)))) if x>=0 and y>=0 else c.alpha_composite(s.crop((max(0,-int(round(x))),max(0,-int(round(y))),s.width,s.height)) ,(max(0,int(round(x))),max(0,int(round(y))))) if -x<s.width and -y<s.height else None
def put(c,s,x,y):
    x,y=int(round(x)),int(round(y))
    if x>=c.width or y>=c.height or x+s.width<=0 or y+s.height<=0: return
    c.alpha_composite(s,(max(x,0),max(y,0)),(max(-x,0),max(-y,0)))
def crop(layer,x): 
    x=int(round(x)); return layer.crop((x,0,x+W,H))
def reflect(c,hz,t,deep,light,k=.45):
    a=np.array(c.convert('RGB')).astype(float)
    n=H-hz; out=a.copy()
    for i in range(n):
        sy=max(0,hz-1-int(i*1.15)); sh=int(round(math.sin(i*.9+t*3.1)*min(3,.4+i*.05)+math.sin(i*.31-t*1.7)*1.2))
        row=np.roll(a[sy],sh,axis=0); m=k+.4*i/n
        out[hz+i]=row*(1-m)+np.array(deep)*m
    im=Image.fromarray(np.clip(out,0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im)
    rng=random.Random(5)
    for j in range(150):
        y=hz+1+int(rng.random()**1.4*(n-2)); x=(rng.uniform(0,W+60)+t*rng.uniform(-9,9))%(W+60)-30
        L=2+(y-hz)*rng.uniform(.03,.2)
        if math.sin(t*rng.uniform(2,5)+j)>.1: d.line([x,y,x+L,y],fill=light+(255,))
    for x in range(0,W,3):
        if rng.random()<.55: d.line([x,hz,x+rng.randint(0,2),hz],fill=mix(light,deep,.55)+(255,))
    return im

# ---- build layers ----
def clouds(seed,n,top,mid,low):
    r=random.Random(seed); return [(cloud(seed*37+i,r.randint(60,150),r.randint(24,46),rgb(top),rgb(mid),rgb(low)),r.uniform(-40,W),r.uniform(2,70),r.uniform(1.5,6)) for i in range(n)]
# scene1
S1sky=sky([(0,'5a86c8'),(.25,'9cbbe0'),(.45,'f6cfb0'),(.62,'ffe6bc'),(1,'ffe9c0')])
C1=clouds(3,6,'fff4e4','f2cdc4','b9a3c6')
M1=mountain(11,600,95,48,rgb('b9b4d4'),rgb('7f84b6'),snow=rgb('f8f2f6'),haze=rgb('d9cfdc'))
M2=mountain(24,640,128,32,rgb('c98a68'),rgb('80586a'),haze=rgb('b8a4b4'))
def forest(seed,w,base,amp,n,hmin,hmax,ground,tree,haze=None,rocks=0):
    rng=random.Random(seed); y=ridge(rng,w,base,amp,.4); im=new(w); d=ImageDraw.Draw(im)
    for x in range(w): d.line([(x,y[x]),(x,H)],fill=rgb(ground)+(255,))
    for _ in range(w*3):
        x=rng.randrange(w); yy=y[x]+rng.uniform(1,45); d.line([x,yy,x+rng.randint(1,5),yy],fill=mix(rgb(ground),rng.choice([(240,200,110),(20,40,40),(110,150,60)]),rng.uniform(.15,.45))+(255,))
    for x in sorted((rng.randrange(w) for _ in range(n)),key=lambda v:y[v]):
        tree(d,rng,x,y[x]+rng.uniform(1,9),rng.uniform(hmin,hmax))
    for _ in range(rocks): x=rng.randrange(w); rock(d,rng,x,y[x]+rng.uniform(4,24),rng.uniform(8,26),rng.uniform(5,14))
    return im
def lowcut(im,fn):
    a=np.array(im)
    for x in range(a.shape[1]): a[fn(x):,x,3]=0
    return Image.fromarray(a)
F1=lowcut(forest(31,680,164,11,140,8,27,'5f6e4c',juniper,rocks=30),lambda x:176)
def sidebank(seed,w,pts,ground,ntree,nrock):
    rng=random.Random(seed); im=new(w); d=ImageDraw.Draw(im)
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    y=np.interp(np.arange(w),xs,ys)+ridge(rng,w,0,3,1)
    for x in range(w): d.line([(x,y[x]),(x,H)],fill=rgb(ground)+(255,))
    for _ in range(ntree):
        x=rng.randrange(w)
        if y[x]<H-25: juniper(d,rng,x,y[x]+rng.uniform(2,16),rng.uniform(24,62))
    for _ in range(nrock): x=rng.randrange(w); rock(d,rng,x,min(H+4,y[x]+rng.uniform(6,45)),rng.uniform(10,38),rng.uniform(6,22))
    for _ in range(w*4):
        x=rng.randrange(w); yy=y[x]+rng.uniform(0,50)
        if yy<H+6: grass(d,rng,x,yy,rng.uniform(3,10),['3f6b36','6d8f3a','a3a845','2c4d33','c7a94a'])
    for _ in range(w//2):
        x=rng.randrange(w); flower(d,rng,x,y[x]+rng.uniform(5,48),rng.randint(1,2))
    return im
FG1=sidebank(41,760,[(0,150),(90,185),(170,232),(250,262),(360,280),(520,272),(640,225),(760,180)],'2f4a31',22,26)
def rockperch():
    im=new(); d=ImageDraw.Draw(im); r=random.Random(77)
    rock(d,r,150,268,118,60); rock(d,r,222,270,60,30); rock(d,r,92,272,70,40); rock(d,r,188,276,40,18)
    for _ in range(160): x=r.gauss(150,22); y=r.uniform(224,246); d.point((x,y),fill=rgb(r.choice(['8a9a44','a8b85a','b8a088','d0b8a0']))+(255,))
    for _ in range(230): x=r.uniform(40,270); grass(d,r,x,r.uniform(252,278),r.uniform(5,16),['355c33','7d9a3c','c2b04c'])
    for _ in range(25): flower(d,r,r.uniform(60,250),r.uniform(258,272),2)
    return im
PERCH=rockperch()
def scene1(t):
    u=t/3.8; e=u*u*(3-2*u)
    c=S1sky.copy(); d=ImageDraw.Draw(c)
    for r,a in ((34,28),(24,50),(15,255)):
        g=new(); ImageDraw.Draw(g).ellipse([352-r,92-r,352+r,92+r],fill=(255,244,205,a)); c.alpha_composite(g)
    for im,x,y,v in C1: put(c,im,x+t*v-e*10,y)
    put(c,crop(M1,40+e*22),0,0); put(c,crop(M2,50+e*48),0,0); put(c,crop(F1,60+e*78),0,0)
    c=reflect(c,176,t,rgb('14909a'),rgb('bff0e4'),.28)
    put(c,crop(FG1,90+e*125),0,0)
    px=-e*150
    put(c,PERCH,px,0)
    d=ImageDraw.Draw(c)
    if t<1.45:
        hop=-3 if .75<t<.9 else 0
        put(c,kaklik(0,False),px+135,181+hop)
    else:
        q=t-1.45; put(c,kaklik(math.sin(q*30),True),px+135+q*105+q*q*18,179-q*88+q*q*10)
    for i,(bx,by,v) in enumerate(((60,60,26),(78,68,26),(44,74,25))):
        x=bx+v*t; w=3+math.sin(t*9+i)*2; d.line([x-4,by-w,x,by,x+4,by-w],fill=(60,55,85,255))
    return c
# scene2
S2sky=sky([(0,'4f93c4'),(.35,'a8d3d4'),(.6,'f7e4a8'),(1,'f9d98a')])
C2=clouds(9,5,'fffbe8','e6e2cc','a9c0c4')
N1=mountain(52,640,100,44,rgb('a9c0c0'),rgb('6d93a6'),snow=rgb('f4f6ee'),haze=rgb('cfe0cc'))
N2=mountain(63,720,140,26,rgb('93a266'),rgb('5d7a62'),haze=rgb('c4cc9a'),rough=.4)
def mixedtree(d,rng,x,y,h): (juniper if rng.random()<.6 else birch)(d,rng,x,y,h*(1 if rng.random()<.6 else 1.4))
T2=forest(71,820,160,9,70,15,38,'7a8a3c',mixedtree,rocks=18)
def meadow():
    w=1100; im=new(w); d=ImageDraw.Draw(im); r=random.Random(81)
    y=ridge(r,w,182,5,.3)
    for x in range(w): d.line([(x,y[x]),(x,H)],fill=rgb('8f9a34')+(255,))
    for i in range(2600):
        x=r.uniform(0,w); yy=r.uniform(184,270); grass(d,r,x,yy,2+(yy-180)*.08,['b9b83a','7c912f','d8c84a','5f7d30','a4a83c'])
        if i%3==0: flower(d,r,r.uniform(0,w),r.uniform(188,266),1 if yy<230 else 2)
    for _ in range(26): rock(d,r,r.uniform(0,w),r.uniform(190,215),r.uniform(5,20),r.uniform(3,10))
    for x in (60,118,610,668,905,1040): birch(d,r,x+r.uniform(-15,15),r.uniform(196,208),r.uniform(130,185))
    return im
MD=meadow()
def front(seed,w,cols,dense):
    im=new(w); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(dense):
        x=r.uniform(0,w); grass(d,r,x,r.uniform(272,286),r.uniform(12,34)*(1+.6*(math.sin(x*.021)>.4)),cols)
    for _ in range(w//22): flower(d,r,r.uniform(0,w),r.uniform(266,276),r.randint(3,4))
    return im
FR2=front(91,1400,['2f4a22','4d6a28','6d8230','23381f'],520)
def canopy():
    im=new(); d=ImageDraw.Draw(im); r=random.Random(95)
    cols=[rgb(v) for v in ('1d3320','345228','5d7a30')]
    d.line([(-5,20),(60,26),(130,12)],fill=rgb('2e2118')+(255,),width=5)
    for _ in range(24): leaves(d,r,r.uniform(-10,150),r.uniform(-8,32)*1,r.uniform(12,28),r.uniform(8,16),cols,90,3)
    return im
CAN=canopy()
def shadow(c,x,y,w):
    g=new(); ImageDraw.Draw(g).ellipse([x-w,y-3,x+w,y+3],fill=(25,40,20,100)); c.alpha_composite(g)
def scene2(t):
    c=S2sky.copy()
    for im,x,y,v in C2: put(c,im,x+t*v,y)
    cam=t*30
    put(c,crop(N1,20+cam*.12),0,0); put(c,crop(N2,30+cam*.28),0,0); put(c,crop(T2,40+cam*.55),0,0)
    put(c,crop(MD,70+cam),0,0)
    g=new(); gd=ImageDraw.Draw(g)
    for i,x in enumerate((150,230,330)): 
        gd.polygon([(x-cam*.2,0),(x+30-cam*.2,0),(x-80-cam*.2,H),(x-130-cam*.2,H)],fill=(255,236,160,int(20+9*math.sin(t*2+i))))
    c.alpha_composite(g)
    hx=170+t*9; dx=hx+68+math.sin(t*1.8)*9
    shadow(c,hx+30,236,15); shadow(c,dx+28,243,20)
    put(c,hero_walk(t*7.4),hx,168); put(c,dog_run(t*12),dx,204)
    d=ImageDraw.Draw(c); r=random.Random(7)
    for i in range(7):
        x=(r.uniform(0,W)+t*r.uniform(-18,22))%W; y=r.uniform(150,235)+math.sin(t*r.uniform(2,4)+i)*13
        col=rgb(r.choice(['ff8a3c','ffffff','6fb8ff','ffe24a','e86ad0'])); o=abs(math.sin(t*17+i))*3+1
        d.polygon([(x,y),(x-o,y-3),(x-o,y+1)],fill=col+(255,)); d.polygon([(x,y),(x+o,y-3),(x+o,y+1)],fill=mix(col,(80,40,40),.25)+(255,)); d.line([x,y-2,x,y+2],fill=(40,30,30,255))
    for i in range(26):
        x=(r.uniform(0,W*1.4)-t*r.uniform(20,60)+math.sin(t*3+i)*6)%(W+20)-10; y=(r.uniform(0,H)+t*r.uniform(14,34))%H
        d.line([x,y,x+2+math.sin(t*6+i),y+1],fill=rgb(r.choice(['f0b832','e8892c','e6d044','c2c44a']))+(255,),width=2)
    put(c,crop(FR2,60+cam*1.9),0,0); put(c,CAN,-t*14,-2+math.sin(t*1.6)*2)
    return c
# scene3
S3sky=sky([(0,'0a1030'),(.28,'1d2458'),(.48,'4c3f7c'),(.6,'b0608a'),(.68,'f09a80'),(1,'f2a883')])
rs=random.Random(13); STARS=[(rs.uniform(0,W),rs.random()**1.4*120,rs.random()*6.3,rs.uniform(1,4),rs.choice([0]*12+[1,1,2]),rs.choice(['ffffff','cfe0ff','fff0c8','ffd0e0'])) for _ in range(230)]
K1=mountain(101,600,122,36,rgb('4c4a84'),rgb('2f3162'),snow=rgb('9d96c8'),haze=rgb('8c6290'))
K2=lowcut(forest(103,640,163,10,150,8,28,'1b2340',lambda d,r,x,y,h:juniper(d,r,x,y,h),rocks=14),lambda x:178)
def tint(im,col,k):
    a=np.array(im).astype(float); a[...,:3]=a[...,:3]*(1-k)+np.array(col)*k; return Image.fromarray(a.astype(np.uint8))
K2=tint(K2,(24,24,62),.55)
def shore():
    w=620; im=new(w); d=ImageDraw.Draw(im); r=random.Random(111)
    y=np.interp(np.arange(w),[0,90,170,260,380,470,540,620],[262,246,224,213,209,214,205,196])+ridge(r,w,0,2,1)
    for x in range(w): d.line([(x,y[x]),(x,H)],fill=rgb('4a5232')+(255,))
    for _ in range(1500): x=r.randrange(w); grass(d,r,x,y[x]+r.uniform(1,55),r.uniform(2,8),['5c6e34','808a3e','3c5030','a09048'])
    for _ in range(26): x=r.randrange(w); rock(d,r,x,y[x]+r.uniform(2,45),r.uniform(6,20),r.uniform(4,11))
    for x,h in ((432,95),(470,128),(512,86),(548,112),(22,48)):
        juniper(d,r,x,y[x]+8,h)
    # tent with its own patched cloth
    d.polygon([(372,213),(405,171),(448,213)],fill=rgb('b5562f')+(255,)); d.polygon([(405,171),(448,213),(470,204),(424,168)],fill=rgb('7e3a2a')+(255,))
    d.polygon([(390,213),(405,183),(420,213)],fill=rgb('2a1a1c')+(255,)); d.line([(405,171),(390,213)],fill=rgb('e89a58')+(255,))
    d.rectangle([428,192,436,199],fill=rgb('d0a04a')+(255,)); d.line([(405,171),(405,164)],fill=rgb('5a4030')+(255,))
    return im
SH=shore()
FR3=tint(front(121,620,['2a3c22','405028','1c2a1c'],150),(16,18,48),.55)
def logs(d):
    for a,b in (((0,10),(24,3)),((1,3),(25,10))):
        d.line([a[0]+262,a[1]+212,b[0]+262,b[1]+212],fill=rgb('5a3420')+(255,),width=4)
    for i,(x,y) in enumerate(((260,224),(268,227),(278,228),(287,225),(290,219))):
        d.ellipse([x-4,y-3,x+4,y+2],fill=rgb(['7a7078','8a7a6a','66686e','7e6a70','94887c'][i])+(255,))
def flame(d,t):
    for col,s,sd in (('d83a20',1.0,1),('ff8a24',.74,2),('ffd23c',.5,3),('fff4b8',.26,4)):
        pts=[(274-11*s,221)]
        for i in range(1,6):
            x=274-11*s+22*s*i/6; h=(30*s)*(1-abs(i-3)/4)*(1+.35*math.sin(t*(11+i*2.3)+i*sd))
            pts.append((x+math.sin(t*8+i)*2*s,221-h))
        pts.append((274+11*s,221)); d.polygon(pts,fill=rgb(col)+(255,))
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',42)
fnt2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12)
def title(txt,font,top,bot,edge):
    m=Image.new('L',(W,70),0); d=ImageDraw.Draw(m); d.fontmode='1'
    bb=d.textbbox((0,0),txt,font=font); w=bb[2]-bb[0]; d.text(((W-w)//2-bb[0],8-bb[1]),txt,font=font,fill=255)
    m=np.array(m)>0; h=bb[3]-bb[1]
    k=np.clip((np.arange(70)-8)/max(h,1),0,1)[:,None,None]
    a=np.zeros((70,W,4),np.uint8)
    col=np.array(rgb(top))*(1-k)+np.array(rgb(bot))*k
    g=m.copy()
    for _ in range(2 if h>20 else 1):
        n=g.copy(); n[1:]|=g[:-1]; n[:-1]|=g[1:]; n[:,1:]|=g[:,:-1]; n[:,:-1]|=g[:,1:]; g=n
    sh=np.roll(g,3 if h>20 else 1,0)
    a[sh]=(8,8,24,190); a[g]=rgb(edge)+(255,)
    a[...,:3][m]=np.broadcast_to(col,(70,W,3))[m]; a[m,3]=255
    if h>20:
        r=random.Random(4)
        ys,xs=np.nonzero(m)
        for _ in range(420):
            i=r.randrange(len(ys)); a[ys[i],xs[i],:3]=mix(tuple(int(v) for v in a[ys[i],xs[i],:3]),(90,60,80),.4)
    return Image.fromarray(a)
TI=title('ИСКАНДАРКӮЛ',fnt,'fff6d8','f0a860','3a2038')
SUB=title('Табиат туро интизор аст',fnt2,'ffffff','d8e4ff','1a1840')
def alpha(im,a):
    x=np.array(im); x[...,3]=(x[...,3]*max(0,min(1,a))).astype(np.uint8); return Image.fromarray(x)
def scene3(t):
    e=min(1,t/3.4); e=e*e*(3-2*e)
    c=S3sky.copy(); d=ImageDraw.Draw(c)
    for x,y,p,v,s,col in STARS:
        b=.55+.45*math.sin(t*v+p); cc=mix((60,60,110),rgb(col),b)+(255,)
        d.point((x,y),fill=cc)
        if s: d.line([x-s,y,x+s,y],fill=cc); d.line([x,y-s,x,y+s],fill=cc)
    pass
    mo=new(); md=ImageDraw.Draw(mo); md.ellipse([66,24,90,48],fill=(255,244,214,255)); md.ellipse([74,20,98,42],fill=(0,0,0,0)); md.point((70,38),fill=(220,205,180,255)); md.point((75,43),fill=(220,205,180,255))
    c=S3sky.copy(); d=ImageDraw.Draw(c)
    for x,y,p,v,s,col in STARS:
        b=.55+.45*math.sin(t*v+p); cc=mix((60,60,110),rgb(col),b)+(255,)
        d.point((x,y),fill=cc)
        if s: d.line([x-s,y,x+s,y],fill=cc); d.line([x,y-s,x,y+s],fill=cc)
    c.alpha_composite(mo); d=ImageDraw.Draw(c)
    if .5<t<1.1:
        q=(t-.5)/.6; x,y=430-q*150,18+q*52; d.line([x,y,x+26,y-9],fill=(255,255,255,int(255*(1-q))))
    put(c,crop(K1,30+e*20),0,0); put(c,crop(K2,40+e*34),0,0)
    c=reflect(c,178,t,rgb('141c4a'),rgb('9a8ac8'),.2)
    d=ImageDraw.Draw(c)
    if .9<t<1.7:   # trout jumps
        q=(t-.9)/.8; x=92+q*46; y=214-math.sin(q*math.pi)*30; an=math.atan2(-math.cos(q*math.pi)*30*math.pi,46)
        def P(a,b): return (x+a*math.cos(an)-b*math.sin(an),y+a*math.sin(an)+b*math.cos(an))
        d.polygon([P(-9,0),P(-3,-4),P(7,-2),P(10,0),P(6,3),P(-3,3)],fill=(190,200,225,255)); d.polygon([P(-8,0),P(-14,-5),P(-13,5)],fill=(140,130,180,255)); d.line([P(-5,0),P(6,0)],fill=(225,130,140,255))
    for t0,x in ((.9,92),(1.7,138)):
        q=t-t0
        if 0<q<1:
            for k in (1,1.7): d.ellipse([x-q*30*k,214-q*5*k,x+q*30*k,214+q*5*k],outline=mix((190,180,230),(40,45,100),q)+(255,))
    off=-e*45
    ground=crop(SH,45+e*45)
    put(c,tint(ground,(22,22,58),.42),0,0)
    sx=off+45
    # actors drawn relative to the fire
    layer=new(W+120,H); ld=ImageDraw.Draw(layer); logs(ld); flame(ld,t)
    put(layer,hero_sit(t),208,168); put(layer,dog_lie(t),298,203)
    # warm light
    a=np.array(c.convert('RGB')).astype(float)
    yy,xx=np.mgrid[0:H,0:W]; fl=1+.09*math.sin(t*13)+.06*math.sin(t*29)
    dist=np.hypot(xx-(274+sx),(yy-216)*1.7); L=np.clip(1-dist/(135*fl),0,1)**1.7
    L=np.round(L*14+np.tile(B,(68,120))[:H,:W])/14
    a+=L[...,None]*np.array((150,72,12))
    c=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
    put(c,layer,sx,0); d=ImageDraw.Draw(c)
    r=random.Random(3)
    for i in range(26):
        life=(t*r.uniform(.5,1.1)+r.random())%1
        x=274+sx+math.sin(life*8+i)*7+life*r.uniform(-14,20); y=205-life*r.uniform(40,90)
        d.point((x,y),fill=mix((255,225,120),(150,50,60),life)+(255,))
    for i in range(22):
        x=r.uniform(0,W)+math.sin(t*r.uniform(.8,2)+i)*12; y=r.uniform(150,250)+math.cos(t*1.3+i)*8
        if math.sin(t*3+i*1.7)>0: d.point((x,y),fill=(200,255,120,255)); d.point((x+1,y),fill=(120,170,90,255))
    put(c,crop(FR3,20+e*80),0,0)
    if t>1.0:
        q=min(1,(t-1.0)/.55); q=1-(1-q)**3
        put(c,alpha(TI,q),0,40-int((1-q)*18))
        sh=(t-2.0)/.7
        if 0<sh<1:
            ti=np.array(TI); X=np.arange(W)[None,:]+np.arange(70)[:,None]*.6
            m=(ti[...,3]==255)&(np.abs(X-(30+sh*460))<9)&(ti[...,0]>150)
            hl=np.zeros_like(ti); hl[m]=(255,255,255,210); put(c,Image.fromarray(hl),0,40)
    if t>1.65: put(c,alpha(SUB,(t-1.65)/.5),0,96)
    return c

CUT1,CUT2,END=3.4,6.6,10.0
def trans(a,b,q,seed):
    # pixel-block wipe, leaf by leaf
    r=np.random.default_rng(seed).random((27,48))*.35+np.linspace(0,.65,48)[None,:]
    m=np.kron(r<q,np.ones((10,10),bool))
    A=np.array(a); A[m]=np.array(b)[m]; return Image.fromarray(A)
def frame(i):
    t=i/FPS; D=.22
    if t<CUT1-D: c=scene1(t)
    elif t<CUT1+D: c=trans(scene1(t),scene2(t-CUT1+D),(t-CUT1+D)/(2*D),1)
    elif t<CUT2-D: c=scene2(t-CUT1+D)
    elif t<CUT2+D: c=trans(scene2(t-CUT1+D),scene3(t-CUT2+D),(t-CUT2+D)/(2*D),2)
    else: c=scene3(t-CUT2+D)
    c=c.convert('RGB')
    if t<.35: c=Image.eval(c,lambda v:int(v*t/.35))
    return c
if __name__=='__main__':
    if sys.argv[1]=='test':
        sheet=Image.new('RGB',(1920,1620))
        for n,t in enumerate((0.8,2.2,4.3,5.8,7.9,9.6)):
            sheet.paste(frame(int(t*FPS)).resize((960,540),Image.NEAREST),((n%2)*960,(n//2)*540))
        sheet.save('test.png')
    else:
        p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 480x270 -r 30 -i - -vf scale=1920:1080:flags=neighbor,format=yuv420p -c:v libx264 -preset slow -b:v 10M -minrate 10M -maxrate 10M -bufsize 10M -x264-params nal-hrd=cbr:force-cfr=1 silent.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(300): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
