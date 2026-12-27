"""lay the dialogue on a timeline, treat each voice for where it is, and mix it with score and effects. writes build/lines.json (used by the animation) and build/drama.wav"""
import json,subprocess,wave,sys,os,numpy as np; sys.path.insert(0,'audio')
from dsp import lp,hp
S=48000; P='projects/khunia'; M='/root/media/musicdl/'
def rd(f,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32); return x.copy() if ch==1 else x.reshape(-1,2).copy()
L=[]
for l in open(P+'/script.txt'):
    if l.startswith('#') or '||' not in l: continue
    a,d,r=[x.strip() for x in l.split('||')]; i,w,n=[x.strip() for x in a.split('|')]; L.append((i,w,d,r))
# silence before each line: this is where the fear lives
G=dict(a1=3.6,a2=.35,a3=.7,a4=1.5,a5=.5,a6=1.0,b1=7.2,b2=.4,b3=.9,b4=1.4,b5=1.0,b6=.9,b7=1.2,b8=1.3,b9=.6,b10=.5,b11=.7,c1=5.2,c2=.5,c3=.3,c4=3.6,c5=.7,d1=4.4,d2=.4,d3=.5,d4=1.8,d5=1.0,e1=3.6,e2=.4,e3=2.2,e4=2.6,e5=1.6,e6=1.2,e7=1.8,e8=2.8,e9=.35,e10=.6,e11=3.4,f1=3.6,f2=3.4,f3=.4,f4=.8,f5=2.4,f6=1.0,f7=.5,f8=.9,g1=4.6,g2=.6,h1=5.0,h2=.7,h3=1.7,h4=1.3,h5=1.0,h6=1.2,h7=4.4,h8=1.8,h9=.8,i1=2.6,i2=.9,i3=1.1,i4=2.2,i5=2.6,i6=3.6,j1=9.5,j2=.9,j3=.8,j4=1.8,j5=2.6,j6=1.3,k1=7.0)
def conv(x,d,w,damp=4000,seed=3): n=int(d*S); ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/S/(d/5)); ir=lp(ir,damp); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; F=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*w
def voice(i,w,x):
    if w=='shawl': return np.concatenate([x+lp(x,240)*.9+hp(x,4200)*.35,np.zeros(100)])*1.02     # no room at all: right in the ear
    if i=='f2': return conv(lp(hp(x,180),1500),1.4,.5,2200)*1.25                                     # behind the glass
    if i=='f5': return np.concatenate([x+lp(x,260)*.8+hp(x,4800)*.3,np.zeros(100)])*1.05            # not behind the glass any more
    if w=='agency': return np.tanh(hp(lp(x,3200),420)*4)*.42
    if i in('i5','i6'): return conv(x,1.8,.17,3600)
    if i=='k1': return conv(x,.5,.22,3800)
    if i[0]=='j': return conv(x,.7,.12,5200)
    return conv(x,.42,.26,3400)                                                                          # inside the car
t=0.; Q=[]
for i,w,d,r in L:
    x=rd(f'{P}/vo/{i}.wav'); t+=G[i]; Q.append(dict(id=i,who=w,start=round(t,3),end=round(t+len(x)/S,3),hi=d,cap=r)); t+=len(x)/S
END=t+7.5; json.dump(dict(end=END,lines=Q),open(P+'/build/lines.json','w'),ensure_ascii=False,indent=0); T0={q['id']:q['start'] for q in Q}; T1={q['id']:q['end'] for q in Q}
V=np.zeros((int(END*S)+S*4,2)); B=np.zeros_like(V); F=np.zeros_like(V)
PAN=dict(tuli=.18,bunty=-.22,papa=-.12,mummy=.14,dadi=.26,rajib=-.05,shawl=0,agency=0)
def put(D,x,t,g=1.,pan=0.):
    a=int(max(0,t)*S); x=x if x.ndim==2 else np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414; n=min(len(x),len(D)-a); D[a:a+n]+=x[:n]*g
for q in Q: pan=.55 if q['id']=='f2' else PAN.get(q['who'],0); put(V,voice(q['id'],q['who'],rd(f"{P}/vo/{q['id']}.wav").astype(float)),q['start'],1.,pan)
db=lambda v:10**(v/20); C={}
def fx(n,t,g=-14,pan=0.):
    if n not in C: C[n]=rd(f'{P}/sfx/{n}.wav').astype(float)
    put(F,C[n],t,db(g),pan)
def amb(n,a,b,g,D=None):
    x=rd(f'{P}/sfx/{n}.wav').astype(float); L0=len(x)/S; t=a
    while t<b-1: y=x[:int(min(len(x),(b-t+.8)*S))].copy(); k=min(len(y),int(.8*S)); y[-k:]*=np.linspace(1,0,k); put(F if D is None else D,y,t,db(g)); t+=L0-2.2
