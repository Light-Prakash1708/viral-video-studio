# shouts.py : the small street voices between the lines. Writes build/shout.json (when, and how wide the mouth is) for the film and the mix, and cuts the ElevenLabs sounds to sfx/e_*.wav
import json,subprocess,wave,numpy as np
H='projects/autono/'; S=48000; J=json.load(open(H+'build/lines.json')); L={q['id']:q for q in J['lines']}
def rd(f,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def wr(f,y): w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
e=lambda i:L[i]['end']; wd=lambda i,x,n=0:[z[1] for z in L[i]['words'] if z[0].lower().startswith(x)][n]
# name: (take, from, to, tempo, starts at, level)
Q=dict(hello=('hello',0,.70,1.12,e('b2')-.06,.9),koi=('koi',0,.86,1.12,e('b2')+.58,1.),bhaiya=('bhaiya',.12,1.22,1.12,e('d1')-.02,.75),ruko=('ruko',.80,1.99,1.18,e('d1')+.12,.85),arre=('arre',0,1.23,1.15,e('d4')-.22,1.),ahh=('ahh',2.15,3.09,1.45,e('e1')-.06,.55),rule=('rule',0,1.62,1.36,e('e2')-.12,1.),yawn=('yawn',.15,1.2,1.25,wd('c2','wait')+.36,.55),snore=('snore',0,1.08,1.05,e('c2')-.18,.5))
O={}
for k,(f,a,b,tp,t0,g) in Q.items():
    x=rd(H+f'el/lines/{f}.wav',f'atrim={a}:{b},asetpts=N/SR/TB,atempo={tp}'); n=min(480,len(x)//4); x[:n]*=np.linspace(0,1,n); x[-n*2:]*=np.linspace(1,0,n*2); h=S//50; r=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); x*=.105/np.sqrt((x[np.abs(x)>.01]**2).mean())*g; x=np.tanh(x*1.4)/1.4; wr(H+f'build/sh_{k}.wav',x); m=[float(np.sqrt((x[int(i*S/24):int((i+1)*S/24)+1]**2).mean())) for i in range(int(len(x)/S*24)+1)]; p=max(m); O[k]=dict(t=round(float(t0),3),d=round(len(x)/S,3),m=[round(min(1,v/p*1.05),2) for v in m]); print(k,O[k]['t'],'+',O[k]['d'],end=' | ')
json.dump(O,open(H+'build/shout.json','w'))
C=dict(street=(0,20,0),autogo=(1.5,9,0),horn2=(0,1.3,0),horn=(.78,1.35,0),stamp=(.08,1.1,0),crowd=(.32,3.2,0),lane=(0,12,0),gascoin=(.16,1.8,0),sting=(0,2.6,0),ice=(.6,3.4,0),click=(.95,1.25,0),shing=(3.0,3.6,0),scratch=(.36,2.2,0),register=(0,2.2,0),shehnai=(.08,2.4,0),tabla=(0,2.6,1),punch=(0,1.3,0),runners=(3.3,5.6,0),slow=(0,1.9,0))
for k,(a,b,rev) in C.items():
    x=rd(H+f"el/sfx/{dict(autogo='auto_go',click='shades',shing='shades',tabla='tablaroll',punch='punchwhoosh',slow='slowdown',horn='horn2').get(k,k)}.mp3"); x=x[int(a*S):int(b*S)]; x=x[::-1].copy() if rev else x; n=min(240,len(x)//6); x[:n]*=np.linspace(0,1,n); m=min(int(.12*S),len(x)//3); 
    if not rev: x[-m:]*=np.linspace(1,0,m)
    wr(H+f'sfx/e_{k}.wav',x*.8/np.abs(x).max())
