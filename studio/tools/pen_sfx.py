import numpy as np,sys; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(5); O=sys.argv[1]
def noise(n): return r.standard_normal(n).astype(np.float32)
def env(n,a,b): e=np.ones(n,np.float32); a=int(a*SR); b=int(b*SR); e[:a]=np.linspace(0,1,a); e[-b:]=np.linspace(1,0,b); return e
def bp(x,l,h): return hp(lp(x,h),l)
def marker(d):  # felt tip on paper: soft friction + faint squeak
    n=int(d*SR); t=np.arange(n)/SR; fr=bp(noise(n),900,5200)*(.6+.4*np.abs(np.sin(2*np.pi*(7+2*np.sin(3*t))*t))); f=1750+380*np.sin(2*np.pi*1.3*t)+90*np.sin(2*np.pi*31*t); sq=np.sin(2*np.pi*np.cumsum(f)/SR)*np.clip(np.sin(2*np.pi*2.1*t),0,1)**3*.10
    tap=np.zeros(n,np.float32); m=int(.02*SR); tap[:m]=lp(noise(m),1400)*np.exp(-np.arange(m)/(.004*SR))*2.2
    return (fr*.5+sq)*env(n,.02,.08)+tap
def pencil(d,rate=9,lo=1800,hi=7000,g=.6):
    n=int(d*SR); t=np.arange(n)/SR; ph=np.cumsum(rate*(1+.25*np.sin(2*np.pi*1.1*t)))/SR; a=np.abs(np.sin(np.pi*ph))**.7*(.5+.5*(np.sin(2*np.pi*.8*t+1)>-.6)); return bp(noise(n),lo,hi)*a*g*env(n,.01,.06)
def chalk(d,k):
    n=int(d*SR); x=np.zeros(n,np.float32)
    for i in range(k):
        s=int((i*d/k)*SR+r.uniform(0,.02)*SR); m=int(.09*SR); q=(bp(noise(m),1200,6000)*np.exp(-np.arange(m)/(.02*SR))*1.3+np.sin(2*np.pi*(420+r.uniform(-60,60))*np.arange(m)/SR)*np.exp(-np.arange(m)/(.012*SR))*.6); e=min(n,s+m); x[s:e]+=q[:e-s].astype(np.float32)
    return x
def proj(d):  # film projector
    n=int(d*SR); x=lp(noise(n),500)*.12
    for i in range(int(d*18)):
        s=int(i/18*SR+r.uniform(-.002,.002)*SR); s=max(0,s); m=int(.03*SR); e=min(n,s+m); x[s:e]+=(bp(noise(m),700,4200)*np.exp(-np.arange(m)/(.006*SR))*(.5+.3*(i%2)))[:e-s]
    return x*env(n,.1,.1)
S=dict(marker_s=marker(.65),marker_m=marker(1.1),marker_l=marker(1.9),circle=marker(.6)*.9,pencil=pencil(1.5),pencil_s=pencil(.8),chalk=chalk(2.0,9),projector=proj(12))
for k,x in S.items():
    x=x/np.abs(x).max()*.7; write_wav(f'{O}/{k}.wav',np.stack([x,x],1).astype(np.float32))
