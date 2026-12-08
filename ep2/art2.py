"""Episode 2 world — «Номаи шаҳри хомӯш». A different planet from episode 1: sand, salt, ochre ruins, indigo nights.
Everything is painted here in code (pixel art on a 480x270 grid); creatures use the same P rig as the first episode."""
import os,sys,math,random
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[_R+'/art']
import numpy as np
from PIL import Image,ImageDraw
from rig import P,end
from art import rgb,outline
def C(h,a=255): return rgb(h)+(a,)
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
BAYER=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0
def smooth_noise(n,seed,step=40,amp=1.0):
    r=np.random.default_rng(seed); k=n//step+3; v=r.uniform(-1,1,k); xs=np.arange(n)/step
    i=xs.astype(int); f=xs-i; f=f*f*(3-2*f); return (v[i]*(1-f)+v[i+1]*f)*amp
# ---------------- sky ----------------
SKY_NIGHT=['0f1238','1a1c52','2c2a6c','4a3a82']
SKY_DAWN=['2a2870','5a3a86','a8508c','e8708a','f8a078','fdd096','fff0c0']
def sky(w=480,h=270,mix=0.0,seed=3,t=0.0,moon=(350,66),sun=None):
    """mix 0 = deep night, 1 = full dawn"""
    stops=[rgb(c) for c in (SKY_NIGHT if mix<.5 else SKY_DAWN)]
    # blend two palettes row by row
    n=np.array([rgb(c) for c in ['0f1238','1a1c52','2c2a6c','4a3a82','5a3a86','7a4690','8a4a8a']],float)
    d=np.array([rgb(c) for c in SKY_DAWN],float)
    rows=np.linspace(0,1,h)*(len(n)-1); i=rows.astype(int).clip(0,len(n)-2); f=rows-i
    nn=n[i]*(1-f[:,None])+n[i+1]*f[:,None]
    rows2=np.linspace(0,1,h)**1.25*(len(d)-1); j=rows2.astype(int).clip(0,len(d)-2); g=rows2-j
    dd=d[j]*(1-g[:,None])+d[j+1]*g[:,None]
    col=nn*(1-mix)+dd*mix
    yy,xx=np.mgrid[0:h,0:w]; th=BAYER[yy%4,xx%4]
    q=(col[:,None,:]+((th-.5)*14)[...,None]).clip(0,255)
    q=(q//12)*12+6
    a=np.dstack([q,np.full((h,w),255.)]).astype(np.uint8); im=Image.fromarray(a); dr=ImageDraw.Draw(im)
    r=random.Random(seed)
    for _ in range(90):
        x,y=r.randrange(w),r.randrange(int(h*.62)); b=.5+.5*math.sin(t*1.7+_)
        v=int((150+105*b)*(1-mix*.85))
        if v>40: dr.point((x,y),fill=(v,v,min(255,v+30),255))
    for k in range(7):
        x,y=r.randrange(w),r.randrange(int(h*.4))
        s=int(1+ (math.sin(t*2+k)>.7)); v=int(255*(1-mix))
        if v>60:
            dr.line([x-s,y,x+s,y],fill=(v,v,v,255)); dr.line([x,y-s,x,y+s],fill=(v,v,v,255))
    if moon:
        mx,my=moon; R=24
        for rr,a_ in ((60,10),(46,16),(36,26)):
            g=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(g).ellipse([mx-rr,my-rr,mx+rr,my+rr],fill=(255,236,190,int(a_*(1-mix*.6))))
            im.alpha_composite(g)
        dr=ImageDraw.Draw(im); dr.ellipse([mx-R,my-R,mx+R,my+R],fill=C('fff2d0')); 
        for cx_,cy_,cr in ((-8,-6,6),(7,5,8),(-4,10,4),(10,-9,3)): dr.ellipse([mx+cx_-cr,my+cy_-cr,mx+cx_+cr,my+cy_+cr],fill=C('ecd8a8'))
        dr.ellipse([mx-R,my-R,mx+R,my+R],outline=C('fff8e0'))
    if sun:
        sx,sy=sun
        for rr,a_ in ((70,16),(48,26),(32,50)):
            g=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(g).ellipse([sx-rr,sy-rr,sx+rr,sy+rr],fill=(255,210,130,a_)); im.alpha_composite(g)
        ImageDraw.Draw(im).ellipse([sx-14,sy-14,sx+14,sy+14],fill=C('fff4c8'))
    return im
# ---------------- dunes ----------------
def dunes(w,base,amp,seed,top,shade,deep,h=270,ripple=True,crest='fff0c8'):
    """a rolling dune ridge: lit left faces, shaded right faces, hard wind crest, wind ripples"""
    n=smooth_noise(w+8,seed,90,1.0)+smooth_noise(w+8,seed+1,37,.45)+smooth_noise(w+8,seed+2,13,.12)
    ys=base+n*amp
    yy=np.arange(h)[:,None]; m=yy>=ys[None,:w]
    k=np.ones(9)/9; sm=np.convolve(ys,k,mode='same'); slope=np.gradient(sm)[:w]
    a=np.zeros((h,w,4),np.uint8); T=np.array(rgb(top),float); S=np.array(rgb(shade),float); Dp=np.array(rgb(deep),float)
    depth=np.clip((yy-ys[None,:w])/(h*.35),0,1)
    xx=np.arange(w)[None,:]; th=BAYER[yy%4,xx%4]
    # light comes from the left: faces that tilt down to the right are lit, the others sit in shade; the transition is dithered
    wedge=np.clip(slope[None,:]*95,0,70)+ (th-.5)*5
    shade_mask=((yy-ys[None,:w])<wedge)&(slope[None,:]>.03)
    shade_mask=shade_mask[...,None]
    base_c=np.where(shade_mask,S[None,None,:],T[None,None,:])
    col=base_c*(1-depth[...,None]*.55)+Dp[None,None,:]*depth[...,None]*.55
    r=np.random.default_rng(seed); col+=r.integers(-4,5,(h,w))[...,None]
    if ripple:
        wave=np.sin((yy*1.9+xx*.35)+np.sin(xx*.05)*3)
        col+=(wave>.78)[...,None]*np.array([10,6,2])-(wave<-.85)[...,None]*np.array([8,6,4])
    col=(col//6)*6+3
    a[...,:3]=col.clip(0,255); a[...,3]=m*255
    im=Image.fromarray(a).copy(); px=im.load()
    for x in range(w):
        y=int(ys[x])
        if 0<=y<h-1 and slope[x]<.25: px[x,y]=C(crest)
    return im,ys
# ---------------- the silent city ----------------
def city(w,base,seed,body,roof,shade,lit=0.4,scale=1.0,h=270,haze=None):
    r=random.Random(seed); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    x=-10
    towers=[]
    while x<w:
        kind=r.choices(['block','dome','tower','gate','wall'],[5,3,2,.4,3])[0]
        bw=int(r.randint(18,46)*scale); bh=int(r.randint(14,40)*scale)
        if kind=='wall': bh=int(10*scale); bw=int(r.randint(30,70)*scale)
        top=base-bh
        d.rectangle([x,top,x+bw,base+30],fill=C(body)); d.rectangle([x+bw*.62,top,x+bw,base+30],fill=C(shade))
        d.line([x,top,x+bw,top],fill=C(roof))
        if kind=='dome':
            rr=bw*.42; cx=x+bw*.5; d.pieslice([cx-rr,top-rr*1.15,cx+rr,top+rr*.85],180,360,fill=C(roof)); d.pieslice([cx-rr*.25,top-rr*1.15,cx+rr*.55,top],200,300,fill=C(body)); d.line([cx,top-rr*1.15,cx,top-rr*1.15-5*scale],fill=C(roof)); 
        if kind=='tower':
            tw=int(7*scale); tx=x+bw*.5; th=int(r.randint(40,84)*scale)
            d.rectangle([tx-tw/2,base-th,tx+tw/2,base+30],fill=C(body)); d.rectangle([tx+tw*.1,base-th,tx+tw/2,base+30],fill=C(shade))
            d.rectangle([tx-tw*.8,base-th-3,tx+tw*.8,base-th],fill=C(roof)); d.polygon([(tx-tw*.7,base-th-3),(tx,base-th-3-13*scale),(tx+tw*.7,base-th-3)],fill=C(roof))
            towers.append((tx,base-th))
        if kind=='gate':
            gw=bw*.5; cx=x+bw*.5; d.rectangle([cx-gw/2,base-bh*.7,cx+gw/2,base+30],fill=C('0e0c1c')); d.pieslice([cx-gw/2,base-bh*.7-gw/2,cx+gw/2,base-bh*.7+gw/2],180,360,fill=C('0e0c1c'))
        # windows
        if kind in('block','dome','tower'):
            for wy in range(int(top+5*scale),int(base-3),int(8*scale)):
                for wx in range(int(x+4*scale),int(x+bw-4*scale),int(9*scale)):
                    if r.random()<.55:
                        on=r.random()<lit
                        d.rectangle([wx,wy,wx+2*scale,wy+3*scale],fill=C('ffc860') if on else C('1a1830'))
        x+=bw+r.randint(-3,5)
    if haze:
        a=np.array(im).astype(float); m=a[...,3]>0; a[...,:3][m]=a[...,:3][m]*(1-haze[1])+np.array(rgb(haze[0]))*haze[1]; im=Image.fromarray(a.astype(np.uint8))
    return im,towers
# ---------------- foreground sand ----------------
def sand(w,top,seed,col='c8985a',dark='8c5c3c',light='e8bc80',h=270):
    ys=top+smooth_noise(w,seed,60,5)+smooth_noise(w,seed+1,17,1.5)
    yy=np.arange(h)[:,None]; m=yy>=ys[None,:]
    r=np.random.default_rng(seed); n=r.integers(-7,8,(h,w))
    xx=np.arange(w)[None,:]
    wave=np.sin(yy*1.4+np.sin(xx*.06)*4+xx*.05)
    base=np.array(rgb(col),float)[None,None,:]+n[...,None]+(wave>.55)[...,None]*np.array([14,10,4])-(wave<-.75)[...,None]*np.array([12,10,6])
    depth=np.clip((yy-ys[None,:])/60,0,1)[...,None]
    base=base*(1-depth*.3)+np.array(rgb(dark))[None,None,:]*depth*.3
    base=(base//6)*6+3
    a=np.dstack([base.clip(0,255),m*255]).astype(np.uint8); im=Image.fromarray(a).copy()
    px=im.load()
    for x in range(w):
        y=int(ys[x]); 
        if 0<=y<h: px[x,y]=C(light)
    return im,ys
# ---------------- props ----------------
def pebble_field(im,ys,seed,n):
    d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(n):
        x=r.randrange(im.width); y=ys[x]+r.uniform(4,60); s=r.uniform(1.5,5)
        d.ellipse([x-s,y-s*.5,x+s,y+s*.5],fill=C('6c4a44')); d.ellipse([x-s,y-s*.5,x+s*.4,y],fill=C('a8806c'))
def dead_tree(x,y,h,seed):
    im=Image.new('RGBA',(int(h*1.4),int(h*1.2)),(0,0,0,0)); d=ImageDraw.Draw(im); r=random.Random(seed)
    def br(px,py,ang,l,w,dep):
        if dep>3 or l<3: return
        ex,ey=px+math.cos(ang)*l,py-math.sin(ang)*l; d.line([px,py,ex,ey],fill=C('3a2830'),width=max(1,int(w)))
        d.line([px-1,py,ex-1,ey],fill=C('5a4048'),width=1)
        for s in (-1,1): br(ex,ey,ang+s*r.uniform(.4,.9),l*r.uniform(.55,.75),w*.65,dep+1)
    br(im.width/2,im.height-1,math.pi/2+r.uniform(-.15,.15),h*.45,3,0); return im
def bone_arch(h=40):
    im=Image.new('RGBA',(h*2,h+8),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.arc([2,2,h*2-3,h*2-2],180,360,fill=C('e8dcc0'),width=3); d.arc([5,5,h*2-6,h*2-5],180,360,fill=C('b8a88c'),width=1); return im
# ---------------- creatures ----------------
def camel(ph=0.0,mode='walk',blink=False):
    p=P(130,110); fur,sh,dk,cl='c89a58','9c6e3c','6a4426','2f6a8a'
    gy=100; bob=math.sin(ph*2)*1.2 if mode=='walk' else 0
    by=62+bob
    def leg(x,off,c):
        a=.5*math.sin(ph+off) if mode=='walk' else 0; k=end((x,by+10),a,17); f=end(k,a*.4-(.3*max(0,math.cos(ph+off)) if mode=='walk' else 0),17)
        p.taper((x,by+10),k,8,5.5,c); p.taper(k,f,5.5,4,c); p.el(f[0]+1,f[1]+2,5,2.4,dk)
    leg(34,math.pi,sh); leg(86,math.pi*1.5,sh)
    p.ln([(22,by-1),(14,by+8),(12,by+22)],2,dk); p.el(11,by+24,2.5,3,dk)
    p.el(60,by,34,15,fur); p.el(40,by-17,10,13,fur); p.el(40,by-24,6,6,'d8ac6c'); p.el(80,by-12,8,11,fur)    # body + two humps
    p.poly([(36,by-14),(82,by-12),(86,by+6),(32,by+8)],cl); p.poly([(40,by-10),(78,by-9),(80,by+0),(38,by+2)],'d8b048')
    for x in range(40,80,6): p.ln([(x,by-9),(x+3,by+1)],1.2,'b8341c')
    for x in (36,50,64,80): p.ln([(x,by+8),(x+1,by+16)],1.4,'c8483c'); p.el(x+1,by+17,1.8,2,'f0c860')
    nk=end((96,by-8),-.2,26+math.sin(ph*2)*1.2)
    p.taper((92,by-4),(104,by-26),13,8,fur); hx,hy=108,by-33+math.sin(ph*2)*1.5
    p.el(hx,hy,9,7,fur); p.taper((hx+3,hy+1),(hx+13,hy+5),9,6,'d8ac6c'); p.el(hx+14,hy+5,3.4,2.4,'4a3028')
    p.el(hx-1,hy-7,3,4,sh); p.el(hx+3,hy-2.5,2.2,2.2,'fff8e8'); p.el(hx+3.5,hy-2.3,1.1,1.2,'1c1014') if not blink else p.ln([(hx+1,hy-2),(hx+5,hy-2)],1,'2a1a18')
    p.ln([(hx-5,hy+4),(hx+10,hy+9)],2,cl); p.el(hx+9,hy+11,2,2.4,'f0c860')
    leg(48,0,fur); leg(100,math.pi*.5,fur)
    return p.done()
def owl(flap=0.0,fly=False):
    p=P(60,50); g,gd,cr='9a8c9c','5c4c64','e8d8c0'
    if fly:
        p.poly([(28,26),(2,24-flap*20),(14,26-flap*14),(22,30)],gd); p.poly([(32,26),(58,24-flap*20),(46,26-flap*14),(38,30)],gd)
    p.el(30,28,11,13,g); p.el(30,32,7,8,cr)
    for y in (27,31,35): p.ln([(26,y),(30,y+2),(34,y)],1,gd)
    p.el(30,15,10,9,g); p.poly([(21,10),(23,3),(27,8)],gd); p.poly([(39,10),(37,3),(33,8)],gd)
    for sx in (-1,1): p.el(30+sx*4.4,15,4.4,4.4,'ffe8a0'); p.el(30+sx*4.4,15,1.8,2.4,'1a1018'); p.ln([(30+sx*8,13),(30+sx*1.5,18)],0,'1a1018') if False else None
    p.poly([(28.5,17),(31.5,17),(30,21)],'d89c3c')
    if not fly:
        for x in (26,34): p.ln([(x,39),(x,44)],2,'d89c3c')
    return p.done()
def fennec(ph=0.0,mode='sit',blink=False):
    p=P(76,56); fur,w,dk='e8c08c','fff0d8','a8743c'
    if mode=='sit':
        p.ln([(22,46),(10,48),(6,40+math.sin(ph)*2)],6,fur); p.el(6,38+math.sin(ph)*2,2.5,2.5,dk)
        p.taper((30,44),(40,28),22,15,fur); p.el(34,46,11,8,fur); p.taper((42,30),(44,47),8,5,fur); p.el(44,48,5,2,w)
        hx,hy=42,22
    else:
        by=38; 
        def L(x,o,c): a=.6*math.sin(ph+o); k=end((x,by+4),a,8); f=end(k,a-.2,8); p.taper((x,by+4),k,5,3.5,c); p.taper(k,f,3.5,2.8,c)
        L(22,math.pi,dk); L(50,math.pi*1.7,dk); p.ln([(15,by-1),(5,by+5),(3,by+13)],6,fur); p.el(46,by,20,8,fur); p.el(40,by+3,12,5,w); L(24,0,fur); L(52,math.pi*.7,fur); hx,hy=62,by-8
    p.el(hx,hy,9,8,fur); p.taper((hx+4,hy+2),(hx+13,hy+4),8,5,w); p.el(hx+14,hy+4,2.5,2,'2a1a18')
    p.poly([(hx-7,hy-5),(hx-9,hy-22),(hx-1,hy-8)],fur); p.poly([(hx-5,hy-8),(hx-7,hy-19),(hx-2,hy-9)],'f0a8a0')
    p.poly([(hx+1,hy-7),(hx+5,hy-22),(hx+8,hy-4)],fur); p.poly([(hx+3,hy-8),(hx+5,hy-19),(hx+6,hy-5)],'f0a8a0')
    p.el(hx+3,hy-1,2.6,2.8,'20141c'); p.el(hx+3.6,hy-1.6,.9,.9,'ffffff')
    return p.done()
def stone_folk(kind=0,mouth=True,t=0.0):
    """a citizen of the silent city: frozen mid-song, sand-grey, mouth open, one hand raised"""
    p=P(50,80); skin,rb,dk='c8b494','a09074','6c5e4c'
    rb2=('7a8cb8','b88c6c','8c9c7c')[kind%3]
    p.taper((25,46),(25,68),18,20,rb2); p.taper((19,66),(18,78),7,6,dk); p.taper((31,66),(32,78),7,6,dk)
    p.el(25,40,10,12,rb2); sw=math.sin(t*1.2)*.6
    p.taper((33,34),(40,22+sw),6,5,rb2); p.el(41,20+sw,3,3,skin); p.taper((17,34),(13,48),6,5,rb2); p.el(12,50,3,3,skin)
    p.el(25,24,8,9,skin); 
    p.poly([(17,22),(18,12),(25,9),(32,12),(33,22),(30,18),(20,18)],('3a3040','5a4a3c','2c3c4c')[kind%3])
    p.el(21.5,24,1.4,1.7,'3a3038'); p.el(28.5,24,1.4,1.7,'3a3038')
    if mouth: p.el(25,30,2.4,3.2,'2a1a22')
    return p.done()
