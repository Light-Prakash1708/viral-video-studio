# original sound effects for the Indian philosophy film: river, bells, anklets, tanpura, cloth, water, fire
import numpy as np,sys,shutil,glob,os; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(108); O='projects/darshan/sfx/'; os.makedirs(O,exist_ok=True); T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
def fade(x,a=.004,b=.05): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR)
dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
def slow(d,f,lo=0,hi=1): # smooth random curve
    k=int(d*f)+3; p=r.uniform(lo,hi,k); return np.interp(T(d),np.linspace(0,d,k),p)
def room(x,d=1.6,w=.22,pre=.012,damp=4200): # small stone hall
    n=int(d*SR); ir=lp(r.standard_normal(n),damp)*np.exp(-np.arange(n)/SR/(d/5)); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; F=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:m]; o=np.zeros(m+int(pre*SR)); o[:len(x)]+=x; o[int(pre*SR):int(pre*SR)+m]+=y*w*3; return o
for k in ('birds','crickets','heartbeat','heart','reveal','bloom','low','curious','ok','swell','pageflip','thump','boom','clink','fire','night','thund','nope','crowdrun','shimmer','bowl','tk','pat','idea','rains'):
    f=[p for q in('punch','chalk','sarkari') for p in glob.glob(f'projects/{q}/sfx/{k}.wav')]; shutil.copy(f[0],O+k+'.wav') if f else print('no',k)
# --- water
def drops(d,n,lo=500,hi=1500,g=.25):
    x=np.zeros(int(d*SR))
    for _ in range(n):
        a=int(r.uniform(0,d-.16)*SR); q=T(.14); f=r.uniform(lo,hi); y=gl(q,[0,.14],[f,f*r.uniform(1.2,1.9)])*np.exp(-q/r.uniform(.012,.04))*r.uniform(.2,1)*g; x[a:a+len(y)]+=y
    return x
d=14.; S['river']=fade(lp(hp(N(d),160),900)*slow(d,1.1,.35,1)*.55+lp(hp(N(d),900),3200)*slow(d,2.3,.05,.5)*.16+drops(d,90,420,1100,.10),1.5,2.)
d=12.; S['sea']=fade(lp(N(d),700)*np.interp(T(d),[0,2,3.4,6,8,9.4,12],[.2,.9,.5,.2,1,.5,.15])*.8+hp(lp(N(d),5200),1500)*np.interp(T(d),[0,2.4,4.6,6,8.4,10.6,12],[0,.6,.1,0,.65,.12,0])*.3,1.2,2.)
t=T(1.3); S['splash']=fade(hp(lp(N(1.3),5200),400)*(dk(t,.05)+.35*dk(t,.22,.05))+drops(1.3,16,380,1100,.4)+gl(t,[0,.08,1.3],[210,420,420])*dk(t,.05)*.8,.001,.3)
t=T(2.2); S['drop']=room(fade(gl(t,[0,.05,2.2],[640,1180,1180])*dk(t,.055)+gl(t,[0,.06,2.2],[820,1420,1420])*dk(t,.05,.16)*.35,.001,.2),2.,.4)
# --- air, cloth, dust
d=14.; w=lp(hp(N(d),120),700); S['wind']=fade(w*slow(d,.8,.25,1)+lp(hp(N(d),700),1500)*slow(d,1.3,0,.4)*.3,1.5,2.)
def cloth(d,p=(.2,),q=.13): t=T(d); return fade(sum(lp(hp(N(d),500),3600)*np.exp(-((t-k*d)/(q*d))**2) for k in p),.01,.06)
S['cloth']=cloth(.75,(.3,.62),.12); S['shawl']=cloth(1.7,(.2,.42,.7),.09); S['curtain']=fade(cloth(2.6,(.25,.5,.72),.12)+sum(hp(N(2.6),2600)*np.exp(-((T(2.6)-k)/.012)**2)*.5 for k in np.arange(.2,2.2,.13)),.02,.4)
t=T(2.4); S['broom']=fade(sum(lp(hp(N(2.4),1100),5000)*np.exp(-((t-k)/.11)**2) for k in(.3,1.1,1.95)),.02,.2)
S['dust']=fade(sum(np.sin(2*np.pi*f*T(3.4)+i)*np.exp(-((T(3.4)-c)/.35)**2)*g for i,(f,c,g) in enumerate(zip(r.uniform(1700,4200,26),r.uniform(.2,3.0,26),r.uniform(.05,.3,26)))),.05,.6)
t=T(1.4); y=np.zeros(len(t)); 
for _ in range(110): a=int(min(1.25,abs(r.normal(.35,.28)))*SR); q=T(.02); y[a:a+len(q)]+=np.sin(2*np.pi*r.uniform(4200,9000)*q)*np.exp(-q/.003)*r.uniform(.1,.7)
S['salt']=fade(y,.001,.1)
def brth(d,up): t=T(d); n=N(d); f=np.interp(t,[0,d],[700,1500] if up else [1300,600]); b=lp(hp(n,350),2600); return fade(b*np.sin(np.pi*np.clip(t/d,0,1))**1.3*(.6+.4*np.sin(2*np.pi*t*0)),.1,.2)
S['breath']=np.concatenate([brth(1.5,1),np.zeros(int(.25*SR)),brth(2.0,0)*.9])
# --- metal: temple bells, small bell, anklets, singing bowl swell, conch
def bell(f,d,P,q0,br=1.): t=T(d); return fade(sum(np.sin(2*np.pi*f*p*t+i)*np.exp(-t/(q0*k))*g for i,(p,g,k) in enumerate(P))+hp(N(d),3000)*dk(t,.004)*.3*br,.001,.5)
BP=[(.5,.5,1.4),(1,1,1),(1.19,.55,.8),(1.5,.3,.7),(2,.7,.6),(2.51,.3,.4),(3.01,.35,.32),(4.1,.22,.22),(5.4,.14,.15)]
S['bell']=room(bell(440,5.5,BP,1.9),2.4,.35); S['bell2']=room(bell(587.3,4.5,BP,1.5),2.4,.35); S['ghanti']=room(bell(1568,1.6,[(1,1,1),(2.76,.5,.5),(5.4,.25,.25)],.5),1.6,.25)
def gh(d,hits,n=26):
    x=np.zeros(int(d*SR))
    for h in hits:
        for _ in range(n): a=int((h+abs(r.normal(0,.035)))*SR); q=T(.12); f=r.uniform(3600,7800); y=(np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.51*q))*np.exp(-q/r.uniform(.01,.035))*r.uniform(.1,.6); x[a:a+len(y)]+=y[:max(0,len(x)-a)]
    return fade(x,.001,.05)
