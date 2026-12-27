# new effect cues without a new alignment
import json,importlib.util; P='projects/darshan'
sp=importlib.util.spec_from_file_location('cues',P+'/cues.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
J=json.load(open(P+'/story/shots.json')); W=json.load(open(P+'/timeline/words.json'))['words']; J['sfx']=[dict(name=a,t=round(b,3),gain=c) for a,b,c in m.cues(W,J['shots'][0]['beats'],J['duration'])]; json.dump(J,open(P+'/story/shots.json','w'),indent=1); print(len(J['sfx']),'cues')
