import sys,os,json,math,random,numpy as np
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT+'/ep1')
sys.path[:0]=[ROOT+'/art',ROOT+'/ep1']
from PIL import Image,ImageDraw
import art,rig,rig8,cast2,alive as A,tj_bg as B,render as R1,tj_giant as TG
from art import rgb
from rig import P
from bg import fbm
from zones import Z
C=B.C; OUT=ROOT+'/ep1/web/a/'; MAN={}
def save(name,im,q=True): im.save(OUT+name+'.png',optimize=True)
def atlas(name,anims,cw,ch,ax,ay):
    n=max(len(v) for v in anims.values()); S=Image.new('RGBA',(cw*n,ch*len(anims)),(0,0,0,0)); meta={'w':cw,'h':ch,'ax':ax,'ay':ay,'rows':{}}
    for r,(k,fr) in enumerate(anims.items()):
        for i,f in enumerate(fr): S.paste(f,(i*cw,r*ch))
        meta['rows'][k]=[r,len(fr)]
    save(name,S); MAN[name]=meta
# ---------- hero ----------
def pz(legs,arms,lean=0,hip=0,t=0.5,**k): return A.pose(legs,arms,lean,hip,t,**k)[0]
TAU=2*math.pi
H={}
H['idle']=[A.hero(2,'idle',t=i*.2) for i in range(24)]
H['walk']=[A.hero(2,'walk',.5,i*TAU/16) for i in range(16)]
H['run']=[A.hero(2,'run',.5,i*TAU/16) for i in range(16)]
H['jump']=[pz(((1.25,1.7),(-.35,1.5)),((2.5-u,.3),(1.7-u*.6,.4)),.28-u*.4,0) for u in (0,.25,.5,.75,1)]
H['land']=[pz(((1.0,1.9),(.3,1.7)),((.9,.5),(.6,.5)),.4,13),pz(((.6,1.2),(.1,1.1)),((.6,.4),(.2,.4)),.25,7)]
def climb(i):
    s=math.sin(i/8*TAU); return pz(((1.1+.35*s,1.9+.3*s),(.35-.35*s,.7-.4*s)),((2.75+.25*s,.25),(2.55-.35*s,.45)),.12,2)
H['climb']=[climb(i) for i in range(8)]
def push(i,lean,arms,hip=5):
    u=i/8*TAU; return pz(((.55*math.sin(u),.45+max(0,math.cos(u))*.7),(-.55*math.sin(u),.45+max(0,-math.cos(u))*.7)),arms,lean,hip)
H['push']=[push(i,.75,((.95,.05),(.8,.1)),16) for i in range(8)]   # low and leaning: the hands meet a log or board
H['pull']=[push(i,-.12,((1.0,.1),(.85,.15)),9) for i in range(8)]
H['carry']=[push(i,.06,((.7,1.2),(.55,1.3))) for i in range(8)]
H['crouch']=[pz(((1.35+.3*math.sin(i/8*TAU),2.2),(.5-.3*math.sin(i/8*TAU),1.9)),((.9,.9),(.5,1.0)),.85,17) for i in range(8)]
H['slide']=[pz(((1.45,.15),(1.15,.55)),((2.3,.3),(-1.0,.4)),-.42,21).rotate(-18,center=(62,114),resample=Image.NEAREST)]
H['swim']=[]
for i in range(8):
    s=math.sin(i/8*TAU); im=pz(((.35*s,.25),(-.35*s,.25)),((2.9-1.8*max(0,s),.2+.5*max(0,-s)),(1.2+1.4*max(0,s),.5)),.1,0)
    H['swim'].append(im.rotate(-78,center=(62,72),resample=Image.NEAREST))
