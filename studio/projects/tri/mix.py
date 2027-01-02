# Sound for "Three Wheels": a beat that is cut dead by a stopped second, a sip, wooden legs, a lane, a nail, a stage, years at a gate, 3,275 ticks, three days of thunder, and the second that starts again
import sys; sys.path.insert(0,'tools'); from fmix import *; import glob as _g, json as _j
END=init('tri'); SF=X_['SF']; X_['tail']=.006; X_['ceil']=.78; X_['carve']=.60; X_['fd']=.70
for p in ('cuba','autono','loo','tram','ducks','nur'):
    for f in _g.glob(f'projects/{p}/sfx/*.wav'): SF.setdefault(os.path.basename(f)[:-4],f)
for f in _g.glob('projects/autono/sfx/*.wav')+_g.glob('projects/tri/sfx/*.wav'): SF[os.path.basename(f)[:-4]]=f
for k in ('air','bell','boing','boom','cheer','click','coins','door','footstep','gasp','glass','gong','hit','impact','metal','paper','riser','shimmer','sparkle','splash','stamp','swish','whoosh','wood','heartbeat','water'):
    for i,f in enumerate(sorted(_g.glob(f'audio/sfxlib/{k}/*.wav'))): SF[f'{k}_{i}']=f
SRC=open(X_['P']+'/scenes/parts/common.js').read(); SRC=SRC[SRC.index('const m = {};')+13:SRC.index('return m; })')]
class _M: pass
m=_M(); SR=48000; exec(SRC.replace('; ','\n').strip(' ;'),globals()); M=m
from functools import lru_cache
RD=lru_cache(None)(rd); R=lambda n:RD(SF[n]); P=lambda x,t,g,pan=0.:put(X_['F'],x,t,db(g),pan)
fade=lambda x,a=.004,b=.05:x*np.clip(np.arange(len(x))/SR/a,0,1)*np.clip((len(x)-np.arange(len(x)))/SR/b,0,1)
nrm=lambda x,p=.5:x*(p/(np.abs(x).max()+1e-9)); shift=lambda x,k:np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
echo=lambda x,d=1.2,k=.3,damp=2600:conv(x,d,k,damp); far=lambda x,c=1500,d=2.2,k=.5:echo(lp(x,c),d,k,c)
RW=lambda n:RD('projects/tri/el/sfx/'+n+'.mp3'); an=lambda n,a,b,p=.8,k=1.5,fo=.25,fi=.01:nrm(fade(np.tanh(nrm(RW(n)[int(a*SR):int(b*SR)],1.)*k),fi,fo),p)
bed=lambda n,a,b,g,src=0.,fi=.15,fo=.25:P(fade(np.tile(R(n),1+int((b-a+src)*SR/len(R(n))))[int(src*SR):int((src+b-a+fo*.5)*SR)],fi,fo),a,g)
def ping(t,f,g=-14,pan=0.,d=.5): tt=np.arange(int(d*SR))/SR; P((np.sin(2*np.pi*f*tt)+.4*np.sin(4*np.pi*f*tt))*np.exp(-tt*9*.5/d)*.4,t,g,pan)
def ring(f=2100,d=1.1,g=.35): tt=np.arange(int(d*SR))/SR; return g*sum(np.sin(2*np.pi*f*q*tt)*np.exp(-tt*(4+3*i))/(i+1) for i,q in enumerate((1,1.51,2.27,3.2)))
# ---- the groove: 120 beats a minute, a beat on .464 + k/2, a bar on 7.964 + 2n
MU=rd('projects/tri/el/music.mp3',2); MU=MU/np.sqrt((MU[8*SR:60*SR]**2).mean())*.085; BAR=lambda n:7.964+2*n
def mu(src,a,b,lv=1.5,fi=.004,fo=.02,stop=0.,start=0.,lowpass=0):
    n=int((b-a)*SR); i0=int(src*SR); sp=np.ones(n)
    if stop: k=int(stop*SR); sp[-k:]=np.linspace(1,.05,k)**1.3
    if start: k=int(start*SR); sp[:k]=np.linspace(.15,1,k)
    ph=i0+np.cumsum(sp)-1; y=np.stack([np.interp(ph,np.arange(len(MU)),MU[:,c]) for c in (0,1)],1)*lv
    if lowpass: y=np.stack([lp(y[:,c],lowpass) for c in (0,1)],1)
    tt=np.arange(n)/SR; y*=(np.clip(tt/max(fi,.002),0,1)*np.clip((n/SR-tt)/max(fo,.002),0,1))[:,None]; put(X_['B'],y,a)
