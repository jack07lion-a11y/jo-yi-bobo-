# Episode 2: every creature is drawn on its own, with its own animation frames.
import math,random,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[ROOT+'/art']
from rig import P
TAU=2*math.pi
def S(i,n): return math.sin(i/n*TAU)

def hoopoe(i,mode):
    """ҳудҳуд: cinnamon body, black-and-white wings, a fan crest and a long curved beak"""
    p=P(54,48); c,d,l='d8884c','a85c34','f0c890'; s=S(i,8)
    crest=1 if (mode!='fly' and i%8 in (3,4,5)) else 0
    if mode=='trap': c,d,l='a8704c','7c4a30','c8a07c'
    if mode=='fly':
        w=S(i,6)
        p.poly([(18,26),(6,24-w*14),(24,22-w*16),(32,25)],'282028')
        for k in range(4): p.ln([(10+k*5,24-w*12+k*1.2),(12+k*5,22-w*13)],1.8,'f4ecdc')
        p.poly([(22,27),(14,20+w*8),(36,24)],d)
    # tail with the white band
    p.poly([(8,27),(18,25),(20,33),(10,36)],'2c2430'); p.poly([(10,29),(17,28),(18,31),(11,33)],'f4ecdc')
    p.el(26,28,12,8,c); p.el(27,32,9,4.6,l)                      # body, belly
    if mode!='fly':
        p.poly([(15,25),(28,22),(36,27),(28,32),(14,32)],'282028')   # folded wing
        for k in range(4): p.ln([(16+k*4.6,25.5+k*.8),(18+k*4.6,31)],1.5,'f4ecdc')
        p.ln([(24,36),(23,44)],1.4,'5c4430'); p.ln([(29,36),(30,44)],1.4,'5c4430'); p.ln([(21,44),(25,44)],1.2,'5c4430'); p.ln([(29,44),(33,44)],1.2,'5c4430')
    hx,hy=37,19+(s*.5 if mode=='sit' else 0)
    p.taper((30,25),(hx-1,hy+3),9,7,c); p.el(hx,hy,7,6.4,c)
    # the crest: orange fan with black tips; lifts when it is excited
    n=7; up=1.0 if crest else .45
    for k in range(n):
        a=-2.0+k*.42+(.18 if crest else 0); L=(9+(2 if crest else 0)) if k not in (0,6) else 7
        ex=hx-2+math.cos(a)*L*up*1.05; ey=hy-4+math.sin(a)*L*up*1.15
        p.ln([(hx-1+math.cos(a)*3,hy-3+math.sin(a)*3),(ex,ey)],2.2,'e49a5c'); p.el(ex,ey,1.5,1.5,'1c1820')
    p.poly([(hx+5,hy-1.5),(hx+17,hy+2),(hx+16,hy+3.4),(hx+5,hy+2.6)],'3c3036'); p.ln([(hx+5,hy+.4),(hx+16,hy+2.6)],.9,'1c1820')   # long beak
    if mode=='trap' and i%8 in (2,3): p.ln([(hx+1,hy-1.5),(hx+4,hy-1.5)],1,'1c1820')
    elif i%24==7: p.ln([(hx+1,hy-1.5),(hx+4,hy-1.5)],1,'1c1820')
    else: p.el(hx+2.5,hy-1.5,1.9,1.9,'fffaf0'); p.el(hx+3,hy-1.4,1,1,'181018')
    return p.done()