SIT=(((1.45,1.5),(1.25,1.35)),)
H['sit']=[pz(((1.55,1.45),(1.35,1.2)),((.55,.9),(.4,.9)),.1+(.012 if i in(3,4,5) else 0),24,t=i*.55,sit=False,pack=False) for i in range(8)]
H['eat']=[pz(((1.55,1.45),(1.35,1.2)),((1.0+.5*abs(math.sin(i/8*math.pi*2)),1.5+.7*abs(math.sin(i/8*math.pi*2))),(.4,.9)),.12,24,t=.5,pack=False,talk=i%2==0) for i in range(8)]
H['look']=[pz(((1.55,1.45),(1.35,1.2)),((-.5,.1),(-.7,.2)),-.3,24,t=.5,pack=False)]
H['kneel']=[pz(((1.5,1.55),(.05,1.62)),((.75+.25*math.sin(i/6*TAU),.9),(.5-.25*math.sin(i/6*TAU),.8)),.25,15) for i in range(6)]
H['reach']=[pz(((.2,.2),(-.2,.2)),((1.7,.2),(1.5,.35)),.08,0)]
H['up']=[pz(((.2,.2),(-.2,.2)),((2.8,.2),(2.6,.35)),0,0)]
H['fish']=[pz(((.45,.6),(-.35,.4)),((1.25+d,.4),(1.0+d,.55)),.18+d*.2,5) for d in (0,.05,.35,.6)]
H['raft']=[pz(((1.5,1.55),(.05,1.62)),((.95+.4*math.sin(i/8*TAU),.7),(.6+.4*math.sin(i/8*TAU),.8)),.14+.07*math.sin(i/8*TAU),15) for i in range(8)]
H['wave']=[A.hero(2,'wave',.5+i*.12) for i in range(6)]
H['back']=[A.hero(4,'idle',t=i*.4) for i in range(8)]
atlas('hero',H,130,120,62,114)
# ---------- cat ----------
K={}
K['sit']=[A.cat('sit',t=i*.2) for i in range(24)]
K['walk']=[A.cat('walk',.5,i*TAU/16) for i in range(16)]
K['run']=[A.cat('run',.5,i*TAU/16) for i in range(16)]
K['front']=[A.cat('sit',t=i*.3,front=True) for i in range(12)]
K['back']=[A.cat('back',t=i*.3) for i in range(12)]
atlas('cat',K,72,58,36,54)
bob=[A.bobo('stand',t=i*.25) for i in range(16)]; atlas('bobo',{'idle':bob},130,120,52,113)
# ---------- people & animals ----------
def folk(kind,c1,c2,k=1.6,**kw):
    return [A.folk(kind,-1,c1,c2,1,blink=(i==6),**kw).resize((int(34*k),int(44*k)),Image.NEAREST) for i in range(8)]
atlas('woman',{'sad':folk('woman','6a5478','c8506a',sad=True),'happy':folk('woman','2c8c7c','e8a83c')},54,70,26,68)
atlas('man',{'idle':folk('man','4c6ca0','d8c090'),'child':folk('girl','e87ab0','8c3c78',1.4),'boy':folk('boy','d8483c','f0d060',1.4)},54,70,26,68)
def donkey(i):
    p=P(100,76); c,d,l='8c8490','625a68','d8d0cc'; sw=math.sin(i/8*TAU); ear=1 if i==5 else 0
    for x,cc in ((28,d),(60,d),(22,c),(66,c)): p.taper((x,46),(x+1,58),9,6,cc); p.taper((x+1,58),(x,70),6,4.5,cc); p.el(x+1,72,4,2.6,'2c2428')
    p.ln([(20,36),(10,46+sw*2),(11,56+sw*3)],2.4,d); p.el(11,58+sw*3,3,4,'3c3440')
    p.el(44,42,27,15,c); p.el(45,50,19,7,l); p.poly([(26,28),(62,28),(66,38),(22,38)],'a84c3c'); p.ln([(24,36),(64,36)],2,'e8c870')
    hx,hy=82,24+sw
    p.taper((62,40),(hx-2,hy+4),20,12,c); p.el(hx,hy,10,10,c); p.taper((hx+3,hy+3),(hx+13,hy+12),12,9,c); p.el(hx+13,hy+13,6,5,l); p.el(hx+15,hy+12,1.2,1.2,'3c2c30')
    for sd,col in ((-5,d),(1,c)): p.taper((hx+sd,hy-6),(hx+sd-3+ear*3,hy-23),7,3,col); p.ln([(hx+sd,hy-9),(hx+sd-2+ear*2,hy-19)],1.6,'c89c9c')
    p.poly([(62,22),(70,12),(78,16),(68,34),(60,36)],'3c3440')
    if i==2: p.ln([(hx,hy-1),(hx+6,hy-1)],1.2,'201418')
    else: p.el(hx+3,hy-2,3,3,'fffaf0'); p.el(hx+4,hy-1.4,1.2,1.3,'201418')
    return p.done()
