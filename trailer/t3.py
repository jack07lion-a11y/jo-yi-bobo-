# Trailer 3 — announcement of episode 2 «Номаи шаҳри хомӯш». 30 s. A different world: sand, ochre ruins, indigo night, silence.
import os,sys,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/ep2')
from tl import *
import world2 as W, art2 as X
from PIL import ImageDraw,ImageFilter
from functools import lru_cache
def Cc(h,a=255): return X.C(h,a)
def blend(a,b,u): return Image.blend(a.convert('RGBA'),b.convert('RGBA'),max(0,min(1,u)))
def put(c,s,x,y): tj.put(c,s,x,y)
def flip(im): return im.transpose(Image.FLIP_LEFT_RIGHT)
def shadow(c,x,y,w,a=80): tj.shadow(c,x,y,w,a)
HERO='ds'
def hero(mode,t,ph=0,d=2): return A.hero(d,mode,t,ph,outfit=HERO)
# ---------------- 1. the letter on the table ----------------
@lru_cache(maxsize=1)
def table_bg():
    c=Image.new('RGBA',(480,270),Cc('1a1020')); d=ImageDraw.Draw(c); r=random.Random(4)
    for y in range(0,270):
        t=y/270; d.line([0,y,480,y],fill=(int(26+30*t),int(16+14*t),int(30+10*t),255))
    d.rectangle([0,170,480,270],fill=Cc('4a2c24'))                                   # tabletop
    for i in range(34):
        y=172+i*3; d.line([0,y,480,y+r.randint(-1,1)],fill=Cc(r.choice(['5a3828','3c2420','4e3024'])))
    for x in (60,150,330,420): d.rectangle([x,0,x+14,170],fill=Cc('241420'))        # shelves in the dark
    d.rectangle([30,40,200,48],fill=Cc('3a2430')); d.rectangle([260,60,450,68],fill=Cc('3a2430'))
    for x in range(40,190,12): d.rectangle([x,26,x+8,40],fill=Cc(r.choice(['5a3a50','3c4c6c','6c4a3a'])))
    return c
def sc_letter(t):
    c=table_bg().copy(); d=ImageDraw.Draw(c)
    f=1+.08*math.sin(t*13)+.05*math.sin(t*31)
    for rr,a in ((190,18),(140,30),(96,46),(60,70)):
        g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([300-rr*f,120-rr*f*.8,300+rr*f,120+rr*f*.8],fill=(255,170,70,a)); c.alpha_composite(g)
    d=ImageDraw.Draw(c)
    # candle
    d.rectangle([292,128,308,196],fill=Cc('f0e0c0')); d.rectangle([302,128,308,196],fill=Cc('c8b090')); d.ellipse([288,124,312,134],fill=Cc('e8d4aa'))
    fl=3*math.sin(t*14)
    d.polygon([(300,96),(294+fl*.4,114),(300,128),(307+fl*.4,114)],fill=Cc('ffb040')); d.polygon([(300,106),(297,118),(300,126),(304,118)],fill=Cc('fff0b0'))
    # the letter: curled parchment with a seal
    ang=math.sin(t*.4)*.006
    L=Image.new('RGBA',(190,120),(0,0,0,0)); ld=ImageDraw.Draw(L)
    ld.polygon([(6,6),(184,0),(190,112),(0,120)],fill=Cc('e8d4a4')); ld.polygon([(6,6),(184,0),(184,6),(6,12)],fill=Cc('f6e8c0'))
    ld.polygon([(0,114),(190,106),(190,112),(0,120)],fill=Cc('b89c68'))
    r=random.Random(9)
    for i in range(9):
        y=24+i*10; x=18
        while x<166:
            w=r.randint(8,22); ld.line([x,y,x+w,y+r.choice([-1,0,0,1])],fill=Cc('5a3c2c'),width=2); x+=w+r.randint(4,7)
    ld.ellipse([140,80,168,106],fill=Cc('a82828')); ld.ellipse([144,84,164,102],fill=Cc('c83c3c')); ld.line([148,93,160,93],fill=Cc('8c1c1c'),width=2); ld.line([154,87,154,99],fill=Cc('8c1c1c'),width=2)
    L=L.rotate(-3+ang*57,expand=True,resample=Image.NEAREST)
    shadow(c,170,236,70,90); put(c,L,76,128)
    # grandfather's hand, laying it down
    u=ease(t/1.4); hx=lerp(10,92,u); hy=lerp(150,164,u)
    d=ImageDraw.Draw(c)
    d.polygon([(hx-80,hy-8),(hx-6,hy-14),(hx+22,hy-6),(hx+26,hy+6),(hx,hy+14),(hx-80,hy+16)],fill=Cc('4a3a8c'))
    for k in range(4): d.rectangle([hx+14+k*5,hy-10+k*2,hx+21+k*5,hy-4+k*2],fill=Cc('d8a070'))
    d.ellipse([hx-6,hy-12,hx+18,hy+12],fill=Cc('d8a070'))
    # cat looking on
    if t>1.0: shadow(c,400,240,26,90); put(c,tj.flip(A.cat('sit',t,front=True)).resize((108,108),Image.NEAREST),346,150)
    ov=Image.new('RGBA',c.size,(40,16,10,int(70*(1-ease(t/1.0))))); c.alpha_composite(ov)
    return zoom(c,1.0+.12*ease(t/4.5),240,150)
