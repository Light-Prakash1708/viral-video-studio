import re
def cues(W,beats,end):
    B={b['id']:b for b in beats}; c=lambda s:re.sub('[^a-z0-9]','',s.lower())
    fid=lambda b:b if b in B else b+'_1'
    S=lambda b:B[fid(b)]['start']
    def X(b): return B[b]['end'] if b in B else max(v['end'] for k,v in B.items() if k.startswith(b+'_'))
    def at(b,s,n=0):
        b=fid(b); L=[x['start'] for x in W if c(x['word']).startswith(s) and S(b)-.4<=x['start']<B[b]['end']+.05]
        if not L: print('CUE?',b,s); return S(b)
        return L[min(n,len(L)-1)]
    o=[]; f=lambda n,t,g=-14:o.append(('sfx/'+n+'.wav',t,g)); a=lambda n,t,g=-16:o.append((n,t,g))
    ck=lambda t,g=-19,n='chalk2':f(n,t-.05,g); cut=lambda b,g=-24:a('swish',S(b)-.12,g); steps=lambda t,n,g=-27,d=.42:[a('footstep',t+i*d,g) for i in range(n)]
    # act one: the roof
    f('night',0,-30); ck(.25,-15,'chalk3'); ck(1.6,-17); ck(S('a1_2')+.05,-16,'chalk3'); ck(at('a1_2','kitchen')-.1,-17); f('bloom',at('a1_2','balcony')-.1,-19)
    ck(at('a2_1','twenty')-.05,-17); f('clink',at('a2_1','twenty')+.05,-22); ck(at('a2_2','chalk')-.1,-15); a('pop',at('a3_1','meera'),-22); a('pop',at('a3_1','arjun'),-22); steps(S('a3_2')+.4,8)
    f('mat',at('a4_1','wipes')-.05,-14); f('mat',at('a4_1','feet')-.05,-16); f('curious',at('a4_2','no')+.1,-22)
    f('swell',S('a5')-1.05,-22); f('low',at('a5_1','smaller')-.05,-18); ck(at('a5_2','draw')-.15,-17,'chalk3')
    cut('b1'); [(ck(at('b1_2',k)-.05,-18),a('tick',at('b1_2',k),-24)) for k in('study','job','save','buy')]
    f('bloom',S('b2_1')+.2,-24); ck(at('b2_2','money')-.05,-17); cut('b3'); f('clink',at('b3_1','lakh'),-18); f('clink',S('b3_2')+.3,-17); a('counter',S('b3_2')+.5,-27)
    f('reveal',at('b4_1','find')-.1,-19); a('stamp',at('b4_1','sixty')-.05,-19); a('impact',at('b4_2','twelve')-.05,-20); ck(S('b5_1')+.3,-19,'chalkl'); f('ok',at('b5_2','we')+.1,-18)
    # act two: the house that moves
    f('clink',S('c1_1')+.5,-18); f('kaching',at('c1_1','eighty')-.05,-19); a('sparkle',S('c1_2')+.2,-23)
    steps(S('c2_1')+.2,4); f('slide',at('c2_2','moved')-.25,-13); f('bonk',at('c2_2','moved')+.55,-19)
    f('slide',at('c3_1','up')-.1,-15); ck(at('c3_1','fifty')-.1,-17); a('stamp',at('c3_2','ninety')-.05,-17); cut('c4'); a('counter',at('c4_1','thirty')-.1,-25); f('kaching',at('c4_1','one')-.05,-18); f('nope',at('c4_2','two')+.2,-24); f('crowdrun',S('c4_3')+.4,-21)
    cut('c5'); a('impact',at('c5_1','eighteen')-.05,-17); f('slide',at('c5_2','door')-.05,-15); f('crowdrun',S('c6_1')+.1,-20); f('fall',at('c6_2','further')-.1,-20)
    f('night',S('c7')-.6,-30); f('wipe',at('c7_2','wipes')-.1,-12); f('wipe',at('c7_2','wipes')+1.0,-15); f('low',at('c7_2','balcony')+.3,-18)
    # act three
    a('whoosh',S('d1_1')+.4,-24); [a('impact',at('d1_2',k)-.05,-20) for k in('seventy','sixtynine')]; f('low',at('d1_2','forty')-.05,-22); cut('d2'); ck(S('d2_1')+.5,-19,'chalk3'); f('fall',at('d2_2','barely')-.2,-20); f('kaching',at('d2_2','pay')-.05,-21)
    cut('d3'); a('stamp',at('d3_1','never')-.05,-15); a('pop',at('d3_2','forty')-.05,-20); ck(at('d3_2','six')-.05,-19); f('night',S('d4')-.4,-30); f('bloom',at('d4_2','chalk')-.3,-22)
    f('tunnel',S('e1_2')-.1,-21); cut('e2'); ck(at('e2_1','before')-.05,-20); ck(at('e2_1','after')-.05,-20); f('low',at('e2_2','worse')-.05,-18); ck(S('e3_1')+1.,-19,'chalkl'); f('tunnel',at('e3_2','tunnel')-.4,-14); f('low',at('e3_2','dark')-.05,-17)
    f('clink',at('e4_1','coffee')-.05,-17); f('clink',at('e4_1','another')-.05,-17); f('tunnel',S('e4_2')+.2,-20); f('nope',at('e4_2','twice')-.02,-23); a('pop',at('e5_1','app')-.05,-18); f('reveal',at('e5_1','jump')-.1,-21); f('fall',at('e5_2','loses')-.1,-16); f('boom',at('e5_2','loses')+.35,-20)
    a('phonebuzz',at('e6_1','phone')-.35,-16); f('keys',at('e6_1','keys')-.1,-16); f('paper2',at('e6_2','father')-.2,-18); f('kaching',at('e6_2','paid')-.05,-21); cut('e7'); [ck(at('e7_1',k)-.05,-20) for k in('spend','less','bigger')]; ck(at('e7_2','hope')-.05,-18); f('low',at('e7_2','together')+.1,-21)
    ck(at('e8_1','nihilism')-.6,-19,'chalk3'); f('wipe',at('e8_2','attitude')-.1,-17); f('boom',at('e8_2','grief')-.1,-19); f('heart',at('e8_2','grief')+.8,-19); f('heart',at('e8_2','grief')+1.9,-21); f('low',at('e9_2','never')-.1,-20)
    f('night',S('e10')-.5,-30); f('wipe',at('e10_1','wipes')-.1,-12); f('wipe',at('e10_1','wipes')+1.05,-15); f('heart',at('e10_2','who')-.1,-19)
    # act four
    f('auto',S('f2_1')+.1,-26); f('fire',S('f2_2')+.4,-21); [a('tick',at('f2_2','eight')-.6+i*.12,-22) for i in range(8)]; cut('f3'); a('counter',at('f3_1','twentynine')-.3,-25); a('impact',at('f3_1','million')+.1,-21); [f('lock',at('f3_2','lock')-.4+i*.26,-19-i) for i in range(4)]; f('boom',at('f3_2','empty')-.1,-22)
    a('wind',S('f4_1'),-28); f('bloom',S('f5_1')+.4,-24); f('keys',at('f5_1','keys')-.1,-15); cut('f6'); f('reveal',at('f6_1','hundred')-.2,-20); a('wind',S('f6_2'),-26); f('curious',at('f7_1','cant')+.2,-20); ck(at('f7_2','footpath')-.1,-18,'chalk3'); ck(at('f7_2','park')-.1,-18,'chalk3'); f('birds',at('f7_2','air')-.1,-24)
    # the rain
    f('thund',at('g1_1','rain')-.5,-13); f('rain',at('g1_1','rain')-.7,-25)
    f('fall',at('g2','door')-.2,-20); steps(S('g3_1')+.1,6,-22,.24); f('umb',at('g3_1','umbrella')-.15,-13); f('low',at('g3_2','floor')-.1,-20); f('heart',at('g4_2','living')-.1,-21)
    f('boom',at('g5_2','isnt')-.1,-24); ck(S('g6_1')+.05,-16,'chalk2'); f('crowdrun',at('g6_1','runs')-.7,-21); cut('g6_2'); a('murmur',at('g6_2','half')-.2,-29); ck(at('g6_2','flaw')+.3,-18); a('stamp',at('g6_2','broken')-.02,-13); f('boom',at('g6_2','broken')-.02,-17)
    cut('g7'); [ck(at('g7_1',k,int(k=='fix'))-.05,-17,'chalk3') for k in('build','open','make','fix')]; ck(at('g7_2','todo')-.05,-17,'chalk3')
    # morning
    f('birds',S('h1_1')-.4,-22); steps(S('h1_2')-.4,5,-26,.3); ck(S('h2_1')+.15,-16,'chalk3'); f('bloom',at('h2_1','waits')-.1,-24); f('mat',at('h2_2','wipes')-.05,-13); f('mat',at('h2_2','feet')-.05,-15)
    a('murmur',S('h3_1'),-30); ck(at('h3_1','garden')-.3,-19,'chalk3'); ck(at('h3_1','bed')-.3,-19,'chalk3'); ck(at('h3_2','window')-.3,-18,'chalk3'); ck(S('h4_1')+.2,-19,'chalkl'); f('bloom',at('h4_1','kitchen')+.1,-20); ck(at('h4_2','balcony')-.6,-17,'chalk3'); f('bloom',at('h4_2','back')-.1,-15)
    f('rains',S('h5_2')-.4,-26); f('umb',S('h5_2')-.2,-20); a('whoosh',S('h6_1')+.2,-25); f('boom',at('h6_2','doors')-.05,-20); f('bloom',at('h7_2','pass')-.1,-17); ck(end-2.9,-16,'chalk3'); f('chalk2',end-2.0,-19)
    return [dict(name=n,t=round(max(0,t),3),gain=g) for n,t,g in o if t<end-.05]
