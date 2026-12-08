"""Episode 2 panoramas in three light moods (night / dawn / gold) shared by the trailers and, later, the game's grounds."""
import os,sys,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw
import art2 as X
from art2 import C,ease
PW=1500
MOODS={
 'night':dict(sky=0.0,d1=('5a4a8c','3c3068','241c48'),d2=('6a5a98','443a74','2a2250'),d3=('7a6aa4','4c4080','2c2456'),sand=('8a7aa8','4a3c6c','a8a0cc'),
              body=('4c3e7c','7a6aac','342a5c'),haze=('3a2c68',.40),lit=.7),
 'dawn':dict(sky=.62,d1=('e8907c','a8607c','5a3e66'),d2=('eaa27c','b07058','6a4a56'),d3=('f0b484','b87c5c','744c54'),sand=('d8a06c','8c5c44','f4cc90'),
              body=('b8788c','d89a8c','8c5a78'),haze=('e0809c',.34),lit=.4),
 'gold':dict(sky=1.0,d1=('f0b070','b87848','6c4a3a'),d2=('f4c280','c08650','78523c'),d3=('f8cc8c','c8905c','80583e'),sand=('e4b074','9c6c44','fcdca0'),
              body=('d8a074','f0c090','a8704c'),haze=('f8c890',.30),lit=.15)}
@lru_cache(maxsize=8)
def panos(mood):
    m=MOODS[mood]
    c1,t1=X.city(PW,150,21,m['body'][0],m['body'][1],m['body'][2],lit=m['lit'],scale=.75,haze=m['haze'])
    c2,t2=X.city(PW,196,34,m['body'][0],m['body'][1],m['body'][2],lit=m['lit']*.8,scale=1.15,haze=(m['haze'][0],m['haze'][1]*.45))
    d1,_=X.dunes(PW,150,15,5,m['d1'][0],m['d1'][1],m['d1'][2],crest=m['sand'][2])
    d2,_=X.dunes(PW,192,13,8,m['d2'][0],m['d2'][1],m['d2'][2],crest=m['sand'][2])
    d3,_=X.dunes(PW,222,9,13,m['d3'][0],m['d3'][1],m['d3'][2],crest=m['sand'][2])
    sd,ys=X.sand(PW,242,17,m['sand'][0],m['sand'][1],m['sand'][2])
    return dict(city_far=c1,city_near=c2,d1=d1,d2=d2,d3=d3,sand=sd,ys=ys,towers=t1)
@lru_cache(maxsize=64)
def sky(mix100,t4,moon=True,sun=None):
    return X.sky(mix=mix100/100,t=t4/4.0,moon=(350,66) if moon else None,sun=sun)
def crop(im,x,w=480):
    x=int(round(x))%(im.width-w) if im.width>w else 0
    return im.crop((x,0,x+w,im.height))
def scene(cam,mood='dawn',t=0.0,sunpos=None,city=True,moon=True,mix=None):
    P=panos(mood); m=MOODS[mood]
    mx=int(round((m['sky'] if mix is None else mix)*100/2))*2
    c=sky(mx,int(t*4),moon and m['sky']<.9,sunpos).copy()
    if city: c.alpha_composite(crop(P['city_far'],cam*.2+40))
    c.alpha_composite(crop(P['d1'],cam*.3))
    if city: c.alpha_composite(crop(P['city_near'],cam*.5+200))
    c.alpha_composite(crop(P['d2'],cam*.6))
    c.alpha_composite(crop(P['d3'],cam*.85))
    c.alpha_composite(crop(P['sand'],cam*1.0))
    return c
def ground_y(cam,x,mood='dawn'):
    P=panos(mood); return P['ys'][int(cam+x)%PW]
