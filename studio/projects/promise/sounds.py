# balloon jokes, synthesised: pop, deflating raspberry, tired party horn, foil rustle
import sys,numpy as np; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(3); O='projects/promise/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; ph=lambda f:2*np.pi*np.cumsum(f)/SR
def sv(n,x,g=.7,room=.16):
    x=np.asarray(x,np.float32); y=np.r_[x,np.zeros(int(.25*SR),np.float32)]; w=np.zeros_like(y)
    for d,a in((.017,.5),(.031,.35),(.053,.22),(.083,.13)): k=int(d*SR); w[k:]+=y[:-k]*a
    y=y+w*room; y=y/np.abs(y).max()*g; write_wav(O+n+'.wav',np.stack([y,y*.96],1).astype(np.float32))
t=T(.35); sv('bpop',hp(r.standard_normal(len(t)),350)*np.exp(-t/.018)+1.6*np.sin(ph(70+240*np.exp(-t/.02)))*np.exp(-t/.05),.8,.5)
t=T(.75); f=(230-90*(t/.75)+38*np.sin(2*np.pi*7*t)+14*np.sin(2*np.pi*23*t)); e=np.minimum(1,t/.02)*np.clip((.75-t)/.2,0,1); b=np.tanh(3*np.sin(ph(f))+1.5*np.sin(2*ph(f)+.4)); sv('pfft',(lp(hp(b,260),2600)*.8*(1+.5*np.sin(2*np.pi*31*t))+hp(r.standard_normal(len(t)),2200)*.16)*e,.6)
t=T(1.0); f=np.where(t<.18,392,392*2**(-(np.clip(t-.18,0,1)/.8)*9/12))*(1+.012*np.sin(2*np.pi*6*t)); s=sum(np.sin(k*ph(f))/k**1.1 for k in range(1,9)); sv('sadhorn',lp(s,2300)*np.minimum(1,t/.03)*np.clip((1-t)/.35,0,1),.5,.3)
t=T(.6); f=np.interp(t,[0,.12,.6],[330,494,523]); s=sum(np.sin(k*ph(f))/k for k in range(1,10)); sv('horn',lp(s,3200)*np.minimum(1,t/.02)*np.clip((.6-t)/.12,0,1),.5,.3)
t=T(.5); g=np.zeros(len(t)); [g.__setitem__(slice(i,i+400),g[i:i+400]+np.exp(-np.arange(min(400,len(t)-i))/60)*r.uniform(.3,1)) for i in r.integers(0,len(t)-401,34)]; sv('foil',hp(r.standard_normal(len(t)),2600)*g*np.clip((.5-t)/.2,0,1),.45)
print('ok')
