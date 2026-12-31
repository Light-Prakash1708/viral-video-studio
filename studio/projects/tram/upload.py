# captions and YouTube text for the one-paisa tram war Short
import json; D='/home/user/viral-video-studio/deliverables/kolkata-tram-short/'; J=json.load(open('projects/tram/build/lines.json')); q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,min(999,round(s%1*1000)))
for l in J['lines']:
    c=[]
    for i,z in enumerate(l['words']):
        c.append(z); nx=l['words'][i+1] if i+1<len(l['words']) else None; n=sum(len(a[0])+1 for a in c)
        if not nx or n>30 or (z[0][-1] in '.?!' and n>8) or nx[1]-z[2]>.35: q.append((c[0][1],c[-1][2],' '.join(a[0] for a in c))); c=[]
o=[]
for i,(a,b,x) in enumerate(q): b=min(b+.25,q[i+1][0]-.02 if i+1<len(q) else J['duration']); o.append(f'{i+1}\n{t(a)} --> {t(b)}\n{x}\n')
open(D+'captions_english.srt','w').write('\n'.join(o))
open(D+'youtube.txt','w').write('''TITLE (pick one)
1. This Coin Started a War 🪙🚋 (Kolkata, 1953) #shorts
2. One Paisa. 4,000 Arrests. And They Won. #shorts
3. The City That Fought a War Over ONE Paisa #shorts

DESCRIPTION
In July 1953, the tram company in Kolkata raised the second class fare by one paisa. A third of a cent. Who would even notice?

Everyone.

People climbed on, held out the old fare, and refused to pay one paisa more. The whole city rode free. Then came the arrests, the empty trams, the tear gas, the bullets and the army. About a month later, the old fare was back.

Would you have paid the extra paisa?

WHAT HAPPENED
25 June 1953: the British-owned Calcutta Tramways Company, registered in London, announces the rise.
1 July: the new fare starts. Passengers offer the old one. Conductors are not allowed to take it, so people ride free.
6 July: the boycott. Trams run empty from depot to depot.
15 July: a city-wide strike. Trams burn. Police use tear gas and fire on crowds.
16 July: the army is called in. In some areas residents smash the street lamps.
17 July: the tram workers walk out.
18 July: the government proposes going back to the old fare.
End of July: the movement ends. The old fare stays.
More than 4,000 people were arrested, and several were killed.

The people you see, and the lines they speak, are made up. The events are real.

SOURCES
Sahapedia, Calcutta in the 1950s and 1970s: https://www.sahapedia.org/calcutta-1950s-and-1970s-what-made-it-hotbed-rebellions
Mahanirban Calcutta Research Group, Policies and Practices 80: https://mcrg.ac.in/PP80.pdf
Economic and Political Weekly, 29 December 1990 (S. Guha Roy), reprinted at: https://advocatetanmoy.com/tram-fare-hike-and-communist-violence-in-calcutta-twenty-nine-trams-were-damaged-1953/
Time magazine, 27 July 1953: https://time.com/archive/6869187/india-a-mad-race/

SOUND
The voices, the music and many of the sound effects were made with ElevenLabs (AI). The people are drawn cartoon characters.

TAGS
kolkata, calcutta, tram, kolkata tram, one paisa, 1953, tram fare, indian history, bengal history, history shorts, protest, boycott, west bengal, howrah bridge, victoria memorial, animation, animated short, true story, history explained, toon theory, shorts

PINNED COMMENT
One paisa more. Would you have paid it, or said no? 🪙

UPLOAD NOTES
Language: English. Captions: captions_english.srt. Cover: Short_Cover_1080x1920.png.
AI disclosure: voices, music and some sounds are AI-made; the pictures are animation, not real footage.
The video ends on the same picture it starts with, so it loops.
''')
print(len(q),'captions', q[0], q[-1])
