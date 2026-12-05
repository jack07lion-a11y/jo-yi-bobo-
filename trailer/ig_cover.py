# «Ҷӯйи бобо» — Instagram Reels cover, 1080x1920 (key content kept inside the central 4:5 grid crop)
#   python3 ig_cover.py out.png
import os,sys,random,math
_R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[_R+'/art',_R+'/trailer']
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import art,alive as A,tj_bg as B,tj_giant as G
from tj_bg import C
import ig
LW,LH,S=360,640,3
def put(c,im,x,y):
    x,y=int(x),int(y); c.alpha_composite(im,(max(0,x),max(0,y)),(max(0,-x),max(0,-y),im.width,im.height))
def colossus():
    "the giant's head with living eyes, looking down at the travellers"
    h=Image.new('RGBA',(620,450),(0,0,0,0)); h.alpha_composite(G.HEAD); d=ImageDraw.Draw(h)
    for ex,ey,r in ((234,108,29),(356,100,24)):
        d.ellipse([ex-r-2,ey-r*.8-2,ex+r+2,ey+r*.8+2],fill=C('262c34')); d.ellipse([ex-r,ey-r*.8,ex+r,ey+r*.8],fill=C('f2ead4'))
        gx,gy=-.35*r*.5,.8*r*.42
        d.ellipse([ex+gx-r*.3,ey+gy-r*.3,ex+gx+r*.3,ey+gy+r*.3],fill=C('c8862c')); d.ellipse([ex+gx-r*.17,ey+gy-r*.17,ex+gx+r*.17,ey+gy+r*.17],fill=C('181018'))
        d.ellipse([ex+gx-r*.2,ey+gy-r*.22,ex+gx-r*.08,ey+gy-r*.1],fill=C('ffffff'))
        d.chord([ex-r-2,ey-r*.8-2,ex+r+2,ey+r*.8+2],200,340,fill=C(G.SK2))
    return h.crop((140,0,620,360))
def build():
    W,H=LW*S,LH*S
    sky=art.sky([(0,'0e1438'),(.2,'26346c'),(.4,'5a5c98'),(.55,'c490a4'),(.68,'f4c09c'),(1,'f8dcb4')],LW,LH)
    for k,(im,x,y,v) in enumerate(B.CLOUDS[:5]): put(sky,im,(x*.7+k*61)%330-40,120+k*64)
    c=sky.resize((W,H),Image.NEAREST)
    hd=colossus(); k=2.0; hd=hd.resize((int(hd.width*k),int(hd.height*k)),Image.LANCZOS)
    a=np.array(hd); n=np.arange(hd.height); fade=np.minimum(np.clip(n/110,0,1)**1.4,np.clip((hd.height-n)/150,0,1))[:,None]; a[...,3]=(a[...,3]*fade).astype(np.uint8); hd=Image.fromarray(a)
    put(c,hd,300,690)
    hz=Image.new('RGBA',(W,H),(0,0,0,0)); hdz=ImageDraw.Draw(hz)
    for i in range(300): hdz.rectangle([0,1000+i,W,1001+i],fill=(236,170,150,int(150*(i/300)**1.3)))
    c.alpha_composite(hz)
    st=art.new(LW,LH)
    put(st,G.M1.crop((860,120,1220,450)),0,285); put(st,G.M2.crop((420,120,780,450)),0,345)
    put(st,G.MID.crop((520,330,880,450)),0,452)
    gr,ys=B.land(LW,[(0,500),(LW,492)],'4c6438',['3a5030','6c8440','98984c','2c4028'],77,h=LH,wob=2,blades=('3f6b36','6d8f3a','a3a845','2c4d33','c7a94a'),dens=1.5,flowers=60)
    put(st,gr,0,0); c.alpha_composite(st.resize((W,H),Image.NEAREST))
    # warm light from the low sun
    glow=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(glow).ellipse([-300,1180,900,1780],fill=(255,190,120,70)); c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90)))
    # travellers at a crisp 4x
    hero=A.hero(2,'idle',1.2); cat=A.cat('sit',1.0,front=True); s4=lambda im:im.resize((im.width*4,im.height*4),Image.NEAREST)
    d=ImageDraw.Draw(c)
    for x,w in ((400,70),(780,56)): d.ellipse([x-w,1545,x+w,1575],fill=(20,32,24,120))
    put(c,s4(hero),400-62*4,1560-113*4); put(c,s4(cat),790-36*4,1566-54*4)
    return c
def main(out):
    c=build(); H=c.height
    a=np.asarray(c.convert('RGB')).astype(np.float32); y=np.linspace(-1,1,H)[:,None,None]; x=np.linspace(-1,1,c.width)[None,:,None]
    a*=1-.3*(y**2*.7+x**2*.6); a[:int(H*.3)]*=np.linspace(.78,1,int(H*.3))[:,None,None]
    c=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
    l=ig.LOGO; l=l.resize((int(l.width*1.18),int(l.height*1.18)),Image.LANCZOS); c.alpha_composite(l,((1080-l.width)//2,330))
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf',54); d=ImageDraw.Draw(c); tx='Сарчашмаро ту ёб'
    d.text((540+2,602+3),tx,font=f,fill=(0,0,0,150),anchor='mm'); d.text((540,602),tx,font=f,fill=(255,244,220,255),anchor='mm')
    c.convert('RGB').save(out)
if __name__=='__main__': main(sys.argv[1])
