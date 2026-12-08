"""Episode 2 assets for the game: parallax layers, skies, grounds, decor, sprites. Run after ep1/export.py and ep1/paint.py (patches data.json)."""
import os,sys,json,math,random
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[ROOT+'/ep2',ROOT+'/art',ROOT+'/ep1']
import numpy as np
from PIL import Image,ImageDraw
import art2 as X, world2 as W2
from art2 import C
from zones2 import Z2
OUT=ROOT+'/ep1/web/a/'
MOOD={'e_dawn':'dawn','e_gold':'gold','e_night':'night'}
SAND={'dawn':('d8a06c','8c5c44','f4cc90'),'gold':('e4b074','9c6c44','fcdca0'),'night':('7a6a9c','3c3058','a8a0cc')}
STONE={'dawn':('b08c74','8c6a58','d8b498'),'gold':('c8a074','a07c58','ecc890'),'night':('5c4e7c','3c3258','8c80b0')}
def sv(n,im): im.save(OUT+n+'.png',optimize=True)
# ---- layers + skies
for mood in ('dawn','gold','night'):
    P=W2.panos(mood)
    for k,n in (('city_far','c1'),('d1','d1'),('city_near','c2'),('d2','d2'),('d3','d3')): sv(f'e_{n}_{mood}',P[k])
    m=W2.MOODS[mood]; sk=W2.sky(int(round(m['sky']*100/2))*2,0,m['sky']<.9,(120,150) if mood=='dawn' else ((330,70) if mood=='gold' else None))
    sv(f'e_sky_{mood}',sk.convert('RGB').convert('RGBA'))
