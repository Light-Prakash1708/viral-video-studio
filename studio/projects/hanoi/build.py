TAIL=1.05
import json,subprocess,re,sys
P='projects/hanoi'; subprocess.run([sys.executable,'tools/note_timeline.py',P]+(['--align'] if '--est' not in sys.argv else []),check=True)
J=json.load(open(P+'/story/shots.json')); W=json.load(open(P+'/timeline/words.json'))['words']; off=.45
for x in W: x['start']=round(x['start']-off,3); x['end']=round(x['end']-off,3)
json.dump({'words':W},open(P+'/timeline/words.json','w')); end=round(W[-1]['end']+TAIL,2)
beats=[dict(id=s['id'],start=round(max(0,s['start']-off),3),end=round(min(end,s['end']-off),3),line=s['line']) for s in J['shots']]; beats[0]['start']=0; beats[-1]['end']=end
subprocess.run(['ffmpeg','-y','-v','error','-ss',str(off),'-i',P+'/input/voiceover.wav','-t',str(end),P+'/input/vo.wav'],check=True)
import numpy as np,wave
sys.path[:0]=[P,'audio']
from voicefx import apply
from dsp import SR,write_wav
_b={b['id']:b for b in beats}; vo=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P+'/input/vo.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
_q=[w['start'] for w in W if w['word']=='kills.'][0]; vo=apply(vo,SR,[(_b['h4_2']['start']+.04,_q+.62,'radio',.86),(_b['h5_2']['start']+.02,_b['h5_2']['end']-.02,'crier',.80),(_b['h8_1']['start']+.02,_b['h8_2']['end']-.02,'stage',.75)]); write_wav(P+'/input/vo.wav',np.stack([vo,vo],1).astype(np.float32))
sfx=[]
try:
    import importlib.util; sp=importlib.util.spec_from_file_location('cues',P+'/cues.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); sfx=m.cues(W,beats,end)
except FileNotFoundError: pass
json.dump({'duration':end,'sfx':sfx,'shots':[{'id':'film','start':0,'end':end,'line':'','bars':0,'vignette':False,'beats':beats}]},open(P+'/story/shots.json','w'),indent=1)
json.dump(dict(title='hanoi',aspect='9:16',resolution='1080p',fps=24,style='theory',captions=False,bars='none',fadeIn=0,fadeOut=0,music=dict(enabled=True,gainDb=-15,duckDb=-7,file='input/music.wav'),sfx=dict(enabled=True,gainDb=-4,duckDb=-2,fitVoice=True,underDb=-10,freeDb=-3),loudness=-14,voiceover='input/vo.wav',duration=end),open(P+'/config.json','w'),indent=1)
print('end',end,' '.join(f"{b['id']}:{b['start']:.2f}-{b['end']:.2f}" for b in beats))
