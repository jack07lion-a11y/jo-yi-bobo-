# Episode 2 «Номаи шаҳри хомӯш» is only a working title; the real name is chosen by the owner.
# geometry shared by the painter and the game: [x0,x1,y0,y1,mat]
# mat: g grass, r rock, s gravel, m mud, c cave, b bed, d sand, f wood floor, k ruin tile
Z={}
def zone(k,w,biome,segs,water=(),decor=()): Z[k]=dict(w=w,biome=biome,segs=segs,water=list(water),decor=list(decor))

zone('field',2700,'meadow',[[0,2700,228,228,'g']],
  decor=[['poplar',70,150],['apricot',260,100],['poplar',620,140],['birch',900,110],['apricot',1290,95],['poplar',2250,150],['house',2330,0],['apricot',2640,100]])
zone('bed',640,'room',[[0,640,228,228,'f']])
zone('grave',2600,'dusk',[[0,300,228,228,'g'],[300,700,228,228,'g'],[700,1100,228,200,'g'],[1100,1900,200,200,'g'],[1900,2600,200,200,'g']],
  decor=[['house',90,0],['poplar',560,140],['juniper',840,90],['birch',1240,120],['juniper',1560,100],['juniper',2200,110],['birch',2480,120]])
zone('rainroad',3200,'rain',[[0,700,228,228,'g'],[700,820,230,230,'m'],[820,1500,228,228,'g'],[1500,1580,226,226,'r'],[1640,2300,228,228,'g'],[2300,2440,232,232,'m'],[2440,3200,228,228,'g']],
  water=[[1580,1640,244]],
  decor=[['birch',120,140],['juniper',330,90],['birch',900,120],['juniper',1180,80],['dead',1460,110],['birch',1880,130],['juniper',2140,100],['birch',2760,150],['juniper',3050,110]])
zone('mill',2500,'rain',[[0,520,228,228,'g'],[520,2000,228,228,'g'],[2000,2500,228,228,'g']],
  water=[[900,1500,246]],
  decor=[['poplar',100,150],['birch',360,120],['poplar',1650,150],['mill',1700,0],['birch',2280,130],['juniper',2420,90]])
zone('grove',3000,'rainforest',[[0,600,228,228,'m'],[600,1500,228,228,'m'],[1500,2200,228,228,'g'],[2200,3000,228,228,'m']],
  decor=[['juniper',80,150],['birch',360,130],['juniper',700,160],['birch',1040,120],['juniper',1400,150],['birch',1800,140],['juniper',2100,160],['birch',2500,130],['juniper',2860,150]])
zone('ravine',2600,'ravine',[[0,640,228,228,'r'],[1240,1700,228,228,'r'],[1700,1900,228,200,'r'],[1900,2600,200,200,'r']],
  water=[[640,1240,262]],
  decor=[['juniper',120,100],['dead',520,90],['juniper',1360,80],['birch',1880,100],['juniper',2420,90]])
zone('cliff',2500,'cliffrain',[[0,500,228,228,'r'],[500,760,176,176,'r'],[820,1000,176,176,'r'],[1000,1240,124,124,'r'],[1240,1500,124,124,'r'],[1500,1700,76,76,'r'],[1700,2000,76,76,'r'],[2000,2500,34,34,'r']],
  decor=[['dead',140,120],['juniper',600,70],['dead',1100,70],['juniper',1380,60],['dead',1800,60],['juniper',2300,50]])
zone('dunes',3400,'desert',[[0,3400,228,228,'d']],
  decor=[['dead',320,70],['dead',1250,50],['dead',2070,80],['dead',2900,60]])
zone('ruins',3000,'ruin',[[0,500,228,228,'k'],[500,1400,228,228,'k'],[1400,1900,228,200,'k'],[1900,3000,200,200,'k']],
  decor=[])
zone('alchemy',2100,'cave',[[0,2100,228,228,'c']],decor=[])
zone('valley',3000,'frozen',[[0,3000,228,228,'g']],
  decor=[['poplar',120,150],['house',420,0],['apricot',900,100],['house',1250,0],['poplar',1620,140],['house',1990,0],['apricot',2400,100],['poplar',2900,150]])
zone('tree',2400,'golden',[[0,700,228,228,'g'],[700,2400,228,228,'g']],
  decor=[['juniper',100,120],['birch',380,110],['juniper',2200,120]])
zone('oasis',2800,'dawn',[[0,2800,228,228,'g']],water=[[300,640,244]],
  decor=[['poplar',90,150],['birch',820,120],['apricot',1180,100],['poplar',2540,150],['juniper',2700,110]])
