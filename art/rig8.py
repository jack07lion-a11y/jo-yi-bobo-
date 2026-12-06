# hand-drawn flat pixel sprites (same style as rig.py) in 8 directions: f, fq, s, bq, b + mirrored
import math, random, numpy as np
from PIL import Image
import rig
from rig import P, end, OUT
_side_hero=rig.hero
def mirror(im,cx,w):
    out=Image.new('RGBA',im.size,(0,0,0,0)); f=im.transpose(Image.FLIP_LEFT_RIGHT); dx=int(2*cx-(w-1))
    out.alpha_composite(f,(max(dx,0),0),(max(-dx,0),0)); return out
TH={'f':0.0,'fq':math.pi/4,'bq':3*math.pi/4,'b':math.pi}
DIRS=[('f',False),('fq',False),('s',False),('bq',False),('b',False),('bq',True),('s',True),('fq',True)]
def pose(ph,amp=.52,run=0.0):
    legs=[];arms=[]
    for off in (0,math.pi):
        q=ph+off; legs.append((amp*math.sin(q)+run*.12, .12+max(0,math.cos(q))*(.85+run*.9)))
        # arms swing against the legs; the elbow folds as the hand comes forward (more so when running)
        sw=-math.sin(q); arms.append((amp*1.55*sw*(1+run*.35), .28+run*1.15+max(0,sw)*(.55+run*.5)))
    low=max(math.cos(t)*17+math.cos(t-n)*16 for t,n in legs); air=run*max(0,abs(math.sin(ph))-.55)*9
    bob=(1-abs(math.cos(ph)))*(1.4+run*1.2)   # the body rises over the planted leg
    return tuple(legs),tuple(arms),33-low-air-bob,.08+run*.24