def hedgehog(i,mode):
    p=P(56,34); s=S(i,8); r=random.Random(5)
    if mode=='curl':
        p.el(26,22,14,12,'5c4430')
        for k in range(46):
            a=r.uniform(-3.14,0.2); L=r.uniform(14,18); p.ln([(26+math.cos(a)*10,22+math.sin(a)*8),(26+math.cos(a)*L,22+math.sin(a)*(L-3))],1.4,r.choice(['3c2c24','7c6048','a88c68','4c382c']))
        return p.done()
    for x,o in ((16,0),(22,3.1),(34,1.5),(40,4.6)):
        a=math.sin(i/8*TAU+o)*2.6 if mode=='walk' else 0; p.ln([(x,28),(x+a,32.4)],2.4,'c89c88')
    p.el(26,22,15,10.5,'5c4430')
    for k in range(70):
        a=r.uniform(-3.5,.35); L=r.uniform(15.5,19.5); X=26+math.cos(a)*10; Y=24+math.sin(a)*8
        p.ln([(X,Y),(26+math.cos(a)*L,24+math.sin(a)*(L-5)+ (s*.3 if k%3==0 else 0))],1.5,r.choice(['3c2c24','7c6048','a88c68','4c382c','d8c4a0']))
    p.poly([(36,20),(49,25+s*.4),(37,30)],'d8b496'); p.el(49,25.4+s*.4,1.7,1.5,'181018')
    p.el(39,22,3,3,'fffaf0') if i%20==9 else None
    p.el(41,22.6,1.8,1.9,'181018'); p.el(41.5,22.2,.6,.6,'fffaf0'); p.el(38,20,2,2.6,'d8b496')
    return p.done()

def owl(i,mode):
    """бӯм on a branch: big round face, ear tufts, slow blink, a turn of the head"""
    p=P(64,72); tilt=S(i,24)*3 if mode=='sit' else 0; r=random.Random(9)
    p.ln([(0,64),(60,62)],5,'4c382c'); p.ln([(48,60),(60,52)],2.4,'4c382c')
    p.el(32,44,16,21,'7c6048'); p.el(32,50,10,14,'d8c4a0')
    for k in range(22): x=32+r.uniform(-8,8); y=40+r.uniform(2,22); p.ln([(x-1.5,y),(x,y+2.4),(x+1.5,y)],.9,'8c704c')
    p.poly([(15,38),(20,30),(21,56),(16,58)],'5c4838'); p.poly([(49,38),(44,30),(43,56),(48,58)],'5c4838')
    p.ln([(26,62),(26,66)],2,'e0a050'); p.ln([(38,62),(38,66)],2,'e0a050')
    hx,hy=32+tilt,24
    for sd in (-1,1): p.poly([(hx+sd*9,hy-8),(hx+sd*13,hy-18),(hx+sd*5,hy-12)],'5c4838')
    p.el(hx,hy,15,13,'8c7050'); p.poly([(hx,hy-4),(hx-12,hy+4),(hx,hy+12),(hx+12,hy+4)],'e0d0b0')
    for sd in (-1,1):
        ex=hx+sd*7
        p.el(ex,hy-1,7,7,'f4ead0'); p.el(ex,hy-1,5.4,5.4,'e8a838')
        if i%24 in (11,12,13): p.el(ex,hy-1,7,7,'8c7050'); p.ln([(ex-5,hy-1),(ex+5,hy-1)],1.2,'181018')
        else: p.el(ex+(sd*.4),hy-.6,3,3,'181018'); p.el(ex-.8,hy-2.2,1,1,'fffaf0')
    p.poly([(hx-2,hy+2),(hx+2,hy+2),(hx,hy+8)],'c88c3c')
    return p.done()

