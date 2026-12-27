"""lay the dialogue on a timeline, treat each voice for where it is, and mix it with score and effects. writes build/lines.json (used by the animation) and build/drama.wav"""
import json,subprocess,wave,sys,os,numpy as np; sys.path.insert(0,'audio')
from dsp import lp,hp
S=48000; P='projects/library'; M='/root/media/musicdl/'
def rd(f,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32); return x.copy() if ch==1 else x.reshape(-1,2).copy()
L=[]
for l in open(P+'/script.txt'):
    if l.startswith('#') or '||' not in l: continue
    a,d,r=[x.strip() for x in l.split('||')]; i,w,n=[x.strip() for x in a.split('|')]; L.append((i,w,d,r))
# silence before each line: this is where the fear lives
G=dict(a1=2.6,a2=1.2,a3=1.4,b1=8.8,b2=1.2,b3=1.0,b4=2.6,b5=.7,b6=.9,b7=1.6,c1=4.6,c2=3.2,c3=1.8,c4=1.6,c5=1.4,c6=.8,c7=1.2,d1=2.8,d2=1.8,d3=1.4,d4=1.6,d5=5.4,d6=1.8,d7=3.8,e1=2.4,e2=1.6,e3=2.2,e4=2.2,f1=2.6,f2=1.2,f3=1.6,f4=2.2,f5=.8,f6=1.6,f7=1.8,f8=4.2,g1=4.8,g2=1.0,g3=1.2,g4=1.8,g5=1.8,h1=4.6,h2=2.4,h3=2.2,h4=1.6,h5=4.0,h6=2.4)
def conv(x,d,w,damp=4000,seed=3): n=int(d*S); ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/S/(d/5)); ir=lp(ir,damp); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; F=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*w
def voice(i,w,x):
    near=lambda x,k=.5:np.concatenate([x+lp(x,240)*k+hp(x,4600)*.22,np.zeros(100)])
    if i in('h4','d5','a2'): return near(x,.95)                                                       # no room at all: right in the ear
    if i=='d7' or i=='e3': return conv(near(x,.6),2.6,.42,2600)                                        # from between the shelves
    if i=='f5': return conv(np.tanh(x*2.2)*.6,2.2,.5,3000)*1.15
    if w=='budh' and i[0]=='b': return conv(x,.4,.05,5200)
    if w=='budh': return conv(x,1.5,.18,3200)
    if i in('d4','d6','f4','f6','c6','e2'): return conv(x,1.6,.2,3400)                                # aloud, in the hall
    if i=='h6': return near(x,.8)
    if w=='ravi' and i not in('b5','g2'): return near(x,.28)
    return conv(x,.7,.08,4600)
t=0.; Q=[]
for i,w,d,r in L:
    x=rd(f'{P}/vo/{i}.wav'); t+=G[i]; Q.append(dict(id=i,who=w,start=round(t,3),end=round(t+len(x)/S,3),hi=d,cap=r)); t+=len(x)/S
END=t+7.8; json.dump(dict(end=END,lines=Q),open(P+'/build/lines.json','w'),ensure_ascii=False,indent=0); T0={q['id']:q['start'] for q in Q}; T1={q['id']:q['end'] for q in Q}
V=np.zeros((int(END*S)+S*4,2)); B=np.zeros_like(V); F=np.zeros_like(V)
PAN=dict(ravi=0,budh=-.12,chai=.2)
def put(D,x,t,g=1.,pan=0.):
    a=int(max(0,t)*S); x=x if x.ndim==2 else np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414; n=min(len(x),len(D)-a); D[a:a+n]+=x[:n]*g
for q in Q: pan={'d7':-.5,'e3':.45,'h4':0,'d5':0}.get(q['id'],PAN.get(q['who'],0)); put(V,voice(q['id'],q['who'],rd(f"{P}/vo/{q['id']}.wav").astype(float)),q['start'],1.,pan)
db=lambda v:10**(v/20); C={}
def fx(n,t,g=-14,pan=0.):
    if n not in C: C[n]=rd(f'{P}/sfx/{n}.wav').astype(float)
    put(F,C[n],t,db(g),pan)
