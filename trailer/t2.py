# Trailer 2 — end of the first part: the water returns, the guardian rests, night falls, a lantern on the far road. 30 s.
import os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tl import *
from PIL import ImageDraw
import random
def shot_water(t):     # the dry bed fills again
    dry=1-ease((t-.3)/3.2); lvl=ease((t-.2)/3.6)
    return zoom(tj.valley(t+9,168-ease(t/5)*70,lvl,dry,tj.life_dry if dry>.55 else tj.life_happy),1.2+.1*ease(t/5),230,204)
def shot_happy(t):
    return zoom(tj.valley(t+3,60+ease(t/5)*70,1.0,0.0,tj.life_happy),1.3+.08*ease(t/5),240+t*6,205)
def shot_guard(t):
    c=tj.sH(t+3.6); overlay(c,'f0a050',.12*ease(t/2)); return zoom(c,1.0+.1*ease(t/4),310,120)
def shot_dusk(t):
    c=tj.sE(t+2.4); overlay(c,'e0703c',.18+.14*ease(t/6)); return zoom(c,1.55+.3*ease(t/7),262,178)
def shot_night(t):
    c=tj.hill_scene(t+20,168); overlay(c,'0c1634',.5+.18*ease(t/5))
    tj.old(c,452-168,229,A.bobo('stand',t),True); tj.man(c,348-168,233,A.hero(2,'idle',t)); tj.puss(c,392-168,238,A.cat('sit',t,front=True))
    d=ImageDraw.Draw(c)
    for wx,wy in ((330,150),(366,150)): pass
    r=random.Random(5)
    for i in range(46):      # stars and fireflies
        x,y=r.uniform(0,480),r.uniform(0,95); b=.5+.5*math.sin(t*2+i); d.point((x,y),fill=(int(200+50*b),int(200+50*b),255,255))
    for i in range(9):
        x=(r.uniform(0,480)+math.sin(t*.7+i)*12)%480; y=190+r.uniform(0,50)+math.sin(t*1.3+i*2)*5; b=max(0,math.sin(t*3+i*1.9))
        if b>.3: d.ellipse([x-1,y-1,x+1,y+1],fill=(255,240,140,255))
    # a lantern comes down the far road
    u=ease(t/5.0); lx=470-u*150; ly=214+u*10; k=2+u*1.5
    d.ellipse([lx-k*2.2,ly-k*2.2,lx+k*2.2,ly+k*2.2],fill=(255,170,60,60)); d.ellipse([lx-k*.9,ly-k*.9,lx+k*.9,ly+k*.9],fill=(255,226,140,255))
    return zoom(c,1.25+.12*ease(t/5),240+t*4,195)
def shot_end(t):
    c=tj.hill_scene(t+25,168); overlay(c,'060a1c',.84)
    d=ImageDraw.Draw(c); r=random.Random(8)
    for i in range(80):
        x,y=r.uniform(0,480),r.uniform(0,150); b=.4+.6*math.sin(t*1.5+i); d.point((x,y),fill=(int(190+60*b),int(190+60*b),255,255))
    return zoom(c,1.1,240,130)
SH=[('water',shot_water,0.0,5.3),('happy',shot_happy,5.1,5.2),('guard',shot_guard,10.1,4.3),('dusk',shot_dusk,14.2,7.0),
    ('night',shot_night,21.0,5.2),('end',shot_end,26.0,4.0)]
TR=Trailer(SH,30.0,tint={'dusk':(1.04,.97,.9)},flashes=())
if __name__=='__main__': run(TR,'t2')