def view_hero(view,legs,arms,hip,lean,outfit='au',blink=False,mouth=0,pack=True,wave=None):
    th=TH[view]; s,c=math.sin(th),math.cos(th); back=c<-.3
    p=P(130,120); o=OUT[outfit]; CX=62
    def pr(lx,y,fz): return (CX+lx*c+fz*s, y+fz*c*.22+0*lx)
    dep=lambda lx,fz:-lx*s+fz*c
    hy=76+hip; lf=math.sin(lean)
    chz=lf*24; chy=hy-math.cos(lean)*24
    H=pr(0,hy,0); CH=pr(0,chy,chz)
    def leg(i):
        sd=1 if i==0 else -1; t,k=legs[i]
        kz=math.sin(t)*17; ky=hy+math.cos(t)*17; fz=kz+math.sin(t-k)*16; fy=ky+math.cos(t-k)*16
        a=pr(sd*5,hy,0); b=pr(sd*5.2,ky,kz); f=pr(sd*5.4,fy,fz)
        far=dep(sd*5,fz)<-1
        col=o['pd'] if far else o['pa']
        p.taper(a,b,9.5,7.5,col); p.taper(b,f,7.5,6,col)
        if not far: p.ln([(b[0]-2,b[1]-1),(b[0]+2,b[1]+1)],1,o['pd'])
        bc='4c2e1e' if far else '6a4128'
        tx=f[0]+s*4.5+(sd*c*1.2); ty=f[1]+3+c*.8
        if back: p.poly([(f[0]-4,f[1]-6),(f[0]+4,f[1]-6),(f[0]+4.6,f[1]+4),(f[0]-4.6,f[1]+4)],bc); p.ln([(f[0]-4,f[1]+4.4),(f[0]+4,f[1]+4.4)],1.4,'2c1c16'); p.ln([(f[0],f[1]-4),(f[0],f[1]+1)],.8,'4c2e1e')
        else:
            p.poly([(f[0]-4,f[1]-6),(f[0]+4,f[1]-6),(f[0]+4,f[1]-1),(tx+4.6,ty),(tx+4.2,ty+2.6),(tx-4.6,ty+2.6),(f[0]-4.6,f[1]+1)],bc)
            p.ln([(tx-4.4,ty+2.4),(tx+4.2,ty+2.4)],1.4,'2c1c16'); p.ln([(f[0]-1.5,f[1]-2),(f[0]+2,f[1]-1.4)],.9,'d8b87a')
    def arm(i):
        sd=1 if i==0 else -1; a,b=arms[i]
        ez=math.sin(a)*13; ey=chy+2+math.cos(a)*13; hz=ez+math.sin(a+b)*12; hy_=ey+math.cos(a+b)*12
        sh=pr(sd*10.5,chy+2,chz); e=pr(sd*13.5,ey,chz+ez); h=pr(sd*13,hy_,chz+hz)
        if wave is not None and i==0:
            e=pr(sd*19,chy-3,chz); h=pr(sd*(20+math.sin(wave)*6),chy-15+abs(math.sin(wave))*1.5,chz)
        far=dep(sd*10,0)<-3
        col=o['jd'] if far else o['jac']
        p.taper(sh,e,8,6.6,col); p.taper(e,h,6.6,5.4,col)
        if not far: p.ln([(sh[0],sh[1]),(e[0],e[1])],1.3,o['jl'])
        w=(e[0]+(h[0]-e[0])*.82,e[1]+(h[1]-e[1])*.82); p.el(*w,3,1.9,o['jd'] if far else '241a1c')
        hh=(e[0]+(h[0]-e[0])*1.12,e[1]+(h[1]-e[1])*1.12); p.el(*hh,3,3.1,'b57d56' if far else 'e0a272')
        if wave is not None and i==0:
            for dx in (-2,0,2): p.ln([hh,(hh[0]+dx,hh[1]-4)],1.4,'e0a272')
    order_l=sorted((0,1),key=lambda i:dep((1 if i==0 else -1)*5,math.sin(legs[i][0])*17))
    arms_far=[i for i in (0,1) if dep((1 if i==0 else -1)*10,math.sin(arms[i][0])*14)<-2]
    def backpack():
        bx,by=pr(0,chy+11,chz-10 if abs(c)>.3 else -12)
        k=1.0 if back else .8
        p.el(bx,by,9.5*k+1,12,'8e5630'); p.el(bx,by+4,7*k,6.5,'b07442'); p.ln([(bx-6*k,by+1),(bx+6*k,by+1)],1.3,'5a341e'); p.el(bx,by+3,1.4,1.5,'e8c468')
        for dx in (-5*k,5*k): p.ln([(bx+dx,by-8),(bx+dx,by+1)],1.6,'5a341e')
        p.el(bx,by-13,12*k+1,4.4,'a83a40'); p.el(bx+(11.5*k),by-13,2.4,4.2,'e8d8b0'); p.el(bx-(11.5*k),by-13,2.4,4.2,'7c2a2c')
        for dx in (-5*k,5*k): p.ln([(bx+dx,by-17),(bx+dx,by-9)],1.5,'e8d8b0')
    for i in arms_far: arm(i)
    if pack and not back: 
        bx,by=pr(0,chy+11,-12)
        if view=='f':
            p.el(CX,chy-1,14,4.4,'a83a40')
        else: backpack()
    for i in order_l: leg(i)
    wt=1-.16*abs(s)
    shl,wst,hem=11.5*wt,8.5*wt,10.5*wt
    p.poly([(CH[0]-shl,CH[1]-1),(CH[0]-shl*.6,CH[1]-6),(CH[0]+shl*.6,CH[1]-6),(CH[0]+shl,CH[1]-1),(H[0]+wst,H[1]-6),(H[0]+hem,H[1]+5),(H[0]-hem,H[1]+5),(H[0]-wst,H[1]-6)],o['jac'])
    p.poly([(CH[0]-shl*(1 if c>0 else -1),CH[1]),(CH[0]-shl*.55*(1 if c>0 else -1),CH[1]-1),(H[0]-wst*.5*(1 if c>0 else -1),H[1]+4),(H[0]-hem*(1 if c>0 else -1),H[1]+4)],o['jd'])
    p.ln([(H[0]-hem+.5,H[1]+4.4),(H[0]+hem-.5,H[1]+4.4)],1.3,'e6d69a')
    p.ln([(H[0]-wst-.4,H[1]-4),(H[0]+wst+.4,H[1]-4)],4,'553220')
    if not back:
        fx=s*7.5; top=(CH[0]+fx,CH[1]+1); bot=(H[0]+fx*.9,H[1]+4)
        p.ln([top,bot],1.4,'e6d69a'); p.el(H[0]+fx,H[1]-4,2.3,2.2,'f0c85a')
        p.poly([(top[0]-4.5,CH[1]-6),(top[0],top[1]+3),(top[0]+4.5,CH[1]-6)],'ece0c4')
        p.ln([(top[0]-5.4,CH[1]-5.6),(top[0],top[1]+4),(top[0]+5.4,CH[1]-5.6)],1.5,'e6d69a')
        if pack:
            for sd in (-1,1):
                a=pr(sd*7.6,chy-4,chz+4); b=pr(sd*8.2,chy+13,chz+7)
                if view=='f' or sd<0 or True: p.ln([a,b],2.4,'5c361f')
        for sd in (-1,1):
            q=pr(sd*5.5,chy+11,chz+8); p.el(q[0],q[1],2.4*max(.4,1-(sd>0)*s*.6),1.8,o['jd'])
    elif pack: backpack()
    if outfit=='wi': p.ln([(CH[0]-8*wt,CH[1]-5),(CH[0]+8*wt,CH[1]-5)],6,'ece4d4')
    # ---- head ----
    x,y=pr(0,chy-16,chz+math.sin(lean)*8); x+=s*1.5
    p.ln([(CH[0],CH[1]-4),(x,y+6)],7,'c48a60')
    dk,hl='2a1c20','584048'
    def eye(ex,ey,rx,ry,look=0):
        if blink: p.ln([(ex-rx,ey),(ex+rx,ey+.4)],1.1,'3a241c')
        else: p.el(ex,ey,rx,ry,'fffaf2'); p.el(ex+look,ey+.3,1.15,1.3,'201418')
    def ear(ex,ey,k=1.0): p.el(ex,ey,2.8*k,3.5,'d09064'); p.el(ex,ey+.4,1.2*k,1.8,'a86a48')
    if view=='f':
        ear(x-10.5,y+1.5); ear(x+10.5,y+1.5)
        p.poly([(x-10,y-6),(x+10,y-6),(x+10.4,y+3),(x+7,y+9),(x+3,y+11.5),(x-3,y+11.5),(x-7,y+9),(x-10.4,y+3)],'e0a272')
        p.poly([(x-11.5,y+1),(x-12,y-7),(x-6,y-11),(x+6,y-11),(x+12,y-7),(x+11.5,y+1),(x+9,y-4),(x+5,y-6),(x+2,y-4),(x-1,y-6.4),(x-5,y-4),(x-9,y-4.4)],dk)
        eye(x-4.6,y+.2,3.2,3.3,.5); eye(x+4.6,y+.2,3.2,3.3,-.5)
        p.ln([(x-8,y-4),(x-2,y-4.8)],1.4,dk); p.ln([(x+2,y-4.8),(x+8,y-4)],1.4,dk)
        p.poly([(x-.6,y+1),(x+2.2,y+6),(x-2.2,y+6)],'d89264')
        if mouth: p.el(x,y+8.8,2.4,1.9,'6a2c2c')
        else: p.ln([(x-3,y+8.4),(x,y+9.4),(x+3,y+8.4)],.9,'8a4436')
    elif view=='fq':
        ear(x-9,y+1.5)
        p.poly([(x-9,y-6),(x+8,y-7),(x+11,y-1),(x+10,y+6),(x+7,y+10.6),(x,y+11),(x-6,y+8),(x-9,y+2)],'e0a272')
        p.poly([(x-11,y+4),(x-12,y-7),(x-6,y-11),(x+6,y-11),(x+12,y-6),(x+11,y-3),(x+8,y-6),(x+4,y-3.6),(x+1,y-6),(x-3,y-4),(x-5,y+3),(x-8,y+7)],dk)
        ear(x-6.6,y+1.8,.9)
        eye(x+.6,y+.2,3.1,3.3,.8); eye(x+7.6,y,2.3,3,.6)
        p.ln([(x-2.4,y-4.4),(x+3.4,y-4.9)],1.4,dk); p.ln([(x+6,y-4.9),(x+10,y-4)],1.3,dk)
        p.poly([(x+4.6,y+1),(x+10,y+5.6),(x+4.4,y+6.2)],'d89264')
        if mouth: p.el(x+4,y+8.4,2.2,1.8,'6a2c2c')
        else: p.ln([(x+1,y+8.4),(x+3.8,y+9.2),(x+6.8,y+8.2)],.9,'8a4436')
    elif view=='bq':
        p.poly([(x+4,y-6),(x+11,y-3),(x+11,y+3),(x+13.6,y+4.4),(x+10,y+6),(x+8,y+10),(x+2,y+9)],'d09064')
        p.poly([(x-11,y-7),(x-5,y-11),(x+7,y-11),(x+10.5,y-5),(x+8.5,y+1),(x+6,y+8),(x,y+10.5),(x-7,y+9),(x-11,y+2)],dk)
        ear(x+5.4,y+2,.9); p.ln([(x-8,y-4),(x-2,y+4)],1,hl); p.ln([(x-3,y-6),(x+2,y+2)],.9,hl)
    else:
        ear(x-10.4,y+1.8); ear(x+10.4,y+1.8)
        p.poly([(x-11,y-7),(x-6,y-11),(x+6,y-11),(x+11,y-7),(x+11,y+1),(x+7,y+8),(x+2,y+10),(x-2,y+10),(x-7,y+8),(x-11,y+1)],dk)
        for dx in (-5,0,5): p.ln([(x+dx,y-5),(x+dx*.6,y+6)],.9,hl)
    if outfit=='wi':
        p.poly([(x-12,y-7),(x-9,y-17),(x,y-20),(x+9,y-17),(x+12,y-7)],'5a3c2c'); p.ln([(x-11.5,y-7),(x+11.5,y-7)],5,'d8c8b0')
        for sd in (-1,1): p.ln([(x+sd*10.5,y-4),(x+sd*10.5,y+7)],4,'d8c8b0')
    else:
        p.poly([(x-10.5,y-9),(x-7.5,y-16),(x,y-18),(x+7.5,y-16),(x+10.5,y-9)],'191720'); p.ln([(x-10.5,y-9.5),(x+10.5,y-9.5)],1.8,'b83640')
        for dx in (-6.5,0,6.5):
            dx=dx+s*2.6
            if abs(dx)<9: p.ln([(x+dx-1.8,y-12),(x+dx,y-15),(x+dx+1.2,y-13)],1.1,'f4f0e8'); p.el(x+dx-.5,y-12.2,.8,.8,'f4f0e8')
    for i in (0,1):
        if i not in arms_far: arm(i)
    return p.done()
