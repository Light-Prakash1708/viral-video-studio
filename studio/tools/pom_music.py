"""Story-mapped score: orchestra (sampled) + groove (beats) in one key, from shot ids. usage: pom_music.py PROJECT"""
import json,sys,subprocess,os
P=sys.argv[1]; J=json.load(open(P+'/story/shots.json')); S={s['id']:s for s in J['shots']}; W=json.load(open(P+'/timeline/words.json'))['words']; D=J['duration']
T=lambda i: next((s['start'] for k,s in S.items() if k==i or k.startswith(i+'_')))
def wt(i,w):
    a=T(i); return next((x['start'] for x in W if x['start']>=a-.1 and x['word'].lower().strip('.,?!').startswith(w)),a)
KIT=os.path.expanduser('~/.claude/skills/viral-video-studio/tools/')
M=json.load(open(P+'/story/music.json'))
def t(x): # "a03", "a08+0.4", "e04@enough-0.2"
    import re; m=re.match(r'(\w+?)(?:@(\w+))?([+-][\d.]+)?$',x); b=D if m[1]=='end' else wt(m[1],m[2]) if m[2] else T(m[1]); return round(b+float(m[3] or 0),2)
o=dict(key=M['key'],bpm=M['bpm'],seed=M.get('seed',7),sections=[],events=[]); g=dict(key=M['key'],seed=M.get('seed',7),sections=[],events=[])
for a,b,mood,e in M['orchestra']: o['sections'].append(dict(start=max(0,t(a)),end=t(b),mood=mood,energy=e))
for a,b,st,e in M['groove']: g['sections'].append(dict(start=t(a),end=t(b),style=st,energy=e))
for a,ty,d in M['events']: 
    o['events'].append(dict(t=t(a),type=ty,dur=d))
    if ty=='drop': g['events'].append(dict(t=t(a),type='stop',dur=d))
B=P+'/build'; os.makedirs(B,exist_ok=True); json.dump(o,open(B+'/orch.json','w')); json.dump(g,open(B+'/groove.json','w'))
ps=[subprocess.Popen([sys.executable,KIT+'orchestra.py',B+'/orch.json',B+'/orch.wav',str(D)])]
F=[]  # each beat section is its own short render, all in parallel
for i,x in enumerate(g['sections']):
    d=x['end']-x['start']; ev=[dict(e,t=e['t']-x['start']) for e in g['events'] if x['start']<=e['t']<x['end']]
    json.dump(dict(key=g['key'],seed=g['seed'],sections=[dict(x,start=0,end=d)],events=ev),open(f'{B}/g{i}.json','w')); F.append((f'{B}/g{i}.wav',x['start'],d)); ps.append(subprocess.Popen([sys.executable,KIT+'groove.py',f'{B}/g{i}.json',F[-1][0],str(d)]))
assert all(p.wait()==0 for p in ps)
fc=''.join(f"[{i+1}:a]atrim=0:{d},loudnorm=I=-19:TP=-3:LRA=9,afade=t=in:d=0.4,afade=t=out:st={max(0,d-.8)}:d=0.8,adelay={int(st*1000)}:all=1[g{i}];" for i,(f,st,d) in enumerate(F))
subprocess.run(['ffmpeg','-y','-v','error','-i',B+'/orch.wav']+[q for f,_,_ in F for q in ('-i',f)]+['-filter_complex',fc+'[0:a]'+''.join(f'[g{i}]' for i in range(len(F)))+f"amix={len(F)+1}:normalize=0:duration=first,alimiter=limit=0.9[o]",'-map','[o]','-ar','48000','-ac','2',P+'/input/music.wav'],check=True); print('music ok',D)
