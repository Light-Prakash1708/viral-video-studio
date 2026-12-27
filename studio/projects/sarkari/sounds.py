# original sound effects for the government office film
import numpy as np,sys,shutil,glob,os; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(11); O='projects/sarkari/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
def fade(x,a=.004,b=.05): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR)
dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
for k in ('kaching','clink','paper2','idea','sadbone','uhoh','curious','heart','keys','lock','low','reveal','ok','nope','boom','swell','auto','mail','bonk','typing','crickets'):
    f=[p for p in sorted(glob.glob(f'projects/*/sfx/{k}.wav'),key=os.path.getmtime) if 'chalk/' not in p]; shutil.copy(f[-1],O+k+'.wav') if f else print('no',k)
t=T(1.1); S['shutter']=fade(lp(hp(N(1.1),250),3000)*(.55+.45*np.sign(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.5,1.1],[20,52,60]))/SR)))*np.interp(t,[0,.08,.42,.5],[0,.9,1,0])+(gl(t,[0,.5,.56,1.1],[95,95,62,48])*1.5+lp(N(1.1),900)*.9)*dk(t,.10,.46),.01,.3)
t=T(3.2); S['bong']=fade(sum(np.sin(2*np.pi*f*t)*np.exp(-t/q)*g for f,q,g in((196,1.1,1),(392,.8,.55),(523,.6,.35),(784,.4,.25),(1175,.25,.12)))+lp(N(3.2),1200)*dk(t,.01)*.5,.001,.8)
t=T(.12); S['tk']=fade((np.sin(2*np.pi*1500*t)*.6+hp(N(.12),2200)*.4)*dk(t,.012),.001,.03)
t=T(.5); S['thump']=fade(gl(t,[0,.05,.5],[190,88,60])*dk(t,.09)+lp(N(.5),1700)*dk(t,.016)*.9,.001,.1)
t=T(.42); S['pageflip']=fade(lp(hp(N(.42),900),5200)*(np.exp(-((t-.10)/.045)**2)+.55*np.exp(-((t-.25)/.05)**2)),.005,.08)
S['typew']=np.zeros(int(1.0*SR))
for k in range(9):
    a=int((k*.095+r.uniform(0,.02))*SR); n=int(.07*SR); q=np.arange(n)/SR; S['typew'][a:a+n]+=(lp(hp(N(.07),700),4500)[:n]*np.exp(-q/.007)+np.sin(2*np.pi*r.uniform(170,230)*q)*np.exp(-q/.014)*.8)*r.uniform(.6,1)
t=T(.55); S['mark']=fade(lp(hp(N(.55),420),2100)*np.sin(np.pi*np.clip(t/.5,0,1))**.6*(.75+.25*np.sin(2*np.pi*13*t)),.03,.12)
t=T(40.); q=lp(N(40.),300)*.5; S['hall']=fade(q*(1+.35*np.sin(2*np.pi*1.7*t))+lp(hp(N(40.),350),900)*.10*(1+.5*np.sin(2*np.pi*.23*t)),1.5,2.5)
t=T(1.7); S['coinspin']=fade((np.sin(2*np.pi*3150*t)+.5*np.sin(2*np.pi*4720*t))*(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,1.7],[17,9]))/SR)*.5+.5)*np.exp(-t/1.1)*.5+np.sin(2*np.pi*2900*t)*dk(t,.05)*.8,.002,.4)
t=T(1.2); S['trap']=fade(lp(N(1.2),1300)*dk(t,.02)*1.1+gl(t,[0,.1,1.2],[180,520,90])*.4*np.interp(t,[0,.1,1.2],[0,1,0])+gl(t,[0,.05,.3],[240,110,80])*dk(t,.08),.001,.2)
t=T(1.3); S['drip']=np.zeros(len(t))
for a in(.02,.30,.52,.86): u=t-a; m=(u>0)&(u<.11); S['drip'][m]+=np.sin(2*np.pi*(700+2600*u[m])*u[m])*np.exp(-u[m]/.03)
t=T(3.); S['train']=fade(lp(N(3.),420)*.6+sum(lp(N(3.),1500)*dk(t,.03,k)*.6 for k in np.arange(.1,2.7,.34))+sum(np.sin(2*np.pi*f*t)*((t>.3)&(t<1.2))*.12 for f in(330,415)),.5,.9)
t=T(.7); S['snips']=fade(sum(hp(N(.7),2600)*dk(t,.02,k)+np.sin(2*np.pi*2600*t)*dk(t,.02,k)*.3 for k in(.02,.22,.42)),.001,.1)
t=T(46.); x=rn=None
def rainloop(d):
    t=T(d); x=hp(N(d),1400)*.16+lp(hp(N(d),300),1100)*.22*(1+.25*np.sin(2*np.pi*.11*t)); n=len(t); m=int(.03*SR)
    for _ in range(int(d*22)): i=r.integers(0,n-m); f=r.uniform(900,3200); q=np.arange(m)/SR; x[i:i+m]+=np.sin(2*np.pi*f*q)*np.exp(-q/.005)*r.uniform(.05,.3)
    return x
S['rain']=fade(rainloop(30),1.2,3.); S['rains']=fade(rainloop(7),.6,1.6)
nt=lambda *s:[261.63*2**(k/12) for k in s]
def bells(ns,g,d,q=.5): m=np.zeros(int((d+g*len(ns))*SR)); [m.__setitem__(slice(int(i*g*SR),int(i*g*SR)+int(d*SR)),m[int(i*g*SR):int(i*g*SR)+int(d*SR)]+np.sin(2*np.pi*f*T(d))*np.exp(-T(d)/q)+.2*np.sin(4*np.pi*f*T(d))*np.exp(-T(d)/(q*.4))) for i,f in enumerate(ns)]; return fade(m,.004,.4)
S['bloom']=bells(nt(0,4,7,11,14),.13,1.9,.7); S['fall']=bells(nt(12,8,5,0),.16,1.5,.5)
for k,x in S.items(): x=np.asarray(x,np.float32); assert np.isfinite(x).all(),k; x=x/np.abs(x).max()*.7; write_wav(O+k+'.wav',np.stack([x,x],1).astype(np.float32))
print(len(S),'sounds')
