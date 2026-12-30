import sys; sys.path.insert(0,'tools'); from fmix import *; import glob as _g
END=init('autono'); SF=X_['SF']; X_['tail']=.03
for k in ('air','bell','boing','boom','cheer','city','click','coins','door','footstep','gasp','glass','gong','hit','impact','metal','paper','riser','shimmer','splash','stamp','swish','whoosh','wood','heartbeat'):
    for i,f in enumerate(sorted(_g.glob(f'audio/sfxlib/{k}/*.wav'))): SF[f'{k}_{i}']=f
S_=lambda i,d=.18: s(i)-d
N=[w('a2','no',i) for i in range(3)]; A2=N[0]-.05; A3=S_('a3',.14); RU=w('a3','so')-.12; A4=S_('a4',.10); A4b=w('a4','swap')-.06; B1=S_('b1',.16); B1b=w('b1','thirty')-.12; B2=S_('b2',.16); C1=S_('c1',.16); C1b=w('c1','the')-.10; C1c=w('c1','the',1)-.08; C2=S_('c2',.18); C2b=w('c2','and')-.08; C2c=w('c2','and',1)-.06; C3=S_('c3',.18); D1=S_('d1',.16); D2=S_('d2',.14); D3=S_('d3',.14); TE=w('d3','what')-.15; M=[w('d4','no',i) for i in range(3)]; D4=M[0]-.06; E1=S_('e1',.18); E1b=w('e1','drivers')-.16; E2=S_('e2',.14); E3=S_('e3',.14); E3b=w('e3','and')-.12; F1=S_('f1',.22); F1b=w('f1','he',1)-.16; F2=S_('f2',.16)
# ---- score: Indian grooves for the day, a hush for the lane, and the last bars run into the first
j0=22.0
mus('Jalandhar',j0,0,A3+.08,1.15,.005,.10); mus('Fluffing a Duck',2,A3-.02,A4b+.1,.95,.05,.10); mus('Vadodora',20,A4b+.42,B2+.10,1.25,.05,.18); mus('Disquiet',12,B2+.15,C2+.12,.85,.4,.2); mus('Opium',20,C2-.02,C2b+.06,.95,.05,.12); mus('Local Forecast - Elevator',6,C2b,C3+.08,.95,.05,.15); mus('Investigations',6,C3,D1+.06,.85,.1,.12)
mus('Dhaka',24,D1-.02,D3+.08,1.15,.05,.12); mus('Sneaky Snitch',1.4,D3,D4+.02,1.05,.05,.04); mus('Jalandhar',40,D4+.02,E1+.08,1.25,.01,.12); mus('Marty Gots a Plan',4,E1,E1b+.06,.85,.05,.08); mus('Investigations',30,E2,E3b+.08,.80,.08,.12); mus('Rising Tide',36,E3b,F1+.12,1.15,.05,.25); mus('sb/GoldenHour',12,F1,F2+.12,1.05,.5,.2); mus('Jalandhar',j0-(END-F2),F2-.04,END,1.15,.10,.005)
# ---- the street never sleeps
for a,b,g in ((0,B2,-19),(C2,C2b,-18),(D1,D3+.3,-20),(E1b,E2,-20),(F2,END,-19)): amb('city_0',a,b,g)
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
fx('putt_go',C2-.05,-13,-.4); fx('peep',C2+.45,-12,-.5); fx('peep3',C2+.95,-15,.5); fx('truckhorn',C2+1.4,-21,.2); fx('skid',C2+.75,-21); q=w('c2','queue')-.1; fx('hit_0',q,-9); fx('dhol',q,-8); fx('whoosh_3',C2b-.12,-12); amb('el_tick',C2b,C3,-12); fx('yawn',C2b+.36,-8); fx('whoosh_1',C2c-.10,-15); fx('snore',C2c+.05,-9); fx('snore',C2c+1.5,-13)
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
fx('creakw',n1+.3,-14,-.4); fx('swish_5',w('d2',"she's")-.1,-10,.5); n2=w('d2','one')-.1
for i in range(13): fx('coin',n2+.03+i*.075,-8+i*.15,.6)
fx('creakw',n2+.3,-10,.4); fx('gong_0' if 'gong_0' in SF else 'low',n2+1.0,-15); fx('kaching',n2+1.0,-8,.4)
# ---- pick one
fx('whoosh_2',D3-.1,-12); amb('el_tick',D3+.1,D4-.15,-9)
for i in range(3): fx('heartbeat',D3+.4+i*.75,-9+i)
fx('zipup',TE-.42,-13); fx('swish_4',TE-.2,-10); fx('click_2',TE-.03,-6); fx('shimmer_0',TE,-13); fx('rise',D4-2.95,-15)
# ---- no, no, no
for i,t in enumerate(M): fx('dhol',t-.04,-5); fx('door_%d'%(3+i*4),t-.02,-7,(-.2,.2,0)[i]); fx('subdrop',t,-10); fx('swish_%d'%(i+2),t-.12,-11)
fx('gasp_0',M[2]+.12,-8); fx('boing_2',M[2]+.10,-11); fx('cheer_1',M[2]+.32,-17); fx('truckhorn',M[2]+.45,-17,.3)
# ---- the lesson
fx('whoosh_3',E1-.15,-11); fx('bell_0',E1+.05,-15); op=w('e1','opportunity')-.08; fx('chalk',E1+.25,-13,-.3); fx('chalk',op,-10); fx('chalk',op+.45,-13,.2); fx('swish_1',E1b-.08,-12); fx('slurp',E1b+.42,-6); tu=w('e1','tuesday')-.05; fx('stampbig' if 'stampbig' in SF else 'hit_0',tu,-4); fx('dhol',tu,-9); fx('crickets',tu+.25,-15)
# ---- the rule
fx('whoosh_4',E2-.12,-11); fx('whistle',E2+.05,-9,.2); m=w('e2','take')-.06; fx('stamp_0',m,-3); fx('subdrop',m,-10); fx('hit_0',m,-9)
# ---- frozen fare, climbing gas
fx('whoosh_2',E3-.1,-13); fr=w('e3','fare')-.1; fx('blip2',fr,-13); tw=w('e3','twenty')-.1; fx('freeze',tw,-6); fx('ice',tw+.5,-13); fx('wind',tw,-20); fx('whoosh_3',E3b-.1,-12); T5=w('e3','five')-.1
for i in range(5): fx('dhol',T5+i*.20,-8+i*.8); fx('boing_%d'%(i%3),T5+i*.20,-19); fx('hit_0',T5+i*.20+.1,-14+i)
fx('kaching',T5+1.05,-13); fx('uhoh',T5+1.25,-14)
# ---- the road back
fx('putt',F1,-19,-.4); fx('train_pass',F1+.4,-24,.5); fx('low',F1+.02,-11); fx('swell',F1b-1.0,-12); fx('subdrop',F1b+.25,-8)
for i in range(3): fx('hit_0',F1b+.28+i*.30,-12); fx('shimmer_0',F1b+.28+i*.30,-20)
fx('heart',F1b+.9,-14)
# ---- and round again
fx('whoosh_1',F2-.14,-11); fx('putt_idle',F2,-18,-.3); fx('peep',F2+.10,-11,-.3); fx('birds',F2,-24); fx('paper_0',END-1.9,-13,.4); fx('curious',END-.72,-16); fx('risel' if 'risel' in SF else 'rise',END-4.6,-19)
# ---- the lettering: letters land, planks unfold, stripes sweep, the stamp
def letters(t,n,g=-21,sg=.028):
    for i in range(n): fx('pop',t+i*sg+.10,g-(i%2)*2,(-.4+.8*i/max(1,n-1)))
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
def shift(x,k): return np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
def voice(q,x):
    if q['id']=='a2':   # three drivers, three throats
        W=[z[1]-q['start'] for z in q['words']]+[len(x)/S]; y=np.zeros(int(len(x)*1.35)+S); 
        for i,k in enumerate((1.0,.86,1.12)): a=int(max(0,W[i]-.03)*S); b=int(min(len(x),(W[i+1]-.03)*S)); z=shift(x[a:b],k); f=min(300,len(z)); z[:f]*=np.linspace(0,1,f); z[-f:]*=np.linspace(1,0,f); y[a:a+len(z)]+=z
        x=y
    x=hp(x,70); return x+lp(x,180)*(.30 if q['who']=='nar' else .15)+hp(x,4800)*.16
finish(voice,.66,.98)