RV0=M.OK+.34                                             # he puts his foot down: the last bar runs into the first
LOOP=BAR(51)
mu(LOOP,0,M.FZ+.06,2.1,.002,.03,stop=.30)
mu(.464,3.1,M.A3-.04,.95,1.2,.10,lowpass=2400); mu(4.464,M.SD-.02,M.B1-.02,1.15,.02,.05)
mu(BAR(0),M.B1,M.WB-.42,1.55,.004,.04,stop=.22)
mu(BAR(6),M.ST3,M.C1+.02,1.70,.002,.03); mu(BAR(6)+round((M.C1-M.ST3)*2)/2,M.C1,M.C1c-.10,1.45,.004,.04,stop=.16)
mu(BAR(16),M.C1c+.06,M.DH-.03,1.65,.004,.03,stop=.12); mu(BAR(18),M.DH+.16,M.PO-.02,1.55,.004,.02)
mu(67.5,M.E1-.02,M.RV-.06,1.5,.2,.03); mu(BAR(33),M.RV,M.E1b-.02,1.8,.002,.03); mu(BAR(34),M.E1b,M.E2-.46,1.35,.01,.06,lowpass=3800)
mu(BAR(40),M.N32,M.E3-.64,1.35,.10,.02); mu(BAR(50),M.E3,M.F1-.04,1.85,.004,.05,stop=.20)
mu(4.464,M.F1+.3,M.UF-.06,1.0,.3,.02,lowpass=2200); mu(BAR(56),M.UF,M.F3-.03,1.9,.002,.05,start=.14)
mu(.464,M.F3+.05,M.F4,.55,.1,.1); mu(LOOP-(END-RV0),RV0,END,2.1,.002,.002)
# ---- made from the recordings
SK=an('skid',2.35,3.95,.95,1.9,.10,.002); SK2=an('skid',3.0,6.0,.9,1.7,.7,.004); SLM=an('slam',0,2.8,.98,1.6,.6,.001); FRZ=an('freeze',2.35,7.4,.8,1.2,1.2,.05); WOB=an('wobble',.72,2.25,.85,1.6,.1,.005); WB2=an('wobble',3.0,4.75,.8,1.6,.15,.005)
UT=an('uturn',.9,4.6,.9,1.6,.4,.05); UNV=an('unveil',.2,6.2,.9,1.4,1.2,.05); SWM=an('swarm',8.2,15.0,.9,1.7,.7,.3); PUN=an('puncture',.18,.62,.95,1.4,.12,.001); HISS=nrm(hp(RW('puncture')[int(.4*SR):int(2.2*SR)],500),.5); CT=an('carturn',3.9,7.3,.7,1.6,.12,.15)
V=lambda n,t,g=0.,pan=0.,k=1.:P(shift(nrm(R('v_'+n),.9),k),t,g,pan)
def thud(t,g=0.,k=1.): P(shift(nrm(R('impact_0'),.9),k),t,g); fx('boom_0',t,g-3); fx('subdrop',t,g-2); fx('slabl',t,g-4)
def hitn(t,g=0.): fx('el_slam',t,g); fx('subdrop',t,g-6)
# ---- 0. it is already happening
P(SK,0,4); P(SK,.05,-3,.6); P(nrm(R('putt_go'),.8)[:int(.95*SR)],0,-3); P(nrm(R('autopass'),.8)[int(.2*SR):int(1.1*SR)],0,-4,-.3); V('scream',.02,3,.25); fx('horn_short',.10,-7,-.4); fx('moo',.28,-1,.6); fx('gasp_0',.30,-6,-.6); fx('whooshl',.05,-6)
for i,(t,g) in enumerate(((.46,-5),(.60,-7),(.72,-6),(.84,-9))): fx('metal_%d'%(i%2),t,g,(.7,-.3,.5,.1)[i]); fx('flap',t-.1,-8,(-1)**i*.6)
fx('creakw',.52,-5); fx('glass_0',.66,-10,.3); fx('subdrop',.55,-6)
# ---- it stops
P(FRZ,M.FZ-.42,-5); hitn(M.FZ,3); fx('ice',M.FZ+.01,-5); P(ring(1560,1.0,.4),M.FZ+.01,-12); P(ring(2210,.9,.3),M.FZ+.04,-16,.4); P(far(nrm(R('v_scream'),.8)[int(.6*SR):int(1.2*SR)],2400,2.6,.7),M.FZ+.05,-15); fx('low',M.FZ+.2,-15); fx('tinnitus',M.FZ+.1,-21)
for i in range(18):
    t=M.FZ+.5+i*.5
    if t<M.A3-.1: P(shift(nrm(R('e_click'),.6),.8 if i%2 else 1.),t,-15,(-1)**i*.5)
