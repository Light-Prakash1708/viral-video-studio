# Sound for "Four Tigers. Six Bullets.": growls, lead on marble, a gun that fires at you, a royal procession, an uneasy elephant, six shots, paint, a reed pen, gold rain, a mint, a furnace, a rolling coin
import sys; sys.path.insert(0,'tools'); from fmix import *; import glob as _g
END=init('nur'); SF=X_['SF']; X_['tail']=.012; X_['ceil']=.78; X_['carve']=.55
for p in ('cuba','autono','loo','tram','ducks'):
    for f in _g.glob(f'projects/{p}/sfx/*.wav'): SF.setdefault(os.path.basename(f)[:-4],f)
for f in _g.glob('projects/nur/sfx/*.wav'): SF[os.path.basename(f)[:-4]]=f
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
D_=R('e_drums'); LP=11.45; DL=lambda a,b,g,src=0.,fo=.03: P(fade(np.concatenate([D_[int(src*SR):int(LP*SR)],D_[:int(LP*SR)]])[:int((b-a+fo*.5)*SR)],.003,fo),a,g)
DL(0,M.A4+.02,2); DL(M.G1b-.02,END,1,LP-(END-M.G1b+.02),.001)
mu('Clash Defiant',98,M.A4,M.B1+.05,1.75,.003,.10)
mu('Jalandhar',14,M.B1,M.B2c-.02,1.45,.05,.05); mu('Jalandhar',40,M.B3+.02,M.C1-.02,1.25,.02,.25)
mus('Volatile Reaction',max(0,12.0),M.C1-.05,M.C1c,1.25,.10,.05); mus('Volatile Reaction',12.0+(M.C1c-M.C1+.05),M.C1c,M.C2-.05,1.45,.05,.05)
mu('Volatile Reaction',29,M.C2-.05,M.C5-.02,1.55,.01,.06)
mu('Vadodora Chill Mix',36,M.C5,M.D1-.06,1.65,.004,.15)
mu('Eastern Thought',47,M.D1-.05,M.D3-.03,1.30,.15,.20)
mu('Vadodora Chill Mix',100,M.D3,M.E1b,1.55,.01,.05); mu('Jalandhar',88,M.E1b,M.E2-.02,1.35,.05,.05); mu('Vadodora Chill Mix',84,M.E2,M.F1-.06,1.65,.004,.12)
mus('Mystic Force',max(0,bt('Mystic Force',64)-(M.F1c-M.F1)),M.F1+.05,M.F1d,1.45,.20,.10); mu('Impact Prelude',97,M.F1d,M.F2-.02,1.70,.01,.04)
mu('Marty Gots a Plan',40,M.F2,M.F2b,1.55,.004,.08); mu('Tabuk',60,M.F2b,M.G1b+.10,1.30,.10,.30)
# ---- made from the recordings
ROAR=nrm(cut_('e_roar',0,1.35,1.5,.4),.8); GR1=nrm(cut_('e_stalk',.2,2.1,1.4,.4),.6); GR2=nrm(cut_('e_stalk',8.7,9.35,1.4,.2),.6); GR3=nrm(cut_('e_stalk',5.2,6.9,1.4,.4),.5)
def shots(n,L=.95):
    x=R(n); k=int(.01*SR); r=np.sqrt(np.convolve(x**2,np.ones(k)/k,'same')); O=[]; i=0
    while i<len(x)-SR//4 and len(O)<14:
        j=i+int(np.argmax(r[i:i+int(1.0*SR)]>.30*r.max()));
        if r[j]<=.30*r.max(): i+=int(1.0*SR); continue
        O.append(fade(x[max(0,j-int(.006*SR)):j+int(L*SR)],.001,.3)); i=j+int(.8*SR)
    return O
