# captions and YouTube text for the Short
import json,re; D='/home/user/viral-video-studio/deliverables/cuba-short/'; J=json.load(open('projects/cuba9/build/lines.json')); q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s%3600//60,s%60,round(s%1*1000)%1000)
for l in J['lines']:
    c=[]; W=l['words']
    for i,w in enumerate(W):
        c.append(w); L=' '.join(x[0] for x in c); n=W[i+1] if i+1<len(W) else None
        if not n or (re.search(r'[.?!]$',w[0]) and len(L)>14) or len(L)+len(n[0])>38: q.append(c); c=[]
open(D+'captions_english.srt','w').write('\n'.join(f"{i+1}\n{t(c[0][1])} --> {t(min(c[-1][2]+.3,q[i+1][0][1]-.02 if i+1<len(q) else 1e9))}\n{' '.join(x[0] for x in c)}\n" for i,c in enumerate(q)))
T='''TITLE (pick one)
1. This Text Came 4 Minutes Before the Bombs #shorts
2. $195 Drone vs $100,000,000 Jet #shorts
3. 1:57 A.M. The Night America Bombed Cuba #shorts

DESCRIPTION
At 1:53 a.m. on 28 December 2026, an American senator got a text from the secretary of state. By the Pentagon's own timeline, the bombs were already gliding toward Havana.

This Short separates what is confirmed from what is claimed. Washington says the warehouses held attack drones. Havana says that is a lie. No independent party has confirmed what was inside.

All facts are as of 29 December 2026 and may change. Strike scenes are animated reconstructions. The White House says congressional leaders were contacted before the strike; Senator Warner says his text came at 1:53.

SOURCES
NBC News: https://www.nbcnews.com/world/cuba/live-blog/live-updates-us-launches-precision-strike-cuba-trump-rcna616709
CBS News: https://www.cbsnews.com/live-updates/cuba-trump-us-military-strikes-havana/
Al Jazeera: https://www.aljazeera.com/news/2026/12/28/us-launches-strike-on-cuba-what-we-know
The Guardian: https://www.theguardian.com/world/2026/dec/28/cuba-attack-trump-administration
Pictures: US government images (public domain), US Air Force U-2 photo, October 1962 (public domain). Map: NASA, Natural Earth.

MUSIC
"Volatile Reaction", "Oppressive Gloom", "Impact Prelude", "Investigations", "Rising Tide" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0. http://creativecommons.org/licenses/by/4.0/
"Signal to Noise", "Nightfall" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au

The voice is AI-generated.

#Cuba #Havana #WorldNews #Explained #ToonTheory

TAGS
cuba, havana, us cuba strike, cuba news, cuba explained, f-35, cuban missile crisis, world news explained, geopolitics, toon theory

PINNED COMMENT
In 1962 the world had thirteen days to think. This time, one senator had four minutes. Should a president need a vote before a strike like this? (The full documentary is coming to the channel.)
'''
open(D+'youtube.txt','w').write(T); print(len(q),'captions')
