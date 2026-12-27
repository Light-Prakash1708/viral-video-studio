"""VoxCPM2 narration (Apache 2.0, English + Hindi). usage: tts_vox.py PROJECT REF.wav "ref text" [--only a1,b2] [--seed N] [--take K]
script.txt: id | gap | acting note || text with | marking a dramatic pause. say.json maps romanised names to Devanagari so they are pronounced properly."""
import sys,os,re,json,time,hashlib,numpy as np; sys.path.insert(0,'/root/vox')
from vx import *
P,REF,RT=sys.argv[1:4]; A=sys.argv; opt=lambda k,d:A[A.index(k)+1] if k in A else d; only=opt('--only','').split(',') if '--only' in A else None; seed=int(opt('--seed','11')); take=opt('--take','')
SAY=json.load(open(P+'/say.json')); CFG=json.load(open(P+'/acting.json')) if os.path.exists(P+'/acting.json') else {}
base=open('/root/vox/base.txt').read().strip()
def say(t):
    for k in sorted(SAY,key=len,reverse=True): t=re.sub(r'\b'+re.escape(k)+r'\b',SAY[k],t)
    return re.sub(r'\s+',' ',t.replace('|',' ')).strip()
L=[]
for l in open(P+'/script.txt'):
    if '||' not in l: continue
    a,t=l.split('||',1); q=[x.strip() for x in a.split('|')]; L.append((q[0],q[2] if len(q)>2 else '',t.strip()))
m=None
for i,note,t in L:
    if only and i not in only: continue
    txt=say(t); h=hashlib.md5((txt+note+str(seed)+base).encode()).hexdigest()[:10]; f=f'{P}/vo_raw/{i}{take}.wav'
    if os.path.exists(f+'.json') and json.load(open(f+'.json')).get('h')==h and not take: continue
    if m is None: m=load(); sr=m.tts_model.sample_rate
    t0=time.time(); torch.manual_seed(seed); w=m.generate(text=f'({base}, {note})'+txt,reference_wav_path=REF,cfg_value=2.0,inference_timesteps=10); w=np.asarray(w,np.float32); sf.write(f,w,sr); json.dump(dict(h=h,dur=len(w)/sr,text=txt,seed=seed),open(f+'.json','w'),ensure_ascii=False); print('take',i+take,'%.1f s in %.0f'%(len(w)/sr,time.time()-t0),flush=True)
print('ALLDONE',flush=True)
