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
    o=[]; f=lambda n,t,g=-14:o.append(('sfx/'+n+'.wav',t,g)); a=lambda n,t,g=-16:o.append((n,t,g)); sw=lambda b,g=-23:a('swish',S(b)-.15,g); mk=lambda t,g=-22:f('mark',t,g)
    # a
    f('birds',0,-25); f('coo',.15,-17); f('bloom',at('a1_1','punch')-.05,-20); f('curious',S('a1_2')+.35,-21)
    f('clink',at('a2','ikea')-.2,-18); sw('a3'); f('likes',S('a3')+.2,-23); f('likes',at('a3','bullies'),-25); [f('thump',at('a3',k)-.08,-19) for k in('orphan','bullies','broken')]
    f('low',at('a4_1','wrong')-.1,-16); f('squeak',at('a4_1','wrong')+.5,-24); f('swell',S('a4_2')-.6,-22); mk(at('a4_2','everything')+.35)
    # b
    sw('b1'); f('birds',S('b1_1' if 'b1_1' in B else 'b1'),-27); f('grunt',at('b1','mother')-.3,-25); f('cooq',at('b1','care')+.2,-20); f('ok',at('b1','keepers')-.1,-22); f('cooh',at('b1','hand')+.35,-20)
    sw('b2'); f('heartbeat',at('b2_1','alive')-.7,-17); [a('pop',at('b2_2',k)-.15,-19) for k in('towels','toys')]; f('patter',at('b2_2','chose')-.55,-18); f('cooh',at('b2_2','orangutan')+.35,-18)
    d=B[fid('b3')]['end']-S('b3'); f('patter',S('b3')+d*.12,-21); f('grunt',S('b3')+d*.40,-13); f('squeak',S('b3')+d*.44,-15); f('patter',S('b3')+d*.55,-15); f('coo',S('b3')+d*.86,-19)
    f('projector',S('b4')-.1,-27); f('boom',at('b4','villain')-.08,-17); f('coo',at('b4','victim')-.1,-20); f('low',at('b4','heart')-.1,-19); a('whoosh',at('b4','school')-.9,-24)
    [a('pop',S('b5_1')+.15+i*.3,-22) for i in range(6)]; f('pageflip',at('b5_1','statement')-.35,-15); mk(at('b5_1','bullied')-.25); f('ok',at('b5_2','rules')-.1,-22)
    f('shut',at('b6_1','two')-.4,-18); f('birds',at('b6_2','zoo')-.6,-26); f('projector',at('b6_2','us')-.9,-25); f('reveal',at('b6_2','us')-.1,-20)
    # c
    f('projector',S('c1')-.1,-26); [f('tk',S('c1')+.2+i*.5,-22) for i in range(4)]; [f('thump',at('c1',k)-.1,-19) for k in('big','small','circle','box')]
    f('projector',S('c2_1')-.1,-28); f('grunt',at('c2_2','bully')-.05,-22); f('heart',at('c2_2','couple')-.05,-21); a('whoosh',at('c2_2','daring')-.1,-21); f('nope',at('c2_2','shapes')+.4,-20)
    f('curious',at('c3_1','looking')-.1,-21); f('shimmer',at('c3_2','lends')-.2,-19); f('cooh',at('c3_2','yours')+.35,-22)
    # d
    f('ok',at('d1_1','clear')-.4,-22); f('shimmer',at('d1_2','blurry')-.4,-23); [a('pop',at('d1_2','need')-.6+i*.16,-23) for i in range(4)]
    f('rains',S('d2_1')-.1,-24); a('whoosh',S('d2_2')-.4,-20); f('shimmer',at('d2_2','mirror')-.1,-19)
    sw('d3'); [a('pop',at('d3_1','rest')-.4+i*.22,-21) for i in range(4)]; a('murmur',S('d3_2')-.2,-26); f('ok',at('d3_2','two')-.1,-23); f('bonk',at('d3_2','opposite')+.1,-19)
    f('typew',S('d4_1')+.3,-25); [f('pageflip',at('d4_1','gave')+i*.12,-20) for i in range(5)]; mk(at('d4_1','same')-.1); [f('tk',S('d4_2')+.2+i*.18,-18) for i in range(5)]; f('idea',at('d4_2','four')-.1,-18)
    f('bowl',S('d5_1')+.2,-17); a('swish',at('d5_1','now')-.4,-21); a('phonebuzz',at('d5_1','app')-.2,-20); f('ok',at('d5_2','nods')-.1,-23); f('nope',at('d5_2','nobody')+.1,-22)
    f('steam',S('d6_1')+.2,-24); f('bonk',S('d6_2')+.35,-17); f('kaching' if False else 'reveal',at('d6_2','clothes')-.1,-18)
    # e
    f('low',at('e1_1','understand')-.1,-21); a('whoosh',at('e1_2','climb')-.2,-20); f('thump',at('e1_2','inside')+.35,-20)
    f('birds',S('e2')-.2,-26); f('coo',at('e2','punch')+.4,-20)
    f('birds',S('e3_1')+4,-29); [f('pat',at('e3_1','another')+.1+i*.42,-23) for i in range(4)]; f('groom',at('e3_1','groom')-.1,-19); f('cooq',at('e3_1','groom')+1.2,-22); f('bloom',at('e3_2','with')-.1,-19); f('groom',S('e3_2')+.2,-23)
    f('groom',S('e4_1')+.1,-22); f('cooh',at('e4_2','living')+.6,-20); f('birds',S('e4_2')-.5,-27)
    # f
    f('crickets',S('f1_1')-.5,-31); f('bowl',at('f1_1','died')+.1,-20); f('heartbeat',S('f1_2')+.2,-21)
    f('heartbeat',S('f2_1')+.4,-16); f('heart',at('f2_2','real')-.05,-18)
    [f('tk',at('f3_1','three')-.7+i*.8,-15) for i in range(3)]; f('shut',at('f3_1','villain')-.35,-19); f('shut',at('f3_1','orphan')-.35,-19); f('reveal',at('f3_2','window')-.1,-22)
    f('low',at('f4','mirror')-.2,-19); f('coo',end-2.9,-18); f('bloom',end-2.5,-21)
    return [dict(name=n,t=round(max(0,t),3),gain=g) for n,t,g in sorted(o,key=lambda x:x[1]) if t<end-.05]
