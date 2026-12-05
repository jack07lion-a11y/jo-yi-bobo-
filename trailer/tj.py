# «Ҷӯйи бобо» story trailer. python3 tj.py test t1 t2.. | python3 tj.py render out.mp4
import os,sys
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[_R+'/art',_R+'/trailer']
import sys,math,random,subprocess,numpy as np
from multiprocessing import Pool
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import art, rig
from art import rgb
import alive as A, tj_bg as B
from tj_bg import C
FPS=60
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*max(0,min(1,u))
def put(c,s,x,y):
    x,y=int(round(x)),int(round(y))
    if x>=c.width or y>=c.height or x+s.width<=0 or y+s.height<=0: return
    c.alpha_composite(s,(max(x,0),max(y,0)),(max(-x,0),max(-y,0),min(s.width,c.width-x),min(s.height,c.height-y)))
def crop(l,x,y=0,w=480,h=270): x=int(round(max(0,min(x,l.width-w)))); return l.crop((x,y,x+w,y+h))
def shadow(c,x,y,w,a=90):
    g=Image.new('RGBA',(int(w*2)+1,8),(0,0,0,0)); ImageDraw.Draw(g).ellipse([0,0,w*2,6],fill=(16,22,30,a)); put(c,g,x-w,y-4)
def flip(im): return im.transpose(Image.FLIP_LEFT_RIGHT)
def man(c,x,y,im,sh=True):
    if sh: shadow(c,x,y,15)
    put(c,im,x-62,y-113)
def old(c,x,y,im,left=False):
    shadow(c,x,y,20); put(c,flip(im) if left else im,x-(130-1-52 if left else 52),y-113)
def puss(c,x,y,im,left=False,sh=True):
    if sh: shadow(c,x,y,13,70)
    put(c,flip(im) if left else im,x-36,y-54)
def overlay(c,col,a):
    if a>0: c.alpha_composite(Image.new('RGBA',c.size,rgb(col)+(int(max(0,min(1,a))*255),)))
def leaves_fx(c,t,seed,n,cols,vx=(-40,-14),vy=(8,24),s=1.8):
    d=ImageDraw.Draw(c); r=random.Random(seed); W,H=c.size
    for i in range(n):
        x=(r.uniform(0,W+40)+t*r.uniform(*vx)+math.sin(t*r.uniform(1.5,3.5)+i)*7)%(W+40)-20; y=(r.uniform(0,H+20)+t*r.uniform(*vy))%(H+20)-10
        k=r.uniform(.7,s); a=t*r.uniform(2,6)+i
        d.polygon([(x-math.cos(a)*k*1.6,y-math.sin(a)*k),(x,y-k*.7),(x+math.cos(a)*k*1.6,y+math.sin(a)*k),(x,y+k*.7)],fill=C(r.choice(cols)))
def birds(c,t,items,col='3c3755'):
    d=ImageDraw.Draw(c)
    for i,(x,y,v) in enumerate(items):
        x+=v*t; y+=math.sin(t*2+i)*2; w=3.4*math.sin(t*9+i*1.9); d.line([x-4,y-w,x,y,x+4,y-w],fill=C(col))
def butterflies(c,t,seed,n,ylo,yhi):
    d=ImageDraw.Draw(c); r=random.Random(seed)
    for i in range(n):
        x=(r.uniform(0,480)+t*r.uniform(-18,22)+math.sin(t*2+i)*9)%480; y=r.uniform(ylo,yhi)+math.sin(t*r.uniform(2,4)+i)*9
        col=r.choice(['ff8a3c','ffffff','6fb8ff','ffe24a','e86ad0']); o=abs(math.sin(t*15+i))*3+.8
        d.polygon([(x,y),(x-o,y-3),(x-o,y+1)],fill=C(col)); d.polygon([(x,y),(x+o,y-3),(x+o,y+1)],fill=C(col))
def far(c,t,cam,sky=None):
    for im,x,y,v in B.CLOUDS: put(c,im,x+t*v-cam*.04,y)
    put(c,crop(B.M1,40+cam*.1),0,0); put(c,crop(B.M2,50+cam*.2),0,0)
def smoke(c,x,y,t):
    g=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(g)
    for i in range(14):
        u=(t*.22+i/14)%1; px=x+u*u*34+math.sin(u*9+i)*3; py=y-u*58; k=2+u*7
        d.ellipse([px-k,py-k*.8,px+k,py+k*.8],fill=(240,236,232,int(190*(1-u)*min(1,u*6))))
    c.alpha_composite(g)
