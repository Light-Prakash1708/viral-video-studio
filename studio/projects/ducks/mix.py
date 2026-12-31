# Sound for "The Perfect Lake": a cheerful flight, a cocked gun, an old newsreel, a storm of shots, one feather, a sparrow, letters, silence, one quack, and the colony alive again
import sys; sys.path.insert(0,'tools'); from fmix import *; import glob as _g
END=init('ducks'); SF=X_['SF']; X_['tail']=.012; X_['ceil']=.76; X_['carve']=.55
for p in ('cuba','autono','loo','tram'):
    for f in _g.glob(f'projects/{p}/sfx/*.wav'): SF.setdefault(os.path.basename(f)[:-4],f)
for f in _g.glob('projects/ducks/sfx/*.wav'): SF[os.path.basename(f)[:-4]]=f
for k in ('air','bell','boing','boom','cheer','click','coins','door','footstep','gasp','glass','gong','hit','impact','metal','paper','riser','shimmer','sparkle','splash','stamp','swish','sword','whoosh','wood','heartbeat','thunder','water','waves','wind'):
    for i,f in enumerate(sorted(_g.glob(f'audio/sfxlib/{k}/*.wav'))): SF[f'{k}_{i}']=f
SRC=open(X_['P']+'/scenes/parts/common.js').read(); SRC=SRC[SRC.index('const m = {};')+13:SRC.index('return m; })')]
class _M: pass
m=_M(); SR=48000; exec(SRC.replace('; ','\n').strip(' ;'),globals()); M=m
from functools import lru_cache
RD=lru_cache(None)(rd); R=lambda n:RD(SF[n]); P=lambda x,t,g,pan=0.:put(X_['F'],x,t,db(g),pan)
fade=lambda x,a=.004,b=.05:x*np.clip(np.arange(len(x))/SR/a,0,1)*np.clip((len(x)-np.arange(len(x)))/SR/b,0,1)
cut_=lambda n,a,b,k=1.,fo=.05,fi=.003:fade(np.tanh(R(n)[int(a*SR):int(b*SR)]*k),fi,fo)
nrm=lambda x,p=.5:x*(p/(np.abs(x).max()+1e-9))
shift=lambda x,k:np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
echo=lambda x,d=1.2,k=.3,damp=2600:conv(x,d,k,damp)
bed=lambda n,a,b,g,src=0.,fi=.25,fo=.35:P(fade(R(n)[int(src*SR):int((src+b-a+fo*.5)*SR)],fi,fo),a,g)
# ---- score. every entry begins on a strong beat of its own track
@lru_cache(None)
def onset(f):
    x=RD(M_DIR+f+'.mp3',1); H=512; n=len(x)//H; r=np.sqrt((x[:n*H].reshape(n,H)**2).mean(1)+1e-9); l=np.log(r); return np.maximum(0,l-np.concatenate([l[:4],l[:-4]])),H
import fmix as _f; M_DIR=_f.M if isinstance(_f.M,str) else '/root/media/musicdl/'
def bt(f,t,win=1.2):
    o,H=onset(f); a,b=int((t-win)*SR/H),int((t+win)*SR/H); a=max(0,a); return (a+int(np.argmax(o[a:b])))*H/SR-.035