atlas('donkey',{'idle':[donkey(i) for i in range(8)]},100,76,48,74)
def cart():
    p=P(104,64); r=random.Random(3)
    p.poly([(6,20),(90,18),(86,42),(12,44)],'8c5a34'); p.ln([(6,20),(90,18)],3,'c8945c')
    for x in range(16,86,12): p.ln([(x,21),(x+1,42)],1,'5c3820')
    p.ln([(88,36),(103,40)],3,'6a4428')
    for i in range(16):
        x=r.uniform(14,82); y=r.uniform(7,19); k=r.uniform(5,9); p.el(x,y,k,k*.75,r.choice(['d8b468','b89048','e8cc88','c86a3c','8ca048']))
    return p.done()
def wheel(rr=17,stone=False):
    p=P(rr*2+4,rr*2+4); c=rr+2
    if stone:
        p.el(c,c,rr,rr,'8c8088'); p.el(c-3,c-3,rr*.7,rr*.7,'a8a0a4'); p.el(c,c,4,4,'3c3440')
        for a in range(8): an=a/8*TAU; p.ln([(c+math.cos(an)*6,c+math.sin(an)*6),(c+math.cos(an)*rr*.85,c+math.sin(an)*rr*.85)],1.2,'5c5260')
    else:
        p.el(c,c,rr,rr,'5c3820'); p.el(c,c,rr-3.4,rr-3.4,'a8744c'); p.el(c,c,rr-6,rr-6,'3c2418')
        for a in range(6): an=a/6*TAU; p.ln([(c,c),(c+math.cos(an)*(rr-3),c+math.sin(an)*(rr-3))],2.2,'c8945c')
        p.el(c,c,3.4,3.4,'e0b878')
    return p.done()
save('cart',cart()); save('wheel',wheel()); save('stonewheel',wheel(22,True))
def fox(i,mode):
    p=P(60,44); c,d,w='e07830','a84c20','fff0dc'; s=math.sin(i/8*TAU)
    walk=mode=='walk'
    p.taper((18,30),(7,24+s*(3 if not walk else 1)),9,11,c); p.el(6,22+s*2,5,6,w)
    if walk:
        for k,(x,o) in enumerate(((21,0),(37,2),(26,3.14),(42,5))): a=math.sin(i/8*TAU+o)*5; p.ln([(x,32),(x+a,41)],3.2,d if k>1 else c)
        p.el(30,29,15,8,c); p.el(32,33,10,4,w)
    else:
        p.el(25,34,11,8,c); p.taper((29,34),(37,26),16,11,c); p.ln([(37,30),(38,41)],3.4,d); p.ln([(33,31),(33,41)],3.4,c); p.el(37,31,4,6,w)
    hx,hy=(45,22) if walk else (39,18)
    for sd in (-1,1): p.poly([(hx+sd*7-3,hy-4),(hx+sd*7,hy-17),(hx+sd*7+4,hy-3)],c); p.poly([(hx+sd*7-1,hy-6),(hx+sd*7,hy-13),(hx+sd*7+2,hy-6)],'3a2018')
    p.el(hx,hy,10,8.4,c); p.poly([(hx,hy+1),(hx+14,hy+5),(hx+2,hy+8)],w); p.el(hx+13,hy+4.6,1.7,1.6,'241014'); p.el(hx-3,hy+4,5,3.4,w)
    for ex in (hx-1,hy*0+hx+6):
        if i==6: p.ln([(ex-2,hy-1),(ex+2,hy-1)],1,'241014')
        else: p.el(ex,hy-1.4,2.8,3,'fffaf0'); p.el(ex+.8,hy-1.1,1.2,1.3,'241014')
    return p.done()