def base(): return B.SKY.copy()
def hill_scene(t,cam):
    c=base(); far(c,t,cam); put(c,crop(B.F1,60+cam*.35),0,24)
    put(c,crop(B.HILL,cam),0,0); smoke(c,460-cam,86,t)
    return c
def front(c,t,cam,y=0): put(c,crop(B.FRONT,cam%360),0,y+math.sin(t*1.3)*.6)
# ---------- A: the house on the hill ----------
def sA(t):
    cam=62+ease(t/4.6)*86
    c=hill_scene(t,cam)
    old(c,452-cam,229,A.bobo('stand',t),True)
    man(c,348-cam,233,A.hero(2,'idle',t))
    if t<1.3: puss(c,540-cam,238,A.cat('sit',t),True)
    elif t<3.3:
        u=(t-1.3)/2.0; puss(c,lerp(540,392,u)-cam,238,A.cat('walk',t,(t-1.3)*10),True)
    else: puss(c,392-cam,238,A.cat('sit',t,front=True))
    butterflies(c,t,11,6,175,240); birds(c,t,((60,52,24),(84,70,23),(40,66,25)))
    leaves_fx(c,t,12,14,['ffe874','f0a838','ffffff'],(8,22),(-4,12),1.3)
    front(c,t,cam*1.7,16)
    return c
# ---------- B/C: the valley ----------
def valley(t,cam,level,dry,life):
    def comp(v):
        c=base(); far(c,t,cam*.5); put(c,crop(v[0],cam*.8),0,0); put(c,crop(B.BED,cam),0,0); return c
    c=comp(B.VG) if dry<1 else comp(B.VD)
    if 0<dry<1: c=Image.blend(c,comp(B.VD),round(dry*30)/30)
    B.water(c,t,level,cam)
    n=B.VG[1] if dry<1 else B.VD[1]
    if 0<dry<1: n=Image.blend(B.VG[1],B.VD[1],round(dry*30)/30)
    put(c,crop(n,cam*1.15),0,0)
    life(c,t,cam)
    return c
def person(c,x,y,kind,col,col2,t,ph=-1,face=1,hold=None,sad=False,k=1.25):
    im=A.folk(kind,round((ph%6.2832)*3)/3 if ph>=0 else -1,col,col2,face,hold,sad,A.blinkf(t,x%3))
    if k!=1: im=im.resize((round(34*k),round(44*k)),Image.NEAREST)
    if face<0: pass
    bob=1 if (ph<0 and math.sin(t*2.4+x)>.3) else 0
    shadow(c,x,y,7*k,70); put(c,im,x-16*k,y-42*k-bob)
def life_happy(c,t,cam):
    o=-cam
    # children chasing along the bank
    for i,(kind,a,b,s) in enumerate((('boy','d8483c','f0d060',0),('girl','e87ab0','8c3c78',-26),('boy','3c7cc8','e8e4d8',-50))):
        x=130+t*52+s+o; person(c,x,262+i%2*3-abs(math.sin(t*9+i))*3,kind,a,b,t,t*11+i,1,'up' if i==1 else None)
    person(c,360+o,246,'woman','2c8c7c','d84a5c',t,hold='jug',face=-1)
    person(c,386+o,250,'woman','8c4ab0','f0b840',t,face=-1)
    person(c,472+o,260,'elder','6a5a44','3c3428',t,face=-1)
    person(c,120+(t*14)+o,190,'man','4c6ca0','d8c090',t,t*6,1,k=.9)
    person(c,430-(t*9)+o,188,'woman','c86a3c','5c8c4c',t,t*5,-1,'jug',k=.9)
    d=ImageDraw.Draw(c)
    for i,x in enumerate((230,252,281)):
        x=x+o+math.sin(t*.9+i)*8+t*7; y=216+i*8+math.sin(t*4+i)*.7
        d.ellipse([x-5,y-3,x+5,y+2],fill=C('f4f0e4')); d.ellipse([x+2,y-8,x+8,y-3],fill=C('f4f0e4' if i else 'd8a860')); d.line([x+8,y-5,x+11,y-4],fill=C('f09830'),width=2); d.point((x+5,y-6),fill=C('181018')); d.line([x-9,y+3,x+7,y+3],fill=C('c8f0ec'))
    butterflies(c,t,21,7,185,250); birds(c,t,((40,60,30),(70,48,27)))
