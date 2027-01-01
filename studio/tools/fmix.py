"""fmix: score, effects and voices of a film on one timeline. Used by projects/*/mix.py:  from fmix import *; init('name'); ... mus() fx() amb() ...; finish()"""
import json,subprocess,wave,sys,os,glob,re,numpy as np; sys.path.insert(0,'audio')
from dsp import lp,hp
S=48000; M='/root/media/musicdl/'; db=lambda v:10**(v/20); cl=lambda x:re.sub(r"[^a-z0-9']",'',x.lower()); X_={}; rng=np.random.default_rng(7)
def rd(f,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32); return x.copy().astype(float) if ch==1 else x.reshape(-1,2).copy().astype(float)
def init(p):
    X_['P']='projects/'+p; J=json.load(open(X_['P']+'/build/lines.json')); X_['L']={q['id']:q for q in J['lines']}; X_['J']=J; X_['END']=J['duration']; X_['N']=N=int((J['duration']+4)*S); X_['V'],X_['B'],X_['F']=(np.zeros((N,2)) for _ in range(3)); X_['SF']={}; X_['C']={}; X_['pre']='--pre' in sys.argv
    for k in ('khunia','darshan','signal','sarkari','punch','hanoi','heist','chalk',p):
        for f in glob.glob(f'projects/{k}/sfx/*.wav'): X_['SF'][os.path.basename(f)[:-4]]=f
    return J['duration']
s=lambda i:X_['L'][i]['start']; e=lambda i:X_['L'][i]['end']
def w(i,x,n=0):
    a=[q for q in X_['L'][i]['words'] if cl(q[0]).startswith(x)]
    if not a: print('NO WORD',i,x); return s(i)
    return a[min(n,len(a)-1)][1]
def put(D,x,t,g=1.,pan=0.):
    a=int(max(0,t)*S); x=x if x.ndim==2 else np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414; n=min(len(x),X_['N']-a)
    if n>0: D[a:a+n]+=x[:n]*g
def conv(x,d,k,damp=4000,seed=3): n=int(d*S); ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/S/(d/5)); ir=lp(ir,damp); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; Q=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,Q)*np.fft.rfft(ir,Q),Q)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*k
T=lambda d:np.arange(int(d*S))/S
def burn(d=2.6):
    t=T(d); n=rng.standard_normal(len(t)); env=np.clip(t/.22,0,1)*np.exp(-np.clip(t-.6,0,9)*1.4); x=lp(n,300)*3.0+hp(lp(n,5000),1500)*.45
    for i in rng.integers(0,len(t)-500,150): k=int(rng.integers(40,300)); x[i:i+k]+=rng.standard_normal(k)*np.exp(-np.arange(k)/k*5)*rng.uniform(.6,2.2)
    return x*env*.22
def flap(d=.09): t=T(d); return (hp(rng.standard_normal(len(t)),900)*np.exp(-t*70)*.5+np.sin(2*np.pi*170*t)*np.exp(-t*48)*.7)*.5
def slab(f=62,d=.7): t=T(d); return np.tanh((np.sin(2*np.pi*(f*t+26*(1-np.exp(-t*24))/24*2))*np.exp(-t*7)+lp(rng.standard_normal(len(t)),900)*np.exp(-t*34)*.9)*1.5)*.6
def whoosh(d=1.0,lo=300,hi=2600):
    t=T(d); n=rng.standard_normal(len(t)); k=np.sin(np.pi*np.clip(t/d,0,1))**2; a=lp(hp(n,lo),hi); b=lp(hp(n,lo*2.2),min(9000,hi*2.4)); return (a*(1-k*.6)+b*k*.7)*k*.32
def rise(d=3.,f0=70,f1=300): t=T(d); f=f0*(f1/f0)**(t/d); ph=2*np.pi*np.cumsum(f)/S; return (np.sin(ph)+.5*np.sin(2.01*ph)+.3*lp(rng.standard_normal(len(t)),1500))*(t/d)**2*.22
def ticks(n,d,f=2100,acc=1.):
    x=np.zeros(int((d+.1)*S)); t=T(.03); c=np.sin(2*np.pi*f*t)*np.exp(-t*220)*.4
    for i in range(n): a=int(d*(i/n)**acc*S); x[a:a+len(c)]+=c
    return x
