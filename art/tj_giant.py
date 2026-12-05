# the colossal mason of the road: only parts of him show until the camera pulls back
import math,random,numpy as np
from functools import lru_cache
from PIL import Image,ImageDraw
import art, rig
from art import rgb
from bg import fbm
import alive as A, tj_bg as B
from tj_bg import C
W,H=1760,450
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*max(0,min(1,u))
def world():
    sk=art.sky([(0,'2c3c68'),(.3,'586c98'),(.55,'a89cb4'),(.74,'ecc0a8'),(1,'f4d0ac')],W,H)
    def tall(img,off):
        o=Image.new('RGBA',(W,H),(0,0,0,0)); o.alpha_composite(img,(0,off)); return o
    m1=tall(art.mountain(811,W,142,64,rgb('b4aaca'),rgb('7c78a8'),snow=rgb('f4eef4'),haze=rgb('d4c4d4')),90)
    m2=tall(art.mountain(812,W,138,50,rgb('a07c80'),rgb('64546c'),haze=rgb('ac98a8')),180)
    r=random.Random(813); mid=art.new(W,H); d=ImageDraw.Draw(mid)
    ys=382+art.ridge(r,W,0,9,.5)
    for x in range(W): d.line([(x,ys[x]),(x,H)],fill=C('2c4640'))
    for x in sorted((r.randrange(W) for _ in range(520)),key=lambda v:ys[v]): art.juniper(d,r,x,ys[x]+r.uniform(0,16),r.uniform(16,52))
    g,gy=B.land(W,[(0,420),(W,420)],'4c6438',['3a5030','6c8440','98984c','2c4028'],814,h=H,wob=1,blades=('3f6b36','6d8f3a','a3a845','2c4d33','c7a94a'),dens=1.2,flowers=70)
    d=ImageDraw.Draw(g)
    # the gap he will bridge
    d.polygon([(372,414),(444,414),(436,450),(382,450)],fill=C('1c1628'))
    for k in range(4): d.polygon([(374+k*3,418+k*8),(442-k*3,418+k*8),(440-k*3,426+k*8),(377+k*3,426+k*8)],fill=(60-k*11,50-k*10,78-k*13,255))
    for x in (360,368,446,456,1010,1060): art.rock(d,r,x,426,r.uniform(14,24),r.uniform(8,14))
    for x,h in ((36,170),(120,96),(980,180),(1130,120),(1262,214),(1420,150),(1560,196),(1700,130)):
        (art.juniper if x%3 else art.birch)(d,r,x,418+r.uniform(0,6),h)
    return sk,m1,m2,mid,g,gy
SK,M1,M2,MID,GROUND,GY=world()
SKIN,SK2,SK3,SKL='7c8a80','5c6a68','424e54','a4b098'
MOSS=['3c5c34','5c7c3c','86a048','b0bc5c']
def tex(im,seed,k=.34):
    a=np.array(im).astype(np.float32); h,w=a.shape[:2]
    n=(fbm(seed,h,w,5,5,3)-.5)*k+(fbm(seed+1,h,w,28,28,3)-.5)*k
    a[...,:3]*=(1+n)[...,None]; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def mossy(p,r,cx,cy,rx,ry,n,s=3.4):
    for _ in range(n):
        x=r.gauss(cx,rx); y=r.gauss(cy,ry); k=r.uniform(1,s)
        p.el(x,y,k,k*.7,r.choice(MOSS[:2])); p.el(x-k*.3,y-k*.35,k*.55,k*.4,r.choice(MOSS[2:]))
