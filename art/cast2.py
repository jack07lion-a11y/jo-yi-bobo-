# new cast for «Ҷӯйи бобо»: Bobo, Yovar, the clever cat
import math
from PIL import Image, ImageDraw
import rig
from rig import P, end

SK,SKD,SKL='d99c70','b07450','eeb88c'
ROBE,ROBED,ROBEL,STR='574a78','3a3258','76689a','c0a860'
W1,W2,W3='f6f2e8','d4ccc0','aaa298'

def bobo(pose='stand',t=0.0,ph=0.0,blink=False,mouth=0,hand=0.0):
    p=P(130,120); br=math.sin(t*2.4)*.6
    kneel=pose=='kneel'; walk=pose=='walk'
    if kneel: H=(46,95); C=(59,76+br); hd=(75,67+br)
    else: H=(47,83+(abs(math.sin(ph))*1.2 if walk else 0)); C=(58,63+br); hd=(76,57+br)
    def boot(f,far):
        c='3a2820' if far else '55392a'
        p.poly([(f[0]-4,f[1]-5),(f[0]+3,f[1]-5),(f[0]+9,f[1]),(f[0]+10,f[1]+4),(f[0]-5,f[1]+4)],c); p.ln([(f[0]-5,f[1]+4),(f[0]+10,f[1]+4)],1.3,'241814')
    if kneel:
        p.taper(H,(36,108),10,8,'2e2a3c'); p.taper((36,108),(22,109),8,6,'2e2a3c'); boot((20,108),True)
        p.taper(H,(70,93),12,9,'454058'); p.taper((70,93),(68,108),9,6,'454058'); boot((69,109),False)
    else:
        for far,off in ((True,math.pi),(False,0)):
            s=math.sin(ph+off) if walk else (-.35 if far else .4); lf=max(0,math.cos(ph+off))*3 if walk else 0
            k=(H[0]+s*7+5,97-lf*.5); f=(H[0]+s*11+(-2 if far else 3),109-lf)
            p.taper(H,k,11,8,'2e2a3c' if far else '454058'); p.taper(k,f,8,6,'2e2a3c' if far else '454058'); boot(f,far)
    # far arm
    p.taper((C[0]+2,C[1]),(C[0]-2,C[1]+13),8,6,ROBED); p.el(C[0]-1,C[1]+16,3,3,SKD)
    # curved back: robe polygon bent like a bow
    hemy=104 if kneel else 99
    back=[(C[0]+9,C[1]-8),(C[0]-2,C[1]-13),(C[0]-14,C[1]-9),(C[0]-21,C[1]+1),(H[0]-15,H[1]-3),(H[0]-17,hemy),(H[0]-3,hemy+2),(H[0]+13,hemy-2),(H[0]+11,H[1]-3),(C[0]+11,C[1]+9)]
    p.poly(back,ROBE)
    p.poly([(C[0]-2,C[1]-13),(C[0]-14,C[1]-9),(C[0]-21,C[1]+1),(H[0]-15,H[1]-3),(H[0]-17,hemy),(H[0]-9,hemy+1),(H[0]-6,H[1]-3),(C[0]-12,C[1])],ROBED)
    for dx,col in ((-7,STR),(-1,ROBEL),(5,STR)):
        p.ln([(C[0]+dx-5,C[1]-8),(H[0]+dx-2,H[1]-3),(H[0]+dx-1,hemy-1)],.9,col)
    p.ln([(H[0]-16.5,hemy),(H[0]-3,hemy+2),(H[0]+12.5,hemy-2)],1.6,'e6d69a')
    p.ln([(H[0]-13,H[1]-4),(H[0]+11,H[1]-6)],4.6,'2c6a5a'); p.poly([(H[0]-4,H[1]-4),(H[0]-9,H[1]+9),(H[0]-3,H[1]+8)],'2c6a5a')
    # neck + head, pushed forward
    x,y=hd
    p.taper((C[0]+2,C[1]-7),(x-4,y+1),9,6,ROBED); p.taper((x-7,y+6),(x-3,y+3),5,5,SKD)
    p.el(x,y,9,9.5,SK); p.poly([(x-8,y+2),(x+7,y-2),(x+9,y+7),(x,y+10),(x-7,y+7)],SK)
    p.el(x-5,y+1,2.7,3.5,'c8865c'); p.el(x-4.8,y+1.3,1.2,1.8,'9a603e')
    p.poly([(x-10,y-2),(x-6,y-3),(x-7,y+7),(x-10,y+5)],W2)
    if blink: p.ln([(x+0,y-.4),(x+4,y)],1,'4a2c20')
    else:
        p.el(x+2,y-.6,2.8,2.9,'fffaf2'); p.el(x+8,y-.8,2.2,2.7,'fffaf2'); p.el(x+3.2,y-.3,1.05,1.15,'201418'); p.el(x+8.8,y-.5,1,1.1,'201418')
    p.ln([(x-2,y-3.6),(x+2,y-5.4),(x+5,y-4)],2.4,W1); p.ln([(x+6.4,y-4.4),(x+9,y-5.6),(x+11,y-3.4)],2.2,W1)
    p.ln([(x+0,y+3),(x+2,y+4)],.7,SKD)
    p.poly([(x+7,y-1),(x+12,y+3),(x+13.5,y+6),(x+7,y+6.5)],'c8805c'); p.el(x+10.6,y+4.8,2.3,1.9,SKL)
    # beard down to the knees
    sw=math.sin(t*2.1)*1.4+(math.sin(ph*2) if walk else 0)
    bot=106 if kneel else 101
    mx,my=x+5,y+8
    p.poly([(x-8,y+4),(x+1,y+5),(x+11,y+7),(x+15,y+15),(x+13+sw*.5,(my+bot)/2),(x+10+sw,bot-7),(x+6+sw*1.6,bot),(x+3+sw,bot-9),(x-1+sw*.4,(my+bot)/2+2),(x-6,y+17),(x-9,y+10)],W1)
    p.poly([(x-8,y+4),(x-4,y+9),(x-2,y+18),(x+1+sw*.5,(my+bot)/2+4),(x-1+sw*.4,(my+bot)/2+2),(x-6,y+17),(x-9,y+10)],W2)
    for dx,l in ((-2,.62),(2,.9),(6,1.0),(10,.72)):
        p.ln([(x+dx,y+13),(x+dx+1+sw*.4,y+13+(bot-y-16)*l*.55),(x+dx+sw,y+13+(bot-y-16)*l)],.8,W3 if dx!=6 else W2)
    if mouth: p.el(mx+2,my+1.4,2.4,1.5,'5a2a2a')
    p.ln([(mx+2,my-1),(mx-3,my+1),(mx-6,my+5)],2.8,W1); p.ln([(mx+3,my-1),(mx+8,my+1),(mx+10,my+5)],2.8,W1)
    # big white salla with tail
    p.poly([(x-13,y-4),(x-12,y+10),(x-15,y+19),(x-9,y+17),(x-8,y+3)],W2)
    p.el(x-1,y-11,13,7.6,W1); p.el(x-2,y-15.5,9,5.4,W1); p.ln([(x-11,y-5.5),(x+10,y-6.5)],4.4,W1)
    for a,b,c in (((-13,-11),(-2,-17),(10,-13)),((-12,-7),(0,-12),(11,-9)),((-8,-17),(0,-19),(7,-17))):
        p.ln([(x+a[0],y+a[1]),(x+b[0],y+b[1]),(x+c[0],y+c[1])],.9,W3)
    p.el(x-2,y-19,3.6,2.4,'3c6a58')
    # near arm + gnarled staff
    sh=(C[0]+3,C[1]+1)
    if kneel:
        # open hand resting toward the boy
        e=(C[0]+9,C[1]+19); h=(C[0]+31+hand,C[1]+19-hand*1.6+math.sin(t*3)*hand*.3)
        p.ln([(31,110),(32,92),(29,80),(31,70),(36,67)],2.8,'7a5232')
    else:
        e=(C[0]+12,C[1]+18); h=(C[0]+34,C[1]+20)
        sx=h[0]+(math.sin(ph)*3 if walk else 0)
        p.ln([(sx+3,113),(sx,92),(h[0]+1,76),(h[0]-1,63),(h[0]+3,57),(h[0]+8,59),(h[0]+7,63)],3,'7a5232'); p.ln([(sx+2,108),(sx,92),(h[0],78)],1,'a87a4c')
    p.taper(sh,e,10,8.5,ROBE); p.taper(e,h,8.5,6.5,ROBE); p.ln([(sh[0],sh[1]-2),(e[0],e[1]-2)],1.2,ROBEL)
    w=(e[0]+(h[0]-e[0])*.8,e[1]+(h[1]-e[1])*.8); p.el(w[0],w[1],3.4,3.2,'e6d69a')
    p.el(*h,3.4,3.4,SK); p.ln([(h[0]-1,h[1]-1),(h[0]+3,h[1])],.7,SKD)
    return p.done()

