# score edit: Kevin MacLeod recordings (CC BY 4.0, incompetech.com); one theme for the roof, moods change on chapter lines
import subprocess,json,re,sys,numpy as np; sys.path.insert(0,'audio')
from dsp import SR,write_wav
P='projects/chalk'; M='/root/media/musicdl/'; J=json.load(open(P+'/story/shots.json')); D=J['duration']; B={b['id']:b for b in J['shots'][0]['beats']}; W=json.load(open(P+'/timeline/words.json'))['words']
R={}
def rd(f):
    if f not in R: R[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',M+f+'.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    return R[f]
c=lambda s:re.sub('[^a-z0-9]','',s.lower()); fid=lambda b:b if b in B else b+'_1'; st=lambda b:B[fid(b)]['start']-.16
def at(b,s,n=0): L=[w['start'] for w in W if c(w['word']).startswith(s) and B[fid(b)]['start']-.4<=w['start']<B[fid(b)]['end']+.05]; return L[n] if L else (print('MUS?',b,s),st(b))[1]
def snap(x,t,w=.35):
    m=x.mean(1); h=128; i0=max(0,int((t-w)*SR)); e=np.array([np.abs(m[i:i+h]).mean() for i in range(i0,int((t+w)*SR),h)]); k=int(np.argmax(np.diff(np.log(e+1e-3)))); return max(0,(i0+(k+1)*h)/SR-.012)
O=np.zeros((int(D*SR)+SR,2),np.float32)
def put(f,src,a,b,lv=1.,fi=.03,fo=.8):   # every segment is loudness-matched, so moods change but the level never jumps
    x=rd(f); s=snap(x,src) if src>.5 else src; n=int((b-a+fo*.5)*SR); y=x[int(s*SR):int(s*SR)+n].copy()
    if len(y)<n: print('SHORT',f,round((n-len(y))/SR,1))
    n=len(y); q=y[np.abs(y).max(1)>.002]; r=np.sqrt((q**2).mean()); y*=.12*lv/r; t=np.arange(n)/SR; y*=(np.clip(t/fi,0,1)*np.clip((n/SR-t)/fo,0,1))[:,None]; i=max(0,int(a*SR)); m=min(n,len(O)-i); O[i:i+m]+=y[:m]
TH='Rains Will Fall'
put(TH,0,0,st('b1'),1.)
put('Carefree',0,st('b1'),st('b4'),.8,.03,.4); put('Carefree',96,st('b4'),st('c1'),.85,.03,.4)
mv=at('c2_2','moved') if 'c2_2' in B else st('c3')
put('Heartwarming',0,st('c1'),mv-.15,.95,.03,.12); put('Investigations',0,mv+1.0,st('c4'),.85,.03,.4); put('Investigations',44,st('c4'),st('c5')-.05,.85,.03,.4)
put('Bittersweet',0,st('c5'),st('c7')-.2,.85,.1,.8); put('Touching Moments Two - Higher',0,st('c7'),st('d1')-.1,1.05,.05,1.2)
put('Leaving Home',0,st('d1'),st('d4')-.1,.85,.1,1.); put('At Rest',0,st('d4'),st('e1')-.1,1.,.3,1.)
put('Disquiet',0,st('e1'),st('e2'),.9,.05,.8); put('Promising Relationship',0,st('e2'),st('e4'),1.,.1,.8); put('Leaving Home',96,st('e4'),at('e5_2','loses')-.1,.8,.1,.25); put('Promising Relationship',48,at('e5_2','loses')+.8,st('e6'),.95,.2,.6)
put('Bittersweet',64,st('e6'),st('e8'),.8,.1,.8); put('Disquiet',32,st('e8'),st('e10')-.2,.95,.1,1.2); put('Touching Moments Four - Melody',0,st('e10'),st('f1')-.1,1.05,.05,1.2)
put('At Rest',72,st('f1'),st('f3'),.95,.3,.8); put('Leaving Home',160,st('f3'),st('f4'),.8,.1,.8); put('Touching Moments Two - Higher',64,st('f4'),st('f5'),1.,.1,.8); put('Windswept',0,st('f5'),st('g1')-.6,.85,.05,1.5)
put(TH,96,st('g1')+1.,st('g3'),.95,.6,.8); put('Eternal Hope',80,st('g3'),st('g6')-.1,1.,.5,.8); put(TH,144,st('g6'),st('h1')-.2,1.05,.03,1.6)
put('Touching Moments Four - Melody',40,st('h1')+.3,at('h2_2','wipes')-.2,1.,.3,.5); put('Wholesome',0,at('h2_2','wipes')-.1,st('h5')-.1,.85,.05,1.4); put('Eternal Hope',152,st('h5')-.4,D,1.1,.8,3.2)
O=O[:int(D*SR)]; O=O/np.abs(O).max()*.8; write_wav(P+'/input/music.wav',O); print('music',round(D,1))