def life_dry(c,t,cam):
    o=-cam
    person(c,178+o,258,'girl','b8688c','6c3458',t,sad=True,face=1)
    person(c,204+o,260,'woman','3c7468','a84050',t,hold='jug',face=-1,sad=True)
    person(c,330+o,252,'elder','5c5040','302a24',t,sad=True,face=-1)
    person(c,368+o,256,'man','46587c','b09c74',t,sad=True,face=-1)
    person(c,452+o,262,'boy','b0503c','c8b060',t,sad=True,face=-1)
    d=ImageDraw.Draw(c)
    for x in (222,236,394):
        x+=o; d.ellipse([x-5,252,x+5,262],fill=C('a8683c')); d.rectangle([x-2,247,x+2,253],fill=C('a8683c')); d.line([x-3,247,x+3,247],fill=C('d89c64'))
    leaves_fx(c,t,31,26,['c49a4c','8c6c34','dcc080'],(-70,-30),(10,26),1.7)
def sB(t): return valley(t,70+ease(t/3.6)*60,1.0,0.0,life_happy)
def sC(t):
    cam=130+ease(t/5.6)*40; dry=ease((t-.7)/2.6); level=1-ease((t-.4)/3.0)
    c=valley(t,cam,level,dry,life_dry if t>1.45 else life_happy)
    overlay(c,'1c1024',max(0,1-abs(t-1.45)/.45)*.92)
    overlay(c,'e8b060',.16*dry)
    if .7<t<1.9: pass
    return c
# ---------- D: looking down from the hill ----------
def lookbg():
    return None
def ledge_front():
    im,ys=B.land(520,[(0,206),(120,212),(230,222),(290,246),(330,272),(520,300)],'4c6a30',['38542a','6c8c3c','a4a448','2c4424'],701,blades=('3f6b36','6d8f3a','a3a845','2c4d33','c7a94a'),dens=1.4)
    B.rocks(im,ys,702,12,(14,40),(8,22),(16,50)); d=ImageDraw.Draw(im); art.birch(d,random.Random(703),22,214,150)
    return im
LF=ledge_front()
def sD(t):
    c=base(); far(c,t,40)
    v=art.new(480,270); put(v,crop(B.VD[0],120),0,0); put(v,crop(B.BED,150),0,0); B.water(v,t,0.08,150); put(v,crop(B.VD[1],172),0,0); life_dry(v,t,150)
    put(c,v.crop((0,100,480,270)).resize((480,134),Image.BOX),0,138)
    hz=np.zeros((78,480,4),np.uint8); hz[...,:3]=rgb('e8c8a4'); hz[...,3]=np.interp(np.arange(78),[0,34,50,77],[0,120,100,0]).astype(np.uint8)[:,None]; put(c,Image.fromarray(hz),0,132)
    overlay(c,'3c2c50',.2)
    put(c,LF,-t*2,0)
    man(c,150-t*2,215,A.hero(4,'idle',t))
    puss(c,196-t*2,224,A.cat('back',t))
    d=ImageDraw.Draw(c); r=random.Random(41)
    for i in range(16):
        x=(r.uniform(0,640)-t*r.uniform(150,260))%640-80; y=r.uniform(20,230); L=r.uniform(14,40)
        d.line([x,y,x+L,y+math.sin(x/30)*2],fill=(240,236,240,255))
    leaves_fx(c,t,42,24,['d8a040','a06c2c','ecc864'],(-120,-70),(6,22),2.0)
    z=1+ease(t/2.8)*.14
    return zoom(c,z,170,180)
def zoom(c,z,cx,cy):
    if z<=1.001: return c
    big=c.resize((1920,1080),Image.NEAREST)
    w,h=1920/z,1080/z; x=max(0,min(1920-w,cx*4-w/2)); y=max(0,min(1080-h,cy*4-h/2))
    return big.resize((960,540),Image.BOX,box=(x,y,x+w,y+h))
def zpt(px,py,z,cx,cy):
    w,h=480/z,270/z; x=max(0,min(480-w,cx-w/2)); y=max(0,min(270-h,cy-h/2)); return ((px-x)*z*2,(py-y)*z*2)
# ---------- E: grandfather and grandson ----------
def sE(t):
    cam=168
    c=hill_scene(t+4,cam); overlay(c,'f09050',.1)
    nod=.13*math.sin(max(0,min(1,(t-6.0)/.6))*math.pi*2)
    reach=2.5*ease((t-3.2)/.4)*(1-ease((t-5.8)/.5))
    old(c,204,240,A.bobo('kneel',t,talk=(.9<t<2.7 or 3.3<t<5.1),hand=round(reach*2)/2))
    man(c,276,241,flip(A.kneel(t,talk=6.1<t<7.2,nod=round(max(0,nod),2))))
    puss(c,318,244,A.cat('sit',t,look=0),True)
    leaves_fx(c,t,51,16,['ffd870','f09a40','fff0c0'],(-26,-8),(8,20),1.5)
    front(c,t,200,24)
    return c