atlas('fox',{'sit':[fox(i,'sit') for i in range(8)],'walk':[fox(i,'walk') for i in range(8)]},60,44,28,42)
def bird(i,fly):
    p=P(24,20); b,w='3c84d8','f0e8d8'
    f=math.sin(i/4*TAU)
    p.poly([(7,12),(1,9),(2,14)],'2c5ca0'); p.el(11,12,6,4.8,b); p.el(13,14,4,2.6,'f0a850'); p.el(16,8,4.4,4.2,b)
    p.poly([(19,7),(23,9),(19,10)],'e8a030'); p.el(17,7,1.8,1.8,'fffaf0'); p.el(17.4,7,.8,.8,'181018')
    if fly: p.poly([(8,11),(7,11-f*9),(15,11)],'86b8f0')
    else: p.el(9,12,4,2.6,'2c64b0'); p.ln([(10,16),(10,19)],.9,'a06030'); p.ln([(13,16),(14,19)],.9,'a06030')
    return p.done()
atlas('bird',{'sit':[bird(i,False) for i in range(4)],'fly':[bird(i,True) for i in range(4)]},24,20,12,19)
def nest():
    p=P(34,16); r=random.Random(8)
    p.el(17,9,15,6,'6a4a30')
    for _ in range(70): x=r.uniform(3,31); y=r.uniform(5,14); p.ln([(x,y),(x+r.uniform(-6,6),y+r.uniform(-2,2))],.8,r.choice(['a88450','8c6838','c8a468','544028']))
    p.el(17,5,9,2.4,'3c2c1c'); return p.done()
save('nest',nest())
def thorn(br,awake):
    p=P(230,130); r=random.Random(12); b='4c3c48'
    p.el(100,92-br,88,34+br,b); p.el(96,82-br,74,30,'5c4854')
    for i in range(190):
        a=r.uniform(math.pi*.98,math.pi*2.02); rr=r.uniform(.55,1.0); x=100+math.cos(a)*86*rr; y=96-br+math.sin(a)*(40+br)*rr
        L=r.uniform(12,30)*(1.25 if awake else 1); dx,dy=math.cos(a)*L-L*.35,math.sin(a)*L
        p.taper((x,y),(x+dx,y+dy),r.uniform(3,6),.6,r.choice(['8c6c60','a88870','6c5058','c4a488','3c2c38']))
    p.el(178,100-br*.5,34,24,'8c6a64'); p.taper((190,102),(224,114),30,12,'a8847a'); p.el(224,113,8,7,'3c2430'); p.el(221,111,2,1.6,'b89098')
    for x in (60,120,160): p.el(x,122,14,6,'6c5058')
    if awake:
        p.el(188,88,11,11,'fff4d0'); p.el(191,89,3,5,'c82c20'); p.ln([(176,74),(200,80)],4,'3c2c38'); p.poly([(192,116),(220,121),(196,124)],'2c141c')
        for x in (196,204,212): p.poly([(x,117),(x+3,117),(x+1.5,122)],'fff0d0')
    else: p.ln([(180,90),(188,94),(198,90)],2.4,'3c2430'); p.ln([(194,116),(214,119)],1.6,'3c2430')
    return p.done()