def amb(n,a,b,g,D=None):
    x=rd(f'{P}/sfx/{n}.wav').astype(float); L0=len(x)/S; t=a
    while t<b-1: y=x[:int(min(len(x),(b-t+.8)*S))].copy(); k=min(len(y),int(.8*S)); y[-k:]*=np.linspace(1,0,k); put(F if D is None else D,y,t,db(g)); t+=L0-2.2
def mus(f,src,a,b,lv=1.,fi=1.2,fo=1.6):
    x=rd(M+f+'.mp3',2); y=x[int(src*S):int((src+b-a+fo*.5)*S)].astype(float); n=len(y); z=y[np.abs(y).max(1)>.002]; y*=.085*lv/np.sqrt((z**2).mean()); tt=np.arange(n)/S; y*=(np.clip(tt/fi,0,1)*np.clip((n/S-tt)/fo,0,1))[:,None]; put(B,y,a)
fr0=lambda i,k:T0[i]+(T1[i]-T0[i])*k; s,e=T0,T1; title=e['a3']+1.0; KN=e['d4']+.7
# ------- score
mus('horror/Oppressive Gloom',30,0,title-.9,1.1,.6,.05); mus('horror/sb_decoherence',40,title+.05,s['b1']-1.4,1.2,.05,1.4)
mus('Hidden Wonders',0,s['b1']-1.6,s['b4']-1.0,.7,.8,.25); mus('horror/Welcome to HorrorLand',6,s['b4']-.7,s['c1']-1.8,.75,.5,1.0); mus('horror/Himalayan Atmosphere',30,s['c1']-2.0,s['c3']-.4,.95,1.2,.8)
mus('horror/SCP-x2x (Unseen Presence)',60,s['c3']-.2,s['c5']-.2,1.05,.8,.8); mus('horror/Welcome to HorrorLand',50,s['c5']-.3,s['d1']-1.2,.7,.6,.8); mus('horror/Incantation',30,s['d1']-1.4,s['d4']-.4,.85,1.0,.8)
mus('horror/This House',20,s['d4']-.6,KN-.1,.75,.8,.05); mus('horror/Static Motion',50,KN+2.6,s['d7']-.4,1.1,.6,.6); mus('horror/Night of Chaos',40,s['d7']-.5,s['e2']-.2,1.05,.8,.1); mus('horror/SCP-x1x (Gateway to Hell)',10,s['e2']-.3,s['e4']-.3,1.2,.05,.6); mus('horror/Unseen Horrors',60,s['e4']-.4,s['f1']-.6,1.15,.5,.5)
mus('sb/MemoriesOfStone',40,s['f1']-.6,s['f3']-.4,.9,1.0,1.0); mus('sb/HymnToTheDawn',10,s['f3']-.6,s['f5']-.1,1.05,1.0,.05); mus('horror/SCP-x4x (Mind Leech)',30,s['f5']-.05,s['f6']-.2,1.2,.02,.6); mus('sb/HymnToTheDawn',60,s['f6']-.4,s['g1']-1.6,1.25,.6,2.0)
mus('Hidden Wonders',40,s['g1']-1.8,s['g3']-.3,.65,.8,.8); mus('horror/Vanishing',20,s['g3']-.4,s['h1']-2.0,.95,.8,1.4); mus('sb/sb_childhood',20,s['h1']-2.2,s['h2']-.6,.7,.8,.8); mus('horror/SCP-x3x (I am Not OK)',20,s['h2']-.8,s['h4']-.3,1.0,.8,.3); mus('horror/Gathering Darkness',20,e['h4']+.1,s['h6']-.4,1.05,.1,.8); mus('horror/Ossuary 6 - Air',30,s['h6']-.6,END,1.25,.8,2.2)
# ------- places
amb('drone',0,title-1,-19); amb('clock',.2,s['a3'],-24); amb('snowwind',title-.4,s['b1']-1.4,-20); amb('birds',s['b1']-1.6,s['b4']-1.1,-25); amb('snowwind',s['b1']-1.5,s['c1']-1.6,-25); amb('snowwind',s['c1']-1.9,e['c1']+.5,-17); amb('snowwind',e['c1']+.3,s['f8'],-27); amb('clock',e['c1']+.4,s['d4']-.4,-25)
amb('drone',s['c3'],s['d4'],-21); amb('drone',s['d5'],s['f3'],-18); amb('murmur40',fr0('d7',.4),s['f5']-.1,-19); amb('murmur40',s['f5']+.8,s['f7']+1.0,-15); amb('birds',s['g1']-2.6,s['g4']-.4,-24); amb('crickets',s['h1']-2.4,END-2,-28); amb('clock',s['h1']-2.2,s['h3']-.6,-26); amb('drone',s['h2'],END,-20)
# ------- moments
fx('pageslow',.3,-13); fx('heartbeat',1.0,-17); fx('attar',s['a2']-1.4,-19); fx('suck',s['a3']-1.2,-17); fx('knock3',e['a3']+.04,-8); fx('doorrattle',e['a3']+.1,-15); fx('pageflip',s['a2']+.2,-19); fx('sting',title-.05,-9); fx('boom',title,-9); fx('templebell',title+1.2,-22)
fx('step',s['b1']-.8,-18); fx('step',s['b1']-.2,-18); fx('pin' if 0 else 'tick',fr0('b2',.74),-13); fx('lock',s['b3']+1.0,-13); fx('attar',s['b4']-1.7,-14); fx('stab',s['b4']-.18,-12); fx('low',s['b4']-.1,-14); fx('cloth',s['b7']-.9,-18); fx('attar',s['b7']+1.6,-16)
fx('creak',e['c1']+.4,-11,-.3); fx('step',e['c1']+1.4,-15); fx('step',e['c1']+2.0,-15); fx('attar',s['c2']-1.6,-17); fx('pageslow',s['c3']-1.2,-14); fx('pen',s['c3']+.3,-19); fx('suck',s['c3']+1.6,-15); fx('low',fr0('c3',.36),-12); fx('chill',fr0('c3',.4),-14); fx('heartbeat',e['c3']+.1,-16); fx('low',s['c7']-.4,-16); fx('whisper',e['c7']+.2,-20)
fx('lock',s['d1']+.7,-11); fx('creak',s['d1']+1.4,-10); fx('attar',s['d1']+1.2,-16); fx('low',s['d2']-.4,-16); fx('pageslow',s['d3']+1.2,-13); fx('pageflip',s['d4']-.4,-15); fx('suck',KN-2.6,-15); fx('knock3',KN-.1,-3); fx('boom',KN-.05,-14); fx('heartfast',KN+3.0,-15); fx('whisper',s['d5']-.6,-18,-.3); fx('pageslow',s['d6']-.9,-13); fx('stab',e['d6']+.12,-9); fx('creak',e['d6']+.7,-13); fx('attar',e['d6']+.4,-14); fx('low',s['d7']-1.4,-13)
fx('snowwind',s['e1']-.8,-17); fx('stab',fr0('e1',.32),-10); fx('low',fr0('e1',.6),-14); fx('pageflip',fr0('e1',.86),-13); fx('doorrattle',s['e2']-.1,-6); fx('doorrattle',fr0('e2',.55),-5); fx('palm',e['e2']+.4,-13); fx('sting',s['e3']-.25,-10); fx('step',fr0('e3',.55),-12,-.4); fx('step',fr0('e3',.75),-12,.4); fx('heartfast',s['e4']-.3,-15); fx('riser',e['e4']-3.4,-13); fx('step',e['e4']-1.2,-12); fx('step',e['e4']-.4,-11)
fx('suck',s['f1']-1.0,-15); fx('chill',fr0('f1',.5),-16); fx('pageflip',s['f2']+.6,-15); fx('pageflip',s['f2']+1.4,-15); fx('pageflip',s['f2']+2.0,-15); fx('green',s['f3']-.4,-13); fx('ghanti',s['f3']+.2,-16); fx('pageslow',s['f4']-1.0,-14); fx('ghanti',e['f4']+.05,-18); fx('stab',s['f5']-.1,-8); fx('boom',s['f5']-.08,-8); fx('doorrattle',s['f5']+.2,-13); fx('ghanti',s['f6']-.5,-15); fx('ghanti',e['f6']+.1,-15); fx('bookclose40',fr0('f7',.28),-6); fx('longbreath',e['f7']+.7,-14); fx('templebell',s['f8']-2.0,-7)
fx('clink',s['g1']-1.0,-17); fx('low',fr0('g1',.52),-13); fx('heartbeat',e['g1'],-17); fx('low',fr0('g3',.55),-16); fx('pageslow',s['g4']-.6,-14); fx('chill',fr0('g4',.6),-15); fx('pen',s['g5']-1.0,-17); fx('low',e['g5']+.05,-13); fx('stab',e['g5']+.1,-14)
fx('attar',s['h2']-1.2,-13); fx('low',s['h2']+.8,-16); fx('cardfall',s['h3']-.1,-11); fx('suck',s['h4']-1.7,-14); fx('stamp',fr0('h4',.62),-6); fx('sting',e['h4']+.12,-9); fx('whisper',e['h4']+.4,-17,.4); fx('heartfast',e['h4']+.9,-16); fx('pageslow',s['h5']-.8,-13); fx('pageslow',s['h6']-1.4,-13); fx('low',s['h6']-.4,-16); fx('pen',e['h6']+1.3,-9); fx('chill',e['h6']+3.0,-13); fx('boom',e['h6']+3.1,-11); fx('attar',e['h6']+3.4,-13); fx('whisper',e['h6']+4.2,-19)
# ------- mix: score and effects step back whenever somebody speaks
m=np.abs(V).max(1); k=int(.02*S); env=np.sqrt(np.convolve(m**2,np.ones(k)/k,'same'))[::480]; g=np.ones(len(env)); y=0.
for i,v in enumerate(env): z=min(1,v/.03); y=y+(z-y)*(.4 if z>y else .035); g[i]=y
g=np.interp(np.arange(len(m)),np.arange(len(g))*480,g)[:,None]; X=V*1.28+B*.80*(1-.66*g)+F*1.05*(1-.56*g); X=X[:int(END*S)]; X/=max(1e-6,np.abs(X).max()); pk=.98; X=np.tanh(X*1.05)/np.tanh(1.05)*pk
f=wave.open(P+'/build/raw.wav','wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(S); f.writeframes((np.clip(X,-1,1)*32767).astype('<i2').tobytes()); f.close()
# one fixed gain to -14 LUFS and a soft ceiling: silence stays silent, a scare stays loud
import re; r=subprocess.run(['ffmpeg','-hide_banner','-i',P+'/build/raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); gain=-14.0-I
for _ in range(2):
    subprocess.run(['ffmpeg','-y','-v','error','-i',P+'/build/raw.wav','-af',f'volume={gain:.2f}dB,alimiter=limit=0.82:attack=4:release=90:level=false','-ar','48000',P+'/build/drama.wav'],check=True); r=subprocess.run(['ffmpeg','-hide_banner','-i',P+'/build/drama.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; I2=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); gain+=-14.0-I2
print('raw',I,'final',I2,'LRA',re.findall(r'LRA:\s+([\d.]+) LU',r)[-1],'peak',re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1]); print('drama',round(END/60,2),'min',len(Q),'lines')
