# Sound for "The Ring": layered real flushes, a 125 BPM banger that drops when the valve opens, elevator music for the wait
import sys; sys.path.insert(0,'tools'); from fmix import *; import glob as _g
END=init('loo'); SF=X_['SF']; X_['tail']=.03; X_['carve']=.55
for p in ('cuba','autono'):
    for f in _g.glob(f'projects/{p}/sfx/*.wav'): SF.setdefault(os.path.basename(f)[:-4],f)
for k in ('air','bell','boing','boom','cheer','click','coins','door','footstep','gasp','glass','gong','hit','impact','metal','paper','riser','shimmer','splash','stamp','swish','whoosh','wood','heartbeat','water','thunder','machine'):
    for i,f in enumerate(sorted(_g.glob(f'audio/sfxlib/{k}/*.wav'))): SF[f'{k}_{i}']=f
SRC=open(X_['P']+'/scenes/parts/common.js').read(); SRC=SRC[SRC.index('const m = {};')+13:SRC.index('return m; })')]
class _M: pass
m=_M(); S=lambda i,d=.18:s(i)-d; exec(SRC.replace('; ','\n').strip(' ;'),globals()); S=48000; M=m
R=lambda n:rd(SF[n]); P=lambda x,t,g,pan=0.:put(X_['F'],x,t,db(g),pan)
fade=lambda x,a=.004,b=.05:x*np.clip(np.arange(len(x))/S/a,0,1)*np.clip((len(x)-np.arange(len(x)))/S/b,0,1)
drv=lambda x,k:np.tanh(x*k); cut_=lambda n,a,b,k=1.,fo=.05:fade(drv(R(n)[int(a*S):int(b*S)],k),.003,fo)
def shift(x,k): return np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
def sub(d,f=46): t=T(d); return np.sin(2*np.pi*f*t+3*np.exp(-t*9))*np.exp(-t*2.2/d)*np.clip(t/.01,0,1)*.6
def suck(d,lo=250,hi=3800): t=T(d); n=rng.standard_normal(len(t)); k=np.clip(t/.05,0,1)*np.exp(-np.clip(t-d*.45,0,9)*3.2/d); sw=lp(n,hi)*.5+hp(lp(n,1400),lo)*1.4; return sw*k*(1+.25*np.sin(2*np.pi*(27*t+5*t*t)))*.35
# ---- the flush, built like the real thing: button, rinse, valve clunk, the blast of air, the gurgle in the pipe
CL=cut_('e_flushreal',.18,.44,1.4); BL=cut_('e_flushreal',.5,2.05,5.5,.35); RN=cut_('e_rinse',0,.62,1.3,.2); RO=cut_('e_roar',0,2.4,2.6,.7); VA=cut_('e_valve',0,.7,1.2,.3); GU=cut_('e_gurgle',2.0,3.38,2.6,.03); PI_=cut_('e_pipe',.2,4.6,2.2,.8)
def flush(t,g=0,full=1,click=1):
    if click: P(CL,t-.10,-5+g); P(RN,t+.02,-7+g)
    b=t+(.24 if click else 0); P(VA,b-.03,-4+g); P(BL,b,-5+g); P(RO,b-.42,-6+g); P(sub(1.0),b,-6+g); P(suck(1.5),b,-9+g)
    if full: P(GU,b+1.25,-10+g)