def tortoise(i,mode):
    """сангпушт: an old, huge shell with mossy scutes; the head comes out slowly"""
    p=P(110,70); s=S(i,12); r=random.Random(21); walk=mode=='walk'
    for x,o in ((30,0),(46,3.1),(70,1.5),(86,4.6)):
        a=math.sin(i/12*TAU+o)*3 if walk else 0
        p.taper((x,50),(x+a,63),12,9,'8c8c4c'); p.el(x+a+1,64,6,2.8,'6c6c3c')
    hx=96+(math.sin(i/12*TAU)*3 if walk else 0)+(4 if mode=='talk' else 0)
    p.taper((84,40),(hx-2,38),13,11,'8c9450'); p.el(hx,38,8.4,7.6,'9ca458'); p.poly([(hx+4,40),(hx+12,41),(hx+4,45)],'8c9450')
    p.el(hx+3,35,1.8,1.9,'181018'); p.ln([(hx+1,32),(hx+6,33)],1.2,'6c7440')
    for k in range(5): p.ln([(hx-5+k*2,32),(hx-4+k*2,36)],.7,'7c8444')
    p.poly([(14,48),(20,28),(40,14),(66,12),(84,24),(92,46),(88,52),(18,54)],'4c4838')
    p.poly([(20,30),(40,16),(66,14),(82,26),(60,24),(34,28)],'6c6a4c')
    cols=['76704c','8c8458','5c5a40','a09a68']
    for (x,y,w,h) in ((26,38,12,12),(42,34,14,16),(60,32,14,16),(76,36,12,14),(36,22,12,9),(54,19,14,8),(72,24,12,9)):
        p.el(x,y,w,h*.9,r.choice(cols)); p.el(x-1,y-2,w*.6,h*.4,'a8a272')
    for k in range(34): x=r.uniform(20,90); y=r.uniform(15,50); p.el(x,y,r.uniform(1,2.4),r.uniform(.8,1.5),r.choice(['5c8a3c','7ca848','3c6a34']))
    p.ln([(14,52),(92,50)],2.4,'2c2a20')
    return p.done()

def frog(i,mode):
    p=P(34,26); s=S(i,8); hop=mode=='hop'; y=0 if not hop else -abs(S(i,8))*8
    p.el(17,18+y,11,6.6,'4c8c3c'); p.el(17,21+y,8,3.6,'c4d890')
    p.taper((9,20+y),(4,24),5,4,'3c7430'); p.taper((25,20+y),(30,24),5,4,'3c7430')
    p.el(23,15+y,8,5.6,'5c9c48')
    for ex in (20,27): p.el(ex,10.4+y,3.6,3.6,'5c9c48'); p.el(ex,10+y,2.4,2.4,'f0d868'); p.el(ex+.4,10+y,1.1,1.5,'181018')
    p.ln([(21,17+y),(30,17+y)],.9,'2c5c28')
    if mode=='croak' and i%8 in (2,3,4,5): p.el(26,19,4.4,3.4+i%3*.4,'e8f0b8')
    for k in range(6): p.el(12+k*3.4,14+y+(k%2)*2,1,1,'3c7430')
    return p.done()

def mole(i,mode):
    p=P(48,34); s=S(i,8); r=random.Random(3)
    p.el(22,22,15,10,'3c3438'); p.el(24,26,9,5,'4c4448')
    for sd,xx in ((-1,32),(1,36)): p.taper((29,26),(xx+s*sd*2,31),6,8,'d89c8c'); p.ln([(xx-2+s*sd*2,32),(xx-3+s*sd*2,34)],.9,'f0e0d0'); p.ln([(xx+s*sd*2,32),(xx+s*sd*2,34)],.9,'f0e0d0'); p.ln([(xx+2+s*sd*2,32),(xx+3+s*sd*2,34)],.9,'f0e0d0')
    p.el(35,20,8,6.4,'3c3438'); p.poly([(40,19),(47,21),(40,24)],'d89c8c')
    for k in range(8): a=k/8*TAU; p.ln([(47,21.4),(47+math.cos(a)*3.4,21.4+math.sin(a)*3.4)],1,'f0a0a8')
    p.el(46.4,21.4,1.6,1.6,'f0a0a8'); p.el(37.5,18.4,.8,.8,'181018')
    return p.done()

