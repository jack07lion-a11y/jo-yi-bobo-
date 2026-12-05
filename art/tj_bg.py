# painted layers for «Ҷӯйи бобо», 480x270 art space; far mountains are the first-version ones
import math,random,numpy as np
from PIL import Image,ImageDraw
import art
from art import *
import render as R1     # the very first drawing: sky, clouds, mountains, forest
def C(h,a=255): return rgb(h)+(a,)
def land(w,pts,base,tones,seed,h=270,wob=2,blades=(),dens=1.0,flowers=0):
    r=random.Random(seed); ys=np.interp(np.arange(w),[p[0] for p in pts],[p[1] for p in pts])+art.ridge(r,w,0,wob,.5)
    yy=np.arange(h)[:,None]; m=yy>=ys[None,:]; a=np.zeros((h,w,4),np.uint8)
    n=np.random.default_rng(seed).integers(-6,7,(h,w))
    a[...,:3]=np.clip(np.array(rgb(base))+n[...,None]-np.clip((yy-ys[None,:])/9,0,5)[...,None]*3,0,255); a[...,3]=m*255
    im=Image.fromarray(a); d=ImageDraw.Draw(im)
    for _ in range(int(w*2.2*dens)):
        x=r.randrange(w); y=ys[x]+r.uniform(1,60)
        if y<h: d.line([x,y,x+r.randint(1,5),y],fill=C(r.choice(tones)))
    if blades:
        for _ in range(int(w*1.6*dens)):
            x=r.randrange(w); y=ys[x]+r.random()**1.6*50
            if y<h+8: art.grass(d,r,x,y,r.uniform(2,7),list(blades))
    for _ in range(flowers):
        x=r.randrange(w); art.flower(d,r,x,ys[x]+r.uniform(4,40),r.randint(1,2))
    return im,ys
def rocks(im,ys,seed,n,wl=(8,26),hl=(5,16),dy=(4,30)):
    d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(n):
        x=r.randrange(im.width); art.rock(d,r,x,ys[x]+r.uniform(*dy),r.uniform(*wl),r.uniform(*hl))
def poplar(d,r,x,y,h,cols):
    d.line([x,y,x,y-h*.35],fill=C('6a5040'),width=2)
    for i in range(int(h*3.2)):
        u=r.random(); wd=math.sin(min(1,u*.9+.08)*math.pi)**.7*h*.13
        px=x+r.uniform(-wd,wd); py=y-h*.12-u*h*.9; c=cols[min(len(cols)-1,max(0,int((.5-(px-x)/(wd+1)*.4+r.uniform(-.25,.25))*len(cols))))]
        d.line([px,py,px+r.choice((-1,0,1)),py-r.randint(1,3)],fill=C(c))
GREEN=['2a4a30','3c6a38','5a8c40','86ae4c','b4cc60']
DRY=['4a3a24','6e5430','94723a','b89448','d4b45c']
def house(d,r,x,y,w,h,wall,roof,door='5a3a28',lit=False):
    d.rectangle([x,y-h,x+w,y],fill=C(wall))
    d.rectangle([x+w*.72,y-h,x+w,y],fill=C('000000',255) if False else tuple(int(v*.78) for v in rgb(wall))+(255,))
    for _ in range(int(w*h/14)):
        px=r.uniform(x+1,x+w-2); py=r.uniform(y-h+1,y-2); d.line([px,py,px+r.randint(1,3),py],fill=tuple(int(v*r.choice((.86,1.1))) if v<230 else v for v in rgb(wall))+(255,))
    d.rectangle([x-3,y-h-4,x+w+3,y-h],fill=C(roof)); d.line([x-3,y-h-4,x+w+3,y-h-4],fill=C('d8b478'))
    for px in range(int(x),int(x+w),5): d.rectangle([px,y-h,px+1,y-h+2],fill=C('6a4a30'))
    dx=x+r.uniform(.12,.5)*w; d.rectangle([dx,y-h*.62,dx+max(6,w*.18),y],fill=C(door)); d.line([dx+2,y-h*.62,dx+2,y],fill=C('3a2418'))
    wx=dx+w*.32 if dx+w*.32+8<x+w else x+3
    d.rectangle([wx,y-h*.72,wx+7,y-h*.72+8],fill=C('ffd478' if lit else '3c5870')); d.line([wx+3,y-h*.72,wx+3,y-h*.72+8],fill=C('c89c60')); d.line([wx,y-h*.72+4,wx+7,y-h*.72+4],fill=C('c89c60'))

