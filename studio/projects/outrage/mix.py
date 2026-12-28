"""score, effects and voices of "To be educated is to be outraged". reads build/lines.json (from lines.py), writes build/mix.wav"""
import json,subprocess,wave,sys,os,glob,re,numpy as np; sys.path.insert(0,'audio')
from dsp import lp,hp
S=48000; P='projects/outrage'; M='/root/media/musicdl/'; J=json.load(open(P+'/build/lines.json')); LN={q['id']:q for q in J['lines']}; END=J['duration']; PRE='--pre' in sys.argv
def rd(f,ch=1): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32); return x.copy().astype(float) if ch==1 else x.reshape(-1,2).copy().astype(float)
s=lambda i:LN[i]['start']; e=lambda i:LN[i]['end']; cl=lambda x:re.sub(r"[^a-z0-9']",'',x.lower())
def w(i,x,n=0): a=[q for q in LN[i]['words'] if cl(q[0]).startswith(x)]; return a[min(n,len(a)-1)][1]
db=lambda v:10**(v/20); N=int((END+4)*S); V=np.zeros((N,2)); B=np.zeros((N,2)); F=np.zeros((N,2)); SF={}
for p in ('projects/%s/sfx/*.wav'%k for k in ('khunia','darshan','signal','sarkari','punch','hanoi','heist','chalk')):
    for f in glob.glob(p): SF[os.path.basename(f)[:-4]]=f
C={}
def put(D,x,t,g=1.,pan=0.):
    a=int(max(0,t)*S); x=x if x.ndim==2 else np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414; n=min(len(x),N-a); D[a:a+n]+=x[:n]*g
def conv(x,d,k,damp=4000,seed=3): n=int(d*S); ir=np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/S/(d/5)); ir=lp(ir,damp); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; Q=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,Q)*np.fft.rfft(ir,Q),Q)[:m]; o=np.zeros(m); o[:len(x)]=x; return o+y*k
rng=np.random.default_rng(7)
# ---- sounds made for this film
T=lambda d:np.arange(int(d*S))/S
def burn(d=2.6): t=T(d); n=rng.standard_normal(len(t)); env=np.clip(t/.25,0,1)*np.exp(-np.clip(t-.5,0,9)*1.5); lo=lp(n,260)*3.2; hi=hp(lp(n,5200),1400)*.5*(rng.random(len(t))>.0); cr=np.zeros(len(t)); ix=rng.integers(0,len(t)-400,160); 
def burn(d=2.6):
    t=T(d); n=rng.standard_normal(len(t)); env=np.clip(t/.22,0,1)*np.exp(-np.clip(t-.6,0,9)*1.4); x=lp(n,300)*3.0+hp(lp(n,5000),1500)*.45
    for i in rng.integers(0,len(t)-500,150): k=int(rng.integers(40,300)); x[i:i+k]+=rng.standard_normal(k)*np.exp(-np.arange(k)/k*5)*rng.uniform(.6,2.2)
    return x*env*.22
def flap(d=.09): t=T(d); return (hp(rng.standard_normal(len(t)),900)*np.exp(-t*70)*.5+np.sin(2*np.pi*170*t)*np.exp(-t*48)*.7)*.5
def slab(f=62,d=.7): t=T(d); return np.tanh((np.sin(2*np.pi*(f*t+26*(1-np.exp(-t*24))/24*2))*np.exp(-t*7)+lp(rng.standard_normal(len(t)),900)*np.exp(-t*34)*.9)*1.5)*.6
def whoosh(d=1.0,lo=300,hi=2600,rev=False):
    t=T(d); n=rng.standard_normal(len(t)); k=np.sin(np.pi*np.clip(t/d,0,1))**2; a=lp(hp(n,lo),hi); b=lp(hp(n,lo*2.2),min(9000,hi*2.4)); x=(a*(1-k*.6)+b*k*.7)*k; return (x[::-1] if rev else x)*.32