def camE(t):
    z=lerp(1.0,1.85,ease(t/1.3)); return z,lerp(240,248,ease(t/1.3)),lerp(150,184,ease(t/1.3))
# ---------- F: departure ----------
def sF(t):
    cam=170-ease((t-.7)/1.9)*110
    c=hill_scene(t+13,cam)
    old(c,452-cam,230,A.bobo('stand',t),True)
    if t<.45: man(c,372-cam,235,A.hero(0,'idle',t,pack=False))
    elif t<.8: man(c,372-cam,235-abs(math.sin((t-.45)/.35*math.pi))*4,A.hero(0,'idle',t,pack=True))
    else:
        u=t-.8; man(c,372-u*72-cam,235+u*7,A.hero(6,'walk',t,u*8.4))
    if t<1.1: puss(c,410-cam,240,A.cat('sit',t),True)
    else: u=t-1.1; puss(c,410-u*76-cam,240+u*6,A.cat('walk',t,u*12),True)
    birds(c,t,((300,50,-22),(322,62,-24))); butterflies(c,t,61,5,180,240)
    leaves_fx(c,t,62,14,['ffe874','f0a838','ffffff'],(-26,-6),(6,18),1.3)
    front(c,t,cam*1.7,18)
    return c
# ---------- G: the road ----------
def dust(c,x,y,t,n=8,col='d8c090',spread=18):
    d=ImageDraw.Draw(c); r=random.Random(int(x)+7)
    for i in range(n):
        u=(t*r.uniform(2,3.4)+r.random())%1; px=x-u*spread-r.uniform(0,5); py=y-math.sin(u*3.1)*r.uniform(2,8); k=2.4*(1-u)
        d.ellipse([px-k,py-k,px+k,py+k],fill=C(col))
def key(c,x,y,word,pressed):
    d=ImageDraw.Draw(c); d.fontmode='1'; y+=1 if pressed else 0
    d.rectangle([x,y,x+13,y+13],fill=C('2c1c28')); d.rectangle([x+1,y+1,x+12,y+(11 if not pressed else 12)],fill=C('fff4dc' if not pressed else 'ffd060'))
    d.text((x+4,y),'E',font=F9,fill=C('3c2430'))
    d.text((x+18,y+1),word,font=F9,fill=C('ffffff'),stroke_width=1,stroke_fill=C('2c1c28'))
def g_run(t):
    cam=t*150
    c=base(); far(c,t,cam*.3); put(c,crop(B.JF[0],40+cam*.35),0,6); put(c,crop(B.JF[1],60+cam),0,0)
    x=170+t*20; man(c,x,238,A.hero(2,'run',t,t*12.5)); dust(c,x-12,238,t)
    puss(c,x+74+math.sin(t*3)*6,242-abs(math.sin(t*9))*3,A.cat('run',t,t*14)); butterflies(c,t,71,5,180,230)
    leaves_fx(c,t,72,18,['ffd860','d89030','a8c850'],(-130,-60),(10,30)); front(c,t,cam*1.6,20); return c
def g_gap(t):
    c=base(); far(c,t,90+t*8); put(c,B.JG,0,0)
    def arc(u,x0,x1,y0,y1,h): return lerp(x0,x1,u),lerp(y0,y1,u)-math.sin(max(0,min(1,u))*math.pi)*h
    # cat leaps first
    if t<.2: puss(c,lerp(150,190,t/.2),207,A.cat('run',t,t*14))
    elif t<.75: x,y=arc((t-.2)/.55,190,316,207,199,44); puss(c,x,y,A.cat('run',t,1.2),sh=False)
    else: puss(c,lerp(316,404,(t-.75)/.55),199,A.cat('run',t,t*14) if t<1.3 else A.cat('sit',t))
    if t<.55: x=lerp(80,188,t/.55); man(c,x,207,A.hero(2,'run',t,t*12.5)); dust(c,x-12,207,t)
    elif t<1.15:
        u=(t-.55)/.6; x,y=arc(u,188,308,207,199,60); im,_=A.pose(((1.25,1.7),(-.35,1.5)),((2.5-u,.3),(1.7-u*.6,.4)),lean=.28-u*.4,hip=0,t=t,talk=True); man(c,x,y,im,False)
    elif t<1.3: im,_=A.pose(((1.0,1.9),(.3,1.7)),((.9,.5),(.6,.5)),lean=.4,hip=13,t=t); man(c,310,199,im); dust(c,326,199,t,12,spread=36)
    else: man(c,310+(t-1.3)*130,199,A.hero(2,'run',t,t*12.5))
    birds(c,t,((330,60,-30),(352,50,-33))); leaves_fx(c,t,73,12,['ffe0a0','d8a050'],(-60,-20),(8,22)); return c
