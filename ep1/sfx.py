# every gameplay sound, made here: ambient loops, footsteps, creatures
import sys,math,subprocess,numpy as np
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT+'/ep1')
sys.path[:0]=[ROOT+'/art']
src=open(ROOT+'/trailer/mix_tj.py').read()
head=src[:src.index('# ---------- timeline ----------')]
exec(head)
OUT='web/a/snd/'
def save(n,x,peak=.8,br='64k'):
    x=np.asarray(x,float)
    if x.ndim==1: x=x[:,None]
    x=x/(np.abs(x).max()+1e-9)*peak
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-b:a',br,OUT+n+'.mp3'],input=x.astype(np.float32).tobytes(),check=True)
def loop(x,f=1.0):
    "crossfade the tail into the head so the bed repeats without a seam"
    n=int(f*SR); y=x[:-n].copy(); k=np.linspace(0,1,n); k=k[:,None] if x.ndim>1 else k
    y[:n]=x[:n]*np.sqrt(k)+x[-n:]*np.sqrt(1-k); return y
L=17.0
def canvas(d=L): return np.zeros((int(d*SR),2))
def put(c,x,t,v=1,pan=0):
    if x.ndim==1: x=np.stack([x*min(1,1-pan),x*min(1,1+pan)],1)
    i=int(t*SR); n=min(len(x),len(c)-i)
    if n>0: c[i:i+n]+=x[:n]*v
def rawwind(d,seed,tone):
    out=[]
    for ch in range(2):
        n=noise(d); a=filt(n,100,tone); b=filt(n,tone,tone*2.4); out.append(a*(.35+lfo(d,.35,seed+ch))+b*lfo(d,.6,seed+9+ch)**2*.7)
    return norm(np.stack(out,1))
def scatter(c,fn,rate,v,seed):
    r=np.random.default_rng(seed); t=r.uniform(.2,1)
    while t<len(c)/SR-1.6: put(c,fn(),t,v*r.uniform(.35,1),r.uniform(-.8,.8)); t+=r.exponential(1/rate)+.1
def tone(f,d,dec=6): t=T(d); return np.sin(2*np.pi*f*t)*np.exp(-t*dec)*np.minimum(1,t/.005)
def drip():
    f=rng.uniform(700,1500); t=T(.16); x=np.sin(2*np.pi*np.cumsum(f*(1+t*5))/SR)*np.exp(-t*30)
    c=np.zeros(int(1.4*SR))
    for k,(dl,g) in enumerate(((0,1),(.19,.42),(.41,.22),(.7,.11),(1.05,.05))): i=int(dl*SR); c[i:i+len(x)]+=x*g
    return c
def cricket():
    d=.5; t=T(d); f=rng.uniform(4100,4900); return np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*31*t)>.3)*(np.sin(2*np.pi*3.1*t)>-.2)*np.sin(np.pi*t/d)
def owl():
    def h(d): t=T(d); f=390*(1-.06*t/d); return (np.sin(2*np.pi*np.cumsum(f*(1+.01*np.sin(2*np.pi*6*t)))/SR))*np.sin(np.pi*t/d)**1.5
    return np.concatenate([h(.28),np.zeros(int(.14*SR)),h(.6)])
def frog():
    d=rng.uniform(.18,.34); t=T(d); f=rng.uniform(110,260); x=np.sign(np.sin(2*np.pi*f*t))*(np.sin(2*np.pi*rng.uniform(24,38)*t)>0); return norm(filt(x,300,1600))*np.sin(np.pi*t/d)
def crow():
    def c(): d=.24; t=T(d); f=np.linspace(560,430,len(t)); x=((np.cumsum(f)/SR)%1)*2-1; return norm(filt(x*(1+noise(d)*.7),700,2200))*np.sin(np.pi*t/d)**.6
    return np.concatenate([c(),np.zeros(int(.12*SR)),c()])
def bee():
    d=1.3; t=T(d); x=(((np.cumsum(190+25*lfo(d,5,3))/SR)%1)*2-1); return filt(x,150,1800)*np.sin(np.pi*t/d)**2
