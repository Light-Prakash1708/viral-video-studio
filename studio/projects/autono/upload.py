# captions and YouTube text for the auto Short
import json,re; D='/home/user/viral-video-studio/deliverables/auto-short/'; J=json.load(open('projects/autono/build/lines.json')); q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,round(s%1*1000)%1000)
for l in J['lines']:
    c=[]
    for i,z in enumerate(l['words']):
        c.append(z); nx=l['words'][i+1] if i+1<len(l['words']) else None; n=sum(len(a[0])+1 for a in c)
        if not nx or n>30 or (z[0][-1] in '.?!' and n>8) or nx[1]-z[2]>.35: q.append((c[0][1],c[-1][2],' '.join(a[0] for a in c))); c=[]
SH=json.load(open('projects/autono/build/shout.json')); q+=[(SH[k]['t'],SH[k]['t']+SH[k]['d'],x) for k,x in dict(hello='"Hello?"',koi='"Koi hai?" (Anybody here?)',bhaiya='"Bhaiya! Ruko!" (Brother! Wait!)',arre='"Arre! What?!"',rule='"Rule is rule!"').items()]; q.sort()
o=[]
for i,(a,b,x) in enumerate(q): b=min(b+.25,q[i+1][0]-.02 if i+1<len(q) else J['duration']); o.append(f'{i+1}\n{t(a)} --> {t(b)}\n{x}\n')
open(D+'captions_english.srt','w').write('\n'.join(o))
T='''TITLE (pick one)
1. Why Auto Drivers Say NO to Your 2 km Ride #shorts
2. He Rejected Every Indian. Here's the Maths. #shorts
3. You'd Say No Too: One Day as an Auto Driver #shorts

DESCRIPTION
Two kilometres. Three autos. Three times "no". Rude, right?

So swap seats with him for one day. The ride pays about ₹35. Then comes the empty drive back, the queue, and the wait. By the end, you say the same three words.

He isn't rejecting you. He's rejecting the road back.

THE MATHS (Delhi, December 2026)
2 km: ₹30 for the first 1.5 km + ₹5.50 = ₹35.50
10 km: ₹30 + 8.5 km x ₹11 = ₹123.50
Gas: CNG at ₹86.98 a kg, at about 27 km a kg = a little over ₹3 a km
2 km there and 2 km back empty: ₹35.50 - ₹12.90 of gas = ₹22.60 left
These are day fares on the meter, without waiting, luggage or night charges.

To be fair: an auto driver on duty is not allowed to refuse you. This Short explains why many still do. It does not say they should.

SOURCES
Delhi auto fare, unchanged since January 2023: https://www.technospot.in/new-auto-rickshaw-fare-chart-details-in-delhi/
CNG price in Delhi, December 2026: https://upstox.com/cng-price/cng-price-in-delhi/
Fifth CNG price rise of 2026: https://www.oneindia.com/business/delhi-cng-price-hike-cng-gets-3-89-kg-costlier-from-august-29-check-new-rates-in-delhi-ncr-8189997.html
Unions ask for a higher fare: https://dailypioneer.com/news/delhi-auto-unions-seek-fare-hike-after-cng-price-increase
The driver who is out twelve hours a day (an earlier ThePrint feature about one driver): https://theprint.in/feature/how-cng-prices-have-taken-the-gas-out-of-delhis-auto-drivers-and-their-livelihoods/952639

MUSIC
"Opium", "Disquiet", "Local Forecast - Elevator", "Investigations", "Sneaky Snitch", "Marty Gots a Plan", "Rising Tide" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0. http://creativecommons.org/licenses/by/4.0/

The voices, the street groove, the flute music and many of the sound effects were made with ElevenLabs (AI). The people are drawn cartoon characters and the story is fiction.

#Auto #Delhi #AutoRickshaw #Economics #ToonTheory

TAGS
auto rickshaw, auto driver, delhi auto, why auto drivers refuse, auto fare delhi, opportunity cost, economics explained, delhi, cng price, indian street, toon theory

PINNED COMMENT
Be honest: after sitting in his seat, would you take the 2 km ride? YES or NO, NO, NO?

UPLOAD TIP
The Short ends on the same picture it starts with, so it loops.
'''
open(D+'youtube.txt','w').write(T); print(len(q),'captions')