def g_climb(t):
    c=base(); far(c,t,150); put(c,B.JL,0,0)
    if t<1.15:
        u=t/1.15; step=u*3.4; y=lerp(232,162,u)-abs(math.sin(step*math.pi))*3; s=math.sin(step*math.pi)
        legs=((1.1+.35*s,1.9+.3*s),(.35-.35*s,.7-.4*s)); arms=((2.75+.25*s,.25),(2.55-.35*s,.45))
        im,_=A.pose(legs,arms,lean=.12,hip=2,t=t); man(c,247,y,im,False); dust(c,262,y-30,t,5,'c8a484',10)
    elif t<1.4:
        u=ease((t-1.15)/.25); im,_=A.pose(((1.5,1.8),(.9,1.9)),((.9,.9),(.7,1.0)),lean=.55,hip=12,t=t); man(c,lerp(250,282,u),lerp(162,134,u),im,False)
    else: man(c,282+(t-1.4)*90,134,A.hero(2,'walk',t,t*9))
    if t<.3: puss(c,216,232,A.cat('sit',t))
    elif t<.75: u=(t-.3)/.45; puss(c,lerp(216,300,u),lerp(232,134,u)-math.sin(u*math.pi)*34,A.cat('run',t,1.2),sh=False)
    else: puss(c,300+max(0,t-1.3)*70,134,A.cat('sit',t,front=True) if t<1.3 else A.cat('walk',t,t*13))
    leaves_fx(c,t,74,12,['ffe0a0','a8c850'],(-40,-10),(14,30)); return c
def g_slide(t):
    c=base(); far(c,t,200+t*30); put(c,crop(B.F1,200),0,60); put(c,B.JS,0,0)
    u=min(1,t/1.5); x=lerp(70,392,u*u*.45+u*.55); y=B.SL(x)+1
    im,_=A.pose(((1.45,.15),(1.15,.55)),((2.3,.3),(-1.0,.4)),lean=-.42,hip=21,t=t,talk=True)
    if x<386: im=im.rotate(-21,center=(62,114),resample=Image.NEAREST)
    man(c,x,y+3,im,False); dust(c,x-14,y,t,18,'e0d0b0',46)
    cx=min(440,x+62); puss(c,cx,B.SL(cx)+1,A.cat('run',t,t*15).rotate(-18 if cx<385 else 0,center=(36,54),resample=Image.NEAREST),sh=False)
    d=ImageDraw.Draw(c); r=random.Random(75)
    for i in range(14):
        v=(t*r.uniform(.8,1.5)+r.random())%1; px=60+v*380+r.uniform(-10,10); py=B.SL(px)-abs(math.sin(v*22+i))*7; d.ellipse([px-2,py-3,px+2,py+1],fill=C('8c7458'))
    return c
def river_water(c,t,y0=196):
    a=np.array(c); H=270; n=H-y0; i=np.arange(n); sy=np.clip(y0-1-(i*.9).astype(int),0,None)
    sh=np.round(np.sin(i*.8+t*4)*np.minimum(3,.5+i*.06)+t*0).astype(int); cols=(np.arange(480)[None,:]-sh[:,None])%480
    rows=a[sy[:,None],cols].astype(np.float32); m=(.5+.3*i/n)[:,None,None]
    rows[...,:3]=rows[...,:3]*(1-m)+np.array((26,130,150))*m; a[y0:]=rows.astype(np.uint8); a[y0:,:,3]=255
    c=Image.fromarray(a); d=ImageDraw.Draw(c); r=random.Random(77)
    for k in range(90):
        y=y0+2+r.random()**1.3*(n-4); x=(r.uniform(0,540)-t*r.uniform(80,150))%540-30; L=3+(y-y0)*r.uniform(.05,.22); d.line([x,y,x+L,y],fill=C(r.choice(['d8fcf4','8cd8d8','ffffff'])))
    return c
