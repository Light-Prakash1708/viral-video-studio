import json,sys,time,os
from lib import *; import look; from look import *; import town; import realcar as rc; import cast; from cast import *
J=json.load(open('/root/growkaz-stickman-studio/projects/speedcam/story/shots.json')); BE=J['shots'][0]['beats']; WD=json.load(open('/root/growkaz-stickman-studio/projects/speedcam/timeline/words.json'))['words']
cl=lambda s:''.join(c for c in s.lower() if c.isalnum())
def at(s,n=0): L=[w['start'] for w in WD if cl(w['word']).startswith(s)]; return L[min(n,len(L)-1)]
FPS=24; FR=(68,86)
def ticket(sc=1,parent=None):
    e=empty(parent); w,h=1.25,.6; P=[(-w/2,-h/2),(w/2,-h/2),(w/2,-.1)]+[(w/2-.1*sin(a),-.1*cos(a)) for a in[k*PI/8 for k in range(1,8)]]+[(w/2,.1),(w/2,h/2),(-w/2,h/2),(-w/2,.1)]+[(-w/2+.1*sin(a),.1*cos(a)) for a in[k*PI/8 for k in range(1,8)]]+[(-w/2,-.1)]
    extr([P],.03,M('#ffc91c',.4,0,.5),e,(0,0,0),(PI/2,0,0),bev=.006); ink=M('#241a2e',.5); text('LOTTERY',.2,.006,ink,e,(.14,-.02,.1),bev=0); text('TICKET',.17,.006,ink,e,(.14,-.02,-.11),bev=0); q=[((.1 if k%2==0 else .044)*cos(PI/2+k*PI/5),(.1 if k%2==0 else .044)*sin(PI/2+k*PI/5)) for k in range(10)]; extr([q],.012,M('#e0332a',.4,0,.5),e,(-.43,-.02,0),(PI/2,0,0)); [rbox((.012,.006,.045),0,ink,e,(-.27,-.018,-.24+k*.08)) for k in range(7)]; return flat1(e)
def flat1(e): return town.flat(e)
def paperT(w,h,big=False,hole=False,parent=None):
    e=empty(parent); O=[[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]]; r=random.Random(6)
    if hole: O.append([(cos(a)*w*.36*q,-h*.18+sin(a)*h*.25*q) for a,q in[(k*2*PI/26,(1.12 if k%2 else .9)+r.random()*.08) for k in range(26)]])
    extr(O,.02 if not big else .03,M('#fbfaf5',.8,0,0,.16),e,(0,0,0),(PI/2,0,0)); rbox((w*.94,.02,h*.24),.02*w,M('#d6281f',.5,0,.3),e,(0,-.014,h*.345),seg=3); text('FINE',h*.235,.01,M('#ffffff',.5),e,(0,-.03,h*.34),bev=0); g=M('#a9a6b2',.8)
    for k in range(4):
        z=h*(.14-.075*k)
        if hole: [rbox((w*.12,.012,h*.016),0,g,e,(x*w*.4,-.012,z)) for x in(-1,1)]
        else: rbox((w*(.78 if k<3 else .5),.012,h*.016),0,g,e,(0 if k<3 else -w*.14,-.012,z))
    if not hole: rd=M('#d6281f',.6); tube([(w*.11*cos(a),-.014,-h*.31+w*.11*sin(a)) for a in[k*2*PI/16 for k in range(16)]],w*.009,rd,e,cyc=True); [ball(w*.014,rd,e,(x*w*.04,-.016,-h*.31+w*.03),(1,.4,1)) for x in(-1,1)]; tube([(-w*.045,-.016,-h*.31-w*.05),(0,-.016,-h*.31-w*.025),(w*.045,-.016,-h*.31-w*.05)],w*.008,rd,e)
    return flat1(e)
class LED:
    """Roadside radar sign with big LED digits"""
    def __init__(s,x,y):
        s.root=e=empty(None,(x,y,.14)); st=M('#aeb6bd',.28,.9); [cyl(.05,2.3,st,e,(a,.08,0)) for a in(-.6,.6)]; b=empty(e,(0,0,2.75)); rbox((2.1,.22,2.3),.12,M('#20242b',.4,0,.5),b); rbox((2.2,.1,2.4),.14,M('#f2f4f6',.45),b,(0,.1,0)); rbox((1.86,.02,1.3),.04,M('#07080a',.25,0,.8),b,(0,-.115,-.32)); rbox((1.86,.02,.44),.04,M('#1f5fb4',.4,0,.5),b,(0,-.115,.78)); text('AVERAGE SPEED',.2,.006,M('#ffffff',.4),b,(0,-.13,.78),bev=0); text('km/h',.2,.006,M('#ffffff',.4,0,0,.6),b,(0,-.13,-.84),bev=0)
        s.b=b; s.d={}
        for n,c in(('red','#ff3a24'),('amber','#ffae1a'),('green','#35f07c')): s.d[n]=text('32',1.12,.01,M(c,.3,0,0,1.5),b,(0,-.135,-.27),bev=0)
        s.v=None
    def set(s,v):
        v=int(round(v)); c='red' if v>29 else 'amber' if v>25 else 'green'
        for n,o in s.d.items():
            show(o,n==c)
            if n==c and o.data.body!=str(v): o.data.body=str(v)
        show(s.root,True)
