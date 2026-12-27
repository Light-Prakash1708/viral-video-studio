from cast import *
def moustache(s,m,w=.13,r=.03,up=.0,droop=.0):
    mz=s.mz
    for x in(-1,1): lock(s.H,[s.on(x*.004,mz+.064,.022),s.on(x*w*.42,mz+.068,.038),s.on(x*w*.8,mz+.045-droop*.4,.034),s.on(x*w*1.08,mz+.05+up-droop,.034)],r,m,(.95,1.15,.85,.12))
def b_raj(s):
    H,B=s.H,s.body; hm=M('#17100e',.3,0,.45); h=s.hs[2]; s.shell(1.05,s.scalp(.62,.16,-.55),hm,.03,edge=10); r=random.Random(3)
    for i in range(11):   # side-parted, oiled, one rebellious curl
        k=i/10; a=Vector((-.105+.03*k,-s.hs[1]*(.80-.55*k),h*(.74+.16*k))); lock(H,[a,a+Vector((.09,-.035*(1-k),.055)),a+Vector((.20,.01,.02)),a+Vector((.265,.05,-.075))],.042,hm,(.8,1.15,1.0,.2))
    for i in range(5): a=Vector((-.10,-s.hs[1]*(.7-.3*i),h*(.76+.05*i))); lock(H,[a,a+Vector((-.055,-.02,.0)),a+Vector((-.095,.0,-.075))],.036,hm,(.8,1.05,.15))
    g=empty(H,(-.03,-s.hs[1]*.93,h*.70)); tube([(.052*cos(a)*(1-a/9),-.028-.012*a*.4,.052*sin(a)*(1-a/9)) for a in[k*.62 for k in range(11)]],.0125,hm,g)
    [lock(H,[(x*s.ring(.35)[0]*1.03,-.04,h*.36),(x*s.ring(.05)[0]*1.08,-.05,h*.02),(x*s.ring(-.2)[0]*1.04,-.06,-h*.20)],.02,hm,(1,1,.4)) for x in(-1,1)]
    moustache(s,hm,.125,.031,up=.022)
    T=s.T; hp,wa,ch,sh=s.R; bt=M('#3a2114',.4,0,.4); lathe([(wa*1.05,T*.20),(wa*1.09,T*.20),(wa*1.09,T*.27),(wa*1.05,T*.27)],bt,B,ang=60).scale=(1,s.sy*1.01,1); rbox((.058,.018,.05),.01,M('#d9b04a',.2,1),B,(0,-wa*1.09*s.sy-.004,T*.235))
    for x in(-1,1): Q=[(0,0),(.082,.016),(.078,-.055),(.014,-.078)]; obj(side(extr_me([[(x*a,b) for a,b in Q]],.016,.005,2)),s.cl,B,(x*.004,-.115*s.sy-.014,T*.95),(-.55,0,x*.32))
    [ball(.0095,M('#ffffff',.3,0,.4),B,(0,-lerp(wa,ch,k/3)*s.sy*1.02-.002,T*(.36+.15*k)),(1,.5,1)) for k in range(4)]
    lan=M('#e2472f',.7); tube([(-.07,-.03,T*.97),(-.06,-ch*s.sy-.016,T*.74),(0,-ch*s.sy-.026,T*.52),(.06,-ch*s.sy-.016,T*.74),(.07,-.03,T*.97)],.0075,lan,B); q=empty(B,(0,-ch*s.sy-.034,T*.42),(.06,0,0)); rbox((.092,.01,.125),.01,M('#ffffff',.4,0,.5),q,seg=2); rbox((.092,.012,.032),.006,M('#2f6fd0',.5),q,(0,-.001,.046),seg=2); rbox((.036,.012,.042),.006,M('#b87a4c',.6),q,(-.02,-.001,-.004),seg=2); [rbox((.032,.012,.007),0,M('#8a8a95',.6),q,(.022,-.001,.01-k*.016),seg=1) for k in range(3)]
    w=empty(s.hand[0],(0,0,-.045)); lathe([(.052,-.013),(.058,-.013),(.058,.013),(.052,.013)],M('#2a1a12',.5),w,seg=28); cyl(.034,.014,M('#ffd24a',.15,1),w,(-.0,-.052,0),(PI/2,0,0),.003,24); cyl(.028,.016,M('#ffffff',.3,0,.5),w,(-.0,-.052,0),(PI/2,0,0),.0,24)
    st=M('#5a3a22',.55,0,.2); tube([(-sh*.9,-.02,T*.93),(-.02,-ch*s.sy-.02,T*.62),(hp*1.12,-.04,T*.12)],.013,st,B); tube([(-sh*.9,.02,T*.93),(-.0,ch*s.sy+.02,T*.6),(hp*1.12,.05,T*.12)],.013,st,B); g=empty(B,(hp*1.46,.02,-.02),(0,.05,PI/2)); rbox((.27,.095,.21),.03,M('#7a4a2a',.55,0,.25),g); rbox((.275,.03,.12),.014,M('#5f3820',.5,0,.2),g,(0,.042,.05)); ball(.013,M('#d9b04a',.2,1),g,(0,.06,.0),(1,.5,1))
