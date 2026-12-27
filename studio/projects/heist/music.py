# score edit: Kevin MacLeod recordings (CC BY 4.0, incompetech.com), one mood per chapter, cut on real attacks
import subprocess,json,re,sys,numpy as np; sys.path.insert(0,'audio')
from dsp import SR,write_wav
P='projects/heist'; M='/root/media/musicdl/'; J=json.load(open(P+'/story/shots.json')); D=J['duration']; B={b['id']:b for b in J['shots'][0]['beats']}; W=json.load(open(P+'/timeline/words.json'))['words']
R={}
def rd(f):
    if f not in R:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',M+f+'.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); R[f]=x
    return R[f]
c=lambda s:re.sub('[^a-z0-9]','',s.lower()); fid=lambda b:b if b in B else b+'_1'; st=lambda b:B[fid(b)]['start']-.16
at=lambda b,s,n=0:[w['start'] for w in W if c(w['word']).startswith(s) and B[fid(b)]['start']-.4<=w['start']<B[fid(b)]['end']+.05][n]
def snap(x,t,w=.35):
    m=x.mean(1); h=128; i0=max(0,int((t-w)*SR)); e=np.array([np.abs(m[i:i+h]).mean() for i in range(i0,int((t+w)*SR),h)]); k=int(np.argmax(np.diff(np.log(e+1e-3)))); return max(0,(i0+(k+1)*h)/SR-.012)
O=np.zeros((int(D*SR)+SR,2),np.float32)
def put(f,src,a,b,lv=1.,fi=.02,fo=.5):   # every segment is loudness-matched, so moods change but the level never jumps
    x=rd(f); s=snap(x,src) if src>.5 else src; n=int((b-a+fo*.5)*SR); y=x[int(s*SR):int(s*SR)+n].copy(); n=len(y); q=y[np.abs(y).max(1)>.004]; r=np.sqrt((q**2).mean()); y*=.12*lv/r; t=np.arange(n)/SR; y*=(np.clip(t/fi,0,1)*np.clip((n/SR-t)/fo,0,1))[:,None]; i=int(a*SR); y=y[:len(O)-i]; O[i:i+len(y)]+=y; print(f'{a:7.2f}-{b:7.2f} {f} from {s:.1f}s')
h=at('a5_1','heist')-.12
put('Invariance',8,0,st('a3'),.95); put('Invariance',40,st('a3'),h-.35,1.,.02,.3); put('Rising Tide',16,h,st('b1_1'),1.1)
put('I Can Feel it Coming',0,st('b1_1'),st('b3'),.9); put('I Can Feel it Coming',68,st('b3'),st('c1_1')-.2,.9)
put('Impact Prelude',0,st('c1_1'),st('c2_1'),.95); put('Impact Prelude',76,st('c2_1'),st('c5'),.9); put('Rising Tide',32,st('c5'),st('d1')-.2,1.)
put('Static Motion',36,st('d1'),st('d3'),1.); put('Crypto',12,st('d3'),st('d4')-.05,1.,.02,.15); put('Jalandhar',7.8,st('d4'),at('d4_3','opens')+1.6,1.,.01,.35)
put('Crypto',48,st('d5_1'),at('d7_2','missing') if any(c(w['word'])=='missing' for w in W) else st('d7'),1.,.02,.5)
put('River of Io',0,st('e1'),st('e3'),.95); put('River of Io',58,st('e3'),st('e4'),.95); put('Marty Gots a Plan',1,st('e4'),st('e5')-.05,1.,.02,.2); put('Marty Gots a Plan',64,st('e5'),at('e6_2','ninetytwo')-.2,1.05,.02,.2); put('Rising Tide',48,at('e6_2','ninetytwo')-.05,st('f1')-.1,1.1)
put('Chase Pulse',8,st('f1'),st('f3')-.05,1.,.02,.2); put('Derp Nugget',10,st('f3'),st('f4'),.95,.02,.2); put('Chase Pulse',40,st('f4'),st('f6'),.95); put('Derp Nugget',36,st('f6'),st('g1')-.25,.95,.02,.3)
put('Static Motion',60,st('g1'),st('h1'),1.05,.3,.8)
put('Dark Fog',8,st('h1'),st('h3')-.05,1.,.05,.2); put('Dark Fog',64,st('h3'),st('h5'),1.); put('Rising Tide',64,st('h5'),st('i1')-.1,1.1)
put('Inspired',0,st('i1'),st('i4'),.85,.05,1.2); wt=at('i4_2','wait')-.15; put('Static Motion',4,st('i4'),wt,.9,.6,.25); put('Inspired',96,B['i5']['end']-3.8,D,1.,.25,1.4)
O=O[:int(D*SR)]; O=O/np.abs(O).max()*.8; write_wav(P+'/input/music.wav',O)
