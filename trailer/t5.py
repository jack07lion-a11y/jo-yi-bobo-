# Trailer 5 — end of episode 2: the bell is mended, the city sings, water returns, the road home. 30 s.
import os,sys,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from t4 import *
def notes(c,t,x0,y0,spread,n,a=255,col=(255,236,170)):
    d=ImageDraw.Draw(c); r=random.Random(int(x0)+n)
    for i in range(n):
        u=(t*.28+r.random())%1; x=x0+r.uniform(-spread,spread)+math.sin(u*7+i)*10; y=y0-u*r.uniform(80,150)
        al=int(a*min(1,u*6,(1-u)*2)); s=2+r.random()*2
        g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([x-s*3,y-s*3,x+s*3,y+s*3],fill=col+(int(al*.2),)); c.alpha_composite(g)
        d=ImageDraw.Draw(c); d.ellipse([x-s,y-s*.8,x+s,y+s*.8],fill=col+(al,)); d.line([x+s,y,x+s,y-9],fill=col+(al,),width=2)
# ---- 1. the bell swings
def sc_ring(t):
    c=W.scene(520,'night',t,moon=True,city=False); d=ImageDraw.Draw(c)
    d.polygon([(190,270),(210,60),(270,60),(290,270)],fill=Cc('2c2450')); d.polygon([(250,60),(270,60),(290,270),(260,270)],fill=Cc('201a40'))
    d.rectangle([184,52,296,64],fill=Cc('3a3068')); d.polygon([(196,52),(240,10),(284,52)],fill=Cc('3a3068')); d.rectangle([205,70,275,160],fill=Cc('0a081c'))
    sw=math.sin(t*5.2)*math.exp(-t*.22)*.22
    bell=Image.new('RGBA',(120,120),(0,0,0,0)); bd=ImageDraw.Draw(bell)
    bd.polygon([(36,30),(50,22),(70,22),(84,30),(90,66),(102,92),(18,92),(30,66)],fill=Cc('e8b848')); bd.polygon([(70,22),(84,30),(90,66),(102,92),(72,92)],fill=Cc('b88830'))
    bd.line([20,92,100,92],fill=Cc('ffe080'),width=3); bd.ellipse([52,94,68,108],fill=Cc('7a5a20')); bd.rectangle([56,12,64,24],fill=Cc('6a5030'))
    bell=bell.rotate(math.degrees(sw),center=(60,12),resample=Image.NEAREST); put(c,bell,182,62)
    for k in range(5):
        u=((t*.9+k/5)%1); rr=20+u*160; g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([242-rr,126-rr*.9,242+rr,126+rr*.9],outline=(255,226,140,int(170*(1-u))),width=2); c.alpha_composite(g)
    glow(c,242,120,90,(255,210,110),70+40*abs(math.sin(t*5.2)))
    notes(c,t,242,120,80,18)
    ov=Image.new('RGBA',c.size,(0,0,0,int(170*max(0,1-t/.8)))); c.alpha_composite(ov)
    return zoom(c,1.0+.1*ease(t/4.8),242,120)
# ---- 2. the city sings
def sc_sing(t):
    c=W.scene(560,'dawn',t,moon=False,sunpos=(300,150),mix=min(1,.5+t*.1)); gy=250
    notes(c,t,240,200,230,34)
    for i,(x,k) in enumerate(((60,1),(150,0),(330,2),(420,1),(250,0))):
        s=1.0 if i!=4 else 1.25
        fol=X.stone_folk(k,True,t*1.7+i).resize((int(75*s),int(120*s)),Image.NEAREST)
        shadow(c,x,gy+2,16*s,80); put(c,fol,int(x-37*s),int(gy-118*s))
        u=((t*.8+i*.3)%1); g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([x+2-u*18,gy-72*s-u*14,x+2+u*18,gy-72*s+u*14],outline=(255,236,170,int(200*(1-u))),width=2); c.alpha_composite(g)
    o=Image.new('RGBA',c.size,(255,200,120,int(36*ease(t/2)))); c.alpha_composite(o)
    return zoom(c,1.15+.08*ease(t/5),250,190)
