import json,sys,numpy as np,subprocess
P=sys.argv[1]; SR=16000
def L(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
m=L(P+'/build/mix.wav'); v=L(P+'/input/voiceover.wav'); mu=L(P+'/input/music.wav'); n=min(len(m),len(v)); m,v=m[:n],v[:n]
S=json.load(open(P+'/story/shots.json'))['shots']; h=SR//10; k=n//h
rm=lambda x:np.sqrt((x[:k*h].reshape(k,h)**2).mean(1)+1e-12); a,b=rm(m),rm(v)
sp=b>10**(-32/20)
# least-squares voice gain within speech to estimate bed
g=(m*v).sum()/(v*v).sum(); bed=rm(m-g*v); vv=g*b; db=lambda x:20*np.log10(x+1e-9)
print('voice/bed dB overall',round(db(np.sqrt((vv[sp]**2).mean()))-db(np.sqrt((bed[sp]**2).mean())),1))
for s in S:
    i,j=int(s['start']*10),max(int(s['end']*10),int(s['start']*10)+1); q=sp[i:j]
    if q.any():
        r=db(np.sqrt((vv[i:j][q]**2).mean()))-db(np.sqrt((bed[i:j][q]**2).mean()))
        if r<9: print(s['id'],'v/b',round(r,1),end=' | ')
print()
long=[];c=0
for i,x in enumerate(a):
    c=c+1 if db(x)<-45 else 0
    if c==8: long.append(round(i/10,1))
print('near-silent spots',long)