def hero8(d,ph=0.0,mode='walk',outfit='au',blink=False,mouth=0,pack=True,t=0.0):
    view,mir=DIRS[d%8]
    run=1.0 if mode=='run' else 0.0
    if mode in ('walk','run'): legs,arms,hip,lean=pose(ph,.52+run*.28,run)
    else:
        b=math.sin(t*2.6)
        legs,arms,hip,lean=((.04,.05),(-.04,.03)),((.04+.03*b,.22+.04*b),(-.03-.03*b,.24)),b*.5,.02
    wave=t*11 if mode=='wave' else None
    if mode=='jump':
        q=(t*1.1)%1
        if q<.22: u=q/.22; legs,hip=((.75*u,1.5*u),(.55*u,1.4*u)),9*u; arms=((-.8*u,.4),(-.9*u,.4))
        elif q<.78: u=(q-.22)/.56; h=math.sin(u*math.pi); legs,hip=((.5,1.0),(-.2,1.3)),-24*h; arms=((2.4,.4),(2.2,.5))
        else: u=1-(q-.78)/.22; legs,hip=((.7*u,1.4*u),(.5*u,1.3*u)),8*u; arms=((.4,.4),(.3,.4))
        lean=.1
    if view=='s':
        im,_=_side_hero(legs,arms,lean=lean,hip=hip,outfit=outfit,blink=blink,mouth=mouth,pack=pack)
        if mode=='wave':
            im,_=_side_hero(legs,((2.7,.45+.45*math.sin(t*11)),arms[1]),lean=lean,hip=hip,outfit=outfit,blink=blink,mouth=1,pack=pack)
    else: im=view_hero(view,legs,arms,hip,lean,outfit,blink,mouth,pack,wave)
    return mirror(im,62,130) if mir else im