def mu(f,src,a,b,lv=1.3,fi=.004,fo=.03): mus(f,max(0,bt(f,src)) if src>0 else 0,a,b,lv,fi,fo)
S0=bt('Inspired',12.0,1.5); mus('Inspired',S0,0,M.A2b-.06,1.40,.004,.02)
mu('Sneaky Snitch',.0,M.A2b+.30,M.B1-.10,1.05,.02,.10)
mu('Five Armies',32,M.B1b-.05,M.W1-.02,1.35,.02,.02); mu('Five Armies',116,M.W2-.05,M.W6,1.75,.003,.05); mu('Five Armies',124,M.W6,M.W8-.02,1.35,.03,.04)
mu('Touching Moments Two - Higher',12,M.B2+.10,M.C1-.10,1.15,.30,.40)
mus('Heartwarming',0,M.C1+.05,M.D1-.03,1.35,.05,.10); mu('River of Io',104,M.D1,M.D2+.02,1.60,.004,.25); mu('River of Io',12,M.D2+.02,M.D2c+.1,.95,.10,.60)
mu('Vadodora',8,M.E1,M.F1-.05,1.60,.003,.06); mu('Ascending the Vale',44,M.F1-.05,M.G1-.02,1.35,.08,.10)
mus('Inspired',S0-(END-M.G1),M.G1-.02,END,1.40,.02,.001)
# ---- quacks, cut from the recording
def tight(x,th=.16):
    i=int(np.argmax(np.abs(x)>th*np.abs(x).max())); return fade(x[max(0,i-int(.006*SR)):],.004,.03)
