# captions and YouTube text for the plane toilet Short
import json; D='/home/user/viral-video-studio/deliverables/plane-toilet-short/'; J=json.load(open('projects/loo/build/lines.json')); q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,min(999,round(s%1*1000)))
for l in J['lines']:
    c=[]
    for i,z in enumerate(l['words']):
        c.append(z); nx=l['words'][i+1] if i+1<len(l['words']) else None; n=sum(len(a[0])+1 for a in c)
        if not nx or n>30 or (z[0][-1] in '.?!' and n>8) or nx[1]-z[2]>.35: q.append((c[0][1],c[-1][2],' '.join(a[0] for a in c))); c=[]
o=[]
for i,(a,b,x) in enumerate(q): b=min(b+.25,q[i+1][0]-.02 if i+1<len(q) else J['duration']); o.append(f'{i+1}\n{t(a)} --> {t(b)}\n{x}\n')
open(D+'captions_english.srt','w').write('\n'.join(o))
open(D+'youtube.txt','w').write('''TITLE (pick one)
1. He Flushed Her Ring at 35,000 Feet ✈️🚽 #shorts
2. Where Does a Plane Toilet Actually Go? #shorts
3. Why Plane Toilets Are So LOUD #shorts

DESCRIPTION
He was about to propose at 35,000 feet. Then the toilet ate the ring.

So where did it go? Not out into the sky. That's a myth. A plane toilet uses almost no water. It uses the thin air outside: one valve opens, the thick cabin air rushes out, and it takes everything with it into one sealed tank. The tank is only opened on the ground, by a crew with a truck they really do call the honey truck.

What would you do: tell her, or wait four hours?

The love story is made up. The engineering is real.

HOW IT WORKS
1. You press FLUSH. A small rinse, then a valve snaps open.
2. High up, the air outside is much thinner than the air in the cabin. That pressure difference does the pulling.
3. In lab tests at Brigham Young University, the air and water mix moved at more than 300 miles an hour.
4. Waste goes to a sealed holding tank. It is emptied from outside, on the ground.
5. Low down and on the ground there is not enough difference, so a vacuum pump does the job.

SOURCES
How airplane toilets work: https://www.popsci.com/science/how-airplane-toilets-work-podcast/
The pressure difference: https://time.com/4726754/how-airplane-toilets-work
Emptied on the ground, and the "honey truck": https://thepointsguy.com/news/how-airplane-toilets-work/
300+ mph in the lab: https://physics.byu.edu/department/news/2019-04-researchers-invent-a-quieter-airplane-toilet
Why planes don't dump waste in flight: https://migflug.com/afterburner/blue-ice-airplane-toilets-dump-waste-myth-vacuum-lavatory-service/
The pump at low altitude (patent): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6006373

MUSIC
"Touching Moments Two - Higher", "Investigations", "Volatile Reaction", "Disquiet", "Local Forecast - Elevator", "Sneaky Snitch", "Heartwarming", "Fluffing a Duck" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0. http://creativecommons.org/licenses/by/4.0/

The voices, the electronic track and many of the sound effects were made with ElevenLabs (AI). The people are drawn cartoon characters and the story is fiction.

TAGS
airplane toilet, how airplane toilets work, plane toilet, vacuum toilet, flush, why are plane toilets so loud, where does airplane waste go, honey truck, engagement ring, proposal, animation, animated short, science explained, how things work, toon theory, shorts

PINNED COMMENT
Be honest: do you tell her, or do you sit there for four hours? 💍🚽

UPLOAD NOTES
Language: English. Captions: captions_english.srt. Cover: Short_Cover_1080x1920.png.
AI disclosure: voices and some sounds are AI-made; the pictures are animation, not real footage.
''')
print(len(q),'captions', q[0], q[-1])