def room():
    R=empty(None,(200,0,0)); wd=bricks2(); rbox((9,8,.1),0,wd,R,(0,0,-.05)); wall=M('#3b4a7c',.9,bump=(20,.15,.04)); rbox((9,.15,5),0,wall,R,(0,3,2.5)); rbox((.15,8,5),0,M('#344270',.9),R,(-3.6,0,2.5)); rbox((9,.06,.2),.02,M('#f3ead8',.6),R,(0,2.9,.1)); 
    town.window(1.7,1.9,R,(-1.75,2.88,2.75),bars=(1,1)); rug=lathe([(0,0),(1.75,0),(1.75,.03),(0,.03)],M('#d8583e',.98,0,0,0,.7,bump=(60,.8,.12)),R,(.1,-.6,0),seg=64); lathe([(1.2,.031),(1.45,.031),(1.45,.034),(1.2,.034)],M('#ffd9a0',.98,0,0,0,.7),R,(.1,-.6,0),seg=64)
    # shelf with toys
    w=M('#9a6238',.55,0,.2); rbox((2.0,.42,.07),.015,w,R,(1.75,2.7,2.9)); rbox((2.0,.42,.07),.015,w,R,(1.75,2.7,3.75)); r=random.Random(3); x=.85
    for k in range(9): bw=r.uniform(.07,.14); bh=r.uniform(.42,.62); rbox((bw,.3,bh),.012,M(('#e8432f','#ffc23a','#2fa79c','#f4efe2','#7a5bd6')[k%5],.6),R,(x,2.68,2.94+bh/2),(0,0,0),2); x+=bw+.012
    ball(.17,M('#ffc23a',.25,0,.8),R,(2.2,2.65,3.96)); cyl(.12,.36,M('#e8432f',.3,0,.8),R,(1.75,2.65,3.79)); lathe([(.0,0),(.16,0),(.1,.12),(.1,.3),(.2,.42),(.2,.5),(0,.5)],M('#e8b53a',.15,1),R,(1.3,2.65,3.79)); rbox((.28,.24,.24),.05,M('#2fa79c',.3,0,.6),R,(2.5,2.65,3.08))
    for x,c,c2,s in((.1,'#ffc23a','#e8432f','GAME'),(.98,'#2fa79c','#fff4dc','PLAY')): rbox((.72,.03,1.0),.01,M(c,.6),R,(x,2.9,3.1)) if x<.5 else None; (ball(.19,M('#fff4dc',.6),R,(x,2.88,2.95),(1,.06,1)),ball(.13,M(c2,.6),R,(x,2.87,2.95),(1,.08,1))) if x<.5 else None; text(s,.22,.01,M(c2,.5),R,(x,2.87,3.32),bev=0) if x<.5 else None
    # TV stand, TV
    T=empty(R,(1.15,1.0,0),(0,0,-.42)); rbox((2.1,.75,.55),.06,w,T,(0,0,.35)); [cyl(.035,.12,M('#2a1a12',.5),T,(x,y,0)) for x in(-.9,.9) for y in(-.25,.25)]; [rbox((.95,.03,.4),.02,M('#7d4c28',.5),T,(x,-.375,.35),seg=2) for x in(-.5,.5)]
    tv=empty(T,(0,0,1.36)); rbox((1.85,.75,1.42),.16,M('#c8472c',.35,0,.7),tv,seg=6); rbox((1.32,.06,1.1),.12,M('#1b1c22',.3,0,.6),tv,(-.18,-.36,.0),seg=5); [cyl(.075,.05,M('#e9d9b8',.3,0,.5),tv,(.68,-.37,z),(PI/2,0,0)) for z in(.35,.1)]; [rbox((.22,.02,.025),.008,M('#3a1a12',.5),tv,(.68,-.38,-.18-k*.07),seg=2) for k in range(5)]; [tube([(0,0,.68),(x*.5,0,1.35)],.013,chrome(),tv,kind='POLY') for x in(-1,1)]; ball(.07,M('#2a2b32',.4),tv,(0,0,.7))
    n=30; bm=bmesh.new(); V=[[bm.verts.new((-.18+(i/n-.5)*1.16,-.395-.045*(1-(2*i/n-1)**2)*(1-(2*j/n-1)**2),(j/n-.5)*.94)) for j in range(n+1)] for i in range(n+1)]; uv=bm.loops.layers.uv.new()
    for i in range(n):
        for j in range(n):
            f=bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
            for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[uv].uv=(a/n,b/n)
    im=[bpy.data.images.load(f'/root/blend/game/{k:03d}.png') for k in range(60)]; sm=imgmat(im[0],2.0,.9); sm.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.02; sc=obj(bm2(bm,180),sm,tv); node=[x for x in sm.node_tree.nodes if x.type=='TEX_IMAGE'][0]
    ld=bpy.data.lights.new('tv','AREA'); ld.energy=26; ld.size=1; ld.color=(.55,.7,1); lo=link(bpy.data.objects.new('tv',ld),tv,(-.18,-.55,0),(-PI/2,0,0)); lk=bpy.data.lights.new('key','AREA'); lk.energy=430; lk.size=1.6; lk.color=(1,.82,.6); l2=link(bpy.data.objects.new('k',lk),R,(-2.2,-3.2,4.2)); l2.rotation_euler=(Vector((0,0,1.2))-Vector((-2.2,-3.2,4.2))).to_track_quat('-Z','Y').to_euler()
    lm=empty(R,(-2.7,2.1,0)); cyl(.2,.05,M('#2a2b32',.4),lm); cyl(.022,1.9,M('#d9a93a',.2,1),lm); lathe([(.34,1.75),(.2,2.2)],M('#ffd896',.6,0,0,2.2),lm); [ball(.4,M('#e8a33a',.9,0,0,0,.4),R,(-.75,-.35,.22),(1.35,1.25,.62)),ball(.33,M('#e8a33a',.9,0,0,0,.4),R,(-.75,-.02,.52),(1.2,.7,1.0))]
    pl=empty(R,(-3.0,.9,0)); lathe([(.0,0),(.2,0),(.27,.45),(.24,.45),(0,.4)],M('#e9e2d2',.5),pl); [lock(pl,[(0,0,.4),(.12*cos(a),.12*sin(a),.9),(.4*cos(a),.4*sin(a),1.15),(.62*cos(a),.62*sin(a),.95)],.07,M('#3f8f4a',.5),(.4,1,1,.05)) for a in[k*2*PI/9 for k in range(9)]]
    ctl=empty(None); rbox((.3,.1,.17),.06,M('#f4f4f4',.3,0,.6),ctl,seg=5); ball(.022,M('#e8432f',.3,0,1),ctl,(.08,-.055,.03)); ball(.022,M('#2f9bf0',.3,0,1),ctl,(.115,-.05,-.005)); rbox((.07,.02,.022),.006,M('#22242c',.4),ctl,(-.08,-.055,.01)); rbox((.022,.02,.07),.006,M('#22242c',.4),ctl,(-.08,-.055,.01))
    return R,node,im,ld,ctl
def bricks2():
    m=town.bricks('#b0763f','#5e3a1c',1.6,.17,(0,0,0),'floor'); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.35; return m