def b_sharma(s):   # ticket inspector
    H,B=s.H,s.body; hm=M('#1a1414',.45,0,.25); h=s.hs[2]; s.shell(1.045,s.scalp(.55,.05,-.55),hm,.022,edge=10); moustache(s,hm,.17,.044,up=.05); T=s.T; hp,wa,ch,sh=s.R
    cm=M('#1f2740',.65,0,.1); w,d=s.ring(.5); lathe([(w*1.05,h*.50),(w*1.10,h*.50),(w*1.12,h*.72),(w*1.36,h*.98),(w*1.30,h*1.10),(0,h*1.16)],cm,H,ang=50).scale=(1,d/w*1.04,1); lathe([(w*1.12,h*.50),(w*1.15,h*.50),(w*1.15,h*.66),(w*1.12,h*.66)],M('#c9242a',.5,0,.3),H,ang=50).scale=(1,d/w*1.04,1)
    o=[(-w*.86,.02)]+[(w*.86*-cos(a),-.02-.13*sin(a)**.8) for a in[k*PI/14 for k in range(1,14)]]+[(w*.86,.02)]; me=extr_me([smoothpoly(o,3)],.02,.008,2); warp(me,lambda x,y,z:(x,y,z-1.3*x*x)); obj(me,M('#0d0e14',.15,0,1),H,(0,-d*.98,h*.55),(-.28,0,0)); q=[((.045 if k%2==0 else .02)*cos(PI/2+k*PI/5),(.045 if k%2==0 else .02)*sin(PI/2+k*PI/5)) for k in range(10)]; extr([q],.014,M('#ffd24a',.15,1),H,(0,-d*1.13*1.02,h*.80),(PI/2-.25,0,0),bev=.003)
    lathe([(wa*1.03,T*.16),(wa*1.06,T*.16),(wa*1.06,T*.25),(wa*1.03,T*.25)],M('#1a1414',.35,0,.5),B,ang=60).scale=(1,s.sy,1); rbox((.075,.02,.07),.01,M('#ffd24a',.15,1),B,(0,-wa*1.06*s.sy-.006,T*.205)); [ball(.013,M('#ffd24a',.15,1),B,(0,-lerp(wa,ch,k/3)*s.sy*1.015-.002,T*(.36+.14*k)),(1,.5,1)) for k in range(4)]
    [rbox((.095,.02,.10),.01,s.cl,B,(x*.085,-ch*s.sy*.94-.014,T*.62),(0,0,x*.25),seg=2) for x in(-1,1)]; rbox((.09,.012,.03),.004,M('#1f2740',.4,0,.5),B,(.085,-ch*s.sy*.97-.018,T*.76),(0,0,.25),seg=2); [rbox((.12,.07,.022),.01,cm,B,(x*sh*.78,0,T*.945),(0,x*.38,0),seg=2) for x in(-1,1)]