for i in range(6): ping(M.N29+i*.045,620+i*90,-17)
fx('el_tick',M.N29,-6); hitn(M.N29,-9); fx('whoosh_2',M.FZ+.9,-15,.5); P(far(nrm(R('moo'),.8),1100,2.4,.6),M.FZ+1.75,-9,.6); fx('whooshl',M.A1b+.05,-7); fx('creakw',M.A1b+.55,-8); fx('tickf',M.A1b+.3,-15); fx('shimmer_0',M.A1b+.42,-13); hitn(w('a1','left')-.03,-6); fx('whoosh_3',M.A2-.25,-8)
# ---- a fourth wheel drops in, bounces, fits. nobody wants it
def tyre(t,g=0.,k=1.,pan=0.): P(shift(nrm(R('slab') if 'slab' in SF else MADE['slab'],.9),1.5*k),t,g-3,pan); P(shift(nrm(R('boing_0'),.7),1.7*k),t,g-15,pan); P(shift(nrm(R('hit_0'),.8),.9*k),t,g-7,pan)
fx('whooshs',M.HW-.40,-5); tyre(M.HW,4); hitn(M.HW,-2); fx('metal_0',M.HW+.01,-8); tyre(M.HW+.17,-7,1.15)
# the auto comes down on it, the axle locks, the nuts go on: four wheels
fx('creakw',M.LV-.04,-4); fx('zipup',M.LV,-8); fx('whooshs',M.FX-.22,-7); thud(M.FX,4); hitn(M.FX,2); fx('metal_0',M.FX+.01,-3); fx('metal_1',M.FX+.07,-7,.4); fx('boing_0',M.FX+.05,-15); fx('e_shing',M.FX+.34,-8); fx('sparkle_0',M.FX+.38,-12)
for i in range(8): fx('tk',M.FX+.11+i*.032,-7,-.5); fx('tk',M.FX+.15+i*.032,-9,.5)
for i,f in enumerate((523,659,784,1047)): ping(w('a2','fix')-.02+i*.055,f,-13,(-1)**i*.4,.7)
fx('pop',M.NB,-3); fx('uhoh',M.NB+.10,-9); fx('metal_1',M.NB+.02,-5,-.4); fx('creakw',M.NB+.14,-3); fx('slidewhist',M.NB+.16,-17); tyre(M.NB+.58,-5,1.1,-.5); tyre(M.NB+1.1,-9,1.2,-.8); hitn(M.NB,-6); fx('rise',M.A3-1.3,-14); fx('e_scratch',M.A3-.20,-2)
# ---- he is not frozen
fx('low',M.A3,-9); fx('tk',M.A3+.10,-3); fx('tk',M.A3+.17,-8); P(shift(nrm(R('creakw'),.6),1.3)[:int(.3*SR)],M.A3+.20,-9); fx('boing_0',M.A3+.36,-19); hitn(M.SD,-3); fx('dhol',M.SD,-8); fx('swish_3',M.RE+.02,-9); fx('glass_0',M.GR-.01,-4); fx('tk',M.GR,-5); fx('pop',M.GR,-11); fx('whoosh_1',M.SC,-9); fx('splash_1',M.SC+.14,-9); P(shift(nrm(R('gulp'),.8),1.35),M.SC+.20,-8); P(shift(nrm(R('gulp'),.8),1.15),M.SE-.10,-6); fx('glass_0',M.SE+.02,-13); fx('swish_4',M.SE+.06,-10); fx('slurp',M.SIP,2); V('aah',M.SPE+.06,-2); fx('sparkle_0',M.SPE+.16,-15)
fx('gulp',M.B1-.30,-4); fx('splash_0',M.B1-.22,0); fx('water_0' if 'water_0' in SF else 'splash_1',M.B1-.05,-9); fx('whooshs',M.B1-.2,-3); fx('impact_0',M.B1,-4); fx('dhol',M.B1,-5)
# ---- four legs, three legs
amb('e_street',M.B1,M.E1,-20); fx('slidewhist',M.SIT-.42,-11); fx('wood_0',M.SIT,0); fx('slab',M.SIT,-6); fx('boing_0',M.SIT+.02,-12); fx('whoosh_1',M.B1b+.02,-7); fx('slurp',M.SIT+.50,-5)
for i in range(4): fx('tk',M.B1b+.12+i*.075,-7,(-.5,.5,-.3,.3)[i]); fx('knock',M.B1b+.12+i*.075,-9)
P(WOB,M.WB-.40,4); fx('creakw',M.WB-.3,-4); V('woah',M.WB-.05,1); fx('splash_0',M.WB-.02,-3,.3); fx('splash_1',M.WB+.30,-8,.4); fx('splash_1',M.WB+.48,-12,-.2); fx('glass_0',M.WB+.1,-13); fx('boing_0',M.WB+.35,-13)
fx('whooshs',M.B1c-.02,-3); fx('hit_0',M.B1c+.06,0); P(WB2[:int(.8*SR)],M.B1c+.12,-2,-.7); fx('wood_0',M.B1c+.42,-6,-.8); fx('slidewhist',M.ST3-.36,-12); fx('swish_4',M.ST3-.16,-5)
fx('wood_0',M.ST3,3); thud(M.ST3,2); hitn(M.ST3,2); fx('dhol',M.ST3,-2); V('relief',M.ST3+.24,-2); fx('sparkle_0',M.ST3+.1,-11)
fx('whoosh_2',M.B2,-9); fx('slurp',M.B2+.08,-6)
for i,f in enumerate((587,740,880)): ping(M.B2+.28+i*.10,f,-9,(-.6,.6,0)[i],.8); fx('tk',M.B2+.28+i*.10,-7)
fx('e_shing',M.B2+.60,-9); hitn(M.CW,-4); P(ring(1180,1.2,.3),M.CW,-11); fx('el_rush',M.B2b-.24,-6); fx('whooshs',M.B2b-.16,-4)
# ---- any ground
bed('putt_idle',M.B2b,M.C1+.05,-6); bed('putt',M.B2b,M.C1,-9)
for i in range(13):
    t=M.B2b+.06+i*.17
    if t<M.B2c-.05 or t>M.B2c+.5: P(shift(nrm(R('knock') if 'knock' in SF else MADE['knock'],.7),.8+.3*((i*7)%5)/5),t,-7-(i%3)*2,(-1)**i*.5); fx('patter',t+.02,-15,(-1)**i*.4)
