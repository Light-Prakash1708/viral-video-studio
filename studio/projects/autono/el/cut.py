# cut.py : dialogue lines and street shouts out of the ElevenLabs takes -> el/lines/, el/sfx wavs -> sfx/e_*.wav
import subprocess,numpy as np,wave,os,json,hashlib
S=48000; H='projects/autono/'; os.makedirs(H+'el/lines',exist_ok=True)
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def trim(y,th=.012,a=.03,b=.12):
    h=S//100; e=np.array([np.abs(y[j:j+h]).max() for j in range(0,len(y),h)]); q=np.where(e>th*max(.25,np.abs(y).max()))[0]; y=y[max(0,int(q[0]*h-a*S)):min(len(y),int(q[-1]*h+b*S))].copy(); f=min(int(.012*S),len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y
def wr(f,y): w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
C=dict(no_star=('D1',.22,1.1),where=('D1',2.1,3.6),bhaiya=('D1',4.65,6.9),arre=('D1',7.85,9.35),ahh=('D1',10.1,13.4),no3=('P1',0,2.6),easy=('P1',3.1,4.3),hello=('P1',5.1,6.0),koi=('P1',6.55,7.7),yawn=('P1',8.5,10.65),snore=('P1',11.1,12.5),umm=('P1',12.9,15.1),umm2=('P2',.12,2.85),umm3=('P3',.12,2.85),umm4=('P2',5.02,7.6),umm5=('P3',4.95,7.4),no_baba=('D2',.36,.9),nono_baba=('D2',2.8,4),no_motu=('D3',.4,1.2),nonoboss=('D3',2.4,4.75),ruko=('W1',0,2.05),ten=('W1',3.4,4.85),rule=('C1',.1,1.9))
R={}
for k,(t,a,b) in C.items(): R[k]=trim(R.setdefault('_'+t,rd(H+f'el/{t}.mp3'))[int(a*S):int(b*S)]); wr(H+f'el/lines/{k}.wav',R[k]); p=np.abs(R[k]).max(); print(k,'%.2f s peak %.2f'%(len(R[k])/S,p),end=' | ')
