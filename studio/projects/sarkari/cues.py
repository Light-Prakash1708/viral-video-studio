import re
def cues(W,beats,end):
    B={b['id']:b for b in beats}; c=lambda s:re.sub('[^a-z0-9]','',s.lower())
    fid=lambda b:b if b in B else b+'_1'
    S=lambda b:B[fid(b)]['start']
    def at(b,s,n=0):
        q=[k for k in B if k==b or k.startswith(b+'_')] if b not in B else [b]
        L=[x['start'] for x in W if c(x['word']).startswith(s) and B[q[0]]['start']-.4<=x['start']<B[q[-1]]['end']+.05]
        if not L: print('CUE?',b,s); return S(b)
        return L[min(n,len(L)-1)]
    o=[]; f=lambda n,t,g=-14:o.append(('sfx/'+n+'.wav',t,g)); a=lambda n,t,g=-16:o.append((n,t,g))
    ty=lambda t,g=-24:f('typew',t,g); mk=lambda t,g=-22:f('mark',t,g); st=lambda t,g=-14:f('thump',t,g); pg=lambda b,g=-20:f('pageflip',S(b)-.1,g); sw=lambda b,g=-23:a('swish',S(b)-.15,g)
    # a
    f('hall',0,-27); a('murmur',.1,-30); [f('tk',.3+i,-20) for i in range(int(S('a2'))-0)]; f('pageflip',at('a2_1','form')-.05,-16); [f('pageflip',at('a2_1','photocopies')+i*.16,-19) for i in range(4)]; [f('pageflip',S('a2_2')+.3+i*.12,-20-i*.4) for i in range(10)]
    o1=at('a3_1','one'); n=int((o1-S('a3'))/.55); [f('tk',o1-(i+1)*.55,-14) for i in range(max(1,n))]; f('bong',o1-.03,-9); f('curious',S('a3_2')+.5,-24)
    l=at('a4','lunch'); f('shutter',l+.28,-7); f('thump',l+1.15,-15); f('sadbone',l+1.5,-22)
    sw('a5'); f('nope',at('a5_1','never')-.05,-22); f('reveal',S('a5_2')-.05,-23); [f('thump',S('a5_2')+.3+i*.3,-24) for i in range(6)]; f('bonk',at('a5_2','work')+.1,-19)
    pg('a6'); [a('pop',at('a6_1','three')-.1+i*.16,-19) for i in range(3)]; mk(at('a6_1','want')-.2); f('low',S('a6_2')-.05,-15)
    # b
    pg('b1'); ty(S('b1_1')+.2); f('thump',at('b1_1','thousand')-.3,-20); f('swell',at('b1_2','fifteen')-1.,-21); f('boom',at('b1_2','fifteen')+.1,-17); mk(at('b1_2','applications')+.4)
    a('murmur',S('b2_1')-.1,-24); a('whoosh',S('b2_1')+.8,-23); f('boom',at('b2_1','chair')-.1,-18); f('shutter',at('b2_2','lunch')-.42,-13); f('bonk',at('b2_2','lunch')+.5,-20)
    pg('b3'); ty(S('b3_1')+.2); st(at('b3_1','twentytwo')-.2,-17); st(at('b3_1','seven')-.2,-17); [a('pop',at('b3_2','three')-.1+i*.2,-18) for i in range(3)]; mk(at('b3_2','applications')-.3)
    # c
    f('hall',S('c1_1')-.3,-29); [a('pop',S('c1_2')-1.4+i*.12,-26) for i in range(6)]; f('bloom',at('c1_2','end')-.1,-17); pg('c2'); f('pageflip',at('c2','thousand')-.3,-16); f('kaching',at('c2','now')-.05,-21); f('coinspin',at('c2','flip')-.35,-17); f('clink',at('c2','tails')+.15,-17)
    ty(S('c3_1')+.1,-26); st(at('c3_1','most')-.06,-13); mk(at('c3_2','certainty')+.5); mk(at('c3_2','certainty')+.9,-24)
    f('shutter',at('c4_1','shut')-.5,-17); f('shutter',at('c4_1','twice')-.42,-14); f('paper2',at('c4_1','hospital')-.2,-17); f('low',at('c4_1','finish')-.1,-20); f('rains',S('c4_2')-.4,-22); f('bloom',at('c4_2','roof')-.5,-14)
    pg('c5'); [f('tk',S('c5')+.1+i*.13,-22) for i in range(16)]; st(at('c5','pension')-.06,-14); a('phonering' if False else 'phonebuzz',at('c5','friday')-.45,-16); f('trap',at('c5','monday')-.35,-11)
    f('ok',S('c6_1')+.1,-23); f('curious',at('c6_1','nose')-.05,-21); f('bonk',at('c6_1','jokes')+.1,-21); ty(at('c6_1','government')-.1,-22); f('reveal',at('c6_1','government')+.35,-15); st(S('c6_2')-.1,-15); f('heart',S('c6_2')+.5,-22)
    # d
    pg('d1'); f('ok',at('d1_1','ticket')-.05,-23); f('kaching',at('d1_1','price')+.2,-22); f('pageflip',at('d1_1','rupees')-.1,-18); st(at('d1_2','years')-.06,-12)
    f('crickets',S('d2_1')-.2,-31); [f('pageflip',at('d2_1',k)-.12,-16) for k in('twentytwo','twentythree','twentyfour')]; [a('pop',at('d2_2',k)-.12,-20) for k in('offices','airports','weddings')]; f('low',at('d2_2','nothing')-.05,-20)
    pg('d3'); f('drip',at('d3','leaks')-.1,-13); st(at('d3','leaks')+.12,-14); f('boom',at('d3','fortyone')-.05,-17); mk(at('d3','crore')+.3)
    f('crickets',S('d4_1')-.3,-32); [a('footstep',S('d4_1')+.3+i*.42,-25) for i in range(4)]; f('clink',at('d4_1','tea')+.1,-22); f('heart',at('d4_2','counting')-.1,-18)
    # e
    [st(at('e1_2','travels')-.1+i*.72,-17) for i in range(5)]; [f('pageflip',at('e1_2','travels')+.35+i*.72,-20) for i in range(4)]; f('nope',at('e2','photocopy')-.02,-21); a('swish',at('e2','home')-.25,-19); f('pageflip',at('e2','spelling')-.2,-17); f('fall',at('e2','exist')-.6,-19)
    f('ok',S('e3')+.1,-22); f('nope',at('e3','crashes')-.03,-15); f('bonk',at('e3','crashes')+.2,-19); f('train',at('e3','delayed')-.7,-16); f('ok',at('e3','last')-.1,-21); mk(at('e3','printout')-.1); f('sadbone',at('e3','printout')+.55,-22)
    f('snips',at('e4_1','cut')-.1,-15); f('snips',at('e4_1','cut')+.6,-16); [f('pageflip',at('e4_1','pieces')+.2+i*.2,-20) for i in range(4)]; f('low',at('e4_2','no')-.08,-16)
    # f
    mk(at('f1_1','name')-.02,-18); f('reveal',at('f1_1','list')-.1,-14); f('happy' if False else 'bloom',S('f1_2')-.1,-17); f('kaching',at('f1_2','sweets')-.05,-23); f('curious',at('f1_2','doesnt')-.05,-20); f('boom',at('f1_2','chair')-.25,-15)
    [st(S('f2_1')+.2+i*.28,-20) for i in range(7)]; f('crickets',at('f2_1','month')-.2,-31); a('swish',S('f2_2')-.1,-22); f('thump',at('f2_2','pats')-.05,-18); f('thump',at('f2_2','pats')+.45,-20); f('sleepy' if False else 'low',at('f2_2','relax')+.1,-24)
    a('murmur',S('f3_1')-.2,-23); f('fall',S('f3_2')+.2,-21)
    # g
    f('hall',S('g1')-.3,-27); f('tk',S('g1')+.2,-16); f('tk',S('g1')+1.2,-16); f('tk',S('g1')+2.2,-16); [f('pageflip',at('g1','photocopies')+i*.13,-20) for i in range(8)]
    o2=at('g2_1','one'); [f('tk',o2-(i+1)*.55,-13) for i in range(max(1,int((o2-S('g2'))/.55)))]; f('bong',o2-.03,-9)
    f('pageflip',at('g3_1','files')+.02,-18); f('pageflip',at('g3_1','office')+.02,-18); f('rain',S('g3_2')-.4,-23); f('bloom',at('g3_2','side')-.1,-14); f('heart',at('g4','roof')-.1,-21); f('low',at('g5_2','everyone')-.1,-18)
    f('tk',S('g6_1')+.3,-14); f('tk',S('g6_1')+1.3,-14); f('tk',S('g6_2')+.2,-13); f('tk',S('g6_2')+1.2,-13); f('heart',S('g6_2')+.3,-16); f('heart',S('g6_2')+1.4,-15); f('shutter',S('g7_1')-.1,-17); st(end-3.2,-13)
    return [dict(name=n,t=round(max(0,t),3),gain=g) for n,t,g in o if t<end-.05]