# ---------- hill with the grandfather's house ----------
def hill_house():
    im,ys=land(640,[(0,216),(150,208),(330,196),(470,200),(560,222),(640,246)],'5c7a38',['486a30','7c9a44','a8b050','38542c','c8b858'],501,blades=('3f6b36','6d8f3a','a3a845','2c4d33','c7a94a'),flowers=90)
    d=ImageDraw.Draw(im); r=random.Random(502)
    base=203
    for x,h_ in ((292,92),(310,66),(556,80)): art.birch(d,r,x,base+4,h_)
    art.juniper(d,r,534,base+8,96); art.juniper(d,r,574,base+22,60)
    # stone footing, clay walls, timber porch
    for _ in range(46): art.rock(d,r,r.uniform(352,500),base+r.uniform(0,6),r.uniform(9,20),r.uniform(5,9))
    d.rectangle([358,138,490,base-2],fill=C('c8a074'))
    d.rectangle([456,138,490,base-2],fill=C('a8805c'))
    for _ in range(330):
        x=r.uniform(359,488); y=r.uniform(139,base-4); d.line([x,y,x+r.randint(1,4),y],fill=C(r.choice(['b89068','d8b488','a07c58','e4c498'])))
    for x in range(360,490,9): d.rectangle([x,136,x+3,142],fill=C('7a5234')); d.point((x+1,138),fill=C('c8945c'))
    d.polygon([(344,137),(366,112),(486,112),(506,137)],fill=C('8a5a38'))
    for k in range(5):
        y=115+k*5
        for x in range(int(366-k*5),int(486+k*5),6): d.line([x,y,x+4,y+1],fill=C(r.choice(['a8764a','6c442c','c0905c','7c5034'])),width=2)
    d.line([(344,137),(366,112),(486,112),(506,137)],fill=C('e0ac70'))
    d.rectangle([452,90,468,114],fill=C('8c7c74')); d.rectangle([449,87,471,92],fill=C('a89890'))
    d.rectangle([392,156,416,base-2],fill=C('4a2e22')); d.rectangle([395,159,413,base-2],fill=C('7a4c30'))
    for x in (399,404,409): d.line([x,160,x,base-3],fill=C('5a3824'))
    d.ellipse([408,178,411,181],fill=C('f0c860'))
    for wx in (368,430,466):
        d.rectangle([wx,155,wx+17,174],fill=C('6a4430')); d.rectangle([wx+2,157,wx+15,172],fill=C('ffd884'))
        d.line([wx+8,157,wx+8,172],fill=C('8a5c38')); d.line([wx+2,164,wx+15,164],fill=C('8a5c38'))
        d.rectangle([wx-1,175,wx+18,178],fill=C('8a5c38'))
        for i in range(8): art.flower(d,r,wx+r.uniform(1,16),176,1)
    for x in (352,386,422,496):
        d.rectangle([x,142,x+3,base+1],fill=C('8c5e3a')); d.line([x,142,x,base],fill=C('c89460'))
    d.rectangle([346,141,502,145],fill=C('6c442c'))
    # strings of dried apricots and onions
    for x0 in (424,458):
        for i in range(8): d.ellipse([x0+i*3.4,147+math.sin(i/7*3.14)*4,x0+i*3.4+2,150+math.sin(i/7*3.14)*4],fill=C(['f09a34','d8702c','e8b848'][i%3]))
    # clay oven, wood pile, water jugs
    d.pieslice([514,180,548,222],180,360,fill=C('c8905c')); d.rectangle([514,201,548,205],fill=C('a8744c')); d.ellipse([524,181,538,188],fill=C('3a241c'))
    for i,(x,y) in enumerate(((330,200),(340,200),(350,201),(335,193),(345,193),(340,186))):
        d.ellipse([x-5,y-4,x+5,y+4],fill=C('8c5e38')); d.ellipse([x-3,y-2,x+3,y+2],fill=C('d8ae70')); d.point((x,y),fill=C('8c5e38'))
    for x,s in ((502,1.0),(510,.7)):
        d.ellipse([x-5*s,196,x+5*s,196+11*s],fill=C('b06c3c')); d.rectangle([x-2*s,190,x+2*s,197],fill=C('b06c3c')); d.line([x-3*s,190,x+3*s,190],fill=C('e0a868'))
    # fence and path down
    for x in range(40,290,19):
        y=ys[x]+2; d.rectangle([x,y-16,x+2,y+3],fill=C('7c5434')); d.point((x,y-16),fill=C('d8ae70'))
        if x<270:
            for dy in (4,10): d.line([x,y-16+dy,x+19,ys[x+19]-14+dy],fill=C('8c6440'))
    for i in range(520):
        u=r.random(); x=404-u*230+math.sin(u*6)*26+r.uniform(-7-u*9,7+u*9); y=ys[int(min(639,max(0,x)))]+2+u*52+r.uniform(-2,2)
        d.line([x,y,x+r.randint(1,3),y],fill=C(r.choice(['b89868','a08050','ceb480','8c6c44'])))
    return im
