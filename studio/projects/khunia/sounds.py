# original horror sound set
import numpy as np,sys,shutil,os; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
r=np.random.default_rng(1331); O='projects/khunia/sfx/'; os.makedirs(O,exist_ok=True); T=lambda d:np.arange(int(d*SR))/SR; N=lambda d:r.standard_normal(int(d*SR)).astype(np.float32); S={}
def fade(x,a=.004,b=.05): n=len(x); t=np.arange(n)/SR; return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
gl=lambda t,xs,fs:np.sin(2*np.pi*np.cumsum(np.interp(t,xs,fs))/SR)
dk=lambda t,q,t0=0:np.exp(-np.maximum(0,t-t0)/q)*(t>=t0)
def slow(d,f,lo=0,hi=1): k=int(d*f)+3; return np.interp(T(d),np.linspace(0,d,k),r.uniform(lo,hi,k))
def room(x,d=2.4,w=.3,damp=3600): n=int(d*SR); ir=lp(r.standard_normal(n),damp)*np.exp(-np.arange(n)/SR/(d/5)); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; F=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*w*3
for k in ('crickets','heartbeat','low','boom','thund','birds','night'):
    for q in ('darshan','chalk'):
        if os.path.exists(f'projects/{q}/sfx/{k}.wav'): shutil.copy(f'projects/{q}/sfx/{k}.wav',O); break
for k in ('wind','cloth','shawl','step','river','breath','ghanti','bell','creak'): shutil.copy(f'projects/darshan/sfx/{k}.wav',O)
d=12.; t=T(d); f0=np.interp(t,np.linspace(0,d,9),[44,47,45,49,46,44,48,45,44]); p=2*np.pi*np.cumsum(f0)/SR; S['engine']=fade((np.sin(p)+.7*np.sin(2*p+.4)+.45*np.sin(3*p)+.2*np.sin(5*p))*(.82+.18*np.sin(p/2))+lp(N(d),240)*1.4+lp(hp(N(d),300),900)*.18*slow(d,3,.4,1),1.,1.5)
d=6.; t=T(d); p=2*np.pi*np.cumsum(np.interp(t,[0,2.4,4.4,6],[46,92,118,124]))/SR; S['rev']=fade((np.sin(p)+.7*np.sin(2*p)+.5*np.sin(3*p)+.3*np.sin(5*p))*np.interp(t,[0,2,5,6],[.4,1,1,0])+lp(N(d),420)*np.interp(t,[0,3,6],[.6,1.8,.3]),.3,.8)
t=T(1.9); S['screech']=fade((gl(t,[0,.4,1.4,1.9],[1450,1720,1180,760])+.6*gl(t,[0,.4,1.4,1.9],[1980,2350,1640,1020])+.4*np.sign(gl(t,[0,1.9],[930,610])))*.5*(.7+.3*np.sin(2*np.pi*31*t))*np.interp(t,[0,.05,1.2,1.9],[0,1,.8,0])+hp(lp(N(1.9),5200),900)*np.interp(t,[0,.05,1.3,1.9],[0,.9,.6,0]),.005,.2)
S['stop']=room(fade(gl(T(.8),[0,.1,.8],[120,48,34])*dk(T(.8),.16)+lp(N(.8),700)*dk(T(.8),.06)*1.2,.001,.1),1.6,.25)
# strings that do not agree with each other
def cluster(fs,d,a,rel,vib=5.6,bow=.12): t=T(d); return fade(sum((2*((f*(1+.003*np.sin(2*np.pi*(vib+i*.3)*t+i)))*0+np.cumsum(f*(1+.003*np.sin(2*np.pi*(vib+i*.3)*t+i)))/SR%1)-1) for i,f in enumerate(fs))/len(fs)+hp(N(d),2200)*bow,a,rel)
x=lp(cluster([740,784,831,1109,1175,1568],1.7,.006,1.2),5200)*dk(T(1.7),.55); S['sting']=room(np.concatenate([x,np.zeros(200)])+np.concatenate([gl(T(1.7),[0,.1,1.7],[95,42,30])*dk(T(1.7),.4)*1.3,np.zeros(200)]),2.6,.4)
x=lp(cluster([1480,1568,1661,2217],.9,.003,.6),7000)*dk(T(.9),.2); S['stab']=room(x,2.0,.4)
t=T(4.); S['riser']=fade(lp(cluster([220,233,247,262],4.,.5,.03),3000)*np.interp(t,[0,3.9,4],[.05,1,0])+hp(N(4.),1200)*np.interp(t,[0,3.95,4],[0,.5,0])**2,.4,.02)
d=16.; t=T(d); S['drone']=fade(sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*.07*t+i))*g*(.6+.4*np.sin(2*np.pi*(.05+.013*i)*t+i)) for i,(f,g) in enumerate(((36.7,1),(55,.8),(58.3,.5),(110,.25),(116.5,.2),(164.8,.08))))+lp(hp(N(d),200),600)*.12*slow(d,.5,.2,1),2.,2.4)
d=14.; S['bowed']=fade(lp(hp(cluster([311,329.6,466,493.9],d,2.,2.5,4.2,.2),200),2400)*slow(d,.4,.15,1),2.,2.5)
# whispers with no words: breathy noise shaped by syllables, then reversed
def whisp(d,n): x=np.zeros(int(d*SR)); 
def wh(d,n):
    x=np.zeros(int((d+.6)*SR))
    for _ in range(n): L=r.uniform(.08,.24); q=T(L); f=r.uniform(900,3200); y=lp(hp(N(L),f*.7),f*1.7)*np.sin(np.pi*q/L)**.7*r.uniform(.3,1); a=int(r.uniform(0,d)*SR); x[a:a+len(y)]+=y[:len(x)-a]
    return fade(room(x[::-1].copy(),1.6,.3)[:len(x)],.3,.6)
