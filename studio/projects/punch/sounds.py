# original sound effects for the Punch film
import numpy as np,sys,shutil,glob,os; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(26); O='projects/punch/sfx/'; os.makedirs(O,exist_ok=True); T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
def fade(x,a=.004,b=.05): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR)
dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
for k in ('birds','crickets','heart','reveal','bloom','low','curious','nope','ok','swell','idea','sadbone','fall','bonk','clink','pageflip','thump','mark','tk','typew','rains','boom','kaching'):
    f=[p for q in('sarkari','chalk') for p in glob.glob(f'projects/{q}/sfx/{k}.wav')]; shutil.copy(f[0],O+k+'.wav') if f else print('no',k)
def coo(fs,d,q=.35):   # small, soft, round monkey voice
    t=T(d); f=np.interp(t,np.linspace(0,d,len(fs)),fs)*(1+.012*np.sin(2*np.pi*7*t)); p=2*np.pi*np.cumsum(f)/SR; return fade((np.sin(p)+.32*np.sin(2*p)+.12*np.sin(3*p))*np.sin(np.pi*np.clip(t/d,0,1))**.7+lp(N(d),1800)*.03,.03,.1)
S['coo']=coo([520,640,600,470],.55); S['cooq']=coo([480,520,760],.42); S['cooh']=np.concatenate([coo([560,700,620],.3),np.zeros(int(.09*SR)),coo([600,780,680],.34)]); S['squeak']=coo([900,1250,820],.2)
t=T(.5); S['grunt']=fade(lp((gl(t,[0,.12,.5],[170,210,120])+.5*np.sign(gl(t,[0,.12,.5],[85,105,60])))*np.sin(np.pi*np.clip(t/.42,0,1))**.5+N(.5)*.2,900),.02,.12)
t=T(.4); S['pat']=fade(gl(t,[0,.05,.4],[150,85,60])*dk(t,.05)+lp(N(.4),900)*dk(t,.02)*.7,.001,.1)
x=np.zeros(int(1.1*SR)); 
for k in range(8): a=int((.04+k*.115)*SR); n=int(.12*SR); q=np.arange(n)/SR; x[a:a+n]+=(np.sin(2*np.pi*120*q)*.8+lp(N(.12),1200)[:n]*.5)*np.exp(-q/.018)*(1-.05*k)
S['patter']=fade(x,.002,.1)
t=T(3.2); S['groom']=fade(sum(lp(hp(N(3.2),1500),5200)*np.exp(-((t-k)/.05)**2)*g for k,g in zip(np.arange(.15,3.1,.27),r.uniform(.5,1,12))),.02,.3)
t=T(8.); S['projector']=fade((lp(hp(N(8.),500),3200)*(.35+.65*(np.sin(2*np.pi*18*t)>.55))*.5+np.sin(2*np.pi*72*t)*.12),.3,1.)
t=T(.9); S['shut']=fade(sum((hp(N(.9),1800)*dk(t,.008,k)+gl(t,[0,.9],[300,180])*dk(t,.02,k)*.4) for k in(.01,.09)),.001,.1)
t=T(.3); S['like']=fade((np.sin(2*np.pi*880*t)*dk(t,.05)+np.sin(2*np.pi*1318*t)*dk(t,.07,.06)),.001,.08)
S['likes']=np.zeros(int(3.2*SR)); 
for k in range(16): a=int(r.uniform(0,2.8)*SR); S['likes'][a:a+len(S['like'])]+=S['like'][:len(S['likes'])-a]*r.uniform(.3,1)
t=T(5.); S['bowl']=fade(sum(np.sin(2*np.pi*f*t)*np.exp(-t/q)*g for f,q,g in((262,2.6,1),(524.6,1.8,.5),(787,1.2,.25),(1310,.6,.12))),.004,1.4)
t=T(2.6); S['shimmer']=fade(sum(np.sin(2*np.pi*f*t+i)*np.interp(t,[0,.5+i*.12,2.6],[0,1,0])*.4 for i,f in enumerate((523,659,784,988,1175,1568))),.05,.8)
t=T(.5); S['steam']=fade(hp(N(.5),3000)*np.sin(np.pi*np.clip(t/.5,0,1)),.05,.2)
t=T(1.4); S['heartbeat']=fade(sum(gl(t,[0,1.4],[62,58])*dk(t,.09,k)*g for k,g in((.05,1),(.33,.7))),.004,.2)
for k,x in S.items(): x=np.asarray(x,np.float32); assert np.isfinite(x).all(),k; x=x/np.abs(x).max()*.7; write_wav(O+k+'.wav',np.stack([x,x],1).astype(np.float32))
print(len(S),'sounds')
