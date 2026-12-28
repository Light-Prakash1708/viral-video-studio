# the Short's sound: narrator and child, one climbing piece of music, and an effect for everything that moves. ends in silence, on purpose
import json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
S=48000; R0='/root/growkaz-stickman-studio/projects/'; P=R0+'pshort/'; J=json.load(open(P+'build/pw.json')); END=J['end']; L={q['id']:q for q in J['lines']}; st=lambda i:L[i]['start']; en=lambda i:L[i]['end']
def wd(i,w,n=0):
    q=[x for x in L[i]['words'] if ''.join(c for c in x[0].lower() if c.isalpha()).startswith(w)]; return q[min(n,len(q)-1)][1]
C={}
def rd(p):
    if p not in C: C[p]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
    return C[p]
N=int(END*S); V=np.zeros((N,2)); M=np.zeros((N,2)); F=np.zeros((N,2)); flt=lambda x,f,b:sosfilt(butter(2,f,b,fs=S,output='sos'),x,axis=0); rng=np.random.default_rng(4)
v=rd(P+'input/vo.wav')[:N]; v=flt(v,80,'high'); ir=np.exp(-np.arange(int(1.1*S))/S*5.2)[:,None]*rng.normal(size=(int(1.1*S),2)); ir=flt(ir,3200,'low'); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(v[:,c],ir[:,c])[:N] for c in (0,1)],1); V[:len(v)]=v; V+=w[:N]*.16
def add(n,t,db,a=0,b=None,fi=.02,fo=.2,pan=0,D=None,sp=1.):
    f=n if n[0]=='/' else R0+('darshan/sfx/' if '/' not in n else '')+n+'.wav'; q=rd(f)[int(a*S):int(b*S) if b else None].copy()
    if sp!=1: k=int(len(q)/sp); q=np.stack([np.interp(np.linspace(0,len(q)-1,k),np.arange(len(q)),q[:,c]) for c in (0,1)],1)
    m=len(q); e=np.ones(m); i,o=max(1,int(fi*S)),max(1,int(fo*S)); e[:i]=np.linspace(0,1,i); e[-o:]*=np.linspace(1,0,o); r=np.sqrt((q[np.abs(q).max(1)>.004]**2).mean()+1e-9); q*=e[:,None]*(10**(db/20)*.1/r); q[:,0]*=1-max(0,pan)*.7; q[:,1]*=1+min(0,pan)*.7; j=int(t*S); D=F if D is None else D; m=min(m,N-j); D[j:j+m]+=q[:m]