def camel(i,mode):
    p=P(150,120); s=S(i,12); r=random.Random(31); c,d,l='c8985c','9c6c3c','e8c890'
    legs=[(40,0),(58,3.1),(100,1.6),(118,4.7)]
    for x,o in legs:
        a=math.sin(i/12*TAU+o)*(6 if mode=='walk' else 0); far=x in(58,118)
        cc=d if far else c
        p.taper((x,68),(x+a*.5,92),11,8,cc); p.taper((x+a*.5,92),(x+a,112),8,6,cc); p.el(x+a,114,6,3.4,'4c3424')
    p.el(76,64,44,22,c); p.el(76,76,34,10,l)
    p.poly([(60,48),(70,24),(84,22),(92,48)],c); p.el(76,28,10,12,c); p.el(74,24,5,6,l)  # hump
    nx=122+s*1.5
    p.taper((106,58),(nx,34),18,12,c); p.taper((nx,34),(nx+8,22),12,10,c)
    p.el(nx+12,20,10,8,c); p.poly([(nx+16,20),(nx+27,24),(nx+25,30),(nx+13,29)],l); p.el(nx+25,25.5,1.5,1.4,'3c2418')
    p.el(nx+10,16.4,2.3,2.4,'fffaf0'); p.el(nx+10.6,16.6,1.2,1.3,'181018'); p.ln([(nx+7,13),(nx+13,13.4)],1,'3c2418')
    p.poly([(nx+5,12),(nx+7,5),(nx+9,12)],d)
    p.ln([(36,60),(24,66),(20,84+s*3)],3,d); p.el(20,86+s*3,2.6,3.4,'4c3424')
    p.poly([(52,50),(94,48),(98,60),(56,64)],'a8484c'); p.ln([(52,52),(94,50)],2,'f0d070')
    for k in range(10): x=54+k*4.4; p.ln([(x,54),(x,63)],1,'e8c070' if k%2 else '6c2c38')
    return p.done()

def parrot(i,mode):
    p=P(48,64); r=random.Random(4); talk=mode=='talk' and i%4<2
    p.ln([(2,56),(46,56)],3,'6c4a30')
    p.poly([(14,44),(24,40),(30,62),(20,63),(10,58)],'2c9c64'); p.poly([(18,44),(24,40),(28,62),(22,63)],'1c7c4c')
    p.el(25,34,10,15,'3cb874'); p.el(25,40,6,10,'8cdc98')
    p.poly([(15,30),(8,38),(11,50),(20,40)],'2c8cc8'); p.ln([(12,36),(14,46)],1.4,'f4d84c')
    p.ln([(22,50),(22,56)],1.8,'e0a040'); p.ln([(28,50),(28,56)],1.8,'e0a040')
    hx,hy=28+S(i,16)*.8,16
    p.el(hx,hy,9,9,'3cb874'); p.el(hx-1,hy-5,5,3,'e84848')
    p.poly([(hx+4,hy-4),(hx+13,hy-1),(hx+12,hy+6),(hx+7,hy+3),(hx+4,hy+4)],'f0f0e8'); p.poly([(hx+4,hy-3),(hx+13,hy-1),(hx+9,hy+3)],'e8a838')
    if talk: p.poly([(hx+7,hy+3),(hx+12,hy+6),(hx+8,hy+9)],'8c3030')
    p.el(hx+2,hy-1.8,3,3,'f8f4d8'); p.el(hx+3,hy-1.6,1.4,1.5,'181018')
    return p.done()

def lizard(i,mode):
    p=P(46,22); s=S(i,8)
    p.ln([(2,16),(10,14),(18,15)],2.4,'a89040'); p.el(24,15,11,4.4,'b8a448'); p.el(24,17,8,2.4,'e0d890')
    for x,o in ((16,0),(20,3.1),(30,1.5),(34,4.6)): a=math.sin(i/8*TAU+o)*2.4; p.ln([(x,17),(x+a,21)],1.6,'8c7c34')
    p.el(36,13,6,4.2,'b8a448'); p.el(40,12.2,.9,.9,'181018')
    for k in range(7): p.el(14+k*3.4,12.6,.9,.9,'7c6c2c')
    return p.done()