MS=shots('e_musket',1.5); MN=shots('e_mint',.8); print('shots',len(MS),'strikes',len(MN))
TR=nrm(cut_('e_elephant',7.6,9.7,1.4,.4),.7); RUM=nrm(cut_('e_elephant',0,3.4,1.2,.4),.5); BEL=nrm(cut_('e_elephant',11.0,12.6,1.2,.3),.4)
def paint(k): x=R('e_paint'); return x
RW=lambda n:RD('projects/nur/el/sfx/'+n+'.mp3'); an=lambda n,a,b,p=.75,k=1.5,fo=.25,fi=.02:nrm(fade(np.tanh(nrm(RW(n)[int(a*SR):int(b*SR)],1.)*k),fi,fo),p)
SNA=an('snarl',0,1.5,.9,1.7,.5,.002); SNL=an('snarl',0,.72,.9,1.9,.18,.002); G4=[an('four',.45,2.5),an('four',4.0,6.6),an('four',8.9,11.3,.75,2.4),an('four',13.1,14.7)]; HUF=an('prowl',10.4,13.4,.7,1.6,.5); PRW=an('prowl',2.6,6.6,.6,2.2,.5,.2); PAW=an('prowl',6.4,9.4,.6,2.0,.4,.1)
CHG=an('charge',4.45,7.0,.95,1.7,.35,.05); GAL=an('charge',1.2,5.4,.7,2.4,.3,.05); TRU=an('trumpet',.42,2.35,.95,1.7,.25,.01); TRL=an('trumpet',.42,4.4,.9,1.6,.6,.01); SN1=an('sniff',.35,.95,.7,2.2,.12); SN2=an('sniff',1.65,2.4,.7,2.2,.12); SN3=an('sniff',3.6,4.2,.7,2.2,.12); BLO=an('sniff',4.95,7.1,.8,1.8,.4)
_t=RW('tread'); _k=int(.02*SR); _r=np.sqrt(np.convolve(_t**2,np.ones(_k)/_k,'same')); STP=[]; _i=0
while _i<len(_t)-SR and len(STP)<10:
    _j=_i+int(np.argmax(_r[_i:_i+int(1.1*SR)])); STP.append(nrm(fade(np.tanh(nrm(_t[max(0,_j-int(.03*SR)):_j+int(.55*SR)],1.)*2.2),.002,.2),.9)); _i=_j+int(.6*SR)
def step(t,g=0.,i=0,pan=0.): P(STP[i%len(STP)],t,g,pan); P(shift(R('slabl') if 'slabl' in SF else _f.MADE['slabl'],.62),t,g-5,pan); fx('subdrop',t,g-12)
far=lambda x,c=1500,d=2.2,k=.5:echo(lp(x,c),d,k,c)
PT=nrm(cut_('e_paint',0,2.4,1.3,.5),.75); LD=R('e_load'); LQ=[nrm(fade(LD[int(a*SR):int(b*SR)],.002,.06),.55) for a,b in ((0,.22),(.45,.75),(.95,1.2),(1.70,2.0))]
def ping(t,f,g=-14): tt=np.arange(int(.5*SR))/SR; P((np.sin(2*np.pi*f*tt)+.4*np.sin(4*np.pi*f*tt))*np.exp(-tt*9)*.4,t,g)
def ring(f=2100,d=1.1,g=.35): tt=np.arange(int(d*SR))/SR; return g*sum(np.sin(2*np.pi*f*q*tt)*np.exp(-tt*(4+3*i))/(i+1) for i,q in enumerate((1,1.51,2.27,3.2)))
def lead(t,g=0.,k=1.,pan=0.): # a heavy ball lands on marble
    P(shift(R('slabl') if 'slabl' in SF else _f.MADE['slabl'],k),t,g,pan); P(nrm(shift(R('hit_0'),k),.7),t,g-3,pan); P(nrm(shift(R('stones_0') if 'stones_0' in SF else R('patter'),1.1*k),.5),t+.02,g-9,pan); P(ring(900*k,.7,.22),t,g-9,pan); P(nrm(cut_('glass_0',0,.5,1.4,.2),.5),t+.005,g-12,pan)
# the gun itself: recorded musket fire, near crack, body, and the long answer of the forest
_g=RW('gunbig'); GUN=nrm(fade(np.tanh(_g[int(.112*SR):int(4.2*SR)]*1.25),.0005,1.6),.98); _g=RW('gun4'); GN2=nrm(fade(np.tanh(_g[int(5.944*SR):int(7.5*SR)]*1.2),.0005,.7),.95)
_g=RW('cock'); CLK=nrm(fade(_g[int(.455*SR):int(.80*SR)],.003,.12),.9); HIS=nrm(fade(hp(_g[int(.66*SR):int(1.72*SR)],600),.08,.2),.35); _g=RW('ballfly'); ZIP=nrm(fade(_g[int(.46*SR):int(.62*SR)],.001,.05),.9); WHR=nrm(fade(_g[int(.88*SR):int(2.15*SR)],.02,.3),.9)
def _crk(x): # only the sharp edge of the shot: everything under 700 Hz waits for the boom
    y=hp(hp(x[:int(.075*SR)],700),700); y=y+hp(y,2200)*1.3; return nrm(fade(np.tanh(nrm(y,1.)*2.6),.0003,.035),.98)
