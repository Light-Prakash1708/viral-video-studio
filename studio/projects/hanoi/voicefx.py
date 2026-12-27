# scene voices: old radio for the news, a megaphone for the reward, a theatre for Theory Mode. Always clear, never a gimmick.
import subprocess,numpy as np
def ff(x,SR,af): r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True); o=np.frombuffer(r.stdout,np.float32).copy(); assert len(o)>=len(x)*.9 and np.isfinite(o).all() and np.abs(o).max()>.02,(af,r.stderr[-300:]); return o
K={'radio':'highpass=f=420,lowpass=f=3700,equalizer=f=1700:t=q:w=1:g=5,acompressor=threshold=-20dB:ratio=5:attack=4:release=90:makeup=2,asoftclip=type=tanh:threshold=0.7',
 'crier':'highpass=f=300,lowpass=f=5200,equalizer=f=1500:t=q:w=1:g=4,acompressor=threshold=-20dB:ratio=4:makeup=1.6,aecho=0.9:0.75:115|230:0.26|0.12',
 'stage':'apad=pad_dur=0.5,aecho=0.92:0.72:43|71|109|167|241:0.17|0.14|0.11|0.08|0.05'}
def apply(x,SR,segs):
    y=x.copy()
    for a,b,k,wet in segs:
        i,j=int(a*SR),int(b*SR); d=x[i:j]; w=ff(d,SR,K[k])[:len(d)]; w=np.pad(w,(0,len(d)-len(w))); r=lambda q:np.sqrt((q[np.abs(q)>.01]**2).mean()+1e-9); w*=r(d)/r(w); n=len(d); t=np.arange(n)/SR; e=np.clip(t/.02,0,1)*np.clip((n/SR-t)/.03,0,1); y[i:j]=d*(1-e*wet)+w*e*wet
    return y
