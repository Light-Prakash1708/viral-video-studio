# score edit. Scott Buckley (CC BY 4.0, scottbuckley.com.au) and Kevin MacLeod (CC BY 4.0, incompetech.com), with an original tanpura under the Sanskrit
import subprocess,json,re,sys,os,numpy as np; sys.path.insert(0,'audio')
from dsp import SR,write_wav
P='projects/darshan'; M='/root/media/musicdl/'; J=json.load(open(P+'/story/shots.json')); D=J['duration']; B={b['id']:b for b in J['shots'][0]['beats']}; W=json.load(open(P+'/timeline/words.json'))['words']
R={}
def rd(f):
    if f not in R: R[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',(P+'/sfx/'+f[1:]+'.wav') if f[0]=='@' else M+f+'.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    return R[f]
c=lambda s:re.sub('[^a-z0-9]','',s.lower()); fid=lambda b:b if b in B else b+'_1'; st=lambda b:B[fid(b)]['start']-.16
def at(b,s,n=0):
    q=[k for k in B if k==b or k.startswith(b+'_')]; L=[w['start'] for w in W if c(w['word']).startswith(s) and B[q[0]]['start']-.4<=w['start']<B[q[-1]]['end']+.05]; return L[n] if len(L)>n else (print('MUS?',b,s),st(b))[1]
O=np.zeros((int(D*SR)+SR,2),np.float32)
def put(f,src,a,b,lv=1.,fi=.5,fo=.9):   # every segment is loudness-matched, so the mood changes but the level never jumps
    x=rd(f); n=int((b-a+fo*.6)*SR); s=int(src*SR)
    if f[0]=='@':
        y=np.zeros((n,2),np.float32); L=len(x); h=L-int(2*SR); i=0
        while i<n: m=min(L,n-i); y[i:i+m]+=x[:m]; i+=h
    else: y=x[s:s+n].copy()
    if len(y)<n: print('SHORT',f,round((n-len(y))/SR,1))
    n=len(y); q=y[np.abs(y).max(1)>.002]; r=np.sqrt((q**2).mean()); y=y*(.12*lv/r); t=np.arange(n)/SR; y*=(np.sin(np.clip(t/max(fi,.01),0,1)*np.pi/2)*np.sin(np.clip((n/SR-t)/fo,0,1)*np.pi/2))[:,None].astype(np.float32); i=max(0,int(a*SR)); m=min(n,len(O)-i); O[i:i+m]+=y[:m]
HI,GO,TP,ST,GH,WD,PE,UN,CH,PT='sb/sb_hiraeth sb/GoldenHour sb/sb_thistooshallpass sb/MemoriesOfStone sb/sb_iwalkwithghosts sb/sb_whatwedontsay sb/Penumbra sb/Unraveling sb/sb_childhood sb/PassageOfTime'.split()
# the river
put(HI,2,.25,st('a5')-.1,1.05,1.2,1.4); put(GO,38,st('a5')-.1,st('b2')-.1,1.1,1.0,1.2)
# the oldest books, and the hymn that shrugs
put('Eastern Thought',0,st('b2'),st('b3')-.2,.85,.3,.9); put(ST,0,st('b3')-.2,at('b3','perhaps')+.5,1.,.8,.5); put('Vadodora Chill Mix',0,st('b4')-.05,st('c1')-.05,.75,.1,.6)
# smoke on a hill
put('Hidden Wonders',0,st('c1'),B['c3_2']['start']-.3,.78,.1,.8); put(WD,0,B['c3_2']['start']-.3,st('d1')-.2,.95,.5,1.)
# atoms
put('Dhaka',0,st('d1')-.2,B['d3_1']['end']+.1,.9,.6,.25)
# the dancer
put('Jalandhar',0,st('e1')-.1,B['e2_2']['start']-.2,.78,.1,.8); put(TP,24,B['e2_2']['start']-.2,st('f1')-.2,1.05,.6,1.6)
# the lake
put('Eastern Thought',64,st('f1')-.1,st('f2')-.1,.72,.4,.9); put('@tanpuraL',0,st('f2')-.9,st('f3')-.1,.8,.8,.8); put('Vadodora Chill Mix',92,st('f3')-.05,B['f3_2']['end']+.05,.7,.05,.3); put(GH,0,st('f4')-.1,st('g1')-.3,1.05,.8,1.2)
# the right hour, and the hands
put('Hidden Wonders',64,st('g1')-.1,st('g2')-.2,.75,.1,.7); put(CH,0,st('g2')-.2,st('h1')-.2,.95,.4,1.)
# salt
put('Dhaka',96,st('h1')-.1,st('h3')-.2,.8,.4,1.); put(GO,92,st('h3')-.2,B['h3_2']['start']-.2,.9,.5,.7); put('@tanpuraL',0,B['h3_2']['start']-.7,st('h4')-.1,.85,.6,.8); put(GO,108,st('h4')-.2,st('h5')-.1,.95,.5,.8); put(ST,252,st('h5')-.1,st('h6')-.2,1.05,.5,.8); put(HI,150,st('h6')-.2,st('i1')+.02,.95,.5,.15)
# laughter, until it stops
put('Vadodora Chill Mix',120,at('i1','meet')-.3,st('i3')+.12,.8,.05,.12); put(PE,8,B['i3_2']['start']-.3,st('j1')-.2,1.,1.0,1.4)
# every step swept
put('Eastern Thought',132,st('j1')-.1,st('k1')-.3,.78,.3,.8)
# the mustard seed
put(HI,96,st('k1')-.2,st('k3')-.1,.95,.8,.9); put(GH,84,st('k3')-.1,st('k4')-.2,1.,.6,.9); put(GH,268,st('k4')-.2,st('k5')-.2,1.12,.7,1.3); put(TP,8,st('k5')-.1,st('l1')-.2,.85,.7,.9)
# the thread, and what he puts down
put(PT,0,st('l1'),st('l2')-.2,.72,.8,.8); X=at('l2','could'); put(TP,352-(X-st('l2')+.2)-1.0,st('l2')-.2,st('m1')-.3,1.22,.7,1.8)
# the one who stayed
put(PE,36,st('m2')-.2,st('n1')-.2,.85,1.0,1.2)
# one light, one floor
X=st('n2'); put(PT,172-(X-st('n1')+.2),st('n1')-.2,st('n3')-.1,1.12,.7,.9); put(CH,52,st('n3')-.05,st('o1')-.3,1.,.3,1.)
# everything he was told
put(UN,0,st('o1')-.2,at('o1','nothing')-.25,1.,.7,.25); put(TP,196,st('o2')-.5,st('p1')-.3,1.05,.8,1.2)
# the river again: the same cello, then the same road
put(HI,2,st('p1')-.3,B['p3_4']['start']-.5,1.05,1.0,1.2); put(GO,38,B['p3_4']['start']-.5,D,1.15,.9,3.4)
O=O[:int(D*SR)]; O=O/np.abs(O).max()*.8; write_wav(P+'/input/music.wav',O); print('music',round(D,1))
