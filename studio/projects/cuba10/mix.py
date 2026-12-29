import sys; sys.path.insert(0,'tools'); from fmix import *; import glob as _g
END=init('cuba10'); SF=X_['SF']; has=lambda n:n in SF or n in MADE
for k in ('thunder','impact','boom','riser','heartbeat','glass','hit'):
    for i,f in enumerate(sorted(_g.glob(f'audio/sfxlib/{k}/*.wav'))): SF[f'{k}_{i}']=f
Q=lambda i,d=.22: s(i)-d
A1b=w('a1','four')-.06; A1c=w('a1','bomb')-.10; A2=Q('a2',.16); A2b=w('a2','drone')-.12; A3=Q('a3',.20); A3b=w('a3','million')-.02; B1=Q('b1',.26); B1b=w('b1','in',1)-.22; B2=Q('b2',.20); B2b=w('b2','but')-.20; B3=Q('b3',.20); BM=e('b3')+.34; C1=Q('c1'); C1b=w('c1','havana')-.22; C2=Q('c2',.20); C3=Q('c3'); D1=Q('d1',.20); HT=[0,.28,.5,.86,1.15,1.5]
# ---- score. the last bars run into the first ones
v0=12.0
mus('Volatile Reaction',v0,0,A2+.12,1.25,.005,.12); mus('Crypto',6,A2-.04,A3+.05,1.05,.05,.12); mus('Impact Prelude',24,A3-.05,B1+.12,1.25,.05,.15); mus('horror/sb_signaltonoise',4,B1+.55,B2b+.1,1.0,.5,.2); mus('Volatile Reaction',8,B2b-.05,B3+.1,1.2,.08,.12)
mus('Impact Prelude',30,BM+.25,C2+.08,1.05,.3,.2); mus('Rising Tide',34,C2-.03,C3+.08,1.2,.08,.15); mus('horror/sb_signaltonoise',12,C3-.02,D1+.08,1.0,.08,.15); mus('Volatile Reaction',v0-(END-D1),D1-.05,END,1.25,.12,.005)
# ---- places
amb('rains',B1,B2,-24); amb('el_tick',B1b,B2+.05,-15); amb('rains',B2,B2b,-24); amb('wind',B2b-.1,B3,-21); amb('glide',B2b,B3,-15); amb('el_tick',B3,BM-.02,-8); amb('fire',BM+.3,C1,-14); amb('el_fire',BM+.35,C1,-13); amb('rains',C3,D1,-24); amb('wind',C2,C3,-24)
# ---- four giants and one toy
fx('el_jet',-0.0,-2,-.2); fx('el_jet',.55,-6,.4); fx('subdrop',.0,-6); fx('impact_0',.0,-9); fx('el_buzz',.0,-11); fx('el_rush',A1b-.62,-9,-.4); fx('el_bay',w('a1','stealth')-.15,-6); fx('braam',w('a1','four')-.05,-7); fx('slab',w('a1','stealth')-.05,-11); fx('el_rush',A1c-.72,-6); k=w('a1','this')-.06; [fx('blip2',A1c+.06+i*.11,-9) for i in range(4)]; fx('slab',k,-3); fx('braam',k,-5); fx('subdrop',k,-5); fx('el_buzz',A1c,-12,.2)
# ---- the photo and the shop
fx('shot',A2,-5); fx('whooshs',A2+.42,-11); fx('slab',A2+.1,-10); fx('el_rush',A2b-.68,-9); fx('blip',A2b+.05,-12); fx('el_buzz',A2b-.1,-13,.3); b=w('a2','hundred')-.06; fx('ticks',b,-12); fx('slab',b+.6,-9); tp=w('a2','dollars')+.06; fx('click' if has('click') else 'blip',tp,-4); fx('kaching',tp+.02,-6)
# ---- the jet and its price
fx('el_jet',A3-1.0,-2,-.5); fx('el_jet',A3-.3,-7,.5); fx('slab',A3+.08,-11); b=w('a3','about')-.10; fx('ticks',b-.1,-11); fx('rise',A3b-2.95,-10); fx('braam',A3b,-3); fx('subdrop',A3b,-3); fx('el_burnp',A3b,-8); fx('el_swarm',A3b-.1,-9); fx('slab',A3b+.24,-8)
# ---- back to that night
fx('el_rewind',B1-.10,3); fx('el_rewind',B1+.06,-6,.5); fx('el_rush',B1-.7,-9); fx('slab',w('b1','one')+.02,-7); fx('subdrop',w('b1','one')+.02,-8); fx('thunder_0',w('b1','one')+.1,-14); fx('el_rush',B1b-.7,-11); fx('breath' if has('breath') else 'whooshs',B1b+.7,-17); fx('slab',w('b1','teacher')-.08,-13); fx('slab',w('b1','fast')-.08,-13)
fx('el_rush',B2-.7,-10,-.3); m=w('b2','text')-.10; fx('phonebuzz',m,-4); fx('msg',m+.06,-9); [fx('heart',m+.4+i*.72,-11) for i in range(3)]; fx('slab',w('b2','secretary')-.1,-12); fx('el_rush',B2b-.72,-8); n=w('b2','thirty')-.08; fx('ticks',n,-12); fx('thunder_1',n,-10); fx('braam',n+.42,-7); fx('slab',w('b2','already')-.1,-7); fx('thunder_0',w('b2','already'),-12)
# ---- four minutes
fx('el_rush',B3-.72,-9); fx('el_spin',B3-4.7,-3); fx('el_tremble',B3+.45,-3,.3); fx('slab',w('b3','later')+.22,-11); [fx('heart',B3+.2+i*.5,-9+i) for i in range(4)]; fx('incoming',BM-2.55,-9); fx('el_whis',BM-2.72,-2,-.3); fx('el_whis',BM-2.42,-7,.4)
for i,h in enumerate(HT): fx(('blastbig','blast2','blast3','blast1','blast2','blast3')[i],BM+h,(0,-4,-3,-4,-6,-6)[i],(0,-.4,.3,.5,-.2,.2)[i])
fx('impact_0',BM,-6); fx('boom_0',BM,-5); fx('subdrop',BM,-2); fx('el_b1',BM,2); fx('el_b2',BM+HT[1],-2,-.5); fx('el_b2',BM+HT[3],-4,.5); fx('el_b1',BM+HT[5],-7,-.2); fx('el_glass',BM+.02,-3,.3); fx('glass_2',BM+.5,-12,.6); fx('tinnitus',BM+.35,-18); fx('thunder_2',BM+.2,-9)
# ---- two answers
fx('el_rush',C1-.72,-9,-.3); [fx('slab',w('c1',q)-.08,-9) for q in('hidden','attack')]; fx('el_rush',C1b-.7,-8,.3); fx('el_slam',C1b+.18,-2); fx('subdrop',C1b+.18,-7); fx('slab',w('c1','never')-.08,-7); fx('slab',w('c1','attack',1)-.08,-11); fx('el_snap',C2-.27,-5); fx('paper2',C2-.28,-9)
# ---- the swarm
fx('el_swarm',C2-.05,-1); fx('el_swarm',C2+2.3,-3); fx('el_swarm',C2+4.5,-7); fx('subdrop',C2+.02,-6); fx('el_buzz',C2,-10,.4); n=w('c2','three')-.2; fx('ticks',n,-12); fx('braam',n+.6,-6); fx('slab',w('c2','military')-.1,-7); fx('rise',n-2.7,-13)
# ---- the door
fx('el_rush',C3-.72,-9); [fx('slab',w('c3',q)-.08,-9) for q in('what','really')]; i0=w('c3','inside')-.1; fx('slab',i0,-6); fx('el_bay',i0-.1,-3); fx('shimmer',i0,-14); nb=w('c3','nobody')-.06; fx('el_slam',nb+.29,3); fx('subdrop',nb+.29,-3); fx('impact_0',nb+.29,-9); fx('stampbig',w('c3','confirmed')-.04,0); fx('subdrop',w('c3','confirmed')-.03,-8); fx('rise',D1-2.95,-12)
# ---- and round again
fx('shimmer',D1-.05,-12); fx('el_rush',D1-.72,-8); fx('el_buzz',D1-.1,-10,-.2); k=w('d1','one')-.1; fx('slab',k,-9); x=w('d1','question')+.18; fx('slab',x,-6); fx('slab',x+.1,-4); fx('risel',END-4.6,-11); fx('el_jet',END-1.75,-6,.2)
t_=np.arange(X_['N'])/S; hush=1-.90*np.clip((t_-(BM-.42))/.16,0,1)*np.clip((BM-.012-t_)/.010,0,1)
duck=np.ones(X_['N'])
for i,k in(('a1',.46),('a2',.66),('a3',.54),('b1',.66),('b2',.62),('b3',.70),('c1',.60),('c2',.42),('c3',.62),('d1',.56)): duck*=1-(1-k)*np.clip((t_-(s(i)-.12))/.12,0,1)*np.clip((e(i)+.2-t_)/.2,0,1)
X_['F']*=duck[:,None]; X_['B']*=(hush*(.55+.45*duck))[:,None]; X_['F']*=(.22+.78*hush)[:,None]
def voice(q,x): x=hp(x,70); return x+lp(x,180)*.32+hp(x,4800)*.16
finish(voice,.60,.62)
