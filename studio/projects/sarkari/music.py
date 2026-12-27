# score edit: Kevin MacLeod recordings (CC BY 4.0, incompetech.com); dry office comedy that slowly loses its smile
import subprocess,json,re,sys,numpy as np; sys.path.insert(0,'audio')
from dsp import SR,write_wav
P='projects/sarkari'; M='/root/media/musicdl/'; J=json.load(open(P+'/story/shots.json')); D=J['duration']; B={b['id']:b for b in J['shots'][0]['beats']}; W=json.load(open(P+'/timeline/words.json'))['words']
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
l=at('a4','lunch') if 'a4' in B else st('a4')
put('Investigations',0,0,at('a3_1','one')-.1,.95,.02,.12); put('Investigations',36,st('a3_2'),l+.25,.8,.05,.08); put('Local Forecast - Elevator',0,l+1.55,st('a6_1'),.8,.02,.5); put('Investigations',62,st('a6_1'),st('a6_2')-.1,.85,.05,.2)
put('Marty Gots a Plan',1,st('b1'),st('b2'),.85,.03,.4); put('Marty Gots a Plan',64,st('b2'),st('c1')-.1,.85,.03,.8)
put('Heartwarming',0,st('c1'),st('c2'),.8,.1,.5); put('Carefree',32,st('c2'),st('c4')-.05,.8,.03,.4); put('Promising Relationship',0,st('c4'),st('c5'),1.,.1,.6); put('Local Forecast - Elevator',40,st('c5'),st('c6'),.8,.03,.4); put('Fluffing a Duck',0,st('c6'),st('d1')-.1,.8,.02,.5)
put('Disquiet',0,st('d1'),st('d2'),.85,.05,.6); put('At Rest',0,st('d2'),st('d3'),1.,.2,.6); put('Disquiet',64,st('d3'),st('d4'),.9,.1,.8); put('Touching Moments Two - Higher',0,st('d4'),st('e1')-.1,1.05,.1,1.)
put('Local Forecast - Elevator',0,st('e1'),st('e3'),.85,.03,.4); put('Fluffing a Duck',24,st('e3'),st('e4'),.8,.02,.3); put('Investigations',0,st('e4'),st('f1')-.1,.9,.03,.6)
put('Wholesome',0,st('f1'),st('f2'),.95,.05,.5); put('Wholesome',64,st('f2'),st('f2_2'),.9,.05,.5); put('Promising Relationship',24,st('f2_2'),st('g1')-.1,1.,.3,1.)
put('Investigations',0,st('g1'),at('g2_1','one')-.1,.9,.05,.12); put('Touching Moments Four - Melody',0,st('g2_2'),st('g3_2'),1.,.3,.6); put('Rains Will Fall',96,st('g3_2'),st('g6')-.1,1.,.3,1.2); put('Disquiet',0,st('g6'),D,.85,.1,2.6)
O=O[:int(D*SR)]; O=O/np.abs(O).max()*.8; write_wav(P+'/input/music.wav',O); print('music',round(D,1))