S['ghungroo']=gh(3.,(.05,.41,.77,.95,1.13,1.49,1.85,2.21,2.39,2.57)); S['anklet']=gh(.5,(.03,),20); S['anklets']=gh(2.6,(.05,.55,1.05,1.55,2.05),18)
t=T(5.); f=np.interp(t,[0,.5,1.,4.2,5],[270,284,293.7,293.7,284])*(1+.004*np.sin(2*np.pi*5*t)); p=2*np.pi*np.cumsum(f)/SR; S['conch']=room(fade(sum(np.sin(k*p)*g for k,g in((1,1),(2,.62),(3,.42),(4,.24),(5,.14),(6,.08)))*np.interp(t,[0,.8,2.4,4,5],[0,.8,1,.8,0])+lp(hp(N(5.),500),2200)*.05,.05,.8),2.8,.5)
# --- tanpura: four strings, each a cascade of harmonics (jivari). C sharp
def pluck(f,d=5.2):
    t=T(d); x=np.zeros(len(t))
    for n in range(1,26):
        if f*n>9000: break
        pk=.03+.045*n; x+=np.sin(2*np.pi*f*n*(1+.00012*n*n)*t+n*.7)*np.exp(-t/(2.4/(1+.05*n)))*(np.clip(t/pk,0,1)**1.2)*np.exp(-np.maximum(0,t-pk*2.2)/(1.6))*(1/n**.75)
    return x
def tanpura(sa,d,cyc=4.4):
    x=np.zeros(int((d+6)*SR)); L=[(sa*.75,0,.75),(sa,1.0,1),(sa,1.95,1),(sa/2,2.9,1.05)]; k=0
    while k*cyc<d:
        for f,o,g in L: a=int((k*cyc+o+r.uniform(-.03,.03))*SR); y=pluck(f*(1+r.uniform(-.0006,.0006)))*g; x[a:a+len(y)]+=y[:len(x)-a]
        k+=1
    return fade(lp(x[:int(d*SR)],5200),1.2,2.2)
