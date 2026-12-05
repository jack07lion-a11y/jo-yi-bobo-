# hi-res (960x540) painterly pixel backgrounds
import numpy as np, math, random
from PIL import Image, ImageDraw
VW,VH=960,540
def rgb(h): return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)
def T(h,a=255): return tuple(int(v) for v in rgb(h))+(a,)
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16-.47
def dith(h,w): return np.tile(BAY,(h//4+1,w//4+1))[:h,:w]
def vnoise(rng,h,w,sx,sy):
    g=rng.random((int(h/sy)+3,int(w/sx)+3)).astype(np.float32)
    ys=np.arange(h)/sy; xs=np.arange(w)/sx; y0=ys.astype(int); x0=xs.astype(int)
    fy=(ys-y0)[:,None]; fx=(xs-x0)[None,:]; fy=fy*fy*(3-2*fy); fx=fx*fx*(3-2*fx)
    a=g[y0][:,x0]; b=g[y0][:,x0+1]; c=g[y0+1][:,x0]; d=g[y0+1][:,x0+1]
    return (a*(1-fx)+b*fx)*(1-fy)+(c*(1-fx)+d*fx)*fy
def fbm(seed,h,w,sx,sy,oct=4,ridged=False,gain=.55):
    rng=np.random.default_rng(seed); out=0; amp=1; tot=0
    for i in range(oct):
        n=vnoise(rng,h,w,max(1.2,sx/2**i),max(1.2,sy/2**i))
        if ridged: n=1-np.abs(n*2-1)
        out=out+n*amp; tot+=amp; amp*=gain
    return out/tot
def ramp(cols,v,w,h,k=1.0):
    pal=np.stack([rgb(c) for c in cols]); n=len(cols)-1
    i=np.clip(np.floor(v*n+.5+dith(h,w)*k),0,n).astype(int)
    return pal[i]
def img(rgbarr,mask):
    a=np.zeros(mask.shape+(4,),np.uint8); a[...,:3]=np.clip(rgbarr,0,255); a[...,3]=mask*255; a[~mask]=0
    return Image.fromarray(a)
def sky(stops,w=VW,h=VH,seed=1,wisps=None):
    v=np.arange(h)[:,None]/h+dith(h,w)/46
    v=np.round(np.clip(v,0,1)*44)/44
    a=np.stack([np.interp(v,[s[0] for s in stops],[rgb(s[1])[c] for s in stops]) for c in range(3)],-1)
    if wisps:
        n=fbm(seed,h,w,190,13,4); fade=np.clip(1-np.abs(np.arange(h)-h*.27)/(h*.3),0,1)[:,None]
        t=np.clip((n-.54)*3.2,0,1)*fade; t=np.clip(np.round(t*5+dith(h,w))/5,0,1)[...,None]
        a=a*(1-t*.75)+rgb(wisps)*t*.75
    return Image.fromarray(a.astype(np.uint8)).convert('RGBA')
def cloud(seed,w,h,cols):  # cols: shadow..light
    r=random.Random(seed); yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    dens=np.zeros((h,w),np.float32); lit=np.zeros((h,w),np.float32); base=h*.76
    blobs=[]
    for i in range(r.randint(16,26)):
        x=r.gauss(w*.5,w*.19); rr=h*r.uniform(.12,.34)*max(.3,1-abs(x-w*.5)/(w*.52)); blobs.append((x,base-rr*r.uniform(.25,1.05),rr))
    for x,y,rr in sorted(blobs,key=lambda b:-b[1]):
        nx=(xx-x)/(rr*1.45); ny=(yy-y)/rr; d=nx*nx+ny*ny; m=d<1
        z=np.sqrt(np.clip(1-d,0,1))
        l=np.clip(.52-ny*.42-nx*.2+z*.16,0,1)
        lit[m]=l[m]; dens[m]=1
    n=fbm(seed+7,h,w,22,14,4)
    lit=np.clip(lit+(n-.5)*.42-np.clip((yy-base+h*.2)/(h*.34),0,1)*.45,0,1)
    sx=np.clip((xx+(n-.5)*22).astype(int),0,w-1); sy=np.clip((yy+(fbm(seed+9,h,w,13,10,3)-.5)*16).astype(int),0,h-1)
    m=(dens[sy,sx]>0)&(yy<base+(fbm(seed+11,h,w,30,6,3)-.5)*12)
    return img(ramp(cols,lit[sy,sx],w,h,.8),m)
def mountain(seed,w,base,amp,cols,snow=None,haze=None,hazek=.8,sharp=1.0,snowline=.45,veg=None,peaks=None):
    h=VH; r=random.Random(seed)
    xs=np.arange(w)
    prof=np.zeros(w)
    npk=max(3,w//230)
    if peaks is None:
        peaks=[((i+r.uniform(.15,.85))*w/npk,r.uniform(.45,1.0),r.uniform(120,260),r.uniform(120,260),1.15*sharp) for i in range(npk)]
    for px,ph,wl,wr,pw in peaks:
        d=np.where(xs<px,(px-xs)/wl,(xs-px)/wr); prof=np.maximum(prof,ph*np.clip(1-d,0,1)**pw)
        for _ in range(3):   # shoulders and sub-summits
            side=r.choice((-1,1)); q=r.uniform(.22,.7); sx=px+side*q*(wl if side<0 else wr); sh=ph*(1-q)**pw+r.uniform(.03,.1)
            d=np.abs(xs-sx)/r.uniform(26,70); prof=np.maximum(prof,sh*np.clip(1-d,0,1)**.9)
    rn=fbm(seed+1,1,w,70,1,6,gain=.52)[0]-.5
    y=base-amp*(prof*1.25+rn*.55)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    mask=yy>=y[None,:]
    depth=yy-y[None,:]
    # 3d relief: ridges running down from the crest
    warp=(fbm(seed+2,h,w,90,90,4)-.5)*120
    sk=np.clip((xx+warp+(yy*.55)*np.sign(np.sin(xx/97+seed))).astype(int),0,w-1)
    rel=fbm(seed+3,h,w,62,150,5,ridged=True,gain=.6)
    rel=rel[yy.astype(int),sk]*1.0+fbm(seed+4,h,w,16,22,4,ridged=True)*.45-prof[None,:]*0
    rel+=(np.clip(1-depth/(amp*1.2),0,1))*prof[None,:]*.1
    gx=np.gradient(rel,axis=1); gy=np.gradient(rel,axis=0)
    gx=(gx+np.roll(gx,1,1)+np.roll(gx,1,0))/3
    slope=np.gradient(np.convolve(y,np.ones(25)/25,'same'))
    big=np.clip(-slope[sk]*.55,-.28,.28)          # whole face toward / away from the sun
    lit=np.clip(.46+gx*7.5+gy*2.2+big,0,1)
    st=fbm(seed+12,h,w,120,5,3); sy=np.clip((yy+(xx*.23*(1 if seed%2 else -1))+(fbm(seed+13,h,w,70,30,3)-.5)*40).astype(int)%h,0,h-1)
    lit=np.clip(lit+(st[sy,xx.astype(int)]-.5)*.34,0,1)     # tilted rock strata
    col=ramp(cols,lit,w,h,.55)
    if snow:
        sn=fbm(seed+5,h,w,34,20,4)
        alt=(base-amp*snowline)-yy
        sm=(alt+(sn-.5)*80+(rel-np.mean(rel))*(-70)>0)&mask
        sm|=mask&(depth<5+sn*9)&(y[None,:]<base-amp*(snowline+.1))
        col=np.where(sm[...,None],ramp(snow,np.clip(lit*1.15,0,1),w,h,.55),col)
    if veg:
        vn=fbm(seed+6,h,w,40,16,5); vm=(vn+np.clip((yy-base+amp*.55)/amp,-.4,.7)*.55>.66)&mask
        sp=fbm(seed+8,h,w,3,4,2)
        col=np.where(vm[...,None],ramp(veg,np.clip(sp*1.5-.25+(lit-.5)*.5,0,1),w,h,.9),col)
    col=np.where(((depth<2)&mask)[...,None],ramp(snow or cols,np.clip(lit+.3,0,1),w,h,.3),col)
    if haze:
        t=np.clip((yy-(base-amp*.75))/(amp*.95),0,1)*hazek
        t=t+(fbm(seed+10,h,w,150,26,3)-.5)*.35*(t>0)
        t=np.clip(np.round(np.clip(t,0,1)*12+dith(h,w))/12,0,1)[...,None]
        col=col*(1-t)+rgb(haze)*t
    return img(col,mask)

# ---------- vegetation ----------
def clumps(cols,seed,n=14,size=(9,16)):
    out=[]; r=random.Random(seed); rg=[T(c) for c in cols]
    for k in range(n):
        R=r.randint(*size); W=R*3; H=int(R*2.4); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        for i in range(int(R*R*.62)):
            a=r.uniform(0,6.283); q=r.random()**.55
            x=W/2+math.cos(a)*q*R*1.25; y=H/2+math.sin(a)*q*R*.82
            l=.5-(y-H/2)/(R*1.5)-(x-W/2)/(R*4.5)+r.uniform(-.2,.2)
            c=rg[max(0,min(len(rg)-1,int(l*len(rg))))]
            an=r.uniform(-1,1)+(.6 if x>W/2 else 2.5); s=r.uniform(2,4.2)
            dx,dy=math.cos(an)*s,math.sin(an)*s*.7
            d.polygon([(x-dx,y-dy),(x-dy*.5,y+dx*.5),(x+dx,y+dy),(x+dy*.5,y-dx*.5)],fill=c)
        out.append(im)
    return out
def paste(im,s,x,y): 
    x=int(x-s.width/2); y=int(y-s.height/2)
    if x<im.width and y<im.height and x+s.width>0 and y+s.height>0:
        im.alpha_composite(s,(max(x,0),max(y,0)),(max(-x,0),max(-y,0),min(s.width,im.width-x),min(s.height,im.height-y)))
_C={}
def CL(cols,small=False):
    k=(tuple(cols),small)
    if k not in _C: _C[k]=clumps(cols,len(_C)+5,14,(3,6) if small else (9,15))
    return _C[k]
PAL=dict(
 gold=['6a3a18','95561a','c47a1e','e8a428','fbd250','ffee96'], rust=['4a1e18','7c2e1c','ac461f','d66a26','f09a3c','ffc872'],
 lime=['38481c','58681e','808c24','acae2e','d6d04a','f4ec86'], green=['14282a','1e3c30','2e5636','48723c','6e9244','a0b858'],
 olive=['2a3420','404c24','5c6828','7e8a30','a8ac42','d0cc68'], teal=['102430','173642','214c50','2f645a','4a8066','76a278'],
 dusk=['0a0e24','11163a','1a2248','283058','3a4470','565e8e'], rain=['0e1c22','172c30','24403e','36564a','507056','769068'],
 pine=['0e2028','16322e','224834','35603a','547c40','82a050'])
def broadleaf(im,r,x,y,h,pal,trunk=True,birch=False,small=False):
    d=ImageDraw.Draw(im); lean=r.uniform(-.12,.12); tw=max(2,h*(.035 if birch else .075))
    top=(x+lean*h,y-h*.82)
    bc=('e8e0d0','b0a49c','3c302c') if birch else ('5c4030','3c2a22','261a18')
    if trunk:
        pts=[(x+lean*h*t+math.sin(t*5+x)*h*.012,y-h*.82*t) for t in [i/8 for i in range(9)]]
        for i,(a,b) in enumerate(zip(pts,pts[1:])):
            wd=max(1,tw*(1-i/10)); d.line([a,b],fill=T(bc[0]),width=int(wd)+1); d.line([(a[0]+wd*.35,a[1]),(b[0]+wd*.35,b[1])],fill=T(bc[1]),width=max(1,int(wd*.4)))
        for _ in range(int(h/7) if birch else int(h/12)):
            t=r.random(); px=x+lean*h*t; py=y-h*.82*t; wd=tw*(1-t*.7)
            d.line([(px-wd*.5,py),(px+r.uniform(-.2,.5)*wd,py+r.uniform(-1,1))],fill=T(bc[2]),width=1 if h<150 else 2)
        if not birch:
            for s in (-1,1): d.line([(x,y-3),(x+s*tw*1.2,y+2)],fill=T(bc[1]),width=max(1,int(tw*.4)))
    cl=CL(PAL[pal],small)
    cx,cy=x+lean*h*.75,y-h*.68; rx=h*r.uniform(.22,.36); ry=h*r.uniform(.26,.34)
    tips=[]
    for i in range(r.randint(6,9)):
        a=r.uniform(0,6.283); q=r.random()**.5; tips.append((cx+math.cos(a)*q*rx,cy+math.sin(a)*q*ry))
    for tx,ty in tips:
        if trunk: d.line([(x+lean*h*.55,y-h*.5),((x+tx)/2+lean*h*.2,(y-h*.55+ty)/2),(tx,ty)],fill=T(bc[1]),width=max(1,int(tw*.28)))
    for tx,ty in sorted(tips,key=lambda p:-p[1]):
        for _ in range(max(2,int(h/(13 if small else 21)))):
            paste(im,r.choice(cl),tx+r.gauss(0,h*.055),ty+r.gauss(0,h*.04))
def conifer(im,r,x,y,h,pal,snow=False,juniper=False):
    d=ImageDraw.Draw(im); rg=[T(c) for c in PAL[pal]]; lean=r.uniform(-.05,.05)
    d.line([(x,y),(x+lean*h,y-h*.9)],fill=T('3a2820'),width=max(1,int(h*.035)))
    n=max(5,int(h/(5.5 if juniper else 8))); wid=h*r.uniform(.16,.25)*(1.1 if juniper else 1)
    for i in range(n):
        t=i/n; cy=y-h*.1-t*h*.88; w=wid*(1-t**1.15*.92)*r.uniform(.78,1.18); cx=x+lean*h*t
        for side in (-1,1):
            L=w*r.uniform(.75,1.2); droop=L*(-.1 if juniper else r.uniform(.2,.42))
            for k in range(int(L*(1.5 if juniper else 1.15))+2):
                u=r.random(); bx=cx+side*L*u; by=cy+droop*u*u-math.sin(u*3.14)*L*.12+r.uniform(-1,1)
                tone=(1.5 if side<0 else .5)+u*1.6+r.uniform(-.8,1.2)
                s=r.uniform(.4,1)*max(2,h*.04)
                d.line([(bx,by),(bx+side*r.uniform(0,s),by+r.uniform(.4,1.25)*s)],fill=rg[max(0,min(5,int(tone)))],width=1 if h<90 else 2)
                if r.random()<.45: d.line([(bx,by),(bx-side*s*.3,by+s*.6)],fill=rg[max(0,int(tone)-2)],width=1 if h<90 else 2)
            d.line([(cx,cy-2),(cx+side*L*.8,cy+droop*.55-2)],fill=rg[1],width=max(1,int(h/60)))
            if snow:
                pts=[(cx,cy-h*.045),(cx+side*L*.45,cy+droop*.15-h*.025),(cx+side*L*.92,cy+droop*.75-1),(cx+side*L*.5,cy+droop*.3+1),(cx,cy)]
                d.polygon(pts,fill=T('e4ecfc' if side<0 else 'b8c6e8'))
                d.line(pts[:3],fill=T('ffffff'),width=1)
    d.polygon([(x+lean*h-2,y-h*.94),(x+lean*h,y-h*1.04),(x+lean*h+2,y-h*.94)],fill=T('f4f8ff') if snow else rg[3])
def rock(im,r,x,y,w,h,cols,moss=None,snow=False):
    W=int(w)+4; H=int(h)+4
    if W<6 or H<5: return
    n=r.randint(6,10); pts=[]
    for i in range(n):
        a=math.pi+i/(n-1)*math.pi
        pts.append((W/2+math.cos(a)*w/2*r.uniform(.75,1.0),H-2+math.sin(a)*h*r.uniform(.72,1.0)))
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(pts,fill=255); m=np.array(m)>0
    s=r.randrange(1<<30); rel=fbm(s,H,W,max(5,w/3.2),max(5,h/2.2),4,ridged=True)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    nx=(xx-W/2)/(w/2); ny=(yy-H*.62)/(h*.7)
    lit=np.clip(.56-ny*.36-nx*.22+np.gradient(rel,axis=1)*3.8+np.gradient(rel,axis=0)*2.6+(rel-.6)*.25,0,1)
    col=ramp(cols,lit,W,H,.5)
    if moss:
        mn=fbm(s+1,H,W,9,5,3); mm=(mn-ny*.35>.74); col=np.where(mm[...,None],ramp(PAL[moss],np.clip(lit+(fbm(s+2,H,W,2,2,1)-.5)*.5,0,1),W,H,.8),col)
    if snow:
        mm=ny+(fbm(s+1,H,W,10,6,3)-.5)*.8<-.28; col=np.where(mm[...,None],ramp(['a8b8dc','d0dcf4','eef4ff','ffffff'],lit,W,H,.5),col)
    edge=m&~(np.roll(m,1,0)&np.roll(m,1,1)&np.roll(m,-1,1))
    col=np.where(edge[...,None],col*.62,col)
    im.alpha_composite(img(col,m),(max(0,int(x-W/2)),max(0,int(y-H+2))))
def tuft(d,r,x,y,h,cols,wind=.15):
    for i in range(r.randint(5,11)):
        bx=x+r.uniform(-h*.35,h*.35); hh=h*r.uniform(.45,1.1); ln=(bx-x)*.07+r.uniform(-.22,.22)+wind
        c=T(cols[min(len(cols)-1,int(r.random()*len(cols)))])
        mid=(bx+ln*hh*.35,y-hh*.62); tip=(bx+ln*hh,y-hh)
        d.line([(bx,y),mid],fill=T(cols[0]),width=2 if hh>22 else 1); d.line([mid,tip],fill=c,width=1)
        if hh>9: d.line([(bx+1,y-hh*.3),mid],fill=c,width=1)
def bloom(d,r,x,y,s,col):
    d.line([(x,y),(x+r.uniform(-1,1),y-s*2.6)],fill=T('4c7028'),width=1)
    ty=y-s*2.6
    if s<2: d.rectangle([x-1,ty-1,x,ty],fill=T(col))
    else:
        for k in range(5):
            a=k*1.257+x; d.ellipse([x+math.cos(a)*s-s*.6,ty+math.sin(a)*s*.6-s*.45,x+math.cos(a)*s+s*.6,ty+math.sin(a)*s*.6+s*.45],fill=T(col))
        d.ellipse([x-s*.45,ty-s*.35,x+s*.45,ty+s*.35],fill=T('ffbe30'))
def ground(seed,w,ys,cols,blade,dens=1.0,flowers=(),far=False,h=VH):
    # ys: array of surface height per x
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    mask=yy>=ys[None,:]; depth=yy-ys[None,:]
    n=fbm(seed,h,w,150,26,5); n2=fbm(seed+1,h,w,26,5,3)
    v=np.clip(.55+(n-.5)*1.7+(n2-.5)*.8-np.clip(depth/260,0,1)*.38+np.clip(1-depth/9,0,1)*.28,0,1)
    im=img(ramp(cols,v,w,h,.9),mask); d=ImageDraw.Draw(im); r=random.Random(seed)
    cnt=int(w*1.5*dens)
    pts=[]
    for _ in range(cnt):
        x=r.uniform(0,w-1); top=ys[int(x)]
        y=top+(r.random()**1.35)*(h-top+8); pts.append((y,x,top))
    for y,x,top in sorted(pts):
        iy=min(h-1,int(y)); ix=int(x); lv=v[iy,ix]
        k=max(0,min(len(cols)-3,int(lv*(len(cols)-2))))
        sz=(3 if far else 4)+(y-top)*(.035 if far else .075)
        tuft(d,r,x,y,sz*r.uniform(.7,1.35),[cols[k],cols[k+1],cols[k+2],blade if r.random()<.18 else cols[k+1]])
    if flowers:
        for _ in range(int(w/20)):
            cx=r.uniform(0,w-1); top=ys[int(cx)]; cy=top+r.uniform(4,max(6,h-top-6)); col=r.choice(flowers)
            for i in range(r.randint(4,22)):
                x=cx+r.gauss(0,22); y=cy+r.gauss(0,7)
                if 0<=x<w-1 and y>ys[int(x)]+3: bloom(d,r,x,y,1+(y-ys[int(x)])*.011*r.uniform(.6,1.2),col)
    return im
def line(seed,w,pts,wob):
    xs=[p[0] for p in pts]; y=np.interp(np.arange(w),xs,[p[1] for p in pts])
    return y+(fbm(seed,1,w,80,1,5)[0]-.5)*wob*2
def mist(im,col,y0,y1,k,seed):
    a=np.array(im).astype(np.float32); h,w=a.shape[:2]; yy=np.arange(h)[:,None]
    t=np.clip((yy-y0)/(y1-y0),0,1)*k*(.55+fbm(seed,h,w,130,20,3)*.9)
    t=np.clip(np.round(np.clip(t,0,1)*10+dith(h,w))/10,0,1)[...,None]
    a[...,:3]=a[...,:3]*(1-t)+rgb(col)*t
    return Image.fromarray(a.astype(np.uint8))
def tint(im,col,k,mul=None):
    a=np.array(im).astype(np.float32)
    if mul is not None: a[...,:3]*=np.array(mul,np.float32)
    a[...,:3]=a[...,:3]*(1-k)+rgb(col)*k
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def forest(seed,w,base,wob,items,gcols,blade,ntree,hr,hazecol=None,hazek=0,rocks=0,rockcols=None,grassdens=.5,bottom=None):
    r=random.Random(seed); ys=line(seed,w,[(0,base),(w,base)],wob)
    im=ground(seed,w,ys,gcols,blade,grassdens,far=True)
    def row(target,count,scale,dy):
        for x,q in sorted(((r.uniform(0,w),r.random()) for _ in range(count)),key=lambda p:p[1]):
            y=ys[int(x)]+dy+q*8; kind,pal=r.choice(items); h=r.uniform(*hr)*scale
            if kind in 'cjs': conifer(target,r,x,y,h,pal,juniper=kind=='j',snow=kind=='s')
            else: broadleaf(target,r,x,y,h,pal,birch=kind=='b',small=True)
    back=Image.new('RGBA',(w,VH),(0,0,0,0)); row(back,int(ntree*1.25),.72,-6)
    a=np.array(back).astype(np.float32); hz=rgb(hazecol or gcols[2]); a[...,:3]=a[...,:3]*.56+hz*.44
    under=im; im=Image.fromarray(a.astype(np.uint8)); full=Image.new('RGBA',(w,VH),(0,0,0,0)); full.alpha_composite(im); full.alpha_composite(under); im=full
    def bushes(count,dy0,dy1):
        for x,q in sorted(((r.uniform(0,w),r.random()) for _ in range(count)),key=lambda p:p[1]):
            kind,pal=r.choice(items); cl=CL(PAL[pal],True); y=ys[int(x)]+dy0+q*(dy1-dy0)
            for k in range(r.randint(3,8)): paste(im,r.choice(cl),x+r.gauss(0,9),y-abs(r.gauss(0,5)))
    bushes(w//11,-6,8)
    gap=fbm(seed+21,1,w,95,1,3)[0]
    xs=[]
    while len(xs)<int(ntree*.86):
        x=r.uniform(0,w)
        if r.random()<np.clip((gap[int(x)]-.34)*4,.12,1): xs.append((x,r.random()))
    for x,q in sorted(xs,key=lambda p:p[1]):
        y=ys[int(x)]+q*26-3; kind,pal=r.choice(items); h=r.uniform(*hr)*(.75+q*.4)*(1.55 if r.random()<.055 else 1)
        if kind=='c': conifer(im,r,x,y,h,pal)
        elif kind=='j': conifer(im,r,x,y,h,pal,juniper=True)
        elif kind=='s': conifer(im,r,x,y,h,pal,snow=True)
        elif kind=='b': broadleaf(im,r,x,y,h,pal,birch=True,small=h<110)
        else: broadleaf(im,r,x,y,h,pal,small=h<110)
    bushes(w//15,14,30)
    for _ in range(rocks):
        x=r.uniform(0,w); rock(im,r,x,ys[int(x)]+r.uniform(8,48),r.uniform(12,46),r.uniform(8,26),rockcols,moss='olive')
    d=ImageDraw.Draw(im)
    for _ in range(int(w*.5)):
        x=r.uniform(0,w-1); y=ys[int(x)]+r.uniform(14,60); tuft(d,r,x,y,r.uniform(5,13),[gcols[1],gcols[2],gcols[3],blade])
    if hazek: im=mist(im,hazecol,base-hr[1]*.7,base+40,hazek,seed+3)
    if bottom:
        a=np.array(im); a[bottom:,:,3]=0; im=Image.fromarray(a)
    return im

def cliff(im,seed,pts,cols,moss='rain',ledges=7):
    h,w=VH,im.width; r=random.Random(seed)
    xs=np.arange(w); top=np.interp(xs,[p[0] for p in pts],[p[1] for p in pts],left=h,right=h)
    top=top+(fbm(seed,1,w,34,1,5)[0]-.5)*26*(top<h)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); m=(yy>=top[None,:])&(top[None,:]<h-2)
    wp=((fbm(seed+1,h,w,50,50,3)-.5)*26+xx).astype(int)%w
    colm=fbm(seed+2,h,w,19,120,4,ridged=True,gain=.6)[yy.astype(int),wp]
    fine=fbm(seed+3,h,w,7,24,3,ridged=True)[yy.astype(int),wp]
    hy=((yy+(fbm(seed+4,h,w,90,40,3)-.5)*34).astype(int))%h
    band=fbm(seed+5,h,w,200,11,3)[hy,xx.astype(int)]
    gx=np.gradient(colm,axis=1); gy=np.gradient(band,axis=0)
    lit=np.clip(.44+gx*3.6+(fine-.6)*.8-gy*3.0+(band-.5)*.35+np.clip(1-(yy-top[None,:])/26,0,1)*.25,0,1)
    col=ramp(cols,lit,w,h,.5)
    shelf=(gy<-.045)&(fbm(seed+6,h,w,30,9,3)>.5)
    shelf=shelf|((yy-top[None,:])<5+fbm(seed+7,h,w,12,6,3)*9)
    gr=ramp(PAL[moss],np.clip(fbm(seed+8,h,w,3,3,2)*1.8-.4+(lit-.5)*.4,0,1),w,h,.9)
    col=np.where(shelf[...,None],gr,col)
    im.alpha_composite(img(col,m))
    d=ImageDraw.Draw(im); cl=CL(PAL[moss],True)
    ys_,xs_=np.nonzero(shelf&m)
    for _ in range(min(ledges*26,len(ys_)//30)):
        i=r.randrange(len(ys_)); x,y=int(xs_[i]),int(ys_[i])
        if r.random()<.5: paste(im,r.choice(cl),x,y-2)
        else:
            L=r.uniform(8,34); px=x
            for k in range(int(L/3)):
                px+=r.uniform(-1.4,1.4); d.rectangle([px,y+k*3,px+1,y+k*3+2],fill=T(r.choice(PAL[moss][2:5])))
def drift(im,seed,pts,cols,wob=7,shade=30):
    h,w=VH,im.width; ys=line(seed,w,pts,wob); yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    m=yy>=ys[None,:]; dep=yy-ys[None,:]
    slope=np.gradient(np.convolve(np.pad(ys,12,mode='edge'),np.ones(25)/25,'valid'))
    n=fbm(seed+1,h,w,120,34,4); rip=fbm(seed+2,h,w,70,5,3)
    v=.78-np.clip(dep/shade,0,1)*.34+np.clip(slope*1.7,-.3,.3)[None,:]*np.clip(1-dep/70,0,1)+(n-.5)*.9+(rip-.5)*.34
    v=np.where(dep<3,1.0,v)
    im.alpha_composite(img(ramp(cols,np.clip(v,0,1),w,h,.7),m))
    r=random.Random(seed+3); d=ImageDraw.Draw(im)
    for _ in range(w//7):
        x=r.uniform(0,w-1); y=ys[int(x)]+r.uniform(3,60)
        if y<h: d.point((x,y),fill=T('ffffff'))
    return ys
def twig(d,r,x,y,h,col='4c3c48'):
    for i in range(r.randint(4,8)):
        a=-1.57+r.uniform(-1,1); L=h*r.uniform(.5,1); ex,ey=x+math.cos(a)*L,y+math.sin(a)*L
        d.line([(x,y),(ex,ey)],fill=T(col),width=1)
        for k in range(3):
            q=r.uniform(.35,.9); bx,by=x+(ex-x)*q,y+(ey-y)*q; b=a+r.choice((-1,1))*.8
            d.line([(bx,by),(bx+math.cos(b)*L*.3,by+math.sin(b)*L*.3)],fill=T(col),width=1)
        d.point((ex,ey-1),fill=T('ffffff'))
    d.ellipse([x-h*.45,y-2,x+h*.45,y+3],fill=T('eef2ff'))
def deadtree(im,r,x,y,h,col=('6c5c54','443830')):
    d=ImageDraw.Draw(im)
    def br(x,y,a,L,wd,n):
        ex,ey=x+math.cos(a)*L,y+math.sin(a)*L
        d.line([(x,y),(ex,ey)],fill=T(col[0]),width=max(1,int(wd)))
        d.line([(x+wd*.3,y),(ex+wd*.2,ey)],fill=T(col[1]),width=max(1,int(wd*.4)))
        if n: 
            br(ex,ey,a+r.uniform(-.35,.35),L*.74,wd*.68,n-1)
            br(x+(ex-x)*.6,y+(ey-y)*.6,a+r.choice((-1,1))*r.uniform(.6,1.1),L*.55,wd*.45,n-1)
    br(x,y,-1.57+r.uniform(-.1,.1),h*.38,h*.07,4)
