# tighten.py PROJECT spec.json : shorten silences inside spoken lines, cut a line at a second, speed up a touch. Reads vo_raw/, writes vo_t/ (the word times are measured again afterwards)
import sys,json,wave,glob,os,subprocess,numpy as np
P,SP=sys.argv[1:3]; S=json.load(open(SP)); os.makedirs(P+'/vo_t',exist_ok=True); G=S.get('gap',.26); T=S.get('tempo',1.0)
for f in sorted(glob.glob(P+'/'+(sys.argv[3] if len(sys.argv)>3 else 'vo_raw')+'/*.wav')):
    i=os.path.basename(f)[:-4]; o=S.get(i,{}); w=wave.open(f); r=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768; 
    if 'cut' in o: x=x[:int(o['cut']*r)].copy(); n=int(.05*r); x[-n:]*=np.linspace(1,0,n)
    h=int(.01*r); e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); th=np.percentile(e,92)*S.get('th',.045); q=e<th; runs=[]; a=None
    for k,v in enumerate(list(q)+[False]):
        if v and a is None: a=k
        if not v and a is not None: runs.append((a,k)); a=None
    gs=o.get('gaps',[]); out=[]; m=[]; pos=0; t=0; gi=0
    for a,b in runs:
        d=(b-a)*.01
        if a==0 or b>=len(e)-1 or d<.24: continue
        keep=gs[gi] if gi<len(gs) else G; gi+=1
        if d<=keep: continue
        c0=int((a*.01+keep*.45)*r); c1=int((b*.01-keep*.55)*r); s=x[pos:c0].copy(); n=min(int(.012*r),len(s)); s[-n:]*=np.linspace(1,0,n); out.append(s); m.append((pos/r,c0/r,t)); t+=(c0-pos)/r; pos=c1; x[pos:pos+int(.012*r)]*=np.linspace(0,1,int(.012*r))
    out.append(x[pos:]); m.append((pos/r,len(x)/r,t)); y=np.concatenate(out)
    def mp(u):
        for a,b,z in m:
            if u<=b: return z+max(0,u-a)
        return len(y)/r
    tp=o.get('tempo',T); v=wave.open('/tmp/claude-0/s/898210679818/scratchpad/tt.wav','wb'); v.setnchannels(1); v.setsampwidth(2); v.setframerate(r); v.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); v.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/claude-0/s/898210679818/scratchpad/tt.wav','-af',f'atempo={tp}',f'{P}/vo_t/{i}.wav'],check=True)
    J=json.load(open(f+'.json')); J['h']=str(J.get('h'))+'_t'+str(abs(hash(json.dumps([o,G,T],sort_keys=True)))%99999)+'%.2f'%(len(y)/r/tp); json.dump(J,open(f'{P}/vo_t/{i}.wav.json','w')); print(i,'%.2f -> %.2f'%(len(x)/r,len(y)/r/tp),'gaps',gi)
