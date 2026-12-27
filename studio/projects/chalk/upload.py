# writes youtube.txt (chapters from the real timeline) and an .srt caption file
import json,re,sys,os
D='/home/user/viral-video-studio/deliverables/housing-film/'; P='projects/chalk/'; os.makedirs(D,exist_ok=True)
J=json.load(open(P+'story/shots.json'))['shots'][0]['beats']; B={b['id']:b['start'] for b in J}; f=lambda b:B.get(b,B.get(b+'_1')); m=lambda t:f'{int(t)//60}:{int(t)%60:02d}'
CH=[('a1','The ₹20 house'),('b1','1. The Rulebook'),('c1','2. The House That Ran Away'),('d1','3. Not Just Them'),('e1','4. What It Does to Your Head'),('f1','5. The Other Side of the Road'),('g1','6. The Rain'),('h1','7. Pass the Chalk')]
T='''TITLE (pick one)
1. They Bought a House for ₹20
2. The House That Kept Getting Smaller
3. Why Your Generation Can't Buy a Home (An Animated Story)
4. The Flat That Earned More Than Both of Them

DESCRIPTION
Meera and Arjun followed every rule: study, work, save, buy a house. Then the house moved. This is an animated story about one couple, one rooftop and a home made of chalk, and about what happens to a generation when home becomes something you can only draw.

Meera and Arjun are fictional. The numbers around them are real, and every one is sourced below.

CHAPTERS
'''+'\n'.join(f"{'0:00' if i==0 else m(f(b))} {n}" for i,(b,n) in enumerate(CH))+'''

SOURCES
Prices, 2023 to 2025 (ANAROCK): https://www.freepressjournal.in/amp/business/indian-homebuying-trends-2025-buyer-preferences-budgets-and-market-shifts
Loan as a share of income (Knight Frank, 2026): https://www.freepressjournal.in/mumbai/mumbai-housing-affordability-worsens-in-2026-as-home-loan-rates-hit-925-mmrs-emi-burden-reaches-70-of-household-income
Share of affordable homes (ANAROCK): https://www.storyboard18.com/how-it-works/affordable-housing-demand-shrinks-as-buyers-shift-focus-to-rs-90-lakh-rs-1-5-crore-segment-anarock-80517.htm
Renters in India (Ipsos): https://www.ipsos.com/en-in/1-2-urban-indians-believe-countrys-housing-right-track-ipsos-housing-monitor
First-time buyers, USA (NAR): https://www.nar.realtor/newsroom/first-time-home-buyer-share-inches-up-to-22-median-age-remains-at-record-high-of-40
Gen Z, USA: https://www.scotsmanguide.com/news/two-thirds-of-gen-z-think-they-will-never-own-a-home/
"Giving Up" study: https://fortune.com/2025/12/12/gen-z-giving-up-on-owning-home-spending-more-saving-less-working-less-risky-investments/
Poverty and thinking (Mani and others, Science, 2013): https://pubmed.ncbi.nlm.nih.gov/23990553/
29 million homes short (ICRIER): https://www.business-standard.com/amp/article/current-affairs/india-s-urban-housing-shortage-rises-54-to-29-mn-in-2018-report-120122300948_1.html
Empty homes (CSEP): https://csep.org/wp-content/uploads/2021/02/India%E2%80%99s-housing-paradox-policy-brief_F.pdf
Shah Alam's words (Al Jazeera, 2023): https://www.aljazeera.com/gallery/2023/8/30/photos-the-housing-crisis-for-the-poor-in-indias-capital
PM Awas Yojana, Urban (PIB): https://www.pib.gov.in/PressReleasePage.aspx?PRID=2296797
Gurgaon's winter smog: idea from a column by Manu Joseph, Mint, 23 December 2024

MUSIC
"Rains Will Fall", "Carefree", "Heartwarming", "Investigations", "Bittersweet", "Touching Moments Two", "Touching Moments Four", "Leaving Home", "At Rest", "Disquiet", "Promising Relationship", "Windswept", "Eternal Hope", "Wholesome"
Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0
http://creativecommons.org/licenses/by/4.0/

Narration is AI-generated.

#HousingCrisis #India #GenZ #Animation #ToonTheory

PINNED COMMENT
If you had one box of chalk and a free roof, which room would you draw first?

TAGS
housing crisis india, home loan emi, affordable housing, gen z home ownership, real estate india, mumbai house prices, delhi ncr property, rent vs buy, financial nihilism, scarcity mindset, animated documentary, animated short story, toon theory

UPLOAD NOTES
- Upload captions.srt under Subtitles (English).
- Keep the music credits in the description: the licence requires it.
- When YouTube asks about altered or synthetic content, remember the voice is AI-generated.
'''
open(D+'youtube.txt','w').write(T); assert len(T.split('DESCRIPTION\n')[1].split('\nPINNED')[0])<5000,'too long'
W=json.load(open(P+'timeline/words.json'))['words']; q=[]; c=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s%3600//60,s%60,round(s%1*1000)%1000)
for i,w in enumerate(W):
    c.append(w); L=' '.join(x['word'] for x in c); n=W[i+1] if i+1<len(W) else None
    if not n or re.search(r'[.?!]$',w['word']) or (len(L)>38 and w['word'].endswith(',')) or len(L)+len(n['word'])>64: q.append(c); c=[]
open(D+'captions.srt','w').write('\n'.join(f"{i+1}\n{t(c[0]['start'])} --> {t(min(c[-1]['end']+.25,q[i+1][0]['start'] if i+1<len(q) else 1e9))}\n{' '.join(x['word'] for x in c)}\n" for i,c in enumerate(q)))
print('chapters',[m(f(b)) for b,_ in CH],len(q),'captions',len(T.split('DESCRIPTION')[1].split('PINNED')[0]),'chars')