# ================= Alabai (male, heavy-chested, cropped ears) =================
FUR,SH,DK,DK2,LT='e8dcc2','bfa98c','7a4c30','4e3024','fbf4e2'
DW,DH,GY=116,92,86
def patch(p,pts,c):  # ragged coat patch
    r=random.Random(int(pts[0][0]*7+pts[0][1])); out=[]
    for a,b in zip(pts,pts[1:]+pts[:1]):
        out.append(a); dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
        for u in (.3,.62):
            k=r.uniform(-.16,.2)*L; out.append((a[0]+dx*u+dy/L*k,a[1]+dy*u-dx/L*k))
    p.poly(out,c)
def dleg(p,a,b,f,w0,w1,w2,far,paw=True,toe=1):
    c=SH if far else FUR
    p.taper(a,b,w0,w1,c); p.taper(b,f,w1,w2,c)
    if paw:
        p.el(f[0]+2.2*toe,f[1]+1.4,6.4 if toe else 5.6,3.8,SH if far else LT)
        for dx in ((3,6) if toe>0 else (-6,-3) if toe<0 else (-2,2)): p.ln([(f[0]+dx,f[1]+2.4),(f[0]+dx,f[1]+4.8)],.8,'8a745c')
def collar(p,a,b):
    p.ln([a,b],5.4,'5a3020'); p.ln([(a[0],a[1]-1.5),(b[0],b[1]-1.5)],1.2,'8a5034')
    for k in range(5):
        u=(k+.5)/5; x=a[0]+(b[0]-a[0])*u; y=a[1]+(b[1]-a[1])*u; p.el(x,y,1.5,1.5,'c8d0d8'); p.el(x-.4,y-.4,.6,.6,'ffffff')