def eagle(): d=.9; t=T(d); f=np.interp(t/d,[0,.15,1],[2300,2900,1900]); return norm(filt(np.sin(2*np.pi*np.cumsum(f*(1+.03*np.sin(2*np.pi*40*t)))/SR)+noise(d)*.3,1600,3800))*np.interp(t/d,[0,.1,.6,1],[0,1,.5,0])
def amb(n,x): save(n,loop(x),.6,'72k')
c=canvas(); c+=rawwind(L,1,420)*.22; scatter(c,chirp,1.9,.3,2); scatter(c,bee,.14,.07,3); amb('forest',c)
c=canvas(); c+=rawwind(L,11,680)*.62; scatter(c,eagle,.12,.17,12); scatter(c,lambda:gravel(.35),.2,.07,13); amb('gorge',c)
c=canvas(); c+=rawwind(L,21,520)*.3; scatter(c,cricket,1.4,.05,22); scatter(c,chirp,.7,.2,23); scatter(c,bee,.22,.09,24); amb('steppe',c)
c=canvas(); c+=river(L,31)[:len(canvas())]*.8; c+=rawwind(L,32,400)*.12; scatter(c,chirp,.8,.17,33); amb('river',c)
c=canvas(); c+=rawwind(L,41,300)*.14; scatter(c,cricket,3.2,.12,42); scatter(c,owl,.11,.2,43); scatter(c,frog,.2,.05,44); amb('night',c)
c=canvas(); c+=rawwind(L,51,260)*.22; scatter(c,frog,1.5,.16,52); scatter(c,drip,.35,.12,53); scatter(c,crow,.1,.12,54); scatter(c,cricket,.5,.05,55); amb('marsh',c)
c=canvas(); c+=rawwind(L,61,900)*.2; scatter(c,chirp,3.4,.27,62); scatter(c,lambda:swish(1.1,2000,6000),.5,.07,63); amb('grove',c)
c=canvas(); t=T(L); c+=(rawwind(L,71,110)*.35); c[:,0]+=np.sin(2*np.pi*55*t)*.025; c[:,1]+=np.sin(2*np.pi*55.4*t)*.025; scatter(c,drip,1.15,.3,72); amb('cave',c)
c=canvas(); x=norm(filt(np.cumsum(noise(L)),30,260)); c[:,0]+=x*.4; c[:,1]+=np.roll(x,900)*.4
def bub():
    d=rng.uniform(.04,.1); t=T(d); return np.sin(2*np.pi*np.cumsum(rng.uniform(250,700)*(1+t/d))/SR)*np.exp(-t/d*4)
scatter(c,bub,5,.22,82); scatter(c,lambda:hum(2.4,rng.uniform(70,130)),.09,.12,83); amb('deep',c)
c=canvas(); c+=rawwind(L,91,760)*.5; scatter(c,chirp,.6,.2,92); scatter(c,eagle,.09,.13,93); amb('pass',c)
t=T(11.0); f=norm(filt(noise(11),60,700))*(.5+.5*lfo(11,9,5))*.35
for _ in range(240):
    i=rng.integers(0,len(f)-900); dd=rng.uniform(.002,.012); f[i:i+int(dd*SR)]+=filt(noise(dd),900,7000)[:int(dd*SR)]*rng.uniform(.1,1.1)
save('fire',loop(f,.8),.7)
save('water',loop(river(9,95),.8),.6)
# footsteps by surface
def st(kind):
    d=.16; t=T(d)
    if kind=='grass': return step('grass')
    if kind=='rock': return step('rock')
    if kind=='gravel': x=step('rock')*.6; x2=gravel(.45)[:len(x)]; return x+x2*.6
    if kind=='wood': return np.pad(np.sin(2*np.pi*rng.uniform(150,200)*t)*np.exp(-t*38)+norm(filt(noise(d),500,1500))*np.exp(-t*60)*.4,(0,10))
    if kind=='mud': return norm(filt(noise(d),120,900))*np.sin(np.pi*t/d)**1.2*np.exp(-t*8)+np.sin(2*np.pi*np.cumsum(260-1100*t)/SR)*np.exp(-t*30)*.4
    if kind=='water': return splash(.3,.4)
    if kind=='cave':
        s=step('rock'); c=np.zeros(int(.55*SR))
        for dl,g in ((0,1),(.13,.28),(.27,.1)): i=int(dl*SR); c[i:i+len(s)]+=s*g
        return c
for k in ('grass','rock','gravel','wood','mud','water','cave'):
    for i in range(3): save(f'step_{k}{i}',st(k),.7)
