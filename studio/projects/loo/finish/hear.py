import json,sys,re,difflib
from faster_whisper import WhisperModel
P='/root/growkaz-stickman-studio/projects/loo/build/'; f=sys.argv[1] if len(sys.argv)>1 else P+'mix.wav'
L=json.load(open(P+'lines.json'))['lines']; n=lambda s:re.sub(r"[^a-z0-9']",'',s.lower()); W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=1)
s,_=W.transcribe(f,language='en',beam_size=5,condition_on_previous_text=False,word_timestamps=True); H=[(n(w.word),w.start) for g in s for w in g.words]; T=[(n(w[0]),w[1],l['id']) for l in L for w in l['words']]
m=difflib.SequenceMatcher(None,[h[0] for h in H],[t[0] for t in T],autojunk=False); ok=set(); d=[]
for b in m.get_matching_blocks():
    for k in range(b.size): ok.add(b.b+k); d.append(H[b.a+k][1]-T[b.b+k][1])
print(len(ok),'of',len(T),'words'); 
for l in L: a=[(i,t) for i,t in enumerate(T) if t[2]==l['id']]; x=[t[0] for i,t in a if i not in ok]; x and print(l['id'],'missed',x,'| heard',' '.join(h[0] for h in H if l['start']-.3<h[1]<l['end']+.3))