def chime(fs=(880,1318.5,1760),d=1.6): t=T(d); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(2.4+i))/(i+1.5) for i,f in enumerate(fs))*.3*np.clip(t/.004,0,1)
def clockt(): t=T(.12); return (np.sin(2*np.pi*2600*t)*np.exp(-t*130)+np.sin(2*np.pi*940*t)*np.exp(-t*70)*.6)*.35
def knock(): t=T(.16); return np.tanh((np.sin(2*np.pi*(150*t+7*(1-np.exp(-t*60))))*np.exp(-t*34)+lp(rng.standard_normal(len(t)),1600)*np.exp(-t*90)*.8)*1.6)*.6
MADE=dict(burn=burn(),flap=flap(),slab=slab(),slabl=slab(44,1.2),whoosh=whoosh(),whooshl=whoosh(1.9,180,1600),whooshs=whoosh(.45,500,4200),rise=rise(),risel=rise(4.6,50,260),ticks=ticks(60,2.4,2300,.7),tickf=ticks(26,3.0,1700,1.),windfall=whoosh(2.6,200,2200),chime=chime(),chimel=chime((587.3,880,1174.7),2.6),clockt=clockt(),knock=knock())
def fx(n,t,g=-14,pan=0.):
    C=X_['C']
    if isinstance(n,(tuple,list)): n=next((q for q in n if q in MADE or q in X_['SF']),n[0])
    if n not in C: C[n]=MADE[n] if n in MADE else (rd(X_['SF'][n]) if n in X_['SF'] else None)
    if C[n] is None: print('no sound',n); C[n]=np.zeros(10)
    put(X_['F'],C[n],t,db(g),pan)
def amb(n,a,b,g):
    if n not in X_['SF']: print('no place sound',n); return
    x=rd(X_['SF'][n]); L0=len(x)/S; t=a
    while t<b-.5: y=x[:int(min(len(x),(b-t+.6)*S))].copy(); k=min(len(y),int(.6*S)); y[-k:]*=np.linspace(1,0,k); q=min(2000,len(y)); y[:q]*=np.linspace(0,1,q); put(X_['F'],y,t,db(g)); t+=max(1,L0-1.2)
def mus(f,src,a,b,lv=1.,fi=1.,fo=1.4,eq=None):
    if b<=a+.2: print('music too short',f,a,b); return
    x=rd(M+f+'.mp3',2)
    if not len(x): print('no music',f); return
    if src*S>len(x)*.8: src=0
    y=x[int(src*S):int((src+b-a+fo*.5)*S)]
    if len(y)<int((b-a)*S): y=np.concatenate([y,x[:int((b-a+fo*.5)*S)-len(y)]])
    if eq: y=np.stack([eq(y[:,0]),eq(y[:,1])],1)
    n=len(y); z=y[np.abs(y).max(1)>.002]; y=y*(.085*lv/np.sqrt((z**2).mean()+1e-9)); tt=np.arange(n)/S; y=y*(np.clip(tt/max(fi,.01),0,1)*np.clip((n/S-tt)/max(fo,.01),0,1))[:,None]; put(X_['B'],y,a)
def finish(voice,B_=.92,F_=.95):
    P,V,B,F,END=(X_[k] for k in ('P','V','B','F','END'))
    if not X_['pre']:
        for q in X_['J']['lines']: x=voice(q,rd(f"{P}/vo/{q['id']}.wav")); r=np.sqrt((x[np.abs(x)>.01]**2).mean()); put(V,x*(.105/r),q['start'])
    m=np.abs(V).max(1); k=int(.02*S); env=np.sqrt(np.convolve(m**2,np.ones(k)/k,'same'))[::480]; g=np.ones(len(env)); y=0.
    for i,v in enumerate(env): z=min(1,v/.03); y=y+(z-y)*(.4 if z>y else .03); g[i]=y
    g=np.interp(np.arange(len(m)),np.arange(len(g))*480,g)[:,None]; bed=B*B_*(1-.64*g)+F*F_*(1-X_.get('fd',.5)*g); 
    if X_.get('carve'):                      # the bed makes room for the consonants while somebody speaks
        Q=np.fft.rfft(bed,axis=0); fq=np.fft.rfftfreq(len(bed),1/S)[:,None]; bw=np.clip((fq-600)/500,0,1)*np.clip((5200-fq)/1400,0,1); bed=bed-np.fft.irfft(Q*bw,len(bed),axis=0)*g*X_['carve']
    X=(V*1.3+bed)[:int(END*S)]; X/=max(1e-6,np.abs(X).max()); X=np.tanh(X*1.05)/np.tanh(1.05)*.98; k=int(X_.get('tail',.8)*S); X[-k:]*=np.linspace(1,0,k)[:,None]
    h=wave.open(P+'/build/raw.wav','wb'); h.setnchannels(2); h.setsampwidth(2); h.setframerate(S); h.writeframes((np.clip(X,-1,1)*32767).astype('<i2').tobytes()); h.close()
    lu=lambda f:subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    G=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',lu(P+'/build/raw.wav'))[-1]); subprocess.run(['ffmpeg','-y','-v','error','-i',P+'/build/raw.wav','-af',f'volume={G+.4}dB,aresample=192000,alimiter=limit={X_.get("ceil",.84)}:attack=3:release=80:level=false,aresample=48000','-ar','48000',P+'/build/mix.wav'],check=True)
    r=lu(P+'/build/mix.wav'); sp=m>.02; print('mix',re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1],'LUFS  LRA',re.findall(r'LRA:\s+([\d.]+)',r)[-1],' peak',re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1],' voice over bed',round(20*np.log10(1.3*np.sqrt((V[sp]**2).mean())/np.sqrt((bed[sp]**2).mean())),1) if sp.any() else '')
