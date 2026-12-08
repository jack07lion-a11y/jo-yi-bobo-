import math, random, numpy as np
from PIL import Image, ImageDraw
from art import rgb, mix, outline
S=6
class P:
    def __init__(s,w,h): s.w,s.h=w,h; s.im=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); s.d=ImageDraw.Draw(s.im)
    def poly(s,pts,c): s.d.polygon([(x*S,y*S) for x,y in pts],fill=rgb(c)+(255,))
    def el(s,x,y,rx,ry,c): s.d.ellipse([(x-rx)*S,(y-ry)*S,(x+rx)*S,(y+ry)*S],fill=rgb(c)+(255,))
    def ln(s,pts,w,c):
        s.d.line([(x*S,y*S) for x,y in pts],fill=rgb(c)+(255,),width=max(1,int(w*S)),joint='curve')
        for x,y in (pts[0],pts[-1]): s.el(x,y,w/2-.1,w/2-.1,c)
    def taper(s,a,b,wa,wb,c):
        an=math.atan2(b[1]-a[1],b[0]-a[0])+math.pi/2; cx,cy=math.cos(an),math.sin(an)
        s.poly([(a[0]+cx*wa/2,a[1]+cy*wa/2),(b[0]+cx*wb/2,b[1]+cy*wb/2),(b[0]-cx*wb/2,b[1]-cy*wb/2),(a[0]-cx*wa/2,a[1]-cy*wa/2)],c)
        s.el(*a,wa/2-.15,wa/2-.15,c); s.el(*b,wb/2-.15,wb/2-.15,c)
    def done(s,line=True):
        a=np.array(s.im.resize((s.w,s.h),Image.BOX)); m=a[...,3]>110
        a[...,:3]=(a[...,:3]//8)*8+4; a[...,3]=m*255; a[~m]=0
        im=Image.fromarray(a); return outline(im,(38,22,32)) if line else im
def end(a,ang,l): return (a[0]+math.sin(ang)*l,a[1]+math.cos(ang)*l)
OUT={'au':dict(jac='3f8a64',jd='286048',jl='62ac80',pa='3a4c74',pd='283658'),
     'wi':dict(jac='b04438',jd='7c2a2c',jl='d4685a',pa='4a4450',pd='322e3a'),
     'ds':dict(jac='c9a25c',jd='8c6c3a',jl='ecd08c',pa='3a3c70',pd='282a54'),
     'rn':dict(jac='c89a34',jd='95701f',jl='ecc45c',pa='3c4a5a',pd='2a3444')}
def hero(legs=((0,0),(0,0)),arms=((0.1,0.3),(-.1,.2)),lean=0.0,hip=0.0,outfit='au',blink=False,mouth=0,prop=None,pang=0.0,pack=True,sit=False,look=0.0):
    p=P(130,120); o=OUT[outfit]; H=(62,76+hip)
    chest=(H[0]+math.sin(lean)*24,H[1]-math.cos(lean)*24); sh=(chest[0],chest[1]+2); hd=(chest[0]+math.sin(lean)*14+1,chest[1]-15+look)
    def leg(i,front):
        th,kn=legs[i]; k=end((H[0]+(1.5 if front else -1.5),H[1]),th,17); f=end(k,th-kn,16)
        c=o['pa'] if front else o['pd']
        p.taper((H[0]+(1.5 if front else -1.5),H[1]),k,10,8,c); p.taper(k,f,8,6,c)
        if front: p.ln([(k[0]-2,k[1]-1),(k[0]+2,k[1]+1)],1,o['pd'])
        p.poly([(f[0]-4,f[1]-5),(f[0]+3,f[1]-5),(f[0]+5,f[1]-1),(f[0]+10,f[1]+1),(f[0]+10,f[1]+5),(f[0]-5,f[1]+5)],'6a4128' if front else '4c2e1e')
        p.ln([(f[0]-5,f[1]+4.5),(f[0]+10,f[1]+4.5)],1.4,'2c1c16'); p.ln([(f[0]-1,f[1]-2),(f[0]+3,f[1]-1)],.9,'d8b87a')
    def arm(i,front):
        a,b=arms[i]; s0=(sh[0]+(1 if front else -3),sh[1]); e=end(s0,a,13); h=end(e,a+b,12)
        c=o['jac'] if front else o['jd']
        p.taper(s0,e,8.5,7,c); p.taper(e,h,7,5.5,c)
        if front: p.ln([(s0[0]-1,s0[1]),(e[0]-1,e[1])],1.6,o['jl'])
        w=end(e,a+b,10); p.el(*w,3,1.8,o['jd'] if front else '241a1c')
        p.el(*h,3.1,3.1,'e0a272' if front else 'b57d56')
        return h
    arm(1,False); leg(1,False)
    if pack:
        bx,by=chest[0]-13,chest[1]+11
        p.el(bx,by,8,12,'8e5630'); p.el(bx-1,by+4,6,6,'b07442'); p.ln([(bx-5,by+2),(bx+4,by+2)],1.2,'5a341e'); p.el(bx,by+3,1.3,1.3,'e8c468')
        p.el(bx+1,by-13,9,4.2,'a83a40'); p.ln([(bx-3,by-17),(bx-3,by-9)],1.4,'e8d8b0'); p.ln([(bx+4,by-17),(bx+4,by-9)],1.4,'e8d8b0')
        p.el(bx-8,by+7,2.5,4,'8aa0b0')
    leg(0,True)
    p.taper(H,chest,17,19,o['jac']); p.taper((H[0]-5,H[1]-1),(chest[0]-6,chest[1]+2),5,6,o['jd'])
    p.ln([(chest[0]+5,chest[1]-3),(H[0]+5,H[1]-3)],1.2,'e6d69a'); p.ln([(chest[0]-7,chest[1]-1),((chest[0]+H[0])/2+3,(chest[1]+H[1])/2+2)],2.6,'5c361f')
    p.ln([(H[0]-8,H[1]-1),(H[0]+9,H[1]-1)],4,'553220'); p.el(H[0]+5,H[1]-1,2,2,'f0c85a'); p.el((H[0]+chest[0])/2+4,(H[1]+chest[1])/2+5,3,2.4,o['jd'])
    if outfit=='ds': p.ln([(chest[0]-7,chest[1]-4),(chest[0]+8,chest[1]-3)],6,'d8553c')
    if outfit=='wi': p.ln([(chest[0]-7,chest[1]-4),(chest[0]+8,chest[1]-3)],6,'ece4d4'); p.ln([(chest[0]-6,chest[1]-2),(chest[0]-12,chest[1]+9+math.sin(pang*3)*2)],4,'3a8aa0')
    else: p.ln([(chest[0]-3,chest[1]-4),(chest[0]+2,chest[1]+1),(chest[0]+7,chest[1]-4)],2.4,'ece0c4')
    # head: long jaw, ear, big round eyes with small pupils
    x,y=hd
    p.ln([(chest[0],chest[1]-2),(x-1,y+6)],6,'c48a60')
    p.poly([(x-9,y-5),(x+7,y-8),(x+10,y),(x+9,y+7),(x+4,y+11),(x-3,y+10),(x-8,y+5)],'e0a272'); p.el(x,y-1,9.5,9,'e0a272')
    p.poly([(x-11,y+3),(x-12,y-7),(x-5,y-11),(x+7,y-11),(x+12,y-5),(x+7,y-6),(x+4,y-3),(x,y-6),(x-4,y-3),(x-5,y+4),(x-8,y+7)],'2a1c20')
    p.ln([(x-9,y-6),(x-4,y-8)],1,'584048')
    p.el(x-4.5,y+1,2.8,3.4,'d09064'); p.el(x-4.3,y+1.4,1.2,1.7,'a86a48')
    if blink: p.ln([(x+0,y),(x+4,y+.5)],1,'3a241c'); p.ln([(x+6,y),(x+9,y)],1,'3a241c')
    else:
        p.el(x+2.2,y,3,3.2,'fffaf2'); p.el(x+8,y-.3,2.4,3,'fffaf2'); p.el(x+3.4,y+.3,1.15,1.25,'201418'); p.el(x+9,y,1.1,1.2,'201418')
    p.ln([(x-.5,y-4.6),(x+4.5,y-4.9)],1.4,'2a1c20'); p.ln([(x+7,y-5),(x+10.5,y-4.2)],1.3,'2a1c20')
    p.poly([(x+7,y+1),(x+13.5,y+5),(x+7.5,y+6)],'d89264')
    if mouth: p.el(x+5,y+8,2.2,1.8,'6a2c2c')
    else: p.ln([(x+2.5,y+8),(x+5,y+8.8),(x+7.5,y+7.8)],.9,'8a4436')
    if outfit in('wi','ds'):
        hc,sc=('5a3c2c','d8c8b0') if outfit=='wi' else ('2c4a8c','eadfc4')
        p.poly([(x-12,y-7),(x-9,y-17),(x+3,y-20),(x+11,y-15),(x+13,y-7)],hc); p.ln([(x-11,y-7),(x+12,y-7)],5,sc); p.ln([(x-9,y-4),(x-10,y+7)],4,sc)
        if outfit=='ds': p.ln([(x-10,y+6),(x-16,y+12+math.sin(pang*3)*2),(x-22,y+9)],3.2,'d8553c')
    else:
        p.poly([(x-10,y-9),(x-7,y-16),(x,y-18),(x+7,y-16),(x+11,y-9)],'191720')
        p.ln([(x-10,y-9.5),(x+11,y-9.5)],1.8,'b83640')
        for dx in (-5,1,7):
            p.ln([(x+dx-1.8,y-12),(x+dx,y-15),(x+dx+1.2,y-13)],1.1,'f4f0e8'); p.el(x+dx-.5,y-12.2,.8,.8,'f4f0e8')
    h=arm(0,True)
    if prop=='axe':
        t=end(h,pang,22); b=end(h,pang+math.pi,5); p.ln([b,t],2.8,'9a6a3c')
        n=pang+math.pi/2; p.poly([end(t,pang,3),end(end(t,pang,5),n,10),end(end(t,pang,-8),n,10),end(t,pang,-4)],'b8c4cc'); p.ln([end(end(t,pang,5),n,10),end(end(t,pang,-8),n,10)],1.4,'eef6fa')
    if prop=='hammer':
        t=end(h,pang,13); p.ln([h,t],2.4,'a87444'); n=pang+math.pi/2; p.ln([end(t,n,-4),end(t,n,6)],5,'7c8690')
    if prop=='cup': p.poly([(h[0]-1,h[1]-5),(h[0]+6,h[1]-5),(h[0]+5,h[1]+2),(h[0],h[1]+2)],'ece6da'); p.ln([(h[0]-1,h[1]-3),(h[0]+6,h[1]-3)],1.2,'3a78b0')
    im=p.done()
    return im,(h[0],h[1])
def walk(ph,amp=.52,run=0.0,**k):
    legs=[];arms=[]
    for off in (0,math.pi):
        q=ph+off; legs.append((amp*math.sin(q)+run*.12, .12+max(0,math.cos(q))*(.85+run*.9)))
        arms.append((-amp*1.05*math.sin(q), .35+run*1.2+.2*math.sin(q)*-1))
    # keep the lower foot on the ground
    low=max(math.cos(t)*17+math.cos(t-n)*16 for t,n in legs)
    air=run*max(0,math.sin(ph*2))*3
    return hero(tuple(legs),tuple(arms),lean=.06+run*.2,hip=33-low-air,**k)[0]
def dog(ph=0,mode='trot',wag=0,tongue=True):
    p=P(96,72); fur,sh,br,w='ecd6aa','c4a47a','9c5c32','fbf0d8'
    gy=66
    def leg(x,y,a,b,c):
        k=end((x,y),a,11); f=end(k,a-b,11); p.taper((x,y),k,8,5,c); p.taper(k,f,5,4,c); p.el(f[0]+2,f[1]+.5,4,2.4,w if c==fur else sh)
    if mode=='trot':
        by=43-abs(math.sin(ph))*2.5
        def L(x,o,c): leg(x,by+2,.6*math.sin(ph+o),.1+max(0,math.cos(ph+o))*1.1,c)
        L(31,math.pi,sh); L(62,math.pi*1.7,sh)
        tx=22
        p.ln([(tx,by-3),(13,by-11),(13+wag*3,by-21),(21+wag*5,by-25)],7,fur); p.el(21+wag*5,by-25,4,4,w)
        p.el(45,by,23,11.5,fur); p.el(40,by-5,14,7,br); p.el(60,by+2,10,11,fur); p.el(63,by+6,6,7,w)
        for i in range(24,56,5): p.poly([(i,by+8),(i+5,by+8),(i+1,by+14+math.sin(i+ph)*1)],fur)
        hx,hy=72,by-17+math.sin(ph*2)*1
        p.taper((60,by-3),(hx,hy+3),17,13,fur)
        L(29,0,fur); L(64,math.pi*.7,fur)
    elif mode=='sit':
        p.ln([(32,62),(20,63),(14,57+wag*3)],7,fur)
        p.taper((38,56),(58,38),24,18,fur); p.el(36,57,13,10,br); p.el(43,63,11,4,fur); p.taper((60,40),(63,63),9,5,sh); p.taper((56,42),(57,64),10,6,fur); p.el(60,65,5,2.5,w); p.el(61,42,7,10,w)
        hx,hy=64,24
    else:
        p.ln([(22,60),(11,60),(8,53+wag*4)],7,fur)
        p.el(40,55-ph*.0,24,11+math.sin(ph)*.8,fur); p.el(34,50,13,7,br); p.el(32,60,11,6,sh)
        p.taper((55,62),(76,64),8,5,fur); p.el(78,64,4,2.5,w)
        hx,hy=66,43+math.sin(ph)*.6
    p.el(hx,hy,12,11,fur); p.el(hx+1,hy-5,8,5,br)
    p.taper((hx+5,hy+2),(hx+17,hy+4),11,7,w); p.el(hx+18,hy+1,3,2.6,'2a1a18')
    if tongue: p.taper((hx+10,hy+8),(hx+11,hy+13+math.sin(ph*2)*1.5),5,4,'e4687a')
    p.ln([(hx+8,hy+7),(hx+15,hy+7)],1,'6a3a30')
    p.el(hx+3,hy-3,3,3,'fffaf0'); p.el(hx+4,hy-2.8,1.5,1.6,'241410')
    fl=math.sin(ph*2)*2
    p.poly([(hx-5,hy-9),(hx-1,hy-6),(hx-4,hy+8+fl),(hx-11,hy+4+fl),(hx-10,hy-4)],br)
    p.ln([(hx-9,hy+9),(hx,hy+12)],3,'c43a3c'); p.el(hx-1,hy+14,2,2,'f0c85a')
    return p.done()
def kaklik(f,fly):
    p=P(56,48); g,gd,cr='929cae','646c82','e0bc90'
    if fly: p.poly([(26,24),(8,24-f*21),(16,24-f*18),(20,25-f*20),(36,23)],gd)
    p.poly([(15,26),(3,22),(5,29),(17,33)],'ac6238')
    p.el(27,27,14,9.5,g); p.el(31,31,11,6,cr); p.el(40,18,8,7.5,g); p.taper((33,25),(39,20),13,9,g)
    p.ln([(46,15),(37,15),(31,24),(37,29),(45,20)],1.8,'241c24')
    p.el(42,16,2.6,2.6,'fff4e0'); p.el(42.8,16,1.2,1.2,'1a1014'); p.el(42,16,3.6,3.6,'e0483a') if False else None
    p.poly([(47,16),(54,19),(46,21)],'e4483a')
    for x in (26,30,34): p.ln([(x+2,26),(x-1,34)],1.6,'4a3438'); p.ln([(x+3,27),(x,33)],.8,'f4e4c8')
    if fly:
        p.poly([(25,26),(10,26+f*17),(20,26+f*14),(37,25)],g); p.ln([(25,27),(12,26+f*15)],1,gd)
    else:
        p.el(23,25,10,5.5,gd); p.ln([(15,26),(30,27)],1,'4a5266')
        for x in (24,32): p.ln([(x,35),(x+1,43),(x+5,43)],2,'e0584a')
    return p.done()
def fish(seed,ph,sc=1.0):
    r=random.Random(seed); p=P(44,24)
    back,belly,fin=r.choice([('4c6a54','c8d4a8','c87a3a'),('5a5a84','d0cce0','d86a7a'),('7a5a38','e8cc90','b84830'),('3c5c70','b4dce0','e0a83c'),('687040','e4e098','d85830')])
    L=r.uniform(11,15); hh=r.uniform(4.5,7); w=math.sin(ph)*3.5
    p.poly([(22-L+3,12),(22-L-6,6+w),(22-L-3,12+w),(22-L-6,18+w)],fin)
    p.poly([(20,12-hh),(14,12-hh-4),(27,12-hh+1)],fin); p.el(22,12,L,hh,back); p.el(23,14,L*.85,hh*.55,belly)
    p.poly([(23,15),(18,20+w*.4),(27,16)],fin)
    for _ in range(9): p.el(r.uniform(15,27),r.uniform(12-hh*.6,12),.8,.8,'201c28')
    p.el(22+L*.62,10.5,2.2,2.2,'fffbe8'); p.el(22+L*.67,10.5,1,1,'141018'); p.ln([(22+L*.35,8),(22+L*.3,15)],.8,fin)
    im=p.done()
    return im if sc==1 else im.resize((int(44*sc),int(24*sc)),Image.NEAREST)
def ibex(t):
    p=P(90,86); c,d,l='a8825c','74563e','e4d4b4'
    for x,cc in ((30,d),(56,d),(24,c),(62,c)): p.taper((x,52),(x+2,64),9,5,cc); p.taper((x+2,64),(x+1,78),5,3.5,cc); p.el(x+2,79,3,2,'2c2020')
    p.el(43,48,24,13,c); p.el(43,55,17,6,l); p.ln([(22,40),(15,35+math.sin(t*5)*2)],5,d)
    turn=math.sin(t*1.4); hx,hy=70,26+turn*2
    p.taper((58,45),(hx,hy+4),17,10,c); p.el(hx,hy,9,8,c); p.taper((hx+3,hy+2),(hx+14,hy+8),9,5,'c8a880'); p.el(hx+15,hy+8,2.4,2.2,'2c2020')
    for dx,col in ((-3,'5a4a40'),(2,'8a7660')):
        pts=[(hx+dx,hy-6),(hx+dx-3,hy-16),(hx+dx-11,hy-22),(hx+dx-21,hy-19),(hx+dx-25,hy-11)]
        p.ln(pts,4,col)
        for q in pts[1:4]: p.el(q[0],q[1],2.6,1.4,'3c302a')
    p.el(hx+2,hy-2,2.4,2.4,'fff6e0'); p.el(hx+2.8,hy-2,1.2,1.2,'1c1010'); p.poly([(hx-5,hy-3),(hx-14,hy+1),(hx-5,hy+3)],d)
    p.taper((hx+8,hy+10),(hx+6,hy+18+turn),4,1,'4a3a30')
    return p.done()
