TAIL=9.0
import json,subprocess,re,sys
P='projects/darshan'; subprocess.run([sys.executable,'tools/note_timeline.py',P]+(['--align'] if '--est' not in sys.argv else []),check=True)
J=json.load(open(P+'/story/shots.json')); W=json.load(open(P+'/timeline/words.json'))['words']; off=.0
for x in W: x['start']=round(x['start']-off,3); x['end']=round(x['end']-off,3)
json.dump({'words':W},open(P+'/timeline/words.json','w')); end=round(W[-1]['end']+TAIL,2)
beats=[dict(id=s['id'],start=round(max(0,s['start']-off),3),end=round(min(end,s['end']-off),3),line=s['line']) for s in J['shots']]; beats[0]['start']=0; beats[-1]['end']=end
subprocess.run(['ffmpeg','-y','-v','error','-ss',str(off),'-i',P+'/input/voiceover.wav','-t',str(end),P+'/input/vo.wav'],check=True)
sfx=[]
try:
    import importlib.util; sp=importlib.util.spec_from_file_location('cues',P+'/cues.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); sfx=[dict(name=a,t=round(b,3),gain=c) for a,b,c in m.cues(W,beats,end)]
except FileNotFoundError: pass
json.dump({'duration':end,'sfx':sfx,'shots':[{'id':'film','start':0,'end':end,'line':'','bars':0,'vignette':False,'beats':beats}]},open(P+'/story/shots.json','w'),indent=1)
json.dump(dict(title="darshan",aspect='16:9',resolution='1080p',fps=24,style='theory',captions=False,bars='none',fadeIn=0,fadeOut=0,music=dict(enabled=True,gainDb=-10.5,duckDb=-7,file='input/music.wav'),sfx=dict(enabled=True,gainDb=-4,duckDb=-2,fitVoice=True,underDb=-10,freeDb=-3),loudness=-14,voiceover='input/vo.wav',duration=end),open(P+'/config.json','w'),indent=1)
print('end',end,' '.join(f"{b['id']}:{b['start']:.2f}-{b['end']:.2f}" for b in beats))