# ---------------- 2. leaving the green valley ----------------
def sc_leave(t):
    cam=170-ease(t/4.4)*90
    c=tj.hill_scene(t+13,cam); overlay(c,'f0a070',.20+.10*ease(t/4))
    tj.old(c,452-cam,230,A.bobo('stand',t),True)
    u=ease((t-.4)/3.6)
    x=372-cam-u*110; tj.man(c,x,235+u*6,A.hero(6,'walk',t,max(0,t-.4)*8.2,outfit=HERO) if t>.4 else A.hero(2,'idle',t,outfit=HERO))
    tj.puss(c,x+36,240+u*6,A.cat('walk',t,t*12) if t>.4 else A.cat('sit',t),True)
    tj.leaves_fx(c,t,62,12,['ffe874','f0a838','ffffff'],(-26,-6),(6,18),1.3); tj.front(c,t,cam*1.7,18)
    return zoom(c,1.12+.05*ease(t/4.4),250-t*14,190)
# ---------------- 3. the caravan on the dunes ----------------
def with_creatures_walk(c,t,cam,mood,hero_x=120,sc=1.0):
    ys=W.ground_y(cam,hero_x,mood)
    return c
def sc_dunes(t):
    cam=t*30
    c=W.scene(cam,'gold' if t>1.5 else 'dawn',t,sunpos=(380,150) if t>1.5 else None,moon=False)
    if t<=1.5 and t>1.0: c=blend(W.scene(cam,'dawn',t,moon=False),W.scene(cam,'gold',t,sunpos=(380,150),moon=False),(t-1.0)*2)
    gy=252
    ph=t*5.2
    for k,(dx,sc) in enumerate(((0,1),)): pass
    # camel with the cat on the saddle, Yovar walking in front, fennec running ahead
    camel=X.camel(ph*.8).resize((156,132),Image.NEAREST)
    shadow(c,250,gy-2,48,90); put(c,tj.flip(camel) if False else camel,170,gy-126+math.sin(ph*1.6)*1.4)
    put(c,A.cat('sit',t,look=.4).resize((50,50),Image.NEAREST),232,gy-126+math.sin(ph*1.6)*1.4-16)
    shadow(c,118,gy-1,14,80); put(c,hero('walk',t,ph*1.3,6),118-62,gy-113)
    fe=X.fennec(ph*2.4,'run'); put(c,fe,40+int(math.sin(t)*8),gy-52)
    # wind: drifting sand and the scarf of the hero is part of the sprite
    r=random.Random(3); d=ImageDraw.Draw(c)
    for i in range(34):
        x=(r.uniform(0,520)-t*r.uniform(60,140))%520-20; y=r.uniform(170,262); d.line([x,y,x+r.uniform(5,16),y],fill=(255,226,170,r.randint(70,140)))
    if t>1.0:
        o=Image.new('RGBA',c.size,(255,200,120,int(28*ease((t-1)/1.5)))); c.alpha_composite(o)
    # a hawk/owl high in the sky
    put(c,X.owl(abs(math.sin(t*5)),True),int(80+t*34),int(46+math.sin(t*1.3)*8))
    return zoom(c,1.18-.06*ease(t/6),230,200)
