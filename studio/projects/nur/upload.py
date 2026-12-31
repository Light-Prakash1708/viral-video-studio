# captions and YouTube text for the Nur Jahan tiger Short
import json; D='/home/user/viral-video-studio/deliverables/nur-jahan-tiger-short/'; J=json.load(open('projects/nur/build/lines.json')); q=[]; t=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,min(999,round(s%1*1000)))
for l in J['lines']:
    c=[]
    for i,z in enumerate(l['words']):
        c.append(z); nx=l['words'][i+1] if i+1<len(l['words']) else None; n=sum(len(a[0])+1 for a in c)
        if not nx or n>30 or (z[0][-1] in '.?!' and n>8) or nx[1]-z[2]>.35: q.append((c[0][1],c[-1][2],' '.join(a[0] for a in c))); c=[]
o=[]
for i,(a,b,x) in enumerate(q): b=min(b+.25,q[i+1][0]-.02 if i+1<len(q) else J['duration']); o.append(f'{i+1}\n{t(a)} --> {t(b)}\n{x}\n')
open(D+'captions_english.srt','w').write('\n'.join(o))
open(D+'youtube.txt','w').write('''TITLE (pick one)
1. Four Tigers. Six Bullets. The Shooter Was the Empress 🐅 #shorts
2. She Shot 4 Tigers With 6 Bullets From an Elephant 🐘 (True Story) #shorts
3. The Emperor Melted Her Coins. He Forgot One Thing. #shorts

DESCRIPTION
Four tigers. Six bullets. And the shooter was the empress.

In 1617 the Mughal emperor Jahangir went hunting with his wife, Nur Jahan. She asked if she could take the tigers herself. From a little box on top of a nervous elephant she fired six shots, and not one missed. The emperor was so amazed that he wrote it down in his diary.

Later, real gold and silver coins carried her name. No other Mughal queen ever got that. When the next emperor, Shah Jahan, took the throne, he ordered her coins melted down. A few got away. So did the diary.

Would you have dared to try that shot?

⚠️ Contains short bright flashes.

WHAT HAPPENED
April 1617: the hunt, in the country around Mandu in central India. Jahangir writes: "She shot two tigers with one shot each and knocked over the two others with four shots."
"Until now such shooting was never seen, that from the top of an elephant and inside of a howdah six shots should be made and not one miss."
Her reward: a pair of diamond bracelets and 1,000 gold coins scattered over her.
1620s: coins are struck with the name Nur Jahan Badshah Begum.
1627: Jahangir dies. His son Shah Jahan, who later built the Taj Mahal, withdraws her coins and has them melted. Some survive in museums and collections today.
1645: Nur Jahan dies in Lahore.

The emperor speaks only words from his own diary, slightly shortened. Nur Jahan has no lines here, because we did not want to invent any for her. The faces are cartoon drawings, not portraits. The courtiers, the elephant driver, the mint worker, the guards and the woman in the library are made up, and so is the runaway coin.

Tigers are protected today. Hunting them is a crime in India, and in this film every tiger turns into a painting instead.

SOURCES
Tuzuk-i-Jahangiri (Memoirs of Jahangir), vol. 1: https://www.gutenberg.org/ebooks/53674
Tuzuk-i-Jahangiri, vol. 2 (why an elephant makes shooting tigers so hard): https://www.gutenberg.org/ebooks/53716
Ruby Lal, "Tiger Slayer", excerpt in Scroll.in: https://scroll.in/article/1085547
Live History India, Jahangir's scandalous coins: https://www.livehistoryindia.com/story/art-history/jahangirs-scandalous-coins
Google Arts & Culture, coin of Nur Jahan: https://artsandculture.google.com/asset/fAFNwYV5gMvvgQ
The E-Sylum, coins of Nur Jahan: https://www.coinbooks.org/v21/esylum_v21n32a26.html

MUSIC
"Clash Defiant", "Jalandhar", "Volatile Reaction", "Vadodora Chill Mix", "Eastern Thought", "Mystic Force", "Impact Prelude", "Marty Gots a Plan", "Tabuk"
Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

SOUND
The narrator is a free AI voice (Qwen3-TTS). The emperor's voice and many of the sound effects were made with ElevenLabs (AI).

TAGS
nur jahan, noor jahan, mughal empire, jahangir, shah jahan, taj mahal, tiger, elephant, empress, women in history, mughal history, indian history, history shorts, true story, gold coins, animation, animated short, toon theory, shorts

PINNED COMMENT
Four tigers, six bullets, zero misses, from the back of a scared elephant. 🐘 Who is the most underrated queen in history? 👇

UPLOAD NOTES
Language: English. Captions: captions_english.srt. Cover: Short_Cover_1080x1920.png.
Keep the MUSIC lines in the description: the licence asks for them.
AI disclosure: the voices and some sounds are AI-made; the pictures are animation, not real footage.
The video ends on the same eye it starts with, so it loops.
''')