save('jump',swish(.28,300,2200),.5); save('land',thud(85,.3),.8); save('splash',splash(.8),.8); save('splash2',splash(.35,.5),.6)
save('drag',loop(drag(2.4),.4),.65); save('grind',grind(1.3,7),.7); save('slide',loop(gravel(2.2),.4),.6)
save('thud',thud(55,.8),.95); save('rumble',rumble(6.0),.8); save('hum',hum(2.2,58),.75); save('hum2',hum(1.6,90),.7); save('hum3',hum(3.0,44),.8)
save('meow',meow(1.08),.6); save('meow2',meow(.9,.4),.6); save('meow3',meow(1.35,.22),.6)
d=2.2; t=T(d); pr=norm(filt(noise(d),40,420))*(np.sin(2*np.pi*26*t)*.5+.5)**2*(.55+.45*np.sin(2*np.pi*.9*t)); save('purr',env(pr,.3,.4),.7)
save('bell',bell(),.5); save('chirp',chirp(),.55); save('chirp2',np.concatenate([chirp(),chirp()]),.55)
def bray():
    def part(d,f0,f1):
        t=T(d); f=np.linspace(f0,f1,len(t))*(1+.03*np.sin(2*np.pi*19*t)); x=((np.cumsum(f)/SR)%1)*2-1; return (filt(x,400,900)*1.4+filt(x,1200,2400))*np.sin(np.pi*t/d)**.5
    return np.concatenate([part(.3,420,620),part(.45,300,190),part(.25,430,600),part(.55,280,160)])
save('bray',bray(),.55)
def yip(): d=.16; t=T(d); f=np.interp(t/d,[0,.4,1],[700,1250,800]); x=np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(4*np.pi*np.cumsum(f)/SR); return x*np.sin(np.pi*t/d)
save('yip',np.concatenate([yip(),np.zeros(int(.09*SR)),yip()]),.5)
d=2.4; t=T(d); sn=norm(filt(noise(d),70,600))*(.4+.6*(np.sin(2*np.pi*34*t)>0))*np.where(t<1.3,np.sin(np.pi*t/1.3)**2,0)+filt(noise(d),800,2400)*np.where(t>1.4,np.sin(np.pi*np.clip(t-1.4,0,.9)/.9)**2,0)*.25; save('snore',sn,.65)
d=1.5; t=T(d); f=np.interp(t/d,[0,.2,1],[120,190,70]); x=((np.cumsum(f*(1+.05*lfo(d,40,7)))/SR)%1)*2-1; save('roar',norm(filt(x+noise(d)*.9,80,1100))*np.interp(t/d,[0,.08,.6,1],[0,1,.8,0]),.95)
d=1.7; t=T(d); f=np.interp(t/d,[0,.3,.7,1],[96,150,128,84]); ph=2*np.pi*np.cumsum(f)/SR; x=np.sin(ph)+.5*np.sin(2*ph)+.28*np.sin(3*ph); save('turtle',x*np.sin(np.pi*t/d)**1.2,.7)
for i,s in enumerate((69,72,76,79)):
    x=sum(tone(nt(s)*k,2.0,1.8*k)*a for k,a in ((1,1),(2.76,.35),(5.4,.12))); save(f'note{i}',x,.6)
def seq(notes,gap,d=2.0):
    c=np.zeros(int((d+gap*len(notes))*SR))
    for i,s in enumerate(notes): x=pluck(nt(s),d); k=int(i*gap*SR); c[k:k+len(x)]+=x
    return c
save('good',seq((69,73,76,81),.11,1.4),.55); save('bad',seq((52,51),.18,.8),.55); save('page',blip(420),.3)
for n,f in (('v_old',135),('v_woman',250),('v_child',420),('v_yovar',215),('v_giant',72),('v_tree',108),('v_water',168)):
    x=np.concatenate([np.concatenate([blip(f),np.zeros(int(.02*SR))]) for _ in range(3)]); save(n,x,.5)
x=norm(filt(noise(.12),1800,6500))*np.sin(np.pi*T(.12)/.12)**2; save('rub',x,.45)
x=env(norm(filt(noise(1.2),200,2600))*np.minimum(1,T(1.2)/.5)*np.exp(-np.maximum(0,T(1.2)-.6)*5),.01,.2); save('ignite',x,.7)
x=np.concatenate([np.concatenate([norm(filt(noise(.07),900,4000))*np.exp(-T(.07)*45),np.zeros(int(.13*SR))]) for _ in range(5)]); save('eat',x,.45)
d=1.1; t=T(d); f=np.interp(t/d,[0,.5,1],[330,420,300]); x=((np.cumsum(f*(1+.04*np.sin(2*np.pi*13*t)))/SR)%1)*2-1; save('creak',norm(filt(x,600,1700))*(.3+.7*(lfo(d,24,9)>.4))*np.sin(np.pi*t/d),.4)
save('swish',swish(.45,400,2600),.5); save('rope',env(norm(filt(noise(.4),600,2200))*(lfo(.4,30,2)>.4),.02,.1),.5)
save('cheer',seq((64,69,73,76,81,85),.16,2.2),.55)
# menu only: a quiet tune. The source track is not in the repo; web/a/snd/menu.mp3 is kept as built
MUS=os.environ.get('MENU_MUSIC')
if MUS: m=load(MUS); save('menu',loop(m[int(0*SR):int(26*SR)],1.5),.7,'96k')
