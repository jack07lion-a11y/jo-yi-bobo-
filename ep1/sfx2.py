import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('sfx.py').read().split("c=canvas(); c+=rawwind(L,1,420)")[0])
# part two: steady rain with wind, and thunder rolling across the ridge
c=canvas()
for ch in range(2):
    n=noise(L); c[:,ch]=norm(filt(n,900,6500))*.34+norm(filt(noise(L),250,900))*.16*(.7+lfo(L,.3,80+ch)*.5)
c+=rawwind(L,81,520)*.3; scatter(c,drip,2.2,.09,82); save('rain',loop(c),.6,'72k')
def thunder(seed):
    d=4.2; t=T(d); out=[]
    for ch in range(2):
        low=norm(filt(np.cumsum(noise(d)),28,190)); crack=norm(filt(noise(d),500,3800))
        env=np.exp(-t*.85)*np.minimum(1,t/.02)*(.55+.45*lfo(d,5,seed+ch)); out.append(low*env+crack*np.exp(-t*7)*.55)
    return np.stack(out,1)
save('thunder',thunder(91),.85,'72k')
