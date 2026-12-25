"""script.txt + vo/*.wav + story/cues.txt -> input/voiceover.wav, timeline/words.json, story/shots.json, config.json
cues.txt:  shotid | in=tear:1:0.6 | amb=wind:-24 | sfx=whoosh@0:-8, pop@w(eight):-6, hit@-0.1:-4
usage: note_timeline.py PROJECT [--align]   (--align = whisper word times; else proportional)"""
import sys,os,re,json,subprocess,difflib; import numpy as np
sys.path.insert(0,'tools'); sys.argv_=sys.argv; P=sys.argv[1]
import importlib.util; sp=importlib.util.spec_from_file_location('tl','tools/tts_lines.py'); tl=importlib.util.module_from_spec(sp); sp.loader.exec_module(tl)
import wave
SR=24000; L=tl.parse(P+'/script.txt')
def rd(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).copy()
def lead(x): return x
def fx(x,kind):
    import tempfile; a=tempfile.mktemp(suffix='.wav'); b=tempfile.mktemp(suffix='.wav'); wr(a,x)
    F={'radio':'highpass=f=380,lowpass=f=3000,acompressor=threshold=-22dB:ratio=5:makeup=5,aeval=tanh(1.6*val(0))','hall':'apad=pad_dur=1.0,aecho=0.8:0.55:90|170|310|520:0.28|0.20|0.13|0.07'}[kind]
    subprocess.run(['ffmpeg','-y','-v','error','-i',a,'-af',F,b],check=True); return rd(b)
def wr(f,x):
    w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
T=0.6; parts=[]; words=[]; shots=[]; miss=0
al=json.load(open(P+'/timeline/align.json')) if os.path.exists(P+'/timeline/align.json') else {}
if '--align' in sys.argv:
    from faster_whisper import WhisperModel; W=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=2)
    for l in L:
        f=f"{P}/vo/{l['id']}.wav"
        if not os.path.exists(f): continue
        h=json.load(open(f+'.json'))['h']
        if al.get(l['id'],{}).get('h')==h: continue
        ws=[(w.word,w.start,w.end) for s in W.transcribe(f,language='en',word_timestamps=True)[0] for w in s.words]; al[l['id']]=dict(h=h,w=ws)
    os.makedirs(P+'/timeline',exist_ok=True); json.dump(al,open(P+'/timeline/align.json','w'))
nz=lambda s: re.sub(r"[^a-z0-9]",'',s.lower())
buf=[np.zeros(int(T*SR),np.float32)]
for l in L:
    f=f"{P}/vo/{l['id']}.wav"; toks=l['raw'].split(); cuts=[]; ws=[]
    for tk in toks:
        if tk=='|': cuts.append(len(ws))
        else: ws.append(tk)
    if os.path.exists(f) and os.path.exists(f+'.json'):
        x=rd(f); r=np.sqrt(np.mean(x[np.abs(x)>.02]**2)) if (np.abs(x)>.02).any() else .1; x=x*(.11/r); n=len(x)/SR
        k=l['opt'].get('fx'); x=fx(x,k) if k else x
    else: miss+=1; n=max(1.1,sum(len(w)+1.3 for w in ws)/15.2); x=np.zeros(int(n*SR),np.float32)
    # word times
    wt=np.cumsum([0]+[len(w)+1.6+(5 if w[-1] in '.?!' else 2.5 if w[-1] in ',:;' else 0) for w in ws]).astype(float); st=list(wt[:-1]/wt[-1]*n); en=list(wt[1:]/wt[-1]*n)
    a=al.get(l['id'])
    if a and os.path.exists(f):
        A=[nz(w) for w in ws]; B=[nz(w[0]) for w in a['w']]; known={}
        for m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
            for i in range(m.size): known[m.a+i]=a['w'][m.b+i][1:]
        ks=sorted(known)
        if ks:
            for i in range(len(ws)):
                if i in known: st[i],en[i]=known[i]; continue
                p=[k for k in ks if k<i]; q=[k for k in ks if k>i]; a0,t0=(p[-1],known[p[-1]][1]) if p else (-1,0); b0,t1=(q[0],known[q[0]][0]) if q else (len(ws),n)
                m0=b0-a0-1; j=i-a0-1; st[i]=t0+(t1-t0)*j/m0; en[i]=t0+(t1-t0)*(j+1)/m0
    for i,w in enumerate(ws): words.append(dict(word=w,start=round(T+st[i],3),end=round(T+max(en[i],st[i]+.05),3)))
    seg=[0]+cuts; 
    for j,c in enumerate(seg):
        s0=T+st[c]-.12 if j else T-.12; txt=' '.join(ws[c:(seg[j+1] if j+1<len(seg) else None)])
        shots.append(dict(id=l['id'] if len(seg)==1 else f"{l['id']}_{j+1}",start=round(s0,3),line=txt))
    pos=int(T*SR); tot=sum(map(len,buf)); 
    if tot<pos: buf.append(np.zeros(pos-tot,np.float32))
    if l['opt'].get('fx')=='hall': # let the tail ring into the gap
        g=int(l['gap']*SR); x=x[:int(n*SR)+g]
    buf.append(x[:]); T+=n+l['gap']
