import numpy as np,sys; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(8); O='projects/speedcam/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32)
def v8(pts,d,amp):   # firing pulses with an uneven burble, exhaust noise on every pulse
    t=T(d); f=np.interp(t,*zip(*pts)); ph=np.cumsum(f)/SR; a=np.interp(t,*zip(*amp)); x=np.zeros_like(t)
    for k,g in ((1,1),(.5,.55),(1.5,.4),(2,.5),(3,.22),(4,.12)): x+=g*np.sin(2*np.pi*ph*k+.4*k)
    pulse=np.exp(-((ph%1)/.16)); x=np.tanh(x*.8+lp(N(d),900)*pulse*1.2); x=lp(x*(.75+.25*np.sin(2*np.pi*ph*.25)),1500); return x*a
S=dict(v8_in=v8([(0,120),(.7,96),(1.2,58),(2.0,42)],2.0,[(0,.0),(.12,1),(.8,.8),(1.3,.45),(2.0,0)]),v8_by=v8([(0,78),(.8,128),(1.1,150),(1.9,96)],1.9,[(0,0),(.5,.6),(1.0,1),(1.35,.7),(1.9,0)]),v8_idle=v8([(0,44),(2,42)],2.2,[(0,0),(.25,.7),(1.8,.6),(2.2,0)]))
d=1.3; t=T(d); S['chain']=sum(np.exp(-np.maximum(0,t-k*.11)/.02)*(t>k*.11)*np.sin(2*np.pi*(1900+r.uniform(-300,300))*t)*.35 for k in range(11))+lp(N(d),500)*.25*np.clip(t/.2,0,1)*np.clip((d-t)/.3,0,1); S['chain']=lp(S['chain'],3600)
d=.5; t=T(d); S['clank']=sum(np.sin(2*np.pi*f*t)*np.exp(-t/q) for f,q in((210,.12),(463,.09),(827,.06),(1290,.035)))*.4+np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.08,.5],[120,62,44]))/SR)*np.exp(-t/.11)
d=.9; t=T(d); S['scan']=lp(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,d],[260,1250]))/SR)*.4+hp(lp(N(d),3000),600)*.12,3600)*np.sin(np.pi*t/d)**.8
d=.11; t=T(d); S['led']=lp(np.sign(np.sin(2*np.pi*880*t)),2600)*np.exp(-t/.035)*.5
for k,x in S.items(): x=np.asarray(x,np.float32); x=x/np.abs(x).max()*.7; write_wav(O+k+'.wav',np.stack([x,x],1).astype(np.float32))