atlas('thorn',{'sleep':[thorn(0,False),thorn(1,False),thorn(3,False),thorn(4,False)],'awake':[thorn(4,True),thorn(6,True)]},230,130,115,126)
# ---------- the tree-washer: face of bark among the crowns (eyes are drawn live) ----------
def washer():
    p=P(420,340); r=random.Random(31)
    p.poly([(90,40),(180,6),(300,20),(372,110),(356,220),(300,300),(236,340),(160,336),(96,280),(58,190),(60,110)],'8c6a4c')
    p.poly([(300,20),(372,110),(356,220),(300,300),(236,340),(280,260),(318,170),(300,90),(270,30)],'6c4c38')
    for i in range(240):
        x=r.uniform(70,360); y=r.uniform(40,320); pts=[(x,y)]
        for _ in range(r.randint(2,5)): x+=r.uniform(-4,4); y+=r.uniform(7,16); pts.append((x,y))
        p.ln(pts,r.uniform(1,2.4),r.choice(['5c3c2c','a8845c','74543c','b89870']))
    p.el(148,142,46,40,'4c3228'); p.el(274,136,40,36,'4c3228')
    p.poly([(196,110),(224,112),(240,210),(250,232),(228,248),(196,246),(178,232),(192,210)],'9c7a58'); p.el(198,238,8,5,'3c2820'); p.el(230,238,7,5,'3c2820')
    p.ln([(150,282),(188,296),(236,296),(276,278)],7,'3c2820'); p.ln([(152,276),(190,288),(236,288),(274,272)],3,'b89870')
    cols=['2c5a38','3c7a40','5c9a48','8cbc50','bcd468','d8a840']
    for _ in range(1500):
        a=r.uniform(0,TAU); x=r.gauss(215,110); y=r.gauss(40,32)
        if y>96 and 90<x<340: continue
        k=r.uniform(4,10); p.poly([(x-k,y),(x,y-k*.7),(x+k,y),(x,y+k*.7)],cols[min(5,max(0,int((80-y)/22+r.uniform(0,2.4))))])
    for cx in (148,274):
        for _ in range(80): x=r.gauss(cx,22); y=r.gauss(94,6); p.poly([(x-5,y),(x,y-4),(x+5,y),(x,y+4)],r.choice(cols[:4]))
    for sd,x0 in ((-1,100),(1,320)):
        for _ in range(26): x=r.gauss(x0,22); y=r.uniform(240,330); p.ln([(x,y),(x+sd*r.uniform(2,14),y+r.uniform(18,40))],r.uniform(1.4,4),r.choice(['5c3c2c','74543c','4c6a34']))
    return TG.tex(p.done(),32,.24)
save('washer',washer()); MAN['washer']={'eyes':[[148,142,32],[274,136,27]]}
def whand():
    p=P(260,150)
    p.taper((260,30),(150,70),70,44,'6c4c38'); p.taper((200,48),(120,86),40,36,'8c6a4c'); p.el(110,90,30,26,'8c6a4c')
    for i,(a,b) in enumerate((((96,78),(48,92)),((96,92),(46,112)),((104,104),(62,128)),((122,110),(96,136)))): p.taper(a,b,15,7,['8c6a4c','8c6a4c','74543c','74543c'][i])
    p.poly([(22,86),(84,80),(94,116),(60,142),(46,124),(24,136),(30,112)],'e8ecf0'); p.poly([(50,90),(84,80),(94,116),(70,130)],'b8c8dc')
    for x in (34,52,70): p.ln([(x,90),(x+6,126)],1.4,'9cb0cc')
    return TG.tex(p.done(),33,.2)
save('washhand',whand())
# ---------- stone mason from the road ----------
save('mason',TG.HEAD); save('masonhand',TG.HAND)
u,ux,uy=TG.upper(852,200); save('masonarm',u); MAN['masonarm']={'x':int(ux),'y':int(uy)}
# ---------- the old turtle of the deep ----------
def turtle(i):
    p=P(380,200); r=random.Random(41); f=math.sin(i/6*TAU)*12
    skin,sd,sl='6c9a7c','47705e','a0c4a0'
    p.taper((100,130),(44,150+f),44,18,sd); p.taper((250,130),(236,184+f*.6),40,16,sd)
    p.taper((262,112),(318,96),52,40,skin); p.el(332,94,38,30,skin); p.el(342,84,22,16,sl); p.poly([(352,104),(378,108),(354,118)],skin); p.ln([(332,114),(368,112)],3,sd)
    p.el(176,112,126,66,'4c5c3c'); p.el(170,98,112,56,'6a7a48')
    for row,(y,n) in enumerate(((62,4),(92,6),(124,6))):
        for k in range(n):
            x=170+(k-(n-1)/2)*(36 if row else 34)+r.uniform(-4,4); yy=y+abs(k-(n-1)/2)*3; rr=r.uniform(14,18)
            pts=[(x+math.cos(a)*rr*1.1,yy+math.sin(a)*rr*.85) for a in np.linspace(0,TAU,7)[:-1]]
            p.poly(pts,r.choice(['8a9a58','7c8c50','a0a864'])); p.ln(pts+pts[:1],2,'3c4830'); p.el(x-3,yy-3,rr*.35,rr*.25,'c0c87c')
    p.ln([(58,132),(176,162),(296,128)],7,'c8b878')
    p.taper((128,140),(92,186-f),48,18,skin); p.taper((236,140),(290,176-f),44,16,skin)
    for _ in range(120): x=r.uniform(60,300); y=r.uniform(40,120); p.el(x,y,r.uniform(1,4),r.uniform(1,3),r.choice(['4c7a4c','86a860','3c6a50']))
    return TG.tex(p.done(),42,.16)
