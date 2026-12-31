# captions and YouTube text for the Bharatpur duck Short
import json; D='/home/user/viral-video-studio/deliverables/bharatpur-duck-short/'; J=json.load(open('projects/ducks/build/lines.json')); q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,min(999,round(s%1*1000)))
for l in J['lines']:
    c=[]
    for i,z in enumerate(l['words']):
        c.append(z); nx=l['words'][i+1] if i+1<len(l['words']) else None; n=sum(len(a[0])+1 for a in c)
        if not nx or n>30 or (z[0][-1] in '.?!' and n>8) or nx[1]-z[2]>.35: q.append((c[0][1],c[-1][2],' '.join(a[0] for a in c))); c=[]
o=[]
for i,(a,b,x) in enumerate(q): b=min(b+.25,q[i+1][0]-.02 if i+1<len(q) else J['duration']); o.append(f'{i+1}\n{t(a)} --> {t(b)}\n{x}\n')
open(D+'captions_english.srt','w').write('\n'.join(o))
open(D+'youtube.txt','w').write('''TITLE (pick one)
1. You Are a Duck. This Lake Has ONE Problem 🦆 (True Story) #shorts
2. 4,273 Birds. 39 Guns. One Day. 🦆 #shorts
3. The Lake That Shot 4,273 Birds in One Day #shorts

DESCRIPTION
You are a duck. You have just flown from Siberia to India and found the perfect lake. There is just one small problem.

On 12 November 1938, the Viceroy's shooting party shot 4,273 birds here in a single day. They were so proud that the number was carved on a pillar.

That very same day, a man named Salim Ali turned 42. As a boy he had shot one little sparrow, and he spent the rest of his life learning about birds. His letters helped to turn this hunting ground into a sanctuary.

The pillar still stands. So does the record. Nobody will ever break it.

Which bird would you fly here to see?

WHAT HAPPENED
The place: Keoladeo National Park, Bharatpur, Rajasthan, India.
1902: the first organised duck shoot.
12 November 1938: a party headed by the Viceroy, Lord Linlithgow, shoots 4,273 birds with 39 guns. It is the highest number on the pillar near the Keoladeo temple.
1956: the marsh becomes a bird sanctuary. The Maharaja and state guests keep their shooting rights.
1972: the last hunting rights end.
1982: it becomes a national park. In 1985 it becomes a UNESCO World Heritage Site.
Today more than 350 kinds of birds have been recorded here.

There is a harder side to this story too. When grazing was suddenly banned in November 1982, villagers who had always used the land protested. Police opened fire and eight people were reported killed.

The officer, the guide, the ranger and the visitor in this film are made up. The Viceroy, the Maharaja and Salim Ali are drawn, and speak no lines, because we did not want to invent any for them.

SOURCES
UNESCO / Wildlife Institute of India, Enhancing Our Heritage, Keoladeo: https://whc.unesco.org/document/6955
UNESCO World Heritage Centre, Keoladeo National Park: https://whc.unesco.org/en/list/340
World Heritage datasheet, Keoladeo National Park: https://yichuans.github.io/datasheet/output/site/keoladeo-national-park
Deccan Herald, Birding in Bharatpur: https://www.deccanherald.com/archives/birding-bharatpur-718600.html
Sahapedia, Keoladeo National Park: https://www.sahapedia.org/keoladeo-national-park-overview
Reader's Digest India, The Remarkable Life and Work of Salim Ali: https://www.readersdigest.in/rd-classics/story-the-remarkable-life-and-work-of-salim-ali-127181

MUSIC
"Inspired", "Sneaky Snitch", "Five Armies", "Touching Moments Two - Higher", "Heartwarming", "River of Io", "Vadodora", "Ascending the Vale"
Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

SOUND
The voices and many of the sound effects were made with ElevenLabs (AI).

TAGS
bharatpur, keoladeo national park, bird sanctuary, salim ali, birdman of india, duck, siberia, bird migration, painted stork, pelican, viceroy, 1938, indian history, wildlife, conservation, rajasthan, true story, history shorts, animation, animated short, toon theory, shorts

PINNED COMMENT
The record of 4,273 will stand forever, because nobody is allowed to try. 🦆 Which bird would you fly here to see?

UPLOAD NOTES
Language: English. Captions: captions_english.srt. Cover: Short_Cover_1080x1920.png.
Keep the MUSIC lines in the description: the licence asks for them.
AI disclosure: voices and some sounds are AI-made; the pictures are animation, not real footage.
The video ends on the same picture it starts with, so it loops.
''')
print(len(q),'captions', q[0], q[-1])
