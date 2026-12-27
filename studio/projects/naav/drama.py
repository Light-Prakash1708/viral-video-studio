"""lay the dialogue on a timeline, treat each voice for where it is, and mix it with score and effects. writes build/lines.json (used by the animation) and build/drama.wav"""
import json,subprocess,wave,sys,os,numpy as np; sys.path.insert(0,'audio')
from dsp import lp,hp
S=48000; P='projects/naav'; M='/root/media/musicdl/'
def rd(f,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32); return x.copy() if ch==1 else x.reshape(-1,2).copy()
L=[]
for l in open(P+'/script.txt'):
    if l.startswith('#') or '||' not in l: continue
    a,d,r=[x.strip() for x in l.split('||')]; i,w,n=[x.strip() for x in a.split('|')]; L.append((i,w,d,r))
# silence before each line: this is where the fear lives
G=dict(a1=2.4,a2=1.4,a3=3.4,b1=8.4,b2=1.0,b3=.8,b4=1.0,b5=1.2,b6=1.8,b7=1.6,c1=3.6,c2=1.0,c3=1.2,c4=1.4,c5=1.6,d1=4.6,d2=2.4,d3=1.6,d4=2.6,d5=1.6,d6=1.6,d7=4.6,d8=1.8,d9=3.0,e1=5.0,e2=1.2,e3=1.1,e4=1.6,e5=1.6,e6=1.4,e7=1.4,f1=4.6,f2=2.4,f3=1.6,f4=1.6,f5=1.4,f6=2.0,f7=4.4,g1=5.0,g2=1.2,g3=1.0,g4=2.0,g5=2.6,g6=5.2,g7=2.6,h1=5.6,h2=2.4,h3=4.2,h4=2.2,h5=4.4)
def conv(x,d,w,damp=4000,seed=3): n=int(d*S); ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/S/(d/5)); ir=lp(ir,damp); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; F=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*w
def voice(i,w,x):
    near=lambda x,k=.5:np.concatenate([x+lp(x,240)*k+hp(x,4600)*.2,np.zeros(100)])
    if i in('d5','d6','a2','g5'): return near(x,.7)                                                   # right beside us
    if w=='hira' and i not in('b5','c4','e2','e6','f3','g3'): return near(x,.3)
    if i[0]=='c' or i[0]=='f': return conv(x,.5,.16,3400)                                             # the hut
    if i[0]=='b': return conv(x,.9,.12,3600)
    if i[0]=='e': return conv(x,.7,.10,4200)
    return conv(x,1.5,.12,3000)                                                                       # over water
t=0.; Q=[]
for i,w,d,r in L:
    x=rd(f'{P}/vo/{i}.wav'); t+=G[i]; Q.append(dict(id=i,who=w,start=round(t,3),end=round(t+len(x)/S,3),hi=d,cap=r)); t+=len(x)/S
END=t+8.5; json.dump(dict(end=END,lines=Q),open(P+'/build/lines.json','w'),ensure_ascii=False,indent=0); T0={q['id']:q['start'] for q in Q}; T1={q['id']:q['end'] for q in Q}
V=np.zeros((int(END*S)+S*4,2)); B=np.zeros_like(V); F=np.zeros_like(V)
PAN=dict(hira=0,shyam=-.2,moti=.22,mastr=.35,janki=.2,chhotu=-.15)
def put(D,x,t,g=1.,pan=0.):
    a=int(max(0,t)*S); x=x if x.ndim==2 else np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414; n=min(len(x),len(D)-a); D[a:a+n]+=x[:n]*g
for q in Q: pan=PAN.get(q['who'],0); put(V,voice(q['id'],q['who'],rd(f"{P}/vo/{q['id']}.wav").astype(float)),q['start'],1.,pan)
db=lambda v:10**(v/20); C={}
def fx(n,t,g=-14,pan=0.):
    if n not in C: C[n]=rd(f'{P}/sfx/{n}.wav').astype(float)
    put(F,C[n],t,db(g),pan)
def amb(n,a,b,g,D=None):
    x=rd(f'{P}/sfx/{n}.wav').astype(float); L0=len(x)/S; t=a
    while t<b-1: y=x[:int(min(len(x),(b-t+.8)*S))].copy(); k=min(len(y),int(.8*S)); y[-k:]*=np.linspace(1,0,k); put(F if D is None else D,y,t,db(g)); t+=L0-2.2
def mus(f,src,a,b,lv=1.,fi=1.2,fo=1.6):
    x=rd(M+f+'.mp3',2); y=x[int(src*S):int((src+b-a+fo*.5)*S)].astype(float); n=len(y); z=y[np.abs(y).max(1)>.002]; y*=.085*lv/np.sqrt((z**2).mean()); tt=np.arange(n)/S; y*=(np.clip(tt/fi,0,1)*np.clip((n/S-tt)/fo,0,1))[:,None]; put(B,y,a)
