import re
def cues(W,beats,end):
    B={b['id']:b for b in beats}; c=lambda s:re.sub('[^a-z0-9]','',s.lower()); S=lambda b:B[b]['start']; X=lambda b:B[b]['end']
    def at(b,s,n=0): L=[x['start'] for x in W if c(x['word']).startswith(s) and S(b)-.15<=x['start']<X(b)+.05]; return L[min(n,len(L)-1)]
    o=[]; f=lambda n,t,g=-12:o.append(('sfx/'+n+'.wav',t,g)); a=lambda n,t,g=-14:o.append((n,t,g))
    f('amb',0,-27); f('train_far',0,-13); f('whistle',.02,-13); [a('footstep',k,-20) for k in(.18,.59,1.0,1.41)]; f('happy',at('m1','lying')-.02,-17); a('pop',at('m1','lying'),-16)
    a('whoosh',S('m2_1')-.12,-13); f('train_run',S('m2_1'),-8); a('ding',at('m2_1','sixty'),-19); f('whistle2',S('m2_2')+.05,-11); [f('squeak',S('m2_2')+.12+k*.60,-10) for k in range(int((X('m2_2')-S('m2_2'))/.60))]; f('slurp',S('m2_2')+.3,-13)
    a('swish',S('m3_1')-.08,-17); n=at('m3_1','only'); f('pour',n-.06,-9); f('squeak',n+.72,-18); f('uhoh',n+.55,-15); a('whoosh',S('m3_2')-.1,-18); a('pop',S('m3_2')+.12,-15)
    a('whoosh',S('m4_1')-.12,-14); f('train_run',S('m4_1'),-14); a('pop',at('m4_1','slower')-.28,-16); f('train_run',S('m4_2'),-15); a('tick',at('m4_2','same'),-14); a('tick',at('m4_2','same')+.2,-14); a('cheer',at('m4_2','swears'),-17); f('sleepy',at('m4_2','taxi')+.1,-19)
    f('train_pass',S('m5_1')-.1,-13); f('train_far',S('m5_1')+.4,-13); w=at('m5_2','ten'); [f('diya',w-.3+i*.13,-25) for i in range(10)]; f('crickets',S('m5_2'),-24); f('heart',X('m5_2')-1.1,-17)
    a('whoosh',S('m6_1')-.1,-15); r0=at('m6_1','raj'); [f('tap',S('m6_1')+.1+k*.20,-13) for k in range(int((r0+.6-S('m6_1'))/.2))]; a('boing',r0+.14,-13); a('swish',at('m6_1','read')-.32,-15); f('curious',at('m6_1','read')-.05,-17); a('swish',at('m6_1','read')+.45,-13)
    a('paper',at('m6_2','fines')-.08,-9); a('coins',at('m6_2','paid')-.02,-13); f('squeak',at('m6_2','paid')+.42,-16); l=at('m6_2','later'); f('skid',l-.14,-15); [f('tap',l-.05+k*.14,-14) for k in range(5)]
    [f('squeak',S('m7_1')+.05+k*.15,-18) for k in range(3)]; f('curious',at('m7_1','joke')+.05,-14); y=at('m7_2','yellow'); a('riser',S('m7_2')-.5,-22); f('bucket',y,-6); a('splash',y+.02,-9); a('shimmer',y+.2,-17)
    f('theory',S('m8_1')-.14,-6); a('blip',at('m8_1','nothing')-.1,-14); s0=at('m8_2','paint'); [a('pop',s0-.08+i*.13,-13) for i in range(5)]; a('ding',s0+.5,-17); f('train_run',at('m8_2','eating')-.5,-15); [f('chomp',at('m8_2','eating')+.05+k*.24,-13) for k in range(3)]
    f('train_run',S('m9_1')-.1,-13); [f('chomp',at('m9_1',k)+.10,-5) for k in('one','two','three')]; f('gulp',at('m9_1','three')+.42,-9)
    oh=at('m9_2','oh'); o2=at('m9_2','oh',1); no=at('m9_2','no'); f('squeak',at('m9_2','brain'),-19); f('heart',oh-.1,-12); f('heart',o2-.35,-10); a('riser',no-1.1,-17); f('train_pass',no-.46,-5); a('whoosh',no-.02,-9); f('horn_short',no+.02,-13)
    f('horn_long',at('m10_1','long')-.05,-11); h=at('m10_1','short'); f('horn_short',h,-6); f('horn_short',h+.34,-5); a('boing',h+.02,-17); a('boing',h+.36,-16); a('swish',S('m10_2')-.05,-16); a('gasp',at('m10_2','exact')-.02,-13); a('pop',at('m10_2','exact'),-15)
    a('shimmer',S('m11')+.1,-20); t=at('m11','ten'); [a('tick',t-.70+k*.075,-17) for k in range(10)]; a('ding',t+.1,-12); a('shimmer',t+.2,-16)
    f('wallthud',S('m12_1')+.30,-6); a('swish',at('m12_1','wall')+.2,-14); f('curious',at('m12_1','wall')+.5,-13); f('sleepy',at('m12_1','robots')+.15,-13); a('swish',S('m12_2')-.08,-16); f('bucket',S('m12_2')+.05,-19); b=at('m12_2','better'); a('buzz',b-.05,-17); a('swish',b-.05,-14); a('ding',b+.28,-14)
    a('whoosh',S('m13_1')-.1,-17); [a('footstep',S('m13_1')+.1+k*.41,-16) for k in range(4)]; f('train_run',S('m13_1'),-15); f('happy',S('m13_1')+.7,-18)
    l=at('m13_2','late'); f('train_pass',S('m13_2')-.1,-13); [f('tap',S('m13_2')+k*.18,-14) for k in range(int((l-S('m13_2'))/.18))]; al=at('m13_2','alive'); f('slurp',al-.05,-10); a('ding',at('m13_2','late',1)-.05,-17); a('shimmer',end-.9,-17)
    return [dict(name=n,t=round(max(0,t),3),gain=g) for n,t,g in o]
