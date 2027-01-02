# cut.py : ElevenLabs takes -> one file per script line in vo_long/, and the made sounds -> sfx/e_*.wav
import subprocess,numpy as np,wave,os,json,hashlib,glob
S=48000; H='projects/tri/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def trim(y,th=.012,a=.03,b=.10):
    h=S//100; e=np.array([np.abs(y[j:j+h]).max() for j in range(0,len(y),h)]); q=np.where(e>th*max(.25,np.abs(y).max()))[0]; y=y[max(0,int(q[0]*h-a*S)):min(len(y),int(q[-1]*h+b*S))].copy(); f=min(int(.012*S),len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y
def lv(x,db=-19): h=S//50; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); return x*10**((db-20*np.log10(np.percentile(e,82)+1e-6))/20)
def wr(f,y): w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
T={l.split('|')[0].strip():l.split('||')[1].strip() for l in open(H+'script.txt') if '||' in l and l[0]!='#'}
R=dict(a1=('N2b',0,6.35,-18),a2=('N2b',6.5,11.95,-18),b1=('N1',13.5,20.9,-18),b2=('N1',21.2,26.3,-18),c1=('N1',26.4,34.4,-18),d1=('N1',34.6,38.5,-18),e1=('N1',38.8,45.7,-18),e2=('N1',46.0,50.6,-18),e3=('N1',50.9,55.2,-18),f1=('N1',55.35,58.35,-18),a3=('D1',0,1.75,-18),f2=('D1',5.0,6.1,-17),f4=('D1',6.3,7.45,-17),f3=('P1',5.45,8.4,-18))
A={}
for k,(t,a,b,db) in R.items():
    A.setdefault(t,rd(H+f'el/{t}.mp3')); y=trim(A[t][int(a*S):int(b*S)]); y=lv(y,db); p=np.abs(y).max(); y=y*min(1,.89/p); wr(H+f'vo_long/{k}.wav',y); json.dump(dict(text=T[k],src='el',h='el'+hashlib.md5(y.tobytes()).hexdigest()[:10]),open(H+f'vo_long/{k}.wav.json','w')); print(k,'%.2f'%(len(y)/S),end=' | ')
for f in glob.glob(H+'el/sfx/*.mp3'):
    y=trim(rd(f),.02,.01,.2); wr(H+'sfx/e_'+os.path.basename(f)[:-4]+'.wav',y/np.abs(y).max()*.9)


# the little voices that are not lines: for the mix, and their mouths for the film
import numpy as _n
X=dict(scream=('P1',0,2.3,-15),aah=('P1',2.9,5.0,-15),relief=('P1',9.0,11.0,-20),woah=('P1',11.6,14.2,-17),ahh=('P1',14.6,17.1,-20),hmm=('D1',1.9,4.8,-18),chuckle=('D1',7.6,10.0,-19),heave=('D1',10.2,13.2,-17)); MO={}
for k,(t,a,b,db) in X.items():
    y=lv(trim(A[t][int(a*S):int(b*S)]),db); y=y*min(1,.89/np.abs(y).max()); wr(H+f'sfx/v_{k}.wav',y); q=S//24; e=np.sqrt((y[:len(y)//q*q].reshape(-1,q)**2).mean(1)); MO[k]=dict(d=round(len(y)/S,3),m=[round(float(v),2) for v in _n.clip(e/_n.percentile(e,90),0,1)]+[0]); print(k,MO[k]['d'],end=' ')
json.dump(MO,open(H+'build/little.json','w'))