S['whisper']=wh(4.6,46); S['whisper2']=wh(2.4,30)
t=T(1.1); S['tap']=fade(sum(np.sin(2*np.pi*1650*t)*dk(t,.012,k)+np.sin(2*np.pi*2480*t)*dk(t,.008,k)*.6+lp(N(1.1),900)*dk(t,.01,k)*.5 for k in(.02,.36,.70)),.001,.1)
t=T(1.6); S['palm']=fade(lp(N(1.6),1400)*dk(t,.03,.02)+gl(t,[0,1.6],[180,120])*dk(t,.05,.02)+(gl(t,[0,1.6],[880,640])*.25+hp(lp(N(1.6),4200),1800)*.12)*np.interp(t,[0,.35,.5,1.5,1.6],[0,0,1,.7,0])*(np.sin(2*np.pi*23*t)>.2),.001,.2)
d=5.; S['static']=fade(hp(lp(N(d),4200),500)*(slow(d,14,.05,1)>.45)*.8+np.sin(2*np.pi*620*T(d))*.05,.02,.2)
t=T(.5); S['tick']=fade((np.sin(2*np.pi*2100*t)*dk(t,.006)+np.sin(2*np.pi*3400*t)*dk(t,.004))*1.,.0005,.05); x=np.zeros(int(8.2*SR)); 
for i in range(16): a=int(i*.5*SR); x[a:a+len(S['tick'])]+=S['tick']*(1 if i%2 else .7)
S['clock']=x
hb=lambda g:np.concatenate([gl(T(.22),[0,.22],[64,50])*dk(T(.22),.05)*g,gl(T(.22),[0,.22],[58,46])*dk(T(.22),.045)*g*.7]); x=np.zeros(int(9*SR)); a=0.
gap=.95
while a<8.4: y=hb(1); i=int(a*SR); x[i:i+len(y)]+=y[:len(x)-i]; a+=gap; gap=max(.42,gap*.93)
S['heartfast']=x
t=T(1.2); S['collapse']=fade(lp(hp(N(1.2),250),2600)*np.exp(-((t-.25)/.16)**2)+lp(N(1.2),420)*dk(t,.06,.62)*1.4,.02,.2)
t=T(2.6); S['suck']=fade((hp(lp(N(2.6),2600),300)+gl(t,[0,2.6],[70,240])*.5)*np.interp(t,[0,2.45,2.6],[.03,1,0])**1.6,.2,.02)
t=T(2.2); S['ring']=fade(((np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*((t%1.1)<.42)+0)*.5,.004,.1)
d=5.; t=T(d); S['rail']=room(fade(sum(np.sin(2*np.pi*f*t)*np.exp(-((t%1.25))/.5)*g for f,g in((880,1),(1187,.6),(2093,.3))),.002,.6),2.,.3)
t=T(3.2); S['green']=fade(sum(np.sin(2*np.pi*f*t+i)*np.interp(t,[0,.7+i*.2,3.2],[0,1,0])*.3 for i,f in enumerate((220,277.2,329.6,440,554.4))),.2,1.)
for k,x in S.items(): x=np.asarray(x,float); write_wav(O+k+'.wav',x/np.abs(x).max()*.7)
print(len(S),'horror sounds')
