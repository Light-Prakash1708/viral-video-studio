# vo_even.py PROJECT [soft ids,...] : raw takes -> vo/, every line at one speaking level (named soft lines 2.5 dB under), clean head and tail
import sys,wave,glob,os,numpy as np
P=sys.argv[1]; soft=set((sys.argv[2] if len(sys.argv)>2 else '').split(',')); os.makedirs(P+'/vo',exist_ok=True)
for f in sorted(glob.glob(P+'/vo_raw/*.wav')):
    i=os.path.basename(f)[:-4]; w=wave.open(f); s=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768; q=int(.03*s); r=np.sqrt((x[:len(x)//q*q].reshape(-1,q)**2).mean(1)); a=np.sort(r)[len(r)//2:]; l=20*np.log10(np.sqrt((a**2).mean())+1e-9); g=10**((-19.5-(2.5 if i in soft else 0)-l)/20); y=x*min(g,9); lim=.86; y=np.where(np.abs(y)>lim*.75,np.sign(y)*(lim*.75+lim*.25*np.tanh((np.abs(y)-lim*.75)/(lim*.25))),y); n=int(.012*s); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n)
    o=wave.open(f'{P}/vo/{i}.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(s); o.writeframes((y*32767).astype('<i2').tobytes()); o.close()
print(len(glob.glob(P+'/vo/*.wav')),'lines levelled')