_g=RW('gun4'); _b=RW('gunbig'); CRK=[_crk(_g[int(5.9455*SR):]),_crk(_b[int(.1185*SR):]),_crk(nrm(MS[0],1.)[int(.004*SR):])]
_n=np.clip((np.arange(len(GUN))/SR-.045)/.02,0,1); GUN=nrm(hp(GUN,600)*(1-_n)+GUN*_n,.98)
def shot(t,g=0.,i=0,pan=0.,far_=0):
    for j,k in ((0,7),(1,5),(2,3)): P(CRK[(i+j)%3],t+.0008*j,g+k,(pan*.5,-.35,.35)[j])
    v=(1.0,.93,1.06,.88)[i%4]
    P(CLK,t-.115,g-7,pan); P(shift(GUN,v),t,g+4,pan*.6); P(shift(GN2,2-v),t+.058,g-3,pan); P(nrm(MS[i%len(MS)],.95),t+.060,g-6,-pan*.5); fx('blastbig',t+.055,g-9,pan); fx('boom_0',t+.055,g-6); fx('subdrop',t+.050,g-3)
    P(far(GN2,1700,2.2,.5),t+.21,g-8,-.6 if pan>=0 else .6); P(far(GN2,1000,2.6,.55),t+.46,g-12,.7 if pan>=0 else -.7)
def ballfly(t,d,g=-6,pan=0.):
    P(ZIP,t,g+1,pan); y=WHR[:int(max(.2,d)*SR)]; P(fade(y,.01,min(.12,d*.4)),t+.02,g+3,pan)
    x=shift(R('el_rush'),.62); P(nrm(fade(x[:int(d*SR)],.02,.06),.6),t,g,pan); tt=np.arange(int(d*SR))/SR; u=tt/d; P(np.sin(2*np.pi*np.cumsum(260-120*u)/SR)*(.5+.5*np.sin(2*np.pi*31*tt))*np.sin(np.pi*u)**.6*.25,t,g-3,-pan)
def strike(t,i,g=0.): # the hit, then paint, then a page slams on the wall
    t+=.0; fx('e_punch',t,g+1); fx('hit_0',t,g-1); fx('impact_0',t,g-3); fx('subdrop',t,g-3); P(PT,t+.075,g+2,(-.3,.3,-.2,.2)[i]); fx('splash_0',t+.085,g-8); fx('stampbig',t+.31,g-2); fx('slab',t+.31,g-5); fx('paper_%d'%(i%4),t+.29,g-6); fx('gong_0',t+.31,g-12); ping(t+.36,(784,880,988,1175)[i],-12); ping(t+.43,(1175,1319,1480,1760)[i],-13)
