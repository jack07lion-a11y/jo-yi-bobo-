import sys,json,math,random,numpy as np
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT+'/ep1')
sys.path[:0]=[ROOT+'/art',ROOT+'/ep1']
from PIL import Image,ImageDraw
import art,tj_bg as B,render as R1
from art import rgb
from bg import fbm
from zones import Z
C=B.C; OUT='web/a/'
def mat_img(m,w,h,seed):
    r=random.Random(seed)
    pal={'g':('4c6c34',['38542a','6c8c3c','a4a448','2c4424']),'r':None,'s':('8a7458',['6c5a44','a89070','c4ac88','5c4c3c']),'m':('6a5440',['4c3c30','8c7050','3c3028','7c6c48']),
         'c':None,'b':('8c7c60',['6c5c48','a89878','54483c','b8a884'])}
    if m in('r','c'):
        im=Image.new('RGBA',(w,h),C('4c3c40' if m=='r' else '1c1828')); d=ImageDraw.Draw(im)
        tones=('7c6a5c','9a8672','5c4c48','b8a48c') if m=='r' else ('3c3450','4a4264','1c1828','6a608a')
        y=0; 
        while y<h:
            hh=r.uniform(10,20); x=-r.uniform(0,20)
            while x<w:
                ww=r.uniform(18,44); j=lambda: r.uniform(-2.5,2.5)
                pts=[(x+3+j(),y+j()),(x+ww*.55,y-1+j()),(x+ww-3+j(),y+1+j()),(x+ww-1,y+hh*.6+j()),(x+ww-4,y+hh-2+j()),(x+4,y+hh-1+j()),(x+1,y+hh*.45+j())]
                d.polygon(pts,fill=C(r.choice((tones[0],tones[0],tones[1])))); d.line(pts[6:]+pts[:3],fill=C(tones[3]))
                x+=ww
            y+=hh
        return im
    base,tones=pal[m]
    n=np.random.default_rng(seed).integers(-6,7,(h,w))
    a=np.zeros((h,w,4),np.uint8); a[...,:3]=np.clip(np.array(rgb(base))+n[...,None],0,255); a[...,3]=255
    im=Image.fromarray(a); d=ImageDraw.Draw(im)
    for _ in range(w*h//90):
        x=r.randrange(w); y=r.randrange(h); d.line([x,y,x+r.randint(1,5),y],fill=C(r.choice(tones)))
    return im
BLADES={'forest':('2c4d33','4c7a3a','8a9a40','c7a94a'),'gorge':('3f5a30','6d7f3a','a39845','c78a3a'),'steppe':('6c6a30','968c40','c4ac54','8c5c2c'),
 'river':('2c5d43','4c8a4a','8aaa50','c7b94a'),'night':('1c3440','2c4c4a','4c6c58','24404c'),'marsh':('2c3c30','46563a','6a7446','3c4a4c'),
 'grove':('2c5d33','4c8a3a','9aba48','e0c44a'),'cave':None,'deep':('1c5c54','2c7c68','4c9c70','246868'),'pass':('5c7a38','8c9a44','c4ac4a','a8602c')}
def extend_pits(name,z): return z
def ground(name):
    z=Z[name]; w=z['w']; H=480 if z['biome']=='deep' else 270; r=random.Random(sum(map(ord,name)))
    im=Image.new('RGBA',(w,H),(0,0,0,0))
    mats={}
    for i,(x0,x1,y0,y1,m) in enumerate(z['segs']):
        if m not in mats: mats[m]=mat_img(m,w,H,300+len(mats)+len(name))
        mask=Image.new('L',(w,H),0); ImageDraw.Draw(mask).polygon([(x0,y0),(x1,y1),(x1,H),(x0,H)],fill=255)
        im.paste(mats[m],(0,0),mask)
    # shading, edges and growth along the walking line
    a=np.array(im).astype(np.float32); al=a[...,3]>0
    top=np.where(al.any(0),al.argmax(0),H)
    yy=np.arange(H)[:,None]; depth=np.clip((yy-top[None,:]-14)/(90 if z['biome']!='deep' else 200),0,.62)
    a[...,:3]*=(1-depth)[...,None]; im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im)
    bl=BLADES[z['biome']]
    for (x0,x1,y0,y1,m) in z['segs']:
        f=lambda x: y0+(y1-y0)*(x-x0)/max(1,x1-x0)
        if m in('g','r') and z['biome']!='deep':
            d.line([x0,y0+2,x1,y1+2],fill=C(bl[1]),width=4); d.line([x0,y0,x1,y1],fill=C(bl[2]))
            for _ in range(int((x1-x0)*(1.9 if m=='g' else .7))):
                x=r.uniform(x0+1,x1-1); art.grass(d,r,x,f(x)+r.uniform(1,6),r.uniform(2,7),list(bl))
        if m=='g':
            for _ in range(int((x1-x0)/1.5)):
                x=r.uniform(x0+3,max(x0+4,x1-3)); art.grass(d,r,x,f(x)+r.uniform(8,40),r.uniform(2,6),list(bl))
            if z['biome'] not in('night','marsh'):
                for _ in range(int((x1-x0)/28)): x=r.uniform(x0+4,max(x0+5,x1-4)); art.flower(d,r,x,f(x)+r.uniform(5,34),r.randint(1,2))
        if m in('s','m','c','b'):
            d.line([x0,y0,x1,y1],fill=C({'s':'c4ac88','m':'8c7050','c':'6a608a','b':'c4b490'}[m]),width=2)
            for _ in range(int((x1-x0)/9)): x=r.uniform(x0,max(x0+1,x1-5)); art.rock(d,r,x,f(x)+r.uniform(5,30),r.uniform(4,13),r.uniform(3,7))
        if m in('g','m'):
            for _ in range(int((x1-x0)/60)): x=r.uniform(x0+8,max(x0+9,x1-8)); art.rock(d,r,x,f(x)+r.uniform(14,34),r.uniform(8,22),r.uniform(5,11))
    # decor stands behind the walker: a separate layer
    dec=Image.new('RGBA',(w,H),(0,0,0,0)); dd=ImageDraw.Draw(dec)
    def gy(x):
        for x0,x1,y0,y1,m in z['segs']:
            if x0<=x<x1: return y0+(y1-y0)*(x-x0)/(x1-x0)
        return 232
    for kind,x,h in z['decor']:
        y=gy(x)+3
        if kind=='birch': art.birch(dd,r,x,y,h)
        elif kind=='juniper': art.juniper(dd,r,x,y,h)
        elif kind=='poplar': B.poplar(dd,r,x,y,h,B.GREEN)
        elif kind=='apricot':
            dd.line([x,y,x-4,y-h*.5],fill=C('6a4a34'),width=6); dd.line([x-3,y-h*.4,x+14,y-h*.7],fill=C('6a4a34'),width=3)
            art.leaves(dd,r,x,y-h*.72,h*.5,h*.3,[rgb(c) for c in B.GREEN[1:]],int(h*8),3)
            for _ in range(40): px=x+r.uniform(-h*.42,h*.42); py=y-h*.72+r.uniform(-h*.22,h*.24); dd.ellipse([px,py,px+3,py+3],fill=C(r.choice(['ffa43c','ff8c30','ffc850'])))
        elif kind=='bigtree':
            dd.polygon([(x-16,y),(x-9,y-110),(x+8,y-112),(x+18,y)],fill=C('6a4a34')); dd.polygon([(x+2,y-110),(x+8,y-112),(x+18,y),(x+4,y)],fill=C('4c3428'))
            dd.line([x-6,y-84,x-62,y-92],fill=C('6a4a34'),width=7)
            for _ in range(60): px=x+r.uniform(-12,12); py=y-r.uniform(4,100); dd.line([px,py,px+r.uniform(-1,1),py-r.uniform(5,14)],fill=C(r.choice(['8c6844','4c3428'])))
            for cx,cy,rx,ry in ((x,y-150,70,36),(x+40,y-124,40,22),(x-30,y-132,36,20),(x-66,y-106,18,10)): art.leaves(dd,r,cx,cy,rx,ry,[rgb(c) for c in B.GREEN],int(rx*ry*.5),3)
        elif kind=='dead':
            def br(px,py,an,L,wd):
                ex=px+math.sin(an)*L; ey=py-math.cos(an)*L; dd.line([px,py,ex,ey],fill=C(r.choice(['3c343c','4c4244','2c262e'])),width=max(1,int(wd)))
                if L>9:
                    for s in (-1,1): br(ex,ey,an+s*r.uniform(.3,.9),L*r.uniform(.55,.75),wd*.65)
            br(x,y,r.uniform(-.1,.1),h*.45,h*.08)
        elif kind=='reed':
            for _ in range(34):
                px=x+r.uniform(-16,16); hh=r.uniform(14,36); dd.line([px,246,px+r.uniform(-4,4),246-hh],fill=C(r.choice(['5c6c38','7c8448','46542c'])))
                if r.random()<.25: dd.rectangle([px-1,246-hh-5,px+1,246-hh],fill=C('6c4028'))
        elif kind=='house': B.house(dd,r,x,y,70,48,'d4ac7c','8a5434',lit=False); B.house(dd,r,x+96,y,52,38,'c49470','7c6048')
    if z['biome']=='cave':
        for _ in range(w//26):
            x=r.uniform(0,w); h=r.uniform(14,66); dd.polygon([(x-r.uniform(5,11),0),(x+r.uniform(5,11),0),(x+r.uniform(-2,2),h)],fill=C(r.choice(['2c2640','3a3254','241e36'])))
    im.save(OUT+f'g_{name}.png',optimize=True); dec.save(OUT+f'd_{name}.png',optimize=True)
BLADES.update(storm=('2c3c40','465654','6a7460','3c4450'),giant=('4c6444','6c8450','94a25c','b8a450'),dawn=('4c6c38','7c9a44','c4b04c','8c5c2c'),village=('3c6b36','6d8f3a','a3c845','d7b94a'))
for n in Z: ground(n)
# ---------- parallax layers ----------
def sv(n,im): im.save(OUT+n+'.png',optimize=True)
sv('m1',B.M1); sv('m2',B.M2); sv('f1',B.F1); sv('front',B.FRONT)
for i,(im,x,y,v) in enumerate(B.CLOUDS): sv(f'cloud{i}',im)
sv('vg_back',B.VG[0]); sv('vg_near',B.VG[1])
sv('forest',R1.forest(711,900,196,8,190,30,86,'2c4a36',art.juniper,rocks=8))
sv('forest2',R1.forest(712,900,224,6,70,60,130,'24402c',art.juniper,rocks=6))
def spires(seed,w,base,amp,col,lt,n):
    r=random.Random(seed); im=Image.new('RGBA',(w,270),(0,0,0,0)); d=ImageDraw.Draw(im)
    ys=base+art.ridge(r,w,0,amp*.4,.6)
    for x in range(w): d.line([(x,ys[x]),(x,270)],fill=C(col))
    for _ in range(n):
        x=r.uniform(20,w-20); h=r.uniform(30,120); ww=r.uniform(10,30); y=ys[int(x)]+10
        d.polygon([(x-ww,y),(x-ww*.6,y-h*.7),(x-ww*.2,y-h),(x+ww*.4,y-h*.86),(x+ww*.8,y-h*.3),(x+ww,y)],fill=C(col))
        d.polygon([(x-ww,y),(x-ww*.6,y-h*.7),(x-ww*.2,y-h),(x-ww*.2,y)],fill=C(lt))
        for k in range(int(h/9)): yy=y-k*9-r.uniform(0,5); d.line([x-ww*.5,yy,x+ww*.5,yy+r.uniform(-3,3)],fill=C(lt))
    return im
sv('spires',spires(721,800,206,16,'7c5c60','a87c70',22)); sv('spires2',spires(722,900,236,10,'5c444c','7c5c58',14))
sv('hills',spires(723,800,210,26,'8c7c4c','a89860',0))
def swamp(seed,w,col,base,n,hh):
    r=random.Random(seed); im=Image.new('RGBA',(w,270),(0,0,0,0)); d=ImageDraw.Draw(im)
    ys=base+art.ridge(r,w,0,6,.5)
    for x in range(w): d.line([(x,ys[x]),(x,270)],fill=C(col))
    for _ in range(n):
        x=r.uniform(0,w)
        def br(px,py,an,L,wd):
            ex=px+math.sin(an)*L; ey=py-math.cos(an)*L; d.line([px,py,ex,ey],fill=C(col),width=max(1,int(wd)))
            if L>7:
                for s in (-1,1): br(ex,ey,an+s*r.uniform(.3,.8),L*r.uniform(.55,.75),wd*.6)
        br(x,ys[int(x)]+4,r.uniform(-.15,.15),r.uniform(*hh),r.uniform(3,7))
    return im
sv('swamp',swamp(731,800,'7c8c8c',196,30,(24,56))); sv('swamp2',swamp(732,900,'55666a',222,16,(34,70)))
def cavebg(seed,w,col,lt,n):
    r=random.Random(seed); im=Image.new('RGBA',(w,270),(0,0,0,0)); d=ImageDraw.Draw(im)
    for _ in range(n):
        x=r.uniform(0,w); ww=r.uniform(10,40)
        for off in (-w,0,w):
            if r.random()<.5: d.polygon([(x+off-ww,0),(x+off+ww,0),(x+off+r.uniform(-4,4),r.uniform(40,150))],fill=C(col))
            else: d.polygon([(x+off-ww,270),(x+off+ww,270),(x+off+r.uniform(-4,4),r.uniform(130,230))],fill=C(col))
    for _ in range(90): x=r.uniform(0,w-5); y=r.uniform(30,240); d.polygon([(x,y),(x+2,y-6),(x+4,y),(x+2,y+3)],fill=C(lt,150))
    return im
sv('cave1',cavebg(741,700,'2a2444','5ca8c8',22)); sv('cave2',cavebg(742,800,'1c1830','a880d0',14))
def deep(seed,w,col,n,weed):
    r=random.Random(seed); im=Image.new('RGBA',(w,480),(0,0,0,0)); d=ImageDraw.Draw(im)
    ys=420+art.ridge(r,w,0,26,.7)
    for x in range(w): d.line([(x,ys[x]),(x,480)],fill=C(col))
    for _ in range(n):
        x=r.uniform(0,w); h=r.uniform(30,150); px=x; c=r.choice(weed)
        for k in range(int(h/4)):
            y=ys[int(x)]-k*4; px+=math.sin(k*.5+x)*2; d.ellipse([px-3,y-4,px+3,y+2],fill=C(c))
    for _ in range(18): x=r.uniform(0,w-60); art.rock(d,r,x,ys[int(x)]+14,r.uniform(24,60),r.uniform(14,30))
    return im
sv('deep1',deep(751,700,'0e4458',40,['11566a','16647a'])); sv('deep2',deep(752,800,'0a3446',26,['1c7c60','2c9470','7c5c8c']))