def g_river(t):
    cam=t*70
    c=base(); far(c,t,cam*.2); put(c,crop(B.JR[0],30+cam*.5),0,0); c=river_water(c,t)
    bob=math.sin(t*4.2)*1.8; x=190+t*34; ly=234+bob
    if .55<t<1.15:
        u=(t-.55)/.6; f=rig.fish(8,t*26,.8).rotate(60-120*u,expand=True); put(c,f,306+u*54,236-math.sin(u*math.pi)*46)
    d=ImageDraw.Draw(c)
    d.line([x-58,ly+4,x+62,ly+4],fill=C('4c2c1c'),width=13); d.line([x-58,ly+2,x+62,ly+2],fill=C('9a6438'),width=10); d.line([x-54,ly-2,x+58,ly-2],fill=C('c89460'),width=2)
    for k in range(7): d.line([x-48+k*16,ly+3+k%3,x-38+k*16,ly+3+k%3],fill=C('5c3820'))
    d.ellipse([x+56,ly-3,x+68,ly+10],fill=C('e0b878')); d.ellipse([x+59,ly+1,x+65,ly+6],fill=C('9c7448'))
    s=math.sin(t*3.6)
    im,hand=A.pose(((1.5,1.55),(.05,1.62)),((.95+s*.4,.7),(.6+s*.4,.8)),lean=.14+s*.07,hip=15,t=t,pack=True)
    man(c,x-8,ly-2,im,False)
    d=ImageDraw.Draw(c); hx,hy=x-8-62+hand[0],ly-2-113+hand[1]; d.line([hx-8,hy-22,hx+26+s*10,hy+52],fill=C('6c4428'),width=3); d.line([hx-8,hy-23,hx+10,hy+14],fill=C('b8844c'))
    puss(c,x+36,ly-1,A.cat('sit',t),sh=False)
    d=ImageDraw.Draw(c)
    for k in range(10): px=x+66+(k*7+t*60)%34; d.line([px,ly+9+k%3,px+5,ly+9+k%3],fill=C('e8fcf8'))
    for k in range(8): px=x-62-(k*9+t*70)%60; d.line([px,ly+8+(k%4)*2,px+9,ly+8+(k%4)*2],fill=C('c8f4ec'))
    birds(c,t,((380,60,-40),(404,76,-44))); put(c,crop(B.JR[1],cam*1.8),0,16); return c
def plank(c,x,y,L=108):
    d=ImageDraw.Draw(c); d.rectangle([x,y-7,x+L,y+1],fill=C('8c5a34')); d.rectangle([x,y-7,x+L,y-5],fill=C('c8945c')); d.line([x,y+1,x+L,y+1],fill=C('4c2c1c'))
    for k in range(1,6): d.line([x+k*18-6,y-3,x+k*18+5,y-3],fill=C('5c3820'))
    for px in (x+5,x+L-6): d.rectangle([px,y-4,px+1,y-3],fill=C('d8d0c4'))
def g_plank(t):
    c=base(); far(c,t,260); put(c,crop(B.F1,100),0,52)
    d=ImageDraw.Draw(c); d.rectangle([214,212,306,270],fill=(40,34,56,255))
    for k in range(6): d.rectangle([214,222+k*8,306,230+k*8],fill=(78-k*9,66-k*8,96-k*10,255))
    put(c,B.JV,0,0)
    drag=ease((t-.25)/1.25)
    px=lerp(26,206,drag); y=212
    plank(c,px,y)
    if t<1.5:
        u=(t-.25)*8
        legs=((.45*math.sin(u),.35+max(0,math.cos(u))*.7),(-.45*math.sin(u),.35+max(0,-math.cos(u))*.7)) if t>.25 else ((.2,.2),(-.2,.2))
        im,_=A.pose(legs,((1.15,.15),(1.0,.2)),lean=.4 if t>.25 else .1,hip=5,t=t,pack=True)
        man(c,px-28,y,im)
        if t>.25: dust(c,px+4,y,t,10)
        key(c,int(px-44),96,'Кашидан',t>.25)
    elif t<1.75: man(c,178,212,A.hero(2,'idle',t))
    else:
        u=t-1.75; x=178+u*150; man(c,x,212 if x<206 or x>314 else 206,A.hero(2,'walk',t,u*9.4))
    cx=150 if t<1.55 else 150+(t-1.55)*295
    puss(c,cx,212 if cx<206 or cx>314 else 205,A.cat('sit',t,front=True) if t<1.55 else A.cat('walk',t,t*13))
    if 1.5<t<1.9: dust(c,314,212,t,14,spread=30); dust(c,226,212,t,10)
    birds(c,t,((60,60,34),(80,72,31))); leaves_fx(c,t,76,12,['ffe0a0','d8a050','ffd0e0'],(-30,-8),(8,22)); return c