atlas('turtle',{'swim':[turtle(i) for i in range(6)]},380,200,190,110); MAN['turtle']['eye']=[340,84,15]
# ---------- the lantern keeper: only a hand and its light ----------
def lhand():
    p=P(200,190)
    p.taper((200,0),(112,62),74,40,'5c5470'); p.taper((150,28),(100,70),34,30,'746c8c'); p.el(96,74,28,24,'746c8c')
    for a,b,c in (((80,66),(52,74),(50,94)),((82,80),(60,94),(62,110)),((96,90),(80,108),(84,120))): p.taper(a,b,15,11,'746c8c'); p.taper(b,c,11,7,'5c5470')
    p.ln([(58,86),(58,112)],3,'c89c50'); p.poly([(36,118),(80,118),(72,108),(44,108)],'8c6030'); p.poly([(40,120),(76,120),(80,164),(36,164)],'ffe488'); p.poly([(48,126),(68,126),(70,158),(46,158)],'fff8d0')
    for x in (40,58,76): p.ln([(x,120),(x+(x-58)*.2,164)],3,'8c6030')
    p.poly([(32,164),(84,164),(76,176),(40,176)],'8c6030')
    return TG.tex(p.done(),51,.18)
save('lhand',lhand())
# ---------- props ----------
def pr(w,h,fn,tx=None):
    p=P(w,h); fn(p); im=p.done(); return TG.tex(im,tx,.2) if tx else im
def logf(p):
    p.poly([(8,4),(56,4),(56,30),(8,30)],'9a6438'); p.el(8,17,7,13,'6c4428'); p.el(56,17,7,13,'e0b878'); p.el(56,17,4.4,9,'b8874c'); p.el(56,17,2,4,'7c5430')
    for y in (8,14,21,26): p.ln([(14,y),(50,y+1)],1,'5c3820')
save('log',pr(66,34,logf))
def stick(p): p.ln([(2,11),(14,6),(28,8)],3,'7a5232'); p.ln([(12,7),(18,1)],2,'7a5232'); p.ln([(20,7),(25,12)],1.6,'9a6c40')
save('stick',pr(30,14,stick))
def boughs(p):
    r=random.Random(61); 
    for _ in range(30): x=r.uniform(4,44); y=r.uniform(5,18); p.ln([(x,y),(x+r.uniform(-10,10),y+r.uniform(-4,4))],1.8,r.choice(['7a5232','8c6c40','5c3c24']))
    for _ in range(40): x=r.uniform(4,44); y=r.uniform(3,16); p.el(x,y,2.2,1.4,r.choice(['6d8f3a','a3a845','3f6b36']))
save('boughs',pr(50,22,boughs))
def shape(kind,col,hole=False):
    def f(p):
        c='2c2430' if hole else col; l='4c4458' if hole else 'd8ccc0'
        if kind==0: p.el(20,20,17,17,c); (None if hole else p.el(15,14,8,6,l))
        elif kind==1: p.poly([(20,2),(38,36),(2,36)],c); (None if hole else p.poly([(20,6),(12,22),(20,24)],l))
        else: p.poly([(4,5),(36,4),(37,36),(3,37)],c); (None if hole else p.poly([(6,7),(33,7),(30,12),(11,12),(10,30),(6,33)],l))
    return pr(40,40,f,None if hole else 70+kind)
