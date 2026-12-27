"""cut the long ElevenLabs takes into one clean file per line. usage: el_split.py PROJECT"""
import sys,json,subprocess,os,wave,numpy as np
P=sys.argv[1]; C=json.load(open(P+'/el/cuts.json')); S=44100; os.makedirs(P+'/vo',exist_ok=True)
for w,L in C.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{P}/el/{w}.mp3','-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    for i,(a,b) in L.items():
        y=x[max(0,int((a-.06)*S)):int((b+.16)*S)].copy(); e=np.convolve(np.abs(y),np.ones(441)/441,'same'); on=np.where(e>max(.004,e.max()*.02))[0]; y=y[max(0,on[0]-int(.03*S)):on[-1]+int(.12*S)]; r=np.sqrt((y[np.abs(y)>.02]**2).mean()); y*=.1/r; k=int(.012*S); y[:k]*=np.linspace(0,1,k); k=int(.09*S); y[-k:]*=np.linspace(1,0,k)
        f=wave.open(f'{P}/vo/{i}.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(S); f.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); f.close()