def b_meera(s):   # behaviour scientist
    H,B=s.H,s.body; hm=M('#1c100f',.32,0,.4); h=s.hs[2]; s.shell(1.055,s.scalp(.60,.10,-.7),hm,.034,edge=10); r=random.Random(5)
    for x in(-1,1):
        for i in range(6): k=i/5; a=Vector((x*.012,-s.hs[1]*(.72-.5*k),h*(.80+.14*k))); lock(H,[a,a+Vector((x*.09,-.035*(1-k),.025)),a+Vector((x*.175,.02,-.05)),a+Vector((x*.215,.07,-.15))],.036,hm,(.8,1.1,1,.3))
    Q=[Vector((.0,.23,-.02)),Vector((.09,.25,-.16)),Vector((.19,.12,-.30)),Vector((.225,-.03,-.42)),Vector((.22,-.10,-.56))]
    for k in range(10): u=k/9*3.999; j=int(u); c=Q[j].lerp(Q[j+1],u-j); ball(.056-.0028*k,hm,H,c+Vector((.018*(-1)**k,0,0)),(1.12,.85,.95),(0,(-1)**k*.5,0))
    ball(.032,M('#ff9a1f',.5),H,Q[4]+Vector((0,0,-.03))); lock(H,[Q[4]+Vector((0,0,-.03)),Q[4]+Vector((0,0,-.12))],.034,hm,(.9,.25)); ball(.011,M('#c9242a',.4),H,s.on(0,s.ez+.085,.003),(1,.4,1))
    s.glasses('#e8a21f',.100,lens=False); gd=M('#f0b93c',.14,1); [(ball(.016,gd,H,(x*(s.ring(-.2)[0]+.024),.005,-.085)),ball(.022,gd,H,(x*(s.ring(-.2)[0]+.026),.005,-.125),(1,1,.8))) for x in(-1,1)]
    T=s.T; hp,wa,ch,sh=s.R; ku=s.cl; partial([(hp*1.62,-.30),(hp*1.42,-.15),(hp*1.12,.0),(wa*1.07,T*.36)],0,2*PI,ku,B,.014,sy=s.sy); bd=M('#ffc83a',.6,0,.2); partial([(hp*1.66,-.315),(hp*1.625,-.265)],0,2*PI,bd,B,.018,sy=s.sy); tube([(-.035,-.075*s.sy-.05,T*.93),(-.02,-ch*s.sy-.008,T*.78),(0,-ch*s.sy-.012,T*.68),(.02,-ch*s.sy-.008,T*.78),(.035,-.075*s.sy-.05,T*.93)],.012,bd,B)
    dp=M('#ff8a2a',.85,0,0,0,.5); a=tube([(-.13,.09,T*.98),(-.12,-.04,T*1.0),(-.05,-ch*s.sy-.03,T*.78),(.05,-ch*s.sy-.03,T*.78),(.12,-.04,T*1.0),(.14,.10,T*.96)],.032,dp,B); [lock(B,[(x*.13,.10,T*.97),(x*.15,.16,T*.7),(x*.15,.18,T*.3),(x*.16,.2,-.05)],.05,dp,(.7,1,1.1,.9)) for x in(-1,1)]
CASTM=dict(
 raj=lambda:Person('#cd8d5c',(.205,.212,.268),2.25,.02,.04,.086,.098,.028,'#4a2a16','long',('#17100e',.021),cheek=None,ear=1.35,T=.56,hip=.142,waist=.146,chest=.152,sh=.14,topm=plaid('#3aa0d8','#ffffff','#ff9a2e'),arm=.043,legL=.62,leg=.060,pants='#7a5a3a',shoe='#2a1a12',sole='#d9c9a8',headup=.045,neck=.044,scale=1.0,mouthw=1.05,build=b_raj),
 sharma=lambda:Person('#b97a4a',(.23,.235,.25),2.5,.16,-.02,.066,.09,.035,'#3a2014','wide',('#1a1414',.028),T=.56,hip=.225,waist=.262,chest=.232,sh=.185,sy=.95,top='#c8a468',arm=.062,legL=.46,leg=.074,pants='#b8935a',shoe='#1a1210',sole='#2a1c14',neck=.078,scale=1.02,build=b_sharma),
 meera=lambda:Person('#c08050',(.205,.212,.245),2.12,-.02,.04,.082,.096,.018,'#3a2014','button',('#1c100f',.014),lash=True,lips='#b8324a',T=.52,hip=.168,waist=.13,chest=.152,sh=.132,top='#13958c',arm=.041,legL=.58,leg=.054,pants='#ffc83a',shoe='#c9582a',headup=.02,neck=.046,scale=.96,build=b_meera),
 worker=CAST['worker'],aunty=CAST['curly'])
if __name__=='__main__':
    import sys,time,look; from look import *
    reset(); setup(1600,900,60,10); coll('x'); world('#6aa8e8','#ffe2bd',.9); sun((.95,.1,-.7),4,'#ffdcae',.03); rbox((60,60,.1),0,M('#e0b27a',.9),None,(0,0,-.05))
    KW=dict(raj=dict(mouth='smug',eyes='smug',L=HIP(1),R=CHIN(-1),hands=('fist','fist')),sharma=dict(mouth='flat',eyes='angry',L=HIP(1),R=POINT(-1,(-.3,-.8,.4)),hands=('point','fist')),meera=dict(mouth='grin',eyes='happy',R=UP(-1),hands=('point','open')),)
    for i,(k,kw) in enumerate(KW.items()): CASTM[k]().set((i*1.15-1.7,0,0),.1,**kw)
    r2=CASTM['raj'](); r2.set((1.75,0,0),-.15,eyes='wide',mouth='teeth',L=UP(1),R=UP(-1),hands=('open','open'))
    cam((0,-6.2,1.35),(0,0,.98),40,None,None); shoot('/root/blend/cm.jpg')
