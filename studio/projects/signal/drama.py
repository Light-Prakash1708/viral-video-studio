"""lay the dialogue on a timeline, treat each voice for where it is, and mix it with score and effects. writes build/lines.json (used by the animation) and build/drama.wav"""
import json,subprocess,wave,sys,os,numpy as np; sys.path.insert(0,'audio')
from dsp import lp,hp
S=48000; P='projects/signal'; M='/root/media/musicdl/'
def rd(f,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32); return x.copy() if ch==1 else x.reshape(-1,2).copy()
L=[]
for l in open(P+'/script.txt'):
    if l.startswith('#') or '||' not in l: continue
    a,d=[x.strip() for x in l.split('||')]; i,w,n=[x.strip() for x in (a+'||').split('|')[:3]]; L.append((i,w,d,d))
# silence before each line: this is where the fear lives
G=dict(a1=1.1,a2=.35,a3=1.1,a4=.7,a5=1.3,b1=8.6,b2=1.0,b3=.9,b4=.5,b5=.7,b6=1.6,b7=.8,b8=.8,b9=.5,b10=1.1,c1=5.0,c2=.4,c3=.7,c4=2.6,c5=2.0,c6=.9,c7=1.0,c8=1.6,d1=4.6,d2=1.6,d3=3.4,d4=1.4,e1=3.0,e2=1.8,e3=1.2,e4=1.2,e5=1.3,e6=1.5,e7=1.0,e8=1.0,f1=3.6,f2=.5,f3=.7,f4=1.0,f5=.9,f6=1.4,f7=1.5,f8=.9,f9=2.8,g1=4.2,g2=1.0,g3=2.0,h1=5.4,h2=1.1,h3=1.6,h4=1.3,h5=1.1,h6=1.6,h7=1.9,h8=1.9,h9=.9,h10=1.4,h11=2.2,i1=3.4,i2=1.6,j1=5.2,j2=.6,j3=.8,j4=1.0,j5=1.6,j6=.7,j7=1.9)
def conv(x,d,w,damp=4000,seed=3): n=int(d*S); ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/S/(d/5)); ir=lp(ir,damp); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; F=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*w
def voice(i,w,x):
    near=lambda x,k=.8:np.concatenate([x+lp(x,250)*k+hp(x,4400)*.3,np.zeros(100)])
    if w=='shawl' or i=='f7': return near(x,.95)                                                      # no room at all: right in the ear
    if i=='f3': return conv(near(x,1.1),2.6,.35,2600)*1.1
    if i=='j5': return conv(hp(lp(x,3400),200),2.6,.8,2600)*1.05                                      # from the far end of the platform
    if w in('new','master') or (w=='old' and i[0]=='j'): return conv(x,1.5,.10,4200)
    if w=='old' and i[0]=='h' and i in('h2','h4','h6','h9'): return conv(x,.5,.2,3600)               # said aloud in the coach
    if w=='old': return np.concatenate([x+lp(x,230)*.22,np.zeros(100)])
    if i in('d2','d4','f6','f8'): return conv(x,.4,.24,3200)                                          # inside the wooden van
    if i[0] in 'aef': return conv(x,1.7,.16,2600)                                                     # the forest gives it back
    return conv(x,.55,.16,4200)
t=0.; Q=[]
for i,w,d,r in L:
    x=rd(f'{P}/vo/{i}.wav'); t+=G[i]; Q.append(dict(id=i,who=w,start=round(t,3),end=round(t+len(x)/S,3),hi=d,cap=d.replace(' | ',' '))); t+=len(x)/S
END=t+10.5; json.dump(dict(end=END,lines=Q),open(P+'/build/lines.json','w'),ensure_ascii=False,indent=0); T0={q['id']:q['start'] for q in Q}; T1={q['id']:q['end'] for q in Q}
V=np.zeros((int(END*S)+S*4,2)); B=np.zeros_like(V); F=np.zeros_like(V)
PAN=dict(old=0,young=.08,bahadur=-.2,orderly=.24,driver=-.24,new=.28,master=.5,shawl=-.1)
def put(D,x,t,g=1.,pan=0.):
    a=int(max(0,t)*S); x=x if x.ndim==2 else np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414; n=min(len(x),len(D)-a); D[a:a+n]+=x[:n]*g
