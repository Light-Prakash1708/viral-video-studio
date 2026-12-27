import re
def cues(W,beats,end):
    B={b['id']:b for b in beats}; c=lambda s:re.sub('[^a-z0-9]','',s.lower()); S=lambda b:B[b]['start']; X=lambda b:B[b]['end']
    def at(b,s,n=0): L=[x['start'] for x in W if c(x['word']).startswith(s) and S(b)-.4<=x['start']<X(b)+.05]; return L[min(n,len(L)-1)]
    o=[]; f=lambda n,t,g=-12:o.append(('sfx/'+n+'.wav',t,g)); a=lambda n,t,g=-14:o.append((n,t,g)); sw=lambda t,g=-19:f('swipe',t-.16,g)
    f('amb',0,-29); f('lid',0,-13); a('boing',.03,-17); a('pop',.80,-15); f('eek1',.95,-17); k=at('h1_1','one'); f('clink',k,-13); f('kaching',k+.22,-17)
    n=at('h1_2','not'); f('uhoh',n,-17); j=at('h1_2','just'); a('swish',j-.32,-16); a('pop',j+.04,-14); a('ding',j+.10,-18)
    sw(S('h2_1')); a('shimmer',at('h2_1','1902')-.1,-20); sn=at('h2_1','shiny'); f('snip',sn-.45,-14); f('snip',sn-.06,-9); a('cheer',sn+.02,-19); a('sparkle',sn+.25,-20); f('dive',at('h2_1','sewer')+.18,-13)
    f('drips',at('h2_1','sewer')+.7,-20); k=at('h2_2','cats'); f('meow',k-.02,-15); a('stamp',k+.38,-15); r1=at('h2_2','rent'); a('swish',r1-.42,-18); f('sleepy',r1-.05,-13); g1=at('h2_2','free'); a('swish',g1-.46,-18); f('slurp',g1+.32,-13); a('glass',g1+.62,-22); h=at('h2_2','hotel'); a('riser',h-1.0,-23); a('bell',h-.02,-13); f('eek3',h+.35,-18)
    sw(S('h3')); w=at('h3','toilets'); [f('eek1',S('h3')+.3+i*.5,-20) for i in range(4)]; [a('footstep',S('h3')+.2+i*.19,-22) for i in range(10)]; f('flush',w-.26,-7); a('pop',w-.16,-13); a('gasp',w+.02,-11); f('paper2',w+.10,-16)
    sw(S('h4_1')); f('crickets',S('h4_1'),-25); f('heart',at('h4_1','plague')-.35,-13); f('heart',at('h4_1','plague')+.45,-14); hr=at('h4_1','hires'); [a('footstep',hr-.5+i*.2,-14) for i in range(3)]; a('impact',hr+.12,-17)
    sw(S('h4_2')); f('press',at('h4_2','over')-.35,-15); a('stamp',at('h4_2','thousand')+.15,-13); b=at('h4_2','rats'); f('paper2',b-.22,-12); f('eek3',b+.05,-19); f('curious',at('h4_2','notice')+.05,-16)
    sw(S('h5_1')); [a('tick',S('h5_1')+.35+i*.28,-24) for i in range(4)]; i0=at('h5_1','idea'); f('idea',i0-.12,-9); a('gasp',i0+.05,-20)
    sw(S('h5_2')); f('paper2',S('h5_2')-.14,-20); a('pop',at('h5_2','tail')-.08,-15); f('clink',at('h5_2','one')-.02,-11); f('curious',at('h5_2','cent')+.15,-14)
    sw(S('h6')); [a('plop' if 0 else 'pop',S('h6')+.1+i*.21,-21) for i in range(9)]; ch=at('h6','champagne'); f('cork',ch-.03,-4); f('fizz',ch+.05,-15); a('cheer',ch+.05,-17)
    sw(S('h7_1')); w=at('h7_1','rat'); f('happy',w-.75,-14); a('gasp',w,-18); f('happy',at('h7_1','happy')-.05,-14); [a('boing',at('h7_1','happy')+.1+i*.37,-23) for i in range(3)]; t2=at('h7_2','tail'); a('swish',S('h7_2')-.12,-15); a('boing',t2,-14); f('uhoh',t2+.18,-15)
    s=S('h8_1'); f('curtain',s-.05,-12); f('harpup',s+.15,-17); a('buzz',s+.32,-24); on=at('h8_1','once'); f('kaching',on-.09,-8); lv=at('h8_2','live'); a('whoosh',lv-.55,-18); f('eek1',lv-.05,-14); mo=at('h8_2','more'); [a('pop',mo+i*.07,-16) for i in range(6)]; ba=at('h8_2','baby'); [a('pop',ba-.2+i*.05,-18) for i in range(9)]; [f('clink',mo+.4+i*.13,-20) for i in range(17)]; f('ratcrowd',ba-.1,-21); f('kaching',at('h8_2','tail')+.1,-12)
    sw(S('h9_1')); n=at('h9_1','snip'); f('snip',n-.06,-3); f('eekhi',n+.08,-14); f('clink',n+.22,-13); sw(S('h9_2')); w=at('h9_2','wife'); [a('footstep',S('h9_2')+i*.15,-20) for i in range(4)]; f('eek3',w-.1,-15); a('shimmer',w,-19)
    sw(S('h10_1')); f('crickets',S('h10_1'),-24); [a('footstep',S('h10_1')+.1+i*.45,-19) for i in range(3)]; f('sleepy',S('h10_1')+.2,-15); f('eek1',at('h10_1','rats'),-17)
    sw(S('h10_2')); a('swish',at('h10_2','inspectors')-.45,-17); f('curious',at('h10_2','inspectors')-.1,-16); m=at('h10_2','masterpiece'); a('riser',m-1.1,-20); a('gong',m+.12,-17); r2=at('h10_3','rat'); a('pop',r2-.08,-12); f('ratcrowd',r2-.05,-15); a('cheer',r2+.2,-20)
    sw(S('h11_1')); fe=at('h11_1','fewer'); f('dive',S('h11_1')+.3,-24); a('riser',S('h11_1')+.7,-19); f('uhoh',fe+.25,-14); sw(S('h11_2')); [a('pop',S('h11_2')+.1+i*.19,-20) for i in range(11)]; g=at('h11_2','got'); a('boing',g+.62,-13)
    sw(S('h12_1')); w=at('h12_1','cancelled'); f('stampbig',w-.03,-4); a('stamp',w-.03,-10); f('sadbone',w+.18,-15); g=at('h12_1','gaston'); sw(g-.10); r1=at('h12_2','retired'); a('ding',r1,-16); a('shimmer',r1+.1,-19); f('slurp',at('h12_2','tail')+.35,-14); f('eek1',at('h12_2','regrets')+.35,-15); f('clink',at('h12_2','regrets')+.05,-15)
    return [dict(name=n,t=round(max(0,t),3),gain=g) for n,t,g in o]