for i in range(3): ping(M.GD+i*.05,880+i*220,-14)
fx('creakw',M.B2b+.5,-9); LAND=M.B2c+.46; fx('boing_0',M.B2c-.03,-3); fx('whooshl',M.B2c-.1,-5); V('woah',M.B2c+.02,-4,.3,1.25); thud(LAND,3); P(SLM,LAND,-3); fx('creakw',LAND+.06,-2); fx('metal_1',LAND+.03,-8); fx('boing_0',LAND+.10,-9); hitn(LAND,0); fx('patter',LAND+.1,-9)
# ---- the lane: four moves against one
fx('whooshs',M.C1-.16,-3); P(CT,M.C1+.02,-3); fx('e_horn2',M.C1+.45,-11,-.6); fx('e_horn',M.C1b+.7,-13,.6)
HITS=[M.FW1+.30,M.BK1+.40,M.FW2+.42,M.BK2+.40]
for i,h in enumerate(HITS):
    a=(M.FW1,M.BK1,M.FW2,M.BK2)[i]; hitn(a,-5); fx('e_click',a,-7); P(shift(SK[int(.3*SR):int(.62*SR)],1.15+.1*i),h-.22,-5,(-.5,.5)[i%2]); thud(h,-4,1.25); fx('metal_%d'%(i%2),h,-4,(-.6,.6)[i%2]); fx('glass_0',h+.02,-17)
    if i%2: fx('peep3',a-.02,-9); fx('e_horn2',h+.05,-9,-.5)
    else: fx('e_horn',h+.04,-10,.6)
