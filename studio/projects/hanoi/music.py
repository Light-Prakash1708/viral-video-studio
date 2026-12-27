# music edit: Kevin MacLeod recordings (CC BY 4.0, incompetech.com), cut on phrase starts to follow the story
import subprocess,json,re,sys,numpy as np; sys.path.insert(0,'audio')
from dsp import SR,write_wav
P='projects/hanoi'; M='/root/media/musicdl/'; J=json.load(open(P+'/story/shots.json')); D=J['duration']; B={b['id']:b for b in J['shots'][0]['beats']}; W=json.load(open(P+'/timeline/words.json'))['words']
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',M+f+'.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
T,S,A=rd('Bushwick Tarantella'),rd('Sneaky Snitch'),rd('Parisian'); loud=lambda x:np.sqrt((x[np.abs(x).max(1)>.01]**2).mean()); T/=loud(T); S/=loud(S)/.95; A/=loud(A)/1.05
def snap(x,t,w=.25): # nearest strong attack
    m=x.mean(1); h=128; i0=int((t-w)*SR); e=np.array([np.abs(m[i:i+h]).mean() for i in range(max(0,i0),int((t+w)*SR),h)]); k=int(np.argmax(np.diff(np.log(e+1e-3)))); return (max(0,i0)+(k+1)*h)/SR-.012
c=lambda s:re.sub('[^a-z0-9]','',s.lower()); at=lambda b,s,n=0:[w['start'] for w in W if c(w['word']).startswith(s) and B[b]['start']-.4<=w['start']<B[b]['end']+.05][n]; st=lambda b:B[b]['start']
O=np.zeros((int(D*SR)+SR,2),np.float32)
def put(x,src,a,b,fi=.01,fo=.12,g=1.,sn=True):
    s=snap(x,src) if sn else src; n=int((b-a)*SR); y=x[int(s*SR):int(s*SR)+n].copy(); n=len(y); t=np.arange(n)/SR; y*=(np.clip(t/fi,0,1)*np.clip((n/SR-t)/fo,0,1))[:,None]*g; i=int(a*SR); O[i:i+n]+=y; print(f'{a:6.2f}-{b:6.2f} from {s:.2f}')
no=at('h1_2','not'); put(T,24.24,0,no-.05,.004,.10); put(S,9.64,no+.35,st('h2_1')-.12,.01,.15,.8)
put(T,59.23,st('h2_1')-.14,st('h4_1')-.08,.01,.18); put(S,.02,st('h4_1')-.10,at('h5_1','idea')-.10,.01,.12)
put(T,66.3,at('h5_1','idea')-.08,at('h7_2','with')-.12,.01,.08); put(S,47.93,st('h8_1')+.02,at('h8_2','live')-.35,.01,.15,.85); put(T,145.0,at('h8_2','live')-.20,st('h10_1')-.10,.01,.15)
put(S,19.97,st('h10_1')-.10,at('h10_2','masterpiece')-.10,.01,.10); cn=at('h12_1','bounty')-.08; m=at('h10_2','masterpiece')-.08; end=194.3; put(T,end-(cn-m),m,cn+.5,.01,.3,1,False)
g=at('h12_1','gaston'); put(A,.10,g-.05,D,.01,.7,1.1,False)
O=O[:int(D*SR)]; O=O/np.abs(O).max()*.8; write_wav(P+'/input/music.wav',O)
