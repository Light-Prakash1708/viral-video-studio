"""split_dp.py PROJECT SPEAKER name=first-last ... : cut a long take at its silences. Every line should last about as long as its text; long silences are the likely borders. No speech recognition needed."""
import sys,json,wave,subprocess,re,numpy as np
P,SP=sys.argv[1:3]; S=24000; L=[]
for l in open(P+'/script.txt'):
    if l.startswith('#') or '||' not in l: continue
    p=[x.strip() for x in l.split('||')]; a=[x.strip() for x in p[0].split('|')]
    if a[1]==SP: L.append((a[0],p[1]))
ids=[a for a,_ in L]; T=dict(L); size=lambda s:len(re.sub(r'[\s\u093e-\u094d|]','',s))+2.2*s.count('...')+2.5*s.count('।')+5*s.count('|')
for a in sys.argv[3:]:
    n,r=a.split('='); x0,x1=r.split('-'); I=ids[ids.index(x0):ids.index(x1)+1]; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{P}/el/{n}.mp3','-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    h=240; e=np.array([np.abs(x[j:j+h]).max() for j in range(0,len(x),h)]); th=max(.012,np.percentile(e,90)*.05); q=e<th; G=[]; st=None
    for i,v in enumerate(list(q)+[False]):
        if v and st is None: st=i
        if not v and st is not None:
            if i-st>=14: G.append((st*h/S,i*h/S))
            st=None
    a0=np.argmax(~q)*h/S; b0=len(x)/S-np.argmax(~q[::-1])*h/S; G=[g for g in G if g[0]>a0+.1 and g[1]<b0-.1]; W=[size(T[i]) for i in I]
    sil=sum(b-a for a,b in G); N=len(I); ed=[(a0,a0)]+G+[(b0,b0)]; best={}; tot=(b0-a0-sil*.62)/sum(W)
    D=np.full((N+1,len(ed)),1e18); K=np.zeros((N+1,len(ed)),int); D[0,0]=0
    for k in range(1,N+1):
        for j in range(k,len(ed)):
            if (k==N)!=(j==len(ed)-1): continue
            for i in range(k-1,j):
                if D[k-1,i]>=1e18: continue
                d=ed[j][0]-ed[i][1]; w=W[k-1]*tot; c=((np.log(max(d,.05)/w))**2)*3.0-min(1.6,(ed[j][1]-ed[j][0]))*1.1*(j<len(ed)-1)
                if D[k-1,i]+c<D[k,j]: D[k,j]=D[k-1,i]+c; K[k,j]=i
    j=len(ed)-1; cut=[]
    for k in range(N,0,-1): i=K[k,j]; cut.append((ed[i][1],ed[j][0],ed[j][1]-ed[j][0])); j=i
    for i,(s,t,g) in zip(I,cut[::-1]):
        y=x[max(0,int((s-.05)*S)):int((t+.14)*S)].copy(); f=300; y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); o=wave.open(f'{P}/vo_raw/{i}.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(S); o.writeframes((y.clip(-1,1)*32767).astype('<i2').tobytes()); o.close(); print(f"{i} {s:.1f}-{t:.1f} ({t-s:.1f}s, want {size(T[i])*tot:.1f}, then {g:.2f})")
