# extra sounds for the railway film: wheels, whistle, brakes, ballast, grass, tiger, lamp, match, rain
import numpy as np,sys,os; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(58); O='projects/signal/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
fade=lambda x,a=.004,b=.05:x*np.clip(np.arange(len(x))/SR/a,0,1)*np.clip((len(x)/SR-np.arange(len(x))/SR)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR); dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
def room(x,d=2.4,w=.3,damp=3600): n=int(d*SR); ir=lp(r.standard_normal(n),damp)*np.exp(-np.arange(n)/SR/(d/5)); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; F=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*w
def add(x,y,t): i=int(t*SR); n=min(len(y),len(x)-i); x[i:i+n]+=y[:n]
def joint(g): t=T(.3); return (gl(t,[0,.3],[104,58])*dk(t,.035)+lp(hp(N(.3),300),2300)*dk(t,.018)*.7+np.sin(2*np.pi*640*t)*dk(t,.012)*.25)*g
# wheels: four wheels over each rail joint, 1.5 s a joint, over the rumble of a wooden van
d=12.; x=lp(N(d),190)*2.2*(1+.25*np.sin(2*np.pi*.67*T(d)))+lp(hp(N(d),700),1900)*.05
for k in range(8):
    for o,g in((.05,1),(.24,.85),(.72,.7),(.91,.6)): add(x,joint(g*r.uniform(.85,1.1)*1.5),k*1.5+o)
S['wheels']=fade(x,.6,.8)
d=12.; x=lp(N(d),260)*2.+np.sin(2*np.pi*np.cumsum(np.full(int(d*SR),98.))/SR)*.12+np.sin(2*np.pi*196*T(d))*.06
for k in range(16):
    for o,g in((.02,1),(.13,.8),(.4,.6),(.51,.5)): add(x,joint(g*r.uniform(.8,1.1)*1.2),k*.75+o)
S['local']=fade(x,.6,.8)
# steam whistle, far and near
t=T(3.4); f=np.interp(t,[0,.25,2.8,3.4],[.9,1,1,.86]); x=sum(np.sin(2*np.pi*np.cumsum(q*f*(1+.004*np.sin(2*np.pi*5.2*t)))/SR+i)*g for i,(q,g) in enumerate(((311,1),(370,.85),(466,.7),(622,.35),(740,.25))))+hp(lp(N(3.4),5200),1300)*.35; x=x*np.interp(t,[0,.18,2.9,3.4],[0,1,.9,0]); S['whistle']=room(x,3.6,.5); S['whistlefar']=lp(room(x,5.,1.1,1800),1500)
def chuff(d,g): t=T(d); return hp(lp(N(d),2400),160)*np.interp(t,[0,.03,d],[0,1,0])**1.4*g+gl(t,[0,d],[70,40])*dk(t,.09)*g
x=np.zeros(int(9*SR)); a=0.; gap=.95
while a<8.3: add(x,chuff(min(.5,gap*.8),1.),a); a+=gap; gap=max(.26,gap*.9)
S['depart']=room(x,1.6,.2)
t=T(5.2); x=(sum(np.sin(2*np.pi*np.cumsum(q*np.interp(t,[0,1,4.6,5.2],[1.05,1.,.86,.6])*(1+.006*np.sin(2*np.pi*(17+i)*t)))/SR)*g for i,(q,g) in enumerate(((2310,.6),(3120,.5),(1740,.4),(4100,.25))))+hp(N(5.2),2600)*.3)*np.interp(t,[0,.3,3.6,4.8,5.2],[0,1,.8,.3,0])*(.75+.25*np.sin(2*np.pi*9*t)); x+=lp(N(5.2),240)*np.interp(t,[0,4.6,5.2],[1.6,.6,0]); add(x,joint(3.),4.75); S['brake']=room(x,2.,.25)
def stone(g): t=T(.26); y=np.zeros(len(t)); [add(y,hp(lp(N(.05),r.uniform(2600,5200)),r.uniform(500,1200))*dk(T(.05),.01)*r.uniform(.4,1),r.uniform(0,.12)) for _ in range(9)]; return (y+gl(t,[0,.26],[130,70])*dk(t,.03)*.6)*g
for k in range(3): S['stone%d'%k]=room(fade(stone(1.),.001,.05),.6,.12)
x=np.zeros(int(4*SR)); a=.05
while a<3.8: add(x,stone(r.uniform(.8,1.1)),a); a+=.29
S['stonerun']=x
t=T(4.5); S['grass']=fade(hp(lp(N(4.5),6500),1500)*(.25+.75*np.clip(np.sin(2*np.pi*1.7*t)+.3*np.sin(2*np.pi*4.3*t),0,1))**1.3,.3,.6)
t=T(3.2); g0=np.interp(t,[0,.5,2.2,3.2],[0,1,.7,0]); x=np.sin(2*np.pi*np.cumsum(46+7*np.sin(2*np.pi*.6*t)+4*lp(N(3.2),30)*8)/SR)*(.55+.45*np.sign(np.sin(2*np.pi*np.cumsum(24+5*np.sin(2*np.pi*.5*t))/SR)))+lp(N(3.2),380)*.9*(.5+.5*np.sin(2*np.pi*27*t)); S['growl']=room(np.tanh(x*g0*1.8),1.8,.3,1600)
x=np.zeros(int(5*SR)); 
for k in range(4): q=T(.55); add(x,(gl(q,[0,.25,.55],[1250,1480,1180])*.6+gl(q,[0,.25,.55],[2100,2380,1950])*.3)*np.sin(np.pi*q/.55)**2*(.9-.15*k)*(1+.5*np.sin(2*np.pi*38*q)),.1+k*1.2)
S['lampsqueak']=room(x,1.4,.25)
t=T(1.7); S['match']=fade(hp(N(1.7),2100)*(np.interp(t,[0,.12,.16,.3,1.7],[0,.5,1,.35,0]))*(.7+.3*np.sign(np.sin(2*np.pi*46*t)))+lp(N(1.7),700)*np.interp(t,[0,.16,.3,1.7],[0,0,.6,0]),.01,.3)
d=14.; x=hp(lp(N(d),7000),900)*.35; [add(x,hp(lp(N(.03),5200),1500)*dk(T(.03),.006)*r.uniform(.3,1.6),r.uniform(0,d-.1)) for _ in range(900)]; S['rain']=fade(x,1.,1.4)
x=np.zeros(int(1.6*SR)); [add(x,(gl(T(.2),[0,.2],[210,120])*dk(T(.2),.03)+lp(N(.2),1300)*dk(T(.2),.012))*g,a) for a,g in((.05,1),(.33,.9),(.6,1.1))]; S['knockdoor']=room(x,1.2,.3)
d=6.; t=T(d); b=np.sin(2*np.pi*t/6-.5*np.pi)*.5+.5; S['forestbreath']=fade(lp(hp(N(d),180),900)*b**1.6*1.4+lp(N(d),160)*b*.8,.6,.8)
t=T(2.8); S['chill']=fade(sum(np.sin(2*np.pi*q*t+i)*np.exp(-t/(.5+.15*i)) for i,q in enumerate((1318,1975,2637,3520,4186))),.002,.6); S['chill']=room(S['chill'],3.,.6)
for k,x in S.items(): x=np.asarray(x,float); write_wav(O+k+'.wav',x/np.abs(x).max()*.7)
print(len(S),'railway sounds')
