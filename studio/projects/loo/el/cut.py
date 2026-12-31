# cut.py : ElevenLabs takes -> one file per script line in vo_long/, and the made sounds -> sfx/e_*.wav
import subprocess,numpy as np,wave,os,json,hashlib,glob
S=48000; H='projects/loo/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def trim(y,th=.012,a=.03,b=.10):
    h=S//100; e=np.array([np.abs(y[j:j+h]).max() for j in range(0,len(y),h)]); q=np.where(e>th*max(.25,np.abs(y).max()))[0]; y=y[max(0,int(q[0]*h-a*S)):min(len(y),int(q[-1]*h+b*S))].copy(); f=min(int(.012*S),len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y
def lv(x,db=-19): h=S//50; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); return x*10**((db-20*np.log10(np.percentile(e,82)+1e-6))/20)
def wr(f,y): w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
T={l.split('|')[0].strip():l.split('||')[1].strip() for l in open(H+'script.txt') if '||' in l and l[0]!='#'}
N=dict(a1=(0,3.62),a2=(4.6,6.6),b1=(7.5,9.25),b2=(9.8,12.2),c1=(12.65,18.15),c2=(18.4,20.4),d1=(21.2,28.18),e1=(28.52,30.85),e2=(31.0,36.78),e3=(36.95,40.15),f1=(40.35,45.3),g1=(46.0,50.85),g2=(51.05,54.78),h1=(55.3,59.35),i1=(59.75,64.6),i2=(65.15,68.35),j2=(68.7,70.8))
R={k:('N1',a,b,-19) for k,(a,b) in N.items()}; R.update(a0=('M1',0,1.4,-20),a3=('M1',2.15,4.1,-17),h3=('M1',4.55,7.55,-18),j3=('M1',8.2,9.4,-18),h2=('H1',0,1.15,-19),j1=('H1',1.6,5.3,-18),i3=('W1',0,1.0,-18))
A={}
for k,(t,a,b,db) in R.items():
    A.setdefault(t,rd(H+f'el/{t}.mp3')); y=trim(A[t][int(a*S):int(b*S)]); y=lv(y,db); p=np.abs(y).max(); y=y*min(1,.89/p); wr(H+f'vo_long/{k}.wav',y); json.dump(dict(text=T[k],src='el',h='el'+hashlib.md5(y.tobytes()).hexdigest()[:10]),open(H+f'vo_long/{k}.wav.json','w')); print(k,'%.2f'%(len(y)/S),end=' | ')
for f in glob.glob(H+'el/sfx/*.mp3'):
    y=trim(rd(f),.02,.01,.2); wr(H+'sfx/e_'+os.path.basename(f)[:-4]+'.wav',y/np.abs(y).max()*.9)
