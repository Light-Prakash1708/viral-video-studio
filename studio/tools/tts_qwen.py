"""Directed narration with Qwen3-TTS (free, local). usage: tts_qwen.py PROJECT SPEAKER [ids...]
Directions per line live in PROJECT/acting.json {"id": "instruction"}; several takes, best one kept by speech check + pace."""
import sys,os,json,re,difflib,hashlib,time
import numpy as np, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
P,SPK=sys.argv[1:3]; only=set(sys.argv[3:]); torch.set_num_threads(int(os.environ.get('TH','3')))
A=json.load(open(P+'/acting.json')); base=A['base']; SAY=A.get('say',{})
SPK0,base0=SPK,base; WHO={h.split('|')[0].strip():([x.strip() for x in h.split('|')]+['','',''])[2] for h,t in (l.split('||',1) for l in open(P+'/script.txt') if '||' in l)}
L=[(h.split('|')[0].strip(),re.sub(r'\s*\|\s*',' ',t.strip())) for h,t in (l.split('||',1) for l in open(P+'/script.txt') if '||' in l)]
from faster_whisper import WhisperModel
W=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=3); m=None
nz=lambda s:re.sub('[^a-z ]','',s.lower().replace('-',' '))
NUM={'60':'sixty','10':'ten','40':'forty','5':'five','1':'one','2':'two','3':'three'}
def fix(h): return re.sub(r'\d+',lambda q:NUM.get(q[0],q[0]),h)
for i,(k,t) in enumerate(L):
    if only and k not in only: continue
    who=WHO.get(k,''); wv=A.get('who',{}).get(who,{}); SPK=wv.get('spk',SPK0); base=wv.get('base',base0)      # other voices in the film
    ins=base+' '+A.get(k,''); h=hashlib.md5((t+ins+SPK+str(A.get('take',{}).get(k,0))).encode()).hexdigest()[:10]; f=f'{P}/vo/{k}.wav'
    if os.path.exists(f+'.json') and json.load(open(f+'.json'))['h']==h: continue
    if m is None: m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice",device_map="cpu",dtype=getattr(torch,os.environ.get('DT','float32')))
    s=t
    for a,b in SAY.items(): s=s.replace(a,b)
    best=None; base_j=0
    for att in range(int(os.environ.get('RETRY','1'))):
        torch.manual_seed(100+i+977*att+31*A.get('take',{}).get(k,0)); T=time.time(); n=int(os.environ.get('N','3')); ws,sr=m.generate_custom_voice(text=[s]*n,speaker=[SPK]*n,language=["English"]*n,instruct=[ins]*n)
        for j,w in enumerate(ws,base_j):
            w=np.asarray(w,np.float32); e=np.abs(w); ix=np.where(e>.012)[0]; w=w[max(0,ix[0]-int(.04*sr)):min(len(w),ix[-1]+int(.12*sr))]; sf.write(f+'.t.wav',w,sr)
            seg,_=W.transcribe(f+'.t.wav',language='en',word_timestamps=True); q=[x for g in seg for x in g.words]; hyp=fix(' '.join(x.word for x in q)); r=difflib.SequenceMatcher(None,nz(t).split(),nz(hyp).split()).ratio(); c=float(np.mean([x.probability for x in q])) if q else 0
            wps=len(t.split())/(len(w)/sr); tgt=A.get('pace',2.9); gaps=max([0]+[b.start-a.end for a,b in zip(q,q[1:])]); sc=r+.3*c-.12*abs(wps-tgt)-max(0,gaps-.75)*.5; sf.write(f'{P}/vo/{k}.take{j}.wav',w,sr)
            if best is None or sc>best[0]: best=(sc,j,w,hyp,round(r,2),round(c,2),round(wps,2),round(gaps,2))
        base_j+=n
        if best[4]>=.9 and best[7]<=1.05 and abs(best[6]-A.get('pace',2.9))<=.75: break
    sf.write(f,best[2],sr); json.dump(dict(h=h,score=best[4],conf=best[5],dur=round(len(best[2])/sr,2),wps=best[6],hyp=best[3],take=best[1]),open(f+'.json','w')); os.remove(f+'.t.wav'); print(k,'take',best[1],'dur',round(len(best[2])/sr,2),'match',best[4],'conf',best[5],'wps',best[6],'gap',best[7],round(time.time()-T),'s',flush=True)
print('DONE',flush=True)
