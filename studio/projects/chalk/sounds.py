# original sound effects for the chalk house film: soft, dry, close
import numpy as np,sys,shutil,glob,os; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(11); O='projects/chalk/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
def fade(x,a=.004,b=.05): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR)
dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
for k in ('kaching','clink','paper2','idea','sadbone','uhoh','curious','heart','keys','lock','low','reveal','ok','nope','boom','swell','auto','mail','bonk','typing','crickets'):
    f=[p for p in sorted(glob.glob(f'projects/*/sfx/{k}.wav'),key=os.path.getmtime) if 'chalk/' not in p]; shutil.copy(f[-1],O+k+'.wav') if f else print('no',k)
def strokes(L,d):   # chalk on concrete: gritty band noise, one swell per stroke, with a tiny tap when it lands
    t=T(d); g=lp(hp(N(d),1300),5200)*(.6+.4*np.abs(lp(N(d),60))/.05).clip(0,1.6); e=np.zeros(len(t)); tap=np.zeros(len(t))
    for a,l,v in L: u=np.clip((t-a)/l,0,1); e+=v*np.sin(np.pi*u)**.7*((t>=a)&(t<a+l)); tap+=v*.5*np.sin(2*np.pi*310*t)*dk(t,.012,a)
    return fade(g*e+tap,.003,.06)
S['chalk1']=strokes([(0,.26,1)],.34); S['chalk2']=strokes([(0,.22,1),(.27,.3,.8)],.66); S['chalk3']=strokes([(0,.2,.9),(.25,.18,.7),(.48,.34,1),(.88,.24,.7)],1.2); S['chalkl']=strokes([(i*.31+r.uniform(0,.04),.2+r.uniform(0,.1),r.uniform(.6,1)) for i in range(9)],3.0)
t=T(1.3); S['wipe']=fade(lp(hp(N(1.3),260),1700)*(np.exp(-((t-.28)/.17)**2)+.9*np.exp(-((t-.82)/.2)**2))+gl(t,[0,.3,.6,.9,1.3],[620,820,560,760,520])*.035*(np.exp(-((t-.3)/.12)**2)+np.exp(-((t-.85)/.12)**2)),.02,.2)
t=T(.75); S['mat']=fade(lp(hp(N(.75),500),2600)*(np.exp(-((t-.14)/.07)**2)+.9*np.exp(-((t-.47)/.07)**2)),.01,.1)
t=T(.8); S['umb']=fade(lp(N(.8),1500)*np.exp(-((t-.16)/.07)**2)*.9+gl(t,[0,.2,.8],[150,85,70])*dk(t,.07,.17)*1.2+hp(N(.8),3000)*dk(t,.012,.19)*.35,.01,.2)
def rainloop(d):
    t=T(d); x=hp(N(d),1400)*.16+lp(hp(N(d),300),1100)*.22*(1+.25*np.sin(2*np.pi*.11*t)); n=len(t); m=int(.03*SR)
    for _ in range(int(d*26)): i=r.integers(0,n-m); f=r.uniform(900,3200); q=np.arange(m)/SR; x[i:i+m]+=np.sin(2*np.pi*f*q)*np.exp(-q/.005)*r.uniform(.05,.3)
    return x
S['rain']=fade(rainloop(46),2.2,3.); S['rains']=fade(rainloop(12),1.,2.)
t=T(3.6); S['thund']=fade(lp(N(3.6),170)*(np.exp(-((t-.5)/.35)**2)+.7*np.exp(-((t-1.3)/.6)**2)+.4*np.exp(-((t-2.3)/.7)**2)),.1,1.)
t=T(40.); c=np.zeros(len(t))
for f,p,o in ((4100,1.7,0),(4550,2.3,.8),(3800,2.9,1.4)): c+=np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*27*t)>0)*(((t+o)%p)<.32)*.05
S['night']=fade(c+lp(N(40.),240)*.34+hp(lp(N(40.),900),300)*.02,2.,3.)
t=T(14.); b=np.zeros(len(t))
for a in np.r_[.4:13:.9]:
    a+=r.uniform(-.3,.3); f=r.uniform(2300,3700)
    for k in range(int(r.integers(2,5))): u=t-a-k*.11; m=(u>0)&(u<.09); b[m]+=np.sin(2*np.pi*(f+900*np.sin(u[m]*35))*u[m])*np.sin(np.pi*u[m]/.09)*r.uniform(.2,.5)
S['birds']=fade(b+lp(N(14.),300)*.12,1.2,2.5)
t=T(4.); q=lp(N(4.),500)*.5+hp(N(4.),1800)*(r.random(len(t))>.9995)*6; S['fire']=fade(lp(q.astype(np.float32),5200)*(.7+.3*np.sin(2*np.pi*3*t)),.3,1.)
t=T(1.6); S['tunnel']=fade(gl(t,[0,1.6],[190,58])*.6*np.sin(np.pi*t/1.6)+lp(N(1.6),420)*np.sin(np.pi*t/1.6)*.8,.05,.3)
t=T(1.5); S['slide']=fade(gl(t,[0,1.5],[260,520])*.3*np.sin(np.pi*t/1.5)+lp(hp(N(1.5),200),900)*np.sin(np.pi*t/1.5),.05,.3)
nt=lambda *s:[261.63*2**(k/12) for k in s]
def bells(ns,g,d,q=.5): m=np.zeros(int((d+g*len(ns))*SR)); [m.__setitem__(slice(int(i*g*SR),int(i*g*SR)+int(d*SR)),m[int(i*g*SR):int(i*g*SR)+int(d*SR)]+np.sin(2*np.pi*f*T(d))*np.exp(-T(d)/q)+.2*np.sin(4*np.pi*f*T(d))*np.exp(-T(d)/(q*.4))) for i,f in enumerate(ns)]; return fade(m,.004,.4)
S['bloom']=bells(nt(0,4,7,11,14),.13,1.9,.7); S['fall']=bells(nt(12,8,5,0),.16,1.5,.5)
t=T(1.8); S['crowdrun']=fade(sum(lp(N(1.8),700)*dk(t,.03,k) for k in np.arange(.05,1.7,.17)),.01,.2)
for k,x in S.items(): x=np.asarray(x,np.float32); assert np.isfinite(x).all(),k; x=x/np.abs(x).max()*.7; write_wav(O+k+'.wav',np.stack([x,x],1).astype(np.float32))
print(len(S),'sounds')
