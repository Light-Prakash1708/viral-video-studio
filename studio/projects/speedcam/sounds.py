# original, soft sound effects for the camera character and Theory Mode
import numpy as np,sys; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(3); O='projects/speedcam/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32)
def ad(n,a,d): t=np.arange(n)/SR; return np.clip(t/a,0,1)*np.exp(-np.maximum(0,t-a)/d)
def glide(fr,d,vib=0,vr=7,h=(1,.25,.08)): # pitch curve through points
    t=T(d); f=np.interp(t,np.linspace(0,d,len(fr)),fr)*(1+vib*np.sin(2*np.pi*vr*t)); ph=2*np.pi*np.cumsum(f)/SR; return sum(a*np.sin(ph*(k+1)) for k,a in enumerate(h))
def seq(parts,gap=.02): return np.concatenate([np.concatenate([p,np.zeros(int(gap*SR))]) for p in parts])
def chirp(fs,ds,v=.02): return lp(seq([glide(f,d,v)*np.sin(np.pi*np.clip(T(d)/d,0,1))**.6 for f,d in zip(fs,ds)]),4200)
S={}
S['happy']=chirp([(520,880),(700,1180),(980,1500)],[.1,.1,.17]); S['angry']=chirp([(420,300),(300,190)],[.13,.24],.05); S['curious']=chirp([(430,560),(520,900)],[.11,.2]); S['sleepy']=chirp([(520,400,210,130)],[1.15],.04)
t=T(.75); S['skid']=lp(hp(N(.75),500),2600)*np.clip(t/.05,0,1)*np.clip((.75-t)/.3,0,1)*.35+glide((820,760,560),.75,.02,19,(1,.4))*.14*np.clip(t/.05,0,1)*np.clip((.75-t)/.3,0,1)
a=hp(lp(N(.03),5200),900)*np.exp(-T(.03)/.006); S['shutter']=np.concatenate([a,np.zeros(int(.055*SR)),a[::-1]*.5+a*.8,np.zeros(int(.02*SR))])
d=1.5; t=T(d); up=lp(hp(N(d),300),2400)*np.exp(-((t-.16)/.12)**2)*.6; bell=sum(np.sin(2*np.pi*f*t)*np.exp(-np.maximum(0,t-.16-k*.05)/.42)*(t>.16+k*.05)*.2 for k,f in enumerate((523.3,784,1046.5,1318.5))); sub=np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.16,.7],[120,95,46]))/SR)*np.exp(-np.maximum(0,t-.16)/.25)*(t>.1)*.6; S['theory']=up+bell+sub
d=.6; t=T(d); S['rip']=lp(hp(N(d),700),4200)*(np.abs(np.sin(2*np.pi*(17+30*t)*t))**.5)*np.clip(t/.02,0,1)*np.exp(-t/.2)
d=.5; t=T(d); S['thud']=np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.06,.5],[130,70,44]))/SR)*np.exp(-t/.13)+lp(N(d),700)*np.exp(-t/.05)*.5
sq=lambda f,d:lp(np.sign(np.sin(2*np.pi*f*T(d)))*np.exp(-T(d)/(d*.8)),3200)*.5
S['game_good']=seq([sq(659,.07),sq(988,.07),sq(1319,.2)],.005); S['game_over']=seq([sq(392,.12),sq(330,.12),sq(247,.3)],.01); S['coin8']=seq([sq(988,.05),sq(1319,.22)],.003)
d=2.4; t=T(d); S['crickets']=hp(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*(np.sin(2*np.pi*1.6*t)>.15),2500)*.5*np.clip(t/.2,0,1)*np.clip((d-t)/.4,0,1); S['crickets']=lp(S['crickets'],5200)
d=1.1; t=T(d); S['pass']=lp(N(d),1100)*np.exp(-((t-.5)/.2)**2)*.8+glide((150,150,118,112),d,.01,9,(1,.7,.45,.25))*np.exp(-((t-.5)/.24)**2)*.5
for k,x in S.items():
    x=np.asarray(x,np.float32); n=min(len(x)//8,int(.02*SR)); x[-n:]*=np.linspace(1,0,n); x=x/np.abs(x).max()*.7; write_wav(O+k+'.wav',np.stack([x,x],1).astype(np.float32))
