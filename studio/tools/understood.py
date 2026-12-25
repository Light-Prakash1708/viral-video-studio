import sys,re,difflib,json
from faster_whisper import WhisperModel
f,P,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
import subprocess,numpy as np
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
W=[re.sub(r'[^a-z0-9]','',w['word'].lower()) for w in json.load(open(P+'/timeline/words.json'))['words'] if a<=w['start']<b]
h=re.sub(r"[^a-z0-9 ]",'',' '.join(s.text for s in WhisperModel('base.en',compute_type='int8',cpu_threads=2).transcribe(x)[0]).lower()).split()
m=difflib.SequenceMatcher(None,W,h,autojunk=False); print(a,b,'match',round(sum(t.size for t in m.get_matching_blocks())/len(W),3),[(W[i1:i2],h[j1:j2]) for o,i1,i2,j1,j2 in m.get_opcodes() if o!='equal'][:25])
