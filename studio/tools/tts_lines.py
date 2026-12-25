"""Resumable per-line narration (free, local Chatterbox). usage: tts_lines.py PROJECT [--shard i/n]
Each script line -> vo/<id>.wav, cached by hash of text+settings, best of 2 takes when Whisper disagrees."""
import sys,os,re,json,hashlib,difflib,tempfile
import numpy as np
P=sys.argv[1]; sh=(0,1)
if '--shard' in sys.argv: a,b=sys.argv[sys.argv.index('--shard')+1].split('/'); sh=(int(a),int(b))
TOOLS=os.path.expanduser('~/.claude/skills/viral-video-studio/tools/voices'); V=json.load(open(TOOLS+'/voices.json'))
def parse(path):
    out=[]
    for ln in open(path,encoding='utf-8'):
        ln=ln.strip()
        if not ln or ln.startswith('#') or '||' not in ln: continue
        head,text=ln.split('||',1); h=[x.strip() for x in head.split('|')]
        opt=dict(re.findall(r'(\w+)=(\S+)',' '.join(h[2:])))
        out.append(dict(id=h[0],gap=float(h[1]),opt=opt,text=re.sub(r'\s*\|\s*',' ',text.strip()),raw=text.strip()))
    return out
SAY=[('JCPenney','J C Penney'),('A.I.','A I'),('M.B.A.','M B A'),('Kolkata','Kolkahta'),('Rajat','Rahjut'),('Housel','Howzel'),('Germansky','Germanskee'),('Guerin','Gair in'),('Lakeside','Lake side'),('2014','twenty fourteen'),('1970','nineteen seventy'),('1950','nineteen fifty'),('1968','nineteen sixty-eight'),('2008','two thousand and eight'),('2027','twenty twenty-seven'),('2026','twenty twenty-six'),('1929','nineteen twenty-nine'),('1933','nineteen thirty-three'),('1942','nineteen forty-two'),('mid-1930s','mid nineteen thirties'),('1938','nineteen thirty-eight'),('1900','nineteen hundred'),('2019','twenty nineteen')]
def say(t):
    for a,b in SAY: t=t.replace(a,b)
    return t
if __name__=='__main__':
    import torch, torchaudio as ta
    torch.set_num_threads(max(1,4//sh[1]))
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    from faster_whisper import WhisperModel
    m=ChatterboxMultilingualTTS.from_pretrained(device='cpu'); SR=m.sr; W=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=max(1,4//sh[1]))
    ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TENS='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
    def nw(n):
        if n<20: return ONES[n]
        if n<100: return TENS[n//10]+(ONES[n%10] if n%10 else '')
        if 1900<=n<2000 or 2010<=n<2100: return nw(n//100)+(nw(n%100) if n%100 else 'hundred')
        for d,w in ((10**9,'billion'),(10**6,'million'),(1000,'thousand'),(100,'hundred')):
            if n>=d: return nw(n//d)+w+(nw(n%d) if n%d else '')
    def norm(s):
        s=s.lower(); s=re.sub(r'\$\s?([\d.,]+)(\s?(?:million|billion|trillion))?',lambda m:m[1]+(m[2] or '')+' dollars',s)
        s=re.sub(r'(?<=\d),(?=\d)','',s); s=re.sub(r'(\d)\.(\d+)',lambda m:m[1]+' point '+' '.join(m[2]),s); s=s.replace('%',' percent')
        s=re.sub(r'(\d+)(?:st|nd|rd|th|s)?\b',lambda m:nw(int(m[1])) if len(m[1])<13 else m[1],s)
        return re.sub(r'(hundred|thousand|million|billion)and','\\1',re.sub(r'[^a-z]','',s)).replace('favourite','favorite')
    L=parse(P+'/script.txt')
    for i,l in enumerate(L):
        if i%sh[1]!=sh[0]: continue
        v=l['opt'].get('voice','storyteller'); pr=V[v]; ex=float(l['opt'].get('ex',pr['exaggeration'])); cfg=float(l['opt'].get('cfg',0.42 if ex<.6 else .36))
        h=hashlib.md5(f"{say(l['text'])}|{v}|{ex}|{cfg}|{l['opt'].get('take',0)}".encode()).hexdigest()[:10]
        f=f"{P}/vo/{l['id']}.wav"; meta=f+'.json'
        if os.path.exists(meta) and json.load(open(meta))['h']==h: continue
        text=say(l['text']); lim=len(text)/14*1.55+1.2; best=None;bs=-9
        for take in range(2):
            torch.manual_seed(1000*i+97*take+int(l['opt'].get('take',0))*7)
            w=m.generate(text,language_id='en',audio_prompt_path=f"{TOOLS}/{pr['seed']}",exaggeration=ex,cfg_weight=cfg,temperature=.78)[0].numpy()
            e=np.abs(w); ix=np.where(e>.012)[0]
            if not len(ix): continue
            w=w[max(0,ix[0]-int(.04*SR)):min(len(w),ix[-1]+int(.1*SR))]
            ta.save(f+'.tmp.wav',torch.tensor(w)[None],SR)
            hyp=' '.join(s.text for s in W.transcribe(f+'.tmp.wav',language='en')[0])
            s=difflib.SequenceMatcher(None,norm(text),norm(hyp)).ratio()-(.5 if len(w)/SR>lim else 0)
            if s>bs: best,bs,bh=w,s,hyp
            if s>.9: break
        os.remove(f+'.tmp.wav'); ta.save(f,torch.tensor(best)[None],SR); json.dump(dict(h=h,score=round(bs,3),dur=round(len(best)/SR,2),hyp=bh),open(meta,'w'))
        print(f"{l['id']} {len(best)/SR:.1f}s score {bs:.2f}",flush=True)
    print('SHARD DONE',flush=True)
