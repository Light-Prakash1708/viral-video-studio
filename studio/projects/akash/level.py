# one loudness for every line, long silences inside a line trimmed to the breath the script asks for
import numpy as np,json,hashlib,os,glob,wave,subprocess,sys
S=24000; T={'nar':-20,'sadhu':-19.8,'anu':-20.8,'kid':-20.8,'garud':-19.8,'tarak':-19.5,'skand':-20.5,'indra':-19,'yudh':-20}
W={l.split('|')[0].strip():l.split('||')[0].split('|')[2].strip() for l in open('script.txt') if '||' in l and not l.startswith('#')}
os.makedirs('vo',exist_ok=True); tot=0
for i,who in W.items():
    f=f'vo_raw/{i}.wav'; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','highpass=f=70,equalizer=f=3000:t=q:w=1.1:g=1.2,acompressor=threshold=-24dB:ratio=2:attack=8:release=150','-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    h=240; e=np.array([np.sqrt((x[j:j+h]**2).mean()) for j in range(0,len(x),h)]); th=max(.0035,e.max()*.028); q=e<th; out=[]; j=0; mx={'e6':1.5,'f7':1.0,'f8':1.0,'a7':.9,'b10':.9,'g3':.95,'c3':.8,'d5':.95}.get(i,.72)
    while j<len(e):
        if q[j]:
            k=j
            while k<len(e) and q[k]: k+=1
            n=k-j; m=int(mx/.01)
            if n>m and j>0 and k<len(e): a=m//2; out.append(x[j*h:(j+a)*h]); out.append(x[(k-(m-a))*h:k*h])
            else: out.append(x[j*h:k*h])
            j=k
        else: out.append(x[j*h:(j+1)*h]); j+=1
    y=np.concatenate(out); e=np.array([np.sqrt((y[j:j+h]**2).mean()) for j in range(0,len(y)-h,h)]); act=e[e>e.max()*.12]; r=20*np.log10(np.sqrt((act**2).mean())); y=y*10**((T[who]-r)/20); pk=np.abs(y).max(); y=np.tanh(y*1.02) if pk>.95 else y
    on=np.where(np.abs(y)>.006)[0]; y=y[max(0,on[0]-int(.03*S)):on[-1]+int(.14*S)]; n=240; y[:n]*=np.linspace(0,1,n); y[-n*8:]*=np.linspace(1,0,n*8)
    o=wave.open(f'vo/{i}.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(S); b=(y.clip(-1,1)*32767).astype('<i2').tobytes(); o.writeframes(b); o.close(); json.dump(dict(h=hashlib.md5(b).hexdigest()[:10],dur=round(len(y)/S,2),score=1.),open(f'vo/{i}.wav.json','w')); tot+=len(y)/S
print('speech',round(tot,1),'s')
