# shared: writes youtube.txt with chapters from the real timeline, plus captions.srt
import json,re,os
def write(P,D,CH,head,tail):
    os.makedirs(D,exist_ok=True); J=json.load(open(P+'story/shots.json'))['shots'][0]['beats']; B={b['id']:b['start'] for b in J}; f=lambda b:B.get(b,B.get(b+'_1')); m=lambda t:f'{int(t)//60}:{int(t)%60:02d}'
    T=head+'\n\nCHAPTERS\n'+'\n'.join(f"{'0:00' if i==0 else m(f(b))} {n}" for i,(b,n) in enumerate(CH))+'\n\n'+tail
    d=T.split('DESCRIPTION\n')[1].split('\nPINNED')[0]; assert len(d)<5000,('too long',len(d)); open(D+'youtube.txt','w').write(T)
    W=json.load(open(P+'timeline/words.json'))['words']; q=[]; c=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s%3600//60,s%60,round(s%1*1000)%1000)
    for i,w in enumerate(W):
        c.append(w); L=' '.join(x['word'] for x in c); n=W[i+1] if i+1<len(W) else None
        if not n or re.search(r'[.?!]$',w['word']) or (len(L)>38 and w['word'].endswith(',')) or len(L)+len(n['word'])>64: q.append(c); c=[]
    open(D+'captions.srt','w').write('\n'.join(f"{i+1}\n{t(c[0]['start'])} --> {t(min(c[-1]['end']+.25,q[i+1][0]['start'] if i+1<len(q) else 1e9))}\n{' '.join(x['word'] for x in c)}\n" for i,c in enumerate(q)))
    print('chapters',[m(f(b)) for b,_ in CH],len(q),'captions',len(d),'chars')