OX,OY=330,0
def head():
    p=rig.P(620,450); r=random.Random(821)
    # shoulder and back, vast and quiet behind the trees
    p.poly([(330,200),(430,170),(540,215),(610,330),(620,450),(250,450),(262,330)],SK3)
    p.poly([(350,215),(440,190),(520,235),(570,340),(560,450),(300,450),(296,320)],SK2)
    mossy(p,r,470,215,70,26,230,6)
    # skull: long, uneven, running out of the top of the world
    p.poly([(176,-4),(398,-4),(432,52),(438,122),(412,196),(372,252),(300,282),(236,262),(196,214),(168,146),(156,70)],SKIN)
    p.poly([(398,-4),(432,52),(438,122),(412,196),(372,252),(338,268),(372,196),(388,110),(372,40),(344,-4)],SK2)
    p.poly([(176,-4),(156,70),(168,146),(196,214),(196,150),(186,80),(210,-4)],SKL)
    # ear like a folded slab
    p.el(436,138,20,34,SK2); p.el(433,140,11,22,SK3); p.ln([(438,120),(428,140),(436,158)],4,SKIN)
    # eye sockets
    p.el(234,108,42,34,SK3); p.el(356,100,36,30,SK3)
    # nose: a long hanging crag
    p.poly([(284,82),(304,86),(318,150),(330,176),(310,196),(280,194),(262,178),(272,150)],SKIN)
    p.poly([(284,82),(272,150),(262,178),(280,194),(280,150),(292,90)],SKL); p.poly([(304,86),(318,150),(330,176),(310,196),(306,152)],SK2)
    p.el(278,185,7,4,SK3); p.el(314,184,6,4,SK3)
    # mouth hidden in a beard of roots and lichen
    p.poly([(214,206),(258,196),(300,208),(350,194),(390,202),(374,254),(352,330),(330,300),(318,372),(296,318),(276,352),(262,292),(240,330),(228,262),(206,248)],'56603e')
    for i in range(170):
        x=r.uniform(212,384); y=r.uniform(204,256); pts=[(x,y)]
        for _ in range(r.randint(3,7)): x+=r.uniform(-5,5); y+=r.uniform(8,17); pts.append((x,y))
        p.ln(pts,r.uniform(1,3),r.choice(['6c7444','8c8c50','4c5434','a89c64','5c4c38']))
    p.poly([(250,214),(296,206),(344,212),(322,224),(276,226)],'2c2c34'); p.ln([(246,216),(272,228),(324,226),(348,212)],4,SK2)
    # brows: whole thickets
    for cx,cy,sp in ((232,62,40),(358,56,34)):
        p.poly([(cx-sp-10,cy+16),(cx-sp*.4,cy-10),(cx+sp*.5,cy-8),(cx+sp+6,cy+12),(cx+sp*.4,cy+8),(cx-sp*.4,cy+9)],MOSS[0]); mossy(p,r,cx,cy,sp*.5,6,120,6)
    for _ in range(60): x=r.uniform(176,420); y=r.uniform(0,240); p.ln([(x,y),(x+r.uniform(-9,9),y+r.uniform(5,18))],.9,SK3)
    mossy(p,r,300,6,80,12,240,7); mossy(p,r,190,176,9,18,40); mossy(p,r,410,214,18,16,60)
    return tex(p.done(),822)
HEAD=head()
def boulder(p,cx,cy,rx,ry,seed):
    r=random.Random(seed)
    pts=[(cx+math.cos(a)*rx*r.uniform(.82,1.1),cy+math.sin(a)*ry*r.uniform(.82,1.1)) for a in np.linspace(0,6.283,11)[:-1]]
    p.poly(pts,'8c7c78'); p.poly([pts[5],pts[6],pts[7],pts[8],(cx,cy)],'bca89c'); p.poly([pts[1],pts[2],pts[3],(cx,cy)],'5c4c58')
    for _ in range(12): x=cx+r.uniform(-.7,.7)*rx; y=cy+r.uniform(-.7,.7)*ry; p.ln([(x,y),(x+r.uniform(-7,7),y+r.uniform(-3,4))],1,'5c4c58')
