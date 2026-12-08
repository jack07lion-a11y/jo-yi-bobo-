# Trailer 4 — opening of episode 2: the ways the new world plays (listening, sand-surf, cloak glide, lantern shadows, humming). 30 s, no UI.
import os,sys,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from t3 import *
from t3 import hero as H
def glow(c,x,y,r,col,a):
    for k,(rr,aa) in enumerate(((r,a*.25),(r*.66,a*.4),(r*.38,a*.7))):
        g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([x-rr,y-rr*.85,x+rr,y+rr*.85],fill=col+(int(aa),)); c.alpha_composite(g)
# ---- 1. night camp
def sc_camp(t):
    cam=300
    c=W.scene(cam,'night',t,moon=True); gy=244
    fx,fy=250,gy-4
    f=1+.1*math.sin(t*13); glow(c,fx,fy-8,120*f,(255,150,60),70)
    d=ImageDraw.Draw(c)
    for i in range(3): d.line([fx-12+i*10,fy+3,fx+12-i*10,fy-4],fill=Cc('5a3a28'),width=3)
    for k in range(3):
        o=math.sin(t*12+k*2)*2; d.polygon([(fx-7+k*5,fy-2),(fx-3+k*5+o,fy-20+k*3),(fx+3+k*5,fy-2)],fill=Cc(['ff7a28','ffb040','fff0a0'][k]))
    r=random.Random(5)
    for i in range(9):
        u=(t*.8+i/9)%1; d.point((fx+math.sin(i*3+t*2)*8*u,fy-14-u*60),fill=(255,200,100,int(255*(1-u))))
    shadow(c,110,gy,50,90); put(c,X.camel(0,'stand',blink=True).resize((130,110),Image.NEAREST),48,gy-100)
    shadow(c,330,gy,12,80); put(c,tj.flip(X.fennec(0,'sit')),296,gy-50)
    put(c,A.cat('sit',t).resize((70,70),Image.NEAREST),212,gy-70)
    shadow(c,300,gy+2,16,90); put(c,tj.flip(A.hero(2,'idle',t,outfit=HERO)),300-62,gy-111)
    # letter in his hand glows from the fire
    glow(c,282,gy-48,12,(255,210,130),90)
    o=Image.new('RGBA',c.size,(40,24,80,40)); c.alpha_composite(o)
    return zoom(c,1.25+.1*ease(t/4),262,196)
# ---- 2. listening: the world draws sound
def sc_listen(t):
    cam=420+t*4
    base=W.scene(cam,'dawn',t,moon=False)
    # desaturate and darken: the listening state
    k=ease(t/1.2)
    gray=base.convert('L').convert('RGBA'); gray=Image.eval(gray,lambda v:int(v*.5))
    c=Image.blend(base,Image.blend(gray,Image.new('RGBA',base.size,(10,20,60,255)),.55),k*.88)
    d=ImageDraw.Draw(c); gy=246
    # sources: a buried bell, a hidden spring, an owl
    srcs=[(330,gy+6,(255,220,130)),(110,gy+10,(120,220,255)),(420,120,(220,200,255))]
    for si,(sx,sy,col) in enumerate(srcs):
        for j in range(4):
            u=((t*.6+j/4+si*.2)%1); rr=4+u*70; a=int(220*(1-u)*k)
            g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([sx-rr,sy-rr*.35,sx+rr,sy+rr*.35],outline=col+(a,),width=2); c.alpha_composite(g)
        d=ImageDraw.Draw(c); d.ellipse([sx-3,sy-3,sx+3,sy+3],fill=col+(255,))
    shadow(c,220,gy,14,60); put(c,H('idle',t,0,2),220-62,gy-111)
    put(c,A.cat('sit',t,look=.8).resize((56,56),Image.NEAREST),176,gy-52)
    put(c,X.owl(0,False),404,96)
    return zoom(c,1.3+.08*ease(t/4.5),250,196)
