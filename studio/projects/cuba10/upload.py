# captions and YouTube text for the Short
import json,re; D='/home/user/viral-video-studio/deliverables/cuba-short/'; J=json.load(open('projects/cuba10/build/lines.json')); q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s%3600//60,s%60,round(s%1*1000)%1000)
for l in J['lines']:
    c=[]; W=l['words']
    for i,w in enumerate(W):
        c.append(w); L=' '.join(x[0] for x in c); n=W[i+1] if i+1<len(W) else None
        if not n or (re.search(r'[.?!]$',w[0]) and len(L)>14) or len(L)+len(n[0])>38: q.append(c); c=[]
open(D+'captions_english.srt','w').write('\n'.join(f"{i+1}\n{t(c[0][1])} --> {t(min(c[-1][2]+.3,q[i+1][0][1]-.02 if i+1<len(q) else 1e9))}\n{' '.join(x[0] for x in c)}\n" for i,c in enumerate(q)))
T='''TITLE (pick one)
1. Why Would America Bomb THIS? $195 Drone vs $100,000,000 Jets #shorts
2. 4 Stealth Jets vs a $195 Drone #shorts
3. 1:57 A.M. The Night America Bombed Cuba #shorts

DESCRIPTION
On 28 December 2026, at 1:57 a.m., four American F-35 stealth jets hit warehouses in Havana. Washington says hidden attack drones were inside. Havana says it never built a weapon to attack America. One expert says a drone in America's own photos looks like a hobby model that sells online for $195.

So what was really inside? Nobody independent has confirmed it.

The other side of the scale: in May 2026, Axios reported that US intelligence believed Cuba had more than 300 military drones.

Watch the full story on the channel: "1:57 A.M. The Night America Bombed Cuba".

All facts are as of 29 December 2026 and may change. Strike scenes, jets and drones are animated. The drone formation is an illustration, not a picture of Cuba's drones. "About 500,000" is simply $100 million divided by $195. The White House says congressional leaders were contacted before the strike; Senator Warner says his text came at 1:53.

SOURCES
NBC News: https://www.nbcnews.com/world/cuba/live-blog/live-updates-us-launches-precision-strike-cuba-trump-rcna616709
CBS News: https://www.cbsnews.com/live-updates/cuba-trump-us-military-strikes-havana/
Axios, May 2026: https://www.axios.com/2026/05/17/us-military-drones-cuba
Al Jazeera: https://www.aljazeera.com/news/2026/12/28/us-launches-strike-on-cuba-what-we-know
The Guardian: https://www.theguardian.com/world/2026/dec/28/cuba-attack-trump-administration
Drone photo: US government (public domain). Map data: NASA, Natural Earth.

MUSIC
"Volatile Reaction", "Crypto", "Impact Prelude", "Rising Tide" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0. http://creativecommons.org/licenses/by/4.0/
"Signal to Noise" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au

The voice and several sound effects were made with ElevenLabs (AI). The people are drawn cartoon characters.

#Cuba #Havana #F35 #WorldNews #ToonTheory

TAGS
cuba, havana, us cuba strike, cuba news, cuba explained, f-35, stealth jet, drone, 195 dollar drone, world news explained, geopolitics, toon theory

PINNED COMMENT
Four $100 million jets. One $195 drone in the photos. And more than 300 military drones, if US intelligence is right. What do you think was really inside? Full story on the channel.

UPLOAD TIP
In YouTube Studio, set the long film as this Short's "Related video". The Short ends on the same picture it starts with, so it loops.
'''
open(D+'youtube.txt','w').write(T); print(len(q),'captions')
