import re
def cues(W,beats,end):
    B={b['id']:b for b in beats}; c=lambda s:re.sub('[^a-z0-9]','',s.lower())
    def at(s,n=0): L=[x['start'] for x in W if c(x['word']).startswith(s)]; return L[min(n,len(L)-1)]
    o=[]; f=lambda n,t,g=-12:o.append(('sfx/'+n+'.wav',t,g)); a=lambda n,t,g=-14:o.append((n,t,g)); S=lambda b:B[b]['start']; E=lambda b:B[b]['end']
    f('v8_in',0,-7); f('skid',.35,-15); f('shutter',at('camera')+.02,-6); f('angry',at('camera')-.32,-13); f('curious',at('doesnt'),-13); f('happy',at('pays')-.02,-9); a('coins',at('pays')+.05,-9); a('pop',at('pays'),-14)
    a('whoosh',S('s2')-.15,-16); [f('pass',S('s2')+k,-9) for k in (.5,1.05,1.75,2.45,3.1)]; a('bell',S('s2')+.25,-20)
    f('v8_by',at('usual')-.1,-14); a('swish',at('bigger')-.14,-13); f('thud',at('bigger')+.18,-7); f('rip',at('fine',1)+.07,-9); f('v8_by',at('fine',1)-.35,-9)
    a('whoosh',S('s4_1')-.12,-18); a('pop',at('kevin'),-15); a('pop',at('video'),-16); f('coin8',S('s4_1')+.12,-19); f('game_over',at('punish')+.1,-10); f('game_good',at('reward')-.02,-9); a('coins',at('reward')+.3,-13)
    [f('shutter',t,-7) for t in (S('s5')+.75,S('s5')+1.35,at('everyone')+.02,at('everyone')+.45)]; f('curious',S('s5')+.15,-14); [f('pass',S('s5')+k,-14) for k in (.5,1.5)]
    f('v8_in',S('s6_1')-.15,-11); f('skid',S('s6_1')+.35,-16); f('shutter',S('s6_1')+.72,-8); f('angry',S('s6_1')+.15,-13); a('swish',at('get',0)-.05,-14); a('stamp',at('fine',2)+.24,-13)
    f('curious',S('s6_2')+.1,-15); a('swish',at('get',1)-.05,-15); f('happy',at('lottery'),-9); a('shimmer',at('lottery')+.1,-16)
    a('pop',S('s7_1')+.05,-13); f('theory',at('paper')-.12,-5); f('scan',at('paper')+.05,-14); [a('coins',at('speeders')+k,-17) for k in (.2,1.2)]; a('pop',at('pay',1)-.4,-14); a('ding',at('winners'),-15)
    a('swish',S('s8')+.05,-15); f('chain',S('s8')+.1,-15); f('clank',S('s8')+1.28,-8); a('boing',S('s8')+1.42,-15); f('curious',S('s8')+1.75,-14); f('happy',at('real')+.1,-12); a('pop',at('volkswagen'),-16); a('pop',at('swedish'),-16); a('cheer',at('real')-.05,-15)
    [f('pass',S('s9')+k*.42,-15) for k in range(8)]; [f('shutter',S('s9')+k/5.5,-16) for k in range(1,19)]; [a('tick',S('s9')+k*(E('s9')-S('s9'))/3,-11) for k in range(3)]
    [f('led',at('twentyfive',1)-.42+k*.12,-18) for k in range(7)]; a('ding',at('twentyfive',1)+.3,-14); a('pop',S('s10_2')+.05,-11); a('shimmer',S('s10_2')+.15,-17)
    a('cheer',S('s11_1')+.15,-12); a('coins',at('three',1),-12); f('happy',S('s11_1')+.3,-14); a('swish',S('s11_2')-.05,-15); a('pop',at('normal')-.05,-13)
    f('crickets',S('s12')+.05,-15); f('curious',at('street')+.2,-18); f('theory',S('s13_1')-.16,-8); a('buzz',at('never')-.02,-17); f('thud',at('never'),-12); a('pop',at('volkswagen',1)-.1,-12); a('coins',at('did')+.35,-13); a('stamp',at('advert')+.08,-6)
    f('curious',S('s14')+.1,-16); f('sleepy',at('wear')-.1,-9); f('v8_idle',S('s15_1')+.5,-17); a('bell',at('stop')-.2,-18); f('happy',at('pay',2),-12); [a('pop',at('pay',2)+k*.09,-17) for k in range(5)]; a('shimmer',at('pay',2)+.2,-16)
    a('pop',S('s16')+.1,-15); f('angry',at('fine',4)+.3,-15); a('pop',at('fine',4)-.12,-17); f('happy',at('prize',1)-.02,-10); a('ding',at('prize',1),-15); f('shutter',end-.17,-8)
    return [dict(name=n,t=round(max(0,t),3),gain=g) for n,t,g in o]
