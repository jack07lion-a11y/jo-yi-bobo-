# episode 2 sprites: the hero, the cat and the village people are taken from episode one; every creature and prop here is new
import os,sys,json,shutil,math
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT+'/ep2'); sys.path[:0]=[ROOT+'/art',ROOT+'/ep2']
from PIL import Image
import creatures as C, props as R
from rig import P
OUT=ROOT+'/ep2/web/a/'; E1=ROOT+'/ep1/web/a/'; os.makedirs(OUT,exist_ok=True)
man1=json.load(open(ROOT+'/ep1/web/data.json'))['sprites']; MAN={}
for n in ['hero','cat','woman','man','fox','bird','donkey']: shutil.copy(E1+n+'.png',OUT+n+'.png'); MAN[n]=man1[n]
for n in ['log','plank','rock0','rock1','rock2','stick','apple','boughs','sapling','nest','slab','rocks3','m1','m2','f1','front','forest','forest2','spires','spires2','hills','swamp','swamp2','cave1','cave2','deep1','deep2','vg_back','vg_near']+['cloud%d'%i for i in range(6)]:
    if os.path.exists(E1+n+'.png'): shutil.copy(E1+n+'.png',OUT+n+'.png')
    if n in man1: MAN[n]=man1[n]
def save(n,im): im.save(OUT+n+'.png',optimize=True)
def atlas(name,anims,ax=None,ay=None):
    cw=max(f.width for v in anims.values() for f in v); ch=max(f.height for v in anims.values() for f in v); n=max(len(v) for v in anims.values())
    Sh=Image.new('RGBA',(cw*n,ch*len(anims)),(0,0,0,0)); meta={'w':cw,'h':ch,'ax':ax if ax is not None else cw//2,'ay':ay if ay is not None else ch-1,'rows':{}}
    for r,(k,fr) in enumerate(anims.items()):
        for i,f in enumerate(fr): Sh.paste(f,(i*cw+(cw-f.width)//2,r*ch+(ch-f.height)))
        meta['rows'][k]=[r,len(fr)]
    save(name,Sh); MAN[name]=meta
import alive as A
TAU=2*math.pi
atlas('bobo',{'idle':[A.bobo('stand',i*.25) for i in range(16)],'walk':[A.bobo('walk',i*.1,i/16*TAU) for i in range(16)],'kneel':[A.bobo('kneel',i*.25) for i in range(8)],'talk':[A.bobo('stand',i*.25,talk=True) for i in range(8)]},ax=52,ay=113)
def folk(kind,c1,c2,k=1.6,**kw): return [A.folk(kind,-1,c1,c2,1,blink=(i==6),**kw).resize((int(34*k),int(44*k)),Image.NEAREST) for i in range(8)]
atlas('gardener',{'idle':folk('man','5c8a58','e8d8a0')},ax=26,ay=68)
atlas('miller',{'idle':folk('man','8c6a4c','e8dcc0')},ax=26,ay=68)
atlas('mother',{'idle':folk('woman','c8506a','e8a83c'),'sad':folk('woman','6a5478','c8506a',sad=True)},ax=26,ay=68)
atlas('hoopoe',{'sit':[C.hoopoe(i,'sit') for i in range(24)],'fly':[C.hoopoe(i,'fly') for i in range(6)],'trap':[C.hoopoe(i,'trap') for i in range(8)]})
atlas('hedgehog',{'walk':[C.hedgehog(i,'walk') for i in range(8)],'curl':[C.hedgehog(0,'curl')]})
atlas('owl',{'sit':[C.owl(i,'sit') for i in range(24)]})
atlas('tortoise',{'walk':[C.tortoise(i,'walk') for i in range(12)],'talk':[C.tortoise(i,'talk') for i in range(12)]})
atlas('frog',{'hop':[C.frog(i,'hop') for i in range(8)],'croak':[C.frog(i,'croak') for i in range(8)]})
atlas('mole',{'idle':[C.mole(i,'x') for i in range(8)]})
atlas('camel',{'walk':[C.camel(i,'walk') for i in range(12)],'idle':[C.camel(0,'idle')]})
atlas('parrot',{'idle':[C.parrot(i,'idle') for i in range(8)],'talk':[C.parrot(i,'talk') for i in range(4)]})
atlas('lizard',{'run':[C.lizard(i,'x') for i in range(8)]})
atlas('scorpion',{'walk':[C.scorpion(i,'x') for i in range(8)]})
atlas('heron',{'idle':[C.heron(i,'x') for i in range(12)]})
atlas('firefly',{'a':[C.firefly(0,'x')]})
save('raingiant',C.rain_giant_face())
atlas('bed',{'lie':[R.bed(i) for i in range(16)]},ax=95,ay=99)
def pr(name,w,h,fn): p=P(w,h); fn(p); save(name,p.done())
pr('gravestone',32,60,R.gravestone); pr('mound',80,40,R.mound); pr('shroud',108,28,R.shroud); pr('spade',20,64,R.spade); pr('lamp',32,40,R.lamp)
pr('rope',56,34,R.rope); pr('pouch',32,36,R.pouch); pr('loaf',28,22,R.loaf); pr('lantern',34,44,R.lantern_big); pr('seed',16,16,R.seed); pr('fruit',20,20,R.fruit)
save('mill',R.mill()); save('hut1',R.hut(1)); save('hut2',R.hut(2)); save('treegiant',R.tree_giant()); save('sundial',R.sundial()); save('alchtable',R.table_alchemy())
for i in range(4): save('statue%d'%i,R.statue(i))
for i in range(2): save('gowl%d'%i,R.guardian_owl(i))
for i in range(3): save('mural%d'%i,R.mural(i))
save('wheel2',C.wheel_spoke(40,0))
json.dump({'zones':__import__('zones').Z,'sprites':MAN},open(ROOT+'/ep2/web/data.json','w'),separators=(',',':'))
print('sprites',len(MAN))
