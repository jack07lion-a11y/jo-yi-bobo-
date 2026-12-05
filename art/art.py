import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFont
W,H=480,270
def rgb(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
def mix(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def new(w=W,h=H): return Image.new('RGBA',(w,h),(0,0,0,0))
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-0.47
def sky(stops,w=W,h=H):
    ys=np.arange(h)[:,None]/h*np.ones((1,w))
    d=np.tile(B,(h//4+1,w//4+1))[:h,:w]
    ys=np.clip(np.round(ys*28+d)/28,0,1)
    p=[s[0] for s in stops]
    a=np.stack([np.interp(ys,p,[rgb(s[1])[c] for s in stops]) for c in range(3)],-1)
    return Image.fromarray(a.astype(np.uint8)).convert('RGBA')
def ridge(rng,w,base,amp,rough):
    n=len(range(0,w+64,1)); y=np.zeros(n)
    for sc,k in ((90,1.0),(37,.5),(13,.22),(5,.1*rough),(2,.04*rough)):
        pts=[rng.uniform(-1,1) for _ in range(n//sc+3)]
        y+=k*np.interp(np.arange(n)/sc,np.arange(len(pts)),pts)
    return (base+amp*y)[:w]
def mountain(seed,w,base,amp,lit,shade,snow=None,haze=None,rough=1.0):
    rng=random.Random(seed); y=ridge(rng,w,base,amp,rough)
    im=new(w); d=ImageDraw.Draw(im)
    for x in range(w): d.line([(x,y[x]),(x,H)],fill=shade+(255,))
    # unique sunlit faces and gullies from every peak
    peaks=[x for x in range(8,w-8) if y[x]==min(y[x-8:x+9])]
    for p in peaks:
        L=rng.randint(35,90)
        poly=[(p,y[p])]
        x=p
        for i in range(1,L,6): x+=rng.randint(-1,5); poly.append((x,y[p]+i))
        x2=p
        right=[]
        for i in range(1,L,6): x2+=rng.randint(2,10); right.append((x2,y[p]+i))
        d.polygon(poly+right[::-1],fill=mix(lit,shade,rng.uniform(0,.3))+(255,))
        for _ in range(rng.randint(4,9)):
            sx,sy=p+rng.randint(-30,45),y[p]+rng.randint(8,70)
            pts=[(sx,sy)]
            for _ in range(rng.randint(3,8)): sx+=rng.randint(-3,4); sy+=rng.randint(3,7); pts.append((sx,sy))
            d.line(pts,fill=mix(shade,(20,20,45),rng.uniform(.1,.4))+(255,),width=rng.choice((1,1,2)))
        if snow and y[p]<base-amp*.15:
            s=rng.randint(12,30)
            pts=[(p,y[p])]+[(p+i*rng.uniform(.8,1.3),y[p]+i*.8+(rng.randint(0,9) if i%2 else 0)) for i in range(2,s,2)]
            pts+=[(p-i*.7,y[p]+i*.9+(rng.randint(0,8) if i%2 else 0)) for i in range(s,0,-2)]
            d.polygon(pts,fill=snow+(255,))
            d.polygon([(p,y[p]),(p-s*.7,y[p]+s*.9),(p-2,y[p]+s*.5)],fill=mix(snow,shade,.4)+(255,))
    a=np.array(im); m=np.zeros((H,w),bool)
    for x in range(w): m[max(0,int(y[x])):,x]=True
    n=np.random.default_rng(seed).integers(-7,8,(H,w))
    c=a[...,:3].astype(float)+n[...,None]
    if haze:
        t=np.clip((np.arange(H)-base+amp*.4)/(H*.32),0,.85)
        d4=np.tile(B,(H//4+1,w//4+1))[:H,:w]
        t=np.clip(np.round(t[:,None]*10+d4)/10,0,.85)[...,None]
        c=c*(1-t)+np.array(haze)*t
    a[...,:3]=np.clip(c,0,255); a[...,3]=m*255
    return Image.fromarray(a)
def cloud(seed,w,h,top,mid,low):
    rng=random.Random(seed); im=new(w,h)
    blobs=[(rng.uniform(w*.18,w*.82),rng.uniform(h*.45,h*.68),rng.uniform(h*.14,h*.34)) for _ in range(rng.randint(7,13))]
    d=ImageDraw.Draw(im)
    for col,dy,k in ((low,3,1.0),(mid,0,.95),(top,-3,.66)):
        for x,y,r in blobs:
            d.ellipse([x-r*1.7*k,y-r*k+dy,x+r*1.7*k,y+r*k*.8+dy],fill=col+(235,))
    for _ in range(14):
        x,y=rng.uniform(0,w),rng.uniform(h*.55,h*.85); d.line([x,y,x+rng.uniform(8,30),y],fill=mid+(180,))
    return im
def leaves(d,rng,x,y,rx,ry,cols,n,size=2):
    for _ in range(n):
        a=rng.uniform(0,6.283); r=rng.random()**.5
        px,py=x+math.cos(a)*r*rx,y+math.sin(a)*r*ry
        k=min(len(cols)-1,max(0,int((((py-y)/ry)-((px-x)/rx)*.4+1)/2*len(cols)+rng.uniform(-.8,.8))))
        s=rng.randint(1,size)
        d.polygon([(px-s,py),(px,py-s*.7),(px+s,py),(px,py+s*.8)],fill=cols[len(cols)-1-k]+(255,))
def juniper(d,rng,x,y,h):
    hue=rng.choice([('1f3a33','2d5240','47704a'),('24352f','35503a','5c7a45'),('1b3540','2a5055','467266'),('2c3a28','45553a','6d8050'),('203a2c','33583c','5a8650')])
    c=[rgb(v) for v in hue]
    d.line([x,y,x+rng.randint(-2,2),y-h*.5],fill=rgb('4a3226')+(255,),width=max(1,int(h/14)))
    lean=rng.uniform(-.12,.12); n=rng.randint(5,10)
    for i in range(n):
        t=i/n; cy=y-h*.15-t*h*.85; r=h*rng.uniform(.17,.34)*(1-t*.75)
        leaves(d,rng,x+lean*(y-cy)+rng.uniform(-2,2),cy,r+1,max(2,h/n*.9),c,int(r*h/n*1.6)+8,2 if h>35 else 1)
def birch(d,rng,x,y,h):
    pal=rng.choice([('8a4a1c','c87a22','f0b832'),('7a3a1e','b8531f','e8892c'),('6d6a1e','a99a26','e6d044'),('4c6224','7d9430','c2c44a')])
    c=[rgb(v) for v in pal]; lean=rng.uniform(-.15,.15); tw=rng.randint(3,6)
    top=(x+lean*h,y-h)
    d.polygon([(x-tw/2,y),(x+tw/2,y),(top[0]+1,top[1]),(top[0]-1,top[1])],fill=rgb('e4dccd')+(255,))
    d.line([(x+tw/2-1,y),(top[0],top[1])],fill=rgb('a79d98')+(255,))
    for _ in range(int(h/6)):
        t=rng.random(); px=x+lean*h*t; d.line([px-tw/2*(1-t),y-h*t,px+rng.uniform(-1,2),y-h*t],fill=rgb('3d332f')+(255,))
    for _ in range(rng.randint(6,10)):
        t=rng.uniform(.45,1.05); px=x+lean*h*t; ex=px+rng.uniform(-28,28); ey=y-h*t-rng.uniform(-4,14)
        d.line([px,y-h*t+6,ex,ey],fill=rgb('6a574c')+(255,))
        leaves(d,rng,ex,ey,rng.uniform(10,22),rng.uniform(7,14),c,rng.randint(60,140))
def rock(d,rng,x,y,w,h):
    base=rng.choice([rgb(v) for v in ('6e6a72','7a6657','58656c','857a68','665a66','4f5b55')])
    n=rng.randint(7,11); pts=[]
    for i in range(n):
        a=math.pi+i/(n-1)*math.pi; pts.append((x+math.cos(a)*w/2*rng.uniform(.8,1.15),y+math.sin(a)*h*rng.uniform(.7,1.2)))
    d.polygon(pts,fill=base+(255,))
    k=rng.randint(2,n-3)
    d.polygon(pts[:k+1]+[(x+rng.uniform(-w*.1,w*.1),y-h*.35)],fill=mix(base,(255,235,200),.28)+(255,))
    d.polygon(pts[k+1:]+[(x+w*.08,y),(x+rng.uniform(0,w*.15),y-h*.45)],fill=mix(base,(15,15,35),.35)+(255,))
    for _ in range(int(w*h/18)):
        px,py=x+rng.uniform(-w*.35,w*.35),y-rng.uniform(1,h*.7); d.point((px,py),fill=mix(base,rng.choice([(255,255,230),(10,10,20),(90,130,60)]),rng.uniform(.2,.5))+(255,))
def grass(d,rng,x,y,h,cols,sway=0):
    for _ in range(rng.randint(3,7)):
        bx=x+rng.uniform(-3,3); hh=h*rng.uniform(.5,1.2); lean=rng.uniform(-.5,.5)
        col=mix(rgb(rng.choice(cols)),(rng.randint(0,255),rng.randint(120,255),60),.07)
        d.line([(bx,y),(bx+lean*hh*.3+sway*.4,y-hh*.6),(bx+lean*hh*.7+sway,y-hh)],fill=col+(255,))
def flower(d,rng,x,y,s):
    col=rgb(rng.choice(['f5dc3c','ffe96a','e8486a','b98cf0','ffffff','ff9a3c','6fa8f5','f4b0d0']))
    d.line([x,y,x+rng.randint(-1,1),y-s*2.5],fill=rgb('4f7a2c')+(255,))
    t=y-s*2.5; k=rng.randint(0,2)
    if k==0:
        for dx,dy in ((-s,0),(s,0),(0,-s),(0,s)): d.rectangle([x+dx*.7,t+dy*.7,x+dx*.7+max(0,s-1),t+dy*.7],fill=col+(255,))
        d.point((x,t),fill=(255,190,40,255))
    elif k==1: d.ellipse([x-s,t-s*.6,x+s,t+s*.6],fill=col+(255,)); d.point((x,t-s*.4),fill=(255,255,255,255))
    else:
        for i in range(s+2): d.point((x+rng.randint(-1,1),t+i-1),fill=mix(col,(255,255,255),rng.random()*.4)+(255,))

# ---------- characters ----------
def outline(im,col=(35,22,30)):
    a=np.array(im); m=a[...,3]>0; g=m.copy()
    g[1:]|=m[:-1]; g[:-1]|=m[1:]; g[:,1:]|=m[:,:-1]; g[:,:-1]|=m[:,1:]
    e=g&~m; a[e]=col+(255,); return Image.fromarray(a)
def limb(d,p,a1,l1,a2,l2,w,col):
    k=(p[0]+math.sin(a1)*l1,p[1]+math.cos(a1)*l1); f=(k[0]+math.sin(a2)*l2,k[1]+math.cos(a2)*l2)
    d.line([p,k],fill=col+(255,),width=w); d.line([k,f],fill=col+(255,),width=w-1); return k,f
def head(d,x,y):
    skin=rgb('d99a6c')
    d.ellipse([x-6,y-6,x+6,y+7],fill=skin+(255,))
    d.polygon([(x-7,y+1),(x-8,y-5),(x-3,y-8),(x+6,y-7),(x+8,y-3),(x+3,y-3),(x-2,y-2),(x-3,y+3)],fill=rgb('241a1c')+(255,))
    # tajik skullcap
    d.polygon([(x-6,y-6),(x-4,y-11),(x+4,y-11),(x+7,y-6)],fill=rgb('17151c')+(255,))
    for i in (-3,0,3): d.point((x+i,y-8),fill=(240,240,235,255)); d.point((x+i+1,y-9),fill=(240,240,235,255))
    d.line([x-6,y-6,x+7,y-6],fill=rgb('b8323a')+(255,))
    d.rectangle([x+2,y-1,x+4,y+1],fill=(255,250,240,255)); d.point((x+4,y),fill=(30,20,20,255))
    d.line([x+2,y-3,x+5,y-3],fill=rgb('241a1c')+(255,))
    d.polygon([(x+6,y),(x+9,y+3),(x+6,y+3)],fill=skin+(255,))
    d.line([x+3,y+5,x+5,y+5],fill=rgb('8a4a3c')+(255,))
    d.rectangle([x-3,y,x-2,y+2],fill=rgb('b87a52')+(255,))
def hero_walk(ph):
    im=new(64,72); d=ImageDraw.Draw(im)
    bob=abs(math.sin(ph))*2; hx,hy=30,43-bob
    pants,pd=rgb('35466a'),rgb('24304c'); jac,jd=rgb('3f7f5c'),rgb('2a5a44')
    for off,pc,jc,front in ((math.pi,pd,jd,False),(0,pants,jac,True)):
        s=math.sin(ph+off); bend=max(0,math.cos(ph+off))*.9
        if front:
            # backpack, torso
            d.rounded_rectangle([hx-15,hy-22,hx-5,hy-3],4,fill=rgb('8a5230')+(255,))
            d.rectangle([hx-14,hy-14,hx-7,hy-7],fill=rgb('a86c3e')+(255,))
            d.ellipse([hx-16,hy-27,hx-4,hy-21],fill=rgb('b23c3c')+(255,))
            d.polygon([(hx-7,hy+1),(hx-6,hy-20),(hx+1,hy-23),(hx+8,hy-19),(hx+7,hy+1)],fill=jac+(255,))
            d.line([hx+4,hy-20,hx+4,hy],fill=rgb('d8c98a')+(255,))
            d.line([hx-6,hy-20,hx+1,hy-6],fill=rgb('5a341e')+(255,),width=2)
            d.rectangle([hx-7,hy-2,hx+7,hy],fill=rgb('4a2c1c')+(255,))
        k,f=limb(d,(hx,hy),s*.55,12,s*.55-bend,13,6,pc)
        d.polygon([(f[0]-3,f[1]-3),(f[0]+3,f[1]-2),(f[0]+7,f[1]+2),(f[0]-3,f[1]+2)],fill=rgb('5b3722')+(255,))
        sh=(hx+1,hy-18)
        k,f=limb(d,sh,-s*.6,9,-s*.6+.5,9,5,jc)
        d.ellipse([f[0]-2,f[1]-2,f[0]+2,f[1]+2],fill=rgb('d99a6c' if front else 'b57b55')+(255,))
    head(d,hx+2,hy-29)
    return outline(im)
def hero_sit(t):
    im=new(64,64); d=ImageDraw.Draw(im); br=math.sin(t*2.4)
    pants=rgb('35466a')
    limb(d,(24,48),1.9,13,0.25,10,6,rgb('24304c'))
    d.polygon([(16,50),(17,31-br),(26,27-br),(32,34),(30,50)],fill=rgb('3f7f5c')+(255,))
    limb(d,(24,49),2.2,14,0.1,9,7,pants)
    d.ellipse([34,52,45,57],fill=rgb('5b3722')+(255,))
    k,f=limb(d,(26,33-br),0.8,10,1.9,10,5,rgb('4a9069'))
    d.rectangle([f[0]-1,f[1]-3,f[0]+4,f[1]+2],fill=rgb('e8e2d4')+(255,))
    head(d,27,19-br)
    return outline(im)
def dog_run(ph):
    im=new(60,44); d=ImageDraw.Draw(im)
    fur,fd,br=rgb('e9d3a8'),rgb('b99a72'),rgb('9a5a30')
    bob=abs(math.sin(ph))*1.5; y=22-bob
    def leg(x,o,c):
        s=math.sin(ph+o); k,f=limb(d,(x,y+4),s*.6,7,s*.6-max(0,math.cos(ph+o))*.8,8,4,c)
        d.line([f[0]-1,f[1],f[0]+3,f[1]],fill=fur+(255,),width=2)
    leg(18,math.pi,fd); leg(37,math.pi*1.6,fd)
    wag=math.sin(ph*2)*3
    d.line([(14,y-1),(8,y-7),(9+wag,y-14),(14+wag,y-15)],fill=fur+(255,),width=5)
    d.ellipse([11,y-7,43,y+8],fill=fur+(255,)); d.ellipse([18,y-8,34,y+1],fill=br+(255,))
    d.polygon([(34,y-3),(40,y-14),(48,y-8),(43,y+4)],fill=fur+(255,))
    d.ellipse([38,y-19,50,y-7],fill=fur+(255,))
    d.polygon([(46,y-14),(56,y-11),(55,y-8),(46,y-8)],fill=fur+(255,))
    d.polygon([(40,y-18),(37,y-9),(41,y-8),(43,y-16)],fill=br+(255,))
    d.rectangle([46,y-15,47,y-13],fill=(30,18,15,255)); d.rectangle([55,y-12,57,y-10],fill=(30,18,15,255))
    d.polygon([(50,y-8),(53,y-8),(52,y-4+math.sin(ph*3))],fill=rgb('e0606a')+(255,))
    d.line([(37,y-6),(43,y-2)],fill=rgb('c23a3a')+(255,),width=2)
    for i in range(14,33,3): d.line([i,y+6,i-1,y+9],fill=fur+(255,))
    leg(16,0,fur); leg(39,math.pi*.6,fur)
    return outline(im)
def dog_lie(t):
    im=new(52,30); d=ImageDraw.Draw(im)
    fur,br=rgb('e9d3a8'),rgb('9a5a30'); b=math.sin(t*3)
    d.line([(10,24),(3,22),(4,17+math.sin(t*5)*2)],fill=fur+(255,),width=4)
    d.ellipse([7,13-b,35,28],fill=fur+(255,)); d.ellipse([12,12-b,27,21],fill=br+(255,))
    d.ellipse([28,7,40,19],fill=fur+(255,)); d.polygon([(36,12),(47,15),(46,19),(36,19)],fill=fur+(255,))
    d.polygon([(30,8),(26,17),(31,18),(33,10)],fill=br+(255,))
    d.line([36,12,38,12],fill=(40,25,20,255)); d.rectangle([46,14,48,16],fill=(30,18,15,255))
    d.rectangle([28,24,43,27],fill=fur+(255,))
    return outline(im)
def kaklik(flap,flying):
    im=new(40,32); d=ImageDraw.Draw(im)
    g,gd=rgb('8f98a8'),rgb('6a7080')
    if flying: d.polygon([(18,16),(8,16-flap*14),(14,16-flap*11),(26,15)],fill=gd+(255,))
    d.polygon([(10,18),(3,15),(4,20),(12,22)],fill=rgb('a8603a')+(255,))
    d.ellipse([9,12,28,24],fill=g+(255,)); d.ellipse([16,17,28,24],fill=rgb('d8b48a')+(255,))
    d.ellipse([22,6,32,16],fill=g+(255,))
    d.line([(32,10),(27,10),(22,15),(27,18),(31,13)],fill=(30,25,30,255))
    d.polygon([(31,9),(36,11),(31,13)],fill=rgb('e0483a')+(255,)); d.point((28,9),fill=(255,230,200,255))
    for i,x in enumerate((19,22,25)): d.line([x,18,x-2,23],fill=(50,35,35,255))
    if flying: d.polygon([(17,17),(10,17+flap*10),(18,17+flap*8),(25,17)],fill=g+(255,))
    else:
        d.polygon([(11,15),(21,15),(17,21),(8,19)],fill=gd+(255,))
        for x in (17,22): d.line([x,23,x,28],fill=rgb('e0584a')+(255,)); d.line([x,28,x+3,28],fill=rgb('e0584a')+(255,))
    return outline(im)
