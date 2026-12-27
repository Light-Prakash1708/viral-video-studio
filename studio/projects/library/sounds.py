# sounds for the library: a pen, slow pages, a rattled door, forty people reading under their breath, books closing, a stamp, snow wind, attar
import numpy as np,sys,os; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(41); O='projects/library/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
fade=lambda x,a=.004,b=.05:x*np.clip(np.arange(len(x))/SR/a,0,1)*np.clip((len(x)/SR-np.arange(len(x))/SR)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR); dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
def room(x,d=2.4,w=.3,damp=3600): n=int(d*SR); ir=lp(r.standard_normal(n),damp)*np.exp(-np.arange(n)/SR/(d/5)); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; F=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*w
def add(x,y,t): i=int(t*SR); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]
def slow(d,f,lo=0,hi=1): k=int(d*f)+3; return np.interp(T(d),np.linspace(0,d,k),r.uniform(lo,hi,k))
d=2.6; x=np.zeros(int(d*SR)); a=.05
while a<2.3: l=r.uniform(.05,.17); q=T(l); add(x,hp(lp(N(l),r.uniform(4200,7800)),1700)*np.sin(np.pi*q/l)**.6*r.uniform(.4,1),a); a+=l+r.uniform(.02,.09)
S['pen']=room(fade(x),.5,.1)
t=T(1.7); S['pageslow']=room(fade((hp(lp(N(1.7),6200),700)*(np.exp(-((t-.45)/.28)**2)*.6+np.exp(-((t-1.05)/.14)**2))+lp(N(1.7),600)*dk(t,.05,1.12)*.7),.02,.2),1.,.16)
x=np.zeros(int(2.2*SR)); [add(x,(gl(T(.22),[0,.22],[150,84])*dk(T(.22),.04)+hp(lp(N(.22),3200),500)*dk(T(.22),.018)*.8+np.sin(2*np.pi*1240*T(.22))*dk(T(.22),.03)*.2)*r.uniform(.6,1),a) for a in np.cumsum(r.uniform(.07,.2,14))]; S['doorrattle']=room(x,1.2,.25)
def murmur(d,n):
    x=np.zeros(int((d+.8)*SR))
    for _ in range(n):
        f0=r.uniform(92,170); a=r.uniform(0,d-1.4)
        for k in range(r.integers(4,9)): l=r.uniform(.09,.24); q=T(l); p=2*np.pi*np.cumsum(f0*(1+.05*np.sin(2*np.pi*3*q+r.uniform(0,6))))/SR; v=sum(np.sin(h*p)/h for h in range(1,9)); fm=r.uniform(380,900); add(x,(lp(hp(v,fm*.6),fm*1.7)+.25*hp(lp(N(l),3400),1600))*np.sin(np.pi*q/l)**.8*r.uniform(.3,1),a); a+=l+r.uniform(.02,.12)
    return x
d=13.; S['murmur40']=room(fade(murmur(d,150)[:int(d*SR)],1.2,1.6),2.4,.5,2200)[:int(d*SR)]
x=np.zeros(int(5.2*SR))
for k in range(40): t=T(.34); add(x,(lp(N(.34),950)*dk(t,.03)*1.3+gl(t,[0,.34],[140,70])*dk(t,.045))*r.uniform(.5,1),.05+4.1*(k/40)**1.25+r.uniform(0,.06))
S['bookclose40']=room(x,1.8,.35)
t=T(1.2); S['stamp']=room(fade((gl(t,[0,1.2],[120,46])*dk(t,.09)*1.4+lp(N(1.2),1700)*dk(t,.02)*1.1+np.sin(2*np.pi*310*t)*dk(t,.05)*.4),.001,.2),1.4,.25)
t=T(1.5); S['cardfall']=fade(hp(lp(N(1.5),5200),900)*(.25*(.5+.5*np.sin(2*np.pi*5*t))*np.interp(t,[0,.9,1.0],[.4,1,0])+dk(t,.02,1.02)*1.2),.05,.2)
d=14.; S['snowwind']=fade(lp(hp(N(d),190),820)*(.15+.85*slow(d,.4))+np.sin(2*np.pi*np.cumsum(610+90*slow(d,.4,-1,1))/SR)*.06*slow(d,.4),1.2,1.6)
t=T(6.); S['attar']=room(fade(sum(np.sin(2*np.pi*f*t*(1+.0015*np.sin(2*np.pi*.3*t+i))+i)*np.interp(t,[0,1.6+.3*i,6],[0,1,0])*.3 for i,f in enumerate((233.1,277.2,349.2,415.3,554.4,698.5)))+hp(N(6.),5200)*np.interp(t,[0,2.4,6],[0,.05,0]),.4,1.2),3.4,.6)
t=T(3.); w=sum(np.sin(2*np.pi*f*t+i)*np.exp(-t/q)*g for i,(f,q,g) in enumerate(((392,1.5,1),(784,1.1,.6),(1178,.7,.5),(1570,.5,.3),(2350,.3,.2)))); x=np.zeros(int(9*SR)); [add(x,w*g,a) for a,g in((.02,1),(2.0,.85),(4.0,.75),(5.9,.6))]; S['templebell']=room(x,4.,.5)
t=T(.8); S['lock']=room(fade((np.sin(2*np.pi*2300*t)*dk(t,.02,.05)+np.sin(2*np.pi*3600*t)*dk(t,.012,.05)*.6+lp(N(.8),2600)*dk(t,.012,.05)+(np.sin(2*np.pi*1700*t)*dk(t,.03,.3)+lp(N(.8),1400)*dk(t,.02,.3))*1.1),.001,.1),.8,.18)
for k,x in S.items(): x=np.asarray(x,float); write_wav(O+k+'.wav',x/np.abs(x).max()*.7)
print(len(S),'library sounds')
