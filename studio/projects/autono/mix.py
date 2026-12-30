import sys; sys.path.insert(0,'tools'); from fmix import *; import glob as _g
END=init('autono'); SF=X_['SF']; X_['tail']=.03; X_['carve']=.55
for k in ('air','bell','boing','boom','cheer','city','click','coins','door','footstep','gasp','glass','gong','hit','impact','metal','paper','riser','shimmer','splash','stamp','swish','whoosh','wood','heartbeat'):
    for i,f in enumerate(sorted(_g.glob(f'audio/sfxlib/{k}/*.wav'))): SF[f'{k}_{i}']=f
S_=lambda i,d=.18: s(i)-d
N=[w('a2','no',i) for i in range(3)]; A2=N[0]-.05; A3=S_('a3',.14); RU=w('a3','so')-.12; A4=S_('a4',.10); A4b=w('a4','swap')-.06; B1=S_('b1',.16); B1b=w('b1','thirty')-.12; B2=S_('b2',.16); C1=S_('c1',.16); C1b=w('c1','the')-.10; C1c=w('c1','the',1)-.08; C2=S_('c2',.18); C2b=w('c2','and')-.08; C2c=w('c2','and',1)-.06; C3=S_('c3',.18); D1=S_('d1',.16); D2=S_('d2',.14); D3=S_('d3',.14); TE=w('d3','what')-.15; M=[w('d4','no',i) for i in range(3)]; D4=M[0]-.06; E1=S_('e1',.18); E1b=w('e1','drivers')-.16; E2=w('e2','and')-.22; E3=S_('e3',.14); E3b=w('e3','and')-.12; F1=S_('f1',.22); F1b=w('f1','he',1)-.16; F2=S_('f2',.16)
SH=json.load(open(X_['P']+'/build/shout.json')); sh=lambda k:SH[k]['t']
# ---- score: Indian grooves for the day, a hush for the lane, and the last bars run into the first
BAR=60/112*4; j0=8*BAR; g_='el_groove'; YD=w('a4','driver')-.03     # one groove, always entered on a bar; it stops dead for every joke
mus(g_,j0,0,A3+.02,1.25,.004,.05); mus(g_,j0+BAR*3,RU,A4b-.02,.95,.01,.02); mus(g_,BAR*11,YD,B1b+.02,1.25,.004,.06); mus(g_,BAR*13,w('b1','easy')-.03,B2+.02,1.3,.004,.05)
mus('Disquiet',12,B2+.15,C2+.05,.72,.5,.25); mus('Opium',20,C2-.02,C2b+.04,.95,.05,.08); mus('Local Forecast - Elevator',6,C2b,w('c2','wait',1)+.05,.82,.03,.10); mus('Investigations',6,C3,D1+.02,.85,.1,.10)
mus(g_,BAR*8,w('d1','finally')-.03,D2+.02,1.25,.004,.06); mus(g_,BAR*2,D2+.02,D3+.05,.85,.05,.10); mus('Sneaky Snitch',1.4,D3,D4-.36,1.05,.05,.04); mus(g_,BAR*12,M[2]-.02,E1+.06,1.4,.004,.10)
mus('Marty Gots a Plan',4,E1,E1b+.06,.85,.05,.08); mus(g_,BAR*15,w('e1','tuesday')-.03,E2+.05,1.2,.004,.08); mus('Investigations',30,E2,E3+.02,.80,.08,.10); mus('Rising Tide',36,E3,F1+.10,1.10,.10,.25); mus('el_dusk',6.0-(F1b-F1),F1,F2+.18,1.30,.35,.35); mus(g_,j0-(END-F2),F2-.04,END,1.25,.12,.004)
# ---- the street never sleeps
for a,b,g in ((0,B2,-17),(C2,C2b,-16),(D1,D3+.3,-18),(E1b,E3,-19),(F2,END,-17)): amb('e_street',a,b,g)
amb('e_lane',B2-.1,C2+.1,-10)
amb('birds',A3,A4,-26); amb('crickets',B2,C2,-21); amb('wind',B2,C2,-27); amb('crickets',C2c,C3+.1,-15); amb('crickets',F1,F2,-22)
# ---- the hook: an auto, a horn, three doors shut
fx('putt_idle',0,-19,-.3); fx('peeppeep',.05,-9,-.3); fx('truckhorn',1.02,-17,.6); fx('note0' if 'note0' in SF else 'paper_0',.12,-13,.4); r=w('a1','rejected')-.05; fx('hit_0',r,-11); fx('bonk',r,-9); fx('slidewhist',w('a1','man')-.15,-19)
for i,t in enumerate(N): fx('door_%d'%(3+i*4),t-.02,-6+i,(-.3,.3,0)[i]); fx('dhol',t-.04,-9,(0,.2,-.2)[i]); fx('subdrop',t,-13); fx('swish_%d'%(i+2),t-.12,-11)
fx('peep3',N[2]+.30,-15,.5)
# ---- on the pavement
fx('whoosh_4',A3-.16,-12); fx('pop',A3+.12,-10); fx('zipup',A3+.35,-19); fx('pop',A3+1.42,-9); fx('msg',A3+1.45,-15); fx('autopass',A3+.5,-17,-.6); fx('peep',A3+1.2,-17,.6); fx('swish_4',RU-.08,-10); fx('gasp_0',RU+.05,-16); fx('hit_0',w('a3','rude')-.03,-10); fx('uhoh',w('a3','right')+.12,-15)
# ---- swap
fx('el_snap',w('a4','okay')-.02,-9); fx('el_spin',A4b-.05,-5); fx('zipup',A4b,-13); fx('whoosh_1',A4b+.05,-8); fx('shimmer_0',A4b+.42,-17); fx('pop',A4b+.46,-7); k=w('a4','today')-.04; fx('dhol',k,-9); fx('dhol',w('a4','driver')-.04,-6); fx('peeppeep',w('a4','driver')+.32,-10,-.2)
# ---- ride one
fx('putt_go',B1-.10,-10,-.1); fx('putt',B1+1.6,-17); fx('whoosh_2',B1-.12,-13); fx('peep',B1+.9,-14,.4); y=w('b1','yes')-.03; fx('dhol',y,-8); fx('idea',y,-13); fx('truckhorn',y+.35,-21,.7); fx('ticks' if 'ticks' in SF else 'blip2',B1b,-14)
for i in range(9): fx('click_1',B1b+.06*i,-14)
z=w('b1','easy')-.04; fx('kaching',z,-6); fx('coins_0',z+.12,-10,-.3); fx('coins_1',z+.35,-11,.4); fx('happy',z,-15)
# ---- the lane
fx('skid',B2-.25,-14); fx('putt_off',B2+.05,-11); fx('moo',B2+1.15,-10,.55); nb=w('b2','nobody')-.1; fx('ghanti',B2+.75,-20,.6); fx('swish_1',B2+.72,-20,-.4); fx('swish_2',B2+1.72,-20,.4); fx('hit_0',nb,-10); fx('subdrop',nb,-10); fx('curious',nb+.35,-15)
# ---- empty
fx('putt_go',C1-.05,-13,.2); fx('putt',C1+.6,-20); fx('wind',C1,-20); em=w('c1','empty')-.06; fx('sadbone',em,-13); fx('hit_0',em,-13); of=w('c1','off')-.04; fx('click_0',of,-3); fx('low',of,-12); n=w('c1','not')-.04
for i in range(7): fx('coin',C1c+.30+i*.10,-12-i*.5,-.5+i*.16)
fx('drop',C1c+.05,-14); fx('hit_0',n,-7); fx('subdrop',n,-9)
# ---- the queue
fx('putt_go',C2-.05,-13,-.4); fx('peep',C2+.45,-12,-.5); fx('peep3',C2+.95,-15,.5); fx('truckhorn',C2+1.4,-21,.2); fx('skid',C2+.75,-21); q=w('c2','queue')-.1; fx('hit_0',q,-9); fx('dhol',q,-8); fx('whoosh_3',C2b-.42,-18); amb('el_tick',C2b,C3,-12); fx('yawn',C2b+.36,-16); fx('whoosh_1',C2c-.10,-15); fx('snore',C2c+.05,-15); fx('snore',C2c+1.5,-13)
# ---- twelve hours
fx('el_spin',C3-.15,-9); tw=w('c3','twelve')-.1; fx('clockt' if 'clockt' in SF else 'tick',C3+.3,-13)
t0=w('c3','one')-.1
for i in range(12): fx('tick',t0+(tw+.35-t0)*(.5-np.cos(np.pi*(i+1)/12)/2),-9)
fx('dhol',tw+.35,-8); h=w('c3','idle')-.15
for i in range(6): fx('tick',h+i*.13,-8)
fx('low',h+.7,-10); fx('hit_0',h+.8,-9)
# ---- two people run
fx('cheer_0',D1,-19); fx('happy',D1+.02,-12); fx('peeppeep',D1+.4,-14); r=w('d1','two')-.35; fx('whoosh_4',r-.1,-9); fx('run',r,-7,.1); fx('run',r+.16,-9,-.4); fx('patter',r+.4,-14,.4); fx('gasp_1',r+1.1,-18)
# ---- the scales
fx('creakw',D2+.05,-12); fx('swish_3',D2+.02,-10,-.5); n1=w('d2','thirty')-.12
for i in range(4): fx('coin',n1+.04+i*.11,-7,-.6)
fx('creakw',n1+.3,-14,-.4); fx('swish_5',w('d2',"she's")-.55,-14,.5); n2=w('d2','one')-.1
for i in range(13): fx('coin',n2+.03+i*.075,-8+i*.15,.6)
fx('creakw',n2+.3,-10,.4); fx('gong_0' if 'gong_0' in SF else 'low',n2+1.0,-15); fx('kaching',n2+1.0,-8,.4)
# ---- pick one
fx('whoosh_2',D3-.1,-12); amb('el_tick',D3+.1,D4-.15,-9)
for i in range(3): fx('heartbeat',D3+.4+i*.75,-9+i)
fx('zipup',TE-.42,-13); fx('swish_4',TE-.2,-10); fx('click_2',TE-.03,-6); fx('shimmer_0',TE,-13); fx('rise',D4-2.95,-15)
# ---- no, no, no
for i,t in enumerate(M): fx('dhol',t-.04,-5); fx('door_%d'%(3+i*4),t-.02,-7,(-.2,.2,0)[i]); fx('subdrop',t,-10); fx('swish_%d'%(i+2),t-.12,-11)
fx('gasp_0',M[2]+.12,-8); fx('truckhorn',M[2]+.45,-17,.3)
# ---- the lesson
fx('whoosh_3',E1-.15,-11); fx('bell_0',E1+.05,-15); op=w('e1','opportunity')-.08; fx('chalk',E1+.25,-13,-.3); fx('chalk',op,-10); fx('chalk',op+.45,-13,.2); fx('swish_1',E1b-.08,-12); fx('slurp',E1b+.42,-6); tu=w('e1','tuesday')-.05; fx('stampbig' if 'stampbig' in SF else 'hit_0',tu,-4); fx('dhol',tu,-9); fx('crickets',tu+.25,-15)
# ---- the rule
fx('whoosh_4',E2-.12,-11); fx('whistle',E2+.05,-9,.2); m=w('e2','rules')-.06; fx('stamp_0',m,-3); fx('subdrop',m,-10); fx('hit_0',m,-9)
# ---- frozen fare, climbing gas
fx('whoosh_2',E3-.1,-13); fr=w('e3','fare')-.1; fx('blip2',fr,-13); tw=w('e3','twenty')-.1; fx('freeze',tw,-6); fx('ice',tw+.5,-13); fx('wind',tw,-20); fx('whoosh_3',E3b-.1,-12); T5=w('e3','five')-.1
for i in range(5): fx('dhol',T5+i*.20,-8+i*.8); fx('hit_0',T5+i*.20+.1,-14+i)
fx('kaching',T5+1.05,-13); fx('uhoh',T5+1.25,-14)
# ---- the road back
fx('putt',F1,-19,-.4); fx('train_pass',F1+.4,-24,.5); fx('low',F1+.02,-11); fx('swell',F1b-1.0,-12); fx('subdrop',F1b+.25,-8)
for i in range(3): fx('hit_0',F1b+.28+i*.30,-12); fx('shimmer_0',F1b+.28+i*.30,-20)
fx('heart',F1b+.9,-14)
# ---- and round again
fx('whoosh_1',F2-.14,-11); fx('putt_idle',F2,-18,-.3); fx('peep',F2+.10,-11,-.3); fx('birds',F2,-24); fx('paper_0',END-1.9,-13,.4); fx('curious',END-.72,-16); fx('risel' if 'risel' in SF else 'rise',END-4.6,-19)
# ---- the lettering: letters land, planks unfold, stripes sweep, the stamp
def letters(t,n,g=-21,sg=.028):
    fx('swish_%d'%(1+int(t*7)%9),t-.06,g+3); fx('tk' if 'tk' in SF else 'click_1',t+.16,g-3)
