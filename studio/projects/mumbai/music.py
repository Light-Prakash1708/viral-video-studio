# score: sampled orchestra bed (pom_music) + an original tabla / plucked-string layer that follows the jokes
import json,os,subprocess,sys,shutil,numpy as np; sys.path.insert(0,'audio')
from dsp import SR,lp,hp,write_wav
from scipy import signal
P='projects/mumbai'; M='/root/media/mummusic'; [os.makedirs(M+q,exist_ok=True) for q in('/story','/timeline','/input')]
J=json.load(open(P+'/story/shots.json')); B={b['id']:b for b in J['shots'][0]['beats']}; D=J['duration']; json.dump(dict(duration=D,shots=J['shots'][0]['beats']),open(M+'/story/shots.json','w')); shutil.copy(P+'/timeline/words.json',M+'/timeline/words.json'); json.dump(dict(title='m'),open(M+'/config.json','w'))
BPM=108; json.dump(dict(key='D',bpm=BPM,seed=12,orchestra=[['m1','m3','curious',.55],['m3','m4','curious',.45],['m4','m5','tension',.45],['m5','m6','sad',.55],['m6','m7','curious',.5],['m7','m8','wonder',.6],['m8','m9','wonder',.75],['m9','m10','tension',.55],['m10','m11','curious',.5],['m11','m12','warm',.75],['m12','m13','curious',.5],['m13','end','triumph',.6]],groove=[],events=[['m9_2','drop',1.6]]),open(M+'/story/music.json','w'))
subprocess.run([sys.executable,'tools/pom_music.py',M],check=True)
import wave
def rd(f): r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
n=int(D*SR)+SR; L=np.zeros((n,2),np.float32); r=np.random.default_rng(4); bt=60/BPM/2
def put(x,t,g,pan=0): i=int(t*SR); x=x[:max(0,n-i)]; L[i:i+len(x),0]+=x*g*(1-pan*.5); L[i:i+len(x),1]+=x*g*(1+pan*.5)
def ks(f,d,br=.5,buzz=.25):   # plucked string: noise burst through a tuned, damped comb
    N=SR/f; k=int(N); frac=N-k; m=int(d*SR); e=np.zeros(m); b=r.standard_normal(k); b=np.convolve(b,np.ones(3)/3,'same'); e[:k]=b; g=.9965**(110/f*1.0) if f>110 else .9965; a=np.zeros(k+3); a[0]=1; a[k]=-g*(1-frac)*(1-br*.5)-0; a[k+1]=-g*(frac*(1-br*.5)+(1-frac)*br*.5); a[k+2]=-g*frac*br*.5; x=signal.lfilter([1],a,e); x=x/np.abs(x).max(); x=x*(1-buzz)+buzz*np.tanh(4*x)*np.exp(-np.arange(m)/SR/.5); return (x*np.exp(-np.arange(m)/SR/(d*.45))).astype(np.float32)
def tb(k):
    t=np.arange(int(.5*SR))/SR
    if k=='na': x=np.sin(2*np.pi*392*t)*np.exp(-t/.09)+.5*np.sin(2*np.pi*784*t)*np.exp(-t/.05)+.25*np.sin(2*np.pi*1180*t)*np.exp(-t/.03)
    elif k=='ge': x=1.5*np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.05,.16,.5],[92,78,118,108]))/SR)*np.exp(-t/.17)
    elif k=='ka': x=lp(r.standard_normal(len(t)),2600)*np.exp(-t/.014)
    else: x=np.sin(2*np.pi*294*t)*np.exp(-t/.14)*.8
    return (x+lp(r.standard_normal(len(t)),4000)*np.exp(-t/.004)*.25).astype(np.float32)
TB={k:tb(k) for k in('na','ge','ka','tin')}; F=lambda s:293.66*2**(s/12)
RIFF=[[0,None,4,5,7,None,5,4],[0,None,4,5,7,9,10,9],[7,None,5,4,2,None,4,None],[0,None,-3,-5,0,None,None,None]]; PAT=[('ge','na'),(),('na',),('tin',),('na',),('ka',),('ge','tin'),('na',)]
SEC=[('m1','m2_1',.8,1,0),('m2_1','m2_2',1,1,1),('m2_2','m4_1',.8,1,0),('m4_1','m5_1',1,1,1),('m6_1','m7_2',.95,1,1),('m7_2','m8_1',.7,0,1),('m9_1','m9_2',.9,0,1),('m10_1','m11',.95,1,1),('m12_1','m13_1',.95,1,1),('m13_1',None,1,1,1)]
for a,b,g,pl,tab in SEC:
    s=B[a]['start']; e=B[b]['start'] if b else D-.2; i=0; k0=int(np.ceil(s/bt-1e-6))
    while (k0+i)*bt<e-.1:
        t=(k0+i)*bt+(.02 if i%2 else 0); st=(k0+i)%8; bar=((k0+i)//8)%4
        if tab or st in(0,4): [put(TB[d],t,.30*g*(1 if st in(0,4) else .7),.25 if d=='na' else -.1) for d in PAT[st]]
        q=RIFF[bar][st]
        if pl and q is not None: put(ks(F(q-12 if q>=5 else q),.95,.45),t,.34*g,-.35); put(ks(F(q+0),.6,.3,.35),t+.008,.15*g,.4)
        if st in(0,): put(ks(F(-24 if bar!=3 else -17),1.3,.8,.0),t,.42*g)
        i+=1
put(ks(F(0),2.5,.3,.3),D-1.0,.4); put(ks(F(7),2.5,.3,.3),D-.95,.3); put(ks(F(12),2.5,.3,.3),D-.9,.25)
L=lp(L,6500); wet=np.zeros_like(L)
for d,g in((.031,.22),(.053,.18),(.089,.13),(.141,.09)): k=int(d*SR); wet[k:]+=L[:-k,::-1]*g
L=L+wet; o=rd(M+'/input/music.wav'); m=max(len(o),len(L)); O=np.zeros((m,2),np.float32); O[:len(o)]=o; rm=lambda x:np.sqrt((x[np.abs(x).max(1)>.003]**2).mean()); O[:len(L)]+=L*(rm(O)/rm(L))*1.25; O=O[:int(D*SR)]; O=O/np.abs(O).max()*.8; write_wav(P+'/input/music.wav',O); print('music',round(D,1))
