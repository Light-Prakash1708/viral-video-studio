import re,wave,os
def cues(W,beats,end):
    B={b['id']:b for b in beats}; c=lambda s:re.sub('[^a-z0-9]','',s.lower()); fid=lambda b:b if b in B else b+'_1'
    S=lambda b:B[fid(b)]['start']; Q=lambda b:[k for k in B if k==b or k.startswith(b+'_')]; Z=lambda b:B[Q(b)[-1]]['end']
    def at(b,s,n=0):
        q=Q(b); L=[x['start'] for x in W if c(x['word']).startswith(s) and B[q[0]]['start']-.4<=x['start']<B[q[-1]]['end']+.05]
        if not L: print('CUE?',b,s); return S(b)
        return L[min(n,len(L)-1)]
    o=[]; f=lambda n,t,g=-14:o.append(('sfx/'+n+'.wav',max(0,t),g))
    def amb(n,a,b,g):
        w=wave.open('projects/darshan/sfx/'+n+'.wav'); L=w.getnframes()/w.getframerate(); t=a
        while t<b-1.5: f(n,t,g); t+=L-2.2
    # a: the river
    amb('river',.1,S('b1'),-23); amb('fire',at('a1','mother')-1.2,S('a2')+1,-27); f('glow',at('a1','mother')-.4,-20); f('shawl',at('a2','shawl')-.7,-17); f('run',at('a2','run')-1.1,-15); f('run',at('a2','run')+.95,-16); f('breath',at('a2','run')-.6,-21); f('heartbeat',at('a2','healer')-.4,-16); f('low',B['a2_2']['start']-.1,-22)
    f('glow',at('a3','where')-.1,-20); f('ghanti',S('a4')+.1,-22); f('cloth',at('a4','uncle')+.2,-22); f('drop',at('a4','river')-.05,-15); f('shawl',S('a5')-.3,-16); f('walk',at('a5','walk')-.1,-17); f('walk',at('a5','walk')+3.6,-20); f('conch',Z('a5')+.1,-22); f('bell',Z('a5')+.45,-19); f('birds',Z('a5')+.6,-25)
    # b: ways of seeing
    f('walk',S('b1')+.3,-21); f('swell',at('b1','arguing')-.8,-22); f('bloom',S('b1_2')-.1,-22); f('bell',at('b1','darsh')-.05,-17)
    amb('fire',S('b2')-.2,S('b3'),-29); [f('thump',at('b2','four')-.1+i*.22,-21) for i in range(4)]; [f('pageflip',at('b2',k)-.2,-17) for k in('hymn','song','ritual','spell')]; [f('glow',at('b2',k)-.05,-24) for k in('hymn','spell')]
    amb('night',S('b3')-.3,S('b4'),-27); f('shimmer',S('b3')+.6,-23); f('swell',S('b3_2')-.7,-20); f('drop',S('b3_3')+.35,-16); f('low',at('b3','perhaps')+.3,-20)
    amb('crickets',S('b4')-.2,S('c1')+1,-31); [f('bell2',at('b4',k)-.1,-21) for k in('astika','nastika')]; f('ghanti',at('b4','cheat')-.05,-18); f('reveal',at('b4','give')-.1,-21); f('dha',at('b4','three')-.05,-16)
    # c: logic
    amb('crickets',S('c1'),S('d1'),-30); amb('fire',S('c1'),S('c2'),-27); f('walk2',S('c1')+.1,-20); f('bell2',at('c1','nyaya')-.1,-19); f('cloth',at('c1','point')-.3,-16); f('dha',at('c1','hill')-.1,-17)
    f('nope',at('c2','no')-.05,-22); f('ok',at('c2','yes')-.05,-21); amb('fire',at('c2','kitchen')-.8,B['c2_2']['start'],-18); f('ignite',at('c2','fire',2)-.15,-13); f('ghanti',at('c3','ask',1)-.05,-20); f('glow',at('c3','already')-.3,-19)
    # d: atoms
    f('birds',S('d1')-.1,-28); [f('tk',S('d1')+.6+i*1.33,-22) for i in range(6)]; f('bell2',at('d1','vaishe')-.1,-19); f('dust',at('d2','dust')-.4,-18); f('bloom',at('d2','six')-.35,-18); f('ghanti',at('d2','six')-.1,-20); f('throw',at('d2','apart')-.2,-16); f('dust',at('d2','together')-.3,-14); f('glow',at('d2','together')-.1,-17); f('dust',S('d3')+.1,-18); f('low',S('d3_2')+.05,-19); f('tk',at('d3','help')+.75,-18)
    # e: the dancer
    f('tabla',S('e1')-.1,-17); f('ghungroo',S('e1')-.1,-17); f('tabla',S('e1')+3.9,-19); f('ghungroo',S('e1')+3.0,-19); f('bell2',at('e1','samkhya')-.1,-19); f('ghungroo',at('e1','dances')-.2,-16); f('heartbeat',S('e1_2')+.2,-19); [f('anklet',at('e2',k)-.1,-15) for k in('body','thoughts','tears')]; f('ghungroo',S('e2')+.2,-20); f('drop',at('e2','tears')+.1,-18); f('swell',at('e2','but')-.7,-20)
    f('anklet',at('e3','seen')-.2,-19); f('ghanti',at('e3','bows')-.1,-18); f('shawl',at('e3','bows')-.3,-20); f('anklets',at('e3','leaves')-.25,-16); f('curtain',at('e3','leaves')+.75,-15)
    # f: the lake
    f('birds',S('f1')-.3,-29); [f('throw',at('f1','throwing')-.1+k,-19) for k in(.0,.8,1.6)]; [f('splash',at('f1','throwing')-.1+k,-14) for k in(.55,1.35,2.15)]; f('bell2',at('f1','yoga')-.1,-20); f('bowl',S('f2')-.1,-17); f('bowl',at('f2','stilling')-.2,-19); f('birds',S('f3'),-28); [f('ghanti',S('f3')+.2+i*.17,-25) for i in range(8)]; f('like',at('f3','instagram')+.1,-18) if os.path.exists('projects/darshan/sfx/like.wav') else f('ok',at('f3','instagram')+.1,-20); f('dha',at('f3','three')-.1,-16)
    f('breath',S('f4')+.2,-14); f('drop',B['f4_2']['start']-.15,-15); f('glow',B['f4_2']['start'],-19); f('splash',at('f4','no')-.05,-22); f('heartbeat',at('f4','her',1)-.4,-18)
    # g: ritual
    amb('fire',S('g1')-.2,S('g2'),-19); f('bell2',at('g1','mimamsa')-.1,-19); f('ghanti',at('g1','word')-.1,-18); f('ignite',at('g1','spoon')+.05,-16); f('bell',at('g1','hour')-.1,-18); f('low',S('g1_2'),-22); amb('river',S('g2')-.2,S('h1'),-26); f('ignite',at('g2','hands')-1.25,-20); f('glow',at('g2','hands')-1.2,-19)
    # h: salt
    amb('crickets',S('h1')-.2,B['h1_2']['start'],-29); f('bell2',at('h1','vedanta')-.1,-19); f('salt',at('h1','salt')-.05,-14); f('birds',B['h1_2']['start']-.2,-25); f('splash',at('h1','give')+.75,-23); [f('drop',at('h2','salt',i)-.06,-17) for i in range(3)]
    amb('sea',S('h3')-.4,S('h5')+2.5,-22); f('swell',at('h3','everywhere')-.9,-21); f('bell',B['h3_2']['start']-.05,-15); f('glow',B['h3_3']['start']-.1,-18); [f('dha',at('h4','teachers')-.7+i*.22,-20) for i in range(3)]; f('shimmer',at('h4','never')-.4,-20); f('bloom',at('h5','holding')-.5,-19); f('low',at('h5','hell')-.15,-16); f('walk2',S('h5_2')+.05,-19); f('conch',at('h5','everyone')-.7,-18); f('crowdrun',at('h5','everyone')-.3,-22); f('bell',at('h5','everyone')-.4,-17); amb('sea',S('h6')-.3,S('i1')+.2,-22); f('glow',at('h6','love')-.8,-19)
    # i: laughter
    f('laugh',S('i1')-1.6,-11); f('laugh',at('i2','butter')+.5,-19)
    f('tabla',at('i1','meet')-.1,-17); f('bell2',at('i1','charvakas')-.05,-20); [f('dha',at('i1',k)-.08,-16) for k in('soul','heaven')]; f('dha',at('i1','life')-.08,-16); f('clink',at('i2','borrow')-.05,-17); f('munch',at('i2','butter')+.15,-16); f('ignite',at('i2','ash')-.2,-19); f('low',at('i3','face')-.2,-17); amb('crickets',S('i3')+1.0,S('j1')-1,-30); f('cloth',B['i3_2']['start']-.2,-20); f('heartbeat',at('i3','restless')-.4,-17); f('pageflip',S('i4')-.05,-17); f('fire',at('i4','enemies')-.4,-24); f('glow',at('i4','sweet')-.4,-20); f('munch',at('i4','sweet')+1.3,-19); f('cloth',at('i4','sits')-.2,-20)
    # j: the Jains
    f('birds',S('j1')-.2,-25); f('birds',S('j1')+7,-27); [f('broom',S('j1')+.3+i*2.5,-18) for i in range(3)]; f('bell2',at('j1','jains')+.35,-20); f('dust',at('j1','dust')-.5,-18); f('elephant',S('j2')+.3,-13); [f('dha',at('j2',k)-.1,-18) for k in('rope','wall','tree')]; f('bell',at('j2','anekant')-.1,-18); f('ghanti',at('j2','little')-.1,-17)
    # k: the Buddha
    amb('night',S('k1')-.3,S('k2'),-28); f('creak',S('k1')-.1,-22); f('walk',at('k1','walked')-.3,-19); f('birds',S('k2')-.2,-30); f('walk',S('k2')+.1,-20); f('cloth',at('k2','give')-.5,-20); f('ghanti',at('k2','mustard')-.25,-19); amb('wind',S('k3')-.2,S('k5'),-29); f('walk',S('k3'),-19); [f('knock',at('k3','door',i)-.12,-15) for i in range(3)]; [f('creak',B['k3_2']['start']+k,-21) for k in(.2,1.5)]; f('low',at('k3','no')-.1,-20); f('heartbeat',S('k4')+.2,-20); f('walk',B['k4_3']['start']+.1,-20); f('crickets',B['k4_3']['start'],-29); f('ignite',at('k5','light')+.45,-16); f('glow',at('k5','light')+.5,-20); amb('fire',S('k5')-.2,S('l1'),-28)
    # l: the thread
    amb('wind',S('l1')-.4,S('l2')+.6,-19); f('thund',S('l1')+.4,-27); f('bell2',at('l1','ajivikas')-.05,-21); f('throw',at('l1','throws')-.1,-15); f('roll',at('l1','throws')+.2,-16); f('roll',at('l1','throws')+2.7,-19); f('thump',at('l1','ends')+.05,-19); [f('dha',at('l1','step',i)-.1,-20) for i in(0,1)]
    f('run',S('l2')+.4,-17); f('run',S('l2')+2.2,-17); f('shawl',at('l2','could')-.7,-16); f('heartbeat',at('l2','could')-.3,-17); f('breath',at('l2','run')+.5,-18); f('dust',at('l2','run')+1.0,-17); f('birds',at('l2','run')+1.4,-25)
    # m: not knowing
    amb('wind',S('m1')-.4,S('n1')-.4,-23); f('bowl',S('m1')+.1,-17); f('bell2',at('m1','ajnana')-.05,-22); f('splash',at('m1','eel')-.2,-20); f('cloth',at('m2','sat')-.3,-17); f('bowl',at('m2','stayed')-.1,-17)
    # n: one light, one lunch
    amb('river',S('n1')-.3,S('n3')-.2,-23); f('swell',S('n1')+.1,-21); f('birds',at('n1','walks')-.3,-25); f('splash',at('n1','walks')+.1,-18); f('drop',at('n1','three')-.1,-20); f('splash',at('n1','out')-.25,-17); f('shimmer',at('n1','out')-.1,-20); f('bell',S('n2')-.02,-15); f('glow',S('n2')+.1,-17); f('bloom',at('n2','light')-.3,-20)
    f('clink',at('n3','lunch')-.15,-15); amb('murmurs',S('n3')-.1,S('o1')+.3,-27) if os.path.exists('projects/darshan/sfx/murmurs.wav') else None; [f('clink',B['n3_3']['start']+k,-22) for k in(.4,1.7,3.1,4.4)]; f('clink',at('n3','fill')-.1,-16)
    # o: everything
    [f(n,at('o1',k)-.25,g) for n,k,g in(('glow','smoke',-21),('dust','atoms',-18),('anklet','one',-17),('sea','ocean',-19),('bell2','god',-19),('ignite','next',-18))]; f('low',at('o1','nothing')-.1,-17); f('birds',S('o2')-.2,-26); f('cloth',at('o2','sat')-.15,-16); f('cloth',at('o2','sat')+.12,-18); f('ghanti',at('o2','question')-.4,-18); f('glow',at('o2','question')-.3,-19)
    # p: the river again
    amb('river',S('p1')-.4,end-2.5,-23); f('walk',S('p1')+.2,-20); f('glow',at('p2','where')-.1,-20); f('shawl',at('p3','takes')-.2,-15); f('shawl',at('p3','puts')-.2,-15); f('heart',at('p3','puts')+.6,-22); f('walk',B['p3_4']['start']+.4,-18); f('walk',B['p3_4']['start']+4.1,-20); f('birds',B['p3_4']['start']+.3,-24); f('bell',Z('p3')+.9,-18); f('conch',Z('p3')+1.6,-24)
    # close-ups
    [f('creak',at('k3','after')+i*.66,-20) for i in range(4)]; [f('bell',at('h5','everyone')-.2+i*.5,-19) for i in range(3)]; f('curtain',at('i3','restless')-.25,-21); f('shimmer',at('b3','expect')-.3,-23); f('glow',at('k1','night')-.3,-23); [f('drop',at('f2','stilling')+.6+i*.7,-22) for i in range(2)]; f('fire' if 0 else 'ignite',at('b1','arguing')-.3,-22); f('thump',at('l1','ends')+.3,-22)
    return o