def dhead_side(p,hx,hy,tongue,blink,bark,t):
    jaw=bark*6+(1.5 if tongue else 0)
    p.poly([(hx-10,hy-9),(hx-12,hy-17),(hx-5,hy-13)],DK2); p.poly([(hx+1,hy-11),(hx+2,hy-18),(hx+7,hy-10)],DK)
    p.el(hx,hy,13.5,12.5,FUR); p.el(hx-3,hy+5,10,9,FUR)
    p.poly([(hx-12,hy-5),(hx-7,hy-12),(hx+4,hy-13),(hx+10,hy-7),(hx+6,hy-1),(hx-1,hy+3),(hx-8,hy+2)],DK)
    p.poly([(hx-10,hy-4),(hx-4,hy-9),(hx+1,hy-7),(hx-4,hy-1)],DK2)
    if jaw>1.6: p.poly([(hx+6,hy+8),(hx+19,hy+9),(hx+17,hy+10+jaw),(hx+6,hy+10+jaw*.7)],'6a2430')
    p.poly([(hx+5,hy+9+jaw),(hx+16,hy+9+jaw),(hx+14,hy+13+jaw),(hx+4,hy+13+jaw*.8)],SH)
    if tongue: p.taper((hx+10,hy+9+jaw*.7),(hx+13,hy+15+jaw+math.sin(t*13)*1.2),5,4.2,'e4687a')
    p.poly([(hx+6,hy-4),(hx+14,hy-3),(hx+21,hy-.5),(hx+21.5,hy+7),(hx+17,hy+10),(hx+8,hy+10),(hx+4,hy+5)],LT)
    p.el(hx+20,hy+.2,4,3.3,'1c1216'); p.el(hx+19,hy-1.2,1.2,.8,'6c6470')
    p.ln([(hx+20,hy+3.5),(hx+19,hy+7),(hx+10,hy+8.4)],1,'6a4434')
    for dx,dy in ((13,4),(16,5),(12,6.4)): p.el(hx+dx,hy+dy,.6,.6,'8a6a54')
    if blink: p.ln([(hx+1,hy-2.5),(hx+7,hy-2)],1.2,'1c1216')
    else: p.el(hx+4,hy-2.4,3.1,3,'fffaf0'); p.el(hx+5.1,hy-2.1,1.35,1.45,'201010')
    p.ln([(hx-1,hy-7),(hx+9,hy-4.6)],2.4,DK2)
    if bark: p.el(hx+14,hy+9,1,1.6,'ffffff')
def dhead_front(p,hx,hy,tongue,blink,bark,t,turn=0.0):
    jaw=bark*6+(1.5 if tongue else 0); k=turn*6
    for sd in (-1,1):
        p.poly([(hx+sd*7,hy-10),(hx+sd*16-k*.3,hy-16),(hx+sd*14,hy-4)],DK2); p.poly([(hx+sd*9,hy-10),(hx+sd*14,hy-13),(hx+sd*12.6,hy-7)],'b87a68')
    p.el(hx,hy,15.5,13,FUR); p.el(hx,hy+4,14,10,FUR)
    for sd in (-1,1): p.poly([(hx+sd*2.6+k*.5,hy-12),(hx+sd*10,hy-12),(hx+sd*15,hy-3),(hx+sd*12,hy+4),(hx+sd*5+k,hy+3),(hx+sd*2+k,hy-4)],DK)
    mx=hx+k
    if jaw>1.6: p.el(mx,hy+10+jaw*.4,6.4,2.5+jaw*.6,'6a2430')
    p.el(mx,hy+12+jaw,6.6,3,SH)
    if tongue: p.taper((mx,hy+10+jaw*.6),(mx+math.sin(t*13),hy+16+jaw),6,5,'e4687a'); p.ln([(mx,hy+11+jaw*.6),(mx,hy+15+jaw)],.7,'b84458')
    p.el(mx-4,hy+6,6,5.4,LT); p.el(mx+4,hy+6,6,5.4,LT); p.poly([(mx-4,hy-2),(mx+4,hy-2),(mx+7,hy+6),(mx-7,hy+6)],LT)
    p.el(mx,hy+2.2,4.6,3.4,'1c1216'); p.el(mx-1.4,hy+1,1.2,.8,'6c6470'); p.ln([(mx,hy+4),(mx,hy+9)],.9,'6a4434'); p.ln([(mx-6,hy+9),(mx,hy+9.4),(mx+6,hy+9)],.9,'6a4434')
    for sd in (-1,1):
        ex=hx+sd*6.8+k*.8; w=3.1*(1-max(0,sd*turn)*.25)
        if blink: p.ln([(ex-w,hy-3),(ex+w,hy-3)],1.2,'1c1216')
        else: p.el(ex,hy-3,w,3,'fffaf0'); p.el(ex-sd*.6+turn,hy-2.6,1.35,1.45,'201010')
        p.ln([(ex-sd*3.6,hy-5.6),(ex+sd*3.6,hy-8)],2.3,DK2)
        for dy in (6,8): p.el(mx+sd*(4+dy*.2),hy+dy-1,.6,.6,'8a6a54')