def ring(d=.9): t=T(d); return (np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*.18*(np.clip(t/.01,0,1)*np.clip((d-t)/.02,0,1))
def rise(d=3.,f0=70,f1=300): t=T(d); f=f0*(f1/f0)**(t/d); ph=2*np.pi*np.cumsum(f)/S; return (np.sin(ph)+.5*np.sin(2.01*ph)+.3*lp(rng.standard_normal(len(t)),1500))*(t/d)**2*.22
def ticks(n,d,f=2100,acc=1.): x=np.zeros(int((d+.1)*S)); t=T(.03); c=np.sin(2*np.pi*f*t)*np.exp(-t*220)*.4; [x.__setitem__(slice(int(d*(i/n)**acc*S),int(d*(i/n)**acc*S)+len(c)),x[int(d*(i/n)**acc*S):int(d*(i/n)**acc*S)+len(c)]+c) for i in range(n)]; return x
MADE=dict(burn=burn(),flap=flap(),slab=slab(),slabl=slab(44,1.2),whoosh=whoosh(),whooshl=whoosh(1.9,180,1600),whooshs=whoosh(.45,500,4200),phonering=ring(),rise=rise(),risel=rise(4.6,50,260),ticks=ticks(60,2.4,2300,.7),tickf=ticks(26,3.0,1700,1.),windfall=whoosh(2.6,200,2200))
def fx(n,t,g=-14,pan=0.):
    if n not in C: C[n]=MADE[n] if n in MADE else (rd(SF[n]) if n in SF else None)
    if C[n] is None: print('no sound',n); C[n]=np.zeros(10)
    put(F,C[n],t,db(g),pan)
def amb(n,a,b,g):
    x=rd(SF[n]); L0=len(x)/S; t=a
    while t<b-.5: y=x[:int(min(len(x),(b-t+.6)*S))].copy(); k=min(len(y),int(.6*S)); y[-k:]*=np.linspace(1,0,k); y[:2000]*=np.linspace(0,1,min(2000,len(y))); put(F,y,t,db(g)); t+=max(1,L0-1.2)
def mus(f,src,a,b,lv=1.,fi=1.,fo=1.4,eq=None):
    x=rd(M+f+'.mp3',2); 
    if src*S>len(x)*.8: src=0
    y=x[int(src*S):int((src+b-a+fo*.5)*S)]
    if len(y)<int((b-a)*S): y=np.concatenate([y,x[:int((b-a+fo*.5)*S)-len(y)]])
    if eq: y=np.stack([eq(y[:,0]),eq(y[:,1])],1)
    n=len(y); z=y[np.abs(y).max(1)>.002]; y=y*(.085*lv/np.sqrt((z**2).mean()+1e-9)); tt=np.arange(n)/S; y=y*(np.clip(tt/max(fi,.01),0,1)*np.clip((n/S-tt)/max(fo,.01),0,1))[:,None]; put(B,y,a)
tel=lambda x:lp(hp(x,420),2900)*1.5
def voice(q):
    x=rd(f"{P}/vo/{q['id']}.wav"); k=q['who']
    if k=='col': return conv(x+lp(x,260)*.4,1.5,.16,2600)*1.02
    if k=='hol': return np.tanh(tel(x)*1.7)*.62
    if k=='agt': return conv(hp(x,130),.3,.07,5200)
    if k in('ask','ma2'): return conv(hp(x,80),.7,.16,4200)
    return x+lp(x,230)*.2+hp(x,5200)*.12
if not PRE:
    for q in J['lines']: x=voice(q); r=np.sqrt((x[np.abs(x)>.01]**2).mean()); put(V,x*(.105/r),q['start'])
tR=w('a3','whole')+.1; tT=e('a4')-.1
# ================= SCORE
mus('Wholesome',0,0,tR+.05,.95,.3,.05); mus('horror/Oppressive Gloom',18,tR+.5,tT+.2,1.05,1.0,.3); mus('sb/Unraveling',0,tT+.1,s('b1')+1.5,1.15,.1,2.2)
mus('sb/PassageOfTime',4,s('b1')-1.0,s('b3')-.2,.85,1.6,1.0); mus('sb/MemoriesOfStone',10,s('b3')-.4,w('b4','writes',1)-.6,.8,.8,.5); mus('horror/Himalayan Atmosphere',16,s('b5')-.7,e('b7')+.5,1.05,.7,.8); mus('sb/sb_whatwedontsay',2,s('b8')-.5,s('c1')+1.0,.9,.8,1.4)
mus('Chase Pulse',6,w('c1','but')-.3,s('c2')+.5,1.05,.3,.5); mus('Waltz of Treachery',2,s('c2')+.2,s('c4')-.1,1.0,.2,.15); mus('Investigations',6,w('c4','mostly')-.1,s('d1')+.2,.85,.2,.8)
mus('Vadodora Chill Mix',8,s('d1')-.3,s('d2')-.3,.75,.5,.2); mus('Local Forecast - Elevator',3,s('d2')-.35,w('d3','human')-.1,.9,.1,.4,tel); mus('Pixel Peeker Polka - faster',2,s('d4')-.3,s('d5')-.2,.95,.05,.1); mus('At Rest',4,s('d5')-.1,s('d6')-.2,.8,.6,.6); mus('sb/PassageOfTime',60,s('d6')-.3,e('d6')+.6,1.0,.5,1.0); mus('Crypto',12,s('d7')-.3,s('e1')-.2,.9,.8,.6)
mus('sb/sb_childhood',6,s('e1')-.4,w('e3','finds')-.1,.7,1.0,.6); mus('Rising Tide',20,w('e3','finds')-.2,s('e4')-.5,.95,.4,.5); mus('Reminiscing',2,w('e4','just')+.3,s('f1')-.1,.75,.8,.8)
mus('sb/GoldenHour',6,s('f1')-.4,s('f2')-.05,.95,.8,.1); mus('Disquiet',4,s('f2')+.2,s('f4')-.2,.95,.3,.6); mus('Investigations',30,s('f4')-.2,s('f5')-.5,.8,.5,.6); mus('horror/ShadowsAndDust',8,s('f5')-.4,w('f5','leaves')+1.2,1.0,.8,1.4); mus('sb/sb_hiraeth',4,w('f5','leaves')+.9,s('g1')-.5,.8,1.4,1.4)
mus('Heartwarming',2,s('g1')-.3,w('g2','small')-.8,.8,.4,.1); mus('Marty Gots a Plan',4,s('g4')-.2,s('g5')-.1,.9,.2,.3); mus('Dhaka',6,s('g5')-.3,w('g5','stop')-.2,.9,.4,.08); mus('Bittersweet',2,s('g6')-.4,e('g7')+1.0,.85,.8,.6)
mus('Impact Prelude',2,s('h1')+.3,s('h2')+.2,1.1,.8,.4); mus('horror/Drums of the Deep',14,s('h2')-.1,s('h3')-.15,1.3,.2,.08); mus('Chase Pulse',30,s('h3')-.2,w('h3','nothing')-.3,.95,.1,.5); mus('horror/Static Motion',30,s('h4')-.2,s('h5')-.4,.9,.3,.4); mus('Andreas Theme',2,s('h5')-.3,w('h5','nothing')-.6,.75,.5,.8); mus('horror/Satiate - only strings',4,w('h5','nothing')-.3,s('i1')-.8,.85,.8,1.0)
mus('sb/AKindOfHope',0,s('i1')-.6,s('i4')-.2,1.0,1.2,1.0); mus('sb/sb_beyondthesewalls',24,s('i4')-.4,s('i6')-.2,.75,.8,1.0); mus('Touching Moments Four - Melody',2,s('i6')-.3,s('j1')-.2,.95,.8,1.2); mus('sb/HymnToTheDawn',2,s('j1')-.5,END,1.2,1.4,3.4)
# ================= PLACES
amb('birds',0,tR,-27); amb('wind',tR+.4,s('b1'),-24); amb('sea',s('b1')+1.2,s('b3'),-21); amb('wind',s('c1'),s('c2'),-26); amb('typing',s('c4')+2.4,s('d1')-.2,-27); amb('auto',s('d1')-.3,s('d2')-.5,-34); amb('typing',s('d7')-.3,w('d7','somewhere')+.8,-27); amb('crickets',s('f3'),s('f4')-.3,-32); amb('birds',s('f1')-.3,s('f2')-.2,-27); amb('birds',s('f5')-.4,w('f5','poison')-.2,-24); amb('wind',w('f5','leaves'),s('g1')-.6,-22); amb('fire',s('h1')-.1,s('h3')-.3,-17); amb('fire',s('h5'),s('i1')-1,-29); amb('fire',s('i1')-.6,s('i4')-.4,-24); amb('wind',s('j1')-.4,s('j3')-.8,-27); amb('birds',s('j3')+1.5,END-2,-28)
# ================= MOMENTS
fx('pageflip',w('a3','page')-.1,-12); fx('rise',tR-3.0,-13); fx('burn',tR,-3); fx('slabl',tR,-4); fx('whooshl',tR+.1,-9)
for i in range(16): fx('flap',tR+.35+i*.13+.05*(i%3),-11-i*.3,(-.6,.5,-.2,.7)[i%4])
fx('low',w('a4','uglier')-.2,-15)
for i in range(8): fx('slab',tT+.24+i*.055,-9+(i==7)*2,-.5+i*.14)
fx('ticks',tT+.5,-20); fx('whooshl',tT+2.1,-7); fx('low',tT+3.5,-13)
fx('pageflip',s('b1')-.5,-13); fx('creak',s('b1')+3.4,-19,.3); fx('splash',s('b2')+4.2,-18,.2); fx('splash',s('b2')+5.6,-20,-.3); fx('coo',w('b2','parrots')-.2,-16,.4); fx('wings',w('b2','parrots')+.3,-15,.2); fx('squeak',w('b2','parrots')+1.0,-24,-.2); fx('pat',w('b2','balls')+.4,-18)
fx('shimmer',s('b3')+.4,-17,-.3); fx('sting' if 'sting' in SF else 'low',w('b3','cut')-.05,-15); fx('drop',w('b3','cut')+1.0,-12); fx('drop',w('b3','cut')+1.55,-14)
for i in range(7): fx('snips' if i%2 else 'pencil',w('b4','how')+i*.62,-22)
fx('low',s('b5')-.4,-12); fx('suck',e('b5')-.9,-16); fx('slab',w('b6','done')+.1,-9,-.2); fx('slab',w('b6','done')+.22,-9,.2)
for i in range(10): fx('step',w('b7','fifty')-.2+i*.1,-12+.2*i,(-.4,.4)[i%2])
fx('slabl',w('b7','subjugated')-.1,-9); fx('whooshl',w('b7','subjugated')-.3,-16)
for i in range(8): fx('pat',w('b8','thank')-.12+i*.05,-15,-.35+i*.1)
fx('whooshl',w('b8','plan')-1.1,-11); fx('slabl',w('b8','plan')+.05,-6)
fx('shut',s('c1')-.05,-8); fx('whooshl',w('c1','but')-.2,-9); 
for i in range(6): fx('whooshs',w('c1','but')+.7+i*.62,-14,(-.7,.7)[i%2])
fx('curtain',s('c2')+.1,-12); fx('fire',w('c2','dressed'),-20); fx('reveal',w('c2','dressed')-.1,-13)
for i,k in enumerate(('opportunity','efficiency','innovation','convenience','progress','serve')): fx('clink',w('c3',k)-.3-(.5 if k=='serve' else 0),-13); fx('whooshs',w('c3',k)-.45-(.5 if k=='serve' else 0),-15); fx('bell2' if i%2 else 'ok',w('c3',k)-.05-(.5 if k=='serve' else 0),-19)
fx('low',s('c4')-.2,-13); fx('tk',w('c4','mostly')-.15,-9); fx('tk',w('c4','mostly')-.06,-12); [fx('stampbig',w('c4',k)-.1,-16) for k in('script','target','bonus')]
fx('phonering',s('d1')+1.4,-22); fx('phonering',s('d1')+3.4,-20); fx('whooshl',s('d2')-.6,-9); fx('thunk' if 'thunk' in SF else 'shut',w('d3','branch')-.25,-6); fx('nope',w('d3','branch')+.35,-15)
fx('whooshs',s('d4')-.35,-7); fx('kaching',w('d4','lotto')-.35,-10); fx('crowdrun' if 0 else 'happy',w('d4','lotto')-.2,-17); [fx('pat',w('d4','lotto')-.2+i*.09,-15,(-.5,.5)[i%2]) for i in range(10)]
[fx('slab',w('d5','one')+.1+i*.09,-11,-.3+i*.12) for i in range(6)]; fx('slabl',w('d5','lottery')-.05,-7); fx('paper2',w('d5','lottery')-.4,-12)
fx('risel',s('d6')-.1,-14); fx('ticks',s('d6')+.2,-17); fx('low',w('d6','million')+.3,-10); fx('whooshs',w('d6','filled')-.75,-10); fx('tickf',w('d6','minute')-.3,-17); fx('tickf',w('d6','minute')+2.6,-15); fx('bell',w('d6','seventy')+.5,-12)
fx('risel',w('d7','somewhere')-.6,-13); fx('whooshl',w('d7','somewhere')-.2,-15); fx('ticks',w('d7','this')-.2,-18); fx('idea',w('d7','up')-.1,-16)
fx('bloom',w('e1','number')-.2,-15); fx('heartbeat',w('e1','shakes')-.2,-15); fx('slide',w('e2','talks')-.1,-13); fx('slab',w('e2','talks')+.25,-12); fx('risel',w('e3','finds')-.9,-13); fx('whooshl',w('e3','finds')+.2,-12); fx('bell',w('e3','more')+.1,-13); fx('low',w('e4','watched')+.4,-12); fx('whooshl',w('e4','watched')-.9,-17)
fx('fall',w('f1','plant')-1.1,-19); fx('thump',w('f1','plant')-.12,-13); fx('bloom',w('f1','plant')+.1,-15); [fx('pat',w('f1','plant',1)-.1+i*.06,-16,-.3+i*.15) for i in range(5)]; fx('bloom',w('f1','plant',1)+.1,-13)
fx('crack' if 'crack' in SF else 'snip',s('f2')+.1,-9); fx('unravel' if 'unravel' in SF else 'paper2',w('f2','became')-.1,-10); fx('stampbig',w('f3','court')-.3,-9); fx('whooshl',w('f3','patent')-.9,-13); [fx('slab',w('f3','eighty')-.1+i*.05,-11,-.2+i*.07) for i in range(7)]
[fx('mark',w('f4','if')+i*.22,-17,(-.4,.4)[i%2]) for i in range(5)]; fx('slabl',w('f4','what')+.02,-10)
fx('falcon' if 'falcon' in SF else 'engine',w('f5','poison')-1.0,-20,-.4); fx('engine',w('f5','poison')-1.2,-13); fx('wind',w('f5','poison')+.2,-14); fx('whooshl',w('f5','leaves')-.4,-15)
fx('idea',s('g1')+.4,-20); fx('hum',s('g1')+.8,-26); fx('creak',w('g2','paperwork')-.7,-16); fx('whooshs',w('g2','small')-1.1,-9); fx('windfall',w('g2','small')-.75,-7); fx('slabl',w('g2','insurance')-.12,-6); fx('marker_l' if 'marker_l' in SF else 'mark',w('g2','loses')-.3,-10)
fx('stampbig',w('g3','seventy')-.05,-13); fx('stampbig',w('g3','job')-.3,-10); fx('uhoh',w('g3','job')+.7,-21)
fx('tk',w('g4','human')-.15,-11); [fx('clink',w('g4','paid')+.2+i*.19,-14,(-.6,.1,.6)[i%3]) for i in range(14)]; [fx('slab',w('g4','sixty')+.1+i*.05,-11,-.3+i*.07) for i in range(9)]
fx('whooshl',w('g5','this')-.3,-9); fx('falcon' if 0 else 'whooshl',w('g5','this')+1.0,-14); [fx('paper2',w('g5',"india's")+.6+i*.4,-19,(-.5,.5)[i%2]) for i in range(6)]; fx('slabl',w('g5','stop')+.12,-2); fx('boom',w('g5','stop')+.12,-9)
[fx('bite' if 'bite' in SF else 'pat',w('g6','just')-.2+i*(w('g6','bread')+.4-w('g6','just'))/11.5,-15,-.5+i*.09) for i in range(12)]; [fx('clink',w('g6','just')+i*(w('g6','bread')+.4-w('g6','just'))/11.5,-20,-.5+i*.09) for i in range(12)]
fx('bloom',s('g7')-.2,-17); fx('whooshl',w('g7','small')-1.2,-12); fx('suck',e('g7')-.2,-11)
fx('match' if 'match' in SF else 'ignite',e('g7')+1.2,-9); fx('ignite',w('h1','wonderful')-.35,-7); fx('burn',w('h1','wonderful')-.3,-6); [fx('slab',w('h1','waking')-.25+i*.06,-10) for i in range(5)]
for i,k in enumerate(('trick','sales','fool')): fx('flap',w('h2',k)-.1,-7); fx('low',w('h2',k),-13)
fx('risel',s('h3')-4.9,-11); fx('like' if 'like' in SF else 'ok',s('h3')+.1,-13); [fx('likes' if 'likes' in SF else 'ok',w('h3','thousands')-.2+i*.8,-15,(-.4,.4)[i%2]) for i in range(3)]; fx('fall',w('h3','nothing')-.2,-13); fx('low',w('h3','nothing'),-12)
[fx('slab',w('h4','noise')-.05+i*.05,-9) for i in range(5)]; fx('horn2' if 'horn2' in SF else 'trap',s('h4')+.2,-20); [fx('pat',w('h4','footnotes')-.1+i*.05,-16,(-.5,.5)[i%2]) for i in range(16)]
fx('clink',s('h5')+.6,-17,.3); fx('clink',w('h5','dinner')+.2,-17,-.3); fx('low',w('h5','nothing')-.3,-12); fx('drip' if 'drip' in SF else 'drop',w('h6','water')+.1,-12); fx('drop',w('h6','water')+.9,-15)
fx('match' if 'match' in SF else 'ignite',s('i1')-1.1,-12); fx('ignite',w('i1','burn')-.6,-17); [fx('clink',w('i2','glass')-.25+i*.2,-13,(-.3,.3)[i%2]) for i in range(4)]; fx('shut',w('i2','glass')+.75,-15); [fx('step',w('i2','carry')-.3+i*.45,-19) for i in range(6)]; fx('shimmer',s('i3')+.2,-18)
fx('tk',s('i5')-.5,-14); fx('low',e('i5')+.05,-16); fx('burn',w('i6','budget')+.4,-14); fx('glow' if 'glow' in SF else 'bloom',s('i6')+.4,-13); fx('whooshl',s('i7')-.1,-12); fx('reveal',w('i7','question')-.2,-12)
fx('low',s('j1')-.4,-14); [fx('match' if 'match' in SF else 'ignite',w('j2','go')+.1+i*.55,-19,(-.6,.5,.2,-.3)[i%4]) for i in range(7)]; fx('burn',s('j3')-.75,-9); fx('glow' if 'glow' in SF else 'bloom',s('j3')-.4,-11); fx('whooshl',w('j3','look')+.9,-12); fx('reveal',e('j3')+2.7,-13)
# ================= MIX: everything steps back when somebody speaks
m=np.abs(V).max(1); k=int(.02*S); env=np.sqrt(np.convolve(m**2,np.ones(k)/k,'same'))[::480]; g=np.ones(len(env)); y=0.
for i,v in enumerate(env): z=min(1,v/.03); y=y+(z-y)*(.4 if z>y else .03); g[i]=y
g=np.interp(np.arange(len(m)),np.arange(len(g))*480,g)[:,None]; X=V*1.3+B*.92*(1-.64*g)+F*.95*(1-.5*g); X=X[:int(END*S)]; X/=max(1e-6,np.abs(X).max()); X=np.tanh(X*1.05)/np.tanh(1.05)*.98; k=int(.8*S); X[-k:]*=np.linspace(1,0,k)[:,None]
def wr(f,X): h=wave.open(f,'wb'); h.setnchannels(2); h.setsampwidth(2); h.setframerate(S); h.writeframes((np.clip(X,-1,1)*32767).astype('<i2').tobytes()); h.close()
wr(P+'/build/raw.wav',X); r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',P+'/build/raw.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); G=-14-I
subprocess.run(['ffmpeg','-y','-v','error','-i',P+'/build/raw.wav','-af',f'volume={G+.5}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=80:level=false,aresample=48000','-ar','48000',P+'/build/mix.wav'],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',P+'/build/mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; print('mix',re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1],'LUFS  LRA',re.findall(r'LRA:\s+([\d.]+)',r)[-1],' peak',re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1],' voice over bed',round(20*np.log10(np.sqrt((V[m>.02]**2).mean())/np.sqrt(((B*.92*(1-.64*g)+F*.95*(1-.5*g))[m[:]>.02]**2).mean())*1.3),1) if not PRE else '')