Q=lambda a,b,p=.55,k=1.:nrm(np.tanh(nrm(tight(shift(cut_('e_quack',a,b,1.4,.06),k)),1.)*2.2),p*1.5); QA,QB,QC,QD,QE=(0,.9),(2.45,3.10),(4.95,5.45),(7.20,7.75),(7.95,8.45)
SPL=cut_('e_landing',5.92,8.4,1.6,.8); FLY=nrm(R('e_flyby'),.6); FLK=cut_('e_flock',1.45,6.0,1.3,.6); HI=R('e_high'); CO=R('e_colony'); DA=R('e_dawn'); G1_=nrm(cut_('e_guns',0,1.2,1.5,.4),.8); G2_=nrm(cut_('e_guns',4.72,6.2,1.5,.4),.8); G3_=nrm(cut_('e_guns',8.47,9.9,1.5,.4),.8); CK=nrm(cut_('e_cock',0,.95,1.6,.3),.6); SH_=nrm(cut_('e_shells',0,1.3,1.4,.4),.55); JOL=R('v_jolly'); CHU=R('v_chuckle')
def ping(t,f,g=-14): tt=np.arange(int(.5*SR))/SR; P((np.sin(2*np.pi*f*tt)+.4*np.sin(4*np.pi*f*tt))*np.exp(-tt*9)*.4,t,g)
# ---- the hook
bed('e_high',0,M.A1d+.3,-9,2,.01,.3); fx('heartbeat_0',.01,-3); fx('subdrop',0,-9); P(nrm(shift(R('swish_3'),1.5),.4),.14,-10); fx('whooshl',.10,-6); fx('swish_5',.40,-9); fx('el_slam',w('a1','duck')-.05,-1); fx('hit_0',w('a1','duck')-.05,-5); fx('boing_0',w('a1','duck')+.02,-12); P(Q(*QA,.6),1.42,4)
for i in range(4): fx('wings',.30+i*.42,-13,(-1)**i*.4)
fx('cloth',M.A1b-.24,-6); fx('whoosh_1',M.A1b-.22,-5); P(FLY,M.A1b-.05,-4,.4); fx('wings',M.A1b+.10,-8,-.3); fx('wings',M.A1b+.45,-9,.3); P(Q(*QC,.4,1.12),M.A1b+.42,-11,.6); P(Q(*QB,.4,.9),M.A1b+.66,-13,-.6)
fx('whoosh_2',M.A1c-.14,-7); fx('paper_0',M.A1c-.02,-8); fx('e_punch',w('a1','siberia')-.05,-8); fx('ice',w('a1','siberia'),-14)
for i in range(9): fx('tk',M.A1c+.08+i*.16,-17)
fx('e_punch',w('a1','india')-.05,-5); fx('gong_0',w('a1','india'),-14); P(cut_('e_tabla',0,.9,1.2,.3),w('a1','india'),-4); fx('whooshl',M.A1d-.30,-5); fx('el_rush',M.A1d-.05,-9); bed('wind',M.A1d-.1,M.A1e+.4,-10); fx('wings',M.A1d+.2,-10,.4)
bed('e_colony',M.A1d+.2,M.A2b-.05,-5,6,.4,.05); fx('whooshs',M.A1e-.08,-9)
for i in range(5): fx('flap',M.A1e+.06+i*.085,-9,(-1)**i*.3)
P(SPL,M.LND-.05,0); fx('splash_0',M.LND,-5); fx('subdrop',M.LND,-12); P(Q(*QB,.5),M.LND+.22,-1)
for i in range(5): ping(w('a1','perfect')+.42+i*.075,(988,1109,1245,1480,1661)[i],-9)
fx('water',M.A2-.24,-8); fx('splash_0',M.A2-.02,-8,-.3); fx('whistle' if 0 else 'boing_1' if 'boing_1' in SF else 'boing_0',M.A2+.25,-20)
# ---- a small problem
fx('e_scratch',M.A2b-.16,2); fx('patter',M.A2b-.14,-5); fx('swish_4',M.A2b-.10,-6); fx('swish_6',M.A2b+.05,-10); P(CK,M.A2b+.20,2); fx('metal_1',M.A2b+.34,-9); fx('low',M.A2b,-10)
for i in range(8): fx(('metal_0','tk','el_cock')[i%3],M.A2c+.06+i*.055,-10+i*.4,(-1)**i*.7)
fx('e_punch',w('a2','problem')-.04,-1); fx('impact_0',w('a2','problem')-.04,-6); fx('uhoh',M.A2c+.36,-13); fx('gulp',M.A2c+.48,-3); fx('drip',M.A2c+.62,-9,.3)
fx('slidewhist',M.A3-.10,-13); fx('pop',M.A3+.10,-6); fx('patter',M.A3+.02,-9); fx('swish_2',M.A3-.06,-10); fx('birds',M.A3,-18)
fx('whoosh_4',M.A3b-.12,-6)
for i in range(13): P(shift(R('tk' if i%2 else 'el_cock'),1.0+.03*i)[:int(.25*SR)],M.A3b+.02+i*.022,-9,(-1)**i*.8)
P(CK,M.A3b+.24,1); P(CHU,M.A3b-.02,-4,-.4); P(Q(5.0,5.40,.6,1.18),M.A3b+.50,3); fx('low',M.A3b,-8)
# ---- 12 November 1938
fx('projector',M.B1-.30,-9); amb('projector',M.B1,M.W1,-17); bed('wind',M.B1-.1,M.B1c,-15); AR=R('e_army'); P(lp(fade(AR[int(8*SR):int(8*SR)+int((M.B1b-M.B1+.2)*SR)],.3,.2),2600),M.B1,-10)
for t in (w('b1','twelfth')-.04,w('b1','november')-.04,w('b1','nineteen')-.02): fx('e_stamp',t,-6); fx('stampbig',t,-13)
fx('crow' if 'crow' in SF else 'cooh',M.B1+1.2,-20,.6); fx('shutter',M.B1b-.10,-4); fx('metal_0',M.B1b-.02,-14); fx('squeak',M.B1b+.6,-20,.5); fx('ticks',M.B1b+.2,-19)
fx('shutter',M.B1f-.03,5); fx('el_pow',M.B1f,-1); fx('steam',M.B1f+.04,-15); fx('paper_1',M.B1f+.10,-10); fx('swish_1',M.B1c-.08,-8)
for i in range(13): fx(('metal_0','metal_1')[i%2],M.B1c+.02+i*.056,-13+i*.25,(-1)**i*.7); fx('tk',M.B1c+.04+i*.056,-11)
fx('impact_0',w('b1','guns')-.03,-5); fx('gong_0',w('b1','guns'),-13); fx('swell',M.W1-.7,-12)
# ---- the shoot
BU=nrm(cut_('e_bugle',.70,2.6,1.3,.5),.55); P(BU,M.W1-.02,-1); fx('subdrop',M.W2,-5); P(FLK,M.W2-.08,3); P(CO[int(4.6*SR):int(6.4*SR)],M.W2,-3); fx('splash_0',M.W2+.04,-9)
for i in range(4): fx('wings',M.W2+.02+i*.10,-7,(-1)**i*.7)
for i in range(7): P((G1_,G2_,G3_)[i%3],M.W3+.05+i*.055,-3+(i%2),(i-3)*.28)
fx('whooshl',M.W3-.10,-10); fx('e_cock' if 0 else 'el_cock',M.W4+.0,-4); t=M.W4+.10; P(G2_,t,4); fx('blastbig',t,-4); fx('boom_0',t,-3); fx('subdrop',t,-3); P(echo(G1_,2.2,.5),t+.02,-3)
fx('swish_3',M.W5-.05,-10); P(SH_,M.W5,0); P(shift(SH_,1.22),M.W5+.10,-4,.5); P(shift(SH_,.86),M.W5+.19,-5,-.5); P(echo(G3_,2.0,.6,1400),M.W5+.05,-9,.6)
fx('whoosh_3',M.W6-.10,-6); fx('heartbeat_0',M.W6+.05,0); fx('heartbeat_0',M.W6+.42,0); P(Q(*QE,.6,1.12),M.W6+.06,-1); P(Q(*QA,.6,1.2),M.W6+.34,-2,.2); fx('tinnitus',M.W6,-19)
for i in range(6): P(echo((G1_,G2_,G3_)[i%3],1.6,.5,1800),M.W6+i*.10,-9,(-1)**i*.8); fx('incoming' if 'incoming' in SF else 'swish_1',M.W6+.05+i*.11,-20,(-1)**i*.7)
fx('whooshl',M.W7-.05,-7)
for i in range(11): P(lp(echo((G1_,G2_,G3_)[i%3],1.4,.5,1200),1500),M.W7+i*.042,-7,(i-5)*.18)
fx('tickf',M.W3,-12); fx('ticks',M.W5,-15); fx('low',M.W8,-9)
P(lp(echo(G3_,3.0,.8,900),900),M.W8+.05,-10)
# ---- evening
fx('cloth',M.B2-.30,-8); fx('swish_7',M.B2-.22,-12); amb('crickets',M.B2,M.B2b,-20); bed('wind',M.B2-.2,M.B2b+.3,-17); fx('water',M.B2+.2,-20); fx('cooh',M.B2+.9,-19,.7); fx('drip',M.B2+1.1,-15,-.4)
fx('whoosh_4',M.B2b-.16,-9); fx('e_punch',M.B2b+.12,-8); T1=w('b2','seventy')+.40
for i in range(34): fx('blip2' if i%4==0 else 'tk',M.B2b+.2+i*(T1-M.B2b-.25)/34,-18+i*.14,(-1)**i*.4)
fx('riser_1',T1-2.4,-14); fx('impact_0',T1-.02,-2); fx('subdrop',T1-.02,-3); fx('gong_0',T1,-9); fx('boom_0',T1,-9)
fx('low',M.B2c,-14); fx('heartbeat_0',M.B2c+.18,-8); fx('drip',M.B2c+.3,-13,.4); fx('swish_1',M.B3-.05,-13)
for i in range(3): fx('metal_1',M.B3+.30+i*.12,-14+i,(-.3,0,.3)[i]); ping(M.B3+.32+i*.12,(1318,1568,1976)[i],-17)
P(JOL,w('b3','proud')+.30,-5); d=(M.B3c-M.B3b)/5; CH=R('e_chisel'); pk=[]
a_=np.abs(CH); k_=int(.02*SR); r_=np.sqrt(np.convolve(a_**2,np.ones(k_)/k_,'same')); i0=0
while i0<len(CH)-SR//2 and len(pk)<8:
    j=np.argmax(r_[i0:i0+int(.9*SR)])+i0; pk.append(j); i0=j+int(.35*SR)