SILL=((.34,-.12,.34),(.16,-.36,.40))
class Film:
    def __init__(s,pct=40,spp=10,only=None):
        T=time.time(); reset(); setup(1080,1920,pct,spp); s.sc=bpy.context.scene; coll('city'); s.C=town.build(); C=s.C; s.cam=C['cam']; s.town=[C[k] for k in('ground','school','fence','houses','sky','trees','bush','props','clouds')]
        s.cars={k:rc.load(k) for k in('chall','beetle','wagon','taxi','olds')}; s.P={k:f() for k,f in cast.CAST.items()}; s.seat=dict(chall='slick',beetle='granny',wagon='winner',taxi='singh',olds='ginger')
        for k,p in s.seat.items(): s.P[p].cs=s.P[p].scale
        s.fineB=paperT(3.4,3.6,True); s.fineH=paperT(3.4,3.6,True,True); s.fine=paperT(.72,.98); s.tk=[ticket()]; [s.tk.append(dup(s.tk[0])) for _ in range(6)]
        gd=M('#ffb70f',.25,.25,1,.22); c0=empty(); cyl(.17,.045,gd,c0,(0,.0225,0),(PI/2,0,0),.012,36); lathe([(.128,0),(.14,0),(.14,.012),(.128,.012)],gd,c0,(0,-.018,0),(PI/2,0,0),36); q=[((.1 if k%2==0 else .045)*cos(PI/2+k*PI/5),(.1 if k%2==0 else .045)*sin(PI/2+k*PI/5)) for k in range(10)]; extr([q],.06,M('#ffe066',.25,.1,1,.35),c0,(0,0,0),(PI/2,0,0),bev=.006); flat1(c0); s.coin=[c0]+[dup(c0) for _ in range(27)]
        s.conf=[]; cs=['#ff4f5e','#ffc91c','#2fc6a4','#3f8cff','#ff8ad0','#ffffff']; bases=[rbox((.075,.004,.05),0,M(c,.5),None,seg=1) for c in cs]
        for k in range(60): e=empty(); o=dup(bases[k%6],e,(0,0,0)); s.conf.append(e)
        for b in bases: b.hide_render=True
        s.scrap=[]; b=extr([[(-.2,-.12),(.1,-.16),(.22,.05),(.02,.17),(-.17,.1)]],.012,M('#fbfaf5',.8)); b.hide_render=True
        for k in range(20): e=empty(); dup(b,e,(0,0,0)); s.scrap.append(e)
        e=s.cheque=empty(); rbox((1.62,.03,.78),.03,M('#fffdf2',.55),e,seg=3); rbox((1.54,.01,.7),.02,M('#cfe8cf',.6),e,(0,-.012,0)); rbox((1.48,.01,.64),.02,M('#fffdf2',.6),e,(0,-.016,0)); text('GOOD DRIVER PRIZE',.108,.005,M('#2a3a30',.5),e,(0,-.024,.235),bev=0); text('20,000 Swedish kronor',.088,.005,M('#2a3a30',.5),e,(0,-.024,-.245),bev=0); flat1(e); s.chq=empty(e,(0,-.03,-.005)); text('$3,000',.4,.012,M('#128a43',.4,0,.4),s.chq,(0,0,0),bev=.005); flat1(s.chq)
        s.led=LED(0,4.5); s.stump=empty(); lathe([(.44,0),(.44,.07),(.38,.12),(.3,.14),(.27,.36),(.22,.42),(.2,.36),(0,.36)],M('#3a3f49',.5,0,.3,bump=(20,.2,.05)),s.stump); [cyl(.03,.03,chrome(),s.stump,(.36*cos(a),.36*sin(a),.1),seg=6) for a in[k*PI/3 for k in range(6)]]; [tube([(x,0,.3),(x*1.5,-.03,.5),(x*2.6,-.08,.52)],.014,M(c,.4),s.stump) for x,c in((-.06,'#e8432f'),(.02,'#ffc91c'),(.08,'#3f8cff'))]
        s.hook=empty(); tube([(0,0,0),(0,0,12)],.03,M('#2a2d33',.4,.5),s.hook,kind='POLY'); tube([(0,0,0),(.1,0,-.06),(.12,0,-.2),(0,0,-.28),(-.1,0,-.2)],.035,paint('#ffc61a'),s.hook)
        s.room,s.gnode,s.gimg,s.tvl,s.ctl=room(); s.win=M('#8fc3df',.06,.35,1); s.fl=bpy.data.lights.new('flash','AREA'); s.key=bpy.data.lights.new('key','AREA'); s.key.size=.4; s.key.spread=.75; s.key.color=(1,.93,.82); s.key.energy=0; s.keyo=link(bpy.data.objects.new('key',s.key)); s.fl.size=.5; s.fl.energy=0; s.flo=link(bpy.data.objects.new('flash',s.fl))
        s.dyn=[c['root'] for c in s.cars.values()]+[p.root for p in s.P.values()]+[s.fineB,s.fineH,s.fine,s.cheque,s.led.root,s.stump,s.hook,s.room,s.ctl,C['cam'].root,C['sign'],C['tl'].root,C['tl2'].root]+s.tk+s.coin+s.conf+s.scrap
        s.t0=None; print('film built',round(time.time()-T,1),'objs',len(bpy.data.objects),flush=True)
    # helpers
    def use(s,*r):
        for o in r: s.on.add(o); show(o,True)
    def drive(s,k,x,y,d=1,v=6,brake=0,yaw=0,out=None,sc=None,**kw):
        c=s.cars[k]; c['body'].scale=c['seat'].scale=(1,1,1); S=rc.SPEC[k]['seat']; c['seat'].location=tuple(a+b for a,b in zip(S,out or (0,0,0))); rc.drive(c,x,y,d,s.t,v,brake,0,yaw); s.on.add(c['root']); p=s.P[s.seat[k]]; p.scale=sc or c['s']; a=dict(L=WHEEL(1),R=WHEEL(-1),hands=('fist','fist'),t=s.t); a.update(kw); rc.sit(c,p,**a); s.on.add(p.root); return c
    def act(s,n,pos,yaw=0,**kw):
        p=s.P[n]; p.seated=kw.pop('seated',False); 
        if n in s.seat.values(): p.scale=p.cs
        p.root.parent=None; p.set((pos[0],pos[1],pos[2] if len(pos)>2 else .14),yaw,t=s.t,**kw); s.on.add(p.root); return p
    def sc3(s,pos=(2.0,4.4,.14),head=(1.75,3.75,3.5),aim=None,mood='neutral',look=(0,0),flash=0,**kw):
        s.cam.set(pos,head,aim or s.eyeto,mood,look,flash,t=s.t,**kw); s.on.add(s.cam.root); s.fl.energy=900*flash; s.flo.location=(head[0],head[1]-.8,head[2]+.4); s.flo.rotation_euler=(-1.2 if False else PI/2-.4,0,0); return s.cam
    def view(s,p,l,fov=34,f=None,focus=None,shake=0):
        if shake: r=random.Random(int(s.t*FPS)); p=tuple(a+r.uniform(-1,1)*shake for a in p)
        cam(p,l,fov,focus,f); s.eyeto=p
    def rain(s,L,n,c,t1,seed,spread=3,up=4.2,grav=7,floor=.16,sp=1,spin=7):
        for i,o in enumerate(L[:n]):
            r=random.Random(seed*97+i); d=r.random()*.45; k=(s.t-t1-d)*sp
            if k<=0: continue
            vx=(r.random()-.5)*spread; vy=(r.random()-.5)*spread*.55-.3; vz=up*(.65+r.random()*.6); z=c[2]+vz*k-.5*grav*k*k; kk=k
            if z<floor: kk=(vz+math.sqrt(vz*vz+2*grav*max(0,c[2]-floor)))/grav; z=floor
            o.location=(c[0]+vx*kk,c[1]+vy*kk,z); g=z>floor; o.rotation_euler=(r.random()*6+(kk*spin*(.5+r.random())),r.random()*6+kk*spin*.6,r.random()*6) if g else (PI/2,0,r.random()*6); s.use(o)
    def flash(s,*T): return max([0]+[1-(s.t-x)/.16 for x in T if 0<=s.t-x<.16])
    def light(s,k):
        if k==s.mode: return
        s.mode=k
        if k=='day': world('#3a8fe0','#d3ecfb',.82); sun((.85,-.12,-.55),3.7,'#fff1d6',.03)
        if k=='gold': world('#2f86e6','#ffe2b8',1.0); sun((1.02,-.06,-.95),4.3,'#ffd9a2',.025)
        if k=='dusk': world('#6a86dc','#ffd2ae',.95); sun((1.08,-.1,-.8),3.3,'#ffc894',.05)
        if k=='night': world('#142266','#4a62b8',.8); sun((.7,.1,.5),1.3,'#9db8ff',.05)
        if k=='room': world('#4a5688','#4a5688',.7); sun((.8,0,1),0)
        b=s.win.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value=(*lin('#ffcf7a'),1); b['Emission Strength'].default_value=2.4 if k=='night' else .55 if k=='dusk' else 0
    def frame(s,t):
        s.t=t; s.on=set(); i=max(0,next((k for k,b in enumerate(BE) if t<b['end']),len(BE)-1)); b=BE[i]; s.id=b['id']; s.u=t-b['start']; s.D=b['end']-b['start']; s.q=clamp(s.u/s.D); s.a=b['start']; s.eyeto=(0,-9,1.5); s.fl.energy=0; s.key.energy=0
        if t<.01 or not hasattr(s,'mode'): s.mode=None if not hasattr(s,'mode') else s.mode
        rm=s.id in('s4_1','s4_2'); [show(o,not rm) for o in s.town]; s.C['flag'](t) if not rm else None
        if not rm: s.light('day'); s.use(s.C['sign'],s.C['tl'].root,s.C['tl2'].root); s.C['tl'].set('green'); s.C['tl2'].set('green')
        getattr(s,s.id)(t,s.u,s.D,s.q)
        for o in s.dyn:
            if o not in s.on: show(o,False)
    # ------------------------------------------------ beats
    def duo(s,q):   # window two-shot: driver seated inside, speed camera peering over the roof
        q=smooth(clamp(q)); s.view((-1.25+.2*q,-1.55+.35*q,1.24),(lerp(.02,.12,q),1.42,lerp(1.40,1.35,q)),lerp(35,29.5,q),f=5,focus=lerp(3.1,2.8,q))
    duoh=duo
    SEAT=dict(chall=((-.02,.07,.045),.67),beetle=((-.03,.12,.0),.84),wagon=((0,.13,.05),.80))
    def window(s,k,x,v,z,stop=None,joy=0,**kw):   # z 0..1 = how far the driver has turned to the window; stop = time the car halts (body rocks, then settles)
        o,sc=s.SEAT[k]; t=s.t; z=clamp(z); h=kw.pop('head',(0,0,0)); rk=0
        if stop is not None: rk=.22*math.sin(clamp((t-stop+.45)/.55)*PI)*(t<stop+.1)-.07*spring(t,stop+.1,11,5)*(t>=stop+.1)
        w=.012*sin(t*13)*joy; W=lambda x:tuple((a,b,c+w*x) for a,b,c in WHEEL(x))
        s.drive(k,x,1.7,-1,v,out=o,sc=sc,lean=(rk+.05*z,.10*z),head=(lerp(.12,.92,smooth(z))+h[0]+.06*sin(t*8.5)*joy,-.10*z-rk*.7+h[1]+(.05 if k!='chall' else .025)*sin(t*17)*joy,-.10*z+h[2]+(.09 if k!='chall' else .05)*sin(t*8.5)*joy),bob=(-.018 if k=='chall' else .016)*abs(sin(t*8.5))*joy,L=W(1),R=W(-1),**kw)
        c=s.cars[k]; zz=1.10 if k=='chall' else 1.0; c['body'].scale=(1,1,zz); c['seat'].scale=(1,1,1/zz); s.key.energy=6; s.keyo.location=(x-.75,.15,1.62); s.keyo.rotation_euler=(Vector((x+.25,1.35,1.02))-s.keyo.location).to_track_quat('-Z','Y').to_euler()
        for q in list(s.P[s.seat[k]].leg)+list(s.P[s.seat[k]].shoe): show(q,False)
    HD=staticmethod(lambda dz=0,dy=0:(-.02,2.45+dy,1.98+dz)); PS=(-.55,4.4,.14)
    def s1_1(s,t,u,D,q):
        s.light('gold'); T1=at('doesnt')-.07; fl=s.flash(at('camera')+.02); Q=(t-T1)/(at('in')-T1)
        if t<T1:
            k=clamp(t/T1); x=lerp(6.2,.75,k**.85); s.view((-3.9+.35*k,.35,.80+.05*k),(1.4,2.35,1.58),42,f=5,focus=max(2,x+2)); s.window('chall',x,11,0,shades=True,eyes='smug',mouth='smug'); s.sc3(pos=(1.9,4.4,.14),head=(1.7,3.55,3.25-.1*k),mood='angry',look=(.45,-.45),flash=fl,tilt=.1)
        else:
            s.duo(Q); y=io(t,T1,T1+.7); s.window('chall',.9*(1-out(t,T1-.1,T1+.55)),3*(1-prog(t,T1,T1+.5)),io(t,T1+.12,T1+.62),stop=T1+.45,eyes='wide',mouth='o',look=(-.05,.35)); s.sc3(pos=s.PS,head=s.HD(.22*(1-y),.3*(1-y)),mood='curious',lid=0,look=(.35,-.6),tilt=.14*y,sz=1.0)
    def s1_2(s,t,u,D,q):
        s.light('gold'); T1=at('doesnt')-.07; p=at('pays'); s.duo((t-T1)/(at('in')-T1)); w=t>p; J=prog(t,p,p+.25); s.window('chall',0,0,1,stop=T1+.45,joy=J,eyes='star' if w else 'wide',mouth='grin' if w else 'o',look=(-.05,.3)); k=back(t,p-.05,p+.4)
        s.sc3(pos=s.PS,head=s.HD(.05*abs(sin((t-p)*8))*w),mood='star' if t>p-.05 else 'curious',lid=0,look=(.35,-.6),tilt=.14+.08*sin(t*7)*J,sz=1.0); s.rain(s.coin,24,(-.1,2.2,2.5),p,3,2.2,2.4,6.0); s.rain(s.conf,50,(0,2.0,2.7),p,5,3.2,2.5,3.0,spin=9); s.give(s.tk[0],k,.37,t)
    def give(s,o,k,sc,t):   # paper glides from the speed camera to the driver's window
        if k<=.12: return
        e=smooth(clamp(k)); a=(-.2,1.95,1.75); b=(-.53,.45,1.0); o.location=(lerp(a[0],b[0],e),lerp(a[1],b[1],e),lerp(a[2],b[2],e)+.12*sin(e*PI)+.012*sin(t*4)); o.rotation_euler=(0,.05*sin(t*3)-.05+.3*(1-e),-.36); o.scale=(sc*lerp(.12,1,e),)*3; s.use(o)
    def traffic(s,t,t0,L,v=9):   # L: (car, lane, dir, delay)
        for k,y,d,dl in L: x=d*(-13+v*(t-t0-dl)); (s.drive(k,x,y,d,v,eyes='normal' if k!='chall' else 'smug',shades=k=='chall') if -14<x*d<13 else None)
    def kids(s,t,m='o',e='worry',y=4.55,x=0,**k): s.act('boy',(x-.42,y),.12,eyes=e,mouth=m,**k); s.act('girl',(x+.42,y),-.12,eyes=e,mouth=m,**k)
    def s2(s,t,u,D,q):
        k=io(t,s.a-.1,s.a+2.7); p=mix((11,-27,17),(.7,-7.2,1.6),k); l=mix((0,6,3.4),(.05,4.2,1.35),k); s.view(p,l,lerp(38,19.5,k),f=None if k<.6 else 5,focus=11.7 if k>.6 else None); s.traffic(t,s.a-.75,[('chall',-1.7,1,.2),('taxi',1.7,-1,.0),('olds',-1.7,1,1.15),('beetle',1.7,-1,1.3),('wagon',-1.7,1,2.2),('taxi',1.7,-1,2.75)],10.5) if t<s.a+3.0 else s.traffic(t,s.a+2.35,[('chall',-1.7,1,0),('olds',1.7,-1,.55)],12)
        lx=sin(t*3.1)*.9; s.kids(t,'wavy' if t<at('school') else 'o','worry',look=(lx,0),head=(lx*.4,0,0)); s.C['tl'].set('red'); s.C['tl2'].set('red'); s.sc3(mood='sleepy',head=(2.0,3.95,3.4),aim=(0,-6,.5)) if False else None
    def s3(s,t,u,D,q):
        d=at('bigger'); b=at('fine',1)+.06; x=lerp(-12.5,-5.0,prog(t,s.a,d)**.8) if t<d else -5.0+(t-d)*(3.4/(b-d)) if t<b else -1.6+(t-b)*11.5
        s.view((7.4,-4.6-.3*q,1.15+.1*q),(-1.5,-1.35,1.55),lerp(33,36,q),f=5,focus=9,shake=.03*math.exp(-abs(t-b)*4)*(t>b)); s.drive('chall',x,-1.7,1,10,yaw=0,shades=True,mouth='smug' if t<b else 'grin',eyes='smug'); z=lerp(7.5,1.95,1-(1-prog(t,d-.12,d+.22))**2)+.12*spring(t,d+.22,18,7)
        if t>d-.12: o=s.fineB if t<b else s.fineH; o.location=(0,-1.65,z); o.rotation_euler=(.0,0,PI/2); s.use(o)
        s.rain(s.scrap,20,(.4,-1.7,1.5),b-.02,4,6,3.2,7,sp=1.2); 
        if t>b:
            for o in s.scrap: o.location.x+=(t-b)*2.2
    def s4_1(s,t,u,D,q):
        s.light('room'); s.use(s.room); s.game(t); s.view((198.3+.35*q,-6.6+.5*q,1.6),(200.0,.4,1.3),31,f=4,focus=6.6); s.kevin(t,'smile' if u<1.1 else 'grin','happy' if 1.6<u<2.5 else 'normal',look=(-.2,.05) if u<1.7 else (.8,.0),turn=.15 if u<1.7 else .55)
    def kevin(s,t,m,e,look,turn,up=0):
        w=.012*sin(t*17); s.act('kevin',(199.25,-.62,-.17),-.05+turn*.3,seated=True,mouth=m,eyes=e,look=look,head=(turn,.04,0),L=((.24,-.16,.2),(.1,-.36,.3+w)) if up<=0 else UP(1,t,up),R=((-.24,-.16,.2),(-.1,-.36,.3-w)) if up<=0 else UP(-1,t,up),hands=('fist','fist')); 
        if up<=0: s.ctl.location=(199.25,-1.03,.8+.01*sin(t*9)); s.ctl.rotation_euler=(-.35,.03*sin(t*17),-.05+turn*.3); s.use(s.ctl)
    def game(s,t):
        k=int((t-s_4)*12)%28 if t<at('punish')-.02 else 28+int((t-at('punish'))*12)%8 if t<at('reward')-.05 else 36+min(23,int((t-at('reward'))*12)); s.gnode.image=s.gimg[max(0,min(59,k))]; s.tvl.color=(1,.25,.2) if 28<=k<36 else (.55,.7,1)
    def s4_2(s,t,u,D,q):
        s.light('room'); s.use(s.room); s.game(t); r=at('reward')
        if t<r-.1: z=io(t,s.a,r); s.view((200.35-.05*z,-2.9+.3*z,1.5),(200.95,.8,1.40),36,f=5,focus=3.6); s.kevin(t,'sad' if t>at('punish') else 'smile','worry',(.8,0),.6)
        else: s.view((198.6+.2*q,-6.3,1.6),(200.05,.4,1.42),33,f=4,focus=6.6); s.kevin(t,'grin','star',(.4,.2),.2,1); s.rain(s.coin,24,(201.0,.3,1.6),r,8,4.4,4.6,7.5,floor=.06)
    def s5(s,t,u,D,q):
        F=[s.a+.75,s.a+1.4,at('everyone')+.02,at('everyone')+.45]; s.view((-.6+1.2*q,-9.6,1.9),(.55,0,2.15),35,f=6,focus=11); hx=.4*sin((t-s.a)*2.4); s.sc3(head=(1.0+hx,2.5,3.4+.12*sin(t*3)),mood='curious' if t<s.a+.7 else 'wow',look=(hx*1.2,-.55),flash=s.flash(*F),tilt=.1*sin(t*2.6))
        s.traffic(t,s.a-1.0,[('wagon',-1.7,1,0),('taxi',1.7,-1,.1),('chall',-1.7,1,1.1),('beetle',1.7,-1,1.15),('olds',-1.7,1,2.05)],8.5)
    def s6_1(s,t,u,D,q):
        f=at('fine',2); g=at('get',0); b=s.a+.72; k=out(t,s.a-.25,s.a+.8); w=t<b+.05; y=io(t,b-.2,b+.4); s.duo(q); s.window('chall',lerp(6.5,0,k),9*(1-k),io(t,b,b+.4),stop=s.a+.62,shades=w,eyes='smug' if w else 'wide' if t<f else 'sad',mouth='smug' if w else 'o' if t<f else 'sad',look=(-.05,.3),brake=max(0,sin(clamp(u/.95)*PI))); s.sc3(pos=s.PS,head=s.HD(.15*(1-y),.2*(1-y)),mood='angry',look=(.35,-.6),flash=s.flash(b),tilt=.1,sz=1.0); s.give(s.fine,out(t,g-.05,f+.15),.39,t)
    def s6_2(s,t,u,D,q):
        l=at('lottery'); b=s.a+.62; k=out(t,s.a-.35,s.a+.85); w=t>l; J=prog(t,l,l+.25); s.duo(q); s.window('beetle',lerp(5.5,0,k),4*(1-k),io(t,b,b+.45),stop=s.a+.7,joy=J,eyes='star' if w else 'happy',mouth='grin' if w else 'smile',look=(-.05,.3)); s.sc3(pos=s.PS,head=s.HD(.16),mood='star' if w else 'happy',look=(.35,-.6),tilt=.1*sin(t*5)*J,sz=1.0); s.give(s.tk[0],out(t,at('get',1)+.05,l+.2),.37,t); s.rain(s.conf,46,(0,2.0,2.7),l,7,3.2,2.5,3.0,spin=9)
    def s7_1(s,t,u,D,q):
        w=at('clever'); s.view((.5-.25*q,-8.9+.6*q,1.3),(.3,-3,1.42),28,f=4,focus=4.2); s.act('hero',(-.1,-4.75),.05,eyes='normal' if t<w else 'smug',mouth='grin' if t<at('part')+.2 else 'smug',look=(.0,.1),R=((-.3,-.12,.22),(-.42,-.28,.42+.03*sin(t*6))) if t<w else CHIN(-1),L=HIP(1) if t<w else POINT(1,(.35,-.35,.75),.36),hands=('open','fist') if t<w else ('fist','point'),head=(.12*sin(t*2.2),.03,.08*sin(t*1.8)),bob=.012*abs(sin(t*7))); s.sc3(pos=(2.35,4.4,.14),head=(1.65,3.4,3.35),mood='happy',look=(-.35,-.6)); s.drive('chall',-4.3,-1.7,1,0,shades=True,eyes='smug',mouth='smug'); s.drive('beetle',4.4,1.7,-1,0,eyes='happy',mouth='smile')
    s7_2=lambda s,t,u,D,q:s.s7_1(t,2.0+u,2,1)
    def s8(s,t,u,D,q):
        ld=s.a+1.3; r=at('real'); z=lerp(9,3.45,1-(1-prog(t,s.a+.35,ld))**2)-.35*spring(t,ld,13,4); dn=t>ld; s.view((-.7+.9*q,-3.0+.5*q,1.7),(.1,4.5,2.1),33,f=4,focus=7.4); s.act('worker',(-1.15,4.45),.18,eyes='worry' if not dn else 'proud',mouth='o' if not dn else 'teeth',look=(.5,.8 if not dn else 0),head=(-.1,-.25 if not dn else 0,0),R=UP(-1,t,.5) if not dn else HIP(-1),L=UP(1,t,.5) if not dn else (UP(1,t) if t>r else HIP(1)),hands=('open','open')); s.act('curly',(1.35,4.45),-.18,eyes='wide' if not dn else 'happy',mouth='o' if not dn else 'grin',look=(-.5,.8),head=(.1,-.25 if not dn else 0,0),L=UP(1,t) if dn else None,R=UP(-1,t) if dn else SHRUG(-1))
        if dn: s.sc3(pos=(.1,4.5,.14),head=(.1+.12*spring(t,ld,13,4),4.1,z),mood='sleepy' if t<ld+.3 else 'wow' if t<r else 'happy',look=(.6*sin(t*4)*(t<r),-.3),flash=s.flash(r+.05),lid=.9 if t<ld+.18 else None)
        else: s.sc3(pos=(.1,4.5,z-3.1),head=(.1+.1*sin(t*5),4.1,z+.0),mood='shut'); s.stump.location=(.1,4.5,.14); s.use(s.stump); s.hook.location=(.1,4.1,z+.75); s.use(s.hook)
        s.rain(s.conf,60,(.1,3.4,4.3),r,9,6.5,4.6,3.4,spin=9); 
    def s9(s,t,u,D,q):
        d=(u/D)*3; f=d%1; k='day' if f<.62 else 'night'; s.light('dusk' if .5<f<.62 or (f>.93 and d<2.9) else k); 
        if f<.62: o=bpy.data.objects['sun']; o.rotation_euler=(.9,lerp(.9,-.9,f/.62),-.2)
        s.view((4.6-1.6*q,-15.5,6.6-.5*q),(.2,1.8,2.5),37); fl=[s.a+j/5.2 for j in range(1,19)]; s.sc3(head=(1.3+.35*sin(t*9),3.1,3.4),mood='wow',look=(sin(t*9),-.6),flash=s.flash(*fl)*.8)
        L=['wagon','taxi','olds','beetle','chall']
        for j,n in enumerate(L): dr=1 if j%2==0 else -1; x=((t*15+(0,5,8.7,18,17.4)[j])%26)-13; s.drive(n,x*dr,-1.7*dr,dr,8,eyes='normal',mouth='smile',shades=n=='chall')
    def s10_1(s,t,u,D,q):
        a,b=at('to',99) if False else at('thirtytwo'),at('twentyfive',1); v=lerp(24,32,io(t,s.a+.1,s.a+.9)); v=lerp(v,25,io(t,b-.45,b+.45)); s.led.root.location=(-.15,4.5,-.24); s.led.set(v); s.on.add(s.led.root); s.view((-1.2+.8*q,-6.0+.4*q,2.0),(.25,4.5,2.4),26,f=5,focus=10.8); sl=io(t,b-.5,b+.4)
        s.sc3(pos=(2.35,4.7,.14),head=(1.62,4.05,3.35),mood='curious' if t<b else 'happy',look=(-.8,-.1)); X=t*lerp(8,8,sl)
        for n,dl,y,dr in(('chall',.0,-1.7,1),('taxi',.5,1.7,-1),('olds',1.35,-1.7,1),('wagon',2.0,1.7,-1)):
            x=-8+9*(u-dl); s.drive(n,x*dr,y,dr,8,eyes='normal',shades=n=='chall') if -8<x<8 else None
    def s10_2(s,t,u,D,q):
        s.led.root.location=(-.15,4.5,-.24); s.led.set(25); s.on.add(s.led.root); s.view((-.4+.3*q,-5.6+.2*q,2.0),(.25,4.5,2.4),26,f=5,focus=10.4); s.sc3(pos=(2.35,4.7,.14),head=(1.62,4.05,3.35+.1*abs(sin(t*7))),mood='star',tilt=.1*sin(t*6)); x=-3.2+1.9*u; s.drive('beetle',x,-1.7,1,3,eyes='happy',mouth='grin',R=UP(-1,t,.4)) 
    def s11_1(s,t,u,D,q):
        s.view((.4-.3*q,-8.9+.45*q,1.35),(.02,-3,1.27),31,f=4,focus=4.0); b=.05*abs(sin(t*8)); s.act('winner',(-.05,-4.75),.0,eyes='star',mouth='grin',L=((.36,-.16,.2),(.5,-.34,.12)),R=((-.36,-.16,.2),(-.5,-.34,.12)),hands=('fist','fist'),bob=b,head=(.1*sin(t*4),0,.06*sin(t*5))); o=s.cheque; k=io(t,s.a-.15,s.a+.4); o.location=(-.05,-5.25,.14+.62+b*.5); o.rotation_euler=(-.1,.015*sin(t*3),0); o.scale=(.93*lerp(.6,1,k),)*3; s.use(o); h=at('three',1); s.chq.scale=(1+.16*math.exp(-max(0,t-h-.12)*5)*prog(t,h,h+.12),)*3
        c=s.cars['wagon']; rc.drive(c,-.7,-1.7,1,t,0); s.on.add(c['root']); s.sc3(pos=(2.35,4.4,.14),head=(1.7,3.2,3.55),mood='star',tilt=.12*sin(t*6)); s.rain(s.coin,28,(.3,-3.2,3.4),h-.25,11,3.8,3.2,6.5); s.rain(s.conf,60,(0,-3.4,3.6),s.a+.05,12,5,3.6,3.2,spin=9)
    def s11_2(s,t,u,D,q):
        x=2.4-3.6*u; s.view((x-1.15,-.95,1.26),(x+.06,1.45,1.24),33,f=2.8,focus=2.7); s.window('wagon',x,5,.62,eyes='bored',mouth='flat',look=(-.15,0),brow=(0,.05)); s.C['tl'].set('green')
    def s12(s,t,u,D,q):
        s.light('dusk'); s.view((.9-.4*q,-1.3+.3*q,1.5),(.62,4.5,1.6),32,f=4,focus=5.9); s.stump.location=(1.45,4.5,.14); s.use(s.stump); st=at('street'); s.act('hero',(.0,4.4),.08,eyes='worry',mouth='wavy',look=(.8,-.2) if t<st else (0,.05),head=(.45*(1-io(t,st-.3,st)),0,.08),L=SHRUG(1,t),R=SHRUG(-1,t))
    s13_1=lambda s,t,u,D,q:s.s12(t,2.3,2.3,1); s13_2=s13_1
    def s14(s,t,u,D,q):
        s.light('dusk'); w=at('wear'); z=io(t,at('novelty')+.2,w+.6); s.view((.2+.3*q,-1.8+.3*q,1.6),(.5,4.5,1.8),33,f=4,focus=6.2); s.act('kevin',(-.62,4.4),.16,eyes='normal' if t<w-.2 else 'worry',mouth='o' if int(t*7)%3 else 'smile' if t<w+.5 else 'wavy',look=(.4,.1),head=(-.1+.5*io(t,w-.1,w+.3),0,0),R=((-.3,-.12,.22),(-.42,-.28,.42+.04*sin(t*7))),L=((.3,-.12,.22),(.4,-.3,.36+.04*sin(t*6)))) ; s.sc3(pos=(1.75,4.5,.14),head=(lerp(1.2,1.6,z),3.75,lerp(3.15,2.0,z)+.03*sin(t*2)),aim=mix((0,-9,1.6),(1.7,-3,-1.8),z),mood='curious' if z<.3 else 'sleepy' if z<.85 else 'shut',tilt=lerp(.05,.4,z),look=(-.2,-.1),lid=lerp(.1,1,z))
    def cross(s,t,q,win):
        s.light('dusk'); s.C['tl'].set('red'); s.C['tl2'].set('red'); z=s.a if not win else BE[[b['id'] for b in BE].index('s15_1')]['start']; k=(t-z)/6.0; y=lerp(4.2,-1.0,k); w=t*7.5
        s.act('boy',(-.45,y,.01),.0,walk=w if not win else None,eyes='happy',mouth='grin',R=UP(-1,t,.6) if win else None,L=UP(1,t) if win else None,bob=.05*abs(sin(t*9)) if win else 0); s.act('girl',(.45,y+.35,.01),.0,walk=w+1 if not win else None,eyes='happy',mouth='grin',L=UP(1,t) if win else None,R=UP(-1,t) if win else None,bob=.05*abs(sin(t*9+1)) if win else 0)
    def s15_1(s,t,u,D,q):
        s.view((.3,-9.4+.6*q,1.9),(.2,1.5,1.75),33,f=5,focus=11); s.cross(t,q,False); k=out(t,s.a+.6,s.a+2.2); s.drive('chall',lerp(-9.5,-3.95,k),-1.7,1,6*(1-k),.6*sin(clamp((t-s.a-.6)/1.6)*PI),eyes='normal',mouth='flat',shades=t<at('stop')); s.drive('wagon',lerp(9.5,4.0,k),1.7,-1,6*(1-k),0,eyes='happy',mouth='smile'); s.sc3(pos=(2.35,4.5,.14),head=(1.75,3.4,3.55),mood='happy',look=(-.5,-.6),aim=(0,-7,1))
    def s15_2(s,t,u,D,q):
        p=at('pay',2)-.05; s.view((.3,-8.8-1.6*q,1.9+.4*q),(.2,1.5,lerp(1.75,2.2,q)),34,f=None); s.cross(t,q,t>p); s.drive('chall',-3.95,-1.7,1,0,0,eyes='worry' if t<at('else') else 'smug',mouth='flat'); s.drive('wagon',4.0,1.7,-1,0,0,eyes='star' if t>p else 'happy',mouth='grin'); s.sc3(pos=(2.35,4.5,.14),head=(1.75,3.4,3.55),mood='star' if t>p else 'happy',look=(-.5,-.6),aim=(0,-7,1),tilt=.1*sin(t*6)*(t>p))
        for i,(x,y,z) in enumerate([(-.55,.1,2.55),(.75,.5,2.9),(2.2,.2,2.35),(-1.9,2.2,4.1),(.5,2.6,4.45),(3.0,2.6,4.6)]):
            k=back(t,p+i*.07,p+.4+i*.07)
            if k>0: o=s.tk[i]; o.location=mix((1.7,2.8,3.4),(x,y,z+.06*sin(t*4+i)),clamp(k)); o.rotation_euler=(0,.12*sin(t*3+i),.1*sin(t*2+i*2)); o.scale=(max(.05,.9*k),)*3; s.use(o)
        s.rain(s.conf,60,(1.0,1.5,4.6),p,13,8,3.4,3.0,spin=9)
    def s16(s,t,u,D,q):
        f=at('fine',4); p=at('prize',1); s.view((.35-.2*q,-1.0+.35*q,1.4),(.25,4.5,1.6),34,f=4,focus=5.3); kf=back(t,f-.12,f+.25); kp=back(t,p-.12,p+.25); fl=s.flash(BE[-1]['end']-.14)
        lh=((-.32,-.08,.3),(-.44,-.2,lerp(.2,.52,clamp(kf)))); rh=((.32,-.08,.3),(.44,-.2,lerp(.2,.52,clamp(kp)))); s.act('hero',(-.12,4.3),0,eyes='normal' if t<f else 'worry' if t<p-.1 else 'happy',mouth='smile' if t<at('what',0) else 'grin' if t<f or t>p else 'wavy',look=(-.7,.2) if f<t<p-.1 else (.6,.2) if p-.1<t<p+.5 else (0,.05),head=((-.3 if f<t<p-.1 else .3 if p-.1<t<p+.5 else .1*sin(t*2)),0,.05*sin(t*3)),R=lh if kf>0 else ((-.3,-.1,.22),(-.4,-.28,.38+.03*sin(t*5))),L=rh if kp>0 else HIP(1),hands=('fist' if kf>0 else 'open','fist'))
        if kf>0: o=s.fine; o.location=(-.62,4.08,.14+.92*(.42+.52)+.47); o.rotation_euler=(0,-.09+.02*sin(t*4),.06); o.scale=(.78*max(.05,kf),)*3; s.use(o)
        if kp>0: o=s.tk[0]; o.location=(.46,4.06,.14+.92*(.42+.52)+.33); o.rotation_euler=(0,.07+.02*sin(t*4+1),-.06); o.scale=(.62*max(.05,kp),)*3; s.use(o)
        s.sc3(pos=(1.7,4.7,.14),head=(.95+.05*sin(t*2),4.35,2.95),mood='curious' if t<f-.1 else 'angry' if t<p-.1 else 'star',look=(-.3,-.35),flash=fl,tilt=.08*sin(t*3)); s.C['tl'].set('green')
s_4=next(b['start'] for b in BE if b['id']=='s4_1')
def sheet(F,items,out):
    for i,(b,f) in enumerate(items):
        q=next(x for x in BE if x['id']==b); F.frame(lerp(q['start'],q['end'],f)); shoot(f'{out}/{i:02d}_{b}.jpg'); print(b,f,flush=True)