for i,col in enumerate(('a08c80','8c8498','b09870')): save(f'shape{i}',shape(i,col)); save(f'hole{i}',shape(i,col,True))
def chime(col,hi):
    def f(p):
        p.poly([(2,58),(9,26),(13,36),(18,2),(25,30),(29,22),(34,58)],col); p.poly([(18,2),(14,30),(18,58),(8,58),(9,26),(13,36)],hi)
    return pr(36,60,f)
for i,(a,b) in enumerate((('3c6ca8','86bcec'),('8c4888','d894c8'),('3c8c60','90d49c'),('b0782c','ecc470'))): save(f'chime{i}',chime(a,b))
def plank(p): p.poly([(2,2),(134,2),(134,11),(2,11)],'8c5a34'); p.ln([(2,3),(134,3)],2,'c8945c'); [p.ln([(x,7),(x+12,7)],1,'5c3820') for x in range(10,120,22)]; [p.el(x,6,1.5,1.5,'d8d0c4') for x in (8,128)]
save('plank',pr(136,13,plank))
def rrock(s):
    def f(p): TG.boulder(p,22,18,19,13,s)
    return pr(46,34,f,s)
for i in range(3): save(f'rock{i}',rrock(90+i))
save('slab',TG.SLAB); save('rocks3',TG.ROCKS[0])
def apple(p): p.el(7,8,5.4,5.2,'e8483c'); p.el(5,6,1.8,1.6,'ffb0a0'); p.ln([(7,3),(9,1)],1,'5c3820'); p.el(10,3,2.4,1.3,'6aa83c')
save('apple',pr(14,15,apple))
def sapling(n):
    def f(p):
        r=random.Random(5)
        if n==0: p.ln([(30,70),(30,56)],2,'6a4a30'); [p.el(30+sx*4,56+sy,4,2.4,'86bc48') for sx,sy in ((-1,0),(1,-2))]
        else:
            top=70-[0,0,36,60][n+0] if n<4 else 10
            p.taper((30,70),(31,top+8),4+n*2,2,'6a4a30')
            for _ in range(n*90):
                x=r.gauss(30,5+n*4); y=r.gauss(top,3+n*3); p.el(x,y,r.uniform(1.4,3),r.uniform(1,2.2),r.choice(['3c7a38','5c9c40','86bc48','b4d860']))
            if n==3:
                for _ in range(24): p.el(r.gauss(30,13),r.gauss(top+3,9),1.6,2,'5c2468')
    return pr(60,72,f)
atlas('sapling',{'g':[sapling(i) for i in (0,2,3)]},60,72,30,70)
atlas('fish',{'a':[rig.fish(3,i/6*TAU) for i in range(6)],'b':[rig.fish(8,i/6*TAU) for i in range(6)],'c':[rig.fish(21,i/6*TAU) for i in range(6)]},44,24,22,12)
def lilyrock(p): p.el(20,8,18,6,'6a7468'); p.el(17,6,13,4,'9aa494'); p.el(25,5,7,2.4,'5c8c48')
save('stepstone',pr(40,16,lilyrock))
# the thing that sits on the source, far away
def colossus():
    p=P(300,150); c,d='4c4668','3a3454'
    p.poly([(10,150),(30,100),(70,66),(104,70),(120,38),(160,22),(196,34),(208,66),(240,74),(276,108),(294,150)],c)
    p.poly([(160,22),(196,34),(208,66),(240,74),(276,108),(294,150),(210,150),(180,80)],d)
    p.ln([(126,60),(140,64),(154,60)],3,'241e38'); p.ln([(172,58),(184,62),(196,58)],3,'241e38'); p.ln([(130,92),(160,100),(190,92)],4,'241e38')
    p.poly([(40,150),(90,104),(150,118),(100,150)],d)
    return p.done()
save('colossus',colossus())

import json
from zones import Z
json.dump({'zones':Z,'sprites':MAN},open(ROOT+'/ep1/web/data.json','w'),separators=(',',':'))
