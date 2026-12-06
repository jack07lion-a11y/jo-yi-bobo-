# episode 2 sounds: rain, wind, thunder, creature voices, the burial
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_src=open(ROOT+'/ep1/sfx.py').read()
exec(_src.split("c=canvas(); c+=rawwind(L,1,420)")[0])
os.chdir(ROOT+'/ep2'); OUT='web/a/snd/'; os.makedirs(OUT,exist_ok=True)
exec(_src[_src.index("def bub():"):_src.index("def bub():")+0])  # nothing: kept for clarity
# pluck/nt are defined further down in ep1's file: take just those two
for name in ('nt','pluck','seq'):
    i=_src.find('def '+name)
    if i>=0:
        j=_src.find('\ndef ',i+4); j2=_src.find('\nc=canvas()',i+4); j=min(x for x in (j,j2,len(_src)) if x>0)
        exec(_src[i:j])
def amb2(n,x,pk=.6): save(n,loop(x),pk,'72k')
def rainbed(d,hi,lo,drops,seed):
    c=canvas(d)
    for ch in range(2):
        c[:,ch]=norm(filt(noise(d),hi[0],hi[1]))*.34+norm(filt(noise(d),lo[0],lo[1]))*.18*(.7+lfo(d,.3,seed+ch)*.5)
    scatter(c,drip,drops,.1,seed+2); return c
# ---- rain in three strengths, wind, desert, ruins, the frozen valley ----
c=rainbed(L,(1500,8000),(300,1200),.7,100); c+=rawwind(L,101,420)*.1; amb2('rainL',c)
c=rainbed(L,(900,6500),(250,900),2.2,110); c+=rawwind(L,111,520)*.3; amb2('rainM',c)
c=rainbed(L,(700,7500),(150,800),4.5,120)*1.25; c+=rawwind(L,121,640)*.5; amb2('rainH',c,.7)
c=canvas(); c+=rawwind(L,131,300)*.4; c+=rainbed(L,(1000,5000),(200,700),1.2,132)*.5
t=T(L)
for k in range(3): c+=np.stack([np.sin(2*np.pi*(180+k*3)*t)*.01]*2,1)*(lfo(L,.2,140+k)[:,None])
amb2('rainwood',c)
c=canvas(); c+=rawwind(L,141,1100)*.7; c+=rawwind(L,142,400)*.3; amb2('desert',c,.65)
c=canvas(); c+=rawwind(L,151,150)*.35; t=T(L); c[:,0]+=np.sin(2*np.pi*70*t)*.02; c[:,1]+=np.sin(2*np.pi*70.5*t)*.02; scatter(c,lambda:gravel(.4),.12,.06,152); scatter(c,lambda:hum(2.4,rng.uniform(60,90)),.07,.08,153); amb2('ruinamb',c)
c=canvas(); t=T(L); c+=np.stack([np.sin(2*np.pi*110*t)*.03+np.sin(2*np.pi*165.3*t)*.02,np.sin(2*np.pi*110.4*t)*.03+np.sin(2*np.pi*164.7*t)*.02],1)*(0.6+.4*lfo(L,.15,160))[:,None]; c+=rawwind(L,161,200)*.07; amb2('frozen',c,.5)
c=canvas(); t=T(L); c+=rawwind(L,171,500)*.12
for k,(f,ph) in enumerate(((261.6,0),(329.6,1),(392,2),(523.2,3))): c+=np.stack([np.sin(2*np.pi*f*t)*.012*(.5+.5*lfo(L,.2,172+k))]*2,1)
scatter(c,lambda:tone(rng.choice([523.2,659.2,784,1046.5,1318.5]),1.8,2.2),.8,.07,175); amb2('goldamb',c,.55)
c=canvas(); c+=rawwind(L,181,420)*.2; scatter(c,chirp,3.0,.3,182); scatter(c,lambda:swish(1.1,2000,6000),.4,.06,183); scatter(c,cricket,.3,.04,184); amb2('dawnamb',c)
c=canvas(); c+=river(L,191)[:len(canvas())]*.5; c+=rawwind(L,192,480)*.18; amb2('torrent',c,.7)
x=river(9,195); save('mill',loop(x*.9+np.pad(grind(9,3)[:len(x)],(0,max(0,len(x)-len(grind(9,3)))))[:len(x),None]*.35 if x.ndim>1 else x,.8),.6)
# ---- thunder, three kinds ----
def thunder2(seed,d,lo,crk):
    t=T(d); out=[]
    for ch in range(2):
        low=norm(filt(np.cumsum(noise(d)),lo[0],lo[1])); crack=norm(filt(noise(d),500,3800))
        out.append(low*np.exp(-t*.7)*np.minimum(1,t/.03)*(.55+.45*lfo(d,5,seed+ch))+crack*np.exp(-t*9)*crk)
    return np.stack(out,1)