def mus(f,src,a,b,lv=1.,fi=1.2,fo=1.6):
    x=rd(M+f+'.mp3',2); y=x[int(src*S):int((src+b-a+fo*.5)*S)].astype(float); n=len(y); z=y[np.abs(y).max(1)>.002]; y*=.085*lv/np.sqrt((z**2).mean()); tt=np.arange(n)/S; y*=(np.clip(tt/fi,0,1)*np.clip((n/S-tt)/fo,0,1))[:,None]; put(B,y,a)
s,e=T0,T1; title=e['a6']+.7
# ------- score: something under every scene, and silence only on purpose
mus('horror/Ossuary 6 - Air',4,0,title,1.0,.6,.2); mus('horror/SCP-x2x (Unseen Presence)',20,title+.2,s['b1']-.2,1.5,.05,1.6)
mus('Hidden Wonders',0,s['b1']-1.2,s['b4']-.6,.55,.8,1.2); mus('horror/Vanishing',2,s['b4']-.6,s['b8']-.2,.9,.8,.6); mus('horror/Myst on the Moor',6,s['b8']+.2,s['c1']-1.,.8,.8,1.2)
mus('horror/SCP-x3x (I am Not OK)',10,s['c1']-1.6,s['c4']-1.2,1.0,1.,.4); mus('horror/Static Motion',4,s['c4']-.4,s['d1']-.3,.9,.8,.8)
mus('horror/Night of Chaos',8,s['d1']-.8,s['d4']-.8,.9,.8,.3); mus('horror/Unseen Horrors',14,s['d4']-.3,s['e1']-.6,1.1,.4,1.0)
mus('horror/Come Play with Me',0,s['e1']-.4,s['e3']+1.6,.8,.8,.2); mus('horror/SCP-x1x (Gateway to Hell)',30,s['e4']-.4,e['e7']+.5,1.15,.5,.05); mus('horror/Baba Yaga',4,s['e8']-.2,s['e11']+.2,.8,.2,.8); mus('horror/Ossuary 6 - Air',60,s['e11']-.6,s['f2']-.4,1.0,.8,1.)
mus('sb/ADragonsLullaby2023' if os.path.exists(M+'sb/ADragonsLullaby2023.mp3') else 'horror/ADragonsLullaby2023',6,s['f2']-1.6,s['f5']+.3,.9,1.2,1.4); mus('horror/SCP-x4x (Mind Leech)',24,s['f5']-.4,s['f7']-.1,.9,2.6,.8); mus('sb/sb_childhood',0,s['f7']+.4,s['g1']-1.6,.7,.8,1.)
mus('horror/Drums of the Deep',6,s['g1']-1.8,e['g2']+1.6,.95,1.2,1.6); mus('horror/Bent and Broken',10,s['h1']-1.2,s['h6']+.1,1.0,.8,.05)
mus('sb/Unraveling',40,s['h8']-.4,s['i4']-.6,1.0,1.6,.8); mus('sb/sb_hiraeth',2,s['i5']+.4,s['j1']-1.4,1.25,1.4,2.2); mus('sb/sb_childhood',30,s['j5']-.8,e['j6']+1.6,.75,.8,1.2); mus('horror/SCP-x2x (Unseen Presence)',20,e['k1']+.9,END,1.0,1.4,2.5)
# ------- places
amb('engine',0,s['h6']+.3,-17); amb('crickets',0,s['f1'],-30); amb('drone',0,s['b1']-1,-19); amb('drone',s['c1']-2,s['h6'],-20); amb('wind',s['f1']-1.5,s['h6'],-21); amb('river',s['h6']+2.0,s['j1']-2,-21); amb('wind',s['h6']+1.4,s['j1']-3,-24); amb('birds',s['j1']-3.5,s['k1']-2.5,-25); amb('engine',s['k1']-3.2,END,-19); amb('crickets',s['k1']-3.2,END,-28)
# ------- moments
fx('heartbeat',.6,-15); fx('whisper',1.2,-22,-.4); fx('suck',s['a4']-2.7,-15); fx('stab',s['a4']-.1,-15); fx('heartbeat',s['a6']-1.0,-14); fx('sting',title-.05,-7); fx('boom',title,-9); fx('whisper',title+1.4,-19,.5); fx('clock',title+2.2,-24)
fx('static',e['b3']+.05,-20); fx('low',s['b5']-.3,-19); fx('low',s['b6']-.3,-19); fx('low',s['b7']-.3,-17); fx('ghanti',e['b7']+.25,-22); fx('whisper',s['b11']-.2,-23,.5); fx('bell',e['b11']+.4,-20)
fx('static',s['c1']-3.4,-19); fx('suck',s['c1']-2.6,-17); fx('low',s['c1']-.2,-17); fx('rev',s['c2']-.4,-21); fx('suck',e['c3']-.1,-14,-.5); fx('heartbeat',e['c3']+2.3,-15); fx('bowed',s['c4']-.8,-22); fx('low',e['c4']+.05,-20)
fx('clock',s['d1']-2.8,-20); fx('low',s['d1']-1.0,-18); fx('tick',s['d3']+1.0,-12); fx('tick',s['d3']+3.6,-12); fx('low',s['d4']-1.2,-17); fx('heartfast',s['d4']-.1,-18); fx('rev',e['d5']+.1,-19)
fx('heartbeat',s['e1']-1.2,-16); fx('suck',s['e3']-2.6,-14); fx('low',e['e3']+.7,-19); fx('creak',e['e3']+1.0,-22); fx('breath',s['e5']-1.5,-19); fx('heartfast',s['e6']-.4,-18); fx('cloth',s['e9']+1.0,-17)
for q,z in ((2.8,-21),(4.5,-20),(6.0,-19),(7.3,-18),(8.2,-17)): fx('static',s['e7']+q-.05,z); fx('low',s['e7']+q,z+1)
for q in (3.4,5.0,6.5,7.8): fx('heartbeat',s['e7']+q,-19)
fx('breath',e['e7']+.15,-17); fx('drop',e['e7']+1.15,-15,.3); fx('drop',e['e7']+1.75,-18,.3); fx('whisper',e['e7']+2.1,-20,.4);  fx('wind',e['e10']+.3,-16); fx('ghanti',s['e11']-1.4,-20,.5); fx('whisper2',s['e11']-1.2,-18,.6); fx('shawl',s['e11']-.9,-18,.5)
fx('low',s['f1']-.6,-18); fx('tap',s['f2']-2.6,-20,.4); fx('tap',s['f2']+1.6,-22,.5); fx('low',s['f5']-1.8,-18); fx('heartbeat',s['f5']+.6,-19); fx('heartbeat',s['f5']+2.2,-18); fx('bowed',e['f5']-2.2,-20); fx('low',e['f5']+.0,-16); fx('whisper',s['f7']+.4,-24,-.6); fx('whisper',s['f7']+2.2,-24,-.6); fx('whisper',e['f8']+.4,-21,-.4)
fx('low',s['g1']-1.2,-18); fx('heartbeat',e['g2']+.3,-18); fx('heartbeat',e['g2']+1.7,-17); fx('low',e['g2']+1.9,-16); fx('whisper',e['g2']+2.2,-19,-.5); fx('whisper2',e['g2']+3.0,-19,.5); fx('breath',e['g2']+3.2,-19)
fx('rail',s['h1']-3.4,-20,-.5); fx('creak',s['h1']-1.6,-19); fx('rail',s['h3']-1.4,-21,-.4); fx('low',s['h4']-.6,-15); fx('whisper',s['h4']-.2,-20); fx('riser',s['h6']-3.9,-13); fx('screech',s['h6']+.42,-7); fx('stop',s['h6']+2.1,-7); fx('boom',s['h6']+2.1,-12); fx('heartbeat',s['h7']-1.6,-15); fx('heartbeat',e['h7']+.3,-17); fx('step',s['h7']-.7,-15); fx('green',s['h9']-.3,-20)
fx('low',e['i4']+.6,-17); fx('suck',s['i5']-2.5,-16); fx('boom',e['i5']+.15,-13); fx('creak',s['i6']-2.2,-18); fx('step',s['i6']-1.2,-17); fx('step',s['i6']-.6,-18); fx('shawl',e['i6']+.3,-19); fx('green',e['i6']+1.2,-15); fx('rail',e['i6']+1.6,-20); fx('rev',e['i6']+2.2,-20)
fx('ring',s['j1']-2.5,-15); fx('low',e['j3']+.4,-17); fx('bowed',s['j4']-.6,-22); fx('low',e['j4']+.25,-19); fx('green',e['j5']+.1,-20); fx('static',s['k1']-3.0,-19); fx('whisper',s['k1']-2.0,-21); fx('low',e['k1']-.6,-17); fx('drop',s['k1']+.9,-18); fx('drop',s['k1']+1.6,-19); amb('water',s['k1']+1.1,e['k1']+2.6,-13); fx('breath',e['k1']+.5,-21)
fx('low',s['c3']+1.45,-17); fx('suck',s['c3']+.6,-21); fx('cloth',e['f8']+.45,-15); fx('low',e['f8']+.1,-18); fx('step',s['j5']-1.0,-26)
# the broken bridge: stones, the fall, the river closing over the car
fx('stonerun',s['h6']+2.2,-15,.35); fx('stone0',s['h6']+3.1,-14,.4); fx('stone1',s['h7']-1.2,-17,.2); fx('creak',s['h7']-1.0,-20,.5); fx('stonerun',s['h7']+1.6,-17); fx('stone2',s['h7']+2.4,-20); fx('stone0',s['h7']+3.0,-23)
fx('rev',e['i5']-1.9,-15); fx('screech',e['i5']-1.25,-19); fx('splashbig',e['i5']+.12,-11); amb('water',e['i5']+.3,s['i6']-.9,-17); fx('low',e['i5']+1.3,-14); fx('whisper',e['i5']+1.4,-19)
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
