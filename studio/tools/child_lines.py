"""the two times a child asks the question: the narrator's words up to the question, then a real child's voice"""
import numpy as np,soundfile as sf,subprocess,json,librosa,sys
P='projects/darshan/'; S=sf.info(P+'vo/p1.wav').samplerate
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
c=rd(P+'el/child.mp3')
def seg(a,b): y=c[int(a*S):int(b*S)].copy(); e=np.where(np.abs(y)>.008)[0]; y=y[max(0,e[0]-int(.04*S)):e[-1]+int(.12*S)]; k=int(.03*S); y[:k]*=np.linspace(0,1,k); y[-k*3:]*=np.linspace(1,0,k*3); return y
rms=lambda y:np.sqrt((y[np.abs(y)>.01]**2).mean())
for i,t,pause,v in (('a3',1.94,1.0,lambda:librosa.effects.pitch_shift(seg(6.55,8.96),sr=S,n_steps=-1.6)),('p2',float(sys.argv[1]) if len(sys.argv)>1 else None,1.1,lambda:seg(4.5,6.1))):
    x,_=sf.read(f'{P}vo_raw/{i}.wav',dtype='float32')
    if t is None or i=='p2': W=json.load(open(P+'vo_raw/asr.json'))[i]['w']; k=[n for n,w in enumerate(W) if w[0].lower().startswith('where')][-1]; t=W[k-1][2]
    else: W=json.load(open(P+'vo_raw/asr.json'))[i]['w']; k=[n for n,w in enumerate(W) if w[0].lower().startswith('where')][-1]; t=W[k-1][2]
    e=int((t+.12)*S); h=x[:e].copy(); f=int(.1*S); h[-f:]*=np.linspace(1,0,f); y0=v(); y0=y0*rms(h)/rms(y0)*.95; y=np.concatenate([h,np.zeros(int(pause*S),np.float32),y0.astype('f4'),np.zeros(int(.15*S),np.float32)]); sf.write(f'{P}vo/{i}.wav',y,S); print(i,'narrator to %.2f, child %.2f-%.2f'%(t,len(h)/S+pause,len(y)/S))
l=rd(P+'el/laugh.mp3'); y=l[:int(4.5*S)].copy(); f=int(.2*S); y[-f:]*=np.linspace(1,0,f); sf.write(P+'sfx/laugh.wav',y/np.abs(y).max()*.8,S); print('laugh %.1f s'%(len(y)/S))
