import sys,random,math,json,numpy as np
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT+'/ep1')
sys.path[:0]=[ROOT+'/art',ROOT+'/ep1']
from PIL import Image,ImageDraw
import art,tj_giant as TG
from art import rgb
from rig import P
OUT='web/a/'
W,H=560,460
def C(h,a=255): return rgb(h)+(a,) if len(rgb(h))==3 else rgb(h)
def colo():
    r=random.Random(910); p=P(W,H)
    # shoulders
    p.poly([(0,460),(14,398),(66,352),(150,334),(190,372),(370,372),(412,330),(492,346),(544,392),(560,460)],'5a5474')
    p.poly([(370,372),(412,330),(492,346),(544,392),(560,460),(420,460)],'47425e')
    # head
    head=[(150,360),(128,300),(112,230),(118,160),(142,104),(180,68),(232,46),(300,40),(362,56),(410,92),(436,146),(446,222),(432,300),(404,368),(350,410),(280,424),(206,408)]
    p.poly(head,'6c6486'); p.poly([(362,56),(410,92),(436,146),(446,222),(432,300),(404,368),(350,410),(374,320),(384,200),(370,120)],'55506e')
    p.poly([(150,150),(180,96),(240,70),(210,110),(176,150),(150,230),(136,290),(128,220)],'827a9c')
    # ears like split boulders
    p.poly([(112,190),(86,182),(74,214),(80,262),(104,286),(120,270)],'625a7c'); p.poly([(94,204),(86,230),(98,264),(106,236)],'3c3652')
    p.poly([(444,188),(470,178),(484,214),(476,262),(452,284),(436,268)],'4c4664'); p.poly([(462,202),(470,230),(458,260),(452,230)],'332e48')
    # eye hollows (the game draws the living eyes exactly inside)
    for x,y in ((214,202),(338,200)):
        p.el(x,y+2,45,33,'474060'); p.el(x,y,38,27,'2a2440')
    # brow ledges
    p.poly([(150,178),(176,146),(236,150),(266,172),(236,164),(184,162)],'8a82a4'); p.poly([(284,170),(314,148),(376,144),(404,176),(366,160),(318,162)],'8a82a4')
    # nose, a leaning crag
    p.poly([(262,186),(290,186),(312,274),(296,298),(256,298),(240,276)],'7a7296'); p.poly([(290,186),(312,274),(296,298),(280,268)],'514a6a'); p.el(258,288,8,5,'35304c'); p.el(295,288,8,5,'35304c')
    # mouth
    p.poly([(216,340),(244,330),(276,336),(310,330),(342,340),(314,352),(244,352)],'2c2640'); p.ln([(222,357),(276,364),(334,356)],6,'857d9e')
    # cracks and strata
    for _ in range(70):
        x=r.uniform(130,430); y=r.uniform(70,400)
        if any(abs(x-ex)<56 and abs(y-200)<42 for ex in (214,338)) or (225<x<330 and 180<y<366): continue
        pts=[(x,y)]
        for k in range(r.randint(2,4)): x+=r.uniform(-14,14); y+=r.uniform(4,16); pts.append((x,y))
        p.ln(pts,r.choice((1.5,2,3)),r.choice(['47405e','47405e','8c84a6']))
    im=p.done(); im=TG.tex(im,911,.22); d=ImageDraw.Draw(im)
    def dots(cx,cy,rx,ry,n,cols,s=(1,4)):
        for _ in range(n):
            x=r.gauss(cx,rx); y=r.gauss(cy,ry)
            if 0<x<W-4 and 0<y<H-4: w=r.uniform(*s); d.ellipse([x,y,x+w,y+w*.75],fill=rgb(r.choice(cols))+(255,))
    # snow cap resting on the crown
    d.polygon([(168,80),(196,60),(232,46),(300,40),(362,56),(400,84),(378,94),(362,82),(344,108),(322,84),(300,96),(276,78),(252,112),(236,86),(214,96),(196,80)],fill=(232,236,246,255))
    d.polygon([(300,40),(362,56),(400,84),(378,94),(362,82),(344,108),(330,70)],fill=(190,196,224,255))
    dots(250,66,34,9,160,['ffffff','d4dcf0'],(1,3))
    # moss brows, beard of grass and hanging roots
    for cx,cy in ((204,154),(350,152)): dots(cx,cy,24,5,260,['3c5c40','557c48','7c9c50','2c4434'],(2,5))
    for _ in range(300):
        x=r.gauss(278,52); L=r.uniform(20,74)*max(.25,1-abs(x-278)/130); y=r.uniform(366,386)+abs(x-278)*-.12
        d.line([x,y,x+r.uniform(-6,6),y+L*.6,x+r.uniform(-9,9),min(H-3,y+L)],fill=rgb(r.choice(['4c6444','6c8450','94a25c','b8b480','3c4c3c']))+(255,),width=r.choice((1,2,2,3)))
    for cx,cy,rx,ry,n in ((70,372,34,12,380),(496,366,30,12,300),(140,346,20,7,150),(420,344,18,7,140),(108,150,6,14,60),(442,140,7,14,60)): dots(cx,cy,rx,ry,n,['33503c','4a6c44','6f8c4c','9aaa5c'],(2,5))
    for x,y,h in ((36,386,62),(60,368,92),(92,360,54),(486,352,80),(520,372,56),(130,126,36),(426,112,40)): art.juniper(d,r,x,y,h)
    im.save(OUT+'colo.png',optimize=True)
colo()
# the old tree's own hand, the same strong fingers grown in wood
h=np.array(Image.open(OUT+'masonhand.png').convert('RGBA')).astype(float)
lum=h[...,:3]@[.3,.55,.15]; t=np.clip(lum/165,0,1.4)[...,None]; h[...,:3]=np.clip(t*np.array([128,92,62]),0,255)
Image.fromarray(h.astype(np.uint8)).save(OUT+'treehand.png',optimize=True)