def scorpion(i,mode):
    p=P(54,40); s=S(i,8)
    for k in range(4): p.ln([(22+k*3,28),(18+k*4,34+(s if k%2 else -s)*.8)],1.2,'6c4028')
    p.el(26,26,10,5.4,'8c5430'); p.el(37,26,4.4,3.6,'a46438')
    p.ln([(18,24),(10,22),(6,14),(10,6),(18,5),(22,9)],2.6,'8c5430'); p.poly([(22,9),(26,7),(21,13)],'3c1c10')
    for sd in (-1,1): p.ln([(40,25+sd*2),(46,23+sd*7),(50,24+sd*8+s*sd)],2,'8c5430'); p.el(50,24+sd*8+s*sd,2.6,2,'a46438')
    p.el(40,24,.8,.8,'f0e0b0')
    return p.done()

def heron(i,mode):
    p=P(60,96); s=S(i,12)
    p.ln([(28,60),(26,92)],1.8,'c8a05c'); p.ln([(34,60),(36,92)],1.8,'c8a05c'); p.ln([(22,92),(28,92)],1.2,'c8a05c'); p.ln([(34,92),(41,92)],1.2,'c8a05c')
    p.el(30,52,14,14,'7c8c9c'); p.poly([(18,48),(6,60),(16,68),(24,60)],'5c6c7c'); p.poly([(34,60),(44,48),(46,60),(38,68)],'a8b4c0')
    p.taper((36,44),(40,22+s*1.5),5,3.4,'d4dce4'); p.el(41,18+s*1.5,5,4,'d4dce4'); p.poly([(44,18),(58,20),(44,22)],'e8b838')
    p.ln([(36,16+s*1.5),(28,11)],1.2,'181018'); p.el(42,17,1,1,'181018')
    return p.done()

def firefly(i,mode):
    p=P(10,10); p.el(5,5,1.6,1.6,'d8ff70'); p.ln([(5,6),(5,8)],1,'4c5c30'); return p.done()

def rain_giant_face():
    """a face in the cloud: seen partly, weeping, no sharp outline (the game fades it)"""
    p=P(420,300); r=random.Random(77)
    for k in range(70):
        x=r.uniform(40,380); y=r.uniform(40,260); p.el(x,y,r.uniform(30,70),r.uniform(18,40),r.choice(['4c5470','5c6482','3c445e','6c7494']))
    p.el(210,160,150,110,'6c7494'); p.el(210,176,126,86,'7c84a4')
    for sd in (-1,1):
        ex=210+sd*62; p.el(ex,150,34,22,'3c445e'); p.el(ex,153,26,15,'c8d0e8'); p.el(ex+sd*2,156,13,13,'3c5c9c'); p.el(ex+sd*2,156,6,6,'181c30'); p.el(ex+sd*4,151,3,3,'ffffff')
        p.poly([(ex-sd*34,128),(ex+sd*30,118),(ex+sd*30,126),(ex-sd*30,140)],'4c5474')
    p.poly([(190,190),(230,190),(222,240),(198,240)],'5c6482'); p.ln([(186,222),(210,214),(234,222)],4,'3c445e')
    return p.done(line=False)

# ---------- props ----------
def prop(w,h,fn):
    p=P(w,h); fn(p); return p.done()
def wheel_spoke(rr,a):
    p=P(rr*2+6,rr*2+6); c=rr+3
    p.el(c,c,rr,rr,'4c3020'); p.el(c,c,rr-4,rr-4,'8a5c38'); p.el(c,c,rr-8,rr-8,'3c2418')
    for k in range(8):
        an=a+k/8*TAU; p.ln([(c,c),(c+math.cos(an)*(rr-3),c+math.sin(an)*(rr-3))],3,'b88450')
        p.poly([(c+math.cos(an)*(rr-3)-3,c+math.sin(an)*(rr-3)),(c+math.cos(an+.18)*(rr+1),c+math.sin(an+.18)*(rr+1)),(c+math.cos(an-.18)*(rr+1),c+math.sin(an-.18)*(rr+1))],'6c4428')
    p.el(c,c,5,5,'d8b070'); return p.done()
