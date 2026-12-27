# sounds for the river film: water on wood, oars, three knocks, a coin, a storm, a hummed lullaby, one long breath
import numpy as np,sys,os; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(34); O='projects/naav/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
fade=lambda x,a=.004,b=.05:x*np.clip(np.arange(len(x))/SR/a,0,1)*np.clip((len(x)/SR-np.arange(len(x))/SR)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR); dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
def room(x,d=2.4,w=.3,damp=3600): n=int(d*SR); ir=lp(r.standard_normal(n),damp)*np.exp(-np.arange(n)/SR/(d/5)); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; F=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*w
def add(x,y,t): i=int(t*SR); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]
def slow(d,f,lo=0,hi=1): k=int(d*f)+3; return np.interp(T(d),np.linspace(0,d,k),r.uniform(lo,hi,k))
def blob(f,d=.16,g=1.): t=T(d); return gl(t,[0,d*.4,d],[f,f*1.6,f*1.1])*np.sin(np.pi*np.minimum(1,t/d))**2*np.exp(-t/(d*.5))*g
d=16.; x=lp(hp(N(d),160),900)*(.25+.75*slow(d,.5))*.8+lp(N(d),200)*.6
for _ in range(120): add(x,blob(r.uniform(260,980),r.uniform(.05,.2),r.uniform(.1,.55)),r.uniform(0,d-.3))
S['water']=fade(x,1.,1.4)
d=14.; S['mistwind']=fade(lp(hp(N(d),240),760)*(.2+.8*slow(d,.35))+np.sin(2*np.pi*np.cumsum(420+60*slow(d,.4,-1,1))/SR)*.05*slow(d,.4),1.2,1.6)
d=15.6; x=np.zeros(int(d*SR))
for k in range(6):
    t0=.2+k*2.55; q=T(.5); add(x,(gl(q,[0,.5],[190,142])*.4+gl(q,[0,.5],[410,330])*.2)*np.sign(np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.5],[30,17]))/SR))*np.sin(np.pi*q/.5)*.5,t0)
    q=T(1.1); add(x,lp(hp(N(1.1),260),1700)*np.sin(np.pi*q/1.1)**1.5*.8,t0+.45); [add(x,blob(r.uniform(420,1200),.09,.4),t0+1.5+r.uniform(0,.8)) for _ in range(6)]
S['oars']=room(fade(x,.05,.4),1.,.12)[:int(d*SR)]
def knock(g): t=T(.7); return room((gl(t,[0,.7],[132,96])*dk(t,.07)+np.sin(2*np.pi*318*t)*dk(t,.035)*.6+np.sin(2*np.pi*522*t)*dk(t,.02)*.3+lp(N(.7),900)*dk(t,.012))*g,1.8,.45,1200)
x=np.zeros(int(4*SR)); [add(x,knock(g),a) for a,g in((.1,.9),(.95,.95),(1.8,1.15))]; S['knock3']=x
t=T(1.6); c=sum(np.sin(2*np.pi*f*t+i)*np.exp(-t/q)*g for i,(f,q,g) in enumerate(((3170,.34,1),(4480,.26,.7),(5920,.2,.5),(7350,.14,.35),(2210,.4,.3)))); x=np.zeros(int(2.2*SR)); [add(x,c*g,a) for a,g in((.02,1),(.34,.5),(.52,.28),(.62,.16))]; S['coin']=room(fade(x,.0005,.3),1.4,.16)
x=np.zeros(int(1.6*SR)); [add(x,c[:int(.5*SR)]*np.exp(-T(.5)/.08)*r.uniform(.3,1),.02+r.uniform(0,.9)) for _ in range(16)]; S['coins']=fade(x,.0005,.2)
t=T(2.6); S['splashbig']=room(fade((lp(hp(N(2.6),180),3800)*(dk(t,.35,.03)+.35*np.exp(-((t-.75)/.35)**2))+gl(t,[0,.4,2.6],[90,44,34])*dk(t,.22)*1.2),.004,.6),1.4,.2)
d=12.; S['storm']=fade(lp(N(d),420)*(.4+.6*slow(d,.7))*1.6+hp(lp(N(d),2600),700)*(.15+.5*slow(d,.9))+np.sin(2*np.pi*np.cumsum(560+140*slow(d,.8,-1,1))/SR)*.07*slow(d,.7),.8,1.4)
# a lullaby with no words: five notes up and down, hummed
N0=[(0,392,.9),(.95,440,.6),(1.6,523.25,1.1),(2.75,493.9,.5),(3.3,440,.9),(4.3,392,.55),(4.9,349.2,.6),(5.55,392,1.7)]; x=np.zeros(int(9*SR))
for a,f,l in N0:
    q=T(l+.3); v=1+.007*np.sin(2*np.pi*5.1*q)*np.clip(q/.35,0,1); p=2*np.pi*np.cumsum(f*v)/SR; h=np.sin(p)+.34*np.sin(2*p)+.12*np.sin(3*p)+.05*np.sin(4*p); add(x,(h*.5+lp(hp(N(l+.3),f*1.4),f*3)*.02)*np.clip(q/.12,0,1)*np.clip((l+.3-q)/.3,0,1),a+.1)
S['lullaby']=lp(room(x,4.,.7,2400),2100)
t=T(5.4); e=np.interp(t,[0,.35,1.5,1.9,2.3,5.2,5.4],[0,.35,1,.35,.95,.12,0]); S['longbreath']=room(fade(hp(lp(N(5.4),3200),380)*e*(.8+.2*np.sin(2*np.pi*7*t)*(t>2.2))+hp(lp(N(5.4),1200),500)*e*.6,.05,.4),1.2,.2)
for k,x in S.items(): x=np.asarray(x,float); write_wav(O+k+'.wav',x/np.abs(x).max()*.7)
print(len(S),'river sounds')