def hand():
    "forearm reaching down-left; the grip centre is at (70,150) of this sprite"
    p=rig.P(430,260); r=random.Random(831)
    p.taper((370,45),(280,96),74,70,SK2); p.el(368,48,40,38,SK2); p.taper((280,96),(146,110),70,46,SKIN)
    p.ln([(362,20),(280,66),(150,92)],8,SKL); p.el(280,98,37,34,SK2)
    p.el(124,114,44,34,SKIN); p.el(130,102,32,20,SKL)
    fingers=[((104,96),(54,92),(28,126),20),((112,114),(66,118),(46,156),21),((128,128),(92,140),(78,178),20),((152,136),(140,160),(106,184),22)]
    for i,(a,b,c,w) in enumerate(fingers):
        col=[SKIN,SKIN,SK2,SK2][i]
        p.taper(a,b,w+3,w,col); p.taper(b,c,w,w*.62,col); p.el(b[0],b[1],w*.56,w*.52,col); p.ln([(b[0]-5,b[1]-7),(b[0]+7,b[1]-4)],1.6,SK3)
        p.el(c[0],c[1],w*.26,w*.34,'c8bc9c')
    mossy(p,r,336,52,26,14,120,6); mossy(p,r,220,84,30,7,60,4); mossy(p,r,134,92,14,6,24,3)
    return tex(p.done(),832)
HAND=hand()
SHX,SHY=880,300
@lru_cache(maxsize=160)
def upper(ex,ey):
    x0=min(ex,SHX)-80; y0=min(ey,SHY)-80; w=abs(ex-SHX)+160; h=abs(ey-SHY)+160
    p=rig.P(int(w),int(h)); r=random.Random(833); a=(SHX-x0,SHY-y0); b=(ex-x0,ey-y0)
    p.taper(a,b,104,76,SK3); p.el(b[0],b[1],40,38,SK2); p.taper((a[0]-18,a[1]-10),(b[0]-8,b[1]-8),58,44,SK2)
    mossy(p,r,(a[0]+b[0])/2-8,(a[1]+b[1])/2-14,14,22,110,6)
    return tex(p.done(),834),x0,y0
def stone(w,h,seed):
    p=rig.P(int(w*2.4),int(h*2.6)); boulder(p,w*1.2,h*1.3,w,h,seed); return tex(p.done(),seed)
SLAB=stone(46,11,841); ROCKS=[stone(26,18,842),stone(21,15,843),stone(18,13,844)]
def hero_x(t):
    if t<2.3: return lerp(60,286,(t/2.3))
    if t<6.7: return 286+max(0,t-6.45)*0
    if t<7.15: return 286+(t-6.7)*120
    return 340+(t-7.15)*330 if t<9.7 else 1181.5+(t-9.7)*170
def zoom_state(t):
    "window width in world units, left edge"
    k=ease((t-2.0)/1.35)-ease((t-10.75)/1.0)
    w=480+320*k
    hx=hero_x(t)
    xin=max(0,min(W-480,hx-170)); xout=max(0,min(W-800,max(96,hx-230)))
    x=lerp(xin,xout,k)
    return w,x
def view(px,py,t):
    w,x=zoom_state(t); h=w*9/16; s=960/w; return ((px-x)*s,(py-(450-h))*s)
def hero_head(t): return view(hero_x(t),318,t)
def grip(t):
    "where the fingers are: picking up and stacking, then laying the slab over the gap"
    if t<5.0:
        c=(t/1.7)%1; up=ease(c/.45) if c<.45 else 1-ease((c-.55)/.35)
        x,y=lerp(500,530,up),lerp(390,302,up)
        if t>3.4: k=ease((t-3.4)/.5); x,y=lerp(x,520,k),lerp(y,306,k)
        return x,y
    k=ease((t-5.0)/.9); back=ease((t-6.35)/.8)
    x=lerp(520,428,k); y=lerp(306,401,k)
    return lerp(x,560,back),lerp(y,300,back)