rj=w('a1','rejected')-.04; fx('stamp_0',rj+.12,-1); fx('subdrop',rj+.12,-8); fx('hit_0',rj+.12,-8)
for t in N: letters(t,2,-15,.05)
letters(A3+.55,8); letters(RU+.02,7,-17); letters(A4b-.08,10); letters(w('a4','today')+.06,9,-17); fx('swish_6',B1+.12,-14); fx('hit_0',w('b1','yes')-.05,-12); letters(w('b1','easy')-.05,5,-15); fx('swish_7',nb-.3,-15); letters(em,5,-14); fx('swish_6',C1+.06,-15); fx('stamp_1',w('c1','not')+.20,-6); letters(w('c2','queue')-.1,8,-17); letters(w('c3','idle')+.07,7,-16); letters(D1+.10,8,-15); letters(w('d1','two')-.10,14,-18,.02); letters(D3+.06,7,-16)
for t in M: letters(t,2,-13,.05)
fx('hit_1' if 'hit_1' in SF else 'hit_0',M[2],-7); fx('shimmer_0',M[2],-17); fx('swish_6',fr,-14); letters(w('e3','twenty')-.1,14,-19,.018); fx('swish_7',E3b+.04,-14); letters(w('f1','rejecting')-.1,11,-24); letters(END-.62,10,-17); letters(END-.52,11,-17)
for t in (A3,B1,C2,D1,E1,E3): fx('swipe',t-.20,-8); fx('swish_%d'%(3+int(t)%5),t-.08,-10); fx('flap' if 'flap' in SF else 'paper_1',t+.05,-16)
for t in (C3,F2): fx('shimmer_0',t-.25,-13); fx('zipup',t-.28,-15); fx('pop',t+.02,-9)
# sounds step back when somebody speaks
t_=np.arange(X_['N'])/S; duck=np.ones(X_['N'])
for q in X_['J']['lines']: k={'a2':.8,'d4':.85,'a1':.62,'e3':.6}.get(q['id'],.66); duck*=1-(1-k)*np.clip((t_-(q['start']-.10))/.10,0,1)*np.clip((q['end']+.12-t_)/.12,0,1)
hush=1-.92*np.clip((t_-(D4-.40))/.12,0,1)*np.clip((D4-.01-t_)/.01,0,1)
X_['F']*=(duck*(.3+.7*hush))[:,None]; X_['B']*=((.62+.38*duck)*hush)[:,None]
# ---- ElevenLabs sounds made for this film
fx('e_horn2',.02,-9,-.35); fx('e_punch',w('a1','rejected')-.04,-9); fx('e_stamp',w('a1','rejected')+.06,-4); fx('e_autogo',.3,-22,.4)
for i,t in enumerate(N): fx('e_punch',t-.03,-10+i)
fx('e_crowd',N[2]+.16,-15); fx('e_scratch',A4b-.10,-6); fx('e_sting',YD,-9); fx('e_autogo',B1-.1,-13,-.2); fx('e_horn',w('b1','yes')+.30,-14,.4); fx('e_register',w('b1','easy')-.10,-7); fx('e_slow',B2-.02,-13)
fx('e_shehnai',w('c1','empty')+.28,-15); fx('e_gascoin',C1c+.10,-8); fx('e_punch',w('c1','not')-.03,-8); fx('e_stamp',w('c1','not')+.20,-7)
fx('e_horn',C2+.5,-12,-.6); fx('e_horn2',C2+1.0,-17,.6); fx('e_slow',w('c2','wait',1)-.05,-11); fx('e_punch',w('c3','twelve')+.22,-12)
r=w('d1','two')-.35; fx('e_sting',w('d1','finally')-.03,-12); fx('e_runners',r-.10,-9); fx('e_register',w('d2','three')-.05,-9,.4); fx('e_click',w('d2',"she's")-.10,-14,.4)
x=rd(X_['SF']['e_tabla']); put(X_['F'],x,D4-.36-len(x)/S,db(-9)); fx('e_click',TE-.05,-8); fx('e_shing',TE+.02,-9)
for i,t in enumerate(M): fx('e_punch',t-.03,-7); fx('e_stamp',t-.02,-10)
fx('e_crowd',sh('arre')+.62,-6); fx('e_stamp',w('e1','tuesday')-.02,-4); fx('e_sting',w('e1','tuesday')-.02,-13); fx('e_stamp',w('e2','rules')-.02,-1); fx('e_punch',w('e2','rules')-.03,-10)
x=rd(X_['SF']['e_ice']); put(X_['F'],x,w('e3','twenty')+.18-float(np.argmax(np.abs(x)))/S,db(-7)); fx('e_punch',w('e3','five')+.75,-11); fx('e_punch',F1b+.24,-13); fx('e_autogo',F1+.2,-21,-.3); fx('e_horn',F2+.12,-13,-.3); fx('e_punch',END-.62,-13)
def shift(x,k): return np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
# ---- voices: rooms, echoes, doubles. every send is a copy: the word itself always stays dry and in front
V_=X_['V']; q_=X_['L']
def seg_(i,a,b,f=.02):
    x=rd(f"{X_['P']}/vo/{i}.wav"); x=x*(.105/np.sqrt((x[np.abs(x)>.01]**2).mean())); o=q_[i]['start']; y=x[max(0,int((a-o)*S)):max(1,int((b-o)*S))].copy(); n=min(int(f*S),len(y)//3); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); return y
def echo(y,t,g=-9,d=.134,n=4,fb=.55,lo=350,hi=4200,sp=.8):                       # ping-pong
    z=lp(hp(y,lo),hi)
    for k in range(1,n+1): put(X_['F'],z,t+d*k,db(g)*fb**(k-1),sp*(1 if k%2 else -1)); z=lp(z,hi*.8**k)
def room(y,t,d=1.2,g=-10,hi=4500):                                               # a real tail, different left and right
    y=hp(y,220); P=int(d*S); o=[]
    for sd in (3,11): r_=np.random.default_rng(sd).standard_normal(P)*np.exp(-np.arange(P)/S/(d/6)); r_=lp(r_,hi); r_[:int(.012*S)]=0; r_/=np.sqrt((r_**2).sum()); n=1<<int(np.ceil(np.log2(len(y)+P))); o.append(np.fft.irfft(np.fft.rfft(y,n)*np.fft.rfft(r_,n),n)[:len(y)+P])
    put(X_['F'],np.stack(o,1),t,db(g))
def wide(y,t,g=-9,c=.007): put(X_['F'],shift(y,1+c),t+.013,db(g),-.95); put(X_['F'],shift(y,1-c),t+.019,db(g),.95)
WE=lambda i,x,n=0:[z[2] for z in q_[i]['words'] if cl(z[0]).startswith(x)][n]
for i,t in enumerate(N): y=seg_('a2',t-.02,q_['a2']['end'] if i==2 else N[i+1]-.03); echo(y,t-.02,-8 if i==2 else -12,.134,5 if i==2 else 2); room(y,t-.02,.7,-10)
for i,t in enumerate(M): y=seg_('d4',t-.02,q_['d4']['end'] if i==2 else M[i+1]-.03); echo(y,t-.02,-6 if i==2 else -11,.134,6 if i==2 else 2,.6); room(y,t-.02,1.0,-8); wide(y,t-.02,-11)
def tag(i,a,b,n=0,m=0): t0=w(i,a,n)-.02; t1=WE(i,b,m)+.06; return seg_(i,t0,t1),t0
y,t=tag('a1','rejected','rejected'); room(y,t,.8,-12); y,t=tag('a4','swap','seats'); wide(y,t,-10); y,t=tag('a4',"you're",'driver'); wide(y,t,-9); echo(y[-int(.5*S):],t+len(y)/S-.5,-11,.134,4)
y,t=tag('b1','easy','easy'); wide(y,t,-10); echo(y,t,-13,.134,3); y,t=tag('b2','quiet','lane'); room(y,t,1.8,-12); y,t=tag('b2','nobody','auto'); room(y,t,1.6,-15); y,t=tag('c1','empty','empty'); room(y,t,1.9,-9); echo(y,t,-13,.268,4,.6)
y,t=tag('c1','not','not'); room(y,t,1.0,-9); y,t=tag('c3','twelve','hours'); wide(y,t,-10); y,t=tag('d2','one','three'); wide(y,t,-10); y,t=tag('d3','so','him'); wide(y,t,-6,.004); room(y,t,1.4,-13); y,t=tag('e1','opportunity','cost'); room(y,t,1.5,-9); echo(y,t,-15,.09,2)
y,t=tag('e1','tuesday','tuesday'); wide(y,t,-10); y,t=tag('e2','rules','rules'); room(y,t,.9,-11); y,t=tag('e3','five','times'); wide(y,t,-8); y,t=tag('f1','rejecting','you'); room(y,t,1.4,-17); y,t=tag('f1','rejecting','back',1,0); room(y,t,2.2,-12); y,t=tag('f1','back','back'); echo(y,t,-12,.268,5,.6,300,3000)
# the street answers: shouts sit in their own place
def shout(k,g=0,pan=0.,rm=.8,rg=-9,ec=None,tel=0):
    x=rd(f"{X_['P']}/build/sh_{k}.wav"); x=hp(x,140 if not tel else 420); x=lp(x,3400) if tel else x; put(V_,x,sh(k),db(g),pan); room(x*1.3,sh(k),rm,rg+g); 
    if ec: echo(x*1.3,sh(k),*ec)
shout('hello',-1,-.15,2.0,-6,(-7,.30,4,.6)); shout('koi',0,.15,2.2,-6,(-6,.33,5,.62)); shout('bhaiya',-3,-.35,.7,-10); shout('ruko',-2,.35,.7,-10); shout('arre',1,0,.8,-9,(-10,.134,4,.55)); shout('ahh',-5,.1,.5,-14); shout('rule',-1,0,.9,-9,(-13,.134,2,.5)); shout('yawn',-1,0,1.0,-9); shout('snore',-1,0,1.0,-9)
def voice(q,x):
    if q['id']=='c2':   # the last "wait" runs out of battery
        a=int((w('c2','wait',1)-q['start']-.01)*S); y=x[a:]; n=len(y); k=np.linspace(1,.70,int(n*1.25)); u=np.cumsum(k); y=np.interp(u[u<n-1],np.arange(n),y); x=np.concatenate([x[:a],y])
    x=hp(x,75); nar=q['who']=='nar'; x=x+lp(x,170)*(.26 if nar else .12)+hp(x,5200)*.14; m=np.abs(x).max(); return np.tanh(x/m*1.5)*m/1.5*1.1     # warm, close, a little drive
for k,wd_ in (('B',1.7),('F',1.5)):                                  # wide street and music, voices in the middle
    z=X_[k]; m_=(z[:,0]+z[:,1])/2; s_=(z[:,0]-z[:,1])/2; s_=s_-lp(s_,160); X_[k]=np.stack([m_+s_*wd_,m_-s_*wd_],1)
finish(voice,.62,.86)