for i in range(5): P(nrm(np.tanh(nrm(fade(CH[max(0,pk[i]-int(.012*SR)):pk[i]+int(.24*SR)],.001,.08),1.)*4),.8),M.B3b+i*d,3+i*.3); fx('hit_0',M.B3b+i*d,-7); fx('metal_0',M.B3b+i*d,-9); fx('slab',M.B3b+i*d,-7); P(echo(R('knock') if 'knock' in SF else R('wood_0'),.5,.3),M.B3b+i*d,-4); fx('stones_0' if 'stones_0' in SF else 'patter',M.B3b+i*d+.05,-19)
fx('whoosh_2',M.B3c-.12,-7); fx('gong_0',w('b3','pillar')-.02,-11); fx('stampbig',w('b3','pillar')-.03,-8); bed('wind',M.B3c-.1,M.C1,-14)
# ---- the same day
fx('whooshl',M.C1-.26,-6); fx('paper_1',M.C1+.02,-8); 
for i in range(3): fx('clockt',M.C1+.15+i*.5,-15)
P(nrm(cut_('chalk',0,.65,1.,.1),.4),M.C1+.60,-9); fx('birds',M.C1,-23); fx('swish_4',M.C1b-.20,-9); fx('e_click',M.C1b-.02,-6); fx('e_click',M.C1b+.14,-9); P(fade(DA[int(3*SR):int(3*SR)+int((M.C2-M.C1b)*SR)],.2,.3),M.C1b,-15); fx('e_punch',w('c1','salim')-.05,-9); fx('chimel',w('c1','salim'),-17)
fx('whooshs',M.C1c-.08,-10); P(FLY,M.C1c+.02,-7,-.4)
for i in range(6): fx('wings',M.C1c+.05+i*.10,-11,(-1)**i*.6)
P(Q(*QC,.4,1.05),M.C1c+.55,-11,.4); fx('pop',M.C1c+.62,-9); fx('shimmer_0',M.C1c+.6,-13)
# ---- the boy and the sparrow
fx('paper_2',M.C2-.28,-5); fx('swish_7',M.C2-.24,-9); P(fade(DA[int(8*SR):int(8*SR)+int((M.C2b+.75-M.C2)*SR)],.2,.02),M.C2,-14)
for i in range(4): fx('footstep_0',M.C2+.06+i*.238,-10,(-1)**i*.2)
T1=w('c2','shot')+.06; P(shift(R('peep') if 'peep' in SF else R('birds'),1.1)[:int(.5*SR)],M.C2b,-13,.3); P(nrm(cut_('e_sparrow',4.42,5.2,1.4,.3),.7),T1-.03,2); fx('pop',T1,-3); fx('hit_0',T1,-11); P(echo(R('pop'),1.6,.6),T1+.02,-9); fx('gasp_0',T1+.24,-8,-.3)
for i in range(3): fx('flap',T1+.10+i*.10,-17,.4)
fx('cloth',M.C2c-.30,-9); fx('low',M.C2c,-17); fx('heartbeat_0',M.C2c+.12,-6); fx('heartbeat_0',M.C2c+.85,-7); bed('wind',M.C2c-.2,M.C2e,-20)
fx('swell',M.C2d-.5,-12); fx('shimmer_0',w('c2','yellow')-.10,-6); fx('chimel',w('c2','yellow'),-9); fx('sparkle_0' if 'sparkle_0' in SF else 'shimmer_0',M.C2d+.5,-13)
fx('swish_2',M.C2e-.06,-8)
for i in range(3): fx('e_punch',M.C2e+.10+i*.16,-9); fx('boing_0',M.C2e+.26+i*.16,-15,(-.4,.4,0)[i]); P(shift(R('squeak'),1+.15*i),M.C2e+.30+i*.16,-14)
fx('uhoh',M.C2e+.62,-12); fx('door_0',M.C2f-.06,-8); fx('swell',M.C2f-.2,-13); fx('creakw',M.C2f+.1,-14)
rng=np.random.default_rng(4)
for i in range(18): fx(('wood_0','wood_1')[i%2] if 'wood_1' in SF else 'wood_0',M.C2f+.14+i*.072,-13+rng.uniform(-2,2),rng.uniform(-.7,.7)); fx('tk',M.C2f+.17+i*.072,-17)
P(echo(R('shimmer_0'),2.0,.5),M.C2f+.4,-14); fx('paper_3',M.C2g-.24,-6)
for i in range(6): fx('footstep_0',M.C2g+.05+i*.227,-9,(-1)**i*.25)
for i in range(2): t=M.C2g+(M.D1-M.C2g)*(.27,.54)[i]; fx('swish_%d'%(2+i),t-.05,-10); fx('chimel',t,-16)
# ---- the Birdman and his letters
for i in range(7): fx('wings',M.D1-.32+i*.13,-6,(-1)**i*.7)
P(FLK[:int(2.4*SR)],M.D1-.35,-4); P(CO[int(5*SR):int(5*SR)+int((M.D1b-M.D1)*SR)],M.D1,-9); fx('impact_0',w('d1','birdman')-.04,-7); fx('cheer_0',w('d1','birdman')+.1,-17); fx('gong_0',w('d1','birdman'),-17)
fx('cloth',M.D1b-.28,-7); fx('whoosh_1',M.D1b-.24,-8); WR=nrm(R('e_letters')[int(.2*SR):int(1.5*SR)],.35); P(fade(WR,.05,.1),M.D1b+.06,-3); P(nrm(cut_('chalk',.2,.9,1.,.1),.25),M.D1b+.1,-14); P(Q(*QC,.3,1.25),M.D1b+.75,-15,.5)
fx('paper_2',M.D1c-.26,-6); fx('whoosh_3',M.D1c-.20,-8); fx('metal_0',M.D1c+.06,-13)
for i in range(13): fx('flap',M.D1c+.02+i*.066,-8,(-1)**i*.6); fx('paper_%d'%(i%4),M.D1c+.02+i*.066,-17,(-1)**i*.5)
fx('swish_5',M.D1d-.07,-8); fx('gasp_0',M.D1d+.22,-12)
for i in range(14): fx('paper_%d'%(i%4),M.D1d+.02+i*.045,-10,(-1)**i*.5); fx('slab',M.D1d+.04+i*.045,-20)
P(nrm(cut_('e_letters',7.45,8.2,1.3,.2),.6),M.D1d+.52,-3)
for i in range(9): fx('flap',M.D1e-.30+i*.075,-9,(-1)**i*.7)
fx('swell',M.D1e-.1,-9); fx('shimmer_0',M.D1e+.35,-7); fx('chimel',w('d1','lake')-.05,-9); fx('impact_0',w('d1','lake')-.03,-9); P(Q(*QB,.35),M.D1e+1.0,-13)
# ---- 1972, and the quiet
fx('whooshl',M.D2-.22,-9)
for i in range(16): fx('flap',M.D2+.10+i*.058,-10); fx('tk',M.D2+.12+i*.058,-11)
fx('e_stamp',M.D2+1.04,4); fx('stampbig',M.D2+1.04,-3); fx('gong_0',M.D2+1.05,-13); fx('swish_1',M.D2b-.06,-9); fx('creakw',M.D2b+.15,-6); fx('creakw',M.D2b+.42,-9,.4)
fx('door_0',M.D2b+.84,0); fx('slabl',M.D2b+.85,-4); fx('subdrop',M.D2b+.85,-8); fx('metal_1',M.D2b+1.02,-8); P(CK,M.D2b+1.13,1); fx('e_jail',M.D2b+1.15,-9)
fx('swish_7',M.D2c-.35,-14); bed('wind',M.D2c-.2,M.E1-.1,-21); amb('crickets',M.D2c,M.E1-.15,-27); fx('water',M.D2c+.1,-19); fx('drip',M.D2c+.7,-12,-.4); fx('drip',M.D2c+1.5,-13,.3)
P(fade(lp(R('el_buzz')[:int(.9*SR)],3800),.25,.08),M.D2c+.02,-19,.6); fx('tk',M.D2c+.86,-20,.5); fx('drip',M.D2d+.10,-10); fx('squeak',M.D2d+.34,-19); fx('squeak',M.D2d+.50,-19); P(Q(2.45,3.10,.6),M.D2d+.68,1)
# ---- alive
fx('swell',M.E1-.40,-16); fx('impact_0',M.E1,-4); P(R('e_cheer')[:int(2*SR)],M.E1,-16); P(CO[int(4.55*SR):int(8.6*SR)],M.E1-.04,1); P(fade(DA[int(9*SR):int(9*SR)+int((M.F1-M.E1)*SR)],.05,.5),M.E1,-13); P(FLK[:int(2*SR)],M.E1,-6)
d=(M.E1c-M.E1b)/8
for i in range(8):
    t=M.E1b+i*d; fx('swish_%d'%(1+i%7),t-.05,-8,(-1)**i*.5); fx('e_punch',t+.01,-10); P(nrm(shift(CO[int((4.7+i*.31)*SR):int((5.0+i*.31)*SR)],(1.25,1.7,.75,1.05,.8,1.4,.9,1.1)[i]),.55),t+.05,-7,(-1)**i*.4)
