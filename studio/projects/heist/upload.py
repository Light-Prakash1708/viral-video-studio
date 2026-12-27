# writes youtube.txt (chapters from the real timeline) and an .srt caption file
import json,re,sys
D='/home/user/viral-video-studio/deliverables/bank-heist-documentary/'; P='projects/heist/'
J=json.load(open(P+'story/shots.json'))['shots'][0]['beats']; B={b['id']:b['start'] for b in J}; f=lambda b:B.get(b,B.get(b+'_1')); m=lambda t:f'{int(t)//60}:{int(t)%60:02d}'
CH=[('a1','Nobody shared an OTP'),('b1','1. The Warning'),('c1','2. The Two Keys'),('d1','3. The Hack'),('e1','4. Four Quiet Days'),('f1','5. The Money Runs'),('g1','6. Who Did It?'),('h1','7. The Bigger Storm'),('i1','8. What About You?')]
R=json.load(open('/root/media/heistimg/credits.json')); used=[k for k in ('bom','wank','wank2','rbi','rbi2','pune','pune2','pune3','hk','patna','bb','fed','rack','auto')]
seen=set(); ph=[]
for k in used:
    r=R[k]; ph.append(f"{r['title'].rsplit('.',1)[0][:70]}, by {r['by']} ({r['lic']})")
T=f'''TITLE (pick one)
1. The ₹92 Crore Bank Hack Where Nobody Shared an OTP
2. How Hackers Took ₹92 Crore From an Indian Bank (Explained)
3. Bank of Maharashtra Heist: They Didn't Break the Lock
4. ₹92 Crore Gone. The Alarm Was One Email.

DESCRIPTION
In December 2026, ₹92.54 crore left the Bank of Maharashtra in 1,113 quiet transfers. No masks. No fake link. No OTP shared by a customer. In under 8 minutes: how the hack worked, where the money ran, who is still missing, and what your rights are if it happens to you.

CHAPTERS
'''+'\n'.join(f"{'0:00' if i==0 else m(f(b))} {n}" for i,(b,n) in enumerate(CH))+'''

If money leaves your account in India: tell your bank at once, call 1930, or report it at cybercrime.gov.in.

This story is still developing. Facts are as reported up to 27 December 2026. People arrested are accused, not convicted. How the attackers got in has not been officially confirmed. Characters and scenes are illustrations.

SOURCES
MediaNama: https://www.medianama.com/2026/12/223-bank-of-maharashtra-cyberattack/
Outlook India: https://www.outlookindia.com/national/bank-of-maharashtra-cyber-theft-how-hackers-siphoned-925-crore
Inc42 (citing The Indian Express on the November warning): https://inc42.com/buzz/bank-of-maharashtra-cyber-breach-china-hong-kong-ips-flagged-a-month-earlier/
The Pioneer: https://www.dailypioneer.com/business/bank-of-maharashtra-cyber-fraud-rbi-steps-up-alert-asks-banks-to-fix-software-vulnerabilities
CERT-In "Crafty Falcon" advisory (Cybersecurity ASEAN): https://cybersecurityasean.com/daily-news/cert-in-crafty-falcon-payment-api-attacks-banks-fintechs
Bangladesh Bank robbery: https://en.wikipedia.org/wiki/Bangladesh_Bank_robbery
Cosmos Bank, 2018: https://scroll.in/latest/891814
RBI customer liability rules, in force from 1 January 2027 (paras 76L and 76M): https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13543&Mode=0

PHOTOS (Wikimedia Commons, cropped and colour-toned)
'''+'\n'.join(ph)+'''

MUSIC
"Invariance", "Rising Tide", "I Can Feel it Coming", "Impact Prelude", "Static Motion", "Crypto", "Jalandhar", "River of Io", "Marty Gots a Plan", "Chase Pulse", "Derp Nugget", "Dark Fog", "Inspired"
Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0
http://creativecommons.org/licenses/by/4.0/

Narration is AI-generated.

#BankOfMaharashtra #CyberCrime #OTP #Documentary #ToonTheory

PINNED COMMENT
One email from one office stopped it. When did you last read your bank alerts line by line? Be honest.

TAGS
bank of maharashtra, bank of maharashtra hack, mahapay, cyber heist india, 92 crore, otp fraud, maker checker, mule accounts, crafty falcon, cosmos bank, bangladesh bank heist, 1930 helpline, rbi zero liability, animated documentary, toon theory

UPLOAD NOTES
- Upload captions.srt under Subtitles (English) so viewers get accurate captions.
- Keep the photo and music credits in the description: their licences require it.
- When YouTube asks about altered or synthetic content, remember the voice is AI-generated.
'''
open(D+'youtube.txt','w').write(T); assert len(T.split('DESCRIPTION\n')[1].split('\nPINNED')[0])<5000,'too long'
W=json.load(open(P+'timeline/words.json'))['words']; q=[]; c=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s%3600//60,s%60,round(s%1*1000)%1000)
for i,w in enumerate(W):
    c.append(w); L=' '.join(x['word'] for x in c); n=W[i+1] if i+1<len(W) else None
    if not n or re.search(r'[.?!]$',w['word']) or (len(L)>38 and w['word'].endswith(',')) or len(L)+len(n['word'])>64: q.append(c); c=[]
open(D+'captions.srt','w').write('\n'.join(f"{i+1}\n{t(c[0]['start'])} --> {t(min(c[-1]['end']+.25,q[i+1][0]['start'] if i+1<len(q) else 1e9))}\n{' '.join(x['word'] for x in c)}\n" for i,c in enumerate(q)))
print('chapters',[m(f(b)) for b,_ in CH],len(q),'captions',len(T.split('DESCRIPTION')[1].split('PINNED')[0]),'chars')
