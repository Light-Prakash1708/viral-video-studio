import re,json,glob,sys
P=sys.argv[1]
W=json.load(open(P+'/timeline/words.json'))['words']; S={s['id']:s for s in json.load(open(P+'/story/shots.json'))['shots']}
n=lambda x:re.sub(r'[^a-z0-9]','',x.lower()); tot=0; seen=set()
for f in sorted(glob.glob(P+'/scenes/shots/*.js')):
    for m in re.finditer(r"^D\('([^']+)'(.*?)(?=^D\(|\Z)",open(f).read(),re.S|re.M):
        s=S.get(m[1]); seen.add(m[1])
        if not s: print('no shot',m[1]); continue
        ws=[n(w['word']) for w in W if s['start']-.15<=w['start']<s['end']+.05]
        ks=re.findall(r"at\(i, '([^']+)'",m[2]); tot+=len(ks)
        miss=[k for k in ks if not any(w.startswith(n(k)) for w in ws)]
        if miss: print(m[1],miss,' '.join(ws))
print('cues',tot,'shots',len(seen),'undrawn',set(S)-seen)
