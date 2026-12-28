"""upload3d: youtube.txt with chapters from build/lines.json, and captions from the spoken words"""
import json,re,os
def write(P,D,CH,head,tail,srt='captions_english.srt'):
    os.makedirs(D,exist_ok=True); J=json.load(open(P+'/build/lines.json')); B={q['id']:q['start'] for q in J['lines']}; m=lambda t:f'{int(t)//60}:{int(t)%60:02d}'
    at=lambda k:max(0,B[k[0]]+k[1]) if isinstance(k,tuple) else max(0,B[k]-.4); C=[(0 if i==0 else at(k),n) for i,(k,n) in enumerate(CH)]; assert all(b[0]-a[0]>=10 for a,b in zip(C,C[1:])),'chapters need 10 s'
    T=head+'\n\nCHAPTERS\n'+'\n'.join(f'{m(t)} {n}' for t,n in C)+'\n\n'+tail; d=T.split('DESCRIPTION\n')[1].split('\nPINNED')[0]; assert len(d)<5000,('too long',len(d)); assert '<' not in d and '>' not in d,'angle brackets are not allowed'; open(D+'/youtube.txt','w').write(T)
    q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s%3600//60,s%60,round(s%1*1000)%1000)
    for l in J['lines']:
        c=[]; W=l['words']
        for i,w in enumerate(W):
            c.append(w); L=' '.join(x[0] for x in c); n=W[i+1] if i+1<len(W) else None
            if not n or (re.search(r'[.?!]$',w[0]) and len(L)>18) or (len(L)>38 and w[0].endswith(',')) or len(L)+len(n[0])>62: q.append(c); c=[]
    open(D+'/'+srt,'w').write('\n'.join(f"{i+1}\n{t(c[0][1])} --> {t(min(c[-1][2]+.3,q[i+1][0][1]-.02 if i+1<len(q) else 1e9))}\n{' '.join(x[0] for x in c)}\n" for i,c in enumerate(q)))
    print('chapters',[(m(t),n) for t,n in C]); print(len(q),'captions',len(d),'characters')
