# cut.py : ElevenLabs takes -> one file per script line in vo_long/, and the made sounds -> sfx/e_*.wav
import subprocess,numpy as np,wave,os,json,hashlib,glob
S=48000; H='projects/moab/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def trim(y,th=.012,a=.03,b=.10):
    h=S//100; e=np.array([np.abs(y[j:j+h]).max() for j in range(0,len(y),h)]); q=np.where(e>th*max(.25,np.abs(y).max()))[0]; y=y[max(0,int(q[0]*h-a*S)):min(len(y),int(q[-1]*h+b*S))].copy(); f=min(int(.012*S),len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y
def lv(x,db=-19): h=S//50; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); return x*10**((db-20*np.log10(np.percentile(e,82)+1e-6))/20)
def wr(f,y): w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
T={l.split('|')[0].strip():l.split('||')[1].strip() for l in open(H+'script.txt') if '||' in l and l[0]!='#'}
R=dict(h1=('N1',0,3.60,-18),h2=('N1',3.70,5.95,-18),a1=('N1',6.02,14.55,-18),b1=('N1',14.9,21.08,-18),b2=('N1',21.12,25.45,-18),b3=('N1',25.55,30.85,-18),c1=('N1',31.05,35.65,-18),c2=('N1',35.8,39.5,-18),c3=('N1',39.7,42.57,-18),d1=('N1',42.60,47.6,-18),d2=('N1',47.8,52.35,-18),d3=('N1',52.6,55.55,-18),e1=('N1',55.95,60.8,-18),e2=('N1',61.15,66.0,-18),e3=('N1',66.05,68.24,-18))
A={}
for k,(t,a,b,db) in R.items():
    A.setdefault(t,rd(H+f'el/{t}.mp3')); y=trim(A[t][int(a*S):int(b*S)]); y=lv(y,db); p=np.abs(y).max(); y=y*min(1,.89/p); wr(H+f'vo_long/{k}.wav',y); json.dump(dict(text=T[k],src='el',h='el'+hashlib.md5(y.tobytes()).hexdigest()[:10]),open(H+f'vo_long/{k}.wav.json','w')); print(k,'%.2f'%(len(y)/S),end=' | ')
for f in glob.glob(H+'el/sfx/*.mp3'):
    y=trim(rd(f),.02,.01,.2); wr(H+'sfx/e_'+os.path.basename(f)[:-4]+'.wav',y/np.abs(y).max()*.9)


