# tempo.py PROJECT default id=x ... : time-stretch the chosen takes (pitch kept), trims very long inner pauses
import sys,os,json,subprocess,shutil,glob,hashlib
P=sys.argv[1]; d=float(sys.argv[2]); X=dict((a.split('=')[0],float(a.split('=')[1])) for a in sys.argv[3:]); os.makedirs(P+'/vo_raw',exist_ok=True)
for l in open(P+'/script.txt'):
    if '||' not in l: continue
    k=l.split('|')[0].strip(); f=f'{P}/vo/{k}.wav'; j=json.load(open(f+'.json')); raw=f"{P}/vo_raw/{k}_{j.get('src',j['h'])}.wav"
    if not os.path.exists(raw): shutil.copy(f,raw); j['src']=j['h']
    t=X.get(k,d); subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-af',f'rubberband=tempo={t}:pitchq=quality:transients=smooth' if t!=1 else 'anull',f],check=True); j['h']=hashlib.md5(f"{j['src']}{t}".encode()).hexdigest()[:10]; json.dump(j,open(f+'.json','w'))
