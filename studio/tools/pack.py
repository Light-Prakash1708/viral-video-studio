# pack.py PROJECT OUTDIR : captions (.srt, one per language) and youtube.txt from projects/P/pack.json + build/lines.json
import json,sys,os
P,D=sys.argv[1:3]; os.makedirs(D,exist_ok=True); L=json.load(open(P+'/build/lines.json'))['lines']; K=json.load(open(P+'/pack.json')); T={q['id']:q for q in L}
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000); m=lambda t:'%d:%02d'%(t//60,t%60)
def srt(n,X):
    o=[]
    for i,(q,x) in enumerate(zip(L,X)):
        e=q['end']+.35; e=min(e,L[i+1]['start']-.04) if i+1<len(L) else e; o.append(f"{i+1}\n{f(q['start'])} --> {f(max(e,q['start']+.6))}\n{x}\n")
    open(f'{D}/{n}.srt','w').write('\n'.join(o))
for n,src in K['captions'].items():
    X=[q['cap'] for q in L] if src=='cap' else [q['hi'].replace(' | ',' ') for q in L] if src=='hi' else src; assert len(X)==len(L),(n,len(X),len(L)); srt('captions_'+n,X)
C=[(0,K['chapters'][0][1])]+[(max(0,(T[i]['start'] if i[0]!='+' else T[i[1:]]['end'])-(0 if len(z)<3 else z[2])),t) for i,t,*z in [(c[0],c[1],*c) for c in K['chapters'][1:]]] if False else [(0,K['chapters'][0][1])]+[(max(0,T[c[0]]['start']-(c[2] if len(c)>2 else .6)),c[1]) for c in K['chapters'][1:]]
open(D+'/youtube.txt','w').write(K['text'].replace('{CH}','\n'.join(f'{m(t)} {x}' for t,x in C))); print(P,len(L),'lines',[m(t) for t,_ in C])
