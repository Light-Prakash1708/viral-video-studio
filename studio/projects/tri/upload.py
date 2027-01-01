# captions and YouTube text for the three-wheels Short
import json,os; D='/home/user/viral-video-studio/deliverables/auto-three-wheels-short/'; os.makedirs(D,exist_ok=True); J=json.load(open('projects/tri/build/lines.json')); q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,min(999,round(s%1*1000)))
for l in J['lines']:
    c=[]
    for i,z in enumerate(l['words']):
        c.append(z); nx=l['words'][i+1] if i+1<len(l['words']) else None; n=sum(len(a[0])+1 for a in c)
        if not nx or n>30 or (z[0][-1] in '.?!' and n>8) or nx[1]-z[2]>.35: q.append((c[0][1],c[-1][2],' '.join(a[0] for a in c))); c=[]
o=[]
for i,(a,b,x) in enumerate(q): b=min(b+.25,q[i+1][0]-.02 if i+1<len(q) else J['duration']); o.append(f'{i+1}\n{t(a)} --> {t(b)}\n{x}\n')
open(D+'captions_english.srt','w').write('\n'.join(o))
open(D+'youtube.txt','w').write('''TITLE (pick one)
1. Why Does an Auto Have Only 3 Wheels? 🛺 #shorts
2. They Built an Auto With 4 Wheels. Here's What Happened 🛺 #shorts
3. 3 Wheels at 29 km/h. Watch What Lifts Off 😱 #shorts

DESCRIPTION
One more wheel would fix this. So why has nobody ever added one? Somebody did.

Three wheels always touch the ground, even on an Indian footpath. They turn around in one move where a car needs four. And a wheel you don't have never gets a puncture. 😄

India did get a small four-wheeled auto. It was shown in 2012, went on sale in 2019, and by March 2025 only 3,275 had been sold here. The three-wheeler sells that many about every three days.

One small problem: take a turn too fast, and the inside wheels can leave the road. So dear auto bhaiya... please. Slow down. 🙏

Which auto ride scared you the most? Tell me the city 👇

Missed the last one? "Why Auto Drivers Say NO to Your 2 km Ride" is on the channel.

⚠️ Contains short bright flashes.

THE NUMBERS
29 km/h: in a computer simulation by researchers of IIT Delhi and others (2004), the inner wheels of a three-wheeler began to lift in a sudden hard swerve at 7.98 metres a second, which is 28.7 km/h. Their work also says it mostly does not go over, except when it meets a dip while turning. This is one study, and the real speed depends on the load, the road and how hard the driver turns.
3 legs: three points always share one flat plane, so three legs cannot rock. They can still tip over, and that is the trade-off.
2012 and 2019: the four-wheeler was unveiled on 3 January 2012 and launched in India on 18 April 2019, after court cases and a new vehicle category.
3,275: sold in India from 2019 to March 2025. Another 33,815 were exported, so abroad it did much better.
Every 3 days: the market leader registered 437,637 three-wheelers in India in the year to March 2025, about 1,200 a day, or roughly 3,600 in three days. (437,637 / 365 x 3 = 3,597, the number on the counter.) They come in many colours and bodies; the ones on screen are a mix of Indian city liveries without maker names.
The turning scene is a cartoon: how many moves a car needs depends on the car and the lane.

The driver, the passenger and the cow are cartoon characters. No autos or cows were harmed. The cow did eat the roti.

SOURCES
Rollover stability of three-wheeled vehicles (IRCOBI 2004): https://web.iitd.ac.in/~achawla/PDF%20Files/ROLLOVER%20STABILITY%20OF%20THREE%20WHEELED%20VEHICLES.pdf
IIT Delhi project page: https://web.iitd.ac.in/~achawla/3wheelerrollover.htm
Autocar Pro, 26 April 2025 (3,275 in India): https://www.autocarpro.in/analysis-sales/bajaj-qute-exports-jump-54-to-6422-units-in-best-ever-fiscal-year-126113
CarDekho (launch on 18 April 2019): https://www.cardekho.com/india-car-news/bajaj-qute-to-launch-on-april-18-23549.htm
Wikipedia, Bajaj Qute: https://en.wikipedia.org/wiki/Bajaj_Qute
CMV360 on FADA registrations, 2024-25: https://www.cmv360.com/news/fada-releases-fy-25-three-wheeler-retail-sales-data-bajaj-auto-leads-market-again
Mathematical Etudes (why three legs do not rock): https://en.etudes.ru/etudes/axioms

MUSIC AND SOUND
The voices, the music and many of the sound effects were made with ElevenLabs (AI).

TAGS
auto rickshaw, why auto has 3 wheels, three wheeler, tuk tuk, auto driver, auto rickshaw facts, indian roads, physics, engineering facts, quadricycle, india facts, indian comedy, animation, animated short, explained, toon theory, shorts

PINNED COMMENT
Four legs wobble. Three never do. 🛺 What should I explain next: pani puri or the kite string that cuts every other kite? 👇

UPLOAD NOTES
Language: English. Captions: captions_english.srt. Cover: Short_Cover_1080x1920.png.
Related video: choose "Why Auto Drivers Say NO to Your 2 km Ride" in the Short's related-video field, so viewers of both find each other.
AI disclosure: the voices, music and some sounds are AI-made; the pictures are animation, not real footage.
The last second runs into the first one, so the Short loops.
''')
