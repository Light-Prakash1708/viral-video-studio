# cut.py : ElevenLabs takes -> one file per script line in vo_long/, and the made sounds -> sfx/e_*.wav
import subprocess,numpy as np,wave,os,json,hashlib,glob
S=48000; H='projects/tram/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def trim(y,th=.012,a=.03,b=.10):
    h=S//100; e=np.array([np.abs(y[j:j+h]).max() for j in range(0,len(y),h)]); q=np.where(e>th*max(.25,np.abs(y).max()))[0]; y=y[max(0,int(q[0]*h-a*S)):min(len(y),int(q[-1]*h+b*S))].copy(); f=min(int(.012*S),len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y
def lv(x,db=-19): h=S//50; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); return x*10**((db-20*np.log10(np.percentile(e,82)+1e-6))/20)
def wr(f,y): w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
T={l.split('|')[0].strip():l.split('||')[1].strip() for l in open(H+'script.txt') if '||' in l and l[0]!='#'}
N=dict(a1=(0,2.6),a2=(3.6,9.05),b1=(9.7,16.5),b3=(16.95,17.72),c3=(18.25,26.98),d1=(27.4,33.05),d2=(33.5,40.3),e1=(40.8,46.76),e2=(47.15,51.4),e3=(51.7,56.36),f1=(56.7,61.18),f2=(61.46,64.35),g1=(64.6,68.18),g2=(68.46,72.62))
R={k:('N1',a,b,-19) for k,(a,b) in N.items()}; R.update(b2=('S1',.62,4.76,-19),c1=('C1',0,3.52,-19),f3=('C1',5.0,7.1,-18),c2=('B1',0,.72,-17))
A={}
for k,(t,a,b,db) in R.items():
    A.setdefault(t,rd(H+f'el/{t}.mp3')); y=trim(A[t][int(a*S):int(b*S)]); y=lv(y,db); p=np.abs(y).max(); y=y*min(1,.89/p); wr(H+f'vo_long/{k}.wav',y); json.dump(dict(text=T[k],src='el',h='el'+hashlib.md5(y.tobytes()).hexdigest()[:10]),open(H+f'vo_long/{k}.wav.json','w')); print(k,'%.2f'%(len(y)/S),end=' | ')
for f in glob.glob(H+'el/sfx/*.mp3'):
    y=trim(rd(f),.02,.01,.2); wr(H+'sfx/e_'+os.path.basename(f)[:-4]+'.wav',y/np.abs(y).max()*.9)

# small voices used as effects: the laugh, "What?!", the long no, and a crowd made of the two Bengali chants
import random
def sh(y,r): n=int(len(y)/r); return np.interp(np.arange(n)*r,np.arange(len(y)),y).astype(np.float32)
for n,t,a,b in (('laugh','S1',5.8,7.3),('what','S1',7.5,8.4),('nooo','B1',2.0,3.1)): y=lv(trim(A.setdefault(t,rd(H+f'el/{t}.mp3'))[int(a*S):int(b*S)]),-18); wr(H+f'sfx/v_{n}.wav',y*min(1,.89/np.abs(y).max()))
c1=trim(A['C1'][int(8.4*S):int(11.6*S)]); b1=trim(A['B1'][int(4.05*S):int(8.3*S)]); random.seed(5); L=int(4.6*S); out=np.zeros((L,2),np.float32)
for k in range(26):
    y=(c1 if k%2 else b1); y=sh(y,random.uniform(.86,1.2)*(1 if k%2 else 1.26)); d=int(random.uniform(0,.05)*S); g=random.uniform(.35,1); p=random.uniform(.12,.88); n=min(L-d,len(y)); out[d:d+n,0]+=y[:n]*g*np.sqrt(1-p); out[d:d+n,1]+=y[:n]*g*np.sqrt(p)
# street echo
for d,g in ((.09,.34),(.17,.25),(.29,.18),(.43,.1)): q=int(d*S); out[q:]+=out[:-q][:, ::-1]*g
out*=.9/np.abs(out).max(); w=wave.open(H+'sfx/v_chant.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(S); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
