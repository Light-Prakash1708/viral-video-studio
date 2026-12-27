# the new opening's own sounds, laid over the finished mix (first 24 s only): her hum, the smoke, the shawl, the run, the lamp going out
import numpy as np, soundfile as sf, sys
S=48000; P='/root/growkaz-stickman-studio/projects/'; x,sr=sf.read(P+'darshan/build/mix.wav'); assert sr==S; x=x if x.ndim==2 else np.stack([x,x],1); y=x.copy()
def rd(p):
    a,r=sf.read(P+p); a=a if a.ndim==2 else np.stack([a,a],1)
    if r!=S: n=int(len(a)*S/r); a=np.stack([np.interp(np.linspace(0,len(a)-1,n),np.arange(len(a)),a[:,c]) for c in (0,1)],1)
    return a
def add(p,t,db,a=0,b=None,fi=.03,fo=.2,pan=0):
    q=rd(p)[int(a*S):int(b*S) if b else None].copy(); n=len(q); e=np.ones(n); i,o=int(fi*S),int(fo*S); e[:i]=np.linspace(0,1,i); e[-o:]*=np.linspace(1,0,o); q*=e[:,None]*10**(db/20); q[:,0]*=1-max(0,pan)*.6; q[:,1]*=1+min(0,pan)*.6; k=int(t*S); y[k:k+n]+=q
add('naav/sfx/lullaby.wav',1.75,-11,0,4.0,.5,2.2,.35)
add('darshan/sfx/glow.wav',2.0,-22); add('darshan/sfx/shimmer.wav',3.7,-15,fo=.8,pan=.5); add('darshan/sfx/wind.wav',3.6,-15,2,6.6,.6,1.6,.4); add('darshan/sfx/breath.wav',4.75,-15,0,1.2,fo=.4,pan=-.4)
add('darshan/sfx/cloth.wav',6.1,-13); add('darshan/sfx/cloth.wav',6.65,-15); add('darshan/sfx/breath.wav',8.1,-17,0,1.6,fo=.6)
add('darshan/sfx/fire.wav',9.3,-23,fo=1); add('darshan/sfx/night.wav',9.3,-24,0,7.0,.8,.3); add('darshan/sfx/heartbeat.wav',10.3,-17); add('darshan/sfx/heartbeat.wav',11.75,-14); add('darshan/sfx/cloth.wav',12.15,-17)
add('darshan/sfx/run.wav',12.8,-6,fo=.1); add('darshan/sfx/run.wav',14.1,-3,0,1.0,fo=.1); add('darshan/sfx/wind.wav',12.8,-17,5,8.1,.1,.2); add('naav/sfx/breath.wav',14.9,-13,fo=.2); add('darshan/sfx/thump.wav',15.62,-9); add('darshan/sfx/low.wav',15.7,-13)
add('darshan/sfx/swell.wav',19.3,-17); add('darshan/sfx/shimmer.wav',20.1,-17,fo=.8); add('darshan/sfx/bowl.wav',21.0,-20,fo=1.2)
t=np.arange(len(y))/S; g=np.interp(t,[0,15.84,15.95,16.32,16.55,1e6],[1,1,.22,.22,1,1]); y*=g[:,None]
pk=10**(-1.3/20); w=y[:int(24*S)]; ab=np.abs(w).max(1); k=int(.004*S); m=np.maximum.reduceat(ab,np.arange(0,len(ab),k)); m=np.maximum(m,np.maximum(np.roll(m,1),np.roll(m,-1))); G=np.interp(np.arange(len(ab)),np.arange(len(m))*k+k/2,np.minimum(1,pk/np.maximum(m,1e-6))); y[:len(w)]=w*np.minimum(G,1)[:,None]; y[:len(w)]=np.clip(y[:len(w)],-pk,pk)
sf.write(P+'darshan/build/mix_v2.wav',y,S,subtype='PCM_24')
r=lambda a,i,j:20*np.log10(np.sqrt((a[int(i*S):int(j*S)]**2).mean())+1e-9)
for i,j in ((0,.6),(.6,1.8),(1.8,4.9),(4.9,5.7),(6,7.2),(7.3,8.5),(9.6,12),(12.2,12.9),(13,15.8),(15.95,16.3),(16.5,18.4),(19.6,21.2),(21.3,22.5)): print(i,j,'was %.1f now %.1f'%(r(x,i,j),r(y,i,j)))
