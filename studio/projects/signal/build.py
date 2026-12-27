# timeline for the animation: line times from drama.py, plus how wide each mouth is on every frame, measured from the real voice
import json,wave,re,numpy as np
P='projects/signal'; J=json.load(open(P+'/build/lines.json')); F=24; mo={}
for q in J['lines']:
    w=wave.open(f"{P}/vo/{q['id']}.wav"); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; S=w.getframerate(); n=int(S/F); e=np.array([np.sqrt((x[i:i+n*2]**2).mean()) for i in range(0,len(x),n)]); m=np.percentile(e,92); e=np.clip((e/m-.16)/.84,0,1)**.8; k=np.array([.25,.5,.25]); e=np.convolve(np.pad(e,1),k,'valid'); mo[q['id']]=[round(float(v),2) for v in e]
end=round(J['end'],2); json.dump(mo,open(P+'/build/mouth.json','w')); json.dump({'words':[]},open(P+'/timeline/words.json','w'))
json.dump({'duration':end,'sfx':[],'shots':[{'id':'film','start':0,'end':end,'line':'','bars':0,'vignette':False,'beats':[dict(id=q['id'],start=q['start'],end=q['end'],line=q['cap'],who=q['who']) for q in J['lines']]}]},open(P+'/story/shots.json','w'),indent=1,ensure_ascii=False)
json.dump(dict(title='signal',aspect='16:9',resolution='1080p',fps=F,style='theory',captions=False,bars='none',fadeIn=0,fadeOut=0,music=dict(enabled=False),sfx=dict(enabled=False),loudness=-14,voiceover='build/drama.wav',duration=end),open(P+'/config.json','w'),indent=1); print('end',end)