# ---- 3. water comes back through the old channel
def sc_water(t):
    cam=700
    c=W.scene(cam,'gold',t,sunpos=(380,140),moon=False)
    d=ImageDraw.Draw(c); gy=250
    front=lerp(500,-40,ease(t/4.6))
    chan=[(0,232),(480,222)]
    for x in range(0,480,2):
        if x>=front:
            y=212-(x/480)*8; w=8+x*.04
            a=Image.new('RGBA',(2,int(w*2)),Cc('2a8cc0'))
            d.rectangle([x,y,x+1,y+w],fill=Cc('2a8cc0')); 
            sh=math.sin(x*.12-t*7)
            if sh>.6: d.rectangle([x,y+1,x+1,y+2],fill=Cc('bfeeff'))
    # banks and sprouts
    r=random.Random(2)
    for i in range(60):
        x=r.uniform(0,480)
        if x>=front-10:
            u=ease((t-(480-x)/480*4.6-.5)/1.4)
            if u>0: h=u*r.uniform(4,12); d.line([x,212,x,212-h],fill=Cc('4a9a48'),width=1); d.point((x,212-h),fill=Cc(r.choice(['ffd24a','ffffff','ff8aa8'])))
    for k,(x,sc) in enumerate(((200,1.0),(260,.95),(320,.9))):
        fol=X.stone_folk(k,False,t).resize((int(75*sc),int(120*sc)),Image.NEAREST); put(c,fol,x-30,gy-int(116*sc))
    shadow(c,120,gy,14,90); put(c,tj.flip(A.hero(2,'idle',t,outfit=HERO)),120-62,gy-111)
    put(c,A.cat('sit',t).resize((52,52),Image.NEAREST),70,gy-50)
    return zoom(c,1.18,230,206)
# ---- 4. farewells and the long road
def sc_road(t):
    cam=800+t*25
    c=W.scene(cam,'dawn',t,moon=False,sunpos=(80,160),mix=.55+.3*ease(t/6)); gy=252
    o=Image.new('RGBA',c.size,(240,120,70,int(46*ease(t/5)))); c.alpha_composite(o)
    u=ease(t/5.8)
    x=150+u*160; ph=t*5.4
    for i,(fx,k) in enumerate(((60,0),(100,1),(30,2))):
        f=X.stone_folk(k,False,t+i).resize((50,80),Image.NEAREST); shadow(c,fx,gy,10,70); put(c,f,fx-25-int(u*20),gy-78)
    shadow(c,x,gy,14,90); put(c,tj.flip(hero('walk',t,ph,6)) if False else hero('walk',t,ph,2),x-62,gy-113)
    put(c,A.cat('walk',t,t*11).resize((70,70),Image.NEAREST),x+34,gy-48)
    put(c,X.fennec(ph*2,'run'),x-84,gy-52)
    camel=X.camel(ph*.8).resize((120,102),Image.NEAREST); put(c,camel,x+80,gy-96)
    put(c,X.owl(abs(math.sin(t*5)),True),int(70+t*52),int(54+math.sin(t)*8))
    return zoom(c,1.12,250,206)
# ---- 5. at home, the song comes on the wind
def sc_home(t):
    c=tj.hill_scene(t+24,168); overlay(c,'0c1634',.62)
    d=ImageDraw.Draw(c); r=random.Random(5)
    for i in range(46): x,y=r.uniform(0,480),r.uniform(0,95); b=.5+.5*math.sin(t*2+i); d.point((x,y),fill=(int(200+50*b),int(200+50*b),255,255))
    tj.old(c,300,236,A.bobo('stand',t),True); tj.man(c,238,240,tj.flip(A.hero(2,'idle',t)),True); tj.puss(c,196,244,A.cat('sit',t,front=True))
    for wx in (330,366): d.rectangle([wx,150,wx+8,160],fill=Cc('ffc860'))
    notes(c,t,470,160,12,16,a=170)
    for i in range(6):
        x=(r.uniform(0,480)+math.sin(t*.7+i)*12)%480; y=200+r.uniform(0,40)+math.sin(t*1.3+i*2)*5; b=max(0,math.sin(t*3+i*1.9))
        if b>.3: d.ellipse([x-1,y-1,x+1,y+1],fill=(255,240,140,255))
    return zoom(c,1.3+.08*ease(t/5),260,190)
# ---- 6. the end
def sc_end(t):
    c=tj.hill_scene(t+27,168); overlay(c,'060a1c',.82)
    d=ImageDraw.Draw(c); r=random.Random(8)
    for i in range(90): x,y=r.uniform(0,480),r.uniform(0,150); b=.4+.6*math.sin(t*1.5+i); d.point((x,y),fill=(int(190+60*b),int(190+60*b),255,255))
    notes(c,t,240,200,200,14,a=130)
    return zoom(c,1.1,240,130)
SH=[('ring',sc_ring,0.0,5.2),('sing',sc_sing,5.0,5.4),('water',sc_water,10.2,5.4),('road',sc_road,15.4,5.8),
    ('home',sc_home,21.0,5.4),('end',sc_end,26.2,3.8)]
TR=Trailer(SH,30.0,tint={'home':(.96,.98,1.06)},flashes=())
if __name__=='__main__': run(TR,'t5')