# ---- the hook
P(G4[1],0,5); P(GR1,0,-2); fx('heartbeat_0',.02,-6); fx('whooshs',.06,-9)
for i in range(4): fx('swish_%d'%(1+i),.18+i*.11,-9,(-1)**i*.7); fx('impact_0',.36+i*.11,-11,(-1)**i*.5); fx('tk',.40+i*.11,-9)
P(SNA,w('a1','tigers')+.10,5); P(ROAR,w('a1','tigers')+.16,1); P(shift(ROAR,.82),w('a1','tigers')+.20,-5,.5); fx('el_slam',w('a1','four')-.02,-6)
fx('cloth',M.A2-.18,-6); fx('swish_6',M.A2-.14,-7); fx('whooshs',M.DR1-.22,-6)
lead(M.DR1,7,.72); fx('el_slam',M.DR1,5); fx('boom_0',M.DR1,1); fx('subdrop',M.DR1,3); P(nrm(MS[2],.9),M.DR1,-5); fx('ice' if 'ice' in SF else 'glass_0',M.DR1+.02,-9)
for i in range(5): lead(M.DR2+i*.08,0+i*.6,(1.0,1.08,.92,1.15,.82)[i],(-.6,.6,-.4,.4,0)[i])
fx('metal_1',M.DR6+.10,-9); P(echo(ring(1320,1.0,.3),1.4,.5),M.DR6+.04,-8); fx('riser_0' if 'riser_0' in SF else 'rise',M.A3-1.6,-14); fx('whooshl',M.A3-.42,-3); fx('el_rush',M.A3-.24,-6)
fx('low',M.A3,-4); fx('heartbeat_0',M.A3+.10,1); fx('heartbeat_0',M.A3+.62,2); fx('steam',M.A3+.05,-12); fx('metal_0',M.A3+.06,-9); P(CLK,M.A3+.28,4); P(HIS,M.A3+.40,-2); fx('riser_1' if 'riser_1' in SF else 'rise',M.A3b-2.2,-11); fx('steam',M.A3b-.36,-4); fx('tickf',M.A3b-.6,-14)
shot(M.A3b,5,0); fx('blastbig',M.A3b+.055,-4); ballfly(M.A3b+.10,.36,-3); fx('whooshl',M.A4-.30,-5)
fx('impact_0',M.A4,-1); fx('gong_0',M.A4,-4); P(PT,M.A4+.02,0); fx('swell',M.A4-.4,-9); fx('el_slam',w('a1','empress')-.06,0); fx('subdrop',w('a1','empress')-.06,-7); P(shift(SNA,.92),M.A4+.05,2,-.45); P(shift(ROAR,.9),M.A4+.05,-7,-.5); fx('shimmer_0',w('a1','empress')+.1,-9)
# ---- 1617
fx('paper_0',M.B1-.26,-4); fx('swish_7',M.B1-.22,-7); P(fade(R('e_forest')[int(1.2*SR):int(1.2*SR)+int((M.B1b-M.B1)*SR)],.05,.2),M.B1,-7); fx('water',M.B1+.1,-15); fx('stampbig',w('b1','sixteen')-.04,-8); fx('gong_0',w('b1','sixteen'),-14); fx('birds',M.B1+.2,-17); P(BEL,M.B1+.3,-9,-.4); P(far(TRU),M.B1+.42,-5,.5)
for i in range(3): step(M.B1+.15+i*.45,-13,i,(-.4,0,.4)[i])
fx('cloth',M.B1b-.24,-3); fx('whoosh_1',M.B1b-.2,-8); P(RUM,M.B1b,-1);
for i in range(5): step(M.B1b+.18+i*.44,-3-i*.8,i+3,(-1)**i*.35)
P(far(TRU,2600,1.6,.4),M.B1b+1.35,-2,-.4); P(BEL,M.B1b+.2,-4,.4); P(BEL,M.B1b+1.5,-7,-.4)
for i in range(7): fx('slab',M.B1b+.12+i*.36,-15+(i%2)*2,(-1)**i*.4); fx('footstep_0',M.B1b+.2+i*.27,-16,(-1)**i*.6)
fx('whoosh_2',M.B1c-.14,-7); P(BEL,M.B1c+.1,-7); step(M.B1c+.35,-9,1); step(M.B1c+.95,-10,2); fx('shimmer_0',w('b1','nur')-.05,-6); fx('el_slam',w('b1','nur')-.05,-8); fx('chimel',w('b1','nur'),-9); bed('wind',M.B1c,M.B2,-18)
# ---- four tigers
for i in range(5): fx('patter',M.B2-.25+i*.07,-9,(-1)**i*.6)
fx('swish_3',M.B2-.22,-8); P(PAW,M.B2+.02,-1,-.2); P(GR3,M.B2+.05,-4,-.3); amb('crickets',M.B2,M.B2b,-22)
for i,(a,q) in enumerate((('four',0),('tigers',.16),('step',.22),('the',0))): t=w('b2',a)+q-.03; fx('e_punch',t,-6,(-.6,-.2,.2,.6)[i]); fx('slabl',t,-9); P(G4[i],t+.02,(2,1,2,4)[i],(0,-.6,.6,.1)[i])
fx('whoosh_4',M.B2b-.12,-7); P(BEL,M.B2b+.1,-9); P(far(PRW,1800,1.,.3),M.B2b+.1,-9,.5); fx('metal_0',M.B2b+.62,-8); fx('cloth',M.B2b+.55,-10); fx('swish_1',M.B2b+.5,-12); fx('boing_0',M.B2b+1.0,-17,.4); fx('uhoh',M.B2b+1.05,-20,.4)
fx('whooshs',M.B2c-.16,-3); fx('el_slam',w('b2','herself')-.03,1); fx('subdrop',w('b2','herself')-.03,-4); fx('sword_0' if 'sword_0' in SF else 'metal_1',M.B2c+.02,-7); fx('heartbeat_0',M.B2c+.36,-1)
fx('cloth',M.B3-.2,-7); fx('swish_5',M.B3-.16,-9); fx('gong_0',M.B3+.02,-5); fx('stampbig',M.B3+.04,-5); fx('shimmer_0',M.B3+.1,-9); fx('chimel',M.B3+.12,-12)
# ---- impossible
for i in range(5): fx('patter',M.C1-.28+i*.07,-9,(-1)**i*.6)
bed('wind',M.C1,M.C2,-15); P(RUM,M.C1,0); P(PRW,M.C1+.05,1,-.6); P(G4[3],M.C1+.75,-1,.7); P(far(TRU,3200,1.4,.4),M.C1+1.05,-4);
for i in range(3): step(M.C1+.3+i*.55,-8,i,(-1)**i*.3)
T0=w('c1','impossible')-.06; fx('el_slam',T0,1); fx('boom_0',T0,-6); fx('subdrop',T0,-4); fx('gong_0',T0,-9)
fx('whooshs',M.C1b-.18,-5); fx('creakw',M.C1b,-3); fx('creakw',M.C1b+.62,-4,.5); fx('creakw',M.C1b+1.2,-6,-.5); P(BEL,M.C1b+.1,-3); P(BEL,M.C1b+.9,-5,.5); step(M.C1b+.18,-4,4,-.3); step(M.C1b+.88,-5,5,.3); fx('wood_0',M.C1b+.35,-9)
fx('swish_2',M.C1c-.1,-7); t=w('c1','elephant')+.16; step(t,5,0); step(t+.52,0,1); step(M.C1c+.08,-3,2); fx('slabl',t,0); fx('boom_0',t,-3); fx('subdrop',t,-4); fx('slabl',t+.52,-5); P(RUM,M.C1c,0)
fx('whoosh_3',M.C1d-.1,-8); fx('gulp',M.C1d+.15,-14); P(nrm(shift(R('steam'),1.6),.4),M.C1d+.1,-8); P(nrm(shift(R('steam'),1.8),.4),M.C1d+.45,-9,.4); P(SN1,M.C1d+.04,4); P(SN2,M.C1d+.36,4,.2); P(SN3,M.C1d+.70,4,-.2); P(HUF,M.C1d+.1,-5,-.7); fx('swell',M.C1d,-14)
fx('whooshs',M.C1e-.14,-6); P(BLO,M.C1e+.0,2); P(PRW,M.C1e+.1,-4,-.7); P(TRL,M.C1f-.05,8); P(TR,M.C1f+.02,0,.4); P(far(TRU,3600,2.4,.6),M.C1f+.10,-4); fx('boom_0',M.C1f,-6); step(M.C1f+.18,2,0,-.3); step(M.C1f+.62,2,1,.3); fx('creakw',M.C1f+.1,-3); fx('creakw',M.C1f+.55,-4,.5); P(BEL,M.C1f+.05,-2); fx('heartbeat_0',M.C1e+.1,0); fx('heartbeat_0',M.C1e+.48,1); fx('tinnitus',M.C1e,-22); fx('squeak',M.C1e+.1,-19)
# ---- one, two
fx('cloth',M.C2-.2,-10); fx('low',M.C2,-9); fx('heartbeat_0',M.C2+.16,-1); fx('heartbeat_0',M.C2+.72,0); fx('heartbeat_0',M.C2+1.22,1); P(PRW,M.C2+.05,1,-.35); P(PAW,M.C2+.6,-1,.1); P(HUF,M.C2+1.1,-3,.3); fx('metal_0',M.C2+.10,-11); P(CLK,M.SH1-.78,2,.2); P(HIS,M.SH1-.72,2,.2); fx('steam',M.SH1-.36,-7); fx('riser_1' if 'riser_1' in SF else 'rise',M.SH1-2.2,-14); bed('wind',M.C2,M.SH1,-20)
shot(M.SH1,3,0,.3); ballfly(M.BT1-.02,M.HT1-M.BT1,1); fx('tinnitus',M.BT1,-14); fx('heartbeat_0',M.BT1+.06,2)
for i in range(5): fx('tk',M.BT1+.08+i*.055,-9,(-1)**i*.5); fx('flap',M.BT1+.09+i*.055,-14)
P(SNL,M.HT1-.38,1,.2); strike(M.HT1,0,2)
fx('whoosh_1',M.C3-.12,-4); fx('paper_1',M.C3-.1,-6); P(SNA,M.C3+.08,2); P(GAL,M.C3,3)
for i in range(9): fx('slab',M.C3+.02+i*.26,-10,(-1)**i*.4); fx('patter',M.C3+.06+i*.26,-17)
P(G4[1],M.C3+.95,1,.3); fx('riser_0' if 'riser_0' in SF else 'rise',M.SH2-1.6,-13); fx('steam',M.SH2-.25,-8); P(CLK,M.SH2-.42,1)
shot(M.SH2,3,1); ballfly(M.BT2-.12,M.HT2-M.BT2+.12,2); fx('incoming' if 'incoming' in SF else 'whooshs',M.BT2,-7); P(SNL,M.HT2-.34,4); P(shift(ROAR,1.05),M.HT2-.24,-2); strike(M.HT2,1,2)
# ---- the last two
fx('whoosh_2',M.C4-.12,-4); fx('paper_2',M.C4-.1,-6); P(CHG,max(M.C4-.05,M.W1-1.95),5); P(ROAR,M.C4+.02,-3,-.5); P(shift(SNA,.86),M.C4+.55,-1,.5); step(M.C4+.2,-8,2); fx('low',M.C4,-6)
for i in range(8): fx('slab',M.C4+.05+i*.17,-9,(-1)**i*.5)
fx('swish_4',M.W1-.03,-7); P(LQ[0],M.W1+.02,2,-.6); P(LQ[1],M.W1+.12,0,-.6); fx('patter',M.W1+.05,-9,-.6); fx('swish_5',M.W1+.10,-10); P(ring(1700,.4,.4),M.W1+.32,-2); fx('metal_0',M.W1+.32,-3); fx('metal_1',M.W1+.27,-6,.6); P(LQ[3],M.W1+.36,2,.6); fx('wood_0',M.W1+.40,-6,.6)
fx('steam',M.W2,-5); fx('el_buzz',M.W2,-16); fx('riser_1' if 'riser_1' in SF else 'rise',M.W2-1.9,-12); P(CLK,M.W2+.24,4,-.3); P(HIS,M.W2+.30,2); fx('metal_0',M.W2+.30,-2); fx('steam',M.W2+.32,0)
shot(M.SH3,2,2,-.3); ballfly(M.SH3+.05,.32,-1); shot(M.SH4,2,0,.4); P(shift(SNL,1.08),M.HT3-.36,3); strike(M.HT3,2,2)
shot(M.SH5,2,1,-.2); P(shift(SNA,.85),M.SH5+.14,7); P(ROAR,M.SH5+.10,1); ballfly(M.SH6,M.HT4-M.SH6,2); shot(M.SH6-.02,-4,2); strike(M.HT4,3,4); fx('gong_0',M.HT4+.08,-4)
# ---- not one miss
fx('whooshl',M.C5-.4,-7); fx('steam',M.C5+.1,-9)
for i in range(4): fx('paper_%d'%i,M.C5+.06+i*.09,-6,(-1)**i*.5); fx('stampbig',M.C5+.18+i*.09,-9,(-1)**i*.5); ping(M.C5+.20+i*.09,(784,988,1175,1568)[i],-11)
fx('el_slam',w('c5','six')-.04,-4); fx('gasp_0',M.C5b+.02,-3); P(fade(R('e_court')[int(.35*SR):int(.35*SR)+int((M.D1-M.C5b+.3)*SR)],.02,.4),M.C5b+.10,3); fx('pop',M.C5b+.10,-9); fx('el_slam',w('c5','not')-.03,-1); fx('kaching' if 'kaching' in SF else 'chimel',w('c5','miss')+.02,-9); fx('cheer_0',M.C5b+.4,-12); P(far(TRL,4200,1.4,.35),M.C5b+.75,-1,.5)
# ---- the diary
fx('splash_0',M.D1-.26,-10); fx('low',M.D1-.1,-12); amb('crickets',M.D1,M.D2,-22); fx('creakw',w('d1','opened')-.10,-6); fx('paper_0',w('d1','opened')+.06,-2); fx('shimmer_0',w('d1','opened')+.12,-9); fx('chimel',w('d1','opened')+.2,-13); bed('fire' if 'fire' in SF else 'el_buzz',M.D1,M.D1b,-26)
fx('whooshs',M.D1b-.16,-9); PEN=nrm(R('e_pen')[int(.2*SR):int(7*SR)],.35); P(fade(PEN[:int((M.D3-M.D1b)*SR)],.02,.2),M.D1b,1); P(nrm(cut_('chalk',0,.9,1.,.1),.3),M.D1b+.05,-9)
fx('stampbig',M.D2+.04,-8); fx('swish_1',M.D2-.06,-10)
for i in range(4):
    for j in range(5): fx('patter',M.D2+.3+i*.48+j*.16,-19,(-1)**i*(.7-.35*j))