save('thunder',thunder2(91,4.2,(28,190),.55),.85,'72k'); save('thunder2',thunder2(92,5.6,(22,150),.2),.85,'72k'); save('thunder3',thunder2(93,3.2,(40,260),.9),.9,'72k')
# ---- burial and house ----
save('dig',np.concatenate([env(norm(filt(noise(.45),150,1400))*np.sin(np.pi*T(.45)/.45)**.8,.02,.15),np.zeros(int(.1*SR))]),.7)
save('earth',env(norm(filt(noise(.9),80,900))*np.exp(-T(.9)*3.2)+np.pad(np.concatenate([np.zeros(int(.1*SR)),gravel(.6)]),(0,int(.9*SR)))[:int(.9*SR)]*.3,.01,.2),.75)
save('cloth',env(norm(filt(noise(.7),1500,6500))*np.sin(np.pi*T(.7)/.7)**2,.1,.25),.4)
save('lock',np.concatenate([thud(300,.07)*.8,np.zeros(int(.12*SR)),thud(240,.09)]),.7)
save('doorcreak',creak_ := (np.sin(2*np.pi*np.cumsum(np.interp(T(1.3)/1.3,[0,.4,1],[210,330,240]))/SR)*(.4+.6*(lfo(1.3,26,5)>.4))*np.sin(np.pi*T(1.3)/1.3)),.4)
hb=np.zeros(int(1.6*SR)); 
for dl,g in ((0,1),(.22,.6)): i=int(dl*SR); tt=T(.16); hb[i:i+len(tt)]+=np.sin(2*np.pi*58*tt)*np.exp(-tt*22)*g
save('heartbeat',hb,.8)
save('wish',seq((69,76,81,88),.22,3.0),.4)
# ---- creatures ----
def hoo(): # hoopoe: «ҳуп-ҳуп-ҳуп»
    parts=[]
    for k in range(3): t=T(.13); f=np.interp(t/.13,[0,.3,1],[420,470,400]); parts+=[np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.13)**1.4*.9,np.zeros(int(.07*SR))]
    return np.concatenate(parts)
save('hoopoe',hoo(),.6)
def hoot(): t=T(.5); f=np.interp(t/.5,[0,.2,1],[330,410,300]); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.5)**1.6
save('owl',np.concatenate([hoot(),np.zeros(int(.18*SR)),hoot()]),.55)
save('sniff',np.concatenate([env(norm(filt(noise(.1),1200,5000)),.01,.05),np.zeros(int(.07*SR)),env(norm(filt(noise(.09),1400,5200)),.01,.05)]),.4)
save('frog',np.concatenate([frog(),np.zeros(int(.07*SR)),frog(),np.zeros(int(.07*SR)),frog()]),.5)
def camelv(): d=1.0; t=T(d); f=np.interp(t/d,[0,.2,.7,1],[150,240,200,120]); x=((np.cumsum(f*(1+.06*lfo(d,12,3)))/SR)%1)*2-1; return norm(filt(x,200,1300)+filt(noise(d),300,900)*.3)*np.sin(np.pi*t/d)**.7
save('camel',camelv(),.7)
def squawk(): d=.3; t=T(d); f=np.interp(t/d,[0,.3,1],[900,1500,1000]); x=((np.cumsum(f*(1+.03*lfo(d,30,3)))/SR)%1)*2-1; return norm(filt(x,700,4200))*np.sin(np.pi*t/d)**.8
save('squawk',np.concatenate([squawk(),np.zeros(int(.08*SR)),squawk()*.8]),.6)
save('click',np.concatenate([np.concatenate([norm(filt(noise(.015),2000,7000))*np.exp(-T(.015)*200),np.zeros(int(.04*SR))]) for _ in range(5)]),.5)
save('turtle2',np.concatenate([np.zeros(10),(np.sin(2*np.pi*np.cumsum(np.interp(T(2.2)/2.2,[0,.3,.7,1],[88,140,120,76]))/SR)+.5*np.sin(4*np.pi*np.cumsum(np.interp(T(2.2)/2.2,[0,.3,.7,1],[88,140,120,76]))/SR))*np.sin(np.pi*T(2.2)/2.2)**1.2]),.7)
for n,f,k in (('v_hoopoe',380,4),('v_owl',150,3),('v_parrot',620,5),('v_miller',120,3),('v_rain',58,3),('v_echo',300,3),('v_gardener',100,3),('v_tortoise',92,3),('v_fox',460,3),('v_mother',280,3)):
    x=np.concatenate([np.concatenate([blip(f),np.zeros(int(.02*SR))]) for _ in range(k)]); save(n,x,.5)
# ---- the wheel, the rain on leaves, a light switching on ----
save('wheelcreak',env(norm(filt(noise(2.0),80,600))*(.3+.7*lfo(2.0,6,8)**2)+filt(np.sin(2*np.pi*np.cumsum(260+60*lfo(2.0,5,9))/SR)*lfo(2.0,3,10)**3,200,1500)*.3,.1,.25),.5)
save('chime',seq((88,93,100),.18,1.8),.45)
save('growth',env(norm(filt(noise(2.4),200,1200))*np.sin(np.pi*T(2.4)/2.4)**2*.6,.3,.6)+np.pad(seq((72,76,79,84,88),.3,1.6)[:int(2.4*SR)],(0,0)),.6)
