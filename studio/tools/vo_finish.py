"""Check and shape narration takes. usage: vo_finish.py PROJECT [ids...]   raw takes in vo_raw/, shaped lines in vo/
- hears every line back (Whisper) and scores it against the script; Sanskrit/Hindi names are compared by sound
- trims silence and stretches the pause at every | in the script to a dramatic length (PAUSE overrides per line)"""
import sys,os,re,json,difflib,numpy as np,soundfile as sf
P=sys.argv[1]; only=sys.argv[2:]; PA=json.load(open(P+'/pauses.json')) if os.path.exists(P+'/pauses.json') else {}
from faster_whisper import WhisperModel
W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=int(os.environ.get("TH","3"))); os.makedirs(P+'/vo',exist_ok=True); ASR=json.load(open(P+'/vo_raw/asr.json')) if os.path.exists(P+'/vo_raw/asr.json') else {}
nz=lambda s:re.sub(r'[^a-z]','',s.lower())
def snd(s): # rough sound key, so "tattvam"="tat tvam", "mimansa"="mimamsa"
    s=nz(s); 
    for a,b in (('sh','s'),('ch','c'),('th','t'),('dh','d'),('bh','b'),('kh','k'),('gh','g'),('ph','f'),('w','v'),('y','i'),('ee','i'),('oo','u'),('aa','a'),('m','n'),('z','s')): s=s.replace(a,b)
    return re.sub(r'(.)\1+',r'\1',s)
for l in open(P+'/script.txt'):
    if '||' not in l: continue
    a,t=l.split('||',1); i=a.split('|')[0].strip(); f=f'{P}/vo_raw/{i}.wav'
    if (only and i not in only) or not os.path.exists(f): continue
    J=json.load(open(f+'.json')); x,s=sf.read(f,dtype='float32'); x=x if x.ndim==1 else x.mean(1)
    if ASR.get(i,{}).get('h')!=J['h']:
        ws=[(w.word.strip(),round(w.start,3),round(w.end,3)) for g in W.transcribe(f,language='en',word_timestamps=True,beam_size=5)[0] for w in g.words]; ASR[i]=dict(h=J['h'],w=ws); json.dump(ASR,open(P+'/vo_raw/asr.json','w'))
    ws=ASR[i]['w']; ref=[]; cut=[]
    for k in t.split():
        if k=='|': cut.append(len(ref))
        else: ref.append(k)
    A=snd(' '.join(ref)); B=snd(' '.join(w[0] for w in ws)); sc=difflib.SequenceMatcher(None,A,B,autojunk=False).ratio()
    # times of the words either side of each |
    a0=[snd(w) for w in ref]; b0=[snd(w[0]) for w in ws]; kn={}
    for m in difflib.SequenceMatcher(None,a0,b0,autojunk=False).get_matching_blocks():
        for j in range(m.size): kn[m.a+j]=ws[m.b+j][1:]
    e=np.sqrt(np.convolve(x**2,np.ones(int(.02*s))/int(.02*s),'same')); th=max(.004,np.percentile(e,95)*.045); q=e<th
    def quiet(t0,t1): # longest quiet run in a window
        a1,b1=max(0,int(t0*s)),min(len(x),int(t1*s)); best=(0,0); r=None
        for j in range(a1,b1,48):
            if q[j]: r=j if r is None else r
            elif r is not None: best=max(best,(j-r,r)); r=None
        if r is not None: best=max(best,(b1-r,r))
        return best
    ins=[]; note=''; tg=PA.get(i,[]); tg=tg if isinstance(tg,list) else [tg]*9
    for n,cw in enumerate(cut):
        L=[k for k in kn if k<cw]; R=[k for k in kn if k>=cw]
        if not L or not R: note+=' ?cut'; continue
        lo,hi=kn[max(L)],kn[min(R)]; ln,st=quiet(lo[1]-.35-(0 if max(L)==cw-1 else .0),hi[0]+.35)
        if ln<.06*s: note+=' tight%d'%n; st=int((lo[1]+hi[0])/2*s); ln=0
        want=tg[n] if n<len(tg) else .62; add=want-ln/s
        if add>.03: ins.append((st+ln//2,int(add*s)))
        elif add<-.55: ins.append((st+ln//2,int(add*s)))
    y=[]; p=0
    for at,n in sorted(ins):
        if n>0: y+=[x[p:at],np.zeros(n,np.float32)]; p=at
        else: y+=[x[p:at+n//2]]; p=at-n//2
    y=np.concatenate(y+[x[p:]]); on=np.where(np.abs(y)>th*1.2)[0]; y=y[max(0,on[0]-int(.05*s)):on[-1]+int(.22*s)]; k=int(.02*s); y[:k]*=np.linspace(0,1,k); k=int(.12*s); y[-k:]*=np.linspace(1,0,k)
    sf.write(f'{P}/vo/{i}.wav',y,s); json.dump(dict(h=J['h']+str(tg)+'v2'),open(f'{P}/vo/{i}.wav.json','w'))
    print(f"{i:3s} {sc:.2f} {len(y)/s:5.1f}s{note} |"+(' '.join(w[0] for w in ws) if sc<.93 else ''),flush=True)
