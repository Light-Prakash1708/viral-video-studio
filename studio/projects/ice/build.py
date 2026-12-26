# script + voice -> one continuous 3D shot; sounds are placed on words
import json,subprocess,re,sys,numpy as np
P='projects/ice'; subprocess.run([sys.executable,'tools/note_timeline.py',P,'--align'],check=True)
J=json.load(open(P+'/story/shots.json')); W=json.load(open(P+'/timeline/words.json'))['words']; off=.35 # start fast
w=lambda s:next(x['start'] for x in W if re.sub('[^a-z]','',x['word'].lower()).startswith(s))
for x in W: x['start']=round(x['start']-off,3); x['end']=round(x['end']-off,3)
json.dump({'words':W},open(P+'/timeline/words.json','w'))
end=round(W[-1]['end']+1.3,2); no,exp,pud,but,ins,wr,gl,al=[w(k) for k in ('with','youd','puddle','but','inside','wrapped','glass','almost')]
C=[('whoosh',no-.25,-13),('swish',no+.38,-13),('swish',no+.52,-13),('pop',exp+.0,-15),('sfx/drip.wav',exp+.42,-8),('pop',pud-.1,-12),('sfx/knock.wav',but+.02,-9),('riser',ins-.55,-17),('sfx/theory.wav',ins-.04,-5),('powerup',ins+.25,-17)]+[('swish',ins+.5+k*.13,-18) for k in range(4)]+[('tick',ins+1.0+k*.16,-14) for k in range(4)]+[('ding',al-.02,-13),('shimmer',al+.1,-15)]+[('tick',al+k*.07,-20) for k in range(9)]
json.dump({'duration':end,'sfx':[dict(name=a,t=round(max(0,b),3),gain=c) for a,b,c in C]+[dict(name='sfx/truck.wav',t=0,gain=-13),dict(name='sfx/desert.wav',t=0,gain=-24)],'shots':[{'id':'ice','start':0,'end':end,'line':'','bars':0,'vignette':False}]},open(P+'/story/shots.json','w'),indent=1)
subprocess.run(['ffmpeg','-y','-v','error','-ss',str(off),'-i',P+'/input/voiceover.wav','-t',str(end),P+'/input/vo.wav'],check=True)
json.dump(dict(title='Theory_Mode_style_test',aspect='9:16',resolution='1080p',fps=24,style='theory',captions=False,bars='none',fadeIn=0,fadeOut=0,music=dict(enabled=True,gainDb=-13,duckDb=-6,file='input/music.wav'),sfx=dict(enabled=True,gainDb=-4,duckDb=-2,fitVoice=True,underDb=-10,freeDb=-3),loudness=-14,voiceover='input/vo.wav',duration=end),open(P+'/config.json','w'),indent=1)
print('end',end,{k:round(v,2) for k,v in dict(no=no,exp=exp,pud=pud,but=but,ins=ins,wr=wr,gl=gl,al=al).items()})
