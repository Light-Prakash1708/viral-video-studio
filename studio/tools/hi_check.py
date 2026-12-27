import json,sys,difflib,re,subprocess
from faster_whisper import WhisperModel
P,F=sys.argv[1:3]; a,b=int(sys.argv[3]),int(sys.argv[4]); Q=json.load(open(P+'/build/lines.json'))['lines']; W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
n=lambda s:re.sub(r'[^\u0900-\u097f]','',s).replace('\u093c','').replace('ँ','ं').replace('ः','')
import numpy as np; S=16000; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
K=sys.argv[5].split(',') if len(sys.argv)>5 else None
for q in Q[a:b]:
    if K and q['id'] not in K: continue
    y=x[int(max(0,q['start']-.25)*S):int((q['end']+.3)*S)]; t=' '.join(s.text for s in W.transcribe(y,language='hi',beam_size=3,condition_on_previous_text=False)[0]); r=difflib.SequenceMatcher(None,n(q['hi']),n(t),autojunk=False).ratio(); print(f"{q['id']:4s}{q['who']:10s}{r:.2f}",('| '+t.strip()[:70]+'   <<< '+q['hi'][:60]) if r<.75 else '',flush=True)