HILL=hill_house()
FRONT=R1.front(611,900,['2f4a22','4d6a28','6d8230','23381f'],300)
SKY=R1.S1sky; M1=R1.M1; M2=R1.M2; F1=R1.F1; CLOUDS=R1.C1

# ---------- valley village with a river ----------
def village(pal,wall_dim=1.0):
    dry=pal=='dry'
    base,tones,blades=('8c7442',['a88c50','6c5832','c4a866','7c6438'],('8c7434','a89048','c4ac5c','6c5428')) if dry else ('6a8a38',['527430','8caa46','b8c254','40602c'],('3f6b36','6d8f3a','a3a845','2c4d33'))
    back,ys=land(640,[(0,150),(200,160),(420,152),(640,164)],base,tones,521,blades=blades,dens=.9,flowers=0 if dry else 60)
    d=ImageDraw.Draw(back); r=random.Random(522); lv=DRY if dry else GREEN
    for x in range(6,640,23): poplar(d,r,x+r.uniform(-8,8),156+r.uniform(-4,5),r.uniform(30,64),lv)
    specs=[(34,176,52,30),(104,168,40,26),(168,180,60,34),(256,170,44,28),(322,178,56,32),(404,168,38,24),(462,182,62,36),(548,172,48,28)]
    walls=['d4ac7c','c49470','ddc09a','b88c68','d0b488','c8a078','e0b894','bc9c7c']; roofs=['8a5434','7c6048','94483a','6c5a50','8c6a3c','a0603c','746454','88503c']
    for i,(x,y,w,h) in enumerate(specs): house(d,r,x,y,w,h,walls[i],roofs[i],door=['5a3a28','3c5a54','6a3830','4a4260'][i%4])
    for x in (78,232,388,530,616):
        d.line([x,190,x,176],fill=C('6a4a34'),width=3); art.leaves(d,r,x,168,14,11,[rgb(c) for c in lv[1:]],110,2)
        if not dry:
            for _ in range(9): d.ellipse([x+r.uniform(-12,12),168+r.uniform(-8,8),x+r.uniform(-12,12)+2,168+r.uniform(-8,8)+2],fill=C('ffa43c')) if False else d.point((x+r.uniform(-12,12),168+r.uniform(-8,8)),fill=C('ffb43c'))
    near,ny=land(640,[(0,236),(180,232),(400,240),(640,234)],base,tones,531,blades=blades,dens=1.1,flowers=0 if dry else 50)
    rocks(near,ny,532,26,dy=(1,12))
    return back,near