S['tanpura']=tanpura(146.83,14.); S['tanpuraL']=tanpura(146.83,24.)
# --- skins and wood
def tab(kind): t=T(.7); return fade({'ge':gl(t,[0,.05,.35,.7],[92,78,104,98])*dk(t,.2)+lp(N(.7),700)*dk(t,.01)*.4,'na':(np.sin(2*np.pi*415*t)+.5*np.sin(2*np.pi*830*t)+.3*np.sin(2*np.pi*1245*t))*dk(t,.09)+hp(N(.7),2000)*dk(t,.006)*.5,'tin':(np.sin(2*np.pi*415*t)+.25*np.sin(2*np.pi*830*t))*dk(t,.2)}[kind],.001,.1)
bt=.24; x=np.zeros(int((16*bt+.7)*SR)); 
for i,h in enumerate('ge na . tin na ge na . tin . ge na na . tin na'.split()):
    if h!='.': a=int(i*bt*SR); y=tab(h)*(1 if i%4==0 else .7); x[a:a+len(y)]+=y[:len(x)-a]
S['tabla']=x; S['dha']=fade(np.concatenate([tab('ge')+tab('na'),np.zeros(100)]),.001,.1)
t=T(1.5); ph=np.cumsum(np.interp(t,[0,.3,.7,1.1,1.5],[16,34,24,42,20]))/SR; S['creak']=fade(lp(hp(sum(np.exp(-((ph%1))*k)*np.sin(2*np.pi*f*t) for k,f in((9,620),(12,940),(15,1430))),300),3600)*np.interp(t,[0,.2,1.2,1.5],[0,1,.7,0]),.02,.2)
t=T(.9); S['knock']=fade(sum((gl(t,[0,.9],[210,150])*dk(t,.035,k)+lp(N(.9),1400)*dk(t,.012,k)*.6) for k in(.02,.24,.46)),.001,.1)
t=T(.34); S['step']=fade(lp(N(.34),520)*dk(t,.035,.01)+gl(t,[0,.34],[95,60])*dk(t,.03,.01)*.5+hp(lp(N(.34),2600),900)*dk(t,.05,.02)*.12,.002,.08)
def steps(n,gap,d): x=np.zeros(int(d*SR)); 
def walk(n,gap,j=.015,v=.2):
    x=np.zeros(int((n*gap+.5)*SR))
    for i in range(n): a=int(max(0,i*gap+r.normal(0,j))*SR); y=S['step']*(1-v*r.random())*(1 if i%2 else .82); x[a:a+len(y)]+=y[:len(x)-a]
    return x
S['walk']=walk(6,.62); S['walk2']=walk(9,.33); S['run']=walk(9,.23,.01,.3)
t=T(.8); S['ignite']=fade(lp(hp(N(.8),200),1900)*np.interp(t,[0,.05,.25,.8],[0,1,.4,0])+gl(t,[0,.8],[70,46])*dk(t,.16)*.5,.004,.2)
t=T(3.); S['roll']=fade(lp(hp(N(3.),90),620)*(.5+.5*np.sin(2*np.pi*np.cumsum(np.interp(t,[0,3],[5,11]))/SR))*np.interp(t,[0,.2,2.2,3],[0,1,.6,0]),.02,.4)
t=T(3.4); S['elephant']=fade((np.sin(2*np.pi*np.cumsum(38+7*np.sin(2*np.pi*.6*t))/SR)+.7*np.sin(2*np.pi*np.cumsum(76+14*np.sin(2*np.pi*.6*t))/SR)+.4*np.sin(2*np.pi*np.cumsum(114+20*np.sin(2*np.pi*.6*t))/SR))*(.7+.3*np.sin(2*np.pi*17*t))*np.sin(np.pi*np.clip(t/3.4,0,1))+lp(N(3.4),240)*.16*np.sin(np.pi*np.clip(t/3.4,0,1)),.1,.5)
t=T(2.4); S['glow']=fade(sum(np.sin(2*np.pi*f*t+i)*np.interp(t,[0,1.+i*.1,2.4],[0,1,0])*.3 for i,f in enumerate((293.7,440,587.3,880,1174.7))),.1,.7)
t=T(1.1); S['throw']=fade(hp(lp(N(1.1),2600),500)*np.exp(-((t-.25)/.09)**2),.01,.2)
for k in ('munch',): t=T(1.8); S[k]=fade(sum(lp(hp(N(1.8),900),4200)*np.exp(-((t-c)/.03)**2)*g for c,g in((.1,.8),(.16,.5),(.6,.7),(.67,.4),(1.1,.6),(1.16,.4))),.01,.1)
for k,x in S.items(): x=np.asarray(x,float); write_wav(O+k+'.wav',x/np.abs(x).max()*.7)
print(len(S),'new sounds')