fx('moo',M.BK2+.05,-9,-.5); ENG=nrm(R('putt_go'),.7)
for a,b,k_,g_ in ((M.C1,M.C1+1.42,.62,-7),(M.C1+1.6,HITS[0],.66,-5),(M.BK1-.02,HITS[1],.80,-3),(M.FW2-.02,HITS[2],.72,-3),(M.BK2-.02,HITS[3],.84,-3)): y=shift(ENG,k_); P(fade(lp(y,1500)[:int((b-a)*SR)],.03,.08),a,g_); P(shift(SK[int(.25*SR):int(.9*SR)],.92),b-.26,-3)
for i in range(9): fx('tk',M.C1+.2+i*.149,-17,-.3)
fx('creakw',M.CX+.04,-4); fx('e_horn',M.CX+.02,-7); V('heave',M.CX,-4); V('hmm',M.BK2+.2,-9,.5); fx('e_scratch',M.C1c-.16,-9)
P(UT,M.GO-1.25,2); P(SK2,M.C1c+.22,-9,.4); fx('horn_short',M.C1c+.02,-6,.4); bed('putt',M.C1c,M.D1+.05,-6); hitn(M.C1c+.18,-4); fx('whooshl',M.GO-.5,-4); hitn(M.GO,1); fx('dhol',M.GO,-3); fx('kaching' if 'kaching' in SF else 'chimel',M.GO+.06,-10); fx('cheer_0',M.GO+.1,-11); fx('e_shehnai',M.GO+.1,-16)
# ---- wheel no. 4
fx('el_spin',M.D1-.14,-6); fx('whooshs',M.D1-.14,-5); bed('putt',M.D1,M.E1,-6); fx('e_shing',M.D1+.28,-12); fx('pop',M.D1+.32,-6); fx('creakw',M.DH-.35,-8)
fx('metal_1',M.DH,1); fx('pop',M.DH,1); hitn(M.DH,0); fx('boing_0',M.DH+.02,-5); V('woah',M.DH+.05,-7,.4,1.1)
for i in range(7): P(ring(1900+260*((i*5)%7),.35,.35),M.DH+.06+i*.055,-9-i*.6,(-1)**i*.6)
for i,(t,g) in enumerate(((.50,1),(1.01,-3),(1.45,-6))): tyre(M.DH+t*.98,g,1.05+.08*i,-.3)
fx('metal_0',M.DH+.55,-8); fx('whoosh_4',M.D1b-.1,-7); P(nrm(RW('carturn')[int(3.9*SR):int(5.1*SR)],.7),M.D1b,-4,-.4); ping(M.D1b+.14,3136,-10,0,1.0); ping(M.D1b+.17,4186,-14,.3,1.0); fx('rise',M.PO-1.4,-10); fx('heartbeat_0',M.PO-.75,-3); fx('heartbeat_0',M.PO-.38,-1)
P(PUN,M.PO,7); fx('shot',M.PO,3); thud(M.PO,4); fx('pop',M.PO,2); hitn(M.PO,1); P(HISS,M.PO+.04,3); fx('slidewhist',M.PO+.10,-9); tyre(M.PO+.34,0,.8); fx('patter',M.PO+.1,-5); P(nrm(R('autopass'),.95),M.PO-.25,-5,.5); fx('horn_short',M.PO+.30,-9,.4); V('chuckle',M.PO+.22,-8,.4)
# ---- the red cloth
bed('e_crowd',M.E1,M.E1b,-11); fx('low',M.E1,-9); fx('heartbeat_0',M.E1+.3,-3); fx('heartbeat_0',M.E1+.95,-2); fx('heartbeat_0',M.E1+1.5,-1)
for i in range(28): fx('tk',M.RV-1.25+i*.043,-19+i*.38,(-1)**i*.3)
P(UNV,M.RV-1.82,1); fx('rise',M.RV-2.3,-11); fx('cloth',M.RV-.26,3); fx('whooshl',M.RV-.3,0); hitn(M.RV,3); thud(M.RV,1); fx('gong_0',M.RV,-5); fx('cheer_0',M.RV+.02,-2); fx('e_cheer',M.RV,-5); fx('shimmer_0',M.RV+.05,-6)
for i in range(9): fx('shot',M.RV+i*.13,-9,(-1)**i*.7); fx('e_click',M.RV+i*.13,-5,(-1)**i*.7)
# ---- not yet
fx('whooshs',M.E1b-.14,-5); thud(M.E1b+.04,0); fx('metal_1',M.E1b+.05,-3); fx('uhoh',M.E1b+.16,-7); P(ring(300,1.0,.4),M.E1b+.04,-8); bed('putt_off' if False else 'e_street',M.E1b,M.E2-.1,-14)
YT=lambda y:(M.YR-.10)+(y-2012)/7*(M.E2-.55-M.YR)
for y in range(2012,2020): t=YT(y); fx('e_stamp' if y<2019 else 'el_slam',t,-5); fx('e_click',t-.02,-4); ping(t,440*2**((y-2012)*2/12),-13)
for i in range(5): P(nrm(R('autopass'),.8),M.E1b+.05+i*.62,-9,(-1)**i*.5)
fx('snore',YT(2015.3),-2,-.4); fx('crickets' if False else 'creakw',YT(2013.5),-14); fx('creakw',M.E2-.46,0); fx('bell_0',M.E2-.44,-5); fx('cheer_0',M.E2-.40,-9); fx('whistle',M.E2-.42,-10)
# ---- upstairs: crickets, a fan, flip cards
fx('whooshs',M.E2-.12,-5); amb('crickets',M.E2,M.N32+.3,-15); V('hmm',M.E2-.02,-12,.6); T1=M.E3-.62
for i in range(9): fx('tk',M.E2+.1+i*.16,-19,(-1)**i*.3)
fx('whooshl',M.N32-.1,-4); fx('rise',M.N32-.2,-12); hitn(M.N32,-4); FL=nrm(MADE['flap'],.8); N=52
for i in range(N):
    u=i/(N-1); t=M.N32+(T1-M.N32)*u; P(shift(FL,1.3+.5*u),t,-12+3*u,(-1)**i*.5); P(nrm(R('e_click'),.6),t+.01,-16)