VG=village('green'); VD=village('dry')
def riverbed():
    w=640; im=new(w); d=ImageDraw.Draw(im); r=random.Random(541)
    d.rectangle([0,196,w,252],fill=C('a8906a'))
    for _ in range(2200):
        x=r.uniform(0,w); y=r.uniform(197,251); d.line([x,y,x+r.randint(1,4),y],fill=C(r.choice(['c4ac84','8c7454','b8a078','786248'])))
    for _ in range(70):
        x=r.uniform(0,w); y=r.uniform(204,246); pts=[(x,y)]
        for _ in range(r.randint(2,5)): x+=r.uniform(-9,9); y+=r.uniform(-4,5); pts.append((x,y))
        d.line(pts,fill=C('5c4834'))
    for _ in range(60): art.rock(d,r,r.uniform(0,w),r.uniform(200,252),r.uniform(5,18),r.uniform(3,9))
    d.line([0,196,w,196],fill=C('d8c498'))
    return im
BED=riverbed()
def water(c,t,level,ox=0):
    "level 1 = full river, 0 = dry; the water narrows toward the middle of the bed"
    if level<=.01: return
    top=198+(1-level)*27; bot=250-(1-level)*22
    g=Image.new('RGBA',(480,270),(0,0,0,0)); d=ImageDraw.Draw(g)
    for x in range(0,480,2):
        wx=x+ox; a=top+math.sin(wx/37)*3*(1.4-level)+math.sin(wx/13+t)*0.6; b=bot+math.sin(wx/29+2)*4*(1.4-level)
        if level<.25 and math.sin(wx/41)+math.sin(wx/17) < (.25-level)*7-1: continue
        if b>a+1:
            d.rectangle([x,a,x+1,b],fill=C('2f8ea8',235)); d.rectangle([x,a+(b-a)*.55,x+1,b],fill=C('22708e',235)); d.point((x,a),fill=C('c8f0ec')); d.point((x+1,b),fill=C('d8e4d0'))
    r=random.Random(5)
    for i in range(int(90*level)):
        x=(r.uniform(0,520)+t*r.uniform(28,52))%520-20; y=r.uniform(top+3,max(top+4,bot-2)); L=r.uniform(3,11)
        d.line([x,y,x+L,y],fill=C(r.choice(['b4ecec','e8fcf4','6cc4d0']),int(235*min(1,level*1.6))))
    c.alpha_composite(g)

# ---------- journey sets ----------
def j_forest():
    im,ys=land(900,[(0,222),(300,226),(600,218),(900,224)],'3e5c34',['2c4a2c','5c7a3c','8c9440','24402c'],551,blades=('2c4d33','4c7a3a','8a9a40','c7a94a'),flowers=40)
    back=R1.forest(552,900,190,8,170,34,92,'34503c',art.juniper,rocks=10)
    d=ImageDraw.Draw(im); r=random.Random(553)
    for x in (70,330,610,850): art.birch(d,r,x,226,r.uniform(120,170))
    rocks(im,ys,554,26,dy=(3,34))
    for i in range(500):
        x=r.uniform(0,899); y=ys[int(x)]+6+math.sin(x/60)*3+r.uniform(-4,5); d.line([x,y,x+3,y],fill=C(r.choice(['a88c60','8c7048','c0a878'])))
    return back,im
def cliffblock(d,r,x0,x1,top,tone=('7c6a5c','9a8672','5c4c48','b8a48c')):
    d.rectangle([x0,top,x1,270],fill=C(tone[2]))
    y=top+3; row=0
    while y<270:
        h=r.uniform(11,22); x=x0-r.uniform(0,20)
        while x<x1:
            w=r.uniform(18,46); j=lambda: r.uniform(-2.5,2.5)
            pts=[(x+3+j(),y+j()),(x+w*.55,y-1+j()),(x+w-3+j(),y+1+j()),(x+w-1,y+h*.6+j()),(x+w-4,y+h-2+j()),(x+4,y+h-1+j()),(x+1,y+h*.45+j())]
            pts=[(max(x0,min(x1,px)),py) for px,py in pts]
            d.polygon(pts,fill=C(r.choice((tone[0],tone[0],tone[1]))))
            d.line(pts[6:]+pts[:3],fill=C(tone[3]))
            if r.random()<.3:
                cx=max(x0,min(x1-5,x+r.uniform(6,w-8))); d.line([cx,y+3,cx+r.uniform(-3,3),y+h*.5,cx+r.uniform(0,5),y+h-3],fill=C(tone[2]))
            x+=w
        y+=h; row+=1
    d.rectangle([x0,top,x1,top+5],fill=C('5c7a38'))
    for _ in range(int((x1-x0)*1.3)): art.grass(d,r,r.uniform(x0,x1),top+r.uniform(0,6),r.uniform(2,8),['3f6b36','6d8f3a','a3a845','c7a94a'])
