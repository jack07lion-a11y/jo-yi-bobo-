# living idle sprites + gameplay poses (cached)
import math
from functools import lru_cache
from PIL import Image
import rig, rig8, cast2
from rig import P

def breathe(im,cuts,t,rate=2.5,phase=0.0):
    "lift the parts above each cut line by one pixel on the inhale; the head lags behind the chest"
    for i,cut in enumerate(cuts):
        if math.sin((t+phase)*2*math.pi/rate - i*.9) > .15:
            w,h=im.size; out=Image.new('RGBA',(w,h),(0,0,0,0))
            out.paste(im.crop((0,cut-1,w,h)),(0,cut-1))
            top=im.crop((0,0,w,cut)); out.alpha_composite(top.crop((0,1,w,cut)),(0,0)); im=out
    return im
q=lambda v,n=12:int(v*n)/n
def blinkf(t,off=0.0,per=2.9): u=(t+off)%per; return u<.13 or (1.9<u<1.98 and int((t+off)/per)%2==0)

@lru_cache(maxsize=4000)
def _bobo(pose,t,ph,blink,mouth,hand): return cast2.bobo(pose,t=t,ph=ph,blink=blink,mouth=mouth,hand=hand)
def bobo(pose,t,ph=0.0,talk=False,hand=0.0):
    tq=q(t); m=int(talk and (int(t*9)%3>0))
    im=_bobo(pose,q(tq%5.2),q(ph%6.2832),blinkf(t,1.1,3.4),m,hand)
    return breathe(im,(88,72) if pose=='kneel' else (82,62),t,3.1,.4) if pose!='walk' else im
@lru_cache(maxsize=4000)
def _h8(d,ph,mode,t,blink,mouth,pack,outfit='au'): return rig8.hero8(d,ph=ph,mode=mode,t=t,blink=blink,mouth=mouth,pack=pack,outfit=outfit)
def hero(d,mode='idle',t=0.0,ph=0.0,talk=False,pack=True,outfit='au'):
    m=int(talk and (int(t*10)%3>0))
    if mode=='idle':
        im=_h8(d,0.0,'idle',q(t%4.8,10),blinkf(t),m,pack,outfit)
        return breathe(im,(74,52),t,2.4)
    return _h8(d,q(ph%6.28319,16),mode,q(t%4,12),blinkf(t),m,pack,outfit)
@lru_cache(maxsize=2000)
def _pose(legs,arms,lean,hip,blink,mouth,pack,sit,outfit='au'): return rig.hero(legs,arms,lean=lean,hip=hip,blink=blink,mouth=mouth,pack=pack,sit=sit,outfit=outfit)
def pose(legs,arms,lean=0.0,hip=0.0,t=0.0,talk=False,pack=True,sit=False,outfit='au'):
    r=lambda v:round(v,2)
    legs=tuple((r(a),r(b)) for a,b in legs); arms=tuple((r(a),r(b)) for a,b in arms)
    im,h=_pose(legs,arms,r(lean),r(hip),blinkf(t),int(talk and int(t*10)%3>0),pack,sit,outfit); return im.copy(),h
def kneel(t,talk=False,nod=0.0):
    im,_=pose(((1.5,1.55),(.05,1.62)),((.55,.9),(.35,.8)),lean=.12+nod,hip=15,t=t,talk=talk,pack=False)
    return breathe(im,(88,70),t,2.4,.9)

@lru_cache(maxsize=2000)
def _cat(mode,t,ph,blink,look,front): return cast2.cat(mode,t=t,ph=ph,blink=blink,look=look,front=front)
def cat(mode='sit',t=0.0,ph=0.0,look=0.0,front=False):
    if mode=='back': return breathe(_catback(q(t%4.8,10)),(40,),t,1.8)
    if mode=='sit':
        look=look or (0.9 if (t%4.6)>3.7 else 0.0)
        im=_cat('sit',q(t%4.833,12),0.0,blinkf(t,2.0,3.7),look,front)
        return breathe(im,(40,),t,1.7)
    return _cat(mode,q(t%4.833,12),q(ph%6.28319,16),blinkf(t,2.0,3.7),0.0,False)