# ---- 3. sand-surf and glide
def sc_surf(t):
    cam=t*120
    c=W.scene(cam,'gold',t,sunpos=(110,120),moon=False)
    d=ImageDraw.Draw(c)
    u=t/4.6; ang=-.45+.5*math.sin(t*1.4)       # riding down a dune face, a little weave
    x=120+u*180; y=226+ math.sin(t*1.4)*5
    # spray of sand
    r=random.Random(int(t*30))
    for i in range(46):
        px=x-10-r.random()*70; py=y+4+r.uniform(-14,6); d.ellipse([px,py,px+r.uniform(1,3),py+r.uniform(1,2.6)],fill=(255,226,168,r.randint(110,230)))
    # cloak first (it streams behind him), then Yovar, then the plank under his feet
    sx_,sy_=x-8,y-60
    if t>2.7:
        k=ease((t-2.7)/.6); fl=math.sin(t*9)
        cape=[(sx_,sy_),(sx_-30*k,sy_-8+fl*3*k),(sx_-72*k,sy_-4+fl*6*k),(sx_-100*k,sy_+6+fl*3*k),(sx_-86*k,sy_+30),(sx_-40*k,sy_+26),(sx_+2,sy_+20)]
        d.polygon(cape,fill=Cc('2c4a8c')); d.polygon([(sx_,sy_),(sx_-30*k,sy_-8+fl*3*k),(sx_-72*k,sy_-4+fl*6*k),(sx_-40*k,sy_+6),(sx_,sy_+8)],fill=Cc('d8553c'))
    lift=ease((t-2.7)/1.6)*22 if t>2.7 else 0
    pl=Image.new('RGBA',(84,14),(0,0,0,0)); pd=ImageDraw.Draw(pl); pd.polygon([(0,9),(12,3),(76,5),(84,1),(82,10),(6,13)],fill=Cc('8a5a30')); pd.line([8,5,78,5],fill=Cc('d09a60'))
    put(c,pl.rotate(-6,expand=True,resample=Image.NEAREST),x-44,y-2-lift)
    shadow(c,x,y+6,24,50)
    put(c,A.hero(6,'walk',t,t*3.2,outfit=HERO),x-62,y-113-lift)
    put(c,tj.flip(A.cat('sit',t).resize((44,44),Image.NEAREST)),x-84,y-34)
    return zoom(c,1.15,x+50,200)
# ---- 4. lantern and shadows
@lru_cache(maxsize=1)
def ruin_bg():
    c=Image.new('RGBA',(480,270),Cc('0c0a16')); d=ImageDraw.Draw(c); r=random.Random(12)
    for y in range(0,270,3): d.line([0,y,480,y],fill=(int(18+8*math.sin(y*.05)),14,int(30+8*math.sin(y*.04)),255))
    for i in range(80): x,y=r.randrange(480),r.randrange(260); d.rectangle([x,y,x+r.randint(8,26),y+2],fill=Cc(r.choice(['20182c','2a2038'])))
    d.rectangle([0,236,480,270],fill=Cc('2a2038')); d.line([0,236,480,236],fill=Cc('4a3c60'),width=2)
    return c
def sc_lantern(t):
    c=ruin_bg().copy(); gy=238
    lx=150+ease(t/4.4)*160; ly=170-math.sin(t*2)*4
    # statues between the lantern and the wall cast long shadows
    stat=[(250,gy,.9),(310,gy,1.1),(370,gy,.8)]
    d=ImageDraw.Draw(c)
    glow(c,lx,ly,190,(255,176,72),120)
    d=ImageDraw.Draw(c)
    for sx,sy,sc in stat:
        d.rectangle([sx-6*sc,sy-60*sc,sx+6*sc,sy],fill=Cc('4a3e60')); d.ellipse([sx-8*sc,sy-78*sc,sx+8*sc,sy-58*sc],fill=Cc('5a4e74')); d.polygon([(sx-14*sc,sy-50*sc),(sx-6*sc,sy-56*sc),(sx-6*sc,sy-40*sc)],fill=Cc('4a3e60'))
        # shadow on the wall, length depends on the lantern
        dx=(sx-lx)*(1.4+.4*math.sin(t)); 
        sh=Image.new('RGBA',c.size,(0,0,0,0)); sd=ImageDraw.Draw(sh)
        sd.polygon([(sx+dx*.2-8,gy),(sx+dx*.2+8,gy),(sx+dx*.9+16,40),(sx+dx*.9-16,40)],fill=(4,2,10,170)); c.alpha_composite(sh)
    # where shadows meet, a glowing doorway forms
    meet=ease((t-3.2)/1.2)
    if meet>.25:
        dd=ImageDraw.Draw(c); dd.rectangle([440-18*meet,130-30*meet,440+18*meet,gy],fill=(255,226,150,int(220*meet)))
        dd.pieslice([440-18*meet,112-18*meet,440+18*meet,148+0],180,360,fill=(255,226,150,int(220*meet)))
    dd=ImageDraw.Draw(c)
    # lantern, held by Yovar from behind-left
    put(c,H('walk',t,t*4,2),lx-62-34,gy-113)
    shadow(c,lx-34,gy,14,90)
    dd.line([lx,ly-14,lx,ly-6],fill=Cc('3a2a20'),width=2); dd.rectangle([lx-6,ly-6,lx+6,ly+8],fill=Cc('ffb448')); dd.rectangle([lx-3,ly-3,lx+3,ly+5],fill=Cc('fff4b0'))
    # the cat's eyes glow green in the dark
    put(c,A.cat('sit',t).resize((50,50),Image.NEAREST),lx-92,gy-46)
    for ex in (lx-82,lx-70): dd.ellipse([ex-1.5,gy-34,ex+1.5,gy-31],fill=(150,255,120,255))
    return zoom(c,1.2,lx+20,190)