# ---- score
BT=60/125; b0=M.OP-32*BT          # file time 0 of the long build: the first four bars play twice, so the drop lands on "open"
def bang(a,b,src=None,lv=1.35,fi=.004,fo=.03): mus('el_banger',src,a,b,lv,fi,fo)
mus('Touching Moments Two - Higher',6,0,M.A1+.02,1.15,.02,.05); mus('Investigations',6,M.A1b,M.ATE,.80,.10,.05); mus('Volatile Reaction',30,M.FL2+.02,M.B1+.05,.95,.05,.25); mus('Disquiet',12,M.B1,M.MYTH-.05,.85,.15,.10)
q=M.MYTH-b0; bang(M.MYTH,b0+16*BT,q,1.20,.004,.015); bang(b0+16*BT,M.OP-.24,0,1.30,.004,.02); bang(M.OP,M.H1-.06,7.68,1.62,.002,.03)
mus('Local Forecast - Elevator',6,M.H1+.18,M.LD-.05,1.0,.06,.08); bang(M.LD+.02,M.I1+.02,30.0,1.15,.02,.06); mus('Sneaky Snitch',1.4,M.I1s+.30,M.I2-.64,.95,.12,.02)
bang(M.I2,M.J1-.02,30.0,1.45,.004,.10); mus('Heartwarming',10,M.J1-.05,w('j1','yes')-.04,.80,.05,.03); bang(w('j1','yes')-.02,M.J1b,30.0,1.55,.002,.02); mus('Fluffing a Duck',2,M.J1b+.05,M.J2-.02,.85,.05,.08); bang(M.J2,M.J3+.03,30.0,1.35,.004,.02)
# ---- places
amb('e_cabin',0,M.C1,-23); amb('e_cabin',M.H1,M.LD,-17); amb('wind',M.D1,M.D1b,-20); amb('hum',M.D1b,M.E1,-19); amb('wind',M.I1,M.I2,-25); amb('birds',M.J1,M.J2,-27); amb('e_cabin',M.E1,M.E1b,-22)
# ---- the hook
fx('heart',.05,-13); fx('chimel',.02,-17); fx('shimmer_0',.50,-13); fx('boing_2',1.28,-14); fx('click_0',M.A1-.06,-4); fx('hit_0',M.A1-.02,-9); fx('el_rewind',M.A1-.10,-13); fx('squeak',M.A1+.10,-15); fx('uhoh',M.A1+.55,-13); fx('whoosh_2',M.A1b-.18,-9); fx('jetpass',M.A1b-.05,-9); fx('whooshl',M.A1b,-12)
for i in range(16): fx('flap' if 'flap' in SF else 'tick',M.A1b+.16+i*.055,-13)
fx('bell_0',M.A1b+1.15,-15); fx('e_landing',M.A2-.02,-40)
fx('thunder_0',M.A2,-15); fx('knock',M.A2+.08,-6); fx('hit_0',M.A2+.09,-8); fx('gasp_0',M.A2+.16,-9); fx('slidewhist',M.A2+.20,-11); fx('coinspin',M.A2+.28,-12)
P(R('e_ringbowl'),M.ATE-.03,-6); fx('ring',M.ATE,-12); fx('swish_4',M.ATE-.1,-11); fx('e_punch',M.FL-.02,-7); fx('uhoh',M.FL+.08,-9)
flush(M.FL2,2.5); fx('riser_0',M.FL2-.6,-19); fx('subdrop',M.FL2+.22,-7); P(PI_,M.FL2+.5,-12); fx('gasp_1',M.A3-.05,-11)
for i,t in enumerate([x[1] for x in L_ ] if 'L_' in globals() else [x[1] for x in X_['L']['a3']['words']]): fx('e_punch',t-.02,-13+i); fx('swish_%d'%(1+i),t+.05,-15)
# ---- where did it go
fx('subdrop',M.B1,-8); fx('whooshl',M.B1-.12,-7); P(PI_,M.B1,-9); fx('ring',M.B1+.35,-17,.3); fx('ring',M.B1+.8,-19,-.3); fx('swell',M.B2-.7,-13); fx('wind',M.B2,-14); fx('el_town',M.B2,-22); fx('whoosh_3',M.B2-.1,-10); fx('e_scratch',M.MY-.06,-8); fx('door_3',M.MY+.02,-6); fx('e_stamp',M.MYTH-.02,0); fx('stampbig',M.MYTH,-4); fx('subdrop',M.MYTH,-6); fx('hit_0',M.MYTH,-8)
# ---- look in the bowl
fx('whoosh_4',M.C1-.14,-9); t=w('c1','almost'); fx('drips',t-.2,-9); fx('drip',t+.15,-7); fx('drip',t+.6,-9,.3); fx('gulp',t+.95,-9); fx('e_ringbowl',M.C1+.35,-26); P(RN,M.C1b-.05,-6); fx('water_0',M.C1b,-10); P(BL,M.C1b+.25,-13); t=w('c1',"doesn't"); fx('swipe',t+.05,-5); fx('zipup',t+.05,-11); fx('nope',t+.12,-10); fx('e_punch',t+.18,-9)
fx('riser_1',M.C2-1.0,-15); fx('whooshl',M.C2-.25,-5); fx('subdrop',M.C2+.02,-6); fx('wind',M.C2,-12); fx('jetpass2',M.C2+.45,-9); fx('chimel',w('c2','sky')-.05,-11); fx('e_punch',w('c2','the')-.04,-9); fx('e_punch',w('c2','sky')-.04,-6)
# ---- thin, thick, valve
fx('whoosh_1',M.D1-.14,-9); fx('sting',M.D1+.1,-19); t=w('d1','thin'); fx('ice',t-.1,-9); fx('freeze',t-.05,-14); fx('eek1',M.D1+.75,-19,-.6); fx('eek3',M.D1+1.15,-20,.6); fx('whoosh_2',M.D1b-.12,-8); t=w('d1','thick'); fx('stampbig',t-.06,-5); fx('subdrop',t-.06,-6); fx('hit_0',t-.05,-8)
for i in range(7): fx(('squeak','eek3','creakw')[i%3],M.D1b+.2+i*.17,-19,(-.6,.5,-.2,.7,0,-.5,.4)[i])
fx('low',M.D1c,-9); fx('whooshl',M.D1c-.05,-11); fx('riser_0',M.D1c,-19); fx('heartbeat_0',M.D1d+.02,-6); fx('heartbeat_0',M.D1d+.62,-4); t=w('d1','valve'); fx('metal_0',t-.05,-8); fx('e_valve',t-.06,-5); fx('creakw',t+.1,-13)
for i in range(6): fx('squeak',M.D1d+.10+i*.15,-20,(-.6,.6,-.3,.3,0,.5)[i])
# ---- press, hush, OPEN
fx('swish_3',M.E1-.05,-10); t=w('e1','button')+.12; P(CL,t-.05,1); fx('click_0',t,-3); fx('zipup',t+.10,-15); fx('heartbeat_0',M.E1b+.02,-3); fx('heartbeat_0',M.E1b+.42,-1); P(RN,M.E1b+.05,-10); fx('rise',M.OP-2.9,-13); fx('creakw',M.OP-.5,-9)
fx('e_valve',M.OP-.04,1); fx('impact_0',M.OP-.01,-3); fx('subdrop',M.OP,-2); fx('door_7',M.OP,-7); P(BL,M.OP,-3); P(RO,M.OP-.42,-4); P(suck(2.6),M.OP,-7); fx('e_punch',M.OP,-3)
# ---- the stampede: tiny voices, tiny feet
TINY=lambda n,k,g,t,pan=0.: P(fade(shift(R(n),k),.02,.3),t,g,pan)
TINY('e_cheer',1.75,-8,M.E2-.05,-.3); TINY('e_crowd',1.9,-10,M.E2+.1,.4); TINY('crowdrun',1.5,-8,M.E2); fx('e_runners',M.E2+.05,-10); fx('patter',M.E2+.3,-11,.5); fx('whoosh_0',M.E2-.1,-8); fx('whooshl',M.E2b-.15,-5); P(PI_,M.E2b,-5); TINY('e_crowd',2.1,-9,M.E2b+.05,.2); fx('stampbig',M.E2b+.08,-8); fx('e_punch',M.E2b+.10,-6)
for i in range(12): fx('swish_%d'%(1+i%9),M.E2b+.15+i*.11,-15,(-1)**i*.7)
fx('whoosh_1',M.E2c-.12,-7); P(PI_,M.E2c,-8); P(rise(w('e2','three')-M.E2c,90,900),M.E2c,-3); amb('train',M.E2c,M.E3,-15); t=w('e2','three')-.05; fx('impact_0',t,-6); fx('e_punch',t,-4); fx('subdrop',t,-6); fx('el_jet' if 'el_jet' in SF else 'jetpass',t+.05,-13); fx('e_punch',w('e2','miles')-.08,-8)
for i in range(int((M.E3-M.E2c)/.12)): fx('tk',M.E2c+i*.12,-15,.5)
# ---- the roar, then the gentleman with the suitcase
flush(M.E3+.02,3,0,0); P(shift(RO,.72),M.E3+.15,-3); P(suck(1.6,120,2600),M.E3+.1,-5); fx('growl',w('e3','roar')-.12,-5); fx('growl',w('e3','roar')+.35,-9); fx('e_punch',w('e3','roar')-.1,-7); fx('gasp_1',M.E3+.35,-13)
fx('e_slow',M.E3b-.06,-9); fx('pop',M.E3b+.10,-4); fx('boing_0',M.E3b+.30,-11); fx('whistle',M.E3b+.45,-15)
for i in range(6): fx('walk' if i%2 else 'walk2',M.E3b+.42+i*.18,-17); 
fx('happy',w('e3','leaving')-.04,-10); fx('e_punch',w('e3','leaving')-.06,-11); TINY('laugh',1.7,-12,w('e3','leaving')+.05)
# ---- it takes everything
fx('whooshl',M.F1-.15,-5); P(PI_,M.F1,-7); t=w('f1','everything'); fx('e_punch',t-.08,-7); fx('subdrop',t-.08,-9)
for i in range(5): fx('swish_%d'%(2+i),M.F1+.2+i*.23,-13,(-1)**i*.6)
fx('unravel',M.F1w,-6); fx('paper_0',M.F1w+.05,-7); fx('flap' if 'flap' in SF else 'paper_1',M.F1w+.25,-9); t=w('f1','water'); fx('splash_0',t-.25,-6); fx('water_1',t-.1,-9); fx('bloom',t,-14)
fx('e_slow',M.F1b-.10,-7); fx('shimmer_0',M.F1b+.15,-7); fx('chimel',M.F1b+.35,-9); fx('ring',M.F1b+.35,-13); fx('e_shing',w('f1','future')-.1,-9); fx('sadbone',w('f1','future')+.12,-12); fx('squeak',M.F1b+.75,-13,.4)
# ---- the tank
fx('whooshl',M.G1-.18,-6); fx('e_gurgle',M.G1+.05,-3); fx('slosh' if 'slosh' in SF else 'water_2',M.G1,-9); fx('bubble' if 'bubble' in SF else 'fizz',M.G1+.3,-15); t=M.G1t+.04; fx('slidewhist',t-.80,-11); fx('e_plop',t-.02,0); fx('splash_1',t,-8); fx('ding' if 'ding' in SF else 'bell_1',t+.10,-9); fx('e_cheer',t+.10,-14); fx('e_punch',t+.08,-9)
for i in range(6): fx('fly' if 'fly' in SF else 'drip',M.G1+.15+i*.21,-17,(-1)**i*.5)
fx('whoosh_3',M.G1b-.12,-8); fx('wind',M.G1b,-14); fx('jetloop' if 'jetloop' in SF else 'hum',M.G1b,-19); t=w('g1','open'); fx('keys',t-.12,-9); fx('lock',t+.16,0); fx('door_11',t+.17,-7); fx('subdrop',t+.17,-8); fx('nope',t+.45,-13)
# ---- the pump
fx('whooshl',M.G2-.15,-6); fx('jetpass',M.G2-.1,-8); P(rise(1.6,520,110)[::-1].copy(),M.G2+.1,-7); t=w('g2','thin'); fx('swipe',t,-6); fx('nope',t+.05,-12)
for i in range(18): fx('flap' if 'flap' in SF else 'tick',M.G2+.1+i*.075,-16)
t=w('g2','pump')-.04; fx('whoosh_0',M.G2b-.12,-9); fx('click_0',t-.16,-3); P(R('e_pump'),t-.42,1); P(suck(1.1,200,2400),t+.1,-11); fx('e_punch',t,-5); fx('impact_0',t,-9); amb('machine_0',t,M.H1-.05,-15); TINY('e_crowd',2.0,-14,t+.15)
# ---- so he waited
fx('el_rewind',M.H1-.16,-6); fx('e_scratch',M.H1-.10,-5); fx('e_cough' if 'e_cough' in SF else 'knock',M.H1+.35,-22); a=w('h1','four')-.1
for i in range(4): fx('flap' if 'flap' in SF else 'click_1',a+i*.30,-6); fx('bell_1' if 'bell_1' in SF else 'bell_0',a+i*.30+.03,-16)
P(ticks(26,1.25,2300,1.),a,-9); fx('snore',a+.35,-17,.4)
for i in range(int((M.LD-M.H1)/.24)): fx('knockdoor' if 0 else 'patter' if 0 else 'tk',M.H1+.1+i*.24,-20,-.4)
fx('drip',M.H1r+.3,-10,-.3); fx('gulp',M.H1r+.62,-8,-.3); fx('creak',M.H2-.05,-19); fx('gulp',s('h3')-.28,-7,-.3); fx('ding' if 'ding' in SF else 'bell_0',s('h3')+.12,-17)
for i,t in enumerate((s('h3')-.10,w('h3','super')-.06,w('h3','great',1)-.06)): fx('e_punch',t,-13+i*2); fx('swish_%d'%(2+i),t-.05,-13)
fx('heartbeat_0',w('h3','great',1)+.18,-6); fx('curious',e('h3')-.25,-16)
# ---- wheels down: over our heads, tyres, the slosh in the tank, reverse thrust
OV=cut_('e_overhead',0,2.9,2.2,.3); P(OV,M.LD+.16-1.30,1); P(shift(OV,.62),M.LD+.10-1.9,-7); fx('jetpass2',M.LD-.15,-9); P(sub(1.2,38),M.LD+.05,-7); fx('wind',M.LD+.3,-13); fx('riser_1',M.LD+.2,-17)
for i in range(9): fx('blip' if 'blip' in SF else 'tick',M.LD+.12+i*.085,-22,(-.5,.5)[i%2])
TD=M.LD1+.24; fx('whoosh_4',M.LD1-.12,-8); P(suck(.5,500,5200),M.LD1-.05,-9); amb('wind',M.LD1,M.LD2,-15)
fx('screech',TD-.02,-3); fx('skid',TD,-4,-.2); fx('screech',TD+.16,-8,.4); fx('impact_0',TD,-4); fx('subdrop',TD,-3); fx('metal_1',TD+.03,-9); fx('door_9',TD+.02,-8); fx('e_punch',TD-.02,-5); P(cut_('e_touch',3.4,6.2,1.3,.5),TD+.02,-7)
fx('whoosh_0',M.LD2-.1,-8); fx('e_plop',M.LD2+.02,-3); fx('splash_1',M.LD2+.02,-5); fx('splash_0',M.LD2+.12,-10,.4); fx('ring',M.LD2+.04,-8); fx('slidewhist',M.LD2+.04,-17); fx('clink' if 'clink' in SF else 'glass_1',M.LD2+.38,-6); fx('boing_1',M.LD2+.03,-13)
RV=cut_('e_touch',5.0,7.6,1.5,.5); P(RV,M.LD3-.10,-3); P(shift(RV,.6),M.LD3,-8); fx('whooshl',M.LD3-.15,-7); fx('zipup',M.LD3+.02,-12); fx('metal_3',M.LD3+.05,-11,-.4); fx('metal_4',M.LD3+.11,-12,.4); amb('train',M.LD3,M.I1,-14); fx('brake',M.LD3+.30,-11); fx('ding' if 'ding' in SF else 'bell_0',M.I1-.24,-13)
# ---- the honey truck: engine, horn, brakes, the hiss of the air brake, springs
TR=cut_('e_tanker',2.1,6.9,7,.6); P(TR,M.I1-.45,-6,.1); fx('engine',M.I1-.1,-9,.2); fx('putt_go',M.I1-.05,-10,.2); fx('truckhorn',M.I1+.10,-7,.2); fx('whoosh_1',M.I1+.15,-9); fx('screech',M.I1+.30,-6); fx('skid',M.I1+.34,-9); fx('brake',M.I1+.42,-7); fx('e_punch',M.I1s-.04,-9)
P(hp(rng.standard_normal(int(.75*48000)),1800)*np.exp(-np.arange(int(.75*48000))/48000*5.5)*.30,M.I1s+.22,-7,-.1); fx('steam' if 'steam' in SF else 'fizz',M.I1s+.24,-9); fx('creakw',M.I1s+.24,-10); fx('boing_0',M.I1s+.26,-17); fx('water_2',M.I1s+.10,-9,.3); fx('peep',M.I1s+.02,-13,.4); fx('peep',M.I1s+.24,-13,.4); fx('door_12',M.I1s+.50,-9,-.4); amb('engine',M.I1,M.I1c,-20); amb('hum',M.I1b,M.I2-.62,-17)
# ---- the hose goes on, locks, and gulps
C1_=cut_('e_couple',.88,1.35,3.5,.1); C2_=cut_('e_couple',2.80,3.6,1.5,.2); fx('swish_3',M.I1b-.04,-8); P(C1_,M.I1b+.10,-3); fx('metal_2',M.I1b+.20,-5); fx('knock',M.I1b+.21,-7); P(C2_,M.I1b+.08,0); fx('creakw',M.I1b+.30,-12); fx('lock',M.I1b+.36,-6)
GG=R('e_sludge')*2.6; gl_=lambda a,d=.52:fade(np.tanh(GG[int(a*48000):int((a+d)*48000)]*1.3),.006,.12)
for i,(t,k) in enumerate(((M.I1b+.50,5.35),(M.I1b+.86,5.95),(M.I1b+1.20,6.55))): P(gl_(k),t,-1-i*.5,(-.3,.1,.4)[i]); P(sub(.25,58),t+.05,-13); fx('gulp',t+.04,-11)
amb('fly' if 'fly' in SF else 'wings',M.I1b+.4,M.I1c,-24); fx('eek3',M.I1b+.9,-26,.5)
# ---- it is not honey
fx('e_scratch',M.I1c-.04,-7); amb('wings',M.I1c,M.I1p,-17); fx('eek3',M.I1c+.5,-25,.5); t=w('i1','not')-.04; fx('e_punch',t,-7); fx('sadbone',t+.12,-9); fx('hit_0',t,-9)
# ---- through the sight glass: glug, glug, glug, clink
fx('whooshl',M.I1p-.14,-6); fx('water_1',M.I1p,-9); amb('water',M.I1p,M.I2,-15); CK=M.I2-.62
for i,(d,k) in enumerate(((.10,7.15),(.42,6.55),(.74,7.75))): P(gl_(k),M.I1p+d-.06,3,(-.4,0,.4)[i]); P(sub(.3,52+i*8),M.I1p+d,-9); fx('gulp',M.I1p+d,-8); fx('pop',M.I1p+d-.02,-10)
P(rise(.9,140,420),M.I1p+.1,-15); fx('ring',CK,-3); fx('clink' if 'clink' in SF else 'glass_1',CK-.01,-2); fx('e_shing',CK,-6); fx('shimmer_0',CK+.03,-8); fx('gasp_0',CK+.10,-13); fx('e_punch',M.I2-.48,-6); fx('heartbeat_0',M.I2-.40,-3)
# ---- one man, one glove
fx('braam' if 'braam' in SF else 'low',M.I2-.05,-4); fx('subdrop',M.I2,-5); fx('whooshl',M.I2-.2,-7); 
for i in range(4): fx('footstep_%d'%i,M.I2+.08+i*.25,-3); fx('low',M.I2+.08+i*.25,-15)
fx('e_punch',M.I2b-.02,-8); g=R('e_glove'); P(g,w('i2','glove')+.02-float(np.argmax(np.abs(g)))/S,3); fx('e_punch',w('i2','glove')+.02,-7); t=w('i2','long')
for i in range(6): fx('boing_%d'%(i%4),t-.05+i*.08,-19+i)
fx('riser_0',M.I2b,-17); fx('creakw',M.I2b+.2,-11)
# ---- got it
fx('whoosh_4',M.I3-.12,-6); fx('e_plop',M.I3-.05,-5); fx('splash_0',M.I3,-12); t=w('i3','got'); fx('e_shing',t-.05,-4); fx('shimmer_0',t,-7); fx('chimel',t+.02,-7); fx('e_cheer',t+.02,-9); fx('harpup',t-.2,-10); fx('e_punch',t-.02,-8)
# ---- yes, but
fx('whoosh_1',M.J1-.12,-9); fx('heartbeat_0',M.J1+.05,-6); t=w('j1','yes'); fx('e_cheer',t-.02,-5); fx('cheer_0',t,-10); fx('pop',t-.03,-3); fx('confetti' if 'confetti' in SF else 'paper_1',t,-8); fx('e_punch',t-.03,-6); fx('gong_0',t,-15); fx('chimel',t+.05,-10); fx('happy',t+.25,-13)
fx('e_scratch',M.J1b-.05,-6); fx('squeak',M.J1b+.10,-8,.2); fx('uhoh',M.J1b+.18,-15); t=w('j1','washing'); fx('e_punch',t-.05,-7); fx('splash_0',t,-10); fx('bubble' if 'bubble' in SF else 'fizz',t+.1,-14)
fx('splash_1',M.J2-.18,-7); fx('fizz',M.J2-.2,-9); P(R('e_scrub')[:int((M.J3-M.J2)*S)],M.J2,2); amb('water',M.J2,END,-13); fx('squeak',M.J2+.35,-11,-.3); fx('squeak',M.J2+.7,-11,.3); fx('e_punch',M.J2b,-6); fx('squeak',M.J2b+.12,-7); fx('squeak',M.J2b+.30,-7,.3); fx('squeak',M.J2b+.48,-7,-.3); fx('e_shing',M.J2b+.15,-11)
fx('pop',M.J3+.08,-2); fx('gasp_0',M.J3+.12,-8); fx('slidewhist',M.J3+.10,-6); fx('swish_4',M.J3+.1,-9); fx('ring',M.J3+.12,-13); fx('e_scratch',M.J3+.0,-9); fx('riser_1',END-1.0,-22)
# ---- letters landing: a light tick for each word that slams in
for t in [w('c1','almost'),w('c1','no'),w('c1','flush'),w('e3','just'),w('f1','entire'),w('g1','until'),w('g2','takes'),w('i2','very'),w('j2','so')]: fx('swish_5',t-.10,-16); fx('tk',t,-13)
# effects step back while somebody speaks; everything stops for the breath before the drop, and for "So he waited"
t_=np.arange(X_['N'])/S; duck=np.ones(X_['N'])
for q in X_['J']['lines']: k={'a3':.62,'a0':.75,'e1':.52,'e2':.44,'e3':.42,'i1':.34,'i2':.44,'i3':.44,'j3':.62,'h3':.62,'c2':.5}.get(q['id'],.55); duck*=1-(1-k)*np.clip((t_-(q['start']-.10))/.10,0,1)*np.clip((q['end']+.12-t_)/.12,0,1)
land=1-.42*np.clip((t_-M.LD)/.10,0,1)*np.clip((M.I1+.05-t_)/.10,0,1); drop=1+.55*np.clip((t_-(M.OP-.03))/.01,0,1)*np.exp(-np.clip(t_-M.OP,0,9)*3.2)
hole=lambda a,b,d:1-d*np.clip((t_-a)/.02,0,1)*np.clip((b-t_)/.004,0,1)
hb=hole(M.OP-.20,M.OP-.045,.94); hh=hole(M.H1+.06,M.H1+.18,.95)*hole(M.I2-.12,M.I2-.03,.95)
X_['F']*=(duck*land*drop*hb*hh)[:,None]; X_['B']*=((.60+.40*duck)*hb*hh)[:,None]
def voice(q,x):
    x=hp(x,75); x=x+lp(x,170)*(.24 if q['who']=='nar' else .10)+hp(x,5200)*.13; m=np.abs(x).max(); x=np.tanh(x/m*1.5)*m/1.5*1.1     # warm, close, a little drive
    if q['id']=='a3': return conv(x,.7,.16,5200)          # heard from inside a steel bowl
    if q['id']=='j3': return conv(x,.5,.08,5000)
    if q['id'] in ('i3','j1'): return conv(x,.35,.03,4200)
    return x
for k,wd_ in (('B',1.6),('F',1.4)):                       # music and world wide, voices in the middle
    z=X_[k]; m_=(z[:,0]+z[:,1])/2; s_=(z[:,0]-z[:,1])/2; s_=s_-lp(s_,160); X_[k]=np.stack([m_+s_*wd_,m_-s_*wd_],1)
finish(voice,.60,.62)