# ---- grounds
def tex(w,h,col,dark,light,seed,stone=False):
    r=np.random.default_rng(seed); yy=np.arange(h)[:,None]; xx=np.arange(w)[None,:]
    n=r.integers(-7,8,(h,w))
    wave=np.sin(yy*1.3+np.sin(xx*.05)*4+xx*.045)
    b=np.array(tuple(int(col[i:i+2],16) for i in (0,2,4)),float)[None,None,:]+n[...,None]+(wave>.55)[...,None]*np.array([12,9,4])-(wave<-.75)[...,None]*np.array([12,10,6])
    if stone:
        g=((xx//34+yy//17*3)%7==0)|(yy%17==0)|(xx%34==0)
        b=b-g[...,None]*18
    return np.clip(b,0,255)
def ground(name,z,mood):
    w=z['w'];H=270;im=Image.new('RGBA',(w,H),(0,0,0,0))
    top=np.full(w,H,float)
    for x0,x1,y0,y1,m in z['segs']:
        for x in range(int(x0),int(x1)): top[x]=y0+(y1-y0)*(x-x0)/max(1,x1-x0)
    has=top<H
    sand=tex(w,H,SAND[mood][0],SAND[mood][1],SAND[mood][2],11); st=tex(w,H,STONE[mood][0],STONE[mood][1],STONE[mood][2],12,True)
    mat=np.zeros(w,int)
    for x0,x1,y0,y1,m in z['segs']: mat[int(x0):int(x1)]=1 if m=='r' else 0
    yy=np.arange(H)[:,None]; m_=(yy>=top[None,:]).astype(float)
    base=np.where(mat[None,:,None]==1,st,sand)
    depth=np.clip((yy-top[None,:]-10)/80,0,.6)[...,None]
    dk=np.array(tuple(int(SAND[mood][1][i:i+2],16) for i in (0,2,4)),float)
    base=base*(1-depth*.55)+dk*depth*.55
    a=np.dstack([np.clip(base,0,255),m_*255*has[None,:]]).astype(np.uint8)
    g=Image.fromarray(a); d=ImageDraw.Draw(g); r=random.Random(sum(map(ord,name)))
    lt=SAND[mood][2]
    for x0,x1,y0,y1,m in z['segs']:
        d.line([x0,y0,x1,y1],fill=C(lt),width=2)
        if y1>y0+20: # lee face of a dune is shaded
            d.polygon([(x0,y0),(x1,y1),(x1,y1+9),(x0,y0+9)],fill=C(SAND[mood][1],150))
        for _ in range(int((x1-x0)/14)):
            x=r.uniform(x0,x1); y=y0+(y1-y0)*(x-x0)/max(1,x1-x0)+r.uniform(5,40)
            d.ellipse([x,y,x+r.uniform(2,5),y+r.uniform(1,3)],fill=C(r.choice(['5c4630','8a6c4c','b49270']),220))
    # decor layer
    dec=Image.new('RGBA',(w,H),(0,0,0,0)); dd=ImageDraw.Draw(dec)
    def gy(x):
        for x0,x1,y0,y1,m in z['segs']:
            if x0<=x<x1: return y0+(y1-y0)*(x-x0)/(x1-x0)
        return 228
    for kind,x,h in z['decor']:
        y=gy(x)+3; paste_decor(dec,dd,kind,x,y,h,mood,r)
    g.save(OUT+f'g_{name}.png',optimize=True); dec.save(OUT+f'd_{name}.png',optimize=True)
LIT={'dawn':('c89070','8c5c50'),'gold':('d8a874','a07450'),'night':('6a5c90','3c3260')}
def paste_decor(dec,dd,kind,x,y,h,mood,r):
    body,shade=LIT[mood]
    if kind=='dtree':
        t=X.dead_tree(x,y,h,int(x)); t=t[0] if isinstance(t,tuple) else t
        dec.alpha_composite(t,(int(x-t.width/2),int(y-t.height+4)))
    elif kind=='arch':
        t=X.bone_arch(h); dec.alpha_composite(t,(int(x-t.width/2),int(y-t.height+2)))
    elif kind=='pillar':
        w=16; dd.rectangle([x-w/2,y-h,x+w/2,y],fill=C(body)); dd.rectangle([x+1,y-h,x+w/2,y],fill=C(shade)); dd.rectangle([x-w/2-3,y-h-5,x+w/2+3,y-h],fill=C(body))
        dd.polygon([(x-w/2,y-h*.55),(x+w/2,y-h*.35),(x+w/2,y-h*.3),(x-w/2,y-h*.5)],fill=C(shade))
        for k in range(3): dd.line([x-w/2+3+k*5,y-h+2,x-w/2+3+k*5,y-3],fill=C(shade))
    elif kind=='jar':
        dd.ellipse([x-9,y-24,x+9,y-1],fill=C('9c5c3c')); dd.rectangle([x-5,y-30,x+5,y-22],fill=C('9c5c3c')); dd.ellipse([x-6,y-33,x+6,y-28],fill=C('6c3c28')); dd.arc([x-8,y-22,x+8,y-4],200,300,fill=C('d89a6c'))
    elif kind=='well':
        dd.rectangle([x-24,y-26,x+24,y],fill=C('a8805c')); dd.rectangle([x-24,y-26,x+24,y-20],fill=C('c8a074')); dd.ellipse([x-24,y-31,x+24,y-19],fill=C('2c1e1c'))
        dd.rectangle([x-27,y-62,x-23,y-24],fill=C('6a4a34')); dd.rectangle([x+23,y-62,x+27,y-24],fill=C('6a4a34')); dd.rectangle([x-30,y-66,x+30,y-60],fill=C('7a5638')); dd.line([x,y-60,x,y-40],fill=C('d8c090'),width=1); dd.rectangle([x-4,y-40,x+4,y-32],fill=C('6a4a34'))
    elif kind=='flag':
        dd.line([x,y,x,y-h],fill=C('5c4430'),width=2); dd.polygon([(x,y-h),(x+22,y-h+4),(x+16,y-h+8),(x+24,y-h+13),(x,y-h+12)],fill=C('b8484c'))
    elif kind=='rock':
        for i in range(3):
            rx=x+i*18-18; rh=r.uniform(14,26); dd.polygon([(rx-12,y),(rx-8,y-rh),(rx+4,y-rh-4),(rx+12,y-rh*.5),(rx+14,y)],fill=C(shade)); dd.polygon([(rx-8,y-rh),(rx+4,y-rh-4),(rx+2,y-rh*.4)],fill=C(body))
    elif kind=='salt':
        for i in range(7):
            rx=x+r.uniform(-60,60); rh=r.uniform(6,16); dd.polygon([(rx-6,y),(rx-2,y-rh),(rx+3,y-rh*.8),(rx+7,y)],fill=C('e8e4e0')); dd.line([rx-2,y-rh,rx-5,y],fill=C('b8b4c4'))
for n,z in Z2.items(): ground(n,z,MOOD[z['biome']])
# ---- sprites

MAN={}
src=open(ROOT+'/ep1/export.py').read().split('\n')
head='\n'.join(src[:54]).replace("atlas('hero'","atlas('hero2'")
ns={'__file__':ROOT+'/ep1/export.py'}
pre="import sys,os\nsys.path[:0]=['%s/art','%s/ep1']\nimport alive as _A\n_h,_p=_A.hero,_A.pose\n_A.hero=lambda *a,**k:_h(*a,**{**k,'outfit':'ds'})\n_A.pose=lambda *a,**k:_p(*a,**{**k,'outfit':'ds'})\n"%(ROOT,ROOT)
exec(pre+head,ns)
MAN.update({'hero2':ns['MAN']['hero2']})
from PIL import Image
def atl(name,anims,cw,ch,ax,ay):
    n=max(len(v) for v in anims.values()); S=Image.new('RGBA',(cw*n,ch*len(anims)),(0,0,0,0)); meta={'w':cw,'h':ch,'ax':ax,'ay':ay,'rows':{}}
    for r,(k,fr) in enumerate(anims.items()):
        for i,f in enumerate(fr): S.paste(f.convert('RGBA'),(i*cw,r*ch))
        meta['rows'][k]=[r,len(fr)]
    sv(name,S); MAN[name]=meta
TAU=2*math.pi
atl('camel',{'walk':[X.camel(i*TAU/16,'walk') for i in range(16)],'kneel':[X.camel(0,'kneel',blink=(i==7)) for i in range(8)]},130,110,65,100)
atl('owl',{'sit':[X.owl(i*.3) for i in range(8)],'fly':[X.owl(i*TAU/8,True) for i in range(8)]},60,50,30,46)
atl('fennec',{'sit':[X.fennec(i*.3,'sit',blink=(i==5)) for i in range(8)],'run':[X.fennec(i*TAU/8,'run') for i in range(8)]},76,56,38,52)
def gray(im):
    a=np.array(im.convert('RGBA')).astype(float); g=a[...,:3].mean(2,keepdims=True); a[...,:3]=g*.8+40; return Image.fromarray(a.astype(np.uint8))
ff=lambda k,m,i:X.stone_folk(k,m,i*.4)
atl('stone',{f'k{k}':[gray(ff(k,True,i)) for i in range(6)] for k in range(3)},50,80,25,76)
atl('folk',{f'k{k}':[ff(k,True,i) for i in range(6)] for k in range(3)},50,80,25,76)
# ---- patch data.json
dj=ROOT+'/ep1/web/data.json'; D=json.load(open(dj))
D['zones'].update({k:dict(w=v['w'],biome=v['biome'],segs=v['segs'],water=v['water'],decor=[]) for k,v in Z2.items()})
D['sprites'].update(MAN); json.dump(D,open(dj,'w'),separators=(',',':'))
print('ep2 assets ok')
