"""force3d.py PROJECT : letter-level forced alignment (wav2vec2 CTC) of every line of a finished build/lines.json. Rewrites the word times in place; numbers are spelled out as in the script, so every word is found."""
import sys,json,re,wave,numpy as np,torch
from torchaudio.functional import forced_align,merge_tokens,resample
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
N='facebook/wav2vec2-base-960h'; P='projects/'+sys.argv[1]; torch.set_num_threads(4); pr=Wav2Vec2Processor.from_pretrained(N); M=Wav2Vec2ForCTC.from_pretrained(N).eval(); V=pr.tokenizer.get_vocab()
J=json.load(open(P+'/build/lines.json')); big=[]
for q in J['lines']:
    w=wave.open(f"{P}/vo/{q['id']}.wav"); r=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768; dur=len(x)/r
    y=resample(torch.tensor(x),r,16000); y=(y-y.mean())/(y.std()+1e-6)
    with torch.no_grad(): lp=torch.log_softmax(M(y[None]).logits,-1)
    W=[re.sub(r"[^A-Z']",'',z[0].upper()) for z in q['words']]; T=[]; own=[]
    for k,z in enumerate(W):
        for c in z: T.append(V[c]); own.append(k)
        if k<len(W)-1: T.append(V['|']); own.append(-1)
    a,sc=forced_align(lp,torch.tensor([T]),blank=V['<pad>']); sp=merge_tokens(a[0],sc[0].exp(),blank=V['<pad>']); f=dur/lp.shape[1]; assert len(sp)==len(T),(q['id'],len(sp),len(T))
    h=r//100; env=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); env=np.convolve(env,np.ones(3)/3,'same'); top=np.percentile(env,95); on=env>top*.10; ed=np.flatnonzero(np.diff(np.r_[0,on.astype(int),0])); bur=[[a,b] for a,b in zip(ed[::2],ed[1::2])]; m=[]
    for a,b in bur:
        if m and a-m[-1][1]<4: m[-1][1]=b
        else: m.append([a,b])
    m=[(a*.01,b*.01) for a,b in m if b-a>8]; same=len(set(W))==1 and len(m)==len(W); prev=0.
    for k,z in enumerate(q['words']):
        S=[s for s,o in zip(sp,own) if o==k]; t0=S[0].start*f; t1=S[-1].end*f+.03
        if same: t0,t1=m[k]
        else:                                  # the letters fire late: walk back to where the sound of the word begins
            j=int(t0*100); lo=max(int(prev*100),j-32); c=[i for i in range(lo,min(j,len(env))) if env[i]<top*.09]; t0=(max(c)+1)*.01 if c else max(prev,t0-.05)
        prev=max(t0+.04,t1-.03); a0=q['start']+t0; b0=q['start']+t1; big.append((abs(z[1]-a0),q['id'],z[0],round(z[1],2),round(a0,2),float(np.mean([s.score for s in S])))); z[1]=round(a0,3); z[2]=round(b0,3)
json.dump(J,open(P+'/build/lines.json','w')); big.sort(reverse=True); print('moved most:',[(i,w,a,b,round(s,2)) for _,i,w,a,b,s in big[:12]]); print('weakest:',[(i,w,b,round(s,2)) for _,i,w,a,b,s in sorted(big,key=lambda z:z[5])[:10]])