GB=[(g_run,1.5),(g_gap,1.7),(g_climb,1.8),(g_slide,1.5),(g_river,1.9),(g_plank,2.8)]
def sG(t):
    for fn,dur in GB:
        if t<dur or fn is g_plank:
            c=fn(t); u=min(t/.14,(dur-t)/.14)
            if u<1:
                d=ImageDraw.Draw(c); w=int(480*(1-max(0,u)))
                if t<dur/2: d.polygon([(480-w,0),(520,0),(520,270),(480-w-40,270)],fill=C('141020'))
                else: d.polygon([(-40,0),(w+40,0),(w,270),(-40,270)],fill=C('141020'))
            return c
        t-=dur
from tj_giant import scene as sH, zoom_state
# ---------- I: title on the very first painting ----------
def sI(t):
    import render as R1
    c=R1.scene1(min(3.7,t*.62))
    man(c,408,254,flip(A.hero(2,'idle',t)),True); puss(c,372,258,A.cat('sit',t),True)
    overlay(c,'101830',.12*ease(t/1.0))
    u=ease((t-.5)/.7)
    if u>0:
        im=TITLE; y=58-(1-u)*18
        im2=im.copy(); a=np.array(im2); a[...,3]=(a[...,3]*u).astype(np.uint8); put(c,Image.fromarray(a),240-im.width//2,y)
        d=ImageDraw.Draw(c); r=random.Random(9)
        for i in range(16):
            x=240+r.uniform(-130,130); yy=r.uniform(52,112); s=max(0,math.sin(t*4+i*1.7))*3*u
            if s>.6: d.line([x-s,yy,x+s,yy],fill=C('fff6c8')); d.line([x,yy-s,x,yy+s],fill=C('fff6c8'))
    if t>1.7:
        d=ImageDraw.Draw(c); d.fontmode='1'; s='ба зудӣ'; w=d.textlength(s,font=F11)
        d.text((240-w/2,112),s,font=F11,fill=C('fff4dc'),stroke_width=1,stroke_fill=C('2c1c38'))
    return c
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F9=ImageFont.truetype(SANS,9); F11=ImageFont.truetype(SANS,11); FB=ImageFont.truetype(SANS,11)
import render as R1
TITLE=R1.title('Ҷӯйи бобо',ImageFont.truetype(SERIF,38),'fff8e0','ffb860','2c1828')
# ---------- bubbles (drawn after the camera, in 480 space) ----------
@lru_cache(maxsize=600)
def bubble(text,n,tail):
    lines=text.split('\n'); d0=ImageDraw.Draw(Image.new('RGBA',(1,1)))
    w=int(max(d0.textlength(l,font=FB) for l in lines))+18; h=14*len(lines)+11
    im=Image.new('RGBA',(w+4,h+14),(0,0,0,0)); d=ImageDraw.Draw(im); d.fontmode='1'
    tx=max(16,min(w-14,tail))
    d.rounded_rectangle([2,2,w+1,h+2],radius=7,fill=(40,26,44,255))
    d.polygon([(tx-7,h),(tx+9,h),(tx-2,h+13)],fill=(40,26,44,255))
    d.rounded_rectangle([0,0,w-1,h],radius=7,fill=(255,250,236,255),outline=(40,26,44,255))
    d.polygon([(tx-5,h),(tx+6,h),(tx-2,h+9)],fill=(255,250,236,255)); d.line([(tx-6,h),(tx-2,h+9),(tx+7,h)],fill=(40,26,44,255))
    left=n
    for i,l in enumerate(lines):
        d.text((9,5+i*14),l[:max(0,left)],font=FB,fill=(44,28,46,255)); left-=len(l)
    return im,tx
def say(c,t,t0,t1,text,pos,side=0):
    if not t0<=t<t1: return
    sx,sy=pos[0]/2,pos[1]/2
    n=int((t-t0-.12)*30)
    full,_=bubble(text,999,0)
    x=max(6,min(480-full.width-4,sx-full.width/2+side)); y=max(5,sy-full.height-1)
    im,tx=bubble(text,min(n,len(text)+1),int(sx-x))
    k=min(1,(t-t0)/.16); k=k*(1+.18*math.sin(k*math.pi)) if k<1 else 1
    if t1-t<.1: k=(t1-t)/.1
    b=im if k==1 else im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))),Image.NEAREST)
    big=b.resize((b.width*2,b.height*2),Image.NEAREST)
    bx=(x+tx)*2-tx*2*k; by=(y+im.height)*2-big.height+(math.sin(t*3)*2 if k==1 else 0)
    put(c,big,bx,by)
