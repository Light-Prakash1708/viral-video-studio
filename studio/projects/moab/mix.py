# Sound for "Mother of All Bombs": engines and a bay door, a canopy that cracks, steel fins, a signal from space, a drill, air, nine weeks, a power cut, one night, grey water, a glitch, a thousand phones
import sys; sys.path.insert(0,'tools'); from fmix import *; import glob as _g
END=init('moab'); SF=X_['SF']; X_['tail']=.006; X_['ceil']=.80; X_['carve']=.60; X_['fd']=.74
for p in ('cuba','autono','loo','tram','ducks','tri','nur'):
    for f in _g.glob(f'projects/{p}/sfx/*.wav'): SF.setdefault(os.path.basename(f)[:-4],f)
for f in _g.glob('projects/moab/sfx/*.wav'): SF[os.path.basename(f)[:-4]]=f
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
far=lambda x,c=1500,d=2.2,k=.5:echo(lp(x,c),d,k,c)
def loopb(x,a,b,g,fi=.06,fo=.10,pan=0.): n=int((b-a)*SR); y=np.tile(x,1+n//len(x))[:n]; P(fade(y,fi,fo),a,g,pan)
def ping(t,f,g=-14,pan=0.,d=.5): tt=np.arange(int(d*SR))/SR; P((np.sin(2*np.pi*f*tt)+.4*np.sin(4*np.pi*f*tt))*np.exp(-tt*9*.5/d)*.4,t,g,pan)
def ring(f=2100,d=1.1,g=.35): tt=np.arange(int(d*SR))/SR; return g*sum(np.sin(2*np.pi*f*q*tt)*np.exp(-tt*(4+3*i))/(i+1) for i,q in enumerate((1,1.51,2.27,3.2)))
def hitn(t,g=0.): fx('el_slam',t,g); fx('subdrop',t,g-5)
def thud(t,g=0.,k=1.): P(shift(nrm(R('impact_0'),.9),k),t,g); fx('boom_0',t,g-3); fx('subdrop',t,g-2); fx('slabl',t,g-4)
def swell(t,d,g,f=900): tt=np.arange(int(d*SR))/SR; n=np.random.default_rng(5).standard_normal(len(tt)); P(lp(n,f)*(tt/d)**2.6*.9,t-d,g)
ENG=nrm(lp(shift(R('jetloop'),.52),900),.8); ENGO=nrm(lp(shift(R('jetloop'),.66),2600),.8); WIND=nrm(R('wind_0') if 'wind_0' in SF else R('air_0'),.7); SEA=nrm(R('waves_0') if 'waves_0' in SF else R('water_0'),.7)
# ---- score
I0=bt('Impact Prelude',148); mus('Impact Prelude',I0,0,M.H2-.10,1.75,.004,.06); mu('Impact Prelude',112,M.H2,M.A1-.02,2.1,.004,.05)
mu('Static Motion',52,M.A1,M.A1b-.02,2.0,.004,.05); mu('Impact Prelude',80,M.A1b,M.A1c-.03,1.75,.004,.04); mu('Impact Prelude',156,M.A1c,M.B1-.02,1.9,.02,.05)
mu('Chase Pulse',52,M.B1,M.B2-.03,2.0,.004,.05); mu('Static Motion',12,M.B2,M.BU-.10,1.9,.02,.08); mu('Static Motion',60,M.B3+.34,M.B3b-.02,1.6,.10,.10)
mu('Chase Pulse',20,M.C1,M.C1b+.10,1.95,.004,.12); mu('Dark Fog',62,M.C2+.10,M.FL1-.05,1.15,.25,.10); mu('Dark Fog',76,M.FL1+.9,M.C3-.02,1.1,.5,.10)
mu('Impact Prelude',62,M.C3,M.AG-.16,2.0,.02,.03); mu('Static Motion',66,M.D1+.10,M.D2-.02,1.75,.10,.05); mu('Impact Prelude',72,M.D2,M.D3-.20,1.9,.004,.20)
mus('Lightless Dawn',62,M.D3+.35,M.E1-.05,2.6,.8,.3); mu('Static Motion',104,M.E1,M.E1b-.02,1.9,.004,.04); mu('Static Motion',112,M.E1b,M.E2-.04,1.75,.004,.05)
mus('Lightless Dawn',210,M.E2+.10,M.E3-.05,2.1,.3,.08); mus('Impact Prelude',I0-(END-M.E3),M.E3,END,1.75,.02,.002)
# ---- 0. the hold: engines through steel, the door, the light, and it goes
loopb(ENG,0,M.H2+.05,1,.002,.05); loopb(lp(WIND,1800),0,M.H2,-9,.002,.04); fx('el_bay',0,2); P(shift(nrm(R('el_bay'),.8),.72),.30,-3); hitn(0,-2); fx('braam',.02,-3); fx('creakw',.55,-9,.4); fx('metal_0',.95,-13,-.5); fx('metal_1',1.55,-14,.5); fx('creakw',1.9,-11,-.4)
hitn(M.BIG,-5); fx('peep3',M.BMB-.10,-9); fx('e_click',M.BMB-.02,-3); thud(M.BMB+.02,-3); fx('e_slam',M.BMB+.02,-6); P(shift(nrm(R('el_rel'),.8),.8),M.BMB,0); swell(M.H2+.02,.55,-3,2400); fx('whooshl',M.H2-.30,-3)
# ---- out
fx('el_rush',M.H2-.05,1); loopb(ENGO,M.H2,M.A1,-6,.01,.12); loopb(WIND,M.H2,M.A1,-8,.01,.15); hitn(M.H2,1); fx('flap',M.H2+.10,-3); fx('e_overhead',M.H2+.1,-8,.4); thud(M.CG,-6); fx('braam',M.CG,-7); fx('whooshl',M.CG+.20,-3,.4); P(shift(nrm(R('e_slow'),.8),.9),M.CG+.34,-4)
# ---- how long, how heavy
fx('whooshs',M.A1-.1,-3); amb('e_dawn',M.A1,M.B1,-24); hitn(M.NIN,-3)
for i in range(24): fx('tickf',M.NIN-.06+i*.044,-10,-.6+i*.05)
fx('zipup',M.NIN+.05,-6); fx('zipup',M.NIN+.55,-8,.3); fx('e_shing',M.NIN+1.0,-9); ping(M.NIN+1.02,1568,-12)
fx('whooshs',M.A1t-.1,-3); fx('slidewhist',M.TEN-.40,-15); thud(M.TEN-.02,-3); fx('e_trumpet',M.TEN+.05,-12,.3); thud(M.TEN+.34,1); hitn(M.TEN+.34,-3); fx('creakw',M.TEN+.36,0); P(shift(nrm(R('creakw'),.8),.7),M.TEN+.55,-4); fx('e_trumpet',M.TEN+.50,-9,.5); fx('dhol',M.TEN+.34,-6)
# ---- four letters, then what they say
fx('whooshl',M.A1b-.16,-4)
for i,t in enumerate((M.LM,M.LO,M.LA,M.LB)): fx('e_stamp',t-.03,1); hitn(t,-5); ping(t+.02,(392,440,523,587)[i],-15,(-1)**i*.5); fx('metal_%d'%(i%2),t+.01,-15)
fx('whooshs',M.A1c-.05,-6); fx('swish_1',M.MO-.02,-9); hitn(M.MO,-3); hitn(w('a1','all')-.03,-5); thud(M.BO,3); hitn(M.BO,2); fx('braam',M.BO,1); fx('blastfar',M.BO+.05,-9)
# ---- the chain of events
fx('flap',M.B1-.20,0); fx('flap',M.B1-.10,-3,.4); fx('whooshl',M.B1-.22,-1); loopb(ENGO,M.B1,M.B1b,-3,.03,.05); loopb(WIND,M.B1,M.B1d,-2,.03,.06); P(shift(nrm(R('flap') if 'flap' in SF else MADE['flap'],.9),.5),M.PU,5); fx('el_snap',M.PU,0); thud(M.PU+.02,1); fx('creakw',M.PU+.10,-5); P(shift(nrm(R('el_rel'),.8),.8),M.PU+.15,-1)
fx('whooshl',M.B1b-.1,-3); fx('el_snap',M.SL-.04,-2); fx('metal_0',M.SL,-3,-.5); fx('metal_1',M.SL+.07,-5,.5); fx('el_rel',M.SL,0); fx('flap',M.SL+.2,-5,.6); fx('whoosh_2',M.SL+.15,-4,.5)
fx('whooshs',M.B1c-.1,-4)
for i in range(4): t=M.OP-.18+i*.085; fx('el_snap',t+.08,-1,(-.6,.6,-.3,.3)[i]); fx('metal_%d'%(i%2),t+.09,-5,(.6,-.6,.3,-.3)[i]); P(ring(1750+220*i,.5,.3),t+.10,-15)
hitn(M.OP+.16,-4)
fx('shimmer_0',M.B1d-.05,-8); P(far(nrm(R('blip'),.8),3000,1.6,.6),M.B1d+.05,0); loopb(nrm(lp(R('el_pow'),500),.6),M.B1d,M.ST,-16,.1,.1)
for i in range(5): P(far(nrm(R('blip2'),.8),4200,1.0,.4),M.B1d+.28+i*.155,-5-i,(-.5,.5)[i%2])
fx('whooshl',M.ST-.18,-1); fx('incoming',M.ST-.05,-2); loopb(WIND,M.ST,M.B2,1,.02,.05); fx('el_whis',M.ST+.05,-6)
# ---- one digs, one does not
amb('e_dawn',M.B2,M.B3,-25); fx('whoosh_1',M.B2-.1,-4); fx('incoming',M.DG-.55,-7,-.5); thud(M.DG,5); fx('blast3',M.DG+.02,-9,-.4); fx('e_slam',M.DG,-4); P(lp(nrm(R('e_scrub') if 'e_scrub' in SF else R('e_slam'),.7)[:int(1.1*SR)],700),M.DG+.10,-4,-.4)
for i in range(7): fx('tk',M.DG+.25+i*.08,-12,-.7+i*.2)
fx('bonk',M.DG+.45,-3); fx('uhoh' if 'uhoh' in SF else 'pop',M.DG+.50,-9); fx('el_whis',M.GR+.05,-8,.4); ping(M.BU-.36,1175,-12); ping(M.BU-.18,1480,-12); swell(M.BU+.10,.5,-5)
P(nrm(R('blast1'),.95),M.BU+.12,1); fx('subdrop',M.BU+.12,3); hitn(M.BU+.12,2)
# ---- thin, and air
loopb(lp(nrm(R('e_cabin'),.6),420),M.B3+.2,M.B3b,-22,.3,.1); fx('whoosh_2',M.B3+.28,-6); fx('e_shing',M.B3+.36,-7)
for i in range(3): P(ring(2350,.7,.5),M.TH+.02+i*.285,-9-3*i,.5); fx('glass_0',M.TH+.02+i*.285,-15-2*i,.5)
fx('whooshs',M.B3b-.1,-4); P(nrm(R('blastbig'),.95),M.B3b+.02,-3); swell(M.AIR+.10,1.15,2,1600); P(nrm(R('blast2'),.95),M.AIR+.08,3); thud(M.AIR+.08,5); hitn(M.AIR+.08,4); fx('el_rush',M.AIR+.02,3); fx('el_glass',M.AIR+.12,-4,.5)
for i in range(6): fx('wood_0',M.AIR+.10+i*.07,-5-i,(-1)**i*.7)
fx('whooshl',M.C1-.22,-1)
# ---- nine weeks
amb('e_office',M.C1,M.NV+.35,-22); D0=(M.C1b-M.C1-.55)/8.99
for i in range(9): t=M.C1+.25+D0*i; fx('paper_%d'%(i%2) if 'paper_0' in SF else 'swish_1',t+D0*.5,-1,(-1)**i*.3); fx('e_stamp',t+D0*.95,-7); fx('metal_%d'%(i%2),t+D0*.2,-9,(-1)**i*.7)
for i in range(14): fx('hit_0',M.C1+.3+i*.155,-15,(-1)**i*.6)
fx('e_valve',M.C1+.5,-9,.4); fx('zipup',M.C1+.9,-8,-.4); fx('sparkle_0',M.C1+.25+D0*5.6,-10); fx('slab',M.C1+.45,-3)
fx('flap',M.C1b+.05,-1); P(shift(nrm(R('flap') if 'flap' in SF else MADE['flap'],.9),.55),M.C1b+.22,2); fx('whoosh_2',M.C1b+.05,-4); fx('e_power',M.NV+.34,-6); fx('e_click',M.NV+.34,2); thud(M.NV+.35,-5); fx('e_click',M.NV+.62,2); thud(M.NV+.63,-3); fx('el_pow',M.NV+.40,-4)
# ---- 2017
amb('e_high',M.C2,M.C3,-24); loopb(lp(WIND,1400),M.C2,M.C3,-10,.2,.2); loopb(far(ENGO[:4*SR],900,1.2,.4),M.C2,M.C3,-15,.3,.3,-.3)
for i in range(14): fx('tickf',M.Y17-.50+i*.046,-9)
hitn(M.Y17+.14,-2); P(ring(880,1.2,.4),M.Y17+.14,-12); P(far(nrm(R('blastbig'),.95),2400,3.0,.5),M.FL1+.45,2); fx('blastfar',M.FL1+.46,1); thud(M.FL1+.46,1); fx('subdrop',M.FL1,-2)
# ---- the second of January
fx('whooshl',M.C3-.14,-3); fx('el_rush',M.C3b-.55,-5); hitn(M.JAN,-1); fx('braam',M.JAN,-4); hitn(M.JAN+.24,-4); loopb(SEA,M.C3b,M.D1,-15,.1,.2); fx('incoming',M.AG-.62,-2); fx('el_whis',M.AG-.62,-3); fx('heartbeat_0',M.C3b+.05,0)
P(nrm(R('blastbig'),.98),M.AG,6); P(nrm(R('blast1'),.95),M.AG+.02,2); fx('subdrop',M.AG,5); fx('subdrop',M.AG+.5,3); thud(M.AG+.50,6); fx('el_rush',M.AG+.44,1); fx('tinnitus',M.AG+.3,-23); P(far(nrm(R('blastbig'),.95),1200,4.0,.6),M.AG+.5,-2)
# ---- ten minutes across
loopb(SEA,M.D1,M.D3,-12,.3,.4); fx('whoosh_3',M.D1-.06,-4); hitn(M.FAR,-4); ping(M.FAR+.02,1047,-13); fx('boing_0',M.D1b+.06,-13); thud(M.D1b+.32,1); fx('e_click',M.WK-.25,2)
for i in range(int((M.TM+.85-M.WK+.25)/.205)): t=M.WK-.25+i*.205; fx('tk',t,-6,(-1)**i*.4); fx('slab',t,-14 if i%2 else -12)
P(ring(2093,.9,.5),M.TM+.85,-8); ping(M.TM+.87,2093,-9)
# ---- ships
fx('whooshs',M.D2-.1,-4); fx('truckhorn',M.D2+.25,-11,-.5); P(far(shift(nrm(R('truckhorn'),.9),.42),1400,2.4,.5),M.D2+.15,-1,-.2); loopb(nrm(shift(R('putt'),1.7),.7),M.D2+.1,M.D3-.1,-9,.3,.3,.5); loopb(nrm(shift(R('putt'),2.05),.7),M.D2+.3,M.D3-.1,-12,.3,.3,-.4)
for i in range(5): fx('splash_%d'%(i%2),M.D2+.4+i*.62,-13,(-1)**i*.6)
hitn(M.SH,-4)
# ---- grey water
loopb(SEA,M.D3+.1,M.E1-.05,-7,.5,.25); loopb(lp(WIND,700),M.D3+.1,M.E1-.05,-10,.5,.25); P(far(nrm(R('e_bell') if 'e_bell' in SF else ring(440,2.),.7),1400,2.4,.5),M.D3+.35,-12); fx('heartbeat_0',M.NO-.35,-3)
# ---- twenty-five years
fx('whooshs',M.E1-.08,-6)
for i in range(25): fx('tk',M.E1+.04+i*.016,-13,-.7+i*.056)
for t,g in ((M.RR-.14,1),(M.RR+.12,4)): thud(t,g-2); fx('blast3',t,-7); hitn(t,g-3); fx('e_fire',t,-12)
fx('whooshs',M.E1b-.1,-3); amb('e_office',M.E1b,M.E2,-27); fx('pop',M.MSG,0); hitn(M.MSG,-3); P(far(nrm(R('blastbig'),.9),3000,1.0,.3)[:int(1.2*SR)],M.MSG+.05,-9); fx('msg',M.MSG+.06,-7)
# ---- the picture from the air
fx('el_radio',M.E2-.02,-60); fx('el_rewind',M.E2-.16,-3); fx('e_scratch',M.E2-.12,-5); loopb(nrm(hp(lp(np.random.default_rng(3).standard_normal(3*SR),5200),700),.25),M.E2,M.E3,-20,.05,.08); loopb(nrm(lp(ENGO,500),.7),M.E2,M.E3,-12,.1,.1); fx('radar',M.E2+.1,-9); P(far(nrm(R('blastbig'),.9),700,3.0,.5),M.E2+.15,-4)
fx('whoosh_1',M.TW-.25,-7); fx('blip',M.TW+.12,-2); fx('blip2',M.TW+.28,-1); fx('e_click',M.TW+.36,1); ping(M.SD-.24,740,-11); ping(M.SD-.10,932,-12)
# ---- everybody
fx('whooshs',M.E3-.08,-4); fx('phonebuzz',M.E3+.05,-4,-.5); fx('phonebuzz',M.E3+.30,-6,.5); amb('e_crowd',M.E3,END,-20)
for i,t in enumerate((.10,.22,.31,.45,.58,.66)): ping(M.E3+t,(1319,1568,1175,1760,1397,1976)[i],-15,(-1)**i*.7,.35)
hitn(M.WT,0); thud(M.WT,-1); fx('heartbeat_0',M.WT+.25,2); swell(END,.55,0,1600); loopb(ENG,END-.45,END,-2,.4,.001)
# ---- small silences before the hits
t_=np.arange(X_['N'])/SR; hole=lambda a,b,d:1-d*np.clip((t_-a)/.02,0,1)*np.clip((b-t_)/.004,0,1); hh=np.ones(X_['N'])
for a,b,d in ((M.H2-.05,M.H2-.004,.7),(M.BO-.08,M.BO-.004,.8),(M.TEN+.26,M.TEN+.334,.8),(M.BU+.05,M.BU+.116,.9),(M.AIR+.01,M.AIR+.076,.95),(M.AG-.17,M.AG-.004,.985),(M.NV+.58,M.NV+.616,.7),(M.RR+.06,M.RR+.116,.8)): hh*=hole(a,b,d)
dip=lambda a,b,g:1-(1-g)*np.clip((t_-a)/.06,0,1)*np.clip((b-t_)/.10,0,1)
X_['F']*=hh[:,None]; X_['B']*=hh[:,None]
def voice(q,x):
    x=hp(x,70); x=x+lp(x,170)*.20+(hp(x,1900)-hp(x,4600))*.34+hp(x,5200)*.18; mx=np.abs(x).max(); x=np.tanh(x/mx*1.5)*mx/1.5*1.1; i=q['id']
    if i in ('h1','h2'): return conv(x,.7,.06,4200)
    if i=='d3': return conv(x,1.6,.12,2600)
    if i=='e2': return x
    return conv(x,.5,.03,4200)
for k,wd_ in (('B',1.6),('F',1.4)):
    z=X_[k]; m_=(z[:,0]+z[:,1])/2; s_=(z[:,0]-z[:,1])/2; s_=s_-lp(s_,160); X_[k]=np.stack([m_+s_*wd_,m_-s_*wd_],1)
finish(voice,.29,.25)
for q in X_['J']['lines']: # how far each line stands above everything else
    a,b=int(q['start']*SR),int(q['end']*SR); v=X_['V'][a:b]*1.3; d=X_['B'][a:b]*.35*.45+X_['F'][a:b]*.33*.36; on=np.abs(v).max(1)>.02; print(q['id'],'%.1f'%(20*np.log10(np.sqrt((v[on]**2).mean())/np.sqrt((d[on]**2).mean()))),end='  ')
print()
