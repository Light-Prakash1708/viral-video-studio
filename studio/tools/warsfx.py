"""warsfx.py OUTDIR : sounds of that night, all made here: jets, glide bombs, blasts near and far, radar, a phone, data blips."""
import sys,os,numpy as np; sys.path.insert(0,'audio'); from dsp import lp,hp; import wave
S=48000; O=sys.argv[1]; os.makedirs(O,exist_ok=True); R=np.random.default_rng(11); T=lambda d:np.arange(int(d*S))/S; nz=lambda n:R.standard_normal(n)
def save(n,x,pk=.85):
    x=np.asarray(x,float); x=x/np.abs(x).max()*pk; k=min(len(x),200); x[-k:]*=np.linspace(1,0,k); h=wave.open(f'{O}/{n}.wav','wb'); h.setnchannels(1); h.setsampwidth(2); h.setframerate(S); h.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); h.close()
def room(x,d=2.4,k=.35,dm=2600,seed=5):
    n=int(d*S); ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/S/(d/5)); ir=lp(ir,dm); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; Q=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,Q)*np.fft.rfft(ir,Q),Q)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*k
def slow(n,f): p=np.interp(np.arange(n)/S,np.arange(int(n/S*f)+3)/f,R.uniform(0,1,int(n/S*f)+3)); return p
def blast(d,sub,crack,tail,sd):
    t=T(d); n=len(t); f=sub*np.exp(-t*3.2)+26; ph=2*np.pi*np.cumsum(f)/S; x=np.tanh(np.sin(ph)*2.2)*np.exp(-t*2.0)*1.25; x+=lp(nz(n),190)*np.exp(-t/tail)*(.5+slow(n,9))*4.2; x+=lp(nz(n),1500)*np.exp(-t*5.5)*1.1; c=hp(nz(n),1200)*np.exp(-t*30)*crack; x+=c
    for _ in range(46): a=int(R.uniform(.12,d*.7)*S); k=int(R.integers(200,1500)); y=lp(nz(k),R.uniform(900,5000))*np.exp(-np.arange(k)/k*5)*R.uniform(.15,.7)*np.exp(-a/S*1.1); x[a:a+k]+=y[:len(x[a:a+k])]
    return room(np.tanh(x*1.2),3.2,.30,1500,sd)
save('blast1',blast(5,92,1.6,1.5,1)); save('blast2',blast(4.4,78,1.2,1.2,2)); save('blast3',blast(4.8,104,1.9,1.35,3)); save('blastbig',blast(7,70,2.2,2.3,4))
x=blast(6,60,.1,2.0,6); save('blastfar',lp(x,260))
def jet(d,c,lo,hi,dop=.22):
    t=T(d); n=len(t); u=(t-c)/(.55); near=1/(1+u*u); pitch=1-dop*np.tanh(u*1.3)/2; a=lp(nz(n),lo)*2.6+lp(hp(nz(n),260),hi)*.8; ph=2*np.pi*np.cumsum(pitch*2350)/S; w=(np.sin(ph)+.6*np.sin(ph*1.503))*.05*np.clip(-u+1.2,0,2)*near; tear=hp(nz(n),1900)*near**2*.22*np.clip(u+.8,0,1.5); k=near**.8*(1+.9*(u>0)*np.exp(-np.clip(u,0,9)*.8)); return room(np.tanh((a*k+w+tear)*1.1),2.0,.2,2200,8)
save('jetpass',jet(5,1.9,420,2400)); save('jetpass2',jet(4,1.2,520,3200)); t=T(9); n=len(t); save('jetloop',(lp(nz(n),260)*3+lp(hp(nz(n),500),1500)*.35)*(.8+.3*slow(n,2)),.7)
t=T(8); n=len(t); g=slow(n,1.4); a=hp(lp(nz(n),1500),420)*(.4+.8*g); ph=2*np.pi*np.cumsum(620-14*t+30*slow(n,3))/S; save('glide',room(a*.8+np.sin(ph)*.09*(.5+g)+hp(nz(n),3800)*.05,1.6,.2),.6)
t=T(2.6); ph=2*np.pi*np.cumsum(1500*np.exp(-t*.42)+120)/S; save('incoming',(np.sin(ph)*.35+hp(lp(nz(len(t)),2600),700)*.5)*(t/2.6)**2.2)
t=T(3); p=np.sin(2*np.pi*1180*t)*np.exp(-t*7); save('radar',room(p+.35*np.roll(p,int(.42*S)),2.6,.5,5000,9),.5)
t=T(.62); b=np.sign(np.sin(2*np.pi*158*t))*.5+np.sin(2*np.pi*158*t); e=((t<.24)|((t>.31)&(t<.55)))*1.; save('phonebuzz',lp(b,900)*np.convolve(e,np.ones(300)/300,'same'),.6)
t=T(1.6); save('msg',sum(np.sin(2*np.pi*f*np.clip(t-o,0,9))*np.exp(-np.clip(t-o,0,9)*6)*(t>o) for f,o in((1046.5,0),(1568,.10),(2093,.2))),.45)
t=T(5); save('tinnitus',(np.sin(2*np.pi*6900*t)+.5*np.sin(2*np.pi*7450*t))*np.exp(-t*.9)*np.clip(t/.15,0,1),.25)
t=T(.09); save('blip',np.sin(2*np.pi*1900*t)*np.exp(-t*46),.4); save('blip2',np.sin(2*np.pi*1420*t)*np.exp(-t*46),.4)
t=T(3.4); f=34+8*np.exp(-t*2); save('subdrop',np.sin(2*np.pi*np.cumsum(f+46*np.exp(-t*5))/S)*np.exp(-t*1.25)*np.clip(t/.004,0,1))
t=T(2.4); save('braam',np.tanh(sum(np.sin(2*np.pi*f*t+p)+.5*np.sign(np.sin(2*np.pi*f*t+p)) for f,p in((41.2,0),(55,.7),(82.4,1.9),(82.9,.2)))*.55)*np.clip(t/.05,0,1)*np.exp(-np.clip(t-.7,0,9)*2.1)*(.7+.3*slow(len(t),7)))
t=T(1.1); x=np.zeros(len(t))
for i in range(15): a=int(i/14*.95*S); k=int(.03*S); x[a:a+k]+=np.sin(2*np.pi*(900+i*70)*np.arange(k)/S)*np.exp(-np.arange(k)/k*5)
save('count',x,.4); t=T(.5); save('shot',(hp(nz(len(t)),1500)*np.exp(-t*120)+hp(nz(len(t)),900)*np.exp(-np.abs(t-.16)*110)*.6),.5)
n=int(6*S); t=np.arange(n)/S; save('projector',lp(hp(nz(n),500),3800)*(np.sin(2*np.pi*18*t)>.55)*.6+lp(nz(n),160)*.6,.35)
print('made',len(os.listdir(O)))