def card(c,t,t0,t1,text):
    if not t0<=t<t1: return
    u=min(1,(t-t0)/.3,(t1-t)/.3)
    im=Image.new('RGBA',(480,22),(0,0,0,0)); d=ImageDraw.Draw(im); d.fontmode='1'; w=d.textlength(text,font=FB)
    d.rectangle([240-w/2-12,2,240+w/2+12,19],fill=(24,14,30,215)); d.line([240-w/2-12,2,240+w/2+12,2],fill=(224,180,110,255)); d.line([240-w/2-12,19,240+w/2+12,19],fill=(224,180,110,255))
    d.text((240-w/2,4),text,font=FB,fill=(255,244,220,255))
    a=np.array(im); a[...,3]=(a[...,3]*u).astype(np.uint8); big=Image.fromarray(a).resize((960,44),Image.NEAREST); put(c,big,0,26)
# ---------- timeline ----------
SC=[('A',sA,4.6),('B',sB,3.6),('C',sC,5.6),('D',sD,3.0),('E',sE,8.0),('F',sF,2.8),('G',sG,sum(d for _,d in GB)),('H',sH,11.8),('I',sI,4.2)]
START={}; _t=0
for k,_,d in SC: START[k]=_t; _t+=d
END=_t; N=int(round(END*FPS))
def render_scene(k,fn,t):
    c=fn(t)
    if k=='E':
        z,cx,cy=camE(t); c=zoom(c,z,cx,cy)
    if c.size==(480,270): c=c.resize((960,540),Image.NEAREST)
    if k=='C':
        card(c,t,.5,2.4,'Рӯзҳо мегузаштанд…'); card(c,t,2.6,5.4,'Пас аз якуним моҳ об тамом шуд.')
        cam=130+ease(t/5.6)*40
        say(c,t,2.7,4.15,'Модарҷон,\nташнаам…',((178-cam)*2,206*2),-4)
        say(c,t,4.25,5.5,'Дарё хушк шуд…',((330-cam)*2,202*2),14)
    if k=='E':
        pb=zpt(226,166,*camE(t)); py=zpt(262,160,*camE(t))
        say(c,t,.9,3.15,'Писарам, оби деҳа\nхушк шуда истодааст.',pb,-40)
        say(c,t,3.3,5.75,'Ман пир шудам.\nСарчашмаро ту ёб.',pb,-40)
        say(c,t,6.05,7.8,'Хуб, бобоҷон.\nМеравам!',py,40)
    if k=='F':
        cam=170-ease((t-.7)/1.9)*110
        say(c,t,.5,2.5,'Сафарат бехатар!',((472-cam)*2,152*2),-10)
    if k=='H':
        import tj_giant as G
        say(c,t,3.5,5.0,'Ин… кист?',G.hero_head(t),24)
        say(c,t,6.15,7.0,'Раҳмат!',G.hero_head(t),24)
    return c
def frame(i):
    t=i/FPS
    for k,fn,d in SC:
        if t<START[k]+d or k=='I':
            lt=t-START[k]; c=render_scene(k,fn,lt); break
    # fades between story scenes
    f=0
    if t<.6: f=1-t/.6
    for k in 'BCDEFGHI':
        d=abs(t-START[k]); w=.18 if k in 'BC' else .28
        if d<w: f=max(f,1-d/w)
    if t>END-.5: f=max(f,(t-(END-.5))/.5)
    if k=='C': f=f
    if f>0: overlay(c,'0c0814',f)
    return c.convert('RGB')
def raw(i): return frame(i).tobytes()
if __name__=='__main__':
    if sys.argv[1]=='test':
        ts=[float(v) for v in sys.argv[2:]]
        S=Image.new('RGB',(1920,540*((len(ts)+1)//2)))
        for n,t in enumerate(ts): S.paste(frame(int(t*60)),((n%2)*960,(n//2)*540))
        S.save('t4.png')
    elif sys.argv[1]=='times': print(START,END)
    else:
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 960x540 -r 60 -i - -vf scale=1920:1080:flags=neighbor,format=yuv420p -c:v libx264 -preset medium -profile:v high -b:v 10M -minrate 10M -maxrate 10M -bufsize 10M -x264-params nal-hrd=cbr:force-cfr=1 {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
        with Pool(2) as pool:
            for b in pool.imap(raw,range(N),chunksize=4): p.stdin.write(b)
        p.stdin.close(); assert p.wait()==0