# ---------------- 4. the storm ----------------
def sc_storm(t):
    cam=300+t*55
    c=W.scene(cam,'gold',t,sunpos=(240,120),moon=False)
    o=Image.new('RGBA',c.size,(210,150,88,int(150*ease(t/1.6)))); c.alpha_composite(o)
    gy=250
    shadow(c,170,gy,14,60); h=hero('walk',t,t*6.2,6); put(c,h,170-62+int(math.sin(t*20)*1),gy-113)
    put(c,tj.flip(A.cat('walk',t,t*11)),96,gy-52)
    d=ImageDraw.Draw(c); r=random.Random(7)
    for i in range(120):
        x=(r.uniform(0,600)-t*r.uniform(380,700))%600-60; y=r.uniform(0,270); L=r.uniform(14,46); d.line([x,y,x+L,y+r.uniform(-1,1)],fill=(246,214,160,r.randint(70,190)),width=r.choice([1,1,2]))
    for i in range(40):
        x=(r.uniform(0,520)-t*r.uniform(500,900))%520; y=r.uniform(180,265); d.ellipse([x-1.5,y-1,x+1.5,y+1],fill=(150,100,60,200))
    o2=Image.new('RGBA',c.size,(190,126,70,int(80*math.sin(t*1.3)**2))); c.alpha_composite(o2)
    return zoom(c,1.2,190,200)
# ---------------- 5. the gate of the silent city ----------------
@lru_cache(maxsize=1)
def gate_bg():
    c=W.scene(380,'night',0,moon=True,city=False)
    d=ImageDraw.Draw(c)
    # the great wall and gate, moonlit
    d.rectangle([0,120,480,270],fill=Cc('4a3e78')); d.rectangle([0,120,480,128],fill=Cc('8a7eb8'))
    for x in range(0,480,24): d.rectangle([x,110,x+14,120],fill=Cc('4a3e78')); d.rectangle([x,110,x+14,112],fill=Cc('8a7eb8'))
    r=random.Random(2)
    for i in range(260): x,y=r.randrange(480),r.randrange(130,270); d.rectangle([x,y,x+r.randint(4,12),y+1],fill=Cc(r.choice(['3c3068','5a4e8c'])))
    d.rectangle([190,70,290,270],fill=Cc('4a3e78')); d.pieslice([190,42,290,102],180,360,fill=Cc('4a3e78'))
    d.rectangle([204,96,276,270],fill=Cc('0c0a1c')); d.pieslice([204,66,276,126],180,360,fill=Cc('0c0a1c'))
    for x,y in ((176,100),(300,100)):                                                 # hanging lanterns
        d.line([x,y-30,x,y-8],fill=Cc('2a2038')); d.rectangle([x-6,y-8,x+6,y+8],fill=Cc('ffb050')); d.rectangle([x-3,y-5,x+3,y+5],fill=Cc('fff0b0'))
    return c
