import json,os,subprocess,sys,shutil
P='projects/promise'; M='/root/media/prmusic'; [os.makedirs(M+q,exist_ok=True) for q in('/story','/timeline','/input')]
J=json.load(open(P+'/story/shots.json')); json.dump(dict(duration=J['duration'],shots=J['shots'][0]['beats']),open(M+'/story/shots.json','w')); shutil.copy(P+'/timeline/words.json',M+'/timeline/words.json'); json.dump(dict(title='p'),open(M+'/config.json','w'))
json.dump(dict(key='A',bpm=100,seed=23,orchestra=[['r1_1','r3_1','curious',.6],['r3_1','r4_1','curious',.45],['r4_1','r6_1','sad',.65],['r6_1','r7','tension',.6],['r7','r9_1','wonder',.5],['r9_1','r10_1','curious',.5],['r10_1','r11_1','wonder',.65],['r11_1','r12_1','triumph',.85],['r12_1','end','warm',.75]],
 groove=[['r1_1','r4_1','pop',.62],['r6_2','r7','trap',.45],['r7','r10_1','pop',.7],['r10_1','r11_1','pop',.8],['r11_1','r12_1','epic',.75],['r12_1','end','pop',.55]],events=[['r4_1','drop',1.2],['r6_1','drop',1.0],['r12_2','drop',.8]]),open(M+'/story/music.json','w'))
subprocess.run([sys.executable,'tools/pom_music.py',M],check=True); shutil.copy(M+'/input/music.wav',P+'/input/music.wav'); print('music ok')
