# sounds of the auto story made from scratch: engine, bulb horn, truck horn tune, cow, snore, yawn, ice, chalk, runs, creak, sweat drop
import sys,wave,numpy as np; sys.path.insert(0,'audio'); from dsp import lp,hp,bp
S=48000; R=np.random.default_rng(3); T=lambda d:np.arange(int(d*S))/S; O='projects/autono/sfx/'
def wr(n,x,pk=.8): x=x/np.abs(x).max()*pk; k=int(.004*S); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); w=wave.open(O+n+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
def putt(d,f0,f1,am=.0):
    t=T(d); f=np.interp(t,np.linspace(0,d,len(f0) if hasattr(f0,'__len__') else 2),f0 if hasattr(f0,'__len__') else [f0,f1]); ph=np.cumsum(f)/S; k=np.floor(ph).astype(int); u=ph-k; j=1+.22*np.sin(k*2.4)+.16*np.sin(k*5.1); n=R.standard_normal(len(t)); x=np.exp(-u*9)*np.sin(2*np.pi*u*2.2)*j; y=lp(x,900)+.5*bp(n*np.exp(-u*12)*j,300,2600)+.22*np.sin(2*np.pi*ph*4)*np.exp(-u*5); return y*(1-.2*np.sin(2*np.pi*1.1*t))
wr('putt',putt(9,27,27),.7); wr('putt_go',putt(3.2,[18,24,34,30,40,36,46],0),.8); wr('putt_idle',putt(8,15,15),.7); wr('putt_off',np.concatenate([putt(1.0,[26,20,12,7],0),np.zeros(2000)]),.8)
def peep(d,f=470): t=T(d); p=f*(1+.03*np.exp(-t*30)-.05*np.clip((t-d+.07)/.07,0,1)); ph=np.cumsum(p)/S; x=sum(np.sin(2*np.pi*ph*h)*a for h,a in ((1,.6),(2,1.),(3,.9),(4,.5),(5,.55),(6,.3),(7,.22))); return bp(np.tanh(x*.9),350,3600)*np.clip(t/.012,0,1)*np.clip((d-t)/.03,0,1)
gap=lambda d:np.zeros(int(d*S)); wr('peep',peep(.16)); wr('peeppeep',np.concatenate([peep(.13),gap(.06),peep(.22)])); wr('peep3',np.concatenate([peep(.09,500),gap(.04),peep(.09,500),gap(.04),peep(.26,500)]))
def tone(d,f): t=T(d); return np.tanh(sum(np.sin(2*np.pi*f*r*h*t)*a for r in(1,1.26,1.5) for h,a in((1,.5),(2,.6),(3,.5),(4,.3)))*.6)*np.clip(t/.01,0,1)*np.clip((d-t)/.02,0,1)
wr('truckhorn',np.concatenate([np.concatenate([tone(d,f),gap(.015)]) for d,f in((.11,392),(.11,494),(.11,587),(.11,494),(.11,587),(.24,784))]),.7)
t=T(1.7); f=np.interp(t,[0,.25,.9,1.7],[118,158,150,104]); ph=np.cumsum(f)/S; x=sum(np.sin(2*np.pi*ph*h)/h**.7 for h in range(1,16)); m=np.interp(t,[0,.3,1.7],[0,1,0]); wr('moo',(bp(x,150,520)*1.0+bp(x,650,1100)*.55*m)*np.sin(np.pi*np.clip(t/1.7,0,1))**.6)
t=T(1.5); n=R.standard_normal(len(t)); f=np.interp(t,[0,1.5],[34,24]); ph=np.cumsum(f)/S; e=np.sin(np.pi*np.clip(t/.95,0,1))**1.4; b=np.where(t>1.0,np.sin(np.pi*np.clip((t-1.0)/.5,0,1)),0); wr('snore',bp(n,180,1300)*(.25+np.exp(-(ph%1)*6))*e+bp(n,700,3200)*b*.22,.7)
t=T(1.25); f=np.interp(t,[0,.3,.8,1.25],[190,300,230,150]); ph=np.cumsum(f)/S; x=sum(np.sin(2*np.pi*ph*h)/h for h in range(1,14)); wr('yawn',(bp(x,350,900)+.5*bp(x,900,1700)+.1*bp(R.standard_normal(len(t)),800,3000))*np.sin(np.pi*np.clip(t/1.25,0,1))**.8,.6)
x=np.zeros(int(1.5*S))
for i in range(26): a=int(R.uniform(0,1.0)**1.5*S); d=R.uniform(.03,.16); q=T(d); y=(hp(R.standard_normal(len(q)),2200)*np.exp(-q*70)+np.sin(2*np.pi*R.uniform(1800,5200)*q)*np.exp(-q*45)*.7)*R.uniform(.3,1); x[a:a+len(y)]+=y
q=T(1.5); x+=np.sin(2*np.pi*np.cumsum(np.interp(q,[0,1.5],[2600,900]))/S)*np.exp(-q*3.2)*.12; wr('freeze',x,.8)
x=np.zeros(int(1.1*S))
for a,d in((0,.16),(.2,.1),(.34,.2),(.6,.12),(.76,.24)): q=T(d); y=bp(R.standard_normal(len(q)),1400,6200)*(.5+.5*np.sign(np.sin(2*np.pi*90*q)))*np.sin(np.pi*q/d); i=int(a*S); x[i:i+len(y)]+=y
wr('chalk',x,.55); x=np.zeros(int(1.3*S))
for i in range(9): a=int((.04+i*.125+R.uniform(-.008,.008))*S); q=T(.1); y=(lp(R.standard_normal(len(q)),700)*np.exp(-q*50)*1.4+np.sin(2*np.pi*(95*q+4*(1-np.exp(-q*60))))*np.exp(-q*40)+hp(R.standard_normal(len(q)),2500)*np.exp(-q*90)*.25)*R.uniform(.7,1); x[a:a+len(y)]+=y
wr('run',x,.8); q=T(.8); wr('creakw',bp(np.sign(np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.4,.8],[70,120,60])+8*np.sin(q*50))/S))*np.exp(-((np.cumsum(np.interp(q,[0,.8],[70,90]))/S)%1)*8),500,2600)*np.sin(np.pi*q/.8),.5)
q=T(.5); wr('zipup',np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.5],[300,1500]))/S)*np.sin(np.pi*q/.5)**.7*.6+.3*bp(R.standard_normal(len(q)),1000,5000)*np.sin(np.pi*q/.5),.5); q=T(.9); wr('slidewhist',np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.9],[1300,360])*(1+.012*np.sin(q*34)))/S)*np.sin(np.pi*np.clip(q/.9,0,1))**.5,.5)
q=T(.09); wr('pop',np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.09],[420,980]))/S)*np.exp(-q*34),.7)