def dhead_back(p,hx,hy,turn=0.0):
    for sd in (-1,1): p.poly([(hx+sd*6,hy-9),(hx+sd*15,hy-17),(hx+sd*13,hy-3)],DK2)
    if turn:
        p.el(hx+10,hy+4,7,5.4,LT); p.el(hx+16,hy+2,2.8,2.4,'1c1216')
    p.el(hx,hy,14.5,12.5,FUR)
    p.poly([(hx-13,hy-4),(hx-8,hy-11),(hx-3,hy-12),(hx-4,hy),(hx-12,hy+3)],DK)
    p.poly([(hx+13,hy-4),(hx+8,hy-11),(hx+3,hy-12),(hx+4,hy),(hx+12,hy+3)],DK)
    if turn: p.el(hx+9,hy-1,2.4,2.5,'fffaf0'); p.el(hx+10,hy-.8,1.1,1.2,'201010')
def dtail(p,pts):
    for i,(a,b) in enumerate(zip(pts,pts[1:])): p.taper(a,b,10-i*1.6,8.4-i*1.6,FUR if i<2 else LT)
    p.el(*pts[-1],3.8,3.8,LT); p.ln([pts[0],pts[1]],4,DK)
def alabai(d,ph=0.0,mode='walk',tongue=True,blink=False,t=0.0,wag=None):
    view,mir=DIRS[d%8]
    wag=math.sin(t*8) if wag is None else wag
    bark=max(0,math.sin(t*13))**2 if mode=='bark' else 0.0
    p=P(DW,DH); move=mode in ('walk','run'); run=mode=='run'
    bob=(abs(math.sin(ph))*(7 if run else 2.2)) if move else math.sin(t*3)*.5
    rock=math.sin(ph+.7)*5 if run else 0
    lift=lambda o: max(0,math.cos(ph+o)) if move else 0
    swing=lambda o: (math.sin(ph+o)*(13 if run else 7)) if move else 0
    O=(0,.45,math.pi*.95,math.pi*1.2) if run else (0,math.pi,math.pi,0)
    if mode in ('sit','lie') and view in ('fq',): view='f' if False else 'fq'
    if mode=='sit':
        if view in ('s','fq'):
            dtail(p,[(34,80),(20,83),(11,78+wag*2),(9,70+wag*3)])
            dleg(p,(70,52),(72,68),(72,81),12,9,8,True)
            p.taper((42,70),(66,46),32,30,FUR); p.el(40,70,17,15,FUR); patch(p,[(30,62),(46,52),(54,62),(44,76),(30,74)],DK)
            p.taper((40,74),(58,81),13,9,FUR); p.el(61,82,8,4,LT)
            p.el(68,52,14,17+bob,FUR); p.el(73,57,9,13,LT)
            dleg(p,(62,56),(63,70),(63,81),13,10,8.6,False)
            p.taper((66,46),(74,30),25,19,FUR); collar(p,(63,35),(82,45)); p.el(75,49,2.8,2.8,'f0c85a')
            if view=='s': dhead_side(p,76,25,tongue,blink,bark,t)
            else: dhead_front(p,73,25,tongue,blink,bark,t,.7)
        elif view=='f':
            dtail(p,[(72,78),(86,81),(94,76+wag*2),(96,68+wag*3)])
            for sd in (-1,1): p.el(58+sd*19,70,10,13,SH); p.el(58+sd*22,82,7,3.8,LT)
            p.el(58,54,21,22+bob,FUR); p.el(58,58,12,17,LT)
            for sd in (-1,1): dleg(p,(58+sd*11,56),(58+sd*11,70),(58+sd*11,81),12,9.5,8.6,False,True,0)
            collar(p,(46,45),(70,45)); p.el(58,50,3,3,'f0c85a'); dhead_front(p,58,27,tongue,blink,bark,t)
        else:
            turn=.8 if view=='bq' else 0; hx=58+turn*10
            dhead_back(p,hx,28,turn)
            p.el(58,52,17,18+bob,FUR); collar(p,(hx-12,41),(hx+12,41))
            for sd in (-1,1): p.el(58+sd*15,72,11,12,SH if sd*turn>0 else FUR); p.el(58+sd*22,82,7,3.8,LT)
            p.el(58,67,18,17,FUR); patch(p,[(46,50),(66,46),(72,62),(60,72),(46,66)],DK); dtail(p,[(58,78),(66,84),(78+wag*3,84),(88+wag*5,80)])
    elif mode=='lie':
        if view in ('s','fq'):
            dtail(p,[(24,76),(12,80),(6,74+wag*2),(9,67+wag*3)])
            p.taper((62,78),(94,82),11,8,SH); p.el(98,82,7,3.8,SH)
            p.el(44,70+bob*.4,27,15+bob,FUR); p.el(30,70,16,15,FUR); patch(p,[(24,60),(46,54),(58,62),(48,70),(28,70)],DK)
            p.el(66,67,15,17,FUR); p.taper((34,79),(50,82),12,8,FUR); p.el(53,82,8,4,LT)
            p.taper((66,76),(90,83),13,9,FUR); p.el(95,82.5,8,4.2,LT)
            for dx in (93,97,101): p.ln([(dx,82),(dx,86)],.8,'8a745c')
            p.taper((64,62),(76,48),23,18,FUR); collar(p,(63,53),(81,62))
            if view=='s': dhead_side(p,78,43+bob*.4,tongue,blink,bark,t)
            else: dhead_front(p,75,43+bob*.4,tongue,blink,bark,t,.7)
        elif view=='f':
            for sd in (-1,1): p.el(58+sd*22,73,12,11,SH)
            p.el(58,66,23,16+bob,FUR); p.el(58,70,13,12,LT)
            for sd in (-1,1): p.taper((58+sd*12,70),(58+sd*14,81),13,10,FUR); p.el(58+sd*14,82,8,4.4,LT); p.ln([(55+sd*14,82),(55+sd*14,86)],.8,'8a745c'); p.ln([(60+sd*14,82),(60+sd*14,86)],.8,'8a745c')
            collar(p,(46,59),(70,59)); dhead_front(p,58,43+bob*.4,tongue,blink,bark,t)
        else:
            turn=.8 if view=='bq' else 0; hx=58+turn*10
            dhead_back(p,hx,44,turn); collar(p,(hx-12,56),(hx+12,56))
            for sd in (-1,1): p.el(58+sd*20,75,11,10,SH if sd*turn>0 else FUR)
            p.el(58,70,21,15+bob,FUR); patch(p,[(44,60),(70,58),(74,70),(60,76),(44,72)],DK); dtail(p,[(58,76),(68,84),(80+wag*3,84),(90+wag*5,80)])
    elif view=='s':
        by=50-bob; fy=GY-5
        def L(x,front,o,far):
            sw=swing(o); lf=lift(o)*(12 if run else 6)
            f=(x+sw+(2 if front else -3),fy-lf)
            if front: a=(x,by+4+rock*.5); b=(x+sw*.35+1,(by+fy)/2+6-lf*.7); dleg(p,a,b,f,14,10,8.4,far)
            else:
                a=(x,by+1-rock*.5); b=(x+sw*.25+7,by+16-lf*.5); h=(x+sw*.7-7,fy-12-lf*.9); p.taper(a,b,18,11,SH if far else FUR); dleg(p,b,h,f,11,8,7.8,far)
        L(40,False,O[3],True); L(75,True,O[1],True)
        dtail(p,[(24,by-6+rock*-.4),(14,by-16),(17,by-28+wag*2),(29+wag*3,by-31)])
        p.poly([(20,by-8-rock*.5),(44,by-13),(66,by-16+rock*.5),(82,by-4+rock*.5),(80,by+13),(66,by+17),(48,by+9),(30,by+11),(18,by+4)],FUR)
        p.el(31,by-1-rock*.5,14,13,FUR); p.el(68,by+1+rock*.5,15,17,FUR)
        patch(p,[(24,by-10-rock*.5),(44,by-14),(60,by-12),(62,by-2),(50,by+3),(40,by-1),(30,by+4),(23,by-1)],DK)
        patch(p,[(30,by-11-rock*.4),(44,by-13),(50,by-8),(38,by-5),(28,by-6)],DK2)
        p.ln([(34,by+9),(48,by+8),(58,by+12)],1.2,SH)
        p.el(76,by+7+rock*.5,6,9,LT)
        hx,hy=84,by-23+rock+ (math.sin(ph*2)*1.2 if move else 0)
        p.taper((68,by-4+rock*.5),(hx-3,hy+5),26,19,FUR)
        L(30,False,O[2],False); L(65,True,O[0],False)
        collar(p,(hx-15,hy+8),(hx+3,hy+20)); p.el(hx-1,hy+24,2.8,2.8,'f0c85a')
        dhead_side(p,hx,hy,tongue,blink,bark,t)
    elif view=='f':
        by=52-bob; fy=GY-5
        dtail(p,[(66,by-8),(76,by-20),(82+wag*2,by-27),(76+wag*5,by-31)])
        for sd,o in ((-1,O[2]),(1,O[3])):
            lf=lift(o)*6; dleg(p,(58+sd*17,by+4),(58+sd*19,by+18-lf*.5),(58+sd*18,fy-3-lf),13,9,7.6,True,True,0)
        p.el(58,by+2,22,19,FUR); p.el(58,by+7,12.5,14,LT)
        for sd,o in ((-1,O[1]),(1,O[0])):
            lf=lift(o)*(10 if run else 6); sw=swing(o)*.3; dleg(p,(58+sd*13,by+5),(58+sd*13,(by+fy)/2+6-lf*.8),(58+sd*12,fy+sw*.4-lf),14,10.5,9,False,True,0)
        hy=by-20+(math.sin(ph*2)*1.4 if move else 0)
        collar(p,(44,hy+18),(72,hy+18)); p.el(58,hy+23,3,3,'f0c85a'); dhead_front(p,58,hy,tongue,blink,bark,t)
    elif view=='b':
        by=52-bob; fy=GY-5
        for sd,o in ((-1,O[0]),(1,O[1])):
            lf=lift(o)*6; dleg(p,(58+sd*14,by),(58+sd*15,by+16-lf*.5),(58+sd*14,fy-5-lf),12,9,7.4,True,True,0)
        hy=by-22+(math.sin(ph*2)*1.4 if move else 0)
        dhead_back(p,58,hy); collar(p,(45,hy+14),(71,hy+14))
        p.el(58,by-4,18,15,FUR)
        for sd,o in ((-1,O[2]),(1,O[3])):
            lf=lift(o)*(10 if run else 6); p.el(58+sd*13,by+6,11,14,FUR); dleg(p,(58+sd*14,by+10),(58+sd*17,by+20-lf*.6),(58+sd*14,fy-lf),12,9,8.4,False,True,0)
        p.el(58,by+3,19,15,FUR); patch(p,[(46,by-14),(70,by-14),(73,by-1),(62,by+4),(54,by-1),(44,by+1)],DK)
        dtail(p,[(58,by-6),(58+wag*2,by-19),(65+wag*4,by-27),(73+wag*6,by-22)])
    else:
        turn=.75; fy=GY-5; by=51-bob
        if view=='fq':
            for x,o,front in ((38,O[3],False),(80,O[1],True)):
                lf=lift(o)*7; sw=swing(o)*.6; dleg(p,(x,by),(x+sw*.5,by+17-lf*.5),(x+sw,fy-5-lf),13,9,7.8,True)
            dtail(p,[(30,by-8),(21,by-19),(25,by-29+wag*2),(36+wag*3,by-30)])
            p.taper((38,by-3),(62,by+1),27,32,FUR); patch(p,[(30,by-12),(50,by-17),(62,by-10),(52,by),(36,by)],DK)
            p.el(66,by+3,18,18,FUR); p.el(70,by+8,10.5,13,LT)
            for x,o,front in ((34,O[2],False),(60,O[0],True),(79,O[0]+.01,True)):
                if x==79: continue
                lf=lift(o)*(11 if run else 6); sw=swing(o)*.65
                if front: dleg(p,(x,by+7),(x+sw*.4,(by+fy)/2+7-lf*.8),(x+sw,fy+2-lf),14,10.5,9,False)
                else: p.el(x,by+2,12,13,FUR); dleg(p,(x,by+5),(x+6+sw*.3,by+18-lf*.5),(x-3+sw,fy-1-lf),13,9,8.4,False)
            lf=lift(O[1])*6; dleg(p,(76,by+8),(77,(by+fy)/2+7-lf),(78+swing(O[1])*.5,fy+1-lf),13,10,8.6,False)
            hy=by-21+(math.sin(ph*2)*1.2 if move else 0)
            p.taper((62,by-4),(71,hy+6),27,20,FUR); collar(p,(60,hy+16),(83,hy+19)); p.el(73,hy+23,2.8,2.8,'f0c85a')
            dhead_front(p,73,hy,tongue,blink,bark,t,turn)
        else:
            for x,o in ((70,O[1]),(84,O[3])):
                lf=lift(o)*7; dleg(p,(x,by-2),(x+swing(o)*.4,by+14-lf*.5),(x+swing(o)*.6,fy-8-lf),12,8.6,7.6,True)
            hy=by-27+(math.sin(ph*2)*1.2 if move else 0)
            p.taper((66,by-10),(74,hy+7),24,19,FUR); dhead_back(p,75,hy,turn); collar(p,(63,hy+13),(85,hy+12))
            p.taper((46,by+2),(68,by-7),32,27,FUR)
            for x,o in ((33,O[2]),(57,O[0])):
                lf=lift(o)*(11 if run else 6); sw=swing(o)*.6; p.el(x,by+6,12,14,FUR); dleg(p,(x,by+9),(x+7+sw*.3,by+20-lf*.5),(x+sw-2,fy-(0 if x<45 else 3)-lf),13,9,8.4,False)
            p.el(44,by+3,18,15,FUR); patch(p,[(36,by-12),(58,by-18),(68,by-10),(56,by),(40,by-2)],DK)
            dtail(p,[(36,by-4),(30+wag*2,by-17),(37+wag*3,by-28),(48+wag*5,by-27)])
    im=p.done()
    return mirror(im,58,DW) if mir else im
