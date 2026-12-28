"""align3d.py PROJECT SHARD OF : word times of finished voice lines, several copies side by side; lines3d.py reads the result"""
import json,re,os,sys,difflib,numpy as np, soundfile as sf
from faster_whisper import WhisperModel
P='projects/'+sys.argv[1]; k,n=int(sys.argv[2]),int(sys.argv[3]); cl=lambda x:re.sub(r"[^a-z0-9']",'',x.lower()); W=None; O=f'{P}/build/align_{k}.json'; out=json.load(open(O)) if os.path.exists(O) else {}
L=[(h.split('|')[0].strip(),t.strip()) for h,t in (l.rstrip('\n').split('||',1) for l in open(P+'/script.txt') if '||' in l)][k::n]
for i,t in L:
    f=f'{P}/vo/{i}.wav'
    if not os.path.exists(f+'.json'): continue
    h=json.load(open(f+'.json'))['h']; ws=t.replace('|',' ').split()
    if out.get(i,{}).get('h')==h and out[i]['n']==len(ws): continue
    W=W or WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2); a,sr=sf.read(f,dtype='float32'); D=len(a)/sr
    R=None
    for kw in (dict(beam_size=1,initial_prompt=' '.join(ws)),dict(beam_size=3)):      # a second listen without the script when the first one skipped words
        seg,_=W.transcribe(f,language='en',word_timestamps=True,condition_on_previous_text=False,**kw); q=[(cl(x.word),x.start,x.end) for s in seg for x in s.words]; m=difflib.SequenceMatcher(None,[cl(x) for x in ws],[x[0] for x in q],autojunk=False); R1=[None]*len(ws)
        for b in m.get_matching_blocks():
            for z in range(b.size): R1[b.a+z]=[q[b.b+z][1],q[b.b+z][2]]
        if R is None or sum(r is not None for r in R1)>sum(r is not None for r in R): R=R1
        if sum(r is not None for r in R)/len(R)>=.85: break
    ok=sum(r is not None for r in R)/len(R); j=0
    while j<len(ws):
        if R[j] is None:
            e=j
            while e<len(ws) and R[e] is None: e+=1
            a0=R[j-1][1] if j else 0.; b0=R[e][0] if e<len(ws) else D; c=e-j
            for z in range(c): R[j+z]=[a0+(b0-a0)*z/c,a0+(b0-a0)*(z+1)/c]
            j=e
        else: j+=1
    out[i]=dict(h=h,n=len(ws),w=[[round(x,3),round(y,3)] for x,y in R]); json.dump(out,open(O,'w')); print(i,round(ok,2),'heard:' if ok<.85 else '',' '.join(x[0] for x in q) if ok<.85 else '',flush=True)
