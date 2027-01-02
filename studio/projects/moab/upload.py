# captions and YouTube text for the Mother of All Bombs Short
import json,os; D='/home/user/viral-video-studio/deliverables/mother-of-all-bombs-short/'; os.makedirs(D,exist_ok=True); J=json.load(open('projects/moab/build/lines.json')); q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,min(999,round(s%1*1000)))
for l in J['lines']:
    c=[]
    for i,z in enumerate(l['words']):
        c.append(z)
        if z[0] in ('M.','O.','A.'): continue
        nx=l['words'][i+1] if i+1<len(l['words']) else None; n=sum(len(a[0])+1 for a in c)
        if not nx or n>30 or (z[0][-1] in '.?!' and n>8) or nx[1]-z[2]>.45: q.append((c[0][1],c[-1][2],' '.join(a[0] for a in c))); c=[]
o=[]
for i,(a,b,x) in enumerate(q): b=min(b+.25,q[i+1][0]-.02 if i+1<len(q) else J['duration']); o.append(f'{i+1}\n{t(a)} --> {t(b)}\n{x}\n')
open(D+'captions_english.srt','w').write('\n'.join(o))
open(D+'youtube.txt','w').write('''TITLE (pick one)
1. This Bomb Is Too Big for a Bomber 💣 #shorts
2. What Is the "Mother of All Bombs"? Explained in 60 Seconds #shorts
3. Why Does a Cargo Plane Drop the Biggest Bomb? #shorts

DESCRIPTION
It is more than 9 metres long and weighs almost 10 tonnes. It doesn't drop from a bomber. It slides out of a cargo plane.

This is the GBU-43/B, better known as the "Mother of All Bombs". It was built in about nine weeks for the Iraq war, never used there, and dropped in combat once, in Afghanistan in 2017. On 2 January 2027 the US said it used one again, on Farsi Island in the Gulf.

How does it work, why does it burst above the ground, and why use something this rare? 60 seconds.

What do you think: a military target, or a message? 👇 Please keep it respectful. There are real people on every side of this.

⚠️ Contains bright flashes.

THE FACTS, AS REPORTED ON 2 JANUARY 2027 (this story is still moving)
Too big for a bomber: its size means a C-130 type transport carries it. A bomber like the B-1 cannot drop it. It is not the heaviest US bomb: the GBU-57 bunker buster is heavier, and does dig into the ground.
Nine metres: 9.2 m long, about 9,800 kg in all. "Two elephants" on the scale is a cartoon comparison with two large elephants.
The air is the weapon: a thin metal case, so most of the force goes into a blast wave just above the surface.
M.O.A.B. officially stands for Massive Ordnance Air Blast.
Farsi Island: about 0.25 square kilometres. If it were a perfect circle it would be about 560 m across. The island on screen is a simplified drawing.
"Used it to threaten ships" is what the US says about Iran's Revolutionary Guards. It is their claim.
Casualties: when this was made, neither US Central Command nor Iran had given a figure for this strike.
The tower: in the video the US released, a tower on the island appears to be still standing after the blast. That is what the picture seems to show, not a confirmed damage report.
"For the message": several analysts say so. The US says the island was an outpost of the Revolutionary Guards.

SOURCES
Air & Space Forces Magazine: https://www.airandspaceforces.com/us-israel-attack-iran-large-scale-airstrikes-renewing-conflict/
The War Zone: https://www.yahoo.com/news/us/articles/gbu-43-mother-bombs-striking-042623301.html
Kyiv Post: https://www.kyivpost.com/post/94374
Defence Blog: https://defence-blog.com/iranian-island-base-hit-by-u-s-mother-of-all-bombs/
Garowe Online: https://www.garoweonline.com/en/news/world/middle-east/us-drops-mother-of-all-bombs-on-iranian-island-used-by-revolutionary-guards
Military.com (nine weeks, never used in Iraq): https://www.military.com/us-drops-mother-of-all-bombs-on-iranian-island-as-strikes-resume
Air & Space Forces Magazine, weapon page: https://www.airandspaceforces.com/weapons/gbu-43-moab/
Air Force Armament Museum: https://afarmamentmuseum.com/artifact/gbu43/
CNN live updates: https://edition.cnn.com/2027/01/01/world/live-news/us-iran-strikes
Wikipedia, Farsi Island: https://en.wikipedia.org/wiki/Farsi_Island
Topic idea: the Financial Times explainer of 2 January 2027

MUSIC
"Impact Prelude", "Static Motion", "Chase Pulse", "Dark Fog", "Lightless Dawn"
Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

SOUND AND PICTURES
The voice and many of the sound effects were made with ElevenLabs (AI). Everything you see is animation, not real footage. The Earth at night uses NASA satellite imagery.

TAGS
mother of all bombs, moab, moab bomb, gbu-43, what is moab, farsi island, iran, us iran, c-130, mc-130, how it works, military explained, world news explained, animation, animated short, explained, toon theory, shorts

PINNED COMMENT
Nine weeks to build. Used twice since 2003. 💣 Facts are as reported on 2 January 2027, sources in the description. What should I explain next? 👇

UPLOAD NOTES
Language: English. Captions: captions_english.srt. Cover: Short_Cover_1080x1920.png.
Post it soon: the story is in the news today, and numbers may change tomorrow.
Keep the MUSIC lines in the description: the licence asks for them.
War topics can get limited ads or an age check on YouTube. The film shows no people being hurt.
AI disclosure: the voice and some sounds are AI-made; the pictures are animation.
''')
print(open(D+'captions_english.srt').read()[:5000])
