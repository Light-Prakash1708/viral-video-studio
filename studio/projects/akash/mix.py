import sys; sys.path.insert(0,'tools'); from fmix import *
END=init('akash'); TT=e('a9')+.15
# ---------------- sounds made for this film
def sring(d=1.3): t=T(d); return sum(np.sin(2*np.pi*f*t+i)*np.exp(-t*(3.2+i*1.1))/(i+1.2) for i,f in enumerate((1870,2790,4130,5650,7120)))*.22*np.clip(t/.002,0,1)+hp(rng.standard_normal(len(t)),4000)*np.exp(-t*40)*.12
def drum(f=58,d=1.5): t=T(d); return np.tanh((np.sin(2*np.pi*(f*t+34*(1-np.exp(-t*20))/20*2))*np.exp(-t*3.6)+lp(rng.standard_normal(len(t)),700)*np.exp(-t*26)*.8)*1.7)*.6
def star(f=1760,d=2.4): t=T(d); x=sum(np.sin(2*np.pi*f*k*t+k)*np.exp(-t*(1.6+.9*i))/(1+i*1.4) for i,k in enumerate((1,1.5,2,3.01)))*np.clip(t/.012,0,1)*.17; return conv(x,2.2,.5,7000)[:int((d+1)*S)]
def wingb(d=.62): t=T(d); return (lp(hp(rng.standard_normal(len(t)),90),900)*np.sin(np.pi*t/d)**2.2*1.5+lp(rng.standard_normal(len(t)),180)*np.sin(np.pi*np.clip(t/d*1.4,0,1))**2*1.2)*.6
def pad(fs=(146.8,220,293.7,440),d=5.): t=T(d); return sum(np.sin(2*np.pi*f*t+.8*np.sin(2*np.pi*.23*t+i))/(i+1.4) for i,f in enumerate(fs))*np.sin(np.pi*t/d)**1.3*.16
def cry(d=.85): t=T(d); f=430+130*np.sin(np.pi*np.clip(t/d,0,1)**.7)+9*np.sin(2*np.pi*7*t); ph=2*np.pi*np.cumsum(f)/S; x=(np.sin(ph)+.6*np.sin(2*ph)+.45*np.sin(3*ph)+.25*np.sin(4*ph))*np.sin(np.pi*t/d)**.7*(1+.25*np.sin(2*np.pi*21*t)); return conv(lp(hp(x,300),3000)*.2,1.2,.3,3000)
def hiss(d=1.1): t=T(d); return hp(rng.standard_normal(len(t)),3800)*np.sin(np.pi*t/d)**1.4*.22
def bark(): t=T(.24); f=520*np.exp(-t*5)+170; ph=2*np.pi*np.cumsum(f)/S; return np.tanh((np.sin(ph)+.7*np.sin(2*ph)+.4*np.sin(3*ph)+lp(rng.standard_normal(len(t)),2400)*.7)*2)*np.clip(t/.008,0,1)*np.exp(-t*13)*.4
def puff(d=.5): t=T(d); return lp(hp(rng.standard_normal(len(t)),500),3600)*np.clip(t/.03,0,1)*np.exp(-t*9)*.35
def murmur(d=3.): t=T(d); return lp(hp(rng.standard_normal(len(t)),180),900)*(.6+.4*np.sin(2*np.pi*3.1*t)*np.sin(2*np.pi*.9*t))*np.sin(np.pi*t/d)*.5
def link(): t=T(.4); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(16+4*i)) for i,f in enumerate((2100,3170,4480)))*.16
MADE.update(sring=sring(),drum=drum(),druml=drum(44,2.4),star=star(),star2=star(2349),star3=star(1318),star4=star(2637),wingb=wingb(),pad=pad(),pad2=pad((130.8,196,261.6,392,523)),padm=pad((130.8,155.6,196,311)),cry=cry(),hiss=hiss(),bark=bark(),puff=puff(),murmur=murmur(),link=link(),suckb=whoosh(1.1,260,3000)[::-1])
ST=('star','star2','star3','star4')
def dots(t,n,dt,g=-19): [fx(ST[(i*3)%4],t+i*dt,g,-.7+1.4*((i*.618)%1)) for i in range(n)]      # stars that light up one by one
def born(t,g=-12): fx('pad2',t-.4,g-4); fx('shimmer',t-.1,g-5); [fx('chime',t+i*.13,g-13+i*.5,-.6+i*.2) for i in range(7)]; fx('bloom',t+.75,g)      # star dust becomes somebody
def bell(t,g=-15): fx('bell2',t,g); fx('low',t,g-5)
# ================= SCORE
mus('sb/sb_hiraeth',4,0,s('a7')-.3,.86,1.6,.9); mus('sb/HymnToTheDawn',4,w('a7','look')-.3,s('b1')-.4,1.02,1.0,.8)
mus('Dhaka',16,s('b1')-.5,s('b3')-.4,.66,.8,.6); mus('Vadodora',10,s('b3')-.4,w('b3','servant')-.4,.85,.5,.5); mus('sb/sb_whatwedontsay',10,w('b3','servant')-.4,s('b5')-.4,.82,.6,.6)
mus('Mystic Force',8,s('b5')-.5,s('b6')-.4,1.0,.4,.3); mus('Five Armies',112,s('b6')-.4,s('b7')-.4,1.2,.1,.5); mus('Healing',8,s('b7')-.3,s('b8')-.4,.95,.8,.7); mus('Ascending the Vale',56,s('b8')-.4,s('b9')-.4,.95,.5,.6)
mus('Marty Gots a Plan',4,s('b9')-.4,s('b10')-.5,.7,.4,.5); mus('sb/AKindOfHope',14,s('b10')-.5,s('c1')-.5,1.1,.7,1.0)
mus('sb/sb_nightfall',10,s('c1')-.6,s('c2')-.4,.9,.8,.6) if os.path.exists(M+'sb/sb_nightfall.mp3') else mus('horror/sb_nightfall',10,s('c1')-.6,s('c2')-.4,.9,.8,.6)
mus('horror/Drums of the Deep',30,s('c2')-.4,s('c4')-.4,.85,.4,.6); mus('horror/Himalayan Atmosphere',24,s('c4')-.4,w('c5','somebody')-.4,.95,.7,.8); mus('sb/sb_childhood',30,w('c5','somebody')-.5,s('c6')-.4,.95,.9,.7)
mus('sb/Penumbra',8,s('c6')-.4,s('c8')-.4,.92,.7,.6); mus('horror/SCP-x2x (Unseen Presence)',14,s('c8')-.4,s('c9')-.4,.8,.5,.6); mus('sb/sb_whatwedontsay',60,s('c9')-.5,w('c9','you')-.4,.85,.6,.5); mus('Hidden Wonders',6,w('c9','you')-.5,s('c11')-.4,.95,.4,.3)
mus('Clash Defiant',4,s('c11')-.45,s('c12')-.35,1.2,.1,.8); mus('sb/sb_hiraeth',64,s('c12')-.4,s('c15')-.4,1.1,.7,.9); mus('Dhaka',60,s('c15')-.4,s('d1')-.6,.5,.4,.5)
mus('sb/sb_iwalkwithghosts',8,s('d1')-.7,s('d2')-.3,.95,1.0,.9); mus('sb/PassageOfTime',4,s('d2')-.5,s('d4')-.4,1.06,.8,.7); mus('Lord of the Land',60,s('d4')-.5,w('d5','but')-.3,1.05,.6,.4); mus('Touching Moments Four - Melody',14,s('d6')-.5,s('d7')-.4,.75,.6,.4)
mus('sb/HymnToTheDawn',64,w('d8','never')-.4,w('d8','walked')-.8,1.2,.8,.5); mus('sb/sb_hiraeth',64,w('d8','walked')-.9,s('d9')-.4,1.1,.7,.9); mus('Healing',50,s('d9')-.4,s('e1')-.5,.85,.6,.7)
mus('sb/GoldenHour',6,s('e1')-.6,s('e4')-.4,.82,.9,.7); mus('Jalandhar',28,s('e4')-.4,s('e5')-.3,.9,.4,.7); mus('sb/sb_thistooshallpass',30,s('e5')-.4,e('e6')+1.6,1.0,.8,1.8)
mus('sb/sb_childhood',4,s('f1')-.6,s('f2')-.4,.8,.8,.6); mus('Vadodora Chill Mix',8,s('f2')-.4,w('f2','so',1)-.4,.75,.4,.5); mus('Ascending the Vale',118,w('f2','so',1)-.5,s('f3')-.4,.92,.5,.5); mus('horror/Oppressive Gloom',20,s('f3')-.4,s('f4')-.5,1.0,.4,.8); mus('horror/Himalayan Atmosphere',70,s('f4')-.5,s('f5')-.4,1.0,.8,.6); mus('sb/MemoriesOfStone',6,s('f5')-.5,s('f6')-.6,1.1,.4,.8)
mus('sb/sb_hiraeth',30,s('f8')-.4,s('g4')-.8,1.05,1.0,1.2); mus('sb/AKindOfHope',40,s('g4')-1.0,END+1.4,1.02,1.2,2.4)
# ================= PLACES
GH=((0,s('b3')-.5),(s('b10')-.5,s('c2')-.4),(s('c15')-.4,s('d2')-.5),(s('e1')-.7,s('e4')-.5),(s('e6')-.6,s('f2')-.4),(s('f6')-.7,s('g1')-.8))
for a,b in GH: amb('river',a,b,-25); amb('crickets',a,b,-31); amb('tanpuraL',a,b,-31)
amb('leaves' if 'leaves' in X_['SF'] else 'birds',s('b3')-.4,s('b5')-.4,-29); amb('birds',s('b3')-.4,s('b5')-.4,-30); amb('tanpura',s('b5')-.4,s('b6')-.4,-26); amb('fire',w('b5','fire')-.4,s('b6')-.4,-20); amb('wind',s('b6')-.4,s('b7')-.4,-18); amb('fire',w('b6','swallows')-.5,w('b6','makes')-.5,-14)
amb('birds',s('b8')-.4,s('b10')-.5,-29); amb('wind',s('c2')-.4,s('c4')-.4,-27); amb('wind',s('c4')-.4,s('c6')-.4,-22); amb('birds',w('c5','one')-.4,s('c6')-.4,-26); amb('crickets',s('c6')-.4,s('c7')-.4,-26); amb('water',s('c6')-.4,s('c7')-.4,-27); amb('night',s('c7')-.4,s('c8')-.4,-30)
amb('birds',s('c8')-.4,w('c8','they')-.4,-30); amb('rain',w('c8','they')-.35,s('c9')-.4,-17); amb('crickets',s('c9')-.4,s('c11')-.5,-27); amb('water',s('c9')-.4,s('c11')-.5,-28); amb('wind',s('c11')-.5,s('c12')-.4,-22); amb('tanpuraL',s('c12')-.4,s('c15')-.4,-28)
amb('wind',s('d2')-.4,s('d3')-.4,-25); amb('wind',s('d3')-.4,s('d9')-.5,-19); amb('sea',s('d9')-.4,s('e1')-.6,-23); amb('crickets',s('e4')-.4,s('e5')-.4,-29); amb('murmur' if 'murmur' in X_['SF'] else 'crickets',s('e4')-.4,s('e5')-.4,-32); amb('tanpura',s('e5')-.4,s('e6')-.5,-29)
amb('birds',s('f2')-.4,w('f2','so',1)-.4,-25); amb('fire',w('f2','so',1)-.4,s('f3')-.4,-22); amb('wind',s('f3')-.4,s('f4')-.5,-22); amb('fire',s('f4')-.5,s('f5')-.4,-19); amb('wind',s('f4')-.5,s('f5')-.4,-27)
amb('river',s('g1')-.9,s('g4')-1.0,-26); amb('birds',s('g1')-.6,s('g4')-1.0,-22); amb('engine',s('g4')-1.0,END+.6,-26); amb('birds',s('g4')-.4,END,-32)
# ================= MOMENTS. the ghat
def pick(*n): return next((x for x in n if x in MADE or x in X_['SF']),n[-1])
O2,O3=1.75,4.15
[(fx('ignite',.1+i*.2,-19+i*.7,-.7+.2*i),fx(ST[i%4],.16+i*.2,-22+i*.6,-.7+.2*i)) for i in range(7)]; fx('conch',.05,-15,.2); fx('swell',.55,-15)
fx('druml',O2,-7); fx('dhol',O2,-11); [fx('ghanti',O2+i*.29,-14+(i%2)*1.2,(-.7,.7)[i%2]) for i in range(8)]; [fx('ding',O2+.14+i*.29,-21,(.5,-.5)[i%2]) for i in range(8) if 'ding' in X_['SF']]; [fx(pick('dhol','drum'),O2+.58*i+.58,-13) for i in range(3)]; [fx('whooshs',O2+i*.73,-17,(-.5,.5)[i%2]) for i in range(3)]; fx(pick('murmur'),O2-.2,-24)
rl=O3+.55; fx('shimmer',O3,-19); fx('drip',rl-.02,-8,.1); fx(pick('splash','drip'),rl,-21,.1); [fx('drip',rl+.34*i+.3,-19-2*i,.1) for i in range(3)]; fx('chimel',rl+.05,-15,.1); [fx('ghanti',O3+.2+i*.55,-26-i,-.5) for i in range(3)]; fx('pad2',O3+.1,-15)
a0=s('a1')-.35; fx('whooshl',a0-.25,-11); fx('swell',a0-.7,-14); fx('wings',a0+.5,-19,.5); fx('shimmer',w('a1','haridwar')+.05,-16); fx('bell2',w('a1','haridwar'),-13); fx('druml',w('a1','haridwar')-.02,-11); [fx('drip',a0+.7+i*.5,-20,(-.7,.6,-.3,.5)[i%4]) for i in range(5)]
a1b=w('a1','the',1)-.35; [fx('step',a1b+.1+i*.3,-19-.5*i,-.1+.06*i) for i in range(11)]; [fx('anklet',a1b+.25+i*.6,-25-.5*i,.3) for i in range(5)]; fx('coo',a1b+1.2,-26,-.6)
fx('low',s('a2')-.3,-17); fx('windfall',s('a2')-.4,-19); fx('drip',s('a2')+.5,-20,-.5)
mb=w('a2','she')-.4; fx('swell',mb-.7,-18); fx('shimmer',mb,-17); fx('pad2',mb-.1,-11); fx('wings',mb+.3,-19,-.5); [fx(pick('dust','puff'),mb+1.0+i*.45,-18-i,.2) for i in range(3)]; [fx('drip',mb+1.2+i*.31,-17-(i%3),.1) for i in range(6)]
mc=w('a2','now')-.35; fx('suckb',mc-.9,-19); fx(pick('bowl','bell2'),w('a2','empty')-.45,-13); fx('star2',w('a2','empty')-.3,-11); fx('low',mc,-18); md=w('a2','and')-.3; fx('shawl',md+.6,-20,-.2); fx('breath',md+1.5,-22)
fx('swell',w('a7','look')-1.1,-13); fx('whooshl',w('a7','look')-.35,-15); fx('pad2',w('a7','look')+.3,-14); dots(w('a7','look')+.4,8,.23,-22)
bk=s('a8')-.5; fx('whooshl',bk+.1,-12); fx('bloom',bk+1.0,-14); fx('pad2',bk+.4,-13); t1=w('a8','oldest')-.3; dt=(w('a8','some')-.7-t1)/4; [(fx(pick('pageflip','paper2','shawl'),t1+i*dt+.05,-12,.3-.15*i),fx(ST[i],t1+i*dt+.6,-17,.4)) for i in range(4)]
cb=w('a8','some')-.4; fx('whooshl',cb+.1,-10,-.6); fx('whooshl',cb+.9,-11,0); fx('whooshl',cb+1.7,-12,.6); fx('shimmer',cb+.2,-16); [fx('chime',cb+.15+i*.17,-24,-.8+.13*i) for i in range(12)]; [born(s('a9')+.7+i*.22,-19) for i in range(0,4,2)]
fx('rise',TT-2.4,-17); fx('druml',TT+.25,-5); fx('dhol',TT+.25,-11); fx('bell2',TT+.3,-14); fx('shimmer',TT+.4,-17); fx('pad2',TT+.1,-11)
# Garuda
fx('chime',s('b1')-.4,-24); fx('star2',s('b2')-.1,-15,.2); dots(s('b2')+.3,7,.2,-22); born(w('b2','garuda')+.1,-10); fx('falcon',w('b2','garuda')+.75,-17,-.2); [fx('wingb',w('b2','garuda')+.9+i*.62,-15-i) for i in range(3)]; fx('star3',w('b2','seventeen')-.3,-19)
fx('step',w('b3','mother')-.3,-26); fx('hooves',w('b3','bet')-.6,-22,.5); ch=w('b3','cheat')-.5; [fx('hiss',ch+.05+i*.14,-15,.5) for i in range(5)]; fx('low',ch+.6,-15); [fx('hiss',ch+.5+i*.4,-19,(-.6,.6,0,-.3)[i]) for i in range(4)]; sv=w('b3','servant')-.5; [fx('link',sv+i*.052,-13+(i%3),-.2+i*.03) for i in range(18)]; fx('druml',sv+.95,-9); fx('chime',w('b3','one')-.1,-25)
[fx('hiss',w('b3','thousand')+i*.5,-19,(-.7,.7,-.3)[i%3]) for i in range(4)]; fx('heartbeat',s('b4')-.6,-16); fx('hiss',e('b4')+.1,-13,-.5); fx('hiss',e('b4')+.4,-15,.5)
fx('bloom',s('b5')-.3,-12); fx('bell2',s('b5')-.1,-17); fx('shimmer',s('b5'),-18); fx('ignite',w('b5','fire')-.42,-6); fx('ignite',w('b5','fire')-.15,-10,.5); fx('ignite',w('b5','fire')-.2,-10,-.5); fx('sring',w('b5','wheel')-.35,-9); [fx('whooshs',w('b5','wheel')+i*.36,-17,(-.4,.4)[i%2]) for i in range(8)]; fx('hiss',w('b5','guards')-.3,-9,-.7); fx('hiss',w('b5','guards')-.1,-9,.7); fx('low',w('b5','guards')-.3,-9); fx('burn',w('b5','burn')-.05,-11)
fx('falcon',s('b6')-.3,-9); fx('drum',s('b6')-.35,-6); [fx('wingb',s('b6')-.3+i*.37,-5-.4*i,(-.3,.3)[i%2]) for i in range(5)]; sw=w('b6','swallows')-.55; fx('ignite',sw,-10,.5); fx('suckb',sw+.1,-9,-.5); fx('gulp',sw+1.0,-7,-.3); fx('splashbig',sw+1.35,-7,.2); fx('steam',sw+1.6,-9,.4); fx('fizz',sw+1.8,-12,.5)
mk=w('b6','makes')-.55; fx('suckb',mk-.3,-13); fx('pop',mk+.35,-15) if 'pop' in MADE or 'pop' in X_['SF'] else None; [fx('sring',mk+.8+i*.62,-11,(-.5,.5,0)[i]) for i in range(3)]; [fx('whooshl',mk+.5+i*.66,-9,(-.6,.6,0)[i]) for i in range(3)]; [fx('flap',mk+.4+i*.1,-19) for i in range(22)]
th=w('b6','dust')-.2; fx('whooshl',th-.3,-6); fx('dust',th,-8); fx('windfall',th+.1,-9); fx('hiss',th+.4,-7,-.7); fx('hiss',th+.55,-7,.7); fx('druml',th+.05,-7)
fx('bloom',w('b7','holding')-.3,-9); fx('bell2',w('b7','holding')-.1,-13); fx('pad2',w('b7','everlasting')-.5,-10); fx('shimmer',w('b7','everlasting')-.1,-17); [fx('heartbeat',w('b7','his')-.1+i*.98,-12) for i in range(3)]; fx('low',w('b7',"doesn't")-.3,-14); fx('puff',w('b7','sip')+.4,-22)
fx('grass',w('b8','down')-.1,-13,.1); fx('thump',w('b8','grass')-.05,-13,.1); g1=w('b8','let')-.1; [fx('link',g1+i*.045,-9+(i%3),.3+.04*(i%5)) for i in range(16)]; fx('bloom',g1+.05,-12,.3); fx('harpup',g1+.2,-17,.3); fx('druml',g1,-8)
tk=w('b9','took'); fx('swell',tk-1.0,-14); fx('whooshl',tk-.1,-12); fx('shimmer',tk,-15); [fx('hiss',tk+.5+i*.2,-14,(-.7,.7,-.3,.3)[i]) for i in range(4)]; [fx('grass',w('b9','licked')-.1+i*.42,-17) for i in range(4)]; fx('slurp',w('b9','drop')-.4,-22); fx('sring',w('b9','two')-.35,-8); fx('snip',w('b9','two')-.3,-10); fx('hiss',w('b9','two')+.15,-11); fx('hiss',w('b9','snake')+.1,-14)
[fx('wingb',s('b10')-.3+i*.76,-9-(.5*i),-.5+.13*i) for i in range(8)]; mo=w('b10','wanted')-.3; born(mo+.8,-9); fx('star2',mo+1.6,-16,.2); fx('chimel',w('b10','home')-.05,-19)
# Kalpurush, the child of six mothers
fx('whooshl',s('c1')+.1,-19); bell(s('c1')-.2,-23); [fx('star',w('c1','three')-.05+i*.28,-12,-.2+.2*i) for i in range(3)]; dots(w('c1','everybody')-.2,10,.17,-21); born(w('c1',"he's")+.2,-9); fx('sring',w('c1','hunter')-.1,-19); fx('suckb',w('c1','child')-1.6,-16); born(w('c1','child')-.9,-11)
fx('low',w('c2','tarakasura')-.5,-8); fx('druml',w('c2','tarakasura')-.1,-7); fx('swell',w('c2','given')-.6,-16); fx('bowed',w('c2','clever')-.4,-20) if 'bowed' in X_['SF'] else None; fx('drum',s('c3')-.1,-12); fx('low',w('c3','baby')-.2,-12); fx('thund',e('c3')+.05,-14)
fx('windfall',s('c4')-.4,-15); fx('low',w('c4','lost')-.2,-16); fx('bowl',w('c4','shut')-.1,-14); [fx('step',s('c5')+.2+i*.42,-19,.6-.06*i) for i in range(5)]; fx('shawl',w('c5','sat')-.1,-17,.2); fx('ignite',w('c5','sat')+.4,-24,.1); wt=w('c5','waited')-.2; fx('windfall',wt+.1,-16); fx('pad',wt,-12); [fx('chime',wt+.6+i*.42,-26,(-.6,.6)[i%2]) for i in range(8)]; op=w('c5','opened')-.15; fx('swell',op-1.2,-13); fx('bloom',op,-9); fx('bell2',op+.05,-13); fx('harpup',op+.4,-19)
fx('grass',s('c6')-.2,-18,-.4); fx('bloom',w('c6','born')-.3,-15); [fx('cry',t,g,.05) for t,g in((w('c6','nobody')+.75,-15),(w('c6','crying')-.95,-11),(e('c6')+.1,-10))]
fx('whooshl',w('c7','higher')-.3,-15); fx('pad2',w('c7','tiny')-.6,-15); [fx(ST[i%4],w('c7','count')+.12+i*.3,-11,-.5+.2*i) for i in range(6)]
ru=w('c8','rumour')-.5; [fx(('whisper','whisper2')[i%2],ru+.1+i*.5,-10,(-.8,-.2,.4,.8)[i%4]) for i in range(5)]; fx('low',ru,-14); fx('drone',ru+.3,-23); tr=w('c8','they')-.35; [fx('knockdoor' if i<1 else 'slab',tr+.42+i*.14,-6-.4*i,-.8+.32*i) for i in range(6)]; fx('thund',tr+.6,-12); fx('druml',tr+1.25,-10)
[fx('cry',t,-19,.4) for t in(s('c9')+1.4,w('c9','baby')-1.0)]; [fx('anklet',s('c9')+i*.36,-23,-.6+.06*i) for i in range(9)]; fx('bloom',w('c9','you')-.4,-11); fx('giggle' if 'giggle' in X_['SF'] else 'chime',w('c9','rest'),-20); gr=w('c10','grew')-.2; [fx(('coin' if 0 else 'harpup','chime','star4','chime','star2')[i],gr+i*.13,-14-(i%2),-.5+.25*i) for i in range(5)]; [fx('idea',gr+i*.13,-21,-.5+.25*i) for i in range(5)]
pk=w('c11','picked')-.2; fx('druml',s('c11')-.4,-5); fx('dhol',s('c11')+.2,-9); fx('dhol',s('c11')+.55,-10); [fx('drum',w('c11','seventh')+i*.5,-11) for i in range(3)]; fx('sring',pk+.4,-7); fx('swell',pk+.5,-11); t0=e('c11')+.05; fx('growl',t0+.05,-9,.4); fx('rise',t0-1.6,-13); fx('whooshl',t0+.68,-3,-.3); fx('whooshs',t0+.8,-6,.2); hh=t0+1.25; fx('druml',hh,0); fx('thund',hh,-5); fx('ignite',hh,-6,.3); fx('burn',hh+.1,-7,.3); fx('windfall',hh+.4,-10); fx('bell2',hh+.1,-16)
fx('pad2',s('c12')-.5,-12); fx('conch',s('c12')-.2,-21); fx('chimel',w('c12','turned')-.2,-19); fx('heartbeat',w('c12','six')-.1,-16); cm=w('c13','come')-.1; fx('swell',cm-.3,-13); fx('whooshl',cm+.5,-14); dots(cm+1.0,6,.2,-13); born(s('c14')-.1,-11); bell(w('c14','krittika')-.1,-19); fx('chime',s('c15')-.2,-24)
# the dog
bell(s('d1')-.25,-14); bell(s('d1')+.95,-18); [fx('chime',w('d1','follow')+.2+i*.075,-27+i*.25,-.5+.04*i) for i in range(24)]; fx('star2',w('d1','miss')-.05,-7,.05); fx('pad2',w('d1','miss')-.1,-11); fx('bloom',w('d1','brightest')-.1,-15); born(w('d1','think')+1.3,-14); fx('chimel',w('d1','walking')+.3,-22)
[fx('walk',s('d2')+i*2.4,-22) for i in range(4)] if 0 else [fx('step',s('d2')-.2+i*.36,-23,(-.5,.5,-.2,.2)[i%4]) for i in range(26)]; fx('puff',w('d2','gave')+.6,-23); dg=w('d2','dog')-.5; [fx('pat',dg-.5+i*.17,-14,-.7+i*.07) for i in range(10)]; fx('bark',dg+.62,-9,-.1); fx('bark',dg+.92,-12,-.1); fx('harpup',w('d2','came'),-23)
[fx('step',s('d3')-.3+i*.44,-20,(-.4,.4,-.1,.2)[i%4]) for i in range(29)]; [(fx('thump',w('d3',k)-.1+.62,-11,p),fx('puff',w('d3',k)+.6,-14,p),fx('low',w('d3',k)+.5,-13),fx('shimmer',w('d3',k)+.9,-20,p),fx('chimel',w('d3',k)+1.0,-25,p)) for k,p in(('draupadi',-.4),('sahadeva',-.3),('nakula',-.1),('arjuna',.1),('bhima',.3))]
fx('windfall',w('d3','until')-.6,-11); [fx('step',w('d3','until')+i*.62,-22) for i in range(7)]; [fx('pat',w('d3','until')+.2+i*.21,-25) for i in range(20)]; fx('heartbeat',w('d3','dog')-.1,-15)
cr=w('d4','chariot')-.7; fx('swell',cr-.9,-10); fx('hooves',cr,-10,.4); fx('wheels',cr+.2,-16,.4); fx('bloom',cr+.5,-9); fx('horn2',cr+.3,-15,.4); fx('druml',cr+1.6,-8); fx('bell2',w('d4','door')-.2,-15); fx('shimmer',w('d4','opens'),-17); fx('chimel',s('d5')-.2,-22); fx('drum',w('d5','but')-.2,-10); fx('low',w('d5','no')-.3,-12); fx('bark',e('d5')+.35,-19,-.4) if 0 else fx('pat',e('d5')+.4,-20,-.4)
[fx('shimmer',w('d6','buried')+i*.35,-24,-.7+i*.35) for i in range(5)]; [fx('heartbeat',w('d6','and')-.9+i*1.05,-13) for i in range(2)]; fx('low',s('d6')-.2,-17)
nv=w('d8','never')-.3; fx('pat',s('d8')-.1,-22,.2); fx('swell',nv-1.0,-8); fx('rise',nv-2.2,-15); fx('druml',nv+.75,-2); fx('bloom',nv+.7,-6); fx('bell2',nv+.78,-9); fx('conch',nv+.9,-15); fx('pad2',nv+.6,-7); fx('chimel',w('d8','dharma')-.1,-18); fx('pad2',w('d8','goodness')-.4,-14); db8=w('d8','walked')-.75; fx('whooshl',db8-.3,-17); born(db8+1.0,-11); [fx('step',db8+.1+i*.46,-21,.2) for i in range(12)]; [fx('pat',db8+i*.24,-22,-.3) for i in range(22)]; fx('low',w('d8','nobody')-.2,-16)
fx('whooshl',s('d9')+.7,-18); born(w('d9','same')-.2,-11); fx('bark',w('d9','dog')-.35,-15,.2); fx('star2',w('d9','star',1),-18)
# Arundhati
bell(s('e1')-.3,-17); bell(s('e1')+.75,-19); [fx(ST[i%4],w('e1','seven')-.15+i*.16,-13,-.6+.2*i) for i in range(7)]; dots(w('e1','seven')+1.0,7,.2,-21); fx('pad',w('e1','sages')-.3,-14); born(w('e1','second')+1.5,-13); fx('suckb',w('e1','now')-.7,-16); fx('pad2',w('e1','look')-.2,-13)
fx('star4',s('e2')+.2,-13,-.2); fx('chime',w('e2','tiny')-.1,-20); born(s('e3')+.6,-9); bell(w('e3','arundhati')-.1,-20)
[fx('ghungroo',s('e4')+.2+i*.9,-25,.5) for i in range(3)]; fx('dha',s('e4')-.1,-14); fx('dhol',s('e4')+.22,-15); [fx('anklet',s('e4')+.1+i*.4,-22,.4) for i in range(6)]; fx('star2',w('e4','shows')+.1,-13,-.4); fx('star4',w('e4','shows')+.35,-15,-.35); fx('drum',w('e4','big')-.1,-17); fx('drum',w('e4','small')-.1,-17); fx('heartbeat',w('e4','two',1)-.15,-13); fx('bloom',w('e4','two',1)-.1,-15); fx('chimel',w('e4','them',2),-21)
born(s('e5')+.6,-11); [fx('whooshl',s('e5')+1.2+i*1.5,-22,(-.6,.6)[i%2]) for i in range(3)]; fx('pad2',w('e5','they',1)-.3,-11); fx('star3',w('e5','eighty')-.2,-17); fx('low',s('e6')-.3,-17); fx('chimel',w('e6','she')-.2,-19); born(w('e6','she')+.2,-14); fx('shawl',w('e6','she')+.4,-21,-.4)
# Shukra
bell(s('f1')-.25,-18); fx('coo',s('f1')+1.6,-20,.6); fx('star2',w('f1','brightest')-.1,-7,.05); fx('pad2',w('f1','brightest')-.1,-11); fx('dha',w('f1','shukravar')-.1,-16); fx('tabla',w('f1','friday')-.05,-16)
fx('bell',s('f2')-.35,-20,.5); fx('ding3' if 'ding3' in X_['SF'] else 'idea',w('f2','best')-.1,-20); fx('whooshs',w('f2','son')-.7,-18); fx('low',w('f2','same')+.2,-18); [fx('step',w('f2','so',1)-.1+i*.43,-19,-.6+.09*i) for i in range(6)]; fx('ignite',w('f2','so',1)-.3,-15); [fx('growl',w('f2','demons')-.3+i*.12,-22,.2+i*.12) for i in range(2)]; [fx('drum',w('f2','demons')-.1+i*.5,-15) for i in range(3)]
wr=w('f3','war')-.3; fx('rise',wr-1.6,-14); fx('horn2',wr,-9,-.6); fx('crowdrun',wr+.1,-14,-.5); [fx('drum',wr+.2+i*.4,-9) for i in range(5)]; fx('thund',wr+.3,-10); tk=w('f3','took')-.1; fx('suckb',tk-1.0,-10); fx('druml',tk+.05,-5); fx('burn',tk+.1,-12); fx('windfall',tk+.6,-11); fx('chimel',tk+1.2,-19)
fx('creak',w('f4','hung')-.2,-12); fx('creak',w('f4','down')+.6,-15); fx('ignite',w('f4','fire')-.2,-11); fx('breath',w('f4','breathed')-.1,-10); fx('steam',w('f4','smoke')-.2,-18); yr=w('f4','thousand')-1.0; fx('whooshl',yr+.2,-13); fx('windfall',yr+.8,-12); [fx(('birds' if 0 else 'chime'),yr+i*.32,-26,(-.6,.6)[i%2]) for i in range(8)]; [fx('heartbeat',w('f4','wanted')+i*1.1,-13) for i in range(3)]; fx('low',w('f4','word')-.2,-12); fx('swell',w('f4','back')-1.0,-12); fx('druml',w('f4','dead')-.05,-9)
fx('pad2',s('f5')-.4,-9); fx('bell2',s('f5')-.1,-12); fx('shimmer',w('f5','gave')-.2,-14); fx('bloom',w('f5','gave')+.7,-10); f8=s('f8')-.15; fx('whooshl',f8-.3,-16); [born(f8+.75+i*.2,-13-i) for i in range(4)]; fx('chimel',w('f8','and')-.1,-21)
# morning
fx('swell',s('g1')-1.0,-14); fx('conch',s('g1')-.5,-20,.5); fx('ghanti',s('g1')+.4,-19,.4); [fx('chime',s('g1')-.2+i*.32,-24-.25*i,(-.6,.5,-.2,.7)[i%4]) for i in range(16)]; fx('wings',s('g1')+1.2,-17,-.4); fx('coo',s('g2')+.9,-23,.5); fx('bloom',w('g3','bright')-.3,-13); fx('pad2',w('g3','only')-.2,-12)
fx('kaching' if 0 else 'horn2',s('g4')-.8,-30,.6); fx('ticks',s('g4')-.4,-30); fx('bell',s('g4')-.7,-17,.6); [fx('creak',s('g4')+1.5+i*3.7,-27,(-.5,.5)[i%2]) for i in range(5)]; fx('tap',w('g4','pot')-.2,-19,-.2); fx('chime',w('g6','story')-.15,-18); fx('shimmer',w('g6','long')-.3,-18); fx('pad2',w('g6','long')-.3,-12)
PH=s('g7'); fx('chime',PH-.03,-12,.3); fx('shimmer',PH+.02,-18,.3); fx('swell',e('g7')+.3,-13); fx('shimmer',e('g7')+1.2,-15); [fx('chime',e('g7')+1.4+i*.22,-26,(-.7,.1,.7)[i%3]) for i in range(12)]; fx('druml',e('g7')+1.5,-9); fx('dhol',e('g7')+1.5,-12); fx('bell2',e('g7')+1.55,-13); fx('dha',e('g7')+2.3,-13,-.3); fx('dha',e('g7')+2.52,-13,.3); fx('druml',e('g7')+2.75,-10); fx('conch',e('g7')+2.8,-24)
# ---------------- the shots cut in between
ex=w('c1','everybody')-.25; fx('whooshs',ex-.12,-13); fx('low',ex,-15); [fx('star',ex+.22+i*.16,-13,-.2+.2*i) for i in range(3)]
ex=w('c7','count')-.25; fx('whooshs',ex-.1,-18); [fx('tick' if 'tick' in X_['SF'] else 'chime',ex+.15+i*.32,-22) for i in range(3)]
ex=w('d1','think')-.3; fx('swell',ex-.7,-16); fx('pad2',ex,-9); fx('shimmer',ex,-17); amb('birds',ex,ex+2.4,-22); [fx('step',ex+.1+i*.37,-18,(-.3,.3)[i%2]) for i in range(6)]; [fx('anklet',ex+.1+i*.37,-23,-.2) for i in range(6)]; fx('suckb',ex+1.3,-18)
ex=s('d3')-.42; [fx('step',ex+.1+i*.36,-14-(i%2),(-.3,.1)[i%2]) for i in range(5)]; [fx('pat',ex+.1+i*.17,-19,.3) for i in range(10)]
ex=w('e1','now')-.35; fx('whooshs',ex-.1,-18); ex=w('e2','tiny')-.3; fx('whooshs',ex-.12,-14); fx('low',ex,-17); fx('star4',ex+.32,-11,.2)
ex=w('g6','long')-.35; fx('swell',ex-.6,-17); amb('crickets',ex,e('g6')+.4,-22); fx('pad',ex+.2,-13)
def voice(q,x):
    k=q['who']
    if k=='sadhu': return conv(x+lp(x,210)*.34,1.1,.08,4000)
    if k=='tarak': return conv(np.tanh((x+lp(x,240)*.5)*1.2)*.95,2.4,.28,3000)
    if k=='indra': return conv(x+lp(x,220)*.35,2.8,.28,3600)
    if k in('garud','skand'): return conv(x+lp(x,220)*.2,1.9,.18,4200)
    if k=='yudh': return conv(x+lp(x,220)*.3,1.5,.12,3600)
    if k in('kid','anu'): return conv(x+lp(x,240)*.18+hp(x,5200)*.1,.6,.07,4200)
    return x+lp(x,230)*.22+hp(x,5200)*.12
finish(voice)
