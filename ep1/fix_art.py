# complete the giants that used to be cut flat by their sprite edge, and paint the limbs that join hands to bodies
import sys,random,json,math
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[ROOT+'/art',ROOT+'/ep1']; os.chdir(ROOT+'/ep1')
from PIL import Image
import rig, tj_giant as TG
TAU=math.tau
def mason():
    o=Image.open('orig/mason.png').convert('RGBA'); W,H=o.width,o.height+90
    p=rig.P(W,H); r=random.Random(901)
    p.poly([(176,100),(178,68),(196,40),(230,20),(276,10),(330,13),(368,28),(390,52),(398,100)],TG.SKIN)
    p.poly([(330,13),(368,28),(390,52),(398,100),(358,100),(356,60),(338,34),(306,16)],TG.SK2)
    p.poly([(176,100),(178,68),(196,40),(230,20),(210,50),(196,100)],TG.SKL)
    c=TG.tex(p.done(),822); c.alpha_composite(o,(0,90))
    q=rig.P(W,H)
    TG.mossy(q,r,292,20,52,8,170,7); TG.mossy(q,r,226,34,20,9,60,6); TG.mossy(q,r,360,40,18,11,55,6); TG.mossy(q,r,300,90,74,6,70,5)
    for _ in range(16): x=r.uniform(196,380); y=r.uniform(40,96); q.ln([(x,y),(x+r.uniform(-8,8),y+r.uniform(6,18))],.9,TG.SK3)
    c.alpha_composite(TG.tex(q.done(),903)); c.save('web/a/mason.png',optimize=True)
def leaf(p,r,x,y,k,col): p.poly([(x-k,y),(x,y-k*.7),(x+k,y),(x,y+k*.7)],col)
def washer():
    o=Image.open('orig/washer.png').convert('RGBA'); W,H=o.width+100,o.height+100
    cols=['2c5a38','3c7a40','5c9a48','8cbc50','bcd468','d8a840']
    def crown(seed,n,cy,sx,sy,lo,hi):
        p=rig.P(W,H); r=random.Random(seed); k0=0
        while k0<n:
            x=r.gauss(260,sx); y=r.gauss(cy,sy)
            if ((x-260)/236)**2+((y-132)/116)**2>1 or not lo<y<hi: continue
            k0+=1; leaf(p,r,x,y,r.uniform(4,10),cols[min(5,max(0,int((150-y)/24+r.uniform(0,2.4))))])
        return TG.tex(p.done(),seed,.24)
    c=crown(911,1700,104,112,42,0,170); c.alpha_composite(o,(50,100)); c.alpha_composite(crown(912,330,108,106,14,86,140))
    c.save('web/a/washer.png',optimize=True)
    d=json.load(open('orig/data.json'))['sprites']['washer']
    D=json.load(open('web/data.json')); D['sprites']['washer']={**d,'eyes':[[x+50,y+100,s] for x,y,s in d['eyes']]}
    json.dump(D,open('web/data.json','w'),ensure_ascii=False,separators=(',',':'))
mason(); washer()
# seamless skins for the smooth arms the game bends by itself
def skin(name,base,marks,seed,n=420,lines=True):
    from PIL import ImageDraw
    from tj_bg import C
    S=96; im=Image.new('RGBA',(S*3,S*3),C(base)); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(n):
        x=r.uniform(0,S); y=r.uniform(0,S); c=C(r.choice(marks)); a=r.uniform(1,3.4); L=r.uniform(4,15)
        for i in range(3):
            for j in range(3):
                X,Y=x+i*S,y+j*S
                if lines: d.line([X,Y,X+L,Y+a-2],fill=c,width=1)
                else: d.ellipse([X-a,Y-a*.7,X+a,Y+a*.7],fill=c)
    im.crop((S,S,S*2,S*2)).save(f'web/a/{name}.png',optimize=True)
skin('skin_s','5c6a68',['424e54','7c8a80','4c5a58','6c7a74'],931,520,False)
skin('skin_w','6c4c38',['4c3228','8c6a4c','5c3c2c','a8845c'],932,300)
skin('skin_l','5c5470',['453e58','746c8c','544c66'],933,300,False)
