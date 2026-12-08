import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from synth import *
M=Mix(30.0)
# beds
M.add(loop_to(lib('river'),8.5)*curve(8.5,[(0,.0),(.6,.5),(4,.5),(8.4,0)]),0,.55)
M.add(loop_to(lib('forest'),30)*curve(30,[(0,.2),(9,.2),(15,.45),(16,.3),(23,.12),(30,.0)]),0,.5)
M.add(loop_to(filt(noise(12),200,900),12)*curve(12,[(0,0),(5,.0),(6,.35),(11,.2),(12,0)]),4.6,.35)   # dry wind
for t in (.9,2.3,3.1,13.6,14.9): M.add(lib('chirp'),t,.35,pan=(.5 if t<5 else -.5))
# music: a slow dutar line over a warm pad
M.add(pad([D['D3'],D['A3'],D['D4']],9.4)*curve(9.4,[(0,0),(1.5,1),(8.5,1),(9.4,0)]),0,.6)
mel=[(1.0,'D4'),(1.9,'A3'),(2.7,'C4'),(3.6,'D4'),(5.0,'F4'),(6.0,'E4'),(7.0,'D4'),(8.0,'A3'),
     (9.2,'D4'),(10.0,'F4'),(10.9,'A4'),(11.8,'G4'),(12.7,'F4'),
     (13.4,'D4'),(14.0,'F4'),(14.6,'A4'),(15.2,'C5')]
for t,n in mel: M.add(pluck(D[n]),t,.55,pan=-.1)
M.add(pad([D['D3'],D['F3'],D['A3'],D['C4']],4.4)*curve(4.4,[(0,0),(1,1),(3.5,1),(4.4,0)]),9.0,.5)
# the giant
M.add(boom(3.0,44),16.35,.9); M.add(loop_to(filt(lib('rumble'),None,400),7.5),16.0,.55)
M.add(lib('roar'),18.0,.5)
for k in range(9): M.add(heart(.8),17.0+k*.78,.5+.04*k)
M.add(pad([D['D2'],D['A2'],D['D3']],7.6)*curve(7.6,[(0,0),(1,1),(6,1),(7.6,0)]),16.0,.8)
# rise into the title
M.add(swell(2.2,500,5000,1.0),21.7,.9)
M.add(boom(2.6,52),23.9,.8)
M.add(pad([D['D3'],D['A3'],D['D4'],D['F4'],D['A4']],7)*curve(7,[(0,0),(.4,1),(4,.9),(7,0)]),23.9,1.0)
for i,(dt,n) in enumerate([(0,'D5'),(.35,'A4'),(.7,'F4'),(1.05,'D4'),(1.6,'A4'),(2.2,'D5'),(3.0,'E5')]): M.add(pluck(D[n],3.0,.4),24.2+dt,.5,pan=(-.3+i*.1))
M.add(lib('good'),24.6,.25)
M.add(loop_to(lib('river'),7),23.9,.0)
M.add(loop_to(lib('river'),6)*curve(6,[(0,0),(1,.4),(5,.3),(6,0)]),24.0,.3)
M.save('/tmp/claude-0/s/174577653463/scratchpad/t1.wav')
print('audio ok')
