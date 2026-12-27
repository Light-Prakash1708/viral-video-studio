# original sound effects for the heist documentary
import numpy as np,sys,shutil; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(7); O='projects/heist/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
def fade(x,a=.004,b=.05): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR)
dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
import glob,os
for k in ('marker_s','marker_m','marker_l','circle','swipe','kaching','clink','stampbig','paper2','press','idea','sadbone','uhoh','curious','sleepy','heart','crickets','drips','pencil','cork','gulp','snip','happy'):
    f=sorted(glob.glob(f'projects/*/sfx/{k}.wav'),key=lambda p:('heist' in p,-os.path.getmtime(p))); f=[p for p in f if 'heist' not in p]
    shutil.copy(f[0],O+k+'.wav') if f else print('no',k)
ping=lambda t,F,q=.12:sum(np.sin(2*np.pi*f*t)*np.exp(-t/(q*g+.01))*g for f,g in F)
t=T(.55); S['tear']=fade(lp(hp(N(.55),700),3600)*(np.exp(-((t-.20)/.10)**2)+.5*np.exp(-((t-.36)/.06)**2))*(.7+.3*np.sin(2*np.pi*61*t)),.02,.15)
t=T(.7); S['lock']=fade(gl(t,[0,.05,.7],[210,90,70])*dk(t,.06)*1.1+ping(t,((523,1),(1187,.6),(2210,.4)),.09)*.6+lp(N(.7),2600)*(dk(t,.012)+.8*dk(t,.014,.12)),.001,.2)
t=T(.8); S['keys']=fade(sum(ping(T(.8),((f,1),(f*1.51,.6)),.08)*0+np.sin(2*np.pi*f*t)*dk(t,.05,k)*g for f,k,g in((3100,0,1),(4200,.06,.7),(2700,.13,.8),(3700,.21,.6),(3300,.31,.4),(4500,.38,.3))),.001,.2)
t=T(2.4); S['vault']=fade(sum(np.sin(2*np.pi*f*t)*np.exp(-t/q)*g for f,q,g in((62,.9,1),(93,.7,.7),(141,.5,.5)))+lp(N(2.4),420)*np.interp(t,[0,.3,1.9,2.4],[0,.9,.5,0])*(1+.4*np.sin(2*np.pi*9*t))+gl(t,[0,1.,2.4],[180,260,150])*.12*np.sin(np.pi*np.clip(t/2,0,1)),.02,.4)
def typ(n,d): x=np.zeros(int(d*SR)); [x.__setitem__(slice(i:=int((k/n*(d-.12)+r.uniform(0,.02))*SR),i+int(.05*SR)),x[i:i+int(.05*SR)]+fade((lp(hp(N(.05),900),4200)*dk(T(.05),.008)+np.sin(2*np.pi*r.uniform(190,260)*T(.05))*dk(T(.05),.012)*.6)*r.uniform(.6,1),.001,.01)) for k in range(n)]; return x
S['typing']=typ(13,1.5); S['key1']=typ(1,.14)
nt=lambda *s:[293.66*2**(k/12) for k in s]
def bells(ns,g,d,q=.35): m=np.zeros(int((d+g*len(ns))*SR)); [m.__setitem__(slice(int(i*g*SR),int(i*g*SR)+int(d*SR)),m[int(i*g*SR):int(i*g*SR)+int(d*SR)]+np.sin(2*np.pi*f*T(d))*np.exp(-T(d)/q)+.25*np.sin(4*np.pi*f*T(d))*np.exp(-T(d)/(q*.5))) for i,f in enumerate(ns)]; return fade(m,.002,.2)
S['ok']=bells(nt(12,19),.08,.5,.16); S['mail']=bells(nt(19,24,31),.07,.9,.28); S['reveal']=bells(nt(0,7,12,15),.10,1.8,.6); S['low']=bells([f/4 for f in nt(0,-1)],.42,1.4,.5)
t=T(.42); S['nope']=fade((np.sign(np.sin(2*np.pi*147*t))*.35+np.sin(2*np.pi*147*t))*(((t<.15)|((t>.20)&(t<.40)))*1.),.004,.03); S['nope']=lp(S['nope'].astype(np.float32),900)
t=T(1.6); x=np.zeros(len(t)); [x.__setitem__(slice(None),x+hp(N(1.6),2600)*dk(t,.02,k)*g+np.sin(2*np.pi*f*t)*dk(t,.05,k)*g*.5) for k,g,f in((0,.5,2400),(.09,.9,3100),(.17,.5,3900),(.30,.7,2800),(.52,.35,4300),(.8,.25,3600))]; S['ice']=fade(x+sum(np.sin(2*np.pi*f*t)*np.exp(-t/.5)*.12 for f in nt(24,31,36)),.001,.4)
t=T(2.4); x=np.zeros(len(t)); [x.__setitem__(slice(None),x+(np.sin(2*np.pi*f*t)+lp(N(2.4),1700)*.5)*dk(t,.035,k)) for k,f in [(i*.30+j,420 if j else 520) for i in range(8) for j in(0,.11)]]; S['hooves']=fade(x,.01,.3)
t=T(3.); f=np.interp(t,[0,.5,1.8,3.],[26,38,34,30]); ph=2*np.pi*np.cumsum(f)/SR; S['auto']=fade(lp((np.sign(np.sin(ph))*.5+sum(np.sin(k*ph)/k for k in range(1,9))).astype(np.float32)*(1+.3*N(3.)*.3),900)*np.interp(t,[0,.7,2.,3.],[.2,1,.8,.3]),.1,.8)
t=T(.6); S['horn2']=fade(sum(np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*f*t)) for f in(392,494))*(((t<.14)|((t>.2)&(t<.5)))*1.),.006,.05)
t=T(1.5); S['wings']=fade(lp(N(1.5),900)*sum(np.exp(-((t-k)/.10)**2) for k in(.2,.62,1.04,1.4)),.02,.2)
t=T(1.1); f=np.interp(t,[0,.12,.5,1.1],[1500,2350,2100,1250]); ph=2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*31*t)))/SR; S['falcon']=fade(np.sin(ph)*.7+.3*np.sin(2*ph)+hp(N(1.1),2000)*.12,.03,.5)
t=T(1.1); S['swell']=fade(lp(N(1.1),1500)*(t/1.1)**2*.6+gl(t,[0,1.1],[110,220])*(t/1.1)**2*.5,.05,.06)
t=T(2.2); S['boom']=fade(gl(t,[0,.08,2.2],[105,46,33])*np.exp(-t/.55)*1.3+lp(N(2.2),500)*np.exp(-t/.14)*.7,.001,.6)
t=T(1.6); S['unravel']=fade(lp(hp(N(1.6),900),3600)*(.5+.5*np.sign(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,1.6],[16,46]))/SR)))*np.interp(t,[0,.2,1.3,1.6],[0,.8,1,0]),.02,.2)
t=T(1.); S['rewind']=fade(gl(t,[0,1.],[500,1900])*.25*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))+lp(hp(N(1.),800),3800)*(.5+.5*np.sin(2*np.pi*24*t))*.6,.03,.1)
t=T(1.6); S['dhol']=fade(sum(gl(t,[0,1.6],[f,f*.8])*dk(t,.10,k)*g+lp(N(1.6),2400)*dk(t,.012,k)*g*.6 for k,f,g in((0,95,1),(.22,260,.6),(.34,260,.5),(.46,95,.9),(.69,260,.7),(.80,260,.5),(.92,95,1))),.001,.3)
t=T(1.3); S['ring']=fade((np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*(((t<.4)|((t>.55)&(t<.95)))*1.)*(1+.6*np.sin(2*np.pi*22*t)),.01,.2)
t=T(60.); q=lp(N(60.),380)*.5+np.sin(2*np.pi*50*t)*.05+np.sin(2*np.pi*100.3*t)*.035; S['hum']=fade(q*(.85+.15*np.sin(2*np.pi*.07*t)),1.,1.5)
t=T(.8); S['bonk']=fade(gl(t,[0,.04,.8],[260,150,120])*np.exp(-t/.09)+ping(t,((233,1),(389,.7),(611,.5)),.4)*.5,.001,.2)
for k,x in S.items(): x=np.asarray(x,np.float32); assert np.isfinite(x).all(),k; x=x/np.abs(x).max()*.7; write_wav(O+k+'.wav',np.stack([x,x],1).astype(np.float32))
print(len(S),'sounds')
