# original cartoon sound effects for the rat story
import numpy as np,sys,shutil; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(7); O='projects/hanoi/sfx/'; T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
def fade(x,a=.004,b=.05): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR)
dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
for k in('squeak','uhoh','curious','happy','sleepy','gulp','heart','slurp','crickets'): shutil.copy(f'projects/mumbai/sfx/{k}.wav',O+k+'.wav')
def eek(n,f=1500):
    o=[]
    for i in range(n): d=r.uniform(.06,.11); t=T(d); a=f*r.uniform(.85,1.2); o+=[fade(gl(t,[0,d*.4,d],[a,a*1.45,a*1.05])+.3*gl(t,[0,d*.4,d],[2*a,2.9*a,2.1*a]),.006,.03),np.zeros(int(r.uniform(.02,.06)*SR))]
    return np.concatenate(o)
S['eek1']=eek(2); S['eek3']=eek(4,1300); S['eekhi']=eek(3,1900)
d=3.; m=np.zeros(int(d*SR));   # a whole crowd of little rats
for k in range(60): e=eek(1,r.uniform(1100,2100)); i=int(r.uniform(0,d-.3)*SR); m[i:i+len(e)]+=e*r.uniform(.2,1)
S['ratcrowd']=fade(m,.2,.8)
t=T(.34); c=lambda t0,f:dk(t,.022,t0)*(np.sin(2*np.pi*f*t)+.7*np.sin(2*np.pi*f*1.52*t)+.5*np.sin(2*np.pi*f*2.27*t)); S['snip']=fade(c(0,2300)*.6+c(.10,3100)+hp(N(.34),3500)*(dk(t,.03)*.35+dk(t,.018,.10)*.8),.001,.05)
t=T(1.2); S['lid']=fade(sum(np.sin(2*np.pi*f*t)*np.exp(-t/q)*g for f,q,g in((233,.5,1),(389,.4,.7),(611,.3,.6),(977,.2,.4),(1510,.12,.3)))*(1+.5*np.sin(2*np.pi*13*t)*np.exp(-t/.4))+lp(N(1.2),2500)*np.exp(-t/.02),.001,.3)
t=T(.5); S['cork']=fade(gl(t,[0,.03,.09,.5],[180,620,240,200])*dk(t,.045)*1.4+hp(N(.5),1200)*dk(t,.012)*.9,.001,.1)
t=T(1.8); S['fizz']=fade(hp(N(1.8),4500)*(.25+.75*np.exp(-t/.5))*(.7+.3*np.sin(2*np.pi*17*t)),.03,.7)
t=T(1.1); S['flush']=fade(lp(hp(N(1.1),260),1900)*np.interp(t,[0,.08,.5,1.1],[.2,1,.6,.1])*(1+.4*np.sin(2*np.pi*23*t))+sum(gl(t,[k,k+.07],[330+90*i,820+120*i])*dk(t,.04,k)*.6 for i,k in enumerate((.04,.16,.27,.40))),.005,.4)
t=T(.85); f=np.interp(t,[0,.18,.45,.85],[560,840,760,430]); ph=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*6*t)))/SR; S['meow']=fade(sum(np.sin(k*ph)/k*(1+1.8*np.exp(-((k*f-np.interp(t,[0,.25,.85],[900,1700,700]))/420)**2)) for k in range(1,9)),.05,.2)
def kach(): t=T(1.); x=sum(np.sin(2*np.pi*f*t)*dk(t,q,.09)*g for f,q,g in((2093,.35,1),(2637,.3,.8),(4186,.2,.4)))+hp(N(1.),1800)*(dk(t,.018)*.7+dk(t,.02,.06)*.5); return fade(x,.001,.2)
S['kaching']=kach(); t=T(.35); S['clink']=fade(sum(np.sin(2*np.pi*f*t)*np.exp(-t/q)*g for f,q,g in((2960,.10,1),(4430,.07,.6),(6200,.04,.3))),.001,.1)
t=T(.6); S['stampbig']=fade(gl(t,[0,.06,.6],[130,55,38])*np.exp(-t/.13)*1.4+lp(N(.6),1400)*np.exp(-t/.05)*.8,.001,.1)
t=T(1.0); S['press']=fade(sum((lp(N(1.),1700)*dk(t,.02,k)+np.sin(2*np.pi*150*t)*dk(t,.03,k)) for k in np.arange(0,.95,.082))*1.0,.002,.1)
t=T(.8); S['paper2']=fade(hp(N(.8),1500)*(np.exp(-((t-.12)/.07)**2)+.7*np.exp(-((t-.36)/.10)**2))*(.6+.4*np.sign(np.sin(2*np.pi*37*t))),.01,.2)
t=T(.95); S['curtain']=fade(lp(hp(N(.95),500),3200)*np.sin(np.pi*t/.95)**1.5+sum(.5*np.sin(2*np.pi*1900*t)*dk(t,.012,k) for k in np.arange(.08,.8,.06)),.02,.2)
def harp(notes,g=.055,d=1.6): m=np.zeros(int((d+g*len(notes))*SR)); [m.__setitem__(slice(int(i*g*SR),int(i*g*SR)+int(d*SR)),m[int(i*g*SR):int(i*g*SR)+int(d*SR)]+np.sin(2*np.pi*f*T(d))*np.exp(-T(d)/.45)+.3*np.sin(4*np.pi*f*T(d))*np.exp(-T(d)/.2)) for i,f in enumerate(notes)]; return m
nt=lambda *s:[293.66*2**(k/12) for k in s]; S['harpup']=harp(nt(0,4,7,12,16,19,24,28,31)); S['idea']=harp(nt(12,16,19,24),.07,1.2)
def bone(seq): # muted trombone
    o=[]
    for f0,f1,l in seq: t=T(l); f=np.interp(t,[0,.05,l],[f0*.97,f0,f1])*(1+.018*np.sin(2*np.pi*6*t)*np.clip(t/.2,0,1)); ph=2*np.pi*np.cumsum(f)/SR; wa=1+.7*np.sin(2*np.pi*5*t); o.append(fade(sum(np.sin(k*ph)/k**1.1*np.exp(-((k*f-500-280*wa)/700)**2) for k in range(1,11)),.03,.05))
    return np.concatenate(o)
