"""el_align.py PROJECT LANG name=firstId-lastId ... : cut long ElevenLabs takes into script lines. Whisper hears every word with its time, the words are matched to the script in order, and each cut is placed in the quietest spot between two lines."""
import sys,re,json,wave,subprocess,difflib,os,numpy as np
from faster_whisper import WhisperModel
P,LANG=sys.argv[1:3]; S=int(os.environ.get('SR','24000')); HP=S//100; L=[]
for l in open(P+'/script.txt'):
    if l.startswith('#') or '||' not in l: continue
    p=[x.strip() for x in l.split('||')]; L.append((p[0].split('|')[0].strip(),p[1],(p[0].split('|')+['','',''])[int(os.environ.get('COL','1'))].strip()))
L=[q for q in L if not os.environ.get('ONLY') or q[2] in os.environ['ONLY'].split(',')]; L=[q[:2] for q in L]; ids=[a for a,_ in L]; T=dict(L); norm=lambda s:[w for w in re.sub(r"[^\w\s']",' ',s.lower().replace('|',' ')).split()]
w=WhisperModel(os.environ.get('WH','small'),device='cpu',compute_type='int8',cpu_threads=2); R={}; os.makedirs(P+'/vo_raw',exist_ok=True)
for a in sys.argv[3:]:
    n,r=a.split('='); x0,x1=r.split('-'); I=ids[ids.index(x0):ids.index(x1)+1]; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{P}/el/{n}.mp3','-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    sg=list(w.transcribe(f'{P}/el/{n}.mp3',language=LANG,beam_size=5,word_timestamps=True,condition_on_previous_text=False)[0]); W=[(norm(q.word),q.start,q.end) for s in sg for q in s.words]; hw=[(t,a,b) for k,a,b in W for t in k]; sw=[(t,i) for i in I for t in norm(T[i])]
    m=difflib.SequenceMatcher(None,[t for t,_,_ in hw],[t for t,_ in sw],autojunk=False); tm={}
    for b in m.get_matching_blocks():
        for k in range(b.size): tm[b.b+k]=hw[b.a+k][1:]
    pos=0; E={}
    for i in I: k=len(norm(T[i])); g=[tm[j] for j in range(pos,pos+k) if j in tm]; E[i]=(g[0][0],g[-1][1],len(g)/k) if g else None; pos+=k
    for q,i in enumerate(I):     # a line nobody recognised: it lies between its neighbours
        if E[i] is None: pv=next((E[I[z]][1] for z in range(q-1,-1,-1) if E[I[z]]),0.); nx=next((E[I[z]][0] for z in range(q+1,len(I)) if E[I[z]]),len(x)/S); E[i]=(pv+.35,max(pv+.6,nx-.35),0.); print(i,'placed between neighbours')
    h=int(.02*S); env=np.array([np.sqrt((x[j:j+h]**2).mean()) for j in range(0,len(x),h)]); c=[0.]
    for p,q in zip(I,I[1:]):
        a0,b0=E[p][1]-.15,E[q][0]+.1; j0,j1=int(a0/.02),max(int(a0/.02)+3,int(b0/.02)); sm=np.convolve(env,np.ones(9)/9,'same'); v=sm[j0:j1]; th=max(v.min()*1.6,1e-4); best=(0,0); run=0
        for j,z in enumerate(v):
            run=run+1 if z<=th else 0
            if run>best[0]: best=(run,j)
        c.append((j0+best[1]-best[0]/2)*.02)
    c.append(len(x)/S)
    for k,i in enumerate(I):
        y=x[int(c[k]*S):int(c[k+1]*S)]; e=np.array([np.abs(y[j:j+HP]).max() for j in range(0,len(y),HP)]); q=np.where(e>.012)[0]; y=y[max(0,q[0]*HP-5*HP):min(len(y),q[-1]*HP+15*HP)].copy(); f=min(2*HP,len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
        o=wave.open(f'{P}/vo_raw/{i}.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(S); o.writeframes((y.clip(-1,1)*32767).astype('<i2').tobytes()); o.close(); json.dump(dict(text=T[i],score=round(E[i][2],2),src=n,h=__import__('hashlib').md5(open(f'{P}/vo_raw/{i}.wav','rb').read()).hexdigest()[:10]),open(f'{P}/vo_raw/{i}.wav.json','w')); print(i,'%.2f s'%(len(y)/S),'match %.2f'%E[i][2],flush=True)
