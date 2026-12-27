# vo_level.py PROJECT : lift lines that sit too far under the narration (soft lines stay a little softer), in place; the first file is kept as vo_flat.wav
import sys,wave,json,os,shutil,numpy as np
P=sys.argv[1]; f=P+'/input/vo.wav'; k=P+'/input/vo_flat.wav'
if not os.path.exists(k): shutil.copy(f,k)
w=wave.open(k); sr,ch=w.getframerate(),w.getnchannels(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,ch).astype(np.float32)/32768; m=x.mean(1); q=int(.05*sr)
def act(a,b):
    y=m[int(a*sr):int(b*sr)]; r=np.sqrt((y[:len(y)//q*q].reshape(-1,q)**2).mean(1)); r=np.sort(r)[len(r)//3:]; return 20*np.log10(np.sqrt((r**2).mean())+1e-9)
B=[b for b in json.load(open(P+'/story/shots.json'))['shots'][0]['beats'] if b['end']-b['start']>.4]; L=[act(b['start'],b['end']) for b in B]; md=float(np.median(L)); G=np.zeros(len(m),np.float32)
for b,l in zip(B,L):
    soft=md-2.6; g=float(np.clip(soft-l,0,10)) if l<soft else 0
    if g>.4: print(b['id'],round(l,1),'+%.1f dB'%g); G[int((b['start']-.12)*sr):int((b['end']+.02)*sr)]=g
n=int(.1*sr); c=np.cumsum(np.r_[np.zeros(n),G,np.zeros(n)]); G=((c[n:]-c[:-n])/n)[:len(m)]; y=x*(10**(G/20))[:,None]; pk=np.abs(y); lim=.89; y=np.where(pk>lim*.8,np.sign(y)*(lim*.8+(lim*.2)*np.tanh((pk-lim*.8)/(lim*.2))),y)
o=wave.open(f,'w'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr); o.writeframes((y*32767).astype(np.int16).tobytes()); o.close()
