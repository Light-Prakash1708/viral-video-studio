# words.py PROJECT LANG : when each word is spoken inside every line of vo/ -> build/words.json {id: [[word, start, end]...]}
import sys,json,glob,os
from faster_whisper import WhisperModel
P,l=sys.argv[1:3]; m=WhisperModel(sys.argv[3] if len(sys.argv)>3 else 'base.en',compute_type='int8',cpu_threads=2); O={}
for f in sorted(glob.glob(P+'/vo/*.wav')): O[os.path.basename(f)[:-4]]=[[w.word.strip(),round(w.start,2),round(w.end,2)] for s in m.transcribe(f,language=l,word_timestamps=True,beam_size=1)[0] for w in s.words]
json.dump(O,open(P+'/build/words.json','w')); print(len(O),'lines',sum(map(len,O.values())),'words')