s,e=T0,T1; title=e['a3']+.9
# ------- score
mus('horror/Himalayan Atmosphere',4,0,s['a3']-1.6,1.0,.6,.6); mus('horror/SCP-x2x (Unseen Presence)',44,s['a3']-1.9,title+.05,1.1,.3,.05); mus('sb/sb_iwalkwithghosts',30,title+.1,s['b1']-1.4,1.2,.05,1.4)
mus('sb/sb_childhood',0,s['b1']-1.8,s['b4']-.4,.8,1.0,.8); mus('horror/Myst on the Moor',20,s['b4']-.6,s['c1']-1.4,.85,.8,1.2); mus('sb/sb_childhood',42,s['c1']-1.8,s['c4']-.4,.75,1.0,.7); mus('horror/Vanishing',4,s['c4']-.5,s['d1']-2.4,.9,.6,1.2)
mus('horror/Night of Chaos',20,s['d1']-2.6,s['d2']-.2,.8,1.0,.8); mus('horror/Come Play with Me',30,s['d2']-.4,s['d5']-.4,.8,.8,.5); mus('horror/Unseen Horrors',22,e['d5']-1.5,s['d7']-3.4,1.15,.3,.4); mus('horror/SCP-x4x (Mind Leech)',40,s['d7']-.6,s['d9']-2.1,1.1,.6,.05); mus('horror/Oppressive Gloom',10,s['d9']-.2,s['e1']-2.4,1.0,.6,1.4)
mus('horror/Static Motion',20,s['e1']-2.8,s['e4']-.6,.85,1.0,.8); mus('sb/MemoriesOfStone',20,s['e4']-.8,s['f1']-2.0,.95,1.0,1.4); mus('sb/sb_whatwedontsay',20,s['f1']-2.4,s['f5']-.6,.95,1.2,1.0); mus('sb/Unraveling',60,s['f5']-.8,s['f7']-2.0,1.1,1.0,.8); mus('sb/sb_hiraeth',30,s['f7']-1.6,s['g1']-1.8,1.2,1.0,1.6)
mus('horror/Himalayan Atmosphere',60,s['g1']-2.2,s['g4']-.6,.85,1.2,1.0); mus('horror/SCP-x3x (I am Not OK)',30,s['g4']-.6,s['g5']-1.5,.8,.8,.8); mus('sb/sb_thistooshallpass',24,s['g5']-.4,s['h1']-2.6,1.25,1.6,1.8); mus('sb/GoldenHour',38,s['h1']-2.8,s['h3']-1.6,1.0,.8,1.2); mus('sb/sb_hiraeth',2,s['h3']-1.0,s['h5']-1.0,1.05,1.0,1.4); mus('sb/PassageOfTime',30,s['h5']-1.4,END,1.2,1.2,2.6)
# ------- places
amb('water',0,s['c1']-1.6,-19); amb('mistwind',0,s['b1']-3,-26); amb('crickets',0,s['a3'],-31); amb('oars',.8,s['a3']-2.4,-20); amb('birds',s['b1']-2,s['b4'],-27); amb('oars',s['b1']+.5,s['b2']-.6,-23); amb('fire',s['c1']-1.8,s['d1']-2.6,-28); amb('crickets',s['c1']-1.8,s['d1']-2.8,-29)
amb('water',s['d1']-2.8,s['e1']-2.6,-18); amb('mistwind',s['d1']-2.8,s['e1']-2.6,-22); amb('oars',s['d2']-1.2,s['d5']-.8,-18); amb('drone',s['d4'],s['e1']-2,-21); amb('fire',s['e1']-2.8,s['f1']-2.4,-25); amb('crickets',s['e1']-2.8,s['f1']-2.4,-27); amb('rain',s['e4']-.4,s['e6']-.8,-18); amb('fire',s['f1']-2.4,s['f5']-.6,-28); amb('rain',s['f5']-.4,e['f6']+1.6,-15); amb('storm',s['f5']-.4,e['f6']+1.6,-17)
amb('water',s['g1']-2.6,s['h1']-3.4,-19); amb('mistwind',s['g1']-2.6,s['g5'],-23); amb('oars',s['g1']+1,s['g5']-1.2,-19); amb('oars',s['g6']+3.4,s['g7'],-22); amb('water',s['h1']-3.6,s['h3']-2.6,-19); amb('birds',s['h1']-3.6,s['h3']-2.8,-22); amb('crickets',s['h3']-2.6,s['h5']-1,-28); amb('water',s['h5']-2.6,END,-18); amb('oars',s['h5']-1.5,END,-19); amb('mistwind',s['h5']-2.6,END,-25)
# ------- moments
fx('coin',.5,-13); fx('drop',1.5,-15); fx('low',s['a2']-.4,-18); fx('knock3',s['a3']-2.5,-7); fx('suck',e['a3']-.8,-15); fx('sting',title-.05,-10); fx('boom',title,-9); fx('drop',title+2.0,-14); fx('whisper',title+1.0,-20,.5); fx('coin',title+3.4,-15)
[fx('bell',s[k]-.25,-22) for k in('b2','b3','b4')]; fx('low',s['b4']-.4,-17); fx('low',s['b6']-.6,-17); fx('chill',e['b6']+.1,-18); fx('drop',e['b7']+.4,-15)
fx('coins',s['c1']+.4,-14); fx('coins',s['c2']-.4,-16); fx('coin',s['c2']+2.6,-12); fx('coin',s['c4']-.6,-13); fx('drop',s['c4']+3.4,-11); fx('low',s['c5']+.5,-18); fx('drop',e['c5']+.5,-13); fx('chill',e['c5']+.8,-17)
fx('low',s['d1']-2.0,-18); fx('creak',s['d2']+.7,-11); fx('drop',s['d2']+2.4,-15,.4); fx('suck',s['d2']+.2,-18); fx('low',s['d4']+1.6,-18); [fx('tick',s['d5']+k*(e['d5']-s['d5']-1.6)/11,-22) for k in range(11)]; fx('sting',e['d5']-.55,-9); fx('heartbeat',e['d5']+.1,-13); fx('whisper',s['d6']-.4,-19,.4); fx('drop',s['d6']+3.2,-14,.3); fx('cloth',s['d6']+4.4,-19)
fx('knock3',s['d7']-3.2,-5); fx('heartfast',s['d7']-1.4,-17); fx('low',s['d8']-.6,-16); fx('cloth',s['d8']+2.9,-13); fx('suck',e['d8']-1.7,-11); fx('stab',e['d8']+.1,-9); fx('boom',e['d8']+.1,-12); fx('drop',s['d9']-1.2,-12); fx('drop',e['d9']+.5,-11); fx('chill',e['d9']+.4,-16)
fx('clink',s['e1']-1.6,-16); fx('low',s['e1']-.5,-18); fx('chill',e['e1']+.1,-18); fx('thund',s['e4']+1.0,-14); fx('splashbig',s['e4']+3.6,-12); fx('thund',s['e5']-.6,-18); fx('lullaby',s['e5']+1.4,-20,.3); fx('coin',s['e7']+1.6,-17); fx('drop',e['e7']+.5,-14)
fx('coin',s['f1']+2.2,-13); fx('heartbeat',e['f1']-1.5,-16); fx('low',s['f2']-.6,-17); fx('chill',s['f4']+1.0,-19); fx('thund',s['f5']-.4,-9); fx('creak',s['f5']+2.0,-12); fx('splashbig',e['f5']-.2,-9); fx('splashbig',s['f6']+1.2,-13); fx('thund',s['f6']+3.0,-14); fx('breath',e['f6']-.4,-14); fx('suck',e['f6']-.6,-13); fx('heartbeat',s['f7']-1.6,-15); fx('heartbeat',e['f7']+.2,-16); fx('lullaby',e['f7']+.8,-19)
fx('coins',s['g1']+1.4,-18); fx('creak',s['g4']+1.2,-12); fx('drop',s['g4']+2.4,-14); fx('low',s['g4']+.8,-19); fx('heartbeat',s['g5']-1.8,-15); fx('longbreath',e['g5']+.9,-7); fx('chill',e['g5']+3.4,-18); fx('green',e['g5']+1.4,-18); fx('coins',s['g7']+.4,-17); fx('cloth',s['g7']+4.6,-19)
fx('step',s['h1']+3.0,-16); fx('step',s['h1']+3.25,-16); fx('step',s['h1']+3.5,-16); fx('lullaby',s['h2']-1.0,-15); fx('lullaby',e['h2']+.4,-16); fx('coins',s['h3']-1.2,-15); fx('coin',s['h3']+2.6,-10); fx('drop',e['h3']+.6,-11); fx('lullaby',s['h4']+2.6,-19); fx('low',s['h5']+3.4,-17); fx('chill',e['h5']+.3,-16); fx('coin',e['h5']+2.6,-11); fx('drop',e['h5']+3.9,-12); fx('boom',e['h5']+4.6,-14)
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
