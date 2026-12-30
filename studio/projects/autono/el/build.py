# build.py : ElevenLabs takes -> one file per script line in vo_long/ (three drivers say the three nos; "Easy!" is yours)
import json,shutil,hashlib,numpy as np,wave
H='projects/autono/'; S=48000
def rw(f): w=wave.open(f); assert w.getframerate()==S,f; return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
def lv(x,db=-19): h=S//50; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); return x*10**((db-20*np.log10(np.percentile(e,82)+1e-6))/20)
def pk(x,m=.89): p=np.abs(x).max(); return x*min(1,m/p)
Z=lambda d:np.zeros(int(d*S),np.float32); T={l.split('|')[0].strip():l.split('||')[1].strip() for l in open(H+'script.txt') if '||' in l and l[0]!='#'}
ln=lambda k,db=-18:lv(rw(H+f'el/lines/{k}.wav'),db); nar=lambda i,n='N2':lv(rw(H+f'el/{n}/{i}.wav'))
O={i:nar(i,'N1' if i=='d2' else 'N2') for i in 'a1 a3 a4 b2 c1 c2 c3 d1 d2 d3 e1 e2 e3 f1'.split()}
O['b1']=np.concatenate([nar('b1'),Z(.02),ln('easy',-17)]); pop=lambda x,d:np.concatenate([x[:int(d*S)]*np.concatenate([np.ones(int(d*S)-2400),np.linspace(1,0,2400)])]) if len(x)>d*S else x; O['a2']=np.concatenate([pop(ln('no_star'),.62),Z(.07),pop(ln('no_baba'),.46),Z(.07),pop(ln('no_motu'),.66)]); O['d4']=ln('no3',-17); O['f2']=ln('where'); O['f3']=ln('umm4',-18)
for i,x in O.items():
    x=pk(x); w=wave.open(H+f'vo_long/{i}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((x.clip(-1,1)*32767).astype('<i2').tobytes()); w.close(); json.dump(dict(text=T[i],src='el',h='el'+hashlib.md5(x.tobytes()).hexdigest()[:10]),open(H+f'vo_long/{i}.wav.json','w')); print(i,'%.2f'%(len(x)/S),end=' ')