def scene(t):
    wv,xv=zoom_state(t); hv=wv*9/16; y0=450-hv
    c=Image.new('RGBA',(W,H),(0,0,0,0))
    box=(max(0,int(xv)-2),int(y0)-2 if y0>2 else 0,min(W,int(xv+wv)+3),450)
    for layer,par in ((SK,0),(M1,.55),(M2,.35),(MID,0)):
        if par: c.alpha_composite(layer,(max(box[0],0),box[1]),(max(0,int(box[0]-xv*par*.25)),box[1],max(0,int(box[0]-xv*par*.25))+box[2]-box[0],box[3]))
        else: c.alpha_composite(layer,(box[0],box[1]),box)
    d=ImageDraw.Draw(c)
    br=round(math.sin(t*1.7)*2.5)
    c.alpha_composite(HEAD,(OX,OY+br+2),(0,0,620,450-br-2))
    # living eyes: big, round, small pupils
    d=ImageDraw.Draw(c)
    look=ease((t-3.3)/.5)-ease((t-8.6)/.6)
    tx,ty=hero_x(t),340
    blink=(3.05<t<3.2) or (4.55<t<4.7) or (6.0<t<6.12) or (1.1<t<1.22) or 9.4<t<9.55
    for ex,ey,r in ((OX+234,108,29),(OX+356,100,24)):
        ey+=br+2
        if blink:
            d.ellipse([ex-r,ey-r*.8,ex+r,ey+r*.8],fill=C(SK2)); d.line([ex-r,ey+2,ex+r,ey+4],fill=C(SK3),width=4)
        else:
            d.ellipse([ex-r-2,ey-r*.8-2,ex+r+2,ey+r*.8+2],fill=C('262c34')); d.ellipse([ex-r,ey-r*.8,ex+r,ey+r*.8],fill=C('f2ead4'))
            dx,dy=tx-ex,ty-ey; L=math.hypot(dx,dy)
            gx=lerp(-.2,dx/L,look)*r*.52; gy=lerp(.75,dy/L,look)*r*.42
            d.ellipse([ex+gx-r*.3,ey+gy-r*.3,ex+gx+r*.3,ey+gy+r*.3],fill=C('c8862c')); d.ellipse([ex+gx-r*.17,ey+gy-r*.17,ex+gx+r*.17,ey+gy+r*.17],fill=C('181018'))
            d.ellipse([ex+gx-r*.2,ey+gy-r*.22,ex+gx-r*.08,ey+gy-r*.1],fill=C('ffffff'))
            lid=.34*(1-look)
            d.pieslice([ex-r-2,ey-r*.8-2,ex+r+2,ey+r*.8+2],180+ (90-lid*180),360-(90-lid*180),fill=C(SK2)) if False else None
            d.chord([ex-r-2,ey-r*.8-2,ex+r+2,ey+r*.8+2],200+look*30,340-look*30,fill=C(SK2))
    c.alpha_composite(GROUND,(box[0],box[1]),box); d=ImageDraw.Draw(c)
    # the dry-stone wall he is building
    for i,(x,y) in enumerate(((486,404),(522,406),(503,386))):
        if i<2 or t>1.25: c.alpha_composite(ROCKS[i],(int(x-ROCKS[i].width/2),int(y-ROCKS[i].height/2)))
    gx,gy=grip(t)
    carrying=t<5.9
    if t>=5.9: c.alpha_composite(SLAB,(int(408-SLAB.width/2),int(414-SLAB.height/2)))
    elif t>=5.0: c.alpha_composite(SLAB,(int(gx-20-SLAB.width/2),int(gy+13-SLAB.height/2)))
    elif (t/1.7)%1>.04 and (t/1.7)%1<.9 and t<3.4 or t>3.4 and t<5.0:
        s=ROCKS[2]; c.alpha_composite(s,(int(gx-8-s.width/2),int(gy+8-s.height/2)))
    ua,ux,uy=upper(int((gx-70+368)//4*4),int((gy-150+48)//4*4))
    c.alpha_composite(ua,(int(ux),int(uy)))
    c.alpha_composite(HAND,(int(gx-70),int(gy-150+0)))
    d=ImageDraw.Draw(c)
    # grit falling from the huge hand, dust where stone lands
    r=random.Random(88)
    for i in range(34):
        u=(t*r.uniform(.7,1.3)+r.random())%1; x=gx+r.uniform(-30,60); y=gy+30+u*u*120
        if y<424: d.rectangle([x,y,x+1,y+2],fill=C(r.choice(['c8b89c','8c7c70','86a048'])))
    for t0,px in ((.12,505),(1.85,505),(5.9,408)):
        q=t-t0
        if 0<q<1:
            for i in range(30):
                rr=random.Random(i+int(t0*10)); x=px+rr.uniform(-44,44)*(1+q); y=420-rr.uniform(0,24)*q; k=3.4*(1-q)
                d.ellipse([x-k,y-k,x+k,y+k],fill=C(rr.choice(['d8c4a4','b4a084','e8dcc0'])))
    # travellers
    hx=hero_x(t); hy=424
    if t<2.3: im=A.hero(2,'walk',t,t*8.4)
    elif t<2.9: im=A.hero(2,'idle',t)
    elif t<6.15: im=A.hero(2,'idle',t,talk=3.5<t<4.6) if not (3.0<t<3.5) else A.pose(((.25,.25),(-.4,.2)),((-.7,.5),(1.2,.9)),lean=-.14,hip=2,t=t,talk=True)[0]
    elif t<6.7: im=A.hero(2,'wave',t,talk=True)
    elif t<7.15: im=A.hero(2,'walk',t,(t-6.7)*9)
    else: im=A.hero(2,'run',t,(t-7.15)*13)
    lift=6 if 372<hx<446 else 0
    if hx<W+40:
        d.ellipse([hx-15,hy-lift-3,hx+15,hy-lift+3],fill=C('1c2824'))
        c.alpha_composite(im,(int(hx-62),int(hy-113-lift)))
    cx=hx+58 if t<2.3 else (344-min(40,(t-2.3)*80) if t<3.0 else 252) if t<6.4 else min(1740,(252+(t-6.4)*190) if t<7.15 else 394+(t-7.15)*336)
    if 2.3<=t<3.0: cx=lerp(344,240,(t-2.3)/.7)
    elif 3.0<=t<6.4: cx=240
    elif 6.4<=t: cx=min(1740,240+(t-6.4)*205 if t<7.15 else 394+(t-7.15)*338)
    if t<2.3: ci=A.cat('walk',t,t*12)
    elif t<3.0: ci=A.cat('run',t,t*13).transpose(Image.FLIP_LEFT_RIGHT)
    elif t<6.4: ci=A.cat('sit',t,look=1.0)
    else: ci=A.cat('run',t,t*14)
    if t>=7.15: cx=hx+62+max(0,1-(t-7.15)/1.2)*(394-402)
    cl=6 if 372<cx<446 else 0
    c.alpha_composite(ci,(max(0,int(cx-36)),int(424-54-cl)))
    r=random.Random(90)
    for i in range(46):
        x=(r.uniform(0,W)-t*r.uniform(8,26))%W; y=(r.uniform(0,450)+t*r.uniform(6,18))%450
        d.line([x,y,x+2+math.sin(t*5+i),y+1],fill=C(r.choice(['ffd878','e89c48','c8d878'])),width=2)
    # camera
    big=c.crop((int(xv),int(y0),int(xv)+int(math.ceil(wv))+2,450))
    fx=xv-int(xv); fy=y0-int(y0)
    big=big.resize((big.width*2,big.height*2),Image.NEAREST)
    out=big.resize((960,540),Image.BOX,box=(fx*2,fy*2,min(big.width,(fx+wv)*2),min(big.height,(fy+hv)*2)))
    # footfall-deep tremor when a stone lands
    for t0 in (.12,1.85,5.9):
        if 0<t-t0<.35:
            out=Image.fromarray(np.roll(np.array(out),int(round(math.sin(t*90)*6*(1-(t-t0)/.35))),0))
    return out