# ---- 5. the humming: a frozen citizen answers
def sc_hum(t):
    c=gate_bg().copy(); gy=250
    k=ease((t-2.2)/1.8)                                 # colour returns
    fol=X.stone_folk(1,True,t).resize((100,160),Image.NEAREST)
    gr=fol.convert('LA').convert('RGBA'); gr=Image.composite(Image.blend(gr,Image.new('RGBA',gr.size,(60,60,130,255)),.35),gr,fol.split()[3])
    col=Image.blend(gr,fol,k)
    shadow(c,340,gy,20,100); put(c,col,340-50,gy-158)
    for dx,kk in ((-90,0),(-180,2)): 
        f2=X.stone_folk(kk,True,t+dx).resize((75,120),Image.NEAREST); shadow(c,340+dx,gy-6,14,80); put(c,f2,340+dx-37,gy-6-118)
    # Yovar hums: glowing notes drift to the citizen along a ribbon
    d=ImageDraw.Draw(c)
    hx,hy=100,gy-100
    shadow(c,70,gy,14,100); put(c,hero('idle',t,0,2),70-62,gy-111)
    put(c,A.cat('sit',t).resize((50,50),Image.NEAREST),20,gy-48)
    for i in range(11):
        u=((t*.35+i/11)%1); x=hx+u*(300-hx)+12; y=hy-40*math.sin(u*math.pi)+math.sin(t*3+i)*3
        a=int(255*min(1,u*5,(1-u)*3)); s=3+2*math.sin(i)
        g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([x-s*3,y-s*3,x+s*3,y+s*3],fill=(255,226,140,int(a*.28))); c.alpha_composite(g)
        d=ImageDraw.Draw(c); d.ellipse([x-s,y-s,x+s,y+s],fill=(255,244,190,a)); d.line([x+s,y,x+s,y-9],fill=(255,244,190,a),width=2)
    if k>0.6:    # the citizen's mouth moves: a note of his own
        u=((t*.9)%1); g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse([336-u*26,gy-118-u*20,336+u*26,gy-118+u*20],outline=(255,226,140,int(200*(1-u))),width=2); c.alpha_composite(g)
    return zoom(c,1.18+.1*ease(t/5.2),260,196)
# ---- 6. the city at sunrise, title
def sc_city(t):
    cam=560+t*10
    c=W.scene(cam,'gold',t,sunpos=(240,140),moon=False)
    d=ImageDraw.Draw(c)
    # the bell tower, far and huge
    bx=250; d.polygon([(bx-16,196),(bx-7,60),(bx+7,60),(bx+16,196)],fill=Cc('b87a5c')); d.polygon([(bx+3,60),(bx+7,60),(bx+16,196),(bx+6,196)],fill=Cc('8c5a44'))
    d.rectangle([bx-12,54,bx+12,62],fill=Cc('d09a74')); d.polygon([(bx-10,54),(bx,34),(bx+10,54)],fill=Cc('d09a74')); d.rectangle([bx-7,64,bx+7,82],fill=Cc('4a2c34')); d.polygon([(bx-5,66),(bx+5,66),(bx+7,80),(bx-7,80)],fill=Cc('e8b848'))
    gy=252
    shadow(c,150,gy,14,90); put(c,tj.flip(A.hero(0,'idle',t,outfit=HERO)).resize((130,120)),150-62,gy-111)
    put(c,A.cat('sit',t,front=False).resize((52,52),Image.NEAREST),108,gy-50)
    put(c,X.fennec(0,'sit'),64,gy-52)
    o=Image.new('RGBA',c.size,(255,214,150,int(40*ease(t/3)))); c.alpha_composite(o)
    return zoom(c,1.0+.06*ease(t/5.4),240,170)
SH=[('camp',sc_camp,0.0,4.8),('listen',sc_listen,4.6,4.6),('surf',sc_surf,9.0,4.8),('lantern',sc_lantern,13.6,4.6),
    ('hum',sc_hum,18.0,5.6),('city',sc_city,23.4,6.6)]
TR=Trailer(SH,30.0,tint={'camp':(1.05,.97,.93)},flashes=())
if __name__=='__main__': run(TR,'t4')
