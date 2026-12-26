# score mapped to the beats
import json,os,subprocess,sys,shutil
P='projects/speedcam'; M='/root/media/scmusic'; os.makedirs(M+'/story',exist_ok=True); os.makedirs(M+'/timeline',exist_ok=True); os.makedirs(M+'/input',exist_ok=True)
J=json.load(open(P+'/story/shots.json')); json.dump(dict(duration=J['duration'],shots=J['shots'][0]['beats']),open(M+'/story/shots.json','w')); shutil.copy(P+'/timeline/words.json',M+'/timeline/words.json'); json.dump(dict(title='m'),open(M+'/config.json','w'))
json.dump(dict(key='C',bpm=112,seed=31,orchestra=[['s1','s2','curious',.7],['s2','s4','tension',.5],['s4','s6','curious',.6],['s6','s7','curious',.75],['s7','s8','wonder',.8],['s8','s10','triumph',.6],['s10','s12','triumph',.75],['s13','s14','mystery',.6],['s14','s15','sad',.35],['s15','end','warm',.7]],
 groove=[['s1','s4','pop',.6],['s4','s7','pop',.7],['s7','s8','synthwave',.7],['s8','s12','pop',.85],['s13','s14','synthwave',.55],['s15','end','pop',.6]],events=[['s12','drop',2.0]]),open(M+'/story/music.json','w'))
subprocess.run([sys.executable,'tools/pom_music.py',M],check=True); shutil.copy(M+'/input/music.wav',P+'/input/music.wav'); print('music ok')