for i in range(22): fx('tk',M.E1b+.05+i*.075,-16)
fx('kaching',M.E1b+6*d,-12); fx('hit_0',M.E1b+6*d,-7)
fx('swish_7',M.E1c-.18,-10); fx('cloth',M.E1c+.02,-5); fx('cloth',M.E1c+.30,-6); fx('wings',M.E1c+.10,-6); fx('wings',M.E1c+.38,-7); fx('patter',M.E1c+.52,-9); fx('footstep_0',M.E1c+.54,-7)
fx('water',M.E1d-.22,-8); fx('splash_0',M.E1d,-10); fx('riser_0',M.E1e-1.3,-13)
for i in range(6): fx('tickf',M.E1d+.12+i*.17,-15)
fx('e_scratch',M.E1e-.08,-5); fx('whistle',M.E1e+.02,5); fx('e_stamp',w('e1','single')-.04,0); fx('hit_0',M.E1e+.12,-5); fx('squeak',M.E1e+.3,-13,.5); P(Q(*QD,.6),w('e1','feather')+.34,5)
RK=R('e_rickshaw'); P(fade(RK[int(3*SR):int(3*SR)+int((M.E2b-M.E2+.1)*SR)],.05,.1),M.E2,0); P(nrm(cut_('e_rickshaw',8.70,9.6,1.6,.3),.6),M.E2-.02,-2); P(nrm(cut_('e_rickshaw',8.70,9.6,1.6,.3),.6),M.E2+.50,-6,.3); fx('whooshl',M.E2-.10,-8); fx('pop',w('e2','sir')-.03,-9); fx('pop',w('e2','sir',1)-.03,-7)
fx('whoosh_1',M.E2b-.10,-7); fx('e_punch',w('e2','stork')-.04,-6); fx('cheer_0',w('e2','stork')+.05,-13); fx('shimmer_0',M.E2b+.05,-13); fx('swish_3',M.E2b+.66,-9)
for i in range(6): fx('shutter',M.E2b+.21+i*.24,-6-(i%2)*2,(-1)**i*.6)
for i in range(9): P(shift(R('wood_0'),1.7)[:int(.05*SR)],M.E2b+1.06+i*.055,-11)
# ---- the pillar
fx('patter',M.F1-.28,-8); fx('swish_6',M.F1-.26,-8); fx('gong_0',w('f1','pillar')-.02,-12); P(fade(DA[int(20*SR):int(20*SR)+int((M.G1-M.F1)*SR)],.3,.6),M.F1,-14); fx('cooq',M.F1+.6,-15,-.4); P(Q(*QC,.4,.95),M.F1+1.05,-2)
fx('whoosh_2',M.F1b-.12,-8); fx('stampbig',w('f1','record')-.05,-9); fx('shimmer_0',M.F1b+.15,-15); fx('squeak',M.F1b+.5,-22)
fx('swell',M.F1c-.35,-12); amb('crickets',M.F1c+.1,M.G1-.1,-21); P(HI[int(11*SR):int(13.2*SR)]*np.linspace(1,.2,int(2.2*SR)),M.F1c+.05,-9,.4); fx('water',M.F1c+.3,-20); fx('low',M.F1c,-19)
# ---- home
for i in range(8): fx('wings',M.G1-.32+i*.11,-6,(-1)**i*.7)
P(FLK[:int(2.0*SR)],M.G1-.35,-5); bed('e_high',M.G1-.1,END+.1,-9,9,.1,.05); P(Q(*QA,.45),M.G1+.45,1); fx('el_rush',M.G1b-.12,-12); fx('whooshs',M.G1b-.08,-10)
for i in range(5): fx('flap',M.G1b+.06+i*.085,-9,(-1)**i*.3)
P(SPL[:int(1.6*SR)],M.G1b+.47,-1); fx('splash_0',M.G1b+.52,-7); fx('water',M.G1c-.2,-8); fx('el_slam',w('g1','welcome')-.05,-8); fx('el_slam',w('g1','back')-.05,-6); P(Q(*QB,.6),M.G1c+.04,3)
ping(w('g1','back')+.02,1318,-14); ping(w('g1','back')+.10,1760,-14); fx('whooshl',END-.62,-7); fx('riser_0',END-2.2,-16)
# ---- room for the words; a held breath before the big beats
t_=np.arange(X_['N'])/SR; duck=np.ones(X_['N'])
for q in X_['J']['lines']: k={'a1':.72,'b2':.5,'c2':.62,'d1':.60,'d2':.62,'e1':.62,'e2':.48,'g1':.68}.get(q['id'],.55); duck*=1-(1-k)*np.clip((t_-(q['start']-.10))/.10,0,1)*np.clip((q['end']+.12-t_)/.12,0,1)
hole=lambda a,b,d:1-d*np.clip((t_-a)/.02,0,1)*np.clip((b-t_)/.004,0,1)
hh=hole(M.A2b-.03,M.A2b+.16,.35)*hole(M.W2-.10,M.W2-.02,.9)*hole(M.W4+.03,M.W4+.095,.95)*hole(M.E1-.12,M.E1-.01,.9); shoot=1-.34*np.clip((t_-M.W2)/.05,0,1)*np.clip((M.W8+.1-t_)/.3,0,1); hh=hh*shoot; X_['F']*=(duck*hh)[:,None]; X_['B']*=((.60+.40*duck)*hh)[:,None]
def voice(q,x):
    x=hp(x,75); x=x+lp(x,170)*(.22 if q['who']=='nar' else .10)+hp(x,5200)*.13; mx=np.abs(x).max(); x=np.tanh(x/mx*1.5)*mx/1.5*1.1
    if q['who']=='off': return conv(x,1.3,.16,3600)      # across the water
    if q['who']=='gui': return conv(x,.5,.08,4200)
    if q['id']=='b1': return conv(x,.8,.06,3000)
    return x
for k,wd_ in (('B',1.6),('F',1.4)):
    z=X_[k]; m_=(z[:,0]+z[:,1])/2; s_=(z[:,0]-z[:,1])/2; s_=s_-lp(s_,160); X_[k]=np.stack([m_+s_*wd_,m_-s_*wd_],1)
finish(voice,.70,.68)
