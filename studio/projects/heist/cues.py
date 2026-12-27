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
    cut=lambda b,g=-20:f('tear',S(b)-.26,g); hl=lambda t,g=-23,n='marker_s':f(n,t,g); x=lambda t,g=-15:(f('pencil',t-.02,g-3),a('impact',t+.06,g-8))
    # a: hook
    f('hum',0,-33); a('phonebuzz',.12,-19); x(at('a1_1','strange')); a('swish',S('a1_2')-.12,-18); f('ok',at('a1_2','shared')+.12,-16); n=at('a1_3','ninety'); a('swish',S('a1_3')-.05,-18); [a('footstep',S('a1_3')+.3+i*.21,-25) for i in range(18)]; f('reveal',n-.1,-15); w=at('a1_3','walked'); a('gasp',w,-16); f('uhoh',w+.35,-18)
    cut('a2_1'); [x(at('a2_1',k)+.14,-13) for k in('masks','guns','getaway')]; cut('a2_2'); q=at('a2_2','one'); a('counter',q,-23); f('kaching',at('a2_2','quiet')-.1,-19); f('sleepy',S('a2_2')+.4,-23)
    cut('a3'); [a('stamp',at('a3_1',k)-.02,-19) for k in('indias','small')]; a('stamp',S('a3_2')+.02,-18); a('shimmer',S('a3_2')+.4,-25)
    cut('a4'); f('sleepy',at('a4_2','alarm')-.1,-17); a('whoosh',at('a4_2','customer')-.55,-19); f('mail',at('a4_2','email')-.22,-13)
    f('swell',S('a5')-1.05,-15); f('boom',at('a5_1','heist')-.12,-9); hl(at('a5_1','how')+.3); cut('a5_2'); f('lock',at('a5_2','otp')-.05,-14); nv=at('a5_2','never'); [a('footstep',nv-.5+i*.22,-20) for i in range(8)]; f('curious',at('a5_2','lock')+.1,-18)
    # b
    f('rewind',S('b1_1')-.05,-15); a('stamp',at('b1_1','november')+.02,-15); cut('b1_2'); a('murmur',S('b1_2'),-31); a('pop',at('b1_2','reserve')-.1,-20); a('pop',at('b1_2','banks')-.1,-20)
    cut('b2_1'); f('paper2',S('b2_1')+.05,-17); [a('tick',at('b2_1','list')-.1+i*.11,-24) for i in range(7)]; cut('b2_2'); f('auto',S('b2_2')-.1,-24); a('pop',at('b2_2','burglars')-.1,-18); f('nope',at('b2_2','watch')-.02,-20)
    cut('b3'); p=at('b3_2','twentyfive'); [a('tick',p+i*.10,-21) for i in range(11)]; s1=at('b3_2','same'); [f('pencil',s1+i*.35,-17) for i in range(3)]; f('stampbig',at('b3_2','turn')-.02,-10); f('low',at('b3_2','turn')+.3,-17)
    # c
    f('swell',S('c1_1')-1.05,-21); f('vault',S('c1_1'),-19); cut('c1_2'); f('ok',at('c1_2','mahapay')-.1,-19); th=at('c1_2','thousands'); [a('pop',th+i*.11,-24) for i in range(7)]; f('kaching',th+.6,-18)
    cut('c2_1'); a('impact',at('c2_1','power')-.05,-19); a('swish',at('c2_1','old')-.35,-19); cut('c2_2',-22); f('keys',at('c2_2','keys')-.1,-14); f('lock',at('c2_2','maker')+.05,-13); f('lock',at('c2_2','checker')+.12,-13)
    cut('c3'); f('typing',at('c3_1','who')-.05,-20); f('typing',at('c3_1','how')-.05,-21); f('nope',at('c3_2','cant')-.02,-14); f('lock',at('c3_2','cant')+.06,-18)
    cut('c4'); a('stamp',at('c4_1','yes')-.02,-14); f('mail',at('c4_1','otp')-.55,-18); f('ok',at('c4_1','otp')+.15,-17); f('kaching',at('c4_2','money')-.05,-16); st=at('c4_2','steal'); a('swish',st-.3,-19); f('keys',st,-18); k=at('c4_2','stuck'); f('bonk',k+.12,-13); f('bonk',k+.82,-17)
    cut('c5'); a('sparkle',S('c5_1')+.3,-21); x(at('c5_2','pick')+.12); a('whoosh',at('c5_2','police')-.2,-20); ch=at('c5_2','changed'); a('swish',ch+.05,-15); a('pop',ch+.25,-17); a('swish',ch+.6,-15); a('pop',ch+.8,-17)
    # d
    cut('d1'); a('stamp',S('d1_1')+.15,-16); f('pencil',at('d1_1','monday'),-18); f('heart',S('d1_2')+.3,-14); f('heart',S('d1_2')+1.5,-14); f('low',at('d1_2','already'),-15)
    cut('d2'); [a('pop',at('d2_1','nobody')-.4+i*.15,-19) for i in range(3)]; f('pencil',at('d2_2','mahapay'),-15); f('curious',at('d2_2','mahapay')+.2,-20)
    cut('d3'); f('paper2',S('d3'),-19); t=at('d3_1','tampered'); f('pencil',t,-13); f('pencil',t+.5,-13); a('glitch',t+.1,-24); hl(at('d3_2','maker')-.1); hl(at('d3_2','checker')-.1)
    cut('d4'); f('dhol',S('d4')+.05,-17); a('swish',S('d4_2')-.3,-19); f('pencil',at('d4_2','write')+.05,-13); f('pencil',at('d4_2','write')+.55,-14); hl(at('d4_2','write')+1.); f('happy',at('d4_3','smiles')-.05,-17); f('vault',at('d4_3','opens')-.2,-19); a('cheer',at('d4_3','opens')+.1,-25); f('dhol',at('d4_3','opens')+.15,-17)
    cut('d5_1'); fv=at('d5_1','five'); e=S('d5_2'); g=max(.2,(e-fv-1.3)/5); [f('key1',fv+.72+i*g,-9) for i in range(5)]; f('pencil',e-.7,-14); f('low',e-.45,-18); cut('d5_2',-22); f('typing',S('d5_2')+.2,-19); f('typing',S('d5_2')+1.7,-19)
    cut('d6'); f('crickets',S('d6')+.1,-22); f('sadbone',at('d6_1','never')+.1,-18); a('whoosh',S('d6_2')-.25,-21); hl(at('d6_2','compromised')-.1,-21,'marker_m')
    cut('d7'); [f('ok',at('d7_1',k),-17) for k in('maker','checker','code')]; tr=at('d7_2','truth'); f('nope',tr+.02,-15); f('boom',tr+.05,-13)
    # e
    cut('e1'); a('stamp',at('e1_1','monday')-.02,-17); a('stamp',at('e1_1','tuesday')-.02,-17); n=at('e1_2','one'); a('counter',n,-22); [a('pop',S('e1')+.8+i*.23,-26) for i in range(16)]; f('ok',at('e1_2','fiftyseven'),-19)
    cut('e2'); [a('tick',S('e2')+.35+i*.32,-21) for i in range(5)]; f('stampbig',at('e2_2','matched')-.02,-9); cut('e3'); f('kaching',at('e3_1','out')-.05,-21); f('ok',at('e3_1','perfect'),-16); f('pencil_s' if 0 else 'pencil',at('e3_2','did')-.08,-14); f('pencil',at('e3_2','did')+.6,-15)
    cut('e4'); a('stamp',at('e4_1','december')-.05,-16); se=at('e4_1','sees'); hl(se+.2,-19); a('gasp',se+.3,-18); f('nope',at('e4_2','never')-.02,-19); em=at('e4_3','email'); f('typing',S('e4_3')-.3,-19); f('mail',em,-11)
    cut('e5'); p=at('e5_1','pull'); f('unravel',p-.4,-20); w=at('e5_2','whole'); f('unravel',w-.2,-14); a('gasp',w+.4,-17); f('uhoh',at('e5_2','apart')+.3,-17)
    cut('e6'); [a('rise' if 0 else 'swish',at('e6_1',k)-.2,-18) for k in('eightyeight','three')]; f('press',at('e6_1','eightyeight')-.1,-25); t=at('e6_2','ninetytwo'); f('swell',t-1.1,-17); f('boom',t-.05,-11); f('kaching',t+.02,-18)
    # f
    cut('f1'); [a('footstep',S('f1')+i*.205,-21) for i in range(int((X('f1')-S('f1'))/.205))]; hl(at('f1_2','never')+.1); cut('f2'); [a('pop',at('f2_1','fiftyseven')-.1+i*.05,-22) for i in range(7)]; [a('pop',at('f2_1','hundred')-.1+i*.04,-22) for i in range(10)]; e=at('f2_2','eighteen'); a('whoosh',e-.6,-18); f('low',e+.1,-19)
    cut('f3'); f('hooves',S('f3')+.1,-17); f('hooves',S('f3')+2.5,-19); a('stamp',at('f3_2','rented')-.08,-17); f('clink',at('f3_2','commission'),-16)
    cut('f4'); f('auto',at('f4_1','autorickshaw')-1.2,-19); f('horn2',at('f4_1','autorickshaw')+.05,-21); f('kaching',at('f4_2','two')-.02,-13); a('swish',at('f4_2','taken')-.02,-14); f('uhoh',at('f4_2','taken')+.25,-19)
    cut('f5'); [a('stamp',S('f5')+.4+i*.24,-25) for i in range(16)]; f('press',S('f5')+.4,-26); v=at('f5_2','fiftyone'); f('kaching',v-.02,-13); f('paper2',at('f5_2','cheques')-.2,-17); f('paper2',at('f5_2','cheques')+.5,-18)
    cut('f6'); f('typing',at('f6_1','computer')-.6,-18); a('whoosh',S('f6_2')-.3,-20); a('murmur',S('f6_2'),-28); f('ok',at('f6_2','queue')+.35,-21)
    # g
    cut('g1'); a('stamp',S('g1')+.2,-18); f('low',at('g1_2','dont'),-15); cut('g2'); [a('blip',at('g2_1',k)-.05,-18) for k in('china','hong','bihar')]; a('whoosh',S('g2_2')-.2,-21); [a('pop',S('g2_2')+.3+i*.5,-21) for i in range(4)]; f('curious',at('g2_2','sits')+.1,-19)
    cut('g3'); f('ice',at('g3_1','frozen')-.12,-12); f('keys',at('g3_1','arrested')-.05,-18); a('whoosh',S('g3_2')-.2,-21); f('heart',at('g3_2','blank')-.3,-14); f('heart',at('g3_2','blank')+.8,-15)
    # h
    a('thunder',S('h1')-.1,-19); a('rain',S('h1'),-29); a('impact',at('h1_1','oneoff')-.2,-19); hl(at('h1_2','ai')-.1,-20); hl(at('h1_2','payment')-.3,-21,'marker_m'); a('glitch',at('h1_2','ai'),-22)
    cut('h2'); n=at('h2_1','crafty'); f('wings',n-.7,-14); f('falcon',n+.05,-18); f('stampbig',at('h2_2','public')-.3,-12); f('wings',at('h2_2','method'),-20)
    cut('h3'); x(at('h3_1','human')+.1,-12); a('swish',S('h3_2')-.08,-14); f('ok',at('h3_2','software'),-14)
    cut('h4'); f('kaching',at('h4_1','ninetyfour'),-17); a('whoosh',S('h4_2')-.35,-20); f('kaching',at('h4_2','nearly')-.1,-17); a('whoosh',S('h4_3')-.35,-20); f('pencil',S('h4_3')+.6,-15); hl(S('h4_3')+.3); f('stampbig',at('h4_3','stop')-.02,-11)
    cut('h5'); f('clink',at('h5_1','dont')+.2,-19); f('happy',at('h5_2','become')+.1,-20); f('lock',at('h5_2','trusts')-.1,-14); f('vault',at('h5_2','trusts'),-13)
    # i
    cut('i1'); f('ok',at('i1_1','no'),-18); [f('kaching',at('i1_1',k)-.05,-17) for k in('roads','cricket')]; f('bonk',at('i1_2','hole')-.06,-11)
    cut('i2'); a('swish',S('i2_2')-.2,-20); hl(S('i2_2')+.3,-21,'marker_m'); hl(at('i2_2','nothing')-.2,-21); f('reveal',at('i2_2','zero')-.05,-14)
    cut('i3'); [a('tick',S('i3')+.3+i*.5,-19) for i in range(5)]; v=at('i3_1','five'); [a('stamp',v-.18+i*.16,-19) for i in range(5)]; a('whoosh',S('i3_2')-.3,-21); f('mail',at('i3_2','alerts')-.1,-16); f('ring',at('i3_2','call')-.05,-20); n=at('i3_2','one'); [f('key1',n-.03+i*.33,-13) for i in range(4)]
    cut('i4'); x(at('i4_1','ai')+.17,-13); x(at('i4_1','firewall')+.22,-13); a('whoosh',S('i4_2')-.3,-22); f('crickets',S('i4_2'),-29); f('heart',at('i4_2','line')+.2,-17); f('key1',at('i4_2','wait')-.05,-15)
    hl(at('i5','we')+.4,-21,'marker_m'); f('reveal',X('i5')-3.7,-15); a('shimmer',X('i5')-3.5,-23)
    return [dict(name=n,t=round(max(0,t),3),gain=g) for n,t,g in o if t<end-.05]