# ---- clever cat: ginger, tufted ears, white bib ----
O,OD,OL,CR='df8a38','a85a24','f2ac54','fbeed6'
def cat(mode='sit',t=0.0,ph=0.0,blink=False,look=0.0,front=False):
    p=P(72,58); gy=52; sw=math.sin(t*2.6)
    def head(hx,hy,fr):
        for sd in (-1,1):
            bx=hx+sd*6
            p.poly([(bx-sd*3,hy-6),(bx+sd*4,hy-16),(bx+sd*5,hy-3)],O); p.poly([(bx-sd*.6,hy-7),(bx+sd*3,hy-13),(bx+sd*3.6,hy-5)],'e89a8c')
            p.ln([(bx+sd*4,hy-15),(bx+sd*5.4,hy-19+sw*.4)],1,'3a2018')
        p.el(hx,hy,10.5,9,O)
        for sd in (-1,1): p.poly([(hx+sd*7,hy),(hx+sd*14,hy+5),(hx+sd*7,hy+7)],O); p.ln([(hx+sd*8,hy+4),(hx+sd*12,hy+5)],.8,CR)
        k=0 if fr else 2.2
        p.el(hx+k,hy+4.6,5.6,3.8,CR)
        for dx in (-3.5,0,3.5): p.ln([(hx+dx+k*.5,hy-8.6),(hx+dx*.7+k*.5,hy-5.4)],1.2,OD)
        for sd in (-1,1):
            ex=hx+sd*4.4+k; rx=3.4 if (fr or sd<0) else 2.9
            if blink: p.ln([(ex-rx,hy-1),(ex+rx,hy-1)],1.1,'3a2018')
            else:
                p.el(ex,hy-1,rx,3.5,'3a2018'); p.el(ex,hy-1,rx-.6,2.9,'c4e45c'); p.el(ex+look*1.2,hy-.8,.9,2,'121008'); p.el(ex-1,hy-2.2,.8,.8,'ffffff')
        p.poly([(hx+k-1.8,hy+2.6),(hx+k+1.8,hy+2.6),(hx+k,hy+4.6)],'d8606c'); p.ln([(hx+k,hy+4.6),(hx+k,hy+6)],.6,'7a3a30')
        p.ln([(hx+k-2.4,hy+6.8),(hx+k,hy+6),(hx+k+2.4,hy+6.8)],.6,'7a3a30')
        for sd in (-1,1):
            for dy,e in ((4,2.4),(6,6.4)): p.ln([(hx+k+sd*4,hy+dy),(hx+k+sd*13,hy+e)],.55,'fff8ec')
    def tail(pts):
        for i,(a,b) in enumerate(zip(pts,pts[1:])):
            p.taper(a,b,6.6-i*.3,6.4-i*.3,O if i%2==0 else OD)
        p.el(*pts[-1],3,3,CR)
    if mode=='sit' and front:
        tail([(44,48),(53,50),(58,44+sw),(58+sw*2,36),(54+sw*3,31)])
        p.el(36,40,12,13,O)
        for sd in (-1,1): p.el(36+sd*9,46,6,7,O); p.ln([(36+sd*11,41),(36+sd*14,45)],1.4,OD); p.taper((36+sd*4,40),(36+sd*4,50),6,5,O); p.el(36+sd*4.4,51,3.8,2.6,CR)
        p.el(36,36,6.4,8.6,CR)
        p.ln([(29,31),(43,31)],2.6,'2c8a80'); p.el(36,33.4,2,2,'f0c85a')
        head(36,23,True)
    elif mode=='sit':
        tail([(22,49),(13,51),(8,45+sw),(9+sw*2,37),(15+sw*3,33)])
        p.el(27,43,12,10,O); p.taper((29,42),(40,31),19,13,O); p.el(23,50,8,3,CR)
        p.taper((38,35),(40,50),6,4.6,OD); p.taper((44,34),(46,50),7,5,O); p.el(47,51,4.2,2.6,CR); p.el(41,51,3.4,2.2,'d8c8ac')
        p.el(43,36,5.4,8,CR)
        for q in ((22,36),(27,33),(18,41)): p.ln([q,(q[0]+3,q[1]+6)],1.6,OD)
        p.ln([(37,28),(50,31)],2.6,'2c8a80'); p.el(46,33.4,2,2,'f0c85a')
        head(45,20,False)
    else:
        run=mode=='run'; bob=abs(math.sin(ph))*(3 if run else 1.2); by=37-bob
        def leg(x,o,far):
            s=math.sin(ph+o)*(8 if run else 5); l=max(0,math.cos(ph+o))*(7 if run else 4)
            k=(x+s*.45,by+7-l*.3); f=(x+s,gy-2-l)
            c=OD if far else O; p.taper((x,by+1),k,8,5,c); p.taper(k,f,5,3.8,c); p.el(f[0]+1.4,f[1]+1,3.4,2.2,'d8c8ac' if far else CR)
        o=(0,.5,3.0,3.7) if run else (0,math.pi,math.pi,0)
        leg(22,o[0],True); leg(42,o[1],True)
        tail([(18,by-2),(11,by-8),(9,by-17+sw),(13+sw*2,by-23),(19+sw*3,by-24)])
        p.taper((22,by),(43,by-1),17,15,O); p.el(33,by+4,10,3.6,CR)
        for x in (22,28,34): p.ln([(x,by-8),(x+2,by-1)],1.8,OD)
        leg(20,o[2],False); leg(43,o[3],False)
        p.taper((42,by-3),(49,by-10),13,10,O); p.ln([(43,by-8),(53,by-3)],2.6,'2c8a80'); p.el(51,by-1,1.8,1.8,'f0c85a')
        head(52,by-15,False)
    return p.done()

def yovar(mode='idle',t=0.0,ph=0.0,blink=False,mouth=0,d=2):
    import rig8
    if mode=='kneel':
        im,_=rig.hero(((1.5,1.55),(.05,1.62)),((.55,.9),(.35,.8)),lean=.12,hip=15,blink=blink,mouth=mouth,pack=False)
        return im
    return rig8.hero8(d,ph=ph,mode=mode,t=t,blink=blink,mouth=mouth)
