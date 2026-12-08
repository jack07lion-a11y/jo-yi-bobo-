import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from synth import *
from t4_audio_voice import voice
M=Mix(30.0)
E={'E3':164.8,'F3':174.6,'A3':220,'B3':246.9,'C4':261.6,'D4':293.7,'E4':329.6,'F4':349.2,'A4':440,'B4':493.9,'C5':523.3,'E5':659,'G3':196}
bell=lambda d=6:sum(np.sin(2*np.pi*f*tt(d))*np.exp(-tt(d)*a) for f,a in ((220,.7),(331,.6),(587,1.0),(1175,1.4),(1397,1.9)))*.3
for k,t in enumerate((.9,2.7,4.6)): M.add(boom(2.6,40),t,.6); M.add(bell(),t+.02,.7)          # the mended bell rings three times
M.add(pad([E['E3'],E['B3'],E['E4']],5.2)*curve(5.2,[(0,0),(1,1),(4.5,1),(5.2,0)]),0,.55)
# the city sings: a choir of voices over a drone, major colour (E, G# → used as A major feel)
for i,(t,f) in enumerate([(5.2,E['E4']),(6.4,E['A4']),(7.6,E['B4']),(8.8,E['C5']),(5.6,E['A3']),(7.0,E['E3']*2),(8.2,E['A3']),(9.0,E['E4'])]):
    M.add(voice(f,1.8,.3),t,.5,pan=-.6+(i%4)*.4)
M.add(pad([E['A3'],E['E4'],E['A4'],E['C5']],5.4)*curve(5.4,[(0,0),(1,1),(4.4,1),(5.4,0)]),5.0,.6)
M.add(lib('cheer'),7.0,.25)
# water returns
M.add(loop_to(lib('river'),6)*curve(6,[(0,0),(2,.6),(5,.8),(6,.5)]),10.0,.6)
M.add(lib('splash'),11.2,.3); M.add(lib('good'),13.0,.3)
for t,n in [(10.4,'E4'),(11.2,'A4'),(12.0,'B4'),(12.8,'C5'),(13.6,'E5'),(14.4,'B4')]: M.add(pluck(E[n],2.4,.5),t,.5,pan=.2)
M.add(pad([E['A3'],E['E4'],E['C5']],5.4)*curve(5.4,[(0,0),(1,1),(4.4,1),(5.4,0)]),10.2,.5)
# the long road: walking rhythm, farewell
for k in range(22): M.add(boom(.22,100+(k%4==0)*30,.5),15.5+k*.27,.28*(1 if k%4==0 else .5))
for t,n in [(15.6,'E4'),(16.3,'F4'),(17.0,'A4'),(17.7,'B4'),(18.4,'A4'),(19.1,'F4'),(19.8,'E4')]: M.add(pluck(E[n],2.2,.5),t,.5)
M.add(lib('meow'),17.2,.25); M.add(lib('chirp'),18.5,.25)
M.add(pad([E['E3'],E['A3'],E['C4']],5.8)*curve(5.8,[(0,0),(1,1),(4.8,1),(5.8,0)]),15.4,.5)
# home: crickets, wind, a distant echo of the choir
M.add(loop_to(lib('night'),9)*curve(9,[(0,0),(1.5,.6),(7,.6),(9,0)]),21.0,.5)
for i,(t,f) in enumerate([(23.0,E['E4']),(24.2,E['A4']),(25.4,E['B4'])]): M.add(voice(f,2.0,.12),t,.5,pan=.6)
M.add(pad([E['E3'],E['B3'],E['E4']],5.4)*curve(5.4,[(0,0),(1.2,1),(4.4,1),(5.4,0)]),21.0,.45)
M.add(lib('purr'),22.0,.25)
# the end
M.add(pad([E['E3'],E['B3'],E['E4'],E['A4']],4.2)*curve(4.2,[(0,0),(.8,1),(3,.8),(4.2,0)]),26.0,.6)
M.add(bell(5),26.3,.35)
M.save('/tmp/claude-0/s/174577653463/scratchpad/t5.wav'); print('ok')