@lru_cache(maxsize=200)
def _catback(t):
    p=P(72,58); sw=math.sin(t*2.6)
    O,OD,CR='df8a38','a85a24','fbeed6'
    pts=[(40,49),(50,51),(58,46+sw),(60+sw*2,38),(56+sw*4,32)]
    p.el(36,41,12.5,12,O)
    for sd in (-1,1): p.el(36+sd*9,46,6.4,6.6,O); p.el(36+sd*9,51,4,2.4,CR)
    for y in (34,39,44): p.ln([(30,y),(36,y+2),(42,y)],1.8,OD)
    for sd in (-1,1):
        bx=36+sd*6; p.poly([(bx-sd*3,17),(bx+sd*4,7),(bx+sd*5,20)],O); p.ln([(bx+sd*4,8),(bx+sd*5.4,4+sw*.4)],1,'3a2018')
    p.el(36,23,10.5,9,O)
    for dx in (-4,0,4): p.ln([(36+dx,15),(36+dx*.7,21)],1.3,OD)
    for sd in (-1,1):
        p.poly([(36+sd*7,23),(36+sd*14,28),(36+sd*7,30)],O)
        for dy in (27,29): p.ln([(36+sd*9,dy),(36+sd*16,dy-1+(dy-27))],.55,'fff8ec')
    p.ln([(29,31),(43,31)],2.6,'2c8a80')
    for i,(a,b) in enumerate(zip(pts,pts[1:])): p.taper(a,b,6.4,6.2,O if i%2==0 else OD)
    p.el(*pts[-1],3,3,CR)
    return p.done()
# small valley folk, every one drawn differently
@lru_cache(maxsize=3000)
def folk(kind,ph,col,col2,face=1,hold=None,sad=False,blink=False):
    p=P(34,44); sk='d99c70'
    child=kind in('boy','girl'); top={'boy':17,'girl':17,'man':7,'woman':8,'elder':9}[kind]
    hipy=31 if child else 28; s=math.sin(ph); bend=3 if (sad or kind=='elder') else 0
    for sd,o in ((-1,0),(1,math.pi)):
        a=math.sin(ph+o)*(4 if ph>=0 else 0) if ph>=0 else sd*2
        p.ln([(16+sd*1.5,hipy),(16+a,41)],2.6,'3a3450' if sd>0 else '2c2840'); p.ln([(16+a-1,41),(16+a+3,41)],2,'4a2c20')
    nk=top+10 if not child else top+8
    cx=16+bend*.8
    if kind in('woman','girl'): p.poly([(cx-4,nk),(cx+4,nk),(22,38),(10,38)],col)
    else: p.poly([(cx-5,nk),(cx+5,nk),(21,hipy+4),(11,hipy+4)],col)
    p.ln([(10.5,37 if kind in('woman','girl') else hipy+3),(21.5,37 if kind in('woman','girl') else hipy+3)],1.2,col2)
    p.ln([(cx,nk+1),(16,hipy)],1,col2)
    hx,hy=cx+bend*.6,nk-4+ (2 if sad else 0)
    if kind in('woman','girl'):
        p.poly([(hx-6,hy-1),(hx-3,hy-6),(hx+4,hy-6),(hx+6,hy),(hx+5,hy+9),(hx-8,hy+12)],col2)
    p.el(hx+face*.8,hy,4,4.4,sk)
    if kind in('woman','girl'): p.ln([(hx-4,hy-3),(hx,hy-4.6),(hx+4,hy-3)],2.4,col2)
    elif kind=='elder': p.el(hx,hy-4,5.4,2.8,'f2eee4'); p.poly([(hx-1,hy+2),(hx+6,hy+2),(hx+3,hy+11)],'f2eee4')
    else:
        p.el(hx-1,hy-2,4.4,3,'2a1c20'); p.poly([(hx-4,hy-3),(hx-2,hy-7),(hx+3,hy-7),(hx+4,hy-3)],'191720'); p.ln([(hx-4,hy-3),(hx+4,hy-3)],1,'b83640' if kind=='boy' else '3c8a68')
    if blink: p.ln([(hx+face*2-1,hy),(hx+face*2+1,hy)],.8,'201418')
    else: p.el(hx+face*2.2,hy-.4,1.5,1.5,'fffaf2'); p.el(hx+face*2.6,hy-.3,.7,.75,'201418')
    if sad: p.ln([(hx+face*1,hy+2.8),(hx+face*3,hy+2.4)],.8,'6a3430')
    else: p.ln([(hx+face*.6,hy+2.2),(hx+face*2,hy+3),(hx+face*3.4,hy+2.2)],.7,'8a4436')
    if hold=='jug':
        jx=cx+face*8; jy=hipy-2
        p.ln([(cx,nk+2),(jx-face*2,jy-2)],2.4,col); p.el(jx,jy+2,3.6,4.4,'b8703c'); p.ln([(jx,jy-4),(jx,jy-1)],2.6,'b8703c'); p.ln([(jx-2,jy-4),(jx+2,jy-4)],1.2,'e0a868')
    elif hold=='up': 
        for sd in (-1,1): p.ln([(cx+sd*3,nk+2),(cx+sd*8,nk-6+math.sin(ph*2)*2)],2.2,col)
    else:
        p.ln([(cx-3,nk+2),(cx-6-s*2,nk+10)],2.2,col); p.ln([(cx+3,nk+2),(cx+6+s*2,nk+10)],2.2,col)
    if kind=='elder': p.ln([(cx+9,nk+9),(cx+11,41)],1.4,'7a5232')
    return p.done()