def j_gap():
    im=new(); d=ImageDraw.Draw(im); r=random.Random(561)
    cliffblock(d,r,0,196,206); cliffblock(d,r,292,480,198)
    for x,h_ in ((30,86),(66,52),(442,96)): art.juniper(d,r,x,208,h_)
    return im
def j_ledge():
    im=new(); d=ImageDraw.Draw(im); r=random.Random(571)
    cliffblock(d,r,0,262,230,('8c6c58','a8846a','6a4c44','c8a484')); cliffblock(d,r,262,480,132,('8c6c58','a8846a','6a4c44','c8a484'))
    art.birch(d,r,430,136,92); art.juniper(d,r,34,232,80)
    for y in (152,172,193,212): d.rectangle([256,y,268,y+4],fill=C('c8a484')); d.line([256,y+4,268,y+4],fill=C('4c342c'))
    # hanging vines
    for x in (282,318,372,446):
        px=x
        for y in range(136,r.randint(180,236),3): px+=r.uniform(-1.4,1.4); d.rectangle([px,y,px+1,y+2],fill=C('4c7a34')); d.point((px+r.choice((-2,2)),y),fill=C('86ae4c'))
    return im
SL=lambda x: 118+max(0,min(1,(x-60)/330))*128
def j_slope():
    im,ys=land(480,[(0,114),(60,118),(390,246),(430,252),(480,250)],'8a7458',['6c5a44','a89070','c4ac88','5c4c3c'],581,wob=1,dens=1.2)
    d=ImageDraw.Draw(im); r=random.Random(582)
    for _ in range(260): x=r.randrange(480); y=ys[x]+r.uniform(0,40); d.ellipse([x,y,x+r.uniform(1,4),y+r.uniform(1,3)],fill=C(r.choice(['b8a488','5c4c40','d8c8a8'])))
    art.juniper(d,r,24,120,74); art.birch(d,r,455,252,120)
    for x in (90,200,300): art.rock(d,r,x,ys[x]+46,r.uniform(30,52),r.uniform(16,26))
    return im
def j_river():
    back,ys=land(900,[(0,170),(300,164),(600,174),(900,166)],'4c6a38',['38542c','70883c','a0a448'],591,blades=('3f6b36','6d8f3a','a3a845'))
    d=ImageDraw.Draw(back); r=random.Random(592)
    for i in range(70):
        x=r.uniform(0,900); art.juniper(d,r,x,176+r.uniform(-6,6),r.uniform(16,46))
    rocks(back,ys,593,40,dy=(8,22))
    a=np.array(back); a[196:,:,3]=0; back=Image.fromarray(a)
    fr=R1.front(594,900,['2f4a22','4d6a28','8a9a3c','23381f'],150)
    return back,fr
def j_ravine():
    im=new(); d=ImageDraw.Draw(im); r=random.Random(601)
    cliffblock(d,r,0,214,212,('6c6470','8a8090','4c4658','a89cac')); cliffblock(d,r,306,480,212,('6c6470','8a8090','4c4658','a89cac'))
    art.birch(d,r,452,216,110); art.juniper(d,r,22,214,70)
    return im
JF=j_forest(); JG=j_gap(); JL=j_ledge(); JS=j_slope(); JR=j_river(); JV=j_ravine()