end=T+4.5; v=np.concatenate(buf)[:int(end*SR)]; v=np.concatenate([v,np.zeros(max(0,int(end*SR)-len(v)),np.float32)])
shots[0]['start']=0
for i,s in enumerate(shots): s['end']=shots[i+1]['start'] if i+1<len(shots) else round(end,3)
# cues
C={}
if os.path.exists(P+'/story/cues.txt'):
    for ln in open(P+'/story/cues.txt'):
        ln=ln.split('#')[0].strip()
        if ln: h=[q.strip() for q in ln.split('|')]; C[h[0]]=h[1:]
ids={s['id'] for s in shots}; bad=[c for c in C if c not in ids]; 
def wtime(s,w):
    w=nz(w); c=[x for x in words if x['start']>=s['start']-.05 and x['start']<s['end'] and nz(x['word']).startswith(w)]
    if not c: print('cue word?',s['id'],w); return 0
    return c[0]['start']-s['start']
for s in shots:
    for h in [q for q in C.get(s["id"],[]) if "=" in q]:
        k,v2=h.split('=',1)
        if k=='in': p=v2.split(':'); s['in']=dict(type=p[0],dir=int(p[1]) if len(p)>1 and p[1] else 1,dur=float(p[2]) if len(p)>2 else {'tear':.7,'slide':.5,'iris':.6,'whip':.35,'fade':.5}.get(p[0],.5)); 
        if k=='amb': p=v2.split(':'); s['amb']=dict(name=p[0],gain=float(p[1]) if len(p)>1 else -22)
        if k=='sfx':
            s['sfx']=[]
            for c in re.split(r',\s*(?![^(]*\))',v2):
                m=re.match(r'([\w./-]+?)@(w\([^)]*\)|-?[\d.]+)([+-][\d.]+)?:?(-?[\d.]+)?',c.strip()); 
                if not m: print('bad cue',c); continue
                t=wtime(s,m[2][2:-1]) if m[2][0]=='w' else float(m[2]); s['sfx'].append(dict(name=m[1],at=round(t+float(m[3] or 0),3),gain=float(m[4] or -8)))
os.makedirs(P+'/timeline',exist_ok=True); json.dump(dict(words=words),open(P+'/timeline/words.json','w')); json.dump(dict(duration=round(end,3),shots=shots),open(P+'/story/shots.json','w'),indent=0)
wr(P+'/input/vo_raw.wav',v); subprocess.run(['ffmpeg','-y','-v','error','-i',P+'/input/vo_raw.wav','-af','highpass=f=70,equalizer=f=180:t=q:w=1:g=1.6,equalizer=f=3200:t=q:w=1.2:g=1.8,equalizer=f=7500:t=q:w=1.5:g=-1.2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=2,alimiter=limit=0.9','-ar','48000',P+'/input/voiceover.wav'],check=True)
cf=P+'/config.json'; c=json.load(open(cf)) if os.path.exists(cf) else dict(title=os.path.basename(P),aspect='16:9',resolution='1080p',fps=24,style='note',captions=False,bars='none',fadeIn=.35,fadeOut=1.2,music=dict(enabled=True,gainDb=-12,duckDb=-8,file='input/music.wav'),sfx=dict(enabled=True,gainDb=-7,duckDb=-3),loudness=-14)
c['voiceover']='input/voiceover.wav'; c['duration']=round(end,3); json.dump(c,open(cf,'w'),indent=1)
print(f"{P}: {end/60:.2f} min, {len(shots)} shots, {miss} lines estimated, unknown cues {bad}")
