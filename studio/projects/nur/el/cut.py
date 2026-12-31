# cut.py : ElevenLabs takes -> one file per script line in vo_long/, and the made sounds -> sfx/e_*.wav
import subprocess,numpy as np,wave,os,json,hashlib,glob
S=48000; H='projects/nur/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def trim(y,th=.012,a=.03,b=.10):
    h=S//100; e=np.array([np.abs(y[j:j+h]).max() for j in range(0,len(y),h)]); q=np.where(e>th*max(.25,np.abs(y).max()))[0]; y=y[max(0,int(q[0]*h-a*S)):min(len(y),int(q[-1]*h+b*S))].copy(); f=min(int(.012*S),len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y
def lv(x,db=-19): h=S//50; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); return x*10**((db-20*np.log10(np.percentile(e,82)+1e-6))/20)
def wr(f,y): w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
T={l.split('|')[0].strip():l.split('||')[1].strip() for l in open(H+'script.txt') if '||' in l and l[0]!='#'}
N=dict(b3=(.40,2.1),d2=(2.6,7.4))
R={k:('E1',a,b,-18) for k,(a,b) in N.items()}
V=dict(a1=(.2,6.5),b1=(6.8,14.0),b2=(14.3,20.45),c1=(20.7,28.3),c2=(28.5,30.95),c3=(31.0,33.4),c4=(33.45,34.7),c5=(34.75,37.85),d1=(37.95,41.0),d3=(41.1,45.75),e1=(45.95,51.85),e2=(52.05,58.1),f1=(58.3,67.9),f2=(68.05,74.0),g1=(74.2,77.2)); R.update({k:('N_ranbir',a,b,-18) for k,(a,b) in V.items()})
A={}
for k,(t,a,b,db) in R.items():
    A.setdefault(t,rd(H+f'el/{t}.mp3')); y=trim(A[t][int(a*S):int(b*S)]); y=lv(y,db); p=np.abs(y).max(); y=y*min(1,.89/p); wr(H+f'vo_long/{k}.wav',y); json.dump(dict(text=T[k],src='el',h='el'+hashlib.md5(y.tobytes()).hexdigest()[:10]),open(H+f'vo_long/{k}.wav.json','w')); print(k,'%.2f'%(len(y)/S),end=' | ')
for f in glob.glob(H+'el/sfx/*.mp3'):
    y=trim(rd(f),.02,.01,.2); wr(H+'sfx/e_'+os.path.basename(f)[:-4]+'.wav',y/np.abs(y).max()*.9)