T=wd('n1','turn'); C1=en('c1'); CUT=en('n9')+.42
# music
SB='/root/media/musicdl/sb/'; add(SB+'PassageOfTime.mp3',0,2.5,133,133+CUT,.8,.05,D=M); add(SB+'sb_hiraeth.mp3',CUT+.55,-7,0,3.1,.5,.9,D=M)
# 1-2 river, her, smoke
add('river',0,-13,0,6.4,.3,.8); add('naav/sfx/lullaby',.2,-9,0,3.6,.4,1.8,.3); add('shimmer',T-.1,-8,fo=.8,pan=.3); add('wind',T,-7,2,5.4,.4,1.0); add('breath',T+1.0,-8,0,1.1,fo=.4,pan=-.3); add('swell',C1-.45,-2); add('wind',C1-.3,-3,6,8.4,.3,.9)
# 3 ages rushing past
for k in range(6): add('fire',C1+.5+k*.72,-13,0,.8,.1,.3,(-.5,.5)[k%2])
for k in range(5): add('cloth',C1+.45+k*.5,-9,pan=(-.5,.5)[k%2])
add('tabla',C1+.6,-12,0,3.6,.1,.6)
# 4 atoms: gather, burst, wings
a=st('n3'); add('glow',a-.1,-5); add('shimmer',a+.1,-6,fo=.6); add('bloom',wd('n3','atoms',1)-.1,-3); add('dust',wd('n3','atoms',1),-7); w0=wd('n3','they')+.5
for k in range(6): add('cloth',w0+k*.42,-7+(-k*.8),0,.32,.01,.12,.1,sp=1.25)
# 5 the wave
a=st('n4'); add('sea',a-.4,-6,0,5.2,.8,1.2); add('swell',a+.6,-3); add('splash',wd('n4','home')-.1,-6); add('drop',en('n4')+.05,-8)
# 6 he laughs, he blows, he stops
a=st('n5'); add('/root/growkaz-stickman-studio/projects/darshan/el/laugh.mp3',a-1.0,-1,0,1.5,.02,.5); add('anklets',a-.9,-13,0,2.2); add('breath',wd('n5','ash')-.15,-3,0,1.0,fo=.5); add('wind',wd('n5','ash'),-8,3,5,.1,.8); add('low',wd('n5','and')-.2,-7)
# 7 the seed, the doors
a=st('n6'); add('low',a-.2,-7); add('glow',a+.5,-4); add('bell',wd('n6','mustard'),-9); D0=wd('n6','from')-.25
for k in range(6): t=D0+[0.05,.78,1.36,1.84,2.26,2.62][k]; add('creak',t,-12,0,.7,.02,.3,(-.4,.4)[k%2]); add('thump',t+.28,-8)
# 8 the walk
a=st('n7')-.2; b=st('n8')-.2; k=a+.1
while k<b-.2: add('walk' if 0 else 'step',k,-8,pan=.15*np.sin(k*9)); k+=.46
add('birds',a,-13,0,1.4,.2,.5); add('rains',a+(b-a)*.40,-7,0,1.5,.3,.5); add('wind',a+(b-a)*.6,-8,0,2.4,.4,.8); add('swell',b-1.0,-3)
# 9-11 the river again
add('river',b,-12,0,CUT-b,.6,.05); add('birds',b+.4,-14,0,4.4,.5,1.0); add('cloth',wd('n8','looked')-.1,-11); add('breath',CUT-.5,-5,0,.5,.05,.02); add('heartbeat',st('n9')-.6,-10); add('heartbeat',st('n9')+1.35,-10)
# 12 
add('low',CUT+.45,-7); add('shimmer',CUT+.7,-9,fo=.9); add('bowl',CUT+1.0,-9,0,2.6,fo=1.0)
g=np.ones(N); t=np.arange(N)/S; env=np.abs(V).max(1); k=int(.05*S); env=np.convolve(env,np.ones(k)/k,'same'); sp=np.clip(env/.05,0,1); al=np.exp(-1/(S*.18)); d=np.zeros(N); q=0.
B=240; E=sp[:N//B*B].reshape(-1,B).max(1); o=np.zeros(len(E)); q=0
for i,x in enumerate(E): q=x if x>q else q*.965+x*.035; o[i]=q
duck=np.interp(t,(np.arange(len(o))+.5)*B/S,o); M*=(1-.62*duck)[:,None]; F*=(1-.50*duck)[:,None]
auto=np.interp(t,[0,6,24,32,38,43,CUT],[1.15,1.25,1.15,.92,.60,.44,.34]); M*=auto[:,None]*.155; F*=.17; rv=lambda q:np.sqrt((V[int(q['start']*S):int(q['end']*S)]**2).mean()); O=V*1.0+M+F; c=int(CUT*S); O[c:int((CUT+.42)*S)]*=0; O[c-int(.004*S):c]*=np.linspace(1,0,int(.004*S))[:,None]
sf.write(P+'build/raw.wav',O/np.abs(O).max()*.9,S); subprocess.run(f"cd {P}build; I=$(ffmpeg -hide_banner -nostats -i raw.wav -af ebur128 -f null - 2>&1 | grep -E '^ +I:' | tail -1 | grep -oE '\\-[0-9.]+'); G=$(python3 -c \"print(-14.0-($I)+.9)\"); ffmpeg -y -v error -i raw.wav -af volume=${{G}}dB,alimiter=limit=0.84:attack=4:release=90:level=0 -ar 48000 mix.wav; ffmpeg -hide_banner -nostats -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|LRA|Peak):' | tr '\\n' ' '",shell=True,executable='/bin/bash')
x,_=sf.read(P+'build/mix.wav'); rm=lambda a,b:20*np.log10(np.sqrt((x[int(a*S):int(b*S)]**2).mean())+1e-9); print(); print(' '.join('%s %.0f'%(q['id'],rm(q['start'],q['end'])) for q in J['lines'])); print('gaps',' '.join('%.1f:%.0f'%(a,rm(a,b)) for a,b in ((4.0,4.5),(6.0,6.4),(10.8,11.1),(16.0,16.3),(20.4,21.2),(25.1,25.4),(31.6,32.0),(37.0,37.4),(42.2,42.7),(47.65,48.0),(48.6,50))))
r=lambda D,q:20*np.log10(np.sqrt((D[int(q['start']*S):int(q['end']*S)]**2).mean())+1e-9); print('voice over bed dB',' '.join('%s %.0f'%(q['id'],r(V,q)-r(M+F,q)) for q in J['lines']))
