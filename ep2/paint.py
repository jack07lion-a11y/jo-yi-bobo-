import sys,json,math,random,numpy as np
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT+'/ep2')
sys.path[:0]=[ROOT+'/art',ROOT+'/ep2']
from PIL import Image,ImageDraw
import art,tj_bg as B,render as R1
from art import rgb
from bg import fbm
from zones import Z
C=B.C; OUT='web/a/'
def mat_img(m,w,h,seed):
    r=random.Random(seed)
    pal={'g':('4c6c34',['38542a','6c8c3c','a4a448','2c4424']),'r':None,'s':('8a7458',['6c5a44','a89070','c4ac88','5c4c3c']),'m':('6a5440',['4c3c30','8c7050','3c3028','7c6c48']),
         'c':None,'b':('8c7c60',['6c5c48','a89878','54483c','b8a884']),
         'd':('c8a46c',['b08c54','e0c088','9c7c48','d8b478']),'f':('8c6038',['6c4426','a47848','5c3a20','b8885a'])}
    if m in('r','c','k'):
        im=Image.new('RGBA',(w,h),C('4c3c40' if m=='r' else '1c1828' if m=='c' else '5c5040')); d=ImageDraw.Draw(im)
        tones=('7c6a5c','9a8672','5c4c48','b8a48c') if m=='r' else ('3c3450','4a4264','1c1828','6a608a') if m=='c' else ('8c7c64','a89878','6c5c48','c4b498')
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
BLADES.update(meadow=('3c6b36','6d8f3a','a3c845','d7b94a'),room=('3c6b36','6d8f3a','a3c845','d7b94a'),dusk=('3c5c40','5c7a48','8c9a58','a8884c'),rain=('2c4c3c','46664a','6a8456','3c5446'),rainforest=('1c3c34','2c5444','46705a','24443c'),ravine=('2c4a3c','46604c','6a7c58','3c4a44'),cliffrain=('2c3c40','465654','6a7460','3c4450'),desert=('a8884c','c8a864','d8c080','8c6c3c'),ruin=('5c6a44','7c8a54','a4a860','4c5a3c'),frozen=('6c6454','8c8468','a49c7c','5c5444'),golden=('5c7a38','8caa44','d4c050','a87c2c'),dawn=('4c6c38','7c9a44','c4b04c','8c5c2c'),village=('3c6b36','6d8f3a','a3c845','d7b94a'))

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
        if m in('s','m','c','b','d','k','f'):
            d.line([x0,y0,x1,y1],fill=C({'s':'c4ac88','m':'8c7050','c':'6a608a','b':'c4b490','d':'e8d49c','k':'b4a488','f':'b8885a'}[m]),width=2)
            for _ in range(int((x1-x0)/(9 if m not in('d','f') else 9999))): x=r.uniform(x0,max(x0+1,x1-5)); art.rock(d,r,x,f(x)+r.uniform(5,30),r.uniform(4,13),r.uniform(3,7))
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
        elif kind=='mill': pass
        elif kind=='house': B.house(dd,r,x,y,70,48,'d4ac7c','8a5434',lit=False); B.house(dd,r,x+96,y,52,38,'c49470','7c6048')
    if z['biome']=='cave':
        for _ in range(w//26):
            x=r.uniform(0,w); h=r.uniform(14,66); dd.polygon([(x-r.uniform(5,11),0),(x+r.uniform(5,11),0),(x+r.uniform(-2,2),h)],fill=C(r.choice(['2c2640','3a3254','241e36'])))
    im.save(OUT+f'g_{name}.png',optimize=True); dec.save(OUT+f'd_{name}.png',optimize=True)

for n in Z: ground(n)
# ---------- parallax layers new in episode 2 (the old ones are copied by export.py) ----------
def sv(n,im): im.save(OUT+n+'.png',optimize=True)
def dunes(seed,w,base,amp,lit,shade,n):
    r=random.Random(seed); im=Image.new('RGBA',(w,270),(0,0,0,0)); d=ImageDraw.Draw(im)
    ys=base+art.ridge(r,w,0,amp,.25)
    for x in range(w): d.line([(x,ys[x]),(x,270)],fill=C(shade))
    for _ in range(n):   # sunlit faces: long curved crests
        x=r.uniform(0,w); L=r.uniform(60,160); h=r.uniform(14,40)
        pts=[(x+k,ys[int(min(w-1,x+k))]+ (k/L)*h) for k in range(0,int(L),6)]
        if len(pts)>2: d.polygon(pts+[(pts[-1][0],pts[-1][1]+5),(pts[0][0],pts[0][1]+8)],fill=C(lit))
    for x in range(0,w,3): d.point((x,ys[x]),fill=C('f4e0b0'))
    return im
sv('dunes1',dunes(801,900,170,22,'dcb878','b8905c',16)); sv('dunes2',dunes(802,900,206,14,'c8a468','a07c48',14)); sv('dunes3',dunes(803,900,236,8,'b8945c','8c6a3c',10))
def ruinfar(seed,w,col,lt,n):
    r=random.Random(seed); im=Image.new('RGBA',(w,270),(0,0,0,0)); d=ImageDraw.Draw(im)
    ys=214+art.ridge(r,w,0,5,.3)
    for x in range(w): d.line([(x,ys[x]),(x,270)],fill=C(col))
    for _ in range(n):
        x=r.uniform(10,w-40); h=r.uniform(50,130); ww=r.uniform(10,16); y=ys[int(x)]
        if r.random()<.6:     # a column, maybe broken
            top=y-h*(1 if r.random()<.6 else .5); d.polygon([(x,y),(x,top),(x+ww,top-r.uniform(0,6)),(x+ww,y)],fill=C(col)); d.polygon([(x,y),(x,top),(x+ww*.4,top),(x+ww*.4,y)],fill=C(lt))
            d.rectangle([x-3,top-5,x+ww+3,top],fill=C(col))
        else:                 # an arch
            a=ww*2.4; d.rectangle([x,y-h*.6,x+ww*.7,y],fill=C(col)); d.rectangle([x+a,y-h*.6,x+a+ww*.7,y],fill=C(col)); d.pieslice([x,y-h*.6-a*.5,x+a+ww*.7,y-h*.6+a*.5],180,360,fill=C(col)); d.arc([x+ww*.5,y-h*.6-a*.35,x+a+ww*.2,y-h*.6+a*.35],180,360,fill=C(lt),width=2)
    return im
sv('ruin1',ruinfar(811,900,'6c5c54','8c7a6c',9)); sv('ruin2',ruinfar(812,900,'54464a','6c5a58',7))
def valleyfar(seed,w,col,lt,n):
    r=random.Random(seed); im=Image.new('RGBA',(w,270),(0,0,0,0)); d=ImageDraw.Draw(im)
    ys=210+art.ridge(r,w,0,10,.4)
    for x in range(w): d.line([(x,ys[x]),(x,270)],fill=C(col))
    for _ in range(n):
        x=r.uniform(0,w-60); y=ys[int(x)]+6; ww=r.uniform(26,50); h=r.uniform(20,34)
        d.polygon([(x,y),(x,y-h),(x+ww,y-h),(x+ww,y)],fill=C(col)); d.polygon([(x-4,y-h),(x+ww/2,y-h-14),(x+ww+4,y-h)],fill=C(lt)); d.rectangle([x+ww*.4,y-h*.6,x+ww*.6,y],fill=C(lt))
    return im
sv('vfar1',valleyfar(821,900,'a09478','c4b894',10)); sv('vfar2',valleyfar(822,900,'847860','a49878',8))
def cliffwall(seed,w,col,lt,n):
    r=random.Random(seed); im=Image.new('RGBA',(w,270),(0,0,0,0)); d=ImageDraw.Draw(im)
    for x in range(0,w,2):
        top=40+int(30*math.sin(x/37.0+seed))+int(14*math.sin(x/11.0)); d.line([(x,top),(x,270)],fill=C(col)); d.line([(x,top),(x+1,top)],fill=C(lt))
    for _ in range(n): x=r.uniform(0,w); y=r.uniform(60,250); d.line([(x,y),(x+r.uniform(-6,6),y+r.uniform(18,70))],fill=C(lt),width=2)
    for k in range(5):   # a waterfall far away
        x=r.uniform(40,w-40); d.line([(x,50),(x+2,270)],fill=C('b8d8e8'),width=3); d.line([(x+1,50),(x+3,270)],fill=C('f0fcff'),width=1)
    return im
sv('cwall1',cliffwall(831,900,'4c5460','6c7684',40)); sv('cwall2',cliffwall(832,900,'3c4450','5c6674',30))
def goldmist(seed,w):
    r=random.Random(seed); im=Image.new('RGBA',(w,270),(0,0,0,0)); d=ImageDraw.Draw(im)
    for _ in range(14):
        x=r.uniform(0,w); wd=r.uniform(20,60); d.polygon([(x-wd*.2,0),(x+wd*.2,0),(x+wd,270),(x-wd,270)],fill=C('ffe8a0',22))
    return im
sv('gmist',goldmist(841,900))