for q in Q: pan=0 if q['id'] in('f3','f7','h10') else PAN.get(q['who'],0); put(V,voice(q['id'],q['who'],rd(f"{P}/vo/{q['id']}.wav").astype(float)),q['start'],1.,pan)
db=lambda v:10**(v/20); C={}
def fx(n,t,g=-14,pan=0.):
    if n not in C: C[n]=rd(f'{P}/sfx/{n}.wav').astype(float)
    put(F,C[n],t,db(g),pan)
def amb(n,a,b,g,D=None):
    x=rd(f'{P}/sfx/{n}.wav').astype(float); L0=len(x)/S; t=a
    while t<b-1: y=x[:int(min(len(x),(b-t+.8)*S))].copy(); k=min(len(y),int(.8*S)); y[-k:]*=np.linspace(1,0,k); put(F if D is None else D,y,t,db(g)); t+=L0-2.2
def mus(f,src,a,b,lv=1.,fi=1.2,fo=1.6):
    x=rd(M+f+'.mp3',2); y=x[int(src*S):int((src+b-a+fo*.5)*S)].astype(float); n=len(y); z=y[np.abs(y).max(1)>.002]; y*=.085*lv/np.sqrt((z**2).mean()); tt=np.arange(n)/S; y*=(np.clip(tt/fi,0,1)*np.clip((n/S-tt)/fo,0,1))[:,None]; put(B,y,a)