S['sadbone']=bone([(233,233,.24),(220,220,.24),(208,208,.24),(196,180,.95)])
t=T(1.3); S['dive']=fade(gl(t,[0,1.3],[900,170])*.35*(1+.02*np.sin(2*np.pi*7*t))+lp(N(1.3),1100)*np.sin(np.pi*t/1.3)*.7,.05,.3)
t=T(.7); S['swipe']=fade(hp(lp(N(.7),4200),500)*np.exp(-((t-.26)/.11)**2),.01,.2)
def oo(d,f,lv): t=T(d); return sum(fade(np.sin(2*np.pi*f*q*t+3*np.sin(2*np.pi*5*t+q)*.1)+.5*np.sin(4*np.pi*f*q*t),.15,.4) for q in(1,1.5,2.01,.752))*lv
t=T(1.2); S['aww']=oo(1.2,300,1)
d=70.; t=T(d); am=lp(hp(N(d),180),1300)*.10*(.8+.2*np.sin(2*np.pi*.09*t)); q=np.zeros_like(t)
for k in range(44):
    a=r.uniform(0,d-1); f=r.uniform(2500,3700)
    for j in range(r.integers(2,5)): kk=t-a-j*.12; m=(kk>0)&(kk<.08); q[m]+=np.sin(2*np.pi*(f+700*np.sin(2*np.pi*12*kk[m]))*kk[m])*np.sin(np.pi*kk[m]/.08)*r.uniform(.04,.11)
S['amb']=fade(am+q*.5,.5,1.); t=T(5.); S['drips']=fade(lp(N(5.),300)*.25+sum(gl(t,[k,k+.05],[f*.8,f*1.5])*dk(t,.05,k)*.5 for k,f in((.4,900),(1.3,1250),(2.05,800),(3.1,1400),(4.2,1000))),.3,.8)
for k,x in S.items(): x=np.asarray(x,np.float32); x=x/np.abs(x).max()*.7; write_wav(O+k+'.wav',np.stack([x,x],1).astype(np.float32))
print(len(S),'sounds')