P(GR2,M.D2+1.2,-9,.6); P(GR2,M.D2+2.3,-9,-.6); fx('gong_0',w('d2','never')-.02,-11)
# ---- diamonds and gold
for i in range(6): ping(M.D3-.22+i*.05,1500+i*260,-15); 
fx('glass_0',M.D3-.16,-9); fx('whoosh_4',M.D3-.2,-8); fx('swish_2',M.CL-.20,-5); fx('metal_1',M.CL,-1); fx('metal_0',M.CL+.03,-3); fx('impact_0',M.CL,-6); fx('sparkle_0' if 'sparkle_0' in SF else 'shimmer_0',M.CL+.02,-2); P(echo(ring(2600,1.2,.35),1.8,.5),M.CL,-5)
for i in range(7): ping(M.CL+.08+i*.06,(1568,1976,2349,2637,3136,3520,3951)[i],-14)
fx('whooshl',M.D3b-.3,-6); CN=nrm(cut_('e_coins',2.2,4.6,1.4,.4),.75); CB=nrm(cut_('e_coins',0,1.2,1.,.3),.4); P(CN,M.D3b+.02,2); P(shift(CN,1.12),M.D3b+.9,0,.4); P(shift(CN,.92),M.D3b+1.6,-1,-.4); P(fade(R('e_court')[int(2*SR):int(2*SR)+int((M.E1-M.D3b+.2)*SR)],.1,.3),M.D3b,-3); fx('el_slam',w('d3','thousand')-.05,-2); fx('kaching' if 'kaching' in SF else 'coins_0',w('d3','gold'),-8)
rng=np.random.default_rng(3)
for i in range(26): P(ring(rng.uniform(1900,3600),.35,.3),M.D3b+.1+i*.085,-15+rng.uniform(-3,3),rng.uniform(-.8,.8))
# ---- the coin and the hammer
P(echo(ring(1900,1.4,.4),2.0,.6),M.E1-.05,-3); fx('whooshl',M.E1-.42,-5)
for i in range(9): fx('swish_%d'%(1+i%7),M.E1+.1+i*.16,-16,(-1)**i*.5); fx('clockt',M.E1+.1+i*.16,-11)
fx('whoosh_3',M.E1b-.1,-7); bed('e_melt',M.E1b-.1,M.E1c,-15,2); H1=w('e1','something')+.02; H2=w('e1','better')+.06
for i,t in enumerate((H1,H2)): P(nrm(MN[i%len(MN)],.95),t-.004,4); fx('hit_0',t,-2); fx('subdrop',t,-7); fx('metal_1',t,-6); fx('swish_4',t-.14,-9)
fx('whooshs',M.E1c-.12,-5); fx('swell',M.ST-.9,-9); t=M.ST; P(nrm(MN[2%len(MN)],1.0),t-.004,6); fx('el_slam',t,0); fx('boom_0',t,-2); fx('subdrop',t,-1); fx('gong_0',t,-3); P(echo(ring(1320,2.0,.4),2.4,.6),t,-2); fx('shimmer_0',t+.12,-5); fx('chimel',t+.05,-7)
fx('whoosh_1',M.E2-.12,-6); T0=w('e2','struck')-.30; CX_=nrm(cut_('coins_0',0,.4,1.2,.1),.5)
for i in range(34): u=i/34; P(ring(1500+50*i,.22,.35),T0+.05+u*.75,-13+3*np.sin(np.pi*u),(-1)**i*.6); fx('flap',T0+.05+u*.75,-15,(-1)**i*.5)
P(CB,T0+.1,-4); fx('sparkle_0' if 'sparkle_0' in SF else 'shimmer_0',T0+.8,-8)
fx('cloth',M.E2b-.24,-5); fx('swish_6',M.E2b-.2,-9)
for i in range(7): fx('wood_0',M.E2b+.10+i*.05,-9,(-1)**i*.6)
fx('low',M.E2b,-13); t=w('e2','ever')-.08; fx('el_slam',t,0); fx('gong_0',t,-7); fx('shimmer_0',t+.05,-5); fx('swell',t-.6,-11); P(ring(1980,1.2,.35),t+.1,-6)
# ---- the lamp, the son, the tomb
fx('whooshl',M.F1-.5,-8); bed('wind',M.F1-.1,M.F1b,-13); t=w('f1','died')+.06; fx('steam',t-.02,-3); fx('heartbeat_0',M.F1+.15,-3); fx('heartbeat_0',t-.25,-4); fx('low',t,-6); fx('gong_0',t,-12); fx('swish_7',t+.1,-14)
fx('impact_0',M.F1b,-1); fx('gong_0',M.F1b+.02,-3); fx('boom_0',M.F1b,-6); fx('stampbig',M.F1b+.34,-3); P(nrm(cut_('e_bugle',.7,2.0,1.3,.4),.5) if 'e_bugle' in SF else R('gong_0'),M.F1b+.02,-9); fx('shimmer_0',M.F1b+.35,-9)
fx('whooshl',M.F1c-.3,-7); fx('swell',M.F1c-.4,-10)
for i in range(12): fx('slab',M.F1c+.12+i*.13,-10+i*.3,(-1)**i*.6); fx('stones_0' if 'stones_0' in SF else 'patter',M.F1c+.14+i*.13,-20)
fx('chimel',M.F1c+1.5,-7); fx('shimmer_0',M.F1c+1.55,-5); fx('water',M.F1c+.3,-15); amb('crickets',M.F1c,M.F1d,-24); fx('birds',M.F1c+1.0,-18)
# ---- the fire
fx('burn',M.F1d-.15,-2); bed('e_melt',M.F1d-.05,M.F2-.02,-3,0,.05,.05); P(CN,M.F1d+.20,2); P(shift(CN,.85),M.F1d+.8,-1); fx('steam',M.F1d+.7,-5)
for i in range(16): P(ring(rng.uniform(1400,2600),.25,.3),M.F1d+.25+i*.05,-13,rng.uniform(-.6,.6))
fx('whooshs',M.F1e-.13,-6); fx('steam',M.F1e+.05,-1); fx('low',M.F1e,-4); fx('gulp',M.F1e+.3,-8); fx('drip',M.F1e+.45,-6); fx('riser_0' if 'riser_0' in SF else 'rise',M.F2-1.6,-9)
# ---- it gets away
fx('pop',M.F2,-5); fx('whoosh_2',M.F2-.03,-5); n=int((M.F2b-M.F2)*SR); tt=np.arange(n)/SR; ROLL=lp(np.random.default_rng(5).standard_normal(n),1800)*(.5+.5*np.sin(2*np.pi*11*tt))*.5+hp(np.random.default_rng(6).standard_normal(n),5200)*.03; P(fade(ROLL,.02,.1),M.F2,-14)
for i in range(4): t=M.F2+i*np.pi/5.2; P(ring(1760+140*i,.6,.45),t,-2); fx('metal_0',t,-6); fx('boing_0',t+.05,-19)
for i in range(16): fx('footstep_0',M.F2+.05+i*.10,-9,(-1)**i*.6)
P(shift(R('gasp_0'),1.1),M.F2+.3,-8,-.6); fx('slidewhist',M.F2+.2,-20)
fx('swish_3',M.F2b-.1,-7); fx('squeak',M.F2b+.55,-17); fx('uhoh',M.F2b+.75,-15); fx('sparkle_0' if 'sparkle_0' in SF else 'shimmer_0',M.F2b+.40,-12); fx('shimmer_0',M.F2b+1.0,-10); fx('heartbeat_0',M.F2b+.6,-5); fx('heartbeat_0',M.F2b+1.2,-4)
fx('whooshs',M.F2c-.14,-5); fx('stampbig',M.F2c+.34,-2); fx('slabl',M.F2c+.34,-6); fx('impact_0',w('f2','diary')-.03,-8); fx('chimel',M.F2c+.4,-9); P(G4[3],M.F2c+.42,-1)
# ---- today, and round again
fx('paper_3',M.G1-.24,-3); fx('swish_7',M.G1-.2,-8); fx('birds',M.G1,-19); t=w('g1','open')-.02; fx('creakw',t,-9); fx('paper_0',t+.16,-3); fx('shimmer_0',t+.22,-9); fx('riser_1' if 'riser_1' in SF else 'rise',END-2.3,-8); fx('whooshl',END-1.0,-3); P(PRW,M.G1b+.02,2); P(G4[0],M.G1b+.55,0); fx('heartbeat_0',END-.55,0)
# ---- room for the words; a held breath before the big beats
t_=np.arange(X_['N'])/SR; duck=np.ones(X_['N'])
for q in X_['J']['lines']: k={'a1':.62,'b2':.52,'c1':.46,'c2':.54,'c3':.56,'c4':.58,'d1':.54,'d2':.50,'f1':.46,'g1':.60}.get(q['id'],.48); duck*=1-(1-k)*np.clip((t_-(q['start']-.10))/.10,0,1)*np.clip((q['end']+.12-t_)/.12,0,1)
hole=lambda a,b,d:1-d*np.clip((t_-a)/.02,0,1)*np.clip((b-t_)/.004,0,1)
hh=np.ones(X_['N'])
for a in (M.HT1,M.HT2,M.HT3,M.HT4): hh*=hole(a-.05,a-.004,.8)
for a,b_,d_ in ((M.DR1-.085,M.DR1-.006,.93),(M.A3b-.12,M.A3b-.008,.95),(M.SH1-.12,M.SH1-.01,.9),(M.SH2-.09,M.SH2-.01,.85),(M.ST-.10,M.ST-.01,.92),(M.CL-.07,M.CL-.01,.6)): hh*=hole(a,b_,d_)
sw=lambda a,b,g:1-(1-g)*np.clip((t_-a)/.004,0,1)*np.clip((b-t_)/.25,0,1)
hh*=sw(M.SH1-.01,M.HT1+.55,.80)*sw(M.SH2-.01,M.HT2+.55,.80)*sw(M.SH3-.01,M.HT4+.6,.72)
for a,b_ in ((M.SH1,M.HT1),(M.SH2,M.HT2)): hh*=sw(a+.26,b_-.05,.55)      # the ball flies in near silence
X_['F']*=(duck*hh)[:,None]; X_['B']*=((.60+.40*duck)*hh)[:,None]
def voice(q,x):
    x=hp(x,72); x=x+lp(x,170)*(.12 if q['who']=='nar' else .30)+(hp(x,1900)-hp(x,4600))*.30+hp(x,5200)*.16; mx=np.abs(x).max(); x=np.tanh(x/mx*1.5)*mx/1.5*1.1
    if q['who']=='emp': return conv(x,1.1,.10,3400)      # a marble hall
    if q['id']=='a1': return conv(x,.5,.045,4200)
    return x
for k,wd_ in (('B',1.6),('F',1.4)):
    z=X_[k]; m_=(z[:,0]+z[:,1])/2; s_=(z[:,0]-z[:,1])/2; s_=s_-lp(s_,160); X_[k]=np.stack([m_+s_*wd_,m_-s_*wd_],1)
finish(voice,.60,.64)