def sc_gate(t):
    c=gate_bg().copy(); d=ImageDraw.Draw(c)
    kinds=[(70,236,0),(112,242,1),(150,238,2),(330,240,1),(372,236,0),(414,244,2),(452,240,1),(34,242,2)]
    for i,(x,y,k) in enumerate(kinds):
        fol=X.stone_folk(k,True,t+i).resize((75,120),Image.NEAREST)
        tint=Image.new('RGBA',fol.size,(60,60,130,70)); m=fol.split()[3]; fol=Image.composite(Image.blend(fol,tint,.5),fol,m)
        shadow(c,x,y,16,90); put(c,fol,x-37,y-118)
    # notes that never sound: pale rings that rise from open mouths and stop
    for i,(x,y,k) in enumerate(kinds):
        u=(t*.5+i*.37)%1; 
        g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([x+2-u*16,y-74-u*14,x+2+u*16,y-74+u*14],outline=(210,200,255,int(110*(1-u))),width=1); c.alpha_composite(g)
    # our two travellers, small, from behind
    shadow(c,232,262,14,100); put(c,A.hero(0,'idle',t,outfit=HERO),232-62,262-113); put(c,A.cat('back',t),170,262-60) if False else None
    put(c,A.cat('sit',t,front=False).resize((54,54),Image.NEAREST),176,262-52)
    tj.leaves_fx(c,t,5,12,['b8a8e8','8c7cc0'],(-40,-18),(4,12),1.2)
    vg=Image.new('RGBA',c.size,(8,6,24,int(60*(1-ease(t/1.2))))); c.alpha_composite(vg)
    return zoom(c,1.0+.22*ease(t/5),240,190)
# ---------------- 6. the bell and the title ----------------
def sc_bell(t):
    c=W.scene(520,'night',t,moon=True,city=False)
    d=ImageDraw.Draw(c)
    # a colossal bell tower, a bell cracked in two, light spilling from the crack
    d.polygon([(190,270),(210,60),(270,60),(290,270)],fill=Cc('2c2450')); d.polygon([(250,60),(270,60),(290,270),(260,270)],fill=Cc('201a40'))
    d.rectangle([184,52,296,64],fill=Cc('3a3068')); d.polygon([(196,52),(240,10),(284,52)],fill=Cc('3a3068'))
    d.rectangle([205,70,275,160],fill=Cc('0a081c')); d.rectangle([238,62,246,76],fill=Cc('6a5030'))
    d.polygon([(222,78),(236,70),(248,70),(262,78),(268,112),(280,140),(206,140),(218,112)],fill=Cc('c89a44')); d.polygon([(248,70),(262,78),(268,112),(280,140),(250,140)],fill=Cc('9a7430'))
    d.line([208,140,278,140],fill=Cc('e8c060'),width=3); d.ellipse([234,142,250,156],fill=Cc('6a5030'))
    u=ease((t-1.5)/2.4)
    d.polygon([(240,72),(246,96),(239,112),(247,140)],fill=Cc('1a1228'))                       # the crack
    for rr,a in ((90,18),(60,30),(34,60)):
        g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([242-rr*u,102-rr*u,242+rr*u,102+rr*u],fill=(255,214,120,int(a*u))); c.alpha_composite(g)
    d=ImageDraw.Draw(c); d.line([242,80,242,128],fill=(255,244,200,int(255*u)),width=2)
    for k in range(12):
        a=k/12*math.pi*2+t*.2; L=40+60*u; d.line([242,102,242+math.cos(a)*L*u,102+math.sin(a)*L*u],fill=(255,230,160,int(90*u)))
    # a thin river of fireflies / notes rising
    r=random.Random(6)
    for i in range(30):
        y=(r.uniform(0,300)-t*r.uniform(8,24))%300; x=242+math.sin(y*.05+i)*r.uniform(10,50)*u; d.point((x,y),fill=(255,236,170,200))
    ov=Image.new('RGBA',c.size,(0,0,0,int(180*max(0,1-t/.8)))); c.alpha_composite(ov)
    return zoom(c,1.0+.10*ease(t/5.8),242,130)
SH=[('letter',sc_letter,0.0,4.6),('leave',sc_leave,4.4,4.6),('dunes',sc_dunes,8.8,6.2),('storm',sc_storm,14.8,4.2),
    ('gate',sc_gate,18.8,5.6),('bell',sc_bell,24.2,5.8)]
TR=Trailer(SH,30.0,tint={'letter':(1.05,.96,.9),'storm':(1.05,.98,.9)},flashes=(24.25,))
if __name__=='__main__': run(TR,'t3')
