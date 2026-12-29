import sys; sys.path.insert(0,'tools'); from fmix import *
END=init('cuba9'); SF=X_['SF']; import glob as _g
for k in ('thunder','impact','boom','riser','heartbeat','glass','hit'):
    for i,f in enumerate(sorted(_g.glob(f'audio/sfxlib/{k}/*.wav'))): SF[f'{k}_{i}']=f
A3=s('a3')-.28; B1=s('b1')-.28; B1b=w('b1','released')-.3; B2=s('b2')-.35; BOOM=e('b2')+.42; C1=s('c1')-.3; C2=s('c2')-.3; C2b=w('c2','havana')-.3; C3=s('c3')-.28; D1=s('d1')-.28; D1b=w('d1','one',1)-.3; D3=s('d3')-.3; E1=s('e1')-.3; E2=s('e2')-.28; HT=[0,.28,.5,.86,1.15,1.5]
# ---- score: a held breath, a pulse, nothing at all, then the low end of the world
mus('horror/sb_signaltonoise',6,0,B1+.1,1.0,.05,.3); mus('Volatile Reaction',10,B1-.1,B2+.15,1.15,.15,.12); mus('horror/Oppressive Gloom',20,BOOM+1.0,C2-.1,.95,.8,.4); mus('Impact Prelude',4,C2-.15,D1-.05,.95,.2,.3); mus('Investigations',8,D1-.1,D3+.1,.85,.2,.2); mus('Rising Tide',12,D3-.05,E1+.1,1.15,.15,.25); mus('horror/sb_nightfall',14,E1-.1,END,1.1,.3,.5)
# ---- places
amb('rains',0,A3,-25); amb('wind',A3-.1,B1b+.2,-24); amb('jetloop',B1-.2,B1b+.3,-19); amb('glide',A3,B1,-17); amb('glide',B1b+.6,B2+.1,-16); amb('rains',B2,C2,-28); amb('fire',BOOM+.3,C2,-17); amb('room' if 'room' in SF else 'drone',C3,D1,-30)
# ---- the phone
fx('thunder_0',.02,-9); fx('subdrop',.05,-9); [fx('clockt',i*1.0+.05,-13) for i in range(int(A3)+1)]; [fx('heart',t,-14) for t in (1.0,2.2,3.4)]; fx('blip2',w('a1','phone')-.28,-18); fx('phonebuzz',s('a2')-.05,-7); fx('msg',s('a2')+.02,-12); fx('whooshs',s('a2')-.3,-15); fx('risel',A3-4.4,-19)
# ---- already flying
fx('subdrop',A3,-5); fx('whooshl',A3-.25,-10); fx('thunder_1',A3+1.15,-13); fx('braam',w('a3','already')-.12,-7); fx('thunder_0',w('a3','already'),-14)
fx('jetpass',B1-.9,-5,-.4); fx('jetpass2',B1+.35,-9,.5); bb=w('b1','thirty')-.15; fx('metal' if 'metal' in SF else 'shut',bb-.35,-14); [fx('tk' if i%2 else 'click' if 'click' in SF else 'tk',bb+i*.019,-20,(-.6,-.2,.2,.6)[i%4]) for i in range(32)]; fx('subdrop',bb,-9); fx('whooshl',bb+.1,-12)
fx('whoosh',B1b-.35,-11); fx('radar',B1b+.2,-13); fx('radar',B1b+2.2,-15); g0=w('b1','gliding')-.1; fx('count',g0,-17); n=0; t=g0
while t<B2-.05: fx('clockt',t,-15+n*.35); t+=max(.09,.42*(1-(t-g0)/(B2-g0))+.09); n+=1
fx('risel',B2-4.5,-12); fx('rise',B2-2.7,-14)
# ---- 1:57
fx('subdrop',B2,-12); fx('heart',B2+.35,-7); fx('heart',B2+1.25,-6); fx('incoming',BOOM-2.55,-11)
for i,h in enumerate(HT): fx(('blastbig','blast2','blast3','blast1','blast2','blast3')[i],BOOM+h,(0,-4,-3,-4,-6,-6)[i],(0,-.4,.3,.5,-.2,.2)[i])
fx('impact_0',BOOM,-6); fx('boom_0',BOOM,-5); fx('tinnitus',BOOM+.35,-17); fx('glass_2',BOOM+.55,-13,.6); fx('glass_4',BOOM+.95,-15,-.6); fx('thunder_2',BOOM+.2,-9); fx('blastfar',C1+.2,-10)
k=w('c1','four')-.1; [fx('blip',k+i*.12,-12) for i in range(4)]; fx('whooshs',w('c1','cuba')-.1,-14); fx('slab',w('c1','cuba')+.3,-14)
# ---- two stories
fx('whoosh',C2-.2,-11); fx('count',w('c2','ninety')-.15,-19); a=w('c2','attack')-.25; fx('shot',a,-11,-.4); fx('shot',a+.16,-11,.4); fx('slab',a+.05,-12); fx('whooshs',C2b-.2,-12); fx('subdrop',C2b,-11); fx('braam',w('c2','lie')-.3,-12)
fx('shot',C3,-12); fx('stampbig',w('c3','confirmed')-.5,-4); fx('subdrop',w('c3','confirmed')-.5,-10)
# ---- the toy and the tower
fx('shot',D1,-13); fx('paper2',D1+.1,-16); fx('whooshs',D1b-.2,-12); amb('hum',D1b,D3-.1,-27); fx('slab',w('d1','model')-.2,-13); b=w('d2','hundred')-.35; fx('ticks',b,-15); fx('kaching',b+.55,-12)
h=w('d3','hundred')-.35; fx('whooshl',D3+.1,-10); fx('ticks',D3+.25,-14); fx('rise',max(D3,h+.35-2.9),-13); fx('braam',h+.3,-6); fx('jetpass2',h-.2,-15,.5); fx('subdrop',h+.33,-7)
# ---- thirteen days, four minutes
fx('shot',E1,-11); fx('projector',E1,-20); fx('slab',w('e1','nineteen')-.08,-12); k=w('e1','thirteen')-.2; [fx('tock' if 'tock' in MADE else 'clockt',k+i*.055,-13) for i in range(13)]; fx('slab',k+.7,-12)
fx('phonebuzz',E2+.02,-14); [fx('clockt',E2+.1+i*.5,-13) for i in range(int((END-E2)/.5))]; fx('braam',w('e2','four')-.12,-9); fx('heart',w('e2','minutes')+.4,-7); fx('thunder_0',END-.62,-16); fx('subdrop',END-.7,-12)
def voice(q,x): x=hp(x,70); return x+lp(x,180)*.34+hp(x,4800)*.14
finish(voice,.60,.60)
