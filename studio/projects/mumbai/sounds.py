# original sound effects for the train story
import numpy as np,sys; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(5); O='projects/mumbai/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
def fade(x,a=.02,b=.05): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
def clack(t,t0,g=1): k=t-t0; return g*(k>0)*(np.sin(2*np.pi*165*k)*np.exp(-np.maximum(k,0)/.035)+.55*np.sin(2*np.pi*410*k)*np.exp(-np.maximum(k,0)/.014)+.25*np.sin(2*np.pi*1150*k)*np.exp(-np.maximum(k,0)/.006))
def rail(d,per,g=1): # tadak-tadak
    t=T(d); x=np.zeros_like(t); k=.05
    while k<d-.1: x+=clack(t,k)+clack(t,k+.085,.75)+clack(t,k+per*.44,.6)+clack(t,k+per*.44+.085,.45); k+=per
    return x*g
d=2.4; t=T(d); S['train_run']=fade(lp(N(d),420)*1.6*(.8+.2*np.sin(2*np.pi*3.1*t))+rail(d,.42,.55)+hp(lp(N(d),2400),900)*.12,.15,.45)
d=3.4; t=T(d); S['train_far']=fade(lp(N(d),260)*1.1+rail(d,.95,.40),.3,.9)
d=1.9; t=T(d); e=np.exp(-((t-.55)/.26)**2)+.55*np.exp(-np.maximum(0,t-.6)/.5)*(t>.6); S['train_pass']=fade((lp(N(d),900)*1.1+hp(lp(N(d),3800),700)*.35)*e+rail(d,.24,.5)*e,.03,.3)
def whistle(notes): # breathy, innocent
    o=[]
    for f,l in notes: tt=T(l); v=f*(1+.012*np.sin(2*np.pi*5.5*tt)*np.clip(tt/.12,0,1)); ph=2*np.pi*np.cumsum(v)/SR; o.append(fade(np.sin(ph)*.8+.08*np.sin(2*ph)+hp(lp(N(l),5200),2200)*.05,.025,.05) if f else np.zeros(len(tt)))
    return np.concatenate(o)
S['whistle']=whistle([(1175,.16),(1319,.16),(1480,.30),(0,.05),(1175,.16),(988,.34)]); S['whistle2']=whistle([(988,.2),(1175,.2),(1319,.2),(1175,.2),(988,.2),(880,.42)])
sq=lambda f0,f1,d:fade(np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,int(d*SR)))/SR)*.6+.2*np.sin(4*np.pi*np.cumsum(np.linspace(f0,f1,int(d*SR)))/SR),.006,.04)
S['squeak']=np.concatenate([sq(720,1050,.07),sq(980,700,.06)]); S['tap']=fade(lp(N(.07),1500)*np.exp(-T(.07)/.012),.001,.02)
d=.95; t=T(d); S['pour']=fade(lp(hp(N(d),350),2300)*(.5+.5*np.abs(np.sin(2*np.pi*9*t+3*np.sin(2*np.pi*3*t))))*.7+.18*np.sin(2*np.pi*np.cumsum(np.interp(t,[0,d],[420,900])+90*np.sin(2*np.pi*13*t))/SR),.03,.2)
d=.42; t=T(d); S['slurp']=fade(hp(lp(N(d),2600),500)*(np.sin(2*np.pi*31*t)**2)*np.linspace(.4,1,len(t)),.03,.05)
def horn(fs,d,b=2200,a=.03): t=T(d); return fade(lp(sum(((t*f*(1+.0015*np.sin(2*np.pi*5*t)))%1-.5) for f in fs)/len(fs),b),a,.07)
S['horn_long']=np.concatenate([horn((233,277),1.15,900,.18)*np.linspace(1,.8,int(1.15*SR)),horn((220,262),.35,700,.02)*np.linspace(.8,.2,int(.35*SR))]); S['horn_short']=horn((311,392,466),.24,2600,.008)
d=.36; t=T(d); S['chomp']=fade(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.05,.3],[190,95,60]))/SR)*np.exp(-t/.07)+hp(lp(N(d),3600),800)*(np.exp(-t/.018)+.7*np.exp(-np.maximum(0,t-.06)/.02)*(t>.06))*.8,.001,.05); d=.22; t=T(d); S['gulp']=fade(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.09,.22],[150,330,210]))/SR)*np.exp(-t/.09),.004,.04)
d=.8; t=T(d); S['bucket']=fade(sum(np.sin(2*np.pi*f*t)*np.exp(-t/q) for f,q in((318,.20),(702,.14),(1130,.09),(1840,.05)))*.35+np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.06,.4],[140,72,48]))/SR)*np.exp(-t/.10),.001,.1)
d=2.6; t=T(d); S['diya']=sum(np.sin(2*np.pi*f*t)*np.exp(-t/q)*g for f,q,g in((587,1.0,.4),(1174,.6,.14),(1762,.35,.05)))
d=.5; t=T(d); S['wallthud']=fade(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.07,.5],[105,52,34]))/SR)*np.exp(-t/.16)*1.3+lp(N(d),900)*np.exp(-t/.07)*.6,.001,.1)
d=.7; t=T(d); S['heart']=sum(np.sin(2*np.pi*58*np.maximum(0,t-k))*np.exp(-np.maximum(0,t-k)/.07)*(t>k)*g for k,g in((0,1),(.2,.7)))
d=.9; t=T(d); S['uhoh']=fade(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.25,.3,.9],[520,520,390,370])*(1+.01*np.sin(2*np.pi*6*t)))/SR)*(1-np.exp(-((t-.275)/.02)**2))*.5,.02,.3)
d=66; t=T(d); hiss=lp(hp(N(d),200),1500)*.12; ch=np.zeros_like(t)
for k in range(52):   # sparrows
    a=r.uniform(0,d-1); f=r.uniform(2600,3900)
    for j in range(r.integers(2,5)): kk=t-a-j*.11; m=(kk>0)&(kk<.07); ch[m]+=np.sin(2*np.pi*(f+900*np.sin(2*np.pi*14*kk[m]))*kk[m])*np.sin(np.pi*kk[m]/.07)*r.uniform(.05,.14)
S['amb']=fade(hiss*(.8+.2*np.sin(2*np.pi*.11*t))+ch*.6,.5,1)
for k,x in S.items(): x=np.asarray(x,np.float32); x=x/np.abs(x).max()*.7; write_wav(O+k+'.wav',np.stack([x,x],1).astype(np.float32))
print(len(S),'sounds')
