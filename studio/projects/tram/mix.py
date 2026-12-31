# Sound for "The One Paisa War": a 120 BPM score cut to the story, layered trams, crowd, glass, fire, boots, and near silence for the dead
import sys; sys.path.insert(0,'tools'); from fmix import *; import glob as _g
END=init('tram'); SF=X_['SF']; X_['tail']=.012; X_['carve']=.55
for p in ('cuba','autono','loo'):
    for f in _g.glob(f'projects/{p}/sfx/*.wav'): SF.setdefault(os.path.basename(f)[:-4],f)
for k in ('air','bell','boing','boom','cheer','click','coins','door','footstep','gasp','glass','gong','hit','impact','metal','paper','riser','shimmer','sparkle','splash','stamp','swish','whoosh','wood','heartbeat','thunder'):
    for i,f in enumerate(sorted(_g.glob(f'audio/sfxlib/{k}/*.wav'))): SF[f'{k}_{i}']=f
SRC=open(X_['P']+'/scenes/parts/common.js').read(); SRC=SRC[SRC.index('const m = {};')+13:SRC.index('return m; })')]
class _M: pass
m=_M(); SR=48000; exec(SRC.replace('; ','\n').strip(' ;'),globals()); M=m
R=lambda n:rd(SF[n]); P=lambda x,t,g,pan=0.:put(X_['F'],x,t,db(g),pan)
fade=lambda x,a=.004,b=.05:x*np.clip(np.arange(len(x))/SR/a,0,1)*np.clip((len(x)-np.arange(len(x)))/SR/b,0,1)
cut_=lambda n,a,b,k=1.,fo=.05,fi=.003:fade(np.tanh(R(n)[int(a*SR):int(b*SR)]*k),fi,fo)
shift=lambda x,k:np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
echo=lambda x,d=1.2,k=.3,damp=2600:conv(x,d,k,damp)
# ---- score (file: 6.0 groove, 32 eerie, 38 war drums, 52 flute, 57 build, 62 triumph)
mu=lambda src,a,b,lv=1.35,fi=.004,fo=.03: mus('el_tram',src,a,b,lv,fi,fo)
mu(5.98-M.HO,0,M.HO,1.15,.004,.01); mu(5.98,M.HO,M.B3-.04,1.42); mu(5.98+(M.B3+.62-M.HO),M.B3+.62,M.C2-.02,1.35,.02,.02); mu(5.98,M.C3,M.D1-.02,1.45); mu(15.98,M.D1,M.D2+.05,1.20,.004,.25)
mu(32.0,M.D2-.05,M.E1,1.05,.25,.06); mu(37.98,M.E1,M.E1d-.01,1.45,.004,.01); mu(41.98,M.E1e-.02,M.E3b-.25,1.25,.01,.35); mu(52.0,M.E3b+.1,M.F1-.1,.50,.5,.5)
mu(61.98-(M.F3-M.F1),M.F1,M.F2b+.55,1.10,.15,.01); mu(61.98-(M.F3-M.F2b-.95),M.F2b+.95,M.F3,1.15,.01,.01); mu(61.98,M.F3,M.G2-.05,1.55,.003,.10); mu(52.4,M.G2+.05,M.G2b+.62,.55,.10,.10); mu(5.98-M.HO-(END-M.G2c),M.G2c-.02,END,1.15,.02,.001)
# ---- the hook: a coin, a crowd on fire, a horse
FI=R('e_fire')[int(2.2*SR):int(5.4*SR)]; PR=R('e_protest'); GA=cut_('e_horse',5.45,9.6,1.6,.3); BE=R('e_bell'); TR=cut_('e_tram',4.2,9.4,1.4,.8,.6); ST=R('e_street')
P(fade(FI,.002,.5),0,-11); P(fade(PR[:int(2.4*SR)],.002,.3),0,-14); fx('swish_3',.10,-6); P(cut_('e_coin',.08,.6,1.2,.3),.15,-6); P(cut_('coinspin',0,.60,1.,.08),.16,-5); fx('hit_0',.72,-8); fx('el_snap',.725,-8); P(cut_('e_coin',.08,.7,1.2,.2),.73,-4); fx('heartbeat_0',.80,-4); fx('e_punch',.04,-10); fx('riser_0',max(0,M.HO-2.2),-15); fx('creakw',M.A1b-.35,-14)
fx('e_punch',M.A1b+.02,-6); fx('glass_0',M.HO-.03,-6); fx('impact_0',M.HO,-3); fx('subdrop',M.HO,-3); fx('el_slam',M.HO,-7); P(GA,M.HO+.02,-4); fx('coins_0',M.HO+.03,-9); fx('whooshl',M.A1c-.15,-7); P(TR[:int(1.2*SR)],M.A1c-.1,-10); P(BE,M.A1c+.08,-12,.5)
fx('whoosh_1',M.A2-.14,-5); fx('swell',M.A2-.5,-14); fx('splash_0',M.A2+.10,-8); amb('river',M.A2,M.A2v+.2,-13); fx('cooh',M.A2+.4,-16,.5); fx('creakw',M.A2+.5,-19,-.4)
fx('cloth',M.A2v-.28,-6); fx('whoosh_3',M.A2v-.22,-7); fx('flap',M.A2v-.10,-7); fx('flap',M.A2v,-8); fx('wings',M.A2v+.12,-8); fx('wings',M.A2v+.4,-11,.5); fx('gong_0',M.A2v+.08,-14); fx('stampbig',w('a2','nineteen')+.42,-9); P(GA[:int(1.2*SR)],M.A2v+.25,-13); fx('water',M.A2v+.1,-22)
fx('whooshl',M.A2b-.32,-6); fx('chimel',M.A2b-.1,-12); P(cut_('e_coin',.08,1.0,1.2,.2),w('a2','one')+.04,-2); fx('e_punch',w('a2','one')+.02,-7); fx('wood_0',w('a2','one')+.06,-8); fx('coinspin',w('a2','one')+.2,-13)
P(cut_('e_coin',.08,.8,1.,.2),M.A2c+.12,-6,.2); fx('e_shing',w('a2','third')-.06,-9); fx('wood_1',w('a2','third')+.04,-8); fx('swish_4',w('a2','third')+.02,-11)
# ---- trams, London, a little more
P(TR,M.B1-.5,-5); P(BE,M.B1+.20,-6,.3); amb('e_street',M.B1,M.B1b,-21); P(shift(TR,1.25)[int(.9*SR):int(2.0*SR)],M.B1w-.06,-3); fx('rail',M.B1w,-8); fx('screech',M.B1w+.05,-21); fx('swish_2',M.B1w-.08,-10); P(BE,M.B1w+.3,-10,-.4)
fx('whoosh_2',M.B1b-.14,-7); fx('paper_0',M.B1b,-10); P(BE,M.B1b+.5,-15,-.3); fx('ticks',M.B1b+.25,-17); fx('e_stamp',w('b1','london')-.04,-6); fx('gong_0',w('b1','london'),-13); fx('whooshl',M.B1c-.3,-8); fx('thunder_0',M.B1c,-16); amb('rains',M.B1c,M.B3-.05,-20); amb('e_office',M.B1c,M.B3-.05,-9)
fx('coins_1',w('b1','little')-.05,-8); fx('coins_0',w('b1','more')-.05,-9); fx('kaching',w('b1','more')+.05,-11); fx('e_punch',w('b1','little')-.04,-10); P(R('v_laugh'),M.B2+.02,-3); fx('swish_3',M.B2-.04,-13)
t=w('b2','more')+.06; fx('paper_1',M.B2s-.02,-7); fx('swish_6',t-.16,-10); fx('e_stamp',t-.02,1); fx('stampbig',t,-3); fx('subdrop',t,-8); fx('swish_7',t+.10,-14); fx('swish_5',M.B2b-.04,-12); fx('creakw',M.B2b+.35,-15); P(cut_('e_coin',.08,.8,1.,.2),M.B2b+1.2,-15)
# ---- everyone
t=s('b3'); fx('e_scratch',M.B3-.06,-5); fx('whoosh_4',M.B3-.05,-8); fx('hit_0',t-.02,-4); fx('subdrop',t-.02,-7); fx('eek1',t+.28,-18); fx('gulp',t+.36,-13)
P(BE,M.C1-.02,-5); amb('train',M.C1,M.C2,-22); amb('e_board',M.C1,M.C2,-15)
for i in range(6): fx('flap',M.C1+.12+i*.07,-13)
t=w('c1','tickets',1)+.16; fx('swish_2',M.C1p-.06,-9); fx('el_snap',t-.02,-1); fx('metal_0',t,-9); fx('e_click',t,-5); fx('tk',t+.12,-10); fx('swish_1',M.C1q-.06,-10); fx('e_punch',w('c1','one')-.06,-5); fx('kaching',w('c1','one')+.02,-11); fx('squeak',M.C1+.7,-20,.5)
t=w('c2','no'); fx('e_scratch',M.C2-.04,-7); fx('hit_0',t,-3); fx('subdrop',t,-3); fx('impact_0',t,-6); fx('gong_0',t,-15); P(R('v_what'),M.C2r+.02,-5); fx('uhoh',M.C2r+.02,-15)
# ---- the whole city rides free
fx('paper_2',M.C3-.28,-5); fx('whoosh_1',M.C3-.28,-7); fx('el_snap',M.C3+.02,-3); fx('e_punch',M.C3+.02,-7); P(R('e_runners')[:int(1.2*SR)],M.C3,-7); fx('crowdrun',M.C3,-11); P(BE,M.C3+.3,-9,.4); P(TR[int(1.4*SR):int(2.9*SR)],M.C3-.1,-12)
for i in range(7): fx('swish_%d'%(1+i%8),M.C3b-.06+i*.05,-13,(-1)**i*.6)
P(cut_('e_coin',.08,.8,1.,.2),M.C3b+.18,-8,-.4); P(cut_('e_coin',.08,.8,1.,.2),M.C3b+.34,-9,.4); fx('coins_0',M.C3b+.3,-10); fx('e_punch',w('c3','old')-.05,-7); t=w('c3','one')-.04; fx('e_stamp',t,-1); fx('stampbig',t+.02,-5); fx('hit_0',w('c3','more')-.04,-9); P(shift(R('v_chant')[:int(1.5*SR)],1.0),t+.1,-13)
fx('sadbone' if 0 else 'uhoh',M.C3d+.15,-14); fx('gulp',M.C3d+.6,-7); fx('drip',M.C3d+.9,-11,.3); fx('squeak',M.C3d+.3,-16); fx('drip',M.C3d+1.2,-13,-.3)
P(GA[:int(1.4*SR)],M.C3e-.42,-4); fx('whooshl',M.C3e-.42,-7); fx('impact_0',M.C3e,-8); P(TR[int(1.0*SR):],M.C3e-.1,-9); P(BE,M.C3e+.15,-7,-.5); P(BE,M.C3e+.6,-8,.5); P(fade(R('e_victory')[int(1.6*SR):int(5.4*SR)],.3,.5),M.C3e+.1,-13)
t=w('c3','free')-.04; fx('whoosh_3',M.C3f-.12,-7); fx('e_punch',t,-3); fx('pop',t,-4); fx('cheer_0',t,-7); P(R('e_cheer'),t,-9); fx('subdrop',t,-7)
for i in range(14): fx('flap',M.C3f+.1+i*.075,-15,(-1)**i*.5)
# ---- the police got on too
for d,g in ((.16,-2),(.40,0)): fx('stampbig',M.D1+d,g-2); fx('wood_0',M.D1+d,g-5); fx('footstep_0',M.D1+d,g-2); fx('subdrop',M.D1+d,g-9)
fx('whistle',M.D1z-.02,-7); P(cut_('e_police',0,1.0,1.,.3),M.D1z+.05,-10); fx('swish_4',M.D1z-.05,-9); fx('creakw',M.D1+.25,-16); fx('gasp_0',M.D1z+.25,-13)
fx('door_0',M.D1b-.22,-9); P(R('e_jail'),M.D1b-.04,-1); fx('impact_0',M.D1b-.02,-6)
for i in range(7): P(shift(R('coins_%d'%(i%2)),.62)[:int(.5*SR)],M.D1b+.25+i*.24,-13,(-1)**i*.5)
P(shift(R('v_chant')[:int(2.0*SR)],1.0),M.D1b+.3,-14,-.3); fx('shutter',M.D1c-.02,-2); fx('el_snap',M.D1c,-7); fx('shutter',M.D1c+.66,-4); fx('e_punch',w('d1','paisa')-.04,-9)
# ---- ghost trams
fx('wind_0' if 'wind_0' in SF else 'wind',M.D2-.35,-8); P(fade(R('e_ghost')[int(8.6*SR):int(8.6*SR)+int((M.E1-M.D2+.2)*SR)],.5,.4),M.D2-.1,-5); P(echo(shift(BE,.72),1.8,.55),M.D2+.7,-12,-.5); fx('whoosh_4',M.D2b-.3,-11); P(shift(TR,.62),M.D2b-.6,-8); P(echo(shift(BE,.66),2.0,.6),M.D2b+.5,-9,.5); fx('eek3',M.D2b+1.1,-20,.6)
fx('whooshl',M.D2c-.35,-9); fx('lampsqueak',M.D2c+.1,-13,-.4); fx('creakw',M.D2c+.35,-13,.4); fx('paper_3',M.D2c+.2,-13); fx('cooq',M.D2p+.05,-5,-.3); fx('cooh',M.D2p+.5,-6,.4); fx('wings',M.D2p+.8,-15,.4); fx('swish_1',M.D2p-.05,-14); amb('hum',M.D2,M.E1,-22)
# ---- it turned ugly
TH=w('e1','ugly')-.02; fx('braam',M.E1-.02,-6); fx('subdrop',M.E1,-6); P(fade(PR[int(4*SR):int(4*SR)+int((M.E1c-M.E1)*SR)],.15,.2),M.E1,-8); P(R('v_chant')[:int(1.7*SR)],M.E1+.15,-6); fx('cooh',M.E1+.3,-15,.6); fx('throw',TH-.55,-7); fx('whooshs',TH-.34,-7)
fx('glass_0',TH-.01,0); fx('el_glass',TH,-4); fx('impact_0',TH,-3); fx('subdrop',TH,-5); fx('metal_0',TH,-8); fx('ignite',M.E1b-.06,-2); P(fade(FI,.01,.4)[:int(1.5*SR)],M.E1b-.05,-3); fx('boom_0',M.E1b,-5); P(echo(R('v_nooo'),1.0,.3),M.E1b+.25,-14,.4)
P(cut_('e_gas',1.68,3.4,1.3,.4),M.E1c-.08,-3); fx('metal_1',M.E1c+.12,-7,-.3); fx('metal_1',M.E1c+.34,-10,.1); fx('metal_1',M.E1c+.52,-13,.2); fx('gasp_0',M.E1c+.4,-13)
for i,d in enumerate((.02,.24,.46)): P(echo(cut_('e_shots',0,.24,1.8,.1),1.6,.5,3000),M.E1d+d,-3-i*.5,(-.4,.3,0)[i]); fx('subdrop',M.E1d+d,-9)
fx('tinnitus',M.E1d+.5,-17); fx('cloth',M.E1d+.3,-12); AR=R('e_army'); P(fade(AR[int(8*SR):int(8*SR)+int((M.E2-M.E1e+.1)*SR)],.03,.2),M.E1e,-2)
for i in range(5): fx('slabl',M.E1e+.02+i*.24,-9)
amb('engine',M.E1e,M.E2,-17); fx('stampbig',M.E1e+.54,-6)
# ---- the lamps go out
amb('crickets',M.E2-.05,M.E3,-19); fx('patter',M.E2+.15,-15,-.4); LH=M.E2s+.15; fx('throw',M.E2s-.12,-8); fx('whooshs',LH-.2,-9); fx('glass_0',LH-.01,-1); fx('el_glass',LH,-4); fx('metal_2' if 'metal_2' in SF else 'metal_0',LH,-9); fx('steam',LH+.06,-19)
for i,(t,p) in enumerate(((w('e2','own')+.10,.5),(w('e2','street')+.10,-.5),(w('e2','lamps')+.06,.4),(w('e2','lamps')+.14,-.2),(w('e2','lamps')+.30,.3),(w('e2','lamps')+.38,-.4))): P(echo(R('glass_%d'%(i%2))[:int(.8*SR)],.9,.25),t,-6-i*1.4,p); fx('low' if i==2 else 'tk',t,-12)
fx('el_pow',w('e2','lamps')+.1,-10); fx('click_0',M.E2b+.05,-5); fx('click_0',M.E2b+.22,-8,.5); fx('heartbeat_0',M.E2b+.10,-4); fx('heartbeat_0',M.E2b+.62,-3); fx('heartbeat_0',M.E2b+1.14,-2); P(lp(fade(AR[int(10*SR):int(12*SR)],.2,.4),700),M.E2b,-4)
for t in (M.E2b+.35,M.E2b+.7,M.E2b+.95,M.E2b+1.3): fx('tk',t,-14,.5)
# ---- four thousand
J_=R('e_jail'); fx('door_0',M.E3-.2,-10)
for i in range(9): P(shift(J_,1.0+.03*(i%3))[:int(.6*SR)],M.E3+.12+i*.13,-13+i*.9,(-1)**i*.6)
fx('tickf',M.E3+.1,-14); t=w('e3','arrests')-.04; P(echo(J_,1.4,.35),t,2); fx('stampbig',t,-3); fx('subdrop',t,-5); fx('swell',M.E3b-.9,-20)
amb('crickets',M.E3b+.1,M.F1-.2,-25); amb('wind',M.E3b,M.F1-.2,-29)
for i in range(4): fx('clockt',M.E3b+.35+i*.62,-17)
fx('low',M.E3c,-17); fx('heartbeat_0',M.E3c+.15,-13); fx('chill' if 'chill' in SF else 'low',M.E3c+.2,-24)
# ---- the workers
amb('hum',M.F1,M.F2,-24); t=w('f1','nobody')+.02; fx('paper_1',t,-6); fx('swish_7',t-.05,-8)
for i in range(9): fx('flap',t+.08+i*.05,-14,(-1)**i*.5)
fx('cloth',M.F1c,-10); fx('swish_3',M.F1c-.04,-11); fx('metal_1',M.F1c+.24,-6); fx('hit_0',M.F1c+.25,-8); fx('squeak',M.F1c+.36,-18)
fx('door_0',M.F1b-.15,-6); fx('swell',M.F1b-.4,-13); fx('impact_0',M.F1b,-7); P(fade(AR[int(8*SR):int(8*SR)+int((M.F2-M.F1b)*SR)],.1,.3),M.F1b+.1,-4)
for i in range(8): fx('slab',M.F1b+.12+i*.25,-11)
fx('el_slam',w('f1','walked')-.08,-7); fx('footstep_0',M.F1w+.05,-4); fx('footstep_0',M.F1w+.30,-4); fx('riser_1',M.F3-2.6,-15)
t=w('f2','next')-.06; fx('swish_5',M.F2-.05,-12); fx('tear',t,-1); fx('paper_1',t+.05,-5); fx('swish_4',t+.25,-9); fx('hit_0',t+.45,-12); fx('whooshl',M.F2b-.25,-8); fx('birds',M.F2b,-22); fx('uhoh',M.F2b+.3,-15)
t=w('f2','blinked')+.02; P(shift(R('swish_2'),1.4),t-.02,-6); fx('blip2',t,-7); fx('squeak',t,-10); fx('blip2',t+.30,-8); fx('squeak',t+.30,-11); fx('gulp',t+.52,-2); fx('drip',t+.7,-9)
# ---- old fare
VI=R('e_victory'); fx('paper_2',M.F3-.28,-6); fx('whoosh_1',M.F3-.28,-8); fx('el_snap',M.F3+.02,-3); fx('impact_0',M.F3,-6); P(BE,M.F3+.04,-4,.2); P(R('e_cheer'),M.F3+.02,-9); P(fade(VI[int(1.4*SR):int(1.4*SR)+int((M.G2-M.F3)*SR)],.2,.5),M.F3+.05,-8)
for t in (M.F3+.05,M.F3+2.05,M.F3+4.05): P(fade(R('dhol')[:int(1.95*SR)],.003,.06),t,-11)
fx('e_punch',w('f3','old')-.06,-10); fx('cheer_0',w('f3','old')+.3,-13); fx('swish_6',M.F3c-.05,-9); P(cut_('e_coin',.08,1.0,1.3,.2),M.F3c+.12,0); fx('shimmer_0',M.F3c+.12,-12)
fx('swell',M.G1-.6,-14); fx('conch',M.G1-.05,-11); P(BE,M.G1+.2,-9,-.5); P(BE,M.G1+.55,-10,.5); fx('e_punch',w('g1','one')-.04,-6)
fx('whoosh_3',M.G1b-.12,-6); fx('coinspin',M.G1b+.05,-5); fx('shimmer_0',M.G1b+.1,-10); fx('chimel',M.G1b+.25,-13); fx('e_punch',w('g1','one',1)-.04,-6); fx('whooshl',M.G1c-.3,-7); P(GA[:int(1.2*SR)],M.G1c-.05,-10)
fx('e_punch',w('g1','they')-.04,-5); fx('impact_0',w('g1','won')-.02,-3); fx('subdrop',w('g1','won')-.02,-5); P(R('e_cheer'),w('g1','won'),-7)
for i in range(5): fx('boom_0',M.G1c+.05+i*.2,-15,(-1)**i*.6); fx('sparkle_0' if 'sparkle_0' in SF else 'shimmer_0',M.G1c+.12+i*.2,-16,(-1)**i*.5)
# ---- today
fx('coinspin',M.G2-.33,-6); fx('whoosh_2',M.G2-.33,-7); amb('e_street',M.G2,M.G2b+.62,-19); P(BE,M.G2+.3,-15,.5); fx('horn_short',M.G2+.55,-17,-.6); fx('msg',M.G2+.7,-19,.5)
fx('swish_4',M.G2s-.05,-9); fx('footstep_0',M.G2s+.19,-1); fx('stampbig',M.G2s+.2,-12); P(cut_('e_coin',.08,.8,1.,.2),M.G2s+.22,-6); fx('swish_2',M.G2s+.38,-11); fx('swish_1',M.G2b-.05,-10)
t=M.G2b+.62; fx('whoosh_1',t-.12,-7); P(cut_('e_coin',.08,.9,1.,.2),t+.02,-7); fx('riser_1',M.G2c-1.5,-14); fx('heartbeat_0',t+.15,-5); fx('heartbeat_0',M.G2c-.25,-4); fx('impact_0',M.G2c,-4); fx('subdrop',M.G2c,-4); P(fade(FI,.02,.001)[:int((END-M.G2c)*SR)],M.G2c-.05,-11); P(fade(PR[int(12*SR):int(12*SR)+int((END-M.G2c+.05)*SR)],.05,.001),M.G2c-.05,-14)
# ---- room for the words; a held breath before the big beats
t_=np.arange(X_['N'])/SR; duck=np.ones(X_['N'])
for q in X_['J']['lines']: k={'a1':.72,'b2':.5,'c2':.8,'e1':.66,'e3':.5,'g1':.6,'f3':.55}.get(q['id'],.55); duck*=1-(1-k)*np.clip((t_-(q['start']-.10))/.10,0,1)*np.clip((q['end']+.12-t_)/.12,0,1)
hole=lambda a,b,d:1-d*np.clip((t_-a)/.02,0,1)*np.clip((b-t_)/.004,0,1)
hh=hole(M.HO-.13,M.HO-.035,.93)*hole(M.C3-.10,M.C3+.0,.5)*hole(M.E1d-.05,M.E1d+.01,.9)*hole(M.F3-.10,M.F3-.01,.6)*hole(M.G2c-.10,M.G2c-.02,.9); drop=1+.45*np.clip((t_-(M.HO-.03))/.01,0,1)*np.exp(-np.clip(t_-M.HO,0,9)*3.2)
X_['F']*=(duck*hh*drop)[:,None]; X_['B']*=((.60+.40*duck)*hh)[:,None]
def voice(q,x):
    x=hp(x,75); x=x+lp(x,170)*(.22 if q['who']=='nar' else .10)+hp(x,5200)*.13; m=np.abs(x).max(); x=np.tanh(x/m*1.5)*m/1.5*1.1
    if q['who']=='sahib': return conv(x,.7,.13,4200)      # a panelled office
    if q['id'] in ('c1','f3'): return conv(x,.4,.10,4200) # a wooden saloon
    if q['id']=='e3': return conv(x,1.5,.10,2800)         # a stone corridor
    if q['id']=='d2': return conv(x,1.2,.07,2600)
    return x
for k,wd_ in (('B',1.6),('F',1.4)):
    z=X_[k]; m_=(z[:,0]+z[:,1])/2; s_=(z[:,0]-z[:,1])/2; s_=s_-lp(s_,160); X_[k]=np.stack([m_+s_*wd_,m_-s_*wd_],1)
finish(voice,.70,.68)
