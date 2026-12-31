# how far each voice line stands above music + effects, and the loudness every half second
import re,sys,numpy as np; sys.path.insert(0,'tools'); import fmix
s=open('projects/loo/mix.py').read().replace("finish(voice,.60,.62)","VO=voice"); exec(s,globals())
V=np.zeros((X_['N'],2))
for q in X_['J']['lines']: x=VO(q,rd(f"projects/loo/vo/{q['id']}.wav")); r=np.sqrt((x[np.abs(x)>.01]**2).mean()); put(V,x*(.105/r),q['start'])
o=[]
for q in X_['J']['lines']:
    a,b=int(q['start']*S),int(q['end']*S); rm=lambda z:np.sqrt((z[a:b]**2).mean()+1e-12); v=1.3*rm(V); m=.60*.36*rm(X_['B']); f=.62*.5*rm(X_['F']); o.append('%s %.0f(m%.0f f%.0f)'%(q['id'],20*np.log10(v/np.hypot(m,f)),20*np.log10(v/m),20*np.log10(v/f)))
print(' '.join(o)); x=rd('projects/loo/build/mix.wav'); h=S//2; print(' '.join('%d'%(20*np.log10(np.sqrt((x[i:i+h]**2).mean())+1e-6)) for i in range(0,len(x)-h,h)))
