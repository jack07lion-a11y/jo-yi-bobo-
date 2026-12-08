import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from synth import *
M=Mix(30.0)
E={'E3':164.8,'F3':174.6,'A3':220,'B3':246.9,'C4':261.6,'E4':329.6,'F4':349.2,'A4':440,'B4':493.9,'C5':523.3,'E5':659}   # E phrygian: a different colour than ep1
# 0-4.6 candle room: silence, a clock-like tick, a single string
M.add(filt(noise(30),None,200)*curve(30,[(0,.05),(8,.05),(14,.5),(19,.55),(19.5,0),(24,0),(24.3,.2),(30,0)]),0,.35)
for k in range(10): M.add(env(np.sin(2*np.pi*900*tt(.03))*.4,.001,.02),.6+k*.9,.18)
for t,n in [(.8,'E3'),(2.0,'B3'),(3.1,'E4')]: M.add(pluck(E[n],3.0,.45),t,.6)
M.add(pad([E['E3'],E['B3']],5)*curve(5,[(0,0),(1.5,1),(4,1),(5,0)]),0,.5)
# 4.4-8.8 leaving home: warm, hopeful
M.add(loop_to(lib('forest'),5)*curve(5,[(0,0),(1,.4),(4,.3),(5,0)]),4.4,.35)
M.add(pad([E['E3'],E['A3'],E['C4'],E['E4']],5)*curve(5,[(0,0),(1,1),(4,1),(5,0)]),4.4,.5)
for t,n in [(4.6,'E4'),(5.4,'F4'),(6.2,'A4'),(7.0,'B4'),(7.9,'C5')]: M.add(pluck(E[n],2.6),t,.55)
# 8.8-15 caravan: rhythmic dutar and hand-drum-like steps
for k in range(24):
    t=8.9+k*.26; M.add(boom(.25,95+ (k%4==0)*30,.5),t,.35*(1 if k%4==0 else .5))
for i,(t,n) in enumerate([(9,'E4'),(9.5,'F4'),(10,'E4'),(10.5,'C4'),(11,'E4'),(11.5,'F4'),(12,'A4'),(12.5,'B4'),(13,'A4'),(13.5,'F4'),(14,'E4')]): M.add(pluck(E[n],1.6,.5),t,.5,pan=(-.2 if i%2 else .2))
M.add(pad([E['E3'],E['A3'],E['E4']],6.2)*curve(6.2,[(0,0),(1,1),(5,1),(6.2,0)]),8.8,.5)
M.add(lib('meow'),12.2,.3)
# 14.8-19 storm: wind roars
M.add(filt(noise(4.6),150,2400)*curve(4.6,[(0,0),(1.2,1),(3.4,1.1),(4.6,0)]),14.6,.8)
M.add(lib('rumble'),14.8,.5)
M.add(pad([E['E3'],E["F3"],E['A3']],4.2)*curve(4.2,[(0,0),(1,1),(3.4,1),(4.2,0)]),14.8,.6)
# 18.8-24 the silent city: everything stops. Only a heartbeat and a faint ring from the dead notes.
for k in range(7): M.add(heart(.7),19.6+k*.9,.5)
for i in range(5): M.add(env(np.sin(2*np.pi*(1318+i*220)*tt(1.8))*np.exp(-tt(1.8)*2.4),.01,.4),20.0+i*.9,.06,pan=-.5+i*.25)
M.add(swell(2.4,300,4000,1.0),21.8,.8)
# 24.2 the bell: the only loud sound in the film, then the title chord
M.add(boom(3.4,38),24.2,.95)
b=sum(np.sin(2*np.pi*f*tt(6))*np.exp(-tt(6)*a) for f,a in ((220,.9),(331,.7),(587,1.1),(1175,1.6),(1397,2.0)))*.28
M.add(b,24.25,.85)
M.add(pad([E['E3'],E['B3'],E['E4'],E['F4']],6)*curve(6,[(0,0),(.4,1),(4.2,.9),(6,0)]),24.4,.8)
for t,n in [(25.4,'E5'),(26.2,'B4'),(27.0,'A4'),(27.9,'E4')]: M.add(pluck(E[n],3.2,.35),t,.5,pan=.15)
M.save('/tmp/claude-0/s/174577653463/scratchpad/t3.wav'); print('ok')