s,e=T0,T1; title=e['a5']+1.0
# ------- score: something under every scene, and silence only on purpose
mus('horror/Gathering Darkness',6,0,s['a2']-.05,1.0,.4,.1); mus('horror/Oppressive Gloom',20,s['a2']-.1,s['a5']-.4,1.15,.1,.5); mus('sb/sb_iwalkwithghosts',30,s['a5']-.3,s['b1']-2.2,1.25,.6,1.6)
mus('sb/sb_childhood',0,s['b1']-2.4,s['b5']-.4,.75,1.2,.8); mus('horror/Himalayan Atmosphere',10,s['b5']-.6,s['c1']-3.4,.95,1.0,1.4)
mus('horror/This House',4,s['c1']-3.6,e['c3']+.8,.85,1.0,.8); mus('sb/sb_whatwedontsay',0,s['c4']-1.6,s['d1']-2.6,.95,1.2,1.4)
mus('horror/ShadowsAndDust',8,s['d1']-3.0,s['d3']-2.9,.85,1.2,.25); mus('horror/SCP-x2x (Unseen Presence)',30,s['d3']+.4,s['e1']-1.0,.95,1.4,1.0)
mus('horror/Incantation',12,s['e1']-1.4,s['e4']-.6,.85,1.0,1.0); mus('horror/Satiate - only strings',4,s['e4']-.8,s['e5']-.1,.95,.8,.1); mus('horror/SCP-x4x (Mind Leech)',10,s['e5']+1.3,e['e8']+.4,1.1,.6,.05)
mus('horror/Drums of the Deep',14,s['f1']-2.2,s['f3']-.2,1.4,.3,.05); mus('horror/sb_nightfall',20,s['f4']-.5,s['f5']+3.2,1.0,.7,.6); mus('horror/Oppressive Gloom',60,s['f5']+3.0,s['f6']-.4,1.15,.4,.8); mus('sb/sb_thistooshallpass',10,s['f6']-.6,e['f6']+.5,.85,.6,.4); mus('horror/SCP-x1x (Gateway to Hell)',50,s['f7']-.9,s['f9']-2.0,1.1,.8,.1); mus('sb/MemoriesOfStone',0,s['f9']-1.4,s['g1']-1.6,1.05,1.0,1.4)
mus('horror/This House',60,s['g1']-2.6,s['g3']-.2,.85,1.0,.3); mus('horror/Static Motion',30,s['g3']+.6,s['h1']-3.2,1.15,.3,1.0)
mus('horror/sb_signaltonoise',6,s['h1']-3.6,s['h2']-.4,.95,1.2,1.0); mus('horror/Myst on the Moor',30,s['h2']-.6,s['h6']-.4,.85,.8,.8); mus('horror/Unseen Horrors',40,s['h6']-.4,s['h7']-1.6,1.0,.5,.05); mus('horror/SCP-x3x (I am Not OK)',40,e['h7']+.2,s['h10']-.6,1.1,.2,.1); mus('horror/sb_theoldones',30,s['h11']-1.6,s['i1']-2.6,1.05,.8,.2)
mus('horror/sb_decoherence',20,s['i1']-1.4,s['i2']-.2,1.1,.8,.6); mus('sb/sb_beyondthesewalls',30,s['i2']-.4,s['j1']-2.0,1.2,1.0,2.0)
mus('sb/AKindOfHope',0,s['j1']-3.4,s['j5']-.4,.85,1.6,1.0); mus('horror/Vanishing',10,s['j5']-.2,s['j7']-.9,.9,.6,.3); mus('sb/sb_hiraeth',2,e['j7']+1.3,END,1.45,1.6,3.0)
# ------- places
amb('wheels',s['a4']-.6,title+1.2,-20); amb('wind',0,title,-25); amb('crickets',0,s['b1']-4,-30); amb('rain',s['b1']-4.6,s['c1']-3.6,-22); amb('forestbreath',s['b5']-.2,s['b7'],-19); amb('rain',s['c1']-4.0,e['c3']+1.2,-19); amb('night',s['c1']-4.0,s['c4']-1.5,-27)
amb('birds',s['c4']-2.2,s['c5']-.6,-26); amb('crickets',s['c5']-1.6,s['d1']-2.6,-27); amb('wheels',s['d1']-3.6,s['d3']-2.75,-15); amb('forestbreath',s['d1']+4.2,s['d2']+1.5,-13); amb('crickets',s['d3']+2.2,s['e7']+1,-24); amb('wind',s['e1']-2,s['f1'],-24); amb('drone',s['d3'],s['f3'],-20)
amb('wheels',s['f3']+1.0,s['g1']-2.6,-17); amb('wind',s['f1']-2.6,s['g1']-2.6,-22); amb('birds',s['g1']-3.0,s['g3'],-24); amb('drone',s['g2'],s['h1']-3,-20); amb('local',s['h1']-4.6,s['i1']-2.9,-18); amb('drone',s['h2'],s['i1'],-21); amb('wind',s['i1']-2.4,s['j1']-3,-21); amb('wind',s['j1']-3.6,END,-26); amb('crickets',s['i1']-1.5,s['j1']-3,-28)
# ------- moments
fx('whistlefar',.15,-15,.3); fx('heartbeat',s['a1']+3.0,-17); fx('stab',s['a2']-.12,-15); fx('stonerun',s['a2']-.3,-16); fx('stonerun',s['a3']-.6,-22); fx('grass',s['a3']+3.6,-15,.5); fx('low',s['a3']+3.4,-16); fx('breath',s['a4']-.6,-16); fx('suck',s['a5']-2.2,-16); fx('lampsqueak',s['a5']+4.2,-15); fx('chill',s['a5']+4.4,-17); fx('riser',e['a5']-3.0,-17); fx('sting',title-.05,-9); fx('boom',title,-9); fx('whistlefar',title+.6,-13,-.3); fx('lampsqueak',title+1.6,-18)
fx('step',s['b2']-.8,-18); fx('step',s['b2']-.3,-18); fx('thund',s['b5']+1.4,-22); fx('growl',e['b5']+.1,-22,.6); fx('low',s['b6']-.4,-20); fx('low',s['b10']-.6,-17); fx('chill',e['b10']+.1,-19); fx('whistlefar',e['b10']+.6,-19,.4)
fx('thund',s['c1']-3.8,-18); fx('knockdoor',s['c1']-2.0,-9,.2); fx('knockdoor',s['c1']-.7,-8,.2); fx('low',e['c2']+.1,-17); fx('suck',s['c3']-.6,-21); fx('cloth',s['c4']-1.3,-15); fx('drop' if os.path.exists(P+'/sfx/drop.wav') else 'tick',s['c4']+2.6,-18); fx('low',s['c7']+3.0,-18); fx('lampsqueak',s['c8']+1.6,-19); fx('match',e['c8']+.35,-21)
fx('depart',s['d1']-4.2,-11); fx('whistle',s['d1']-3.6,-17,.2); fx('brake',s['d3']-4.7,-19); fx('stop',s['d3']-2.75,-13); fx('suck',s['d4']-1.7,-19); fx('heartbeat',s['d4']-.5,-15); fx('lampsqueak',e['d3']+.2,-21)
fx('step',s['e2']+3.2,-15); [fx('stone%d'%(k%3),s['e3']-.1+k*(e['e3']-s['e3']-.5)/3.4,-13,(-.2,.2)[k%2]) for k in range(4)]; fx('chill',s['e4']-.3,-18); fx('green',s['e4']+1.2,-19); fx('suck',s['e5']-1.6,-18); fx('low',s['e5']+1.9,-13); fx('heartbeat',s['e5']+2.4,-14)
[fx('stone%d'%(k%3),s['e6']+.1+k*1.2,-13,(-.2,.2)[k%2]) for k in range(2)]; [fx('stone%d'%(k%3),s['e7']+.2+k*.34,-15) for k in range(3)]; fx('grass',s['e7']+1.4,-15,.6); fx('growl',e['e7']-.4,-17,.6); fx('heartfast',s['e8']-1.0,-16); fx('riser',e['e8']-2.4,-15)
fx('whistle',e['e8']+.35,-6); fx('depart',e['e8']+1.8,-9); fx('sting',e['e8']+.33,-12); fx('stonerun',s['f1']+.1,-13); fx('breath',s['f1']+2.4,-15); fx('stonerun',s['f2']-.2,-14); fx('grass',s['f2']+1.4,-10,.4); fx('growl',s['f2']+2.6,-10,.3); fx('stab',s['f3']-.12,-9); fx('boom',s['f3']-.1,-9); fx('chill',s['f4']+2.6,-15); fx('chill',s['f4']+6.4,-14)
fx('cloth',s['f5']+.6,-14); fx('step',s['f5']+1.9,-11); fx('growl',s['f5']+6.6,-11); fx('low',s['f5']+6.4,-12); fx('grass',s['f5']+5.6,-18,.3); fx('lampsqueak',s['f6']-.6,-17); fx('breath',s['f6']+.2,-20); fx('suck',s['f7']-1.5,-14); fx('whisper',s['f7']-1.0,-19,-.4); fx('sting',s['f8']-.35,-13); fx('rev' if 0 else 'cloth',e['f8']+.3,-15); fx('lampsqueak',s['f9']-1.9,-11); fx('lampsqueak',s['f9']+2.2,-14); fx('chill',e['f9']-.2,-17)
fx('whistlefar',s['g1']-3.4,-16); fx('low',s['g2']+.9,-14); fx('drop' if os.path.exists(P+'/sfx/drop.wav') else 'tick',s['g2']+1.9,-14); fx('suck',s['g3']-1.9,-17); fx('stab',e['g3']+.1,-12); fx('match',e['g3']+1.1,-13,-.4); fx('whisper',e['g3']+1.6,-18,-.4)
fx('static',s['h1']+13.2,-22); fx('low',s['h2']-.8,-18); fx('cloth',s['h3']+1.4,-20); fx('static',s['h4']-1.0,-21); fx('cloth',s['h5']-.4,-17); fx('low',s['h5']+2.6,-18); fx('suck',s['h7']-1.7,-14); fx('heartbeat',s['h8']-1.6,-14); fx('static',s['h8']-1.4,-18); fx('suck',s['h10']-1.4,-13); fx('sting',e['h10']+.12,-8); fx('boom',e['h10']+.12,-10); fx('collapse',s['h11']+.5,-10); fx('cloth',s['h11']+1.2,-15); fx('chill',e['h11']-1.6,-16)
fx('brake',s['i1']-4.2,-9); fx('stop',s['i1']+.7,-10); fx('lampsqueak',s['i1']+4.6,-11); fx('sting',e['i1']-.75,-13); fx('rail',s['i2']+.2,-14,-.3); fx('low',s['i2']+.6,-15); fx('chill',s['i2']+7.4,-17); fx('whistlefar',e['i2']+.5,-14)
fx('bell' if 0 else 'whistlefar',s['j1']-4.2,-18,.5); fx('match',s['j4']-.6,-22); fx('step',s['j5']-.8,-22,.6); fx('step',s['j5']-.2,-21,.6); fx('suck',s['j7']-1.8,-17); fx('low',s['j7']-.3,-16); fx('boom',e['j7']+.2,-12); fx('chill',e['j7']+1.2,-14); fx('match',e['j7']+2.4,-13); fx('lampsqueak',e['j7']+5.4,-15); fx('whistlefar',e['j7']+6.2,-13,.3)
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
