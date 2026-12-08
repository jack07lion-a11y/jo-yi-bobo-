import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from synth import *
def voice(f,d,v=.4):
    t=tt(d); x=np.sin(2*np.pi*f*t+.4*np.sin(2*np.pi*5.2*t))+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t)
    return env(filt(x,150,3000),.15,.5)*v
