import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from synth import *
M=Mix(30.0)
E={'E3':164.8,'F3':174.6,'A3':220,'B3':246.9,'C4':261.6,'E4':329.6,'F4':349.2,'A4':440,'B4':493.9,'C5':523.3,'E5':659}
M.add(filt(noise(30),None,260)*curve(30,[(0,.05),(9,.06),(13,.35),(18,.1),(24,.05),(30,.0)]),0,.35)
# camp: fire, soft strings
M.add(lib('fire')*curve(len(lib('fire'))/SR,[(0,.0),(1,.6),(4,.6),(5,0)]) if False else loop_to(lib('fire'),5)*curve(5,[(0,0),(.8,.7),(4,.6),(5,0)]),0,.5)
for t,n in [(.6,'E3'),(1.9,'B3'),(3.0,'E4')]: M.add(pluck(E[n],3),t,.55)
M.add(pad([E['E3'],E['B3'],E['E4']],5)*curve(5,[(0,0),(1,1),(4,1),(5,0)]),0,.5)
# listening: the music drops out; only rings and the owl
for k in range(9): M.add(env(np.sin(2*np.pi*(660+k%3*110)*tt(1.4))*np.exp(-tt(1.4)*3),.005,.4),5.2+k*.45,.1,pan=-.6+(k%3)*.6)
M.add(swell(4,200,1500,.5),4.6,.4)
# surf: rhythm and wind
for k in range(16): M.add(boom(.22,110+(k%4==0)*40,.5),9.1+k*.29,.3*(1 if k%4==0 else .55))
for i,(t,n) in enumerate([(9.2,'E4'),(9.8,'A4'),(10.3,'B4'),(10.8,'C5'),(11.3,'B4'),(11.9,'A4'),(12.5,'E5'),(13.1,'C5')]): M.add(pluck(E[n],1.8,.55),t,.5,pan=(-.3 if i%2 else .3))
M.add(filt(noise(4.8),400,3000)*curve(4.8,[(0,.1),(2.5,.7),(4.8,0)]),9.0,.35)
M.add(pad([E['E3'],E['A3'],E['C4']],4.8)*curve(4.8,[(0,0),(1,1),(4,1),(4.8,0)]),9.0,.45)
# lantern: tension, drips, a single bell-like tone
for k in range(5): M.add(env(np.sin(2*np.pi*1800*tt(.05))*np.exp(-tt(.05)*60),.001,.02),14.1+k*.8,.2,pan=(-.4+k*.2))
M.add(pad([E['E3'],E['F3'],E['B3']],4.6)*curve(4.6,[(0,0),(1,1),(3.6,1),(4.6,0)]),13.6,.5)
M.add(boom(1.4,60),17.0,.5); M.add(lib('chirp'),15.0,.2)
# hum: Yovar's own voice — three sine notes with vibrato, then the citizen answers an octave above
def voice(f,d,v=.4):
    t=tt(d); x=np.sin(2*np.pi*f*t+.4*np.sin(2*np.pi*5.2*t))+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t); return env(filt(x,150,3000),.15,.5)*v
for t,f in [(18.4,E['E3']*2),(19.4,E['A3']),(20.4,E['B3']),(21.3,E['C4'])]: M.add(voice(f,1.2,.35),t,.5,pan=-.3)
for t,f in [(20.6,E['E4']),(21.5,E['A4']),(22.4,E['B4'])]: M.add(voice(f,1.4,.3),t,.5,pan=.3)
M.add(pad([E['E3'],E['B3'],E['E4']],5.6)*curve(5.6,[(0,0),(2,1),(5,1),(5.6,0)]),18.0,.4)
# city sunrise: full, warm
M.add(pad([E['E3'],E['B3'],E['E4'],E['A4']],6.6)*curve(6.6,[(0,0),(1,1),(5,1),(6.6,0)]),23.4,.7)
M.add(lib('bell'),24.0,.3); M.add(lib('bell'),26.4,.25)
for t,n in [(23.8,'E5'),(24.9,'B4'),(26.0,'A4'),(27.1,'E4')]: M.add(pluck(E[n],3.4,.35),t,.5)
M.add(loop_to(lib('night'),30)*curve(30,[(0,.35),(14,.1),(30,0)]),0,.3)
M.save('/tmp/claude-0/s/174577653463/scratchpad/t4.wav'); print('ok')
