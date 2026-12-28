"""lines3d.py PROJECT [--est] : place every line of the script in time, with word times, into build/lines.json"""
import json,re,os,sys,difflib,numpy as np
P='projects/'+[a for a in sys.argv[1:] if a[0]!='-'][0]; SR=48000; EST='--est' in sys.argv; T=float(next((a[7:] for a in sys.argv if a.startswith('--head=')),0.9)); BEF='--before' in sys.argv; TAIL=float(next((a[7:] for a in sys.argv if a.startswith('--tail=')),1.2)); out=[]; cache={}
CF=P+'/build/align.json'; cache=json.load(open(CF)) if os.path.exists(CF) else {}
import glob
for f_ in glob.glob(P+'/build/align_*.json'): cache.update(json.load(open(f_)))
L=[]
for l in open(P+'/script.txt'):
    if '||' in l and l[0]!='#': h,t=l.rstrip('\n').split('||',1); i,g,w=[x.strip() for x in h.split('|')][:3]; L.append((i,float(g),w,t.strip()))
W=None; V=np.zeros(0,'f4'); parts=[]
def cl(x): return re.sub(r"[^a-z0-9']",'',x.lower())
def align(i,f,ws):
    global W
    import soundfile as sf
    h=json.load(open(f+'.json'))['h']
    if cache.get(i,{}).get('h')==h and cache[i]['n']==len(ws): return cache[i]['w']
    if W is None:
        from faster_whisper import WhisperModel; W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=3)
    seg,_=W.transcribe(f,language='en',word_timestamps=True,initial_prompt=' '.join(ws)); q=[(cl(x.word),x.start,x.end) for s in seg for x in s.words]; a,sr=sf.read(f); D=len(a)/sr
    m=difflib.SequenceMatcher(None,[cl(x) for x in ws],[x[0] for x in q]); R=[None]*len(ws)
    for b in m.get_matching_blocks():
        for k in range(b.size): R[b.a+k]=[q[b.b+k][1],q[b.b+k][2]]
    k=0
    while k<len(ws):                                                     # fill words the ear missed from their neighbours
        if R[k] is None:
            j=k
            while j<len(ws) and R[j] is None: j+=1
            a0=R[k-1][1] if k else 0.; b0=R[j][0] if j<len(ws) else D; n=j-k
            for z in range(n): R[k+z]=[a0+(b0-a0)*z/n,a0+(b0-a0)*(z+1)/n]
            k=j
        else: k+=1
    R=[[round(x,3),round(y,3)] for x,y in R]; cache[i]=dict(h=h,n=len(ws),w=R); return R
for i,g,w,t in L:
    if BEF: T+=g if out else 0
    toks=t.replace('|',' ').split(); f=f'{P}/vo/{i}.wav'
    if not EST and os.path.exists(f+'.json'):
        import soundfile as sf; a,sr=sf.read(f); D=len(a)/sr; R=align(i,f,toks); parts.append((T,f))
    else:
        R=[]; x=0.
        for seg in t.split('|'):
            for z in seg.split(): d=.12+.052*len(z); R.append([round(x,3),round(x+d,3)]); x+=d+(.22 if z[-1] in '.!?' else .1 if z[-1]==',' else .02)
            x+=.35
        D=x-.3
    out.append(dict(id=i,who=w,text=t.replace(' | ',' '),start=round(T,3),end=round(T+D,3),words=[[z,round(T+a,3),round(T+b,3)] for z,(a,b) in zip(toks,R)])); T+=D+(0 if BEF else g)
MO={}
for t0,f in parts:                                                   # how wide the mouth is, 24 times a second
    import soundfile as sf; a,sr=sf.read(f); a=a if a.ndim==1 else a.mean(1); n=sr//24; e=np.array([np.sqrt((a[k*n:(k+1)*n]**2).mean()+1e-9) for k in range(len(a)//n+1) if len(a[k*n:(k+1)*n])]); e=np.clip((e/np.percentile(e,93)-.08)/.92,0,1)**.8*.78; MO[os.path.basename(f)[:-4]]=[round(float(x),2) for x in np.convolve(e,[.2,.6,.2],'same')]
json.dump(MO,open(P+'/build/mouth.json','w')); json.dump(cache,open(CF,'w')); dur=round(T+TAIL,2); json.dump(dict(duration=dur,lines=out),open(P+'/build/lines.json','w'),ensure_ascii=False)
json.dump({'duration':dur,'shots':[{'id':'film','start':0,'end':dur,'line':'','bars':0,'vignette':False}]},open(P+'/story/shots.json','w')); json.dump({'words':[]},open(P+'/timeline/words.json','w'))
json.dump(dict(title=P.split('/')[1],aspect='16:9',resolution='1080p',fps=24,style='theory',captions=False,bars='none',fadeIn=0,fadeOut=0,music=dict(enabled=False),sfx=dict(enabled=False),loudness=-14,voiceover='build/mix.wav',duration=dur),open(P+'/config.json','w'),indent=1)
print('duration',dur,' '.join(f"{x['id']}:{x['start']:.1f}" for x in out))