for i in range(4): fx('swish_%d'%(1+i),M.N32+.30+i*.58,-8,.6); fx('putt_off',M.N32+.32+i*.58,-13,.5)
fx('snore',M.N32+1.15,-5,.4); fx('kaching' if 'kaching' in SF else 'e_register',T1,0); hitn(T1,1); fx('bell_0',T1+.02,-8); fx('uhoh',T1+.24,-6)
# ---- downstairs: a shutter, a flood, three sunsets
fx('whooshs',M.E3-.14,-3); SHT=nrm(np.concatenate([shift(nrm(MADE['flap'],.8),.8+.05*i)[:int(.022*SR)] for i in range(22)]),.8); P(SHT,M.E3+.08,2); fx('metal_1',M.E3+.06,-4); thud(M.E3+.56,-3); P(SWM,M.E3b-3.3,-1); bed('putt',M.E3+.2,M.F1,-6); bed('putt_idle',M.E3+.2,M.F1,-8); V('ahh',M.E3+.36,-7,.3,1.15); fx('boing_0',M.E3+.38,-14,.3)
for i in range(16): t=M.E3+.22+i*.20; P(nrm(R('autopass'),.8)[:int(.9*SR)],t,-13,(-1)**i*.6); fx(('horn_short','e_horn','e_horn2','peeppeep')[i%4],t+.06,-13-(i%3)*2,(-1)**i*(.3+.04*i))
DL=(M.DE-M.DS)/3; D=[M.DS+DL*i for i in range(4)]
for i in range(3): fx('dhol',D[i],0); thud(D[i],-1+i); hitn(D[i],0+i); fx('whooshl',D[i]+.05,-7); P(nrm(R('bell_0'),.6),D[i]+.02,-12); [fx('patter',D[i]+DL*.35+j*.05,-15,(-1)**j*.5) for j in range(3)]
thud(D[3],3); hitn(D[3],3); fx('cheer_0',D[3],-4); fx('kaching' if 'kaching' in SF else 'e_register',D[3],-3); fx('dhol',D[3],0)
for i in range(40): u=i/39; ping(D[0]+(D[3]-D[0])*u,500+1100*u,-27)
# ---- one small problem
fx('whooshl',M.F1-.34,0); P(FRZ,M.F1-.50,-1); hitn(M.F1,1); fx('ice',M.F1+.02,-7); P(ring(1560,1.8,.4),M.F1,-8); fx('low',M.F1+.1,-7); fx('tinnitus',M.F1+.1,-20)
for i in range(6): P(shift(nrm(R('e_click'),.6),.8 if i%2 else 1.),M.F1+.35+i*.42,-13,(-1)**i*.5)
hitn(w('f1','problem')-.03,-5); fx('heartbeat_0',M.F2-.55,0); fx('heartbeat_0',M.F2-.12,1); fx('whoosh_2',M.F2-.1,-9); fx('rise',M.UF-1.3,-8); fx('e_shing',s('f2')-.05,-12); fx('zipup',M.UF-.35,-9)
# ---- and time goes on
hitn(M.UF,2); P(SK2,M.UF,4); V('scream',M.UF+.02,2,.3); V('ahh',M.UF+.2,-5,-.3); fx('el_rush',M.UF-.04,-2); P(nrm(R('putt_go'),.9),M.UF,-4); fx('horn_short',M.UF+.12,-7,-.5); fx('gasp_0',M.UF+.1,-6,-.6)
P(SLM,M.SL,7); thud(M.SL,4); hitn(M.SL,2); fx('creakw',M.SL+.05,1); fx('glass_0',M.SL+.02,-7)
for i,(t,g,q) in enumerate(((.10,-1,.5),(.19,-4,-.6),(.27,-3,.3),(.35,-7,.7),(.41,-9,-.3))): fx('metal_%d'%(i%2),M.SL+t,g,q)
fx('patter',M.SL+.08,-6); fx('whooshs',M.F2c-.1,-5); fx('swish_3',M.F2c+.02,-8); fx('pop',M.F2c+.20,-3); fx('slab',M.F2c+.20,-10); fx('moo',M.F2c+.30,2)
for i in range(4): fx('tk',M.F2c+.30+i*.13,-12); P(shift(nrm(R('patter'),.5),.7),M.F2c+.28+i*.13,-13)
# ---- please
fx('whooshs',M.F3-.14,-6); amb('e_street',M.F3,END,-20); bed('putt_idle',M.F3,END,-15); fx('slab',M.F3+.02,-13); fx('tinnitus',M.F3,-25)
for i in range(30): fx('tk',M.F3+.1+i*.075,-25,(-1)**i*.2)
fx('slidewhist',w('f3','slow')-.05,-21); fx('slab',e('f3')+.02,-7); fx('boing_0',e('f3')+.03,-16)
V('chuckle',M.F4-.52,-7,-.4) if 'v_chuckle' in SF else None
# ---- okay!
fx('whooshs',M.F4-.1,-7); ping(M.OK+.06,2637,-8,.2,1.); ping(M.OK+.10,3520,-11,.3,1.); fx('e_shing',M.OK+.04,-8); hitn(M.OK,-3); hitn(RV0,2); thud(RV0,-1); P(nrm(R('putt_go'),.95),RV0-.05,1); fx('el_rush',RV0-.1,-3); P(SK[int(.2*SR):],RV0+.04,0); V('scream',RV0+.08,2,.25); fx('horn_short',RV0+.2,-7,-.4)
# ---- small silences before the hits
t_=np.arange(X_['N'])/SR; hole=lambda a,b,d:1-d*np.clip((t_-a)/.02,0,1)*np.clip((b-t_)/.004,0,1); hh=np.ones(X_['N'])
for a,b,d in ((M.SD-.20,M.SD-.03,.75),(M.FX-.05,M.FX-.004,.85),(M.ST3-.07,M.ST3-.006,.9),(M.RV-.09,M.RV-.006,.9),(M.UF-.11,M.UF-.006,.95),(M.PO-.05,M.PO-.004,.8),(M.OK-.10,M.OK-.03,.6),(LAND-.05,LAND-.004,.8)): hh*=hole(a,b,d)
dip=lambda a,b,g:1-(1-g)*np.clip((t_-a)/.06,0,1)*np.clip((b-t_)/.10,0,1)
FR=s('a1')+.04
X_['F']*=(hh*dip(FR,FR+.62,.20)*dip(M.E3+.05,M.D3+.36,.43)*dip(s('f4')-.06,s('f4')+.42,.6)*dip(s('d1'),M.PO-.03,.62)*dip(s('e1'),M.RV-.05,.64))[:,None]; X_['B']*=(hh*dip(FR,FR+.62,.25)*dip(M.E3+.05,M.D3+.36,.68))[:,None]
def voice(q,x):
    x=hp(x,75); x=x+lp(x,170)*(.14 if q['who']=='nar' else .30)+(hp(x,1900)-hp(x,4600))*.32+hp(x,5200)*.16; mx=np.abs(x).max(); x=np.tanh(x/mx*1.5)*mx/1.5*1.1; i=q['id']
    if i=='a1':                                          # the word that stops the world rings on by itself
        k=int((w('a1',"he's")-.10-q['start'])*SR); y=np.zeros(k); y[:k]=x[:k]; wet=conv(y,2.4,.42,5200); z=x.copy(); z[:k]*=1.12; n=min(len(z),len(wet)); z[:n]+=(wet[:n]-np.pad(y,(0,max(0,n-k)))[:n])*.8*np.clip((np.arange(n)/SR-.22)/.25,0,1); return conv(z,.7,.05,4200)
    if i in ('a2','f1'): return conv(x,.8,.07,4200)
    if i=='a3': return x+lp(x,240)*.25+.10*np.pad(x,(int(.11*SR),0))[:len(x)]
    if i=='f2': return np.tanh(x*1.0)+.22*np.pad(x,(int(.13*SR),0))[:len(x)]+.10*np.pad(x,(int(.26*SR),0))[:len(x)]
    if i=='f3': tt=np.arange(len(x))/SR; return x*(1-.16*(.5+.5*np.sin(2*np.pi*8.5*tt)))
    if i=='f4': return x+lp(x,260)*.3+.25*np.pad(x,(int(.16*SR),0))[:len(x)]
    return x
for k,wd_ in (('B',1.6),('F',1.4)):
    z=X_[k]; m_=(z[:,0]+z[:,1])/2; s_=(z[:,0]-z[:,1])/2; s_=s_-lp(s_,160); X_[k]=np.stack([m_+s_*wd_,m_-s_*wd_],1)
finish(voice,.35,.33)

for q in X_['J']['lines']: # how far each line stands above everything else
    a,b=int(q['start']*SR),int(q['end']*SR); v=X_['V'][a:b]*1.3; d=X_['B'][a:b]*.35*.45+X_['F'][a:b]*.33*.36; on=np.abs(v).max(1)>.02; print(q['id'],'%.1f'%(20*np.log10(np.sqrt((v[on]**2).mean())/np.sqrt((d[on]**2).mean()))),end='  ')

print()
for q in X_['J']['lines'][:4]: # the voice alone, word by word: nothing may fall away after the first shout
    print(q['id'],' '.join('%s:%d'%(w_[0],20*np.log10(np.sqrt((X_['V'][int(w_[1]*SR):int(max(w_[2],w_[1]+.08)*SR)]**2).mean())+1e-6)) for w_ in q['words']))
