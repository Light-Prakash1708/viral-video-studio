import re
def cues(W,beats,end):
    B={b['id']:b for b in beats}; c=lambda s:re.sub('[^a-z0-9]','',s.lower()); S=lambda b:B[b]['start']; X=lambda b:B[b]['end']
    def at(b,s,n=0): L=[x['start'] for x in W if c(x['word']).startswith(s) and S(b)-.15<=x['start']<X(b)+.05]; return L[min(n,len(L)-1)]
    o=[]; a=lambda n,t,g=-14:o.append((n,t,g))
    fx=lambda n,t,g=-13:o.append(('sfx/'+n+'.wav',t,g)); y=at('r1_1','your'); T7=S('r1_2')+.12; t6=max(at('r1_2','this')-.42,T7+.10); S2=at('r1_2','and'); t5=max(at('r1_2','last')-.40,S2+.22)
    a('whoosh',0,-12); a('cheer',0,-16); fx('bpop',.02,-14); fx('foil',.05,-15); fx('horn',y-.02,-12); fx('bpop',y,-13); a('cheer',y,-13); a('shimmer',y+.1,-18)
    fx('bpop',T7,-6); a('gasp',T7+.05,-17); a('swish',t6,-15); fx('foil',t6+.32,-11); fx('pfft',S2-.02,-8); a('swish',t5,-15); fx('foil',t5+.30,-11); fx('sadhorn',t5+.45,-11)
    p=at('r2_1','planner'); [a('tick',p-.08+i*.05,-17) for i in range(7)]; gi=at('r2_1','giant'); a('whoosh',gi-.2,-14); a('splash',gi+.32,-13); f=at('r2_2','five'); a('impact',f-.05,-15); al=at('r2_2','alarm'); mu=at('r2_2','murder'); t=al
    while t<mu-.1: a('buzz',t,-19); t+=.36
    a('glass',mu+.03,-9); a('impact',mu+.03,-10)
    a('whoosh',S('r3_1')-.05,-17); [a('tick',S('r3_1')+.05+i*.11,-17) for i in range(4)]; g=at('r3_1','gym'); a('impact',g,-11); m=at('r3_1','money'); [a('coins',m-.1+i*.34,-15) for i in range(3)]; yo=at('r3_2','you'); [a('footstep',yo+.3+i*.23,-14) for i in range(5)]
    a('heartbeat',at('r4_1','hurts')-.05,-10); d=at('r4_2','drop')-.30; [(a('swish',d+i*.42,-18),a('impact',d+.34+i*.42,-12-i),a('buzz',d+.40+i*.42,-24)) for i in range(4)]
    a('swish',S('r5_1')+.02,-13); a('pop',at('r5_1','it')-.1,-14); [a('swish',S('r5_2')+i*.09,-14) for i in range(5)]; a('pop',at('r5_2','im')-.1,-16)
    n=at('r6_1','no'); a('boom',n-.02,-11); r=at('r6_1','realistic'); a('swish',r+.36,-13); a('heartbeat',at('r6_2','tired'),-14); pr=at('r6_2','promises'); a('wood',pr+.32,-8); a('glass',pr+.34,-16)
    q=at('r7','no'); a('paper',q+.1,-7); a('paper',q+.28,-8); a('whoosh',q+.5,-14); th=at('r7','three'); a('boom',th-.05,-14); a('ding',th+.05,-17)
    a('impact',at('r8_1','one'),-13); a('swish',at('r8_2','small')-.25,-15); a('boing',at('r8_2','embarrassing')-.25,-15); a('pop',at('r8_2','embarrassing')-.05,-16)
    a('impact',at('r9_1','two'),-13); a('whoosh',S('r9_2')-.08,-16); a('ding',at('r9_2','smoothie')-.1,-18); a('swish',at('r9_2','smoothie')+.5,-14); fo=at('r9_2','forty'); [a('blip',fo-.1+i*.085,-17) for i in range(12)]
    a('impact',at('r10_1','three'),-13); mi=at('r10_1','miss'); [a('pop',mi-.6+i*.12,-16) for i in range(3)]; a('buzz',mi,-18); a('boom',at('r10_2','never')-.03,-15); a('ding',at('r10_2','two')+.08,-12); a('shimmer',at('r10_2','two')+.12,-17)
    nd=at('r11_1','need',1); a('riser',nd-.35,-17); pf=at('r11_1','proof'); a('shimmer',pf-.25,-12); a('boom',pf-.02,-13); a('ding',at('r11_2','do')+.2,-13)
    st=at('r12_2','starting'); mo=at('r12_2','monday'); t=st-.05
    while t<mo+.3: a('tick',t,-17); t+=.075
    a('buzz',mo+.42,-13); a('swish',mo+.44,-14); a('shimmer',mo+1.1,-15); a('ding',mo+1.15,-17)
    return [dict(name=n,t=round(max(0,t),3),gain=g) for n,t,g in o]
