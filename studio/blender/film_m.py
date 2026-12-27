import json,sys,time,os
from lib import *; import look; from look import *; from mtown import *; import realcar as rc; from cast_m import *; from film import paperT; import town
PJ='/root/growkaz-stickman-studio/projects/mumbai/'
J=json.load(open(PJ+'story/shots.json')); BE=J['shots'][0]['beats']; WD=json.load(open(PJ+'timeline/words.json'))['words']; FPS=24
cl=lambda s:''.join(c for c in s.lower() if c.isalnum())
def at(s,n=0): L=[w['start'] for w in WD if cl(w['word']).startswith(s)]; return L[min(n,len(L)-1)]
BT={b['id']:b for b in BE}
def wat(b,s,n=0): L=[w['start'] for w in WD if cl(w['word']).startswith(s) and BT[b]['start']-.15<=w['start']<BT[b]['end']+.05]; return L[min(n,len(L)-1)]
CHEST=lambda x,dz=0:((x*.27,-.13,.20),(x*.13,-.27,.30+dz))
SIP=lambda x:((x*.30,-.14,.30),(x*.075,-.285,.545))
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
def bucketT():
    e=empty(); lathe([(0,0),(.20,0),(.215,.02),(.26,.44),(.275,.45),(.275,.475),(.255,.475),(.245,.44),(.20,.05),(0,.05)],M('#c9ced6',.22,1),e,seg=48); yp=M('#ffc400',.12,0,1,.18); cyl(.245,.03,yp,e,(0,0,.40),bev=.01); lathe([(.222,.12),(.256,.34)],M('#ffffff',.5),e,seg=48).scale=(1.012,1.012,1); text('PAINT',.13,.004,M('#2a1a3a',.5),e,(0,-.252,.235),(PI/2-.1,0,0),bev=0)
    for a,l in((-1.9,.20),(-1.45,.30),(-1.05,.17),(1.05,.26),(1.45,.14),(1.95,.24)): lock(e,[(.27*sin(a),-.27*cos(a),.47),(.285*sin(a),-.285*cos(a),.44),(.27*sin(a),-.27*cos(a),.46-l)],.03,yp,(.8,1,1.25))
    tube([(.265*cos(a),.0,.44+.27*sin(a)) for a in[k*PI/10 for k in range(11)]],.011,M('#8a8f98',.3,1),e); return e
class Film:
    def __init__(s,pct=40,spp=8):
        T=time.time(); reset(); setup(1080,1920,pct,spp); s.sc=bpy.context.scene; coll('x'); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
        s.W=empty(); S=scenery(); S.parent=s.W; s.nl=nearlegs(s.W); [dup(S,s.W,(k*P,0,0)) for k in(-2,-1,1,2)]; tk=track(); tk.parent=s.W; tk.location=(0,0,0); [dup(tk,s.W,(k*P,y,0)) for k in(-2,-1,0,1,2) for y in(0,YB) if (k,y)!=(0,0)]
        s.plat=platform(); s.br=bridge(0); s.road=empty(s.W); [rbox((P*5,3.8,.05),0,M('#565a62',.9,bump=(30,.5,.15)),s.road,(0,-6.0,.0),seg=1)]; [rbox((2.0,.14,.012),0,M('#f6f4ee',.7),s.road,(-P*2.5+k*4.32,-6.0,.032),seg=1) for k in range(40)]; flat(s.road)
        s.yel=[yelgroup(None,0,0) for _ in range(6)]; s.tr=Train(3); s.on=set(); _o=s.tr.set; s.tr.set=lambda *a,**k:(s.on.add(s.tr.root),_o(*a,**k))[1]; s.P={k:f() for k,f in CASTM.items()}; s.P['raj2']=CASTM['raj'](); s.P['singh']=CAST['singh'](); s.P['boy']=CAST['boy'](); s.P['girl']=CAST['girl'](); s.pcs={k:p.scale for k,p in s.P.items()}
        s.taxi=rc.load('taxi')
        for m in [m for o in kids(s.taxi['body']) if o.type=='MESH' for m in o.data.materials if m]:   # Mumbai kaali-peeli: black body, yellow roof
            if m.name.lower().startswith('taxi_old_bodycolour'):
                nt=m.node_tree; pb=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sp.inputs[0]); g=nt.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=1.02; nt.links.new(sp.outputs[2],g.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(g.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(*lin('#16161c'),1); mx.inputs[7].default_value=(*lin('#ffc400'),1)
                for l in list(pb.inputs['Base Color'].links): nt.links.remove(l)
                nt.links.new(mx.outputs[2],pb.inputs['Base Color'])
        # props
        g=s.chai=empty(); lathe([(0,0),(.038,0),(.040,.01),(.046,.135),(.043,.135),(.037,.015),(0,.015)],glass('#ffffff',.5),g,seg=32); s.tea=lathe([(0,.016),(.0365,.016),(.042,.105),(0,.105)],M('#b06a2c',.25,0,.6,.06),g,seg=32); g.scale=(1.35,)*3
        s.pour=tube([(0,0,0),(0,0,-.3),(0,0,-.6),(0,0,-.9)],.016,M('#b06a2c',.2,0,.8,.05)); s.drop=[ball(.022,M('#b06a2c',.2,0,.8,.05),None,(0,0,0),u=12,v=8) for _ in range(14)]
        s.fine=paperT(.42,.56); n=s.note=empty(); rbox((.34,.012,.16),.004,M('#c8a0d8',.7),n,seg=1); rbox((.30,.014,.12),.004,M('#dcc0e8',.7),n,seg=1); text('Rs 500',.075,.002,M('#5a2a78',.6),n,(0,-.009,0),bev=0); flat(n)
        s.bk=bucketT(); flat(s.bk); g=s.bkg=empty(s.bk); gm=M('#1c1f28',.22,0,1); [tube([(x*.095+.075*cos(a),-.285,.30+.07*sin(a)) for a in[k*2*PI/16 for k in range(16)]],.010,gm,g,cyc=True) for x in(-1,1)]; tube([(-.02,-.285,.31),(.0,-.292,.32),(.02,-.285,.31)],.009,gm,g); [ball(.05,M('#ffffff',.15,0,1,.2),g,(x*.095,-.255,.30),(1,.5,1)) for x in(-1,1)]; [ball(.024,M('#0c0a10',.1,0,1),g,(x*.095,-.282,.30),(1,.4,1)) for x in(-1,1)]; tube([(-.05,-.262,.185),(0,-.262,.168),(.05,-.262,.185)],.008,gm,g)
        g=s.sign=empty(); [cyl(.045,2.5,M('#8f959c',.4,.6),g,(x,0,0),bev=.01,seg=16) for x in(-.55,.55)]; rbox((1.75,.07,1.35),.05,M('#d6281f',.4,0,.5),g,(0,-.05,1.95),seg=3); rbox((1.63,.02,1.23),.03,M('#fffaf0',.5),g,(0,-.09,1.95),seg=2); text('DANGER',.34,.01,M('#d6281f',.5),g,(0,-.105,2.32),bev=0); ik=M('#17151a',.5); text('DO NOT CROSS',.175,.006,ik,g,(0,-.105,2.02),bev=0); text('THE TRACKS',.175,.006,ik,g,(0,-.105,1.82),bev=0); [text(t,.052,.004,M('#6a6570',.6),g,(0,-.105,1.62-k*.075),bev=0) for k,t in enumerate(('subject to terms, conditions, section 147,','sub-section 12, paragraph 9, and also','please stop reading, a train is coming'))]; flat(g)
        g=s.post=empty(); fr=M('#3a2030',.4,0,.4); rbox((1.9,.05,2.3),.02,M('#c9182a',.7),g,(0,.42,1.75),seg=1); [rbox((.12,.62,2.5),.03,fr,g,(x,.12,1.75),seg=2) for x in(-1.0,1.0)]; [rbox((2.12,.62,.12),.03,fr,g,(0,.12,z),seg=2) for z in(.55,2.95)]; rbox((1.88,.04,.42),.02,M('#ffc80f',.5,0,.4),g,(0,-.16,.84),seg=2); text('DO I LOOK LATE?',.185,.006,ik,g,(0,-.185,.84),bev=0); [cyl(.06,.6,fr,g,(x,.12,0),bev=.01,seg=14) for x in(-.8,.8)]
        ray=lambda a:(lambda q:(q*cos(a),q*sin(a)))(min(.94/max(1e-6,abs(cos(a))),1.14/max(1e-6,abs(sin(a)))))
        for k in range(16): a=k*PI/8; m=extr([[(0,0),ray(a),ray(a+PI/16)]],.01,M('#ff8a2a',.7),g,(0,.385,1.75),(PI/2,0,0))
        flat(s.post); cb=M('#c9182a',.7)
        g=s.bd=empty(); rbox((2.5,.22,2.35),.12,M('#17181f',.35,0,.7),g,(0,0,1.9),seg=5); rbox((2.62,.1,2.47),.14,M('#e9e6de',.5),g,(0,.09,1.9),seg=4); rbox((2.26,.03,.46),.04,M('#5b2a86',.4,0,.5),g,(0,-.115,2.74),seg=2); text('DEATHS PER YEAR',.215,.006,M('#ffffff',.4,0,0,.6),g,(0,-.14,2.73),bev=0); [cyl(.06,.8,M('#8f959c',.4,.6),g,(x,.05,0),bev=.01,seg=16) for x in(-.8,.8)]; flat(g); s.num={c:text('40',1.32,.01,M(h,.3,0,0,1.7),s.bd,(0,-.125,1.80),bev=0) for c,h in(('r','#ff4a30'),('a','#ffae1a'),('g','#35f07c'))}; s.yr=text('2009',.30,.008,M('#ffe9b0',.4,0,0,1.0),s.bd,(0,-.125,1.0),bev=0)
        g=s.wall=empty(); rbox((9,1.0,6.2),.05,bricks('#b5553c','#e0cdb4',.62,.24),g,(0,0,3.1),seg=2); rbox((9.4,1.3,.35),.05,M('#d8cbb4',.8),g,(0,0,6.3),seg=2); flat(g); s.rob=town.SpeedCam()
        s.dy=[]; 
        for k in range(10): e=empty(); lathe([(0,.0),(.05,.0),(.105,.05),(.11,.065),(.09,.055),(0,.03)],M('#b5653a',.8),e,seg=24); lock(e,[(0,-.0,.05),(0,-.01,.12),(.005,0,.20)],.034,M('#ffb347',.4,0,0,14),(.7,1,.05)); l=bpy.data.lights.new('d','POINT'); l.energy=0; l.color=(1,.6,.25); l.shadow_soft_size=.08; lo=link(bpy.data.objects.new('d',l),e,(0,-.08,.22)); s.dy.append((e,l))
        g=s.bb=empty(); rbox((2.0,.06,1.3),.03,M('#1f4a3c',.8),g,(0,0,2.0),seg=2); rbox((2.12,.05,1.42),.04,M('#a8683a',.6),g,(0,.02,2.0),seg=2); w=M('#f4f4ec',.9); text('60 mph + tea',.20,.004,w,g,(0,-.045,2.38),bev=0); text('= plenty of time',.20,.004,w,g,(0,-.045,2.08),bev=0); [cyl(.035,2.7,M('#a8683a',.6),g,(x,.06,0),(0,0,0),.01,12) for x in(-.85,.85)]; s.X=empty(g,(0,-.07,2.0)); [tube([(-.55,0,-.36*q),(.55,0,.36*q)],.035,M('#ff4a30',.5,0,0,.4),s.X) for q in(-1,1)]; text('- Raj',.12,.004,w,g,(.72,-.045,1.52),bev=0); flat(g,keep=lambda o:o is s.X or o.parent is s.X)
        s.conf=[]; cs=['#ff4f5e','#ffc400','#2fc6a4','#3f8cff','#ff8ad0','#ffffff']
        s.key=bpy.data.lights.new('key','AREA'); s.key.size=1.2; s.key.color=(1,.9,.76); s.key.energy=0; s.keyo=link(bpy.data.objects.new('key',s.key))
        s.dyn=[s.nl,s.plat,s.br,s.road,s.tr.root,s.taxi['root'],s.chai,s.pour,s.fine,s.note,s.bk,s.bkg,s.sign,s.post,s.bd,s.wall,s.rob.root,s.bb]+[p.root for p in s.P.values()]+[y[0] for y in s.yel]+s.drop+[d[0] for d in s.dy]; s.mbo=[]; s.mode=None; print('film built',round(time.time()-T,1),len(bpy.data.objects),flush=True)
    # ---- helpers
    def use(s,*r):
        for o in r: s.on.add(o); show(o,True)
    def act(s,n,pos,yaw=0,**kw):
        p=s.P[n]; p.seated=False; p.root.parent=None; p.scale=s.pcs[n]*kw.pop('sc',1); p.set((pos[0],pos[1],pos[2] if len(pos)>2 else 0),yaw,t=s.t,**kw); s.on.add(p.root); return p
    def hand(s,p,i,off=(0,0,0)):
        v=p.body.location+Euler(p.body.rotation_euler).to_matrix()@p.hand[i].location; v=Matrix.Rotation(p.root.rotation_euler[2],3,'Z')@(Vector(v)+Vector(off)); k=p.root.scale; return p.root.location+Vector((v.x*k[0],v.y*k[1],v.z*k[2]))
    def hold(s,p,i,o,off=(0,-.06,.0),rot=(0,0,0)): o.location=s.hand(p,i,off); o.rotation_euler=(rot[0],rot[1],rot[2]+p.root.rotation_euler[2]); s.use(o); return o
    def view(s,p,l,fov=34,f=None,focus=None,shake=0,roll=0):
        if shake: r=random.Random(int(s.t*FPS)); p=tuple(a+r.uniform(-1,1)*shake for a in p); l=tuple(a+r.uniform(-1,1)*shake*.6 for a in l)
        cam(p,l,fov,focus,f,roll); s.eyeto=p
    def keyl(s,frm,to,e,size=1.2,col=(1,.9,.76)): s.key.energy=e; s.key.size=size; s.key.color=col; s.keyo.location=frm; s.keyo.rotation_euler=(Vector(to)-Vector(frm)).to_track_quat('-Z','Y').to_euler()
    def light(s,k):
        if k==s.mode: return
        s.mode=k
        if k=='day': world('#3f8fe6','#ffe6c4',.95); sun((.92,.05,-.62),4.1,'#ffe2b4',.03)
        if k=='gold': world('#3f86e0','#ffd6a0',.92); sun((1.08,.0,-.95),4.5,'#ffcf92',.025)
        if k=='rim': world('#4a86d8','#ffcf98',.85); sun((1.15,.0,.75),4.8,'#ffc684',.025)
        if k=='dusk': world('#1b2f74','#c08fb0',.80); sun((1.15,.0,.6),1.15,'#ffc09a',.08)
    def scroll(s,v,x0=0):   # treadmill: the city streams past a train that holds its place in frame
        x=(-(s.t-s.a)*v+x0)%P; s.W.location=(x,0,0); s.mb(s.W,(-v,0,0))
    def mb(s,o,v): s.mbo.append((o,Vector(v)))
    def groups(s,X,vis=None,k=None,eaten=None):   # X: list of group centres
        for i,x in enumerate(X):
            R,L=s.yel[i]; R.location=(x,0,0); s.use(R)
            for j,e in enumerate(L): q=1 if k is None else clamp(k(i,j)); e.scale=(1,max(.001,q),1); e.location=((j-1.5)*SP,-1.32,.36); e.rotation_euler=(0,0,0); show(e,q>.01)
    def frame(s,t):
        for o,_ in s.mbo:
            o.animation_data_clear()
        s.mbo=[]; s.t=t; s.on=set(); i=max(0,next((k for k,b in enumerate(BE) if t<b['end']),len(BE)-1)); b=BE[i]; s.id=b['id']; s.u=t-b['start']; s.D=b['end']-b['start']; s.q=clamp(s.u/s.D); s.a=b['start']; s.key.energy=0; s.W.location=(0,0,0); s.light('gold'); show(s.bkg,False)
        for _,l in s.dy: l.energy=0
        s.id not in('m4_1','m4_2','m2_1','m9_1') and s.use(s.nl); getattr(s,s.id)(t,s.u,s.D,s.q)
        for o in s.dyn:
            if o not in s.on: show(o,False)
        s.sc.render.use_motion_blur=bool(s.mbo); s.sc.render.motion_blur_shutter=.5
        for o,v in s.mbo:
            L=Vector(o.location)
            for f,k in((0,-1),(2,1)): o.location=L+v*k/FPS; o.keyframe_insert('location',frame=f)
        s.sc.frame_set(1)
    RW=staticmethod(lambda t,k=7.6:t*k)
    # ---- beats
    def m1(s,t,u,D,q):
        w=at('lying'); k=io(t,w-.12,w+.12); s.use(s.plat); x=-.3+1.05*u; s.view((x+4.15-.35*q,-4.25+.15*q,1.42),(x-3.2,-1.35,2.05),36,f=5.5,focus=4.1)
        p=s.act('raj',(x,-3.15),PI/2-.10,walk=s.RW(t),eyes='happy' if t<w+.1 else 'normal',mouth='smile',look=(-.1,-.45),head=(0,.10+.03*sin(t*7.6*2),.03*sin(t*7.6)),R=CHEST(-1,.02+.01*sin(t*15)),hands=('fist','open'),bob=.012*abs(sin(t*7.6))); s.hold(p,0,s.chai,(0,-.075,-.02)); s.keyl((x+3,-6.2,2.6),(x,-3.1,1.5),60)
        X=-9.2+1.75*u; s.tr.set(X,0,1,mood='innocent' if t<w-.05 else 'smug',mouth='whistle' if t<w else 'smug',look=(lerp(-.9,-.42,k),lerp(.45,-.1,k)),t=t,v=3,board='SLOW' if t<w+.02 else 'LIAR',squash=.6*spring(t,w,16,6),blink=False)
    def m2_1(s,t,u,D,q):
        s.scroll(27); s.view((8.4-1.0*q,-5.9+.4*q,1.0),(-1.5,-.1,1.95),36,None,None,shake=.022); s.tr.set(.25*sin(t*3),0,1,mood='fast',mouth='flat',open_=.42+.10*sin(t*19),look=(-.05,0),t=t,v=27,board='FAST',squash=-.35+.1*sin(t*13),beam=0,blink=False)
    def m2_2(s,t,u,D,q):
        s.light('rim'); s.use(s.plat); ph=u*5.2; x=-6.4+1.15*u; s.view((7.6,-2.05,1.62),(-3.0,-.55,2.05),36,f=6,focus=10.5)
        p=s.act('raj',(4.15,-2.44,.06),-PI/2-.10,eyes='happy',mouth='smile',head=(-.10+.05*sin(t*2),0,.05*sin(t*2.6)),R=SIP(-1) if t<s.a+.7 else CHEST(-1),L=HIP(1),hands=('fist','fist')); s.hold(p,0,s.chai,(0,-.075,-.02)); s.tr.set(x,0,1,mood='sleepy',mouth='whistle',look=(.5*sin(t*1.7),.35),t=t,walk=ph,n=1,board='SLOW'); s.keyl((3,-7,3.5),(-4,-.5,2.4),130,2)
    def m3_1(s,t,u,D,q):
        s.use(s.plat); w=wat('m3_1','well'); n=wat('m3_1','only'); s.view((.25-.2*q,-5.95+.35*q,1.62),(.02,-3.0,1.52),30,f=2.8,focus=2.9); lk=io(t,w-.05,w+.25); sp=io(t,n-.15,n+.1); dn=prog(t,n+.75,n+.95)
        WR=((-.30,-.17,.25),(-.02,-.30,.36)); C=CHEST(-1,.05); R=tuple(mix(a,b,lk) for a,b in zip(C,WR)); p=s.act('raj',(0,-3.0),.05,eyes='smug' if t<w else 'normal' if t<n+.45 else 'wide',mouth='smug' if t<n+.45 else 'flat' if t<n+.8 else 'wavy',look=(lerp(0,-.1,lk),-.55*lk) if t<n+.45 else (-.15,-.8),head=(.10*sin(t*2)*(1-lk),.22*lk+.05,0),R=R,L=HIP(1) if t<w else None,hands=('fist','fist' if t<w else 'open'),brow=None if t<n+.45 else (.04,-.3)); s.hold(p,0,s.chai,(0,-.085,-.02),(0,-1.95*sp,0)); show(s.tea,sp<.6)
        if sp>.5:
            h=Vector(s.chai.location)+Vector((-.17,-.0,.05)); fl=clamp((t-n)/.3); m=1-prog(t,n+.55,n+.8)
            if m>0: tube_set(s.pour,[h,h+Vector((-.05,0,-.10*fl)),h+Vector((-.075,0,-.5*fl)),h+Vector((-.085,0,-1.25*fl))]); s.pour.scale=(1,1,1); s.use(s.pour)
            for i,o in enumerate(s.drop):
                r=random.Random(i); d=t-n-.28-r.random()*.5
                if 0<d<.45: o.location=(h.x-.085+(r.random()-.5)*1.6*d,h.y+(r.random()-.5)*1.4*d-.05,max(.02,2.0*r.uniform(.5,1)*d-5*d*d+.02)); s.use(o)
        s.keyl((-1.6,-6.0,2.6),(0,-3,1.55),42)
    def m3_2(s,t,u,D,q):
        s.use(s.plat); s.view((.10,-5.5+.75*smooth(q),1.66),(.02,-3.0,1.62),29,f=2.8,focus=2.2); k=back(t,s.a-.05,s.a+.28); s.act('raj',(0,-3.0),.0,eyes='smug',mouth='grin',look=(0,.0),head=(.0,.04,.09*sin(t*2.4)),R=((-.22,-.20,.36),(-.05+.0*k,-.30-.30*k,.44)),L=HIP(1),hands=('point','fist')); s.keyl((-1.6,-6.0,2.6),(0,-3,1.55),42)
    def race(s,t,cam_,tl,hero=False):
        s.scroll(20); s.use(s.road); s.tr.set(1.0+.12*sin(t*2),0,1,t=t,v=20,**tl); c=s.taxi; X=2.1+.10*sin(t*2.7); rc.drive(c,X,-5.6,1,t,20); c['root'].location.z=.03; s.on.add(c['root'])
        for e,sp,r,f in c['wheels']: sp.rotation_euler=(0,t*20/r%(2*PI),0)
        p=s.P['singh']; p.scale=c['s']; rc.sit(c,p,eyes='happy' if not hero else 'star',mouth='grin',L=WHEEL(1),R=WHEEL(-1) if not hero else UP(-1,t),hands=('fist','fist'),t=t,head=(-.5 if hero else -.25,0,.05*sin(t*7))); s.on.add(p.root); s.view(*cam_); s.keyl((X+5.5,-9.5,3.2),(X+.6,-5.6,1.1),190,1.6)
    def m4_1(s,t,u,D,q): s.race(t,((11.8-1.4*q,-10.2+.4*q,2.1),(.4,-2.6,1.95),41,None,None,.012),dict(mood='sleepy',mouth='smile',look=(-.3,-.1),board='SLOW'))
    def m4_2(s,t,u,D,q):
        w=at('taxi',0); s.race(t,((10.2,-7.6-.8*q,1.35),(2.0+.2*q,-3.3,1.78),40,None,None,.014),dict(mood='bored',mouth='flat',look=(-.75,-.35),board='SLOW',open_=.55*math.sin(clamp((u-.5)/1.1)*PI)),hero=t>wat('m4_2','swears'))
    def m5_1(s,t,u,D,q):
        s.light('dusk'); s.use(s.plat); s.view((.1,-10.2+.8*q,1.55),(.0,3,2.75),33,f=5,focus=6.8); X=16-26*prog(t,s.a-.2,s.a+D+1.4)*1.0; s.tr.set(X-6,0,-1,mood='innocent',t=t,v=14,board='FAST',lit=.55,beam=0); s.mb(s.tr.root,(-26/(D+1.6),0,0))
        for i,(n,x) in enumerate((('aunty',-2.0),('raj',-.85),('meera',.45),('sharma',1.65))): s.act(n,(x,-3.55-.12*(i%2)),PI+(.12,-.1,.08,-.12)[i],head=(.10*sin(t*1.1+i),-.04,0),blink=False)
    def m5_2(s,t,u,D,q):
        s.light('dusk'); s.use(s.plat); s.view((2.6-1.0*q,-5.2,.78),(-1.6-.5*q,-1.6,.75),36,f=2.4,focus=3.9); w=wat('m5_2','ten'); 
        for i,(e,l) in enumerate(s.dy):
            on=prog(t,w-.35+i*.13,w-.15+i*.13); r=random.Random(i+int(t*FPS/2)*31); e.location=(1.75-i*.62,-2.72+.10*((i*7)%3-1),.10+.06*((i*7)%3-1)*-.5); e.children[1].scale=(1,1,max(.001,on*r.uniform(.86,1.1))); l.energy=on*1.1*r.uniform(.85,1.1); s.use(e)
        s.tr.set(80,YB,1)
    def m6_1(s,t,u,D,q):
        s.light('day'); s.use(s.plat); w=wat('m6_1','raj'); r0=wat('m6_1','read'); s.view((.2,-8.2+.4*q,1.5),(.12,-2.8,1.66),32,f=5,focus=5.0); sx=-.12; k=prog(t,w-.45,w+.55); x1=lerp(-3.4,4.2,k)
        if t<w+.6: x,wk,yaw,ey=x1,t*13,PI/2-.25,'worry'; hd=(-.2,.15,0)
        else:   # leans back in, squints at the small print, then remembers the time
            b=out(t,r0-.35,r0-.1)*(1-io(t,r0+.42,r0+.62)); x=lerp(3.4,.98,b); wk=None if b>.95 else t*13; yaw=-PI/2+.75 if t<r0+.4 else PI/2-.2; ey='bored' if t<r0+.3 else 'wide'; hd=(.55,-.05,.12)
        p=s.act('raj',(x,-3.55),yaw,walk=wk,eyes=ey,mouth='wavy' if t<w+.6 else 'flat',look=(-.2,-.5) if t<w+.6 else (.1,.5),head=hd,lean=(.10 if wk else -.0,0),R=((-.28,-.17,.25),(-.04,-.29,.36)) if t<w+.6 else None,hands=('fist','open')); s.sign.location=(sx-.2,-2.55,0); s.sign.rotation_euler=(0,.05*spring(t,w+.1,14,3),.9*spring(t,w+.12,9,2.4)*.6); s.use(s.sign); s.keyl((-1.8,-8.0,3.2),(0,-3,1.5),70,1.6)
    def m6_2(s,t,u,D,q):
        s.light('day'); s.use(s.plat); f=wat('m6_2','fines'); pd=wat('m6_2','paid'); lt=wat('m6_2','later'); s.view((.05,-7.3+.3*q,1.55),(.02,-3.0,1.50),33,f=4,focus=4.3); g=back(t,f-.1,f+.25); py=io(t,pd-.25,pd+.05); run=t>lt-.12
        a=s.act('sharma',(-.80,-3.0),.55,eyes='angry' if t<pd else 'proud',mouth='flat' if t<pd else 'smile',L=((.25,-.22,.28),(.30,-.30-.16*g,.42)),R=HIP(-1),hands=('fist','fist'),look=(.4,0),head=(.12,0,0)); x=.80 if not run else .80+(t-lt+.12)*6.5
        b=s.act('raj',(x,-3.05),-.55 if not run else PI/2-.1,walk=t*14 if run else None,eyes='sad' if t<pd else 'normal' if t<pd+.35 else 'wide',mouth='flat' if t<pd+.3 else 'o' if not run else 'teeth',look=(-.4,-.25) if t<pd+.3 else (-.1,-.6),head=(-.1,.05 if t<pd+.3 else .18,0),R=mix2(CHEST(-1),((-.24,-.26,.30),(-.26,-.50,.42)),py*(1-io(t,pd+.15,pd+.35))) if t<pd+.35 else ((-.28,-.17,.25),(-.04,-.29,.38)),hands=('fist','open'))
        s.hold(a,1,s.fine,(.02,-.05,.22),(0,.05*sin(t*5),.0)); 
        if t<pd+.12: s.hold(b,0,s.note,(0,-.03,.07),(0,.15,0))
        s.keyl((-1.8,-7.4,3.0),(0,-3,1.5),60,1.5)
    def m7_1(s,t,u,D,q):
        s.light('day'); j=wat('m7_1','joke'); s.use(s.plat); s.view((.0,-.35-.12*q,.55),(.0,-3.0,1.30),42,f=6,focus=2.8); L=[('meera',-.60,.0),('worker',.02,.30),('sharma',.64,.0)]
        for i,(n,x,dy) in enumerate(L):
            k=out(t,s.a-.1+i*.14,s.a+.35+i*.14); g=t>j-.1; s.act(n,(x*(2.2-1.2*k),-3.05-dy-.6*(1-k),-.0),PI+x*.35,eyes='normal' if not g else ('happy','wide','worry')[i],mouth='flat' if not g else ('grin','o','wavy')[i],look=(-x*.8,-.55) if not g else ((-.8,.1),(0,0),(.8,.1))[i],lean=(.34*k,0),head=(x*.12 if not g else (-.35,0,.35)[i],.20,.06*sin(t*3+i)),R=CHIN(-1) if i!=1 else None,L=HIP(1) if i==2 else None,hands=('fist','fist'))
        s.keyl((0,.6,2.0),(0,-3,1.6),55,1.6)
    def m7_2(s,t,u,D,q):
        w=wat('m7_2','yellow'); ld=w+.02; s.use(s.plat); k=prog(t,ld-.22,ld); z=lerp(3.4,.46,k*k); b=spring(t,ld,20,7); s.view((1.55-.35*q,-3.0+.25*q,1.72),(-.02,-.02,.70),31,f=2.6,focus=3.2,shake=.03*math.exp(-max(0,t-ld)*7)*(t>ld)); s.bk.location=(0,-.1,z); s.bk.scale=(1.25*(1+.10*b),1.25*(1+.10*b),1.25*(1-.16*b)); s.bk.rotation_euler=(0,0,.42); s.use(s.bk)
        s.groups([0.0],k=lambda i,j:0 if t<ld else .0); 
        for i,o in enumerate(s.drop):
            r=random.Random(i+40); d=t-ld; o.data.materials.clear() if False else None
        s.keyl((2.6,-3.4,2.4),(0,0,.7),40,.8)
        s.splash(t,ld,(0,-.1,1.05),1.25)
    def splash(s,t,t0,c,k=1):
        if not hasattr(s,'yd'): s.yd=[ball(random.Random(i).uniform(.02,.055),M('#ffc400',.12,0,1,.18),None,(0,0,0),u=14,v=10) for i in range(26)]; s.dyn+=s.yd
        for i,o in enumerate(s.yd):
            r=random.Random(i+9); d=t-t0; a=r.uniform(0,2*PI); v=r.uniform(.3,1.1)*k; z=c[2]+r.uniform(1.6,3.2)*d-5.5*d*d
            if d>0 and z>.42: o.location=(c[0]+cos(a)*v*d,c[1]+sin(a)*v*d,z); o.scale=(1,1,1.25); s.use(o)
    def m8_1(s,t,u,D,q): s.view((9,-6,2),(0,0,2),38); s.tr.set(0,0)
    m8_2=m8_1
    def m9_1(s,t,u,D,q):
        T=[wat('m9_1',w)+.10 for w in('one','two','three')]; s.use(s.plat); v=9.0; X=lambda tt:-3.0+v*(tt-T[0]); x=X(t); G=[X(a)+1.0 for a in T]+[X(T[2])+1+v*.62*(i+1) for i in range(3)]; op=0
        for a in T: op=max(op,smooth(prog(t,a-.30,a-.05))*(1-prog(t,a+.03,a+.13)))
        nb=sum(t>a+.08 for a in T); sq=sum(.9*spring(t,a+.08,22,9) for a in T); s.view((x+7.9,-3.3,1.28),(x-.4,-.15,2.05),39,f=7,focus=7.6,shake=.012+.03*max(0,abs(sq)*.8)); s.tr.set(x,0,1,mood='chomp' if t<T[2]+.35 else 'happy',mouth='smile',open_=op,look=(-.1,-.55),t=t,v=12,board='FAST',squash=sq,blink=False); s.mb(s.tr.root,(v,0,0)); s.mb(s.sc.camera,(v,0,0))
        s.groups(G)
        for i,a in enumerate(T):
            R,L=s.yel[i]
            for j,e in enumerate(L):
                k=prog(t,a-.24+j*.028,a+.02+j*.028)
                if k<=0: continue
                if k>=1: show(e,False); continue
                x0=G[i]+(j-1.5)*SP; tx=x+.05; e.location=(lerp(x0,tx,k*k)-G[i],-1.32*(1-k*.0),lerp(.36,2.0,sin(k*PI/2))); e.rotation_euler=(0,-1.2*k,0); sc=1-.62*k; e.scale=(1,sc,1); e.location.y=-1.32*sc
    def m9_2(s,t,u,D,q):
        o1=wat('m9_2','oh',0); o2=wat('m9_2','oh',1); no=wat('m9_2','no'); s.use(s.plat); k=io(t,o1-.2,o2+.2); s.view((-2.75-.35*k,-4.72,1.60),(.05,-2.95,lerp(1.60,1.66,k)),lerp(31,24,k),f=2.6,focus=3.3); j=t>no-.02; jj=prog(t,no-.02,no+.35)
        ey='sleepy' if t<wat('m9_2','brain') else 'normal' if t<o1-.05 else 'worry' if t<o2-.05 else 'wide'; mo='flat' if t<o1-.05 else 'o' if t<o2+.1 else 'wavy' if not j else 'teeth'; p=s.act('raj',(-.30*jj,-3.0-.55*jj,.32*sin(jj*PI)),-PI/2+.52,eyes=ey,mouth=mo,look=(-.05,lerp(-.1,.15,k)),head=(0,-.05*k,.03*sin(t*40)*(t>o2)),R=CHEST(-1,.05) if not j else UP(-1,t),L=None if not j else UP(1,t),hands=('fist','open'),brow=(.045*k,-.2*k)); 
        if not j: s.hold(p,0,s.chai,(0,-.085,-.02),(0,.10*sin(t*38)*(t>o2),0))
        else: d=t-no; s.chai.location=(.1-.5*d,-3.3-.9*d,1.5+2.6*d-4.5*d*d); s.chai.rotation_euler=(d*9,d*5,0); s.use(s.chai)
        if t>no-.5: s.tr.set(27*(t-no-.10)-2.6,0,1,mood='fast',open_=.3,t=t,v=27,board='FAST'); s.mb(s.tr.root,(27,0,0))
        s.keyl((-3.6,-2.6,1.9),(0,-3,1.6),20+230*k,.9,(1,.86,.6))
    def m10_1(s,t,u,D,q):
        b=wat('m10_1','long'); h1=wat('m10_1','short'); h2=h1+.34; s.use(s.plat); h=max(math.exp(-max(0,t-a)*9)*(t>a) for a in(h1,h2)); lg=io(t,b-.1,b+.1)*(1-io(t,h1-.75,h1-.5)); s.view((6.3,-4.4,1.75),(.1,-1.25,2.05),37,f=6,focus=6.4,shake=.05*h)
        s.tr.set(-1.7+.12*h,0,1,mood='bored' if t<h1-.12 else 'chomp',mouth='flat',open_=.26*lg+.95*max(prog(t,h1-.05,h1+.02)*(1-prog(t,h1+.14,h1+.24)),prog(t,h2-.05,h2+.02)*(1-prog(t,h2+.18,h2+.32))),look=(-.35,-.1),t=t,board='SLOW' if t<h1-.12 else 'FAST',squash=-.9*h+.3*lg,blink=t<h1-.2)
        jp=max(sin(prog(t,a+.02,a+.30)*PI) for a in(h1,h2)); p=s.act('raj',(1.95,-3.05,.34*jp),PI/2-.55 if t>h1 else PI/2-.75,eyes='bored' if t<h1 else 'wide',mouth='flat' if t<h1 else 'teeth',L=None if t<h1 else UP(1,t),R=CHEST(-1) if t<h1 else UP(-1,t),hands=('fist','open') if t<h1 else ('open','open'),head=(0,0,0),look=(0,0)); s.keyl((4.8,-7,3),(1,-2.4,1.8),80,1.6)
        if t<h1: s.hold(p,0,s.chai,(0,-.085,-.02))
    def m10_2(s,t,u,D,q):
        f=wat('m10_2','exact'); s.light('day'); s.use(s.plat); s.view((.20+.1*q,-8.9+.6*q,1.60),(.16,-3,1.62),34,f=6,focus=5.0); s.post.location=(-.45,-3.0,0); s.post.scale=(.92,)*3; s.use(s.post); s.act('raj2',(-.45,-2.93,.38),0,eyes='wide',mouth='teeth',L=((.27,-.12,.42),(.19,-.17,.80)),R=((-.27,-.12,.42),(-.19,-.17,.80)),look=(0,0),brow=(.045,-.34),sc=.93,head=(0,0,.05*sin(t*22)),blink=False)
        g=t>f; s.act('raj',(1.10,-3.45),-.62 if t<f-.35 else lerp(-.62,-.05,io(t,f-.35,f)),eyes='normal' if not g else 'wide',mouth='flat' if not g else 'teeth',look=(-.6,.1) if not g else (0,0),head=(-.22 if not g else 0,-.05,0 if not g else .05*sin(t*22)),L=HIP(1) if not g else ((.27,-.12,.42),(.19,-.17,.80)),R=CHIN(-1) if not g else ((-.27,-.12,.42),(-.19,-.17,.80)),hands=('fist','fist') if not g else ('open','open'),brow=None if not g else (.045,-.34),blink=False); s.keyl((-1.8,-8,3),(0,-3,1.5),70,1.5)
    def m11(s,t,u,D,q):
        s.use(s.plat); f=wat('m11','fell'); g=wat('m11','forty'); w=wat('m11','ten'); k=io(t,w-.75,w+.12); v=int(round(lerp(40,10,k))); s.view((.35-.35*q,-.4+.5*q,3.25),(.0,8,3.08),33,None); s.bd.location=(0,8.55,1.24); s.use(s.bd); c='r' if v>28 else 'a' if v>12 else 'g'
        for n,o in s.num.items():
            show(o,n==c)
            if n==c and o.data.body!=str(v): o.data.body=str(v)
        y='2009' if t<w-.55 else '2010'
        if s.yr.data.body!=y: s.yr.data.body=y
        hp=t>w+.05; s.act('meera',(-1.75,7.95,1.24),.35 if hp else 2.4,eyes='happy' if hp else 'normal',mouth='smile',head=(0,-.1 if not hp else 0,0),R=CHIN(-1) if not hp else None,hands=('fist','open')); s.act('raj',(1.78,7.95,1.24),-.35 if hp else -2.4,eyes='happy' if hp else 'normal',mouth='smile',L=HIP(1),head=(0,-.1 if not hp else 0,0),hands=('open','fist')); s.keyl((-1,2.5,5.2),(0,8,2.8),170,2.5)
    def m12_1(s,t,u,D,q):
        s.light('day'); s.use(s.plat); w1=wat('m12_1','wall'); r1=wat('m12_1','robots'); s.view((.0,-8.7,1.60),(.0,-2.8,1.86),34,f=6,focus=5.4,shake=.05*math.exp(-abs(t-s.a-.32)*8)); dn=1-prog(t,s.a+.08,s.a+.32)**2; up=io(t,w1+.18,w1+.62); s.wall.location=(0,-1.2,7.5*max(dn,up)); s.use(s.wall); a=t>w1+.05
        s.act('raj',(-.75,-3.3),.18,eyes='worry' if not a else 'smug',mouth='o' if not a else 'flat',look=(0,.8) if not a else (.3,.1),R=((-.30,-.18,.30),(-.42,-.36,.52+.07*sin(t*16))) if a else UP(-1,t),L=HIP(1),hands=('open','fist'),head=(.16*sin(t*13)*a,0 if a else -.2,0))
        k=back(t,w1+.45,w1+.85)*(1-io(t,r1+.25,r1+.6)); 
        if k>.02: s.rob.set((.95,-2.7,-2.6*(1-k)),(.95+.05*sin(t*6),-3.2,2.35-2.6*(1-k)),(0,-9,1.6),'happy' if t<r1+.05 else 'sleepy',(0,0) if t<r1 else (0,-.6),t=t,sz=.95); s.on.add(s.rob.root)
        s.keyl((-1.8,-9,3.2),(0,-3,1.6),90,1.6)
    def m12_2(s,t,u,D,q):
        s.light('day'); s.use(s.plat); b=wat('m12_2','better'); r=wat('m12_2','raj'); s.view((.06,-7.9+.45*q,1.62),(.06,-3,1.56),33,f=5,focus=4.6); s.bb.location=(.0,-2.35,.05); s.bb.scale=(1.12,)*3; s.use(s.bb); show(s.X,t>b-.05); kx=back(t,b-.05,b+.22); s.X.scale=(max(.01,kx),)*3; s.bk.location=(.82,-3.35,.92); s.bk.scale=(1.55*(1+.05*spring(t,b,14,4)),1.55*(1+.05*spring(t,b,14,4)),1.55); s.bk.rotation_euler=(0,.10*sin(t*5)*(t>b),-.12); s.use(s.bk,s.bkg)
        if not hasattr(s,'stool'): e=s.stool=empty(); cyl(.42,.08,M('#a8683a',.6),e,(0,0,.84),bev=.03); [cyl(.035,.86,M('#8a5230',.6),e,(.3*cos(a),.3*sin(a),0),bev=.01,seg=12) for a in(.8,2.4,4,5.5)]; flat(e); s.dyn.append(e)
        s.stool.location=(.82,-3.35,0); s.use(s.stool); g=t>b+.1; s.act('raj',(-.72,-3.4),.25,eyes='worry' if not g else 'bored',mouth='wavy' if not g else 'flat',look=(-.2,-.4) if not g else (.85,-.1),head=(.0 if not g else .5,.1 if not g else 0,.08*sin(t*3)),R=((-.27,-.18,.28),(-.13,-.34,.44+.02*sin(t*14))),L=((.27,-.18,.28),(.10,-.34,.42)) if not g else HIP(1),hands=('open','point') if not g else ('fist','fist')); s.keyl((-1.8,-7.8,3),(0,-3,1.5),60,1.5)
    def m13_1(s,t,u,D,q):
        s.br.location=(0,0,0); s.use(s.br); s.light('gold'); y=-3.3+1.05*u; s.view((6.3-.5*q,-8.2+.3*q,7.7),(-.35,-1.3,6.35),37,f=8,focus=8.6); p=s.act('raj',(.55,y,7.03),PI*.82,walk=s.RW(t),eyes='proud',mouth='smile',R=CHEST(-1),hands=('fist','open'),head=(-.95,.05,0),look=(-.3,-.1),bob=.012*abs(sin(t*7.6))); s.hold(p,0,s.chai,(0,-.075,-.02)); X=-9.0+6.0*u; s.tr.set(X,0,1,mood='wow' if u<1.1 else 'happy',mouth='smile',look=(-.3,.75),t=t,v=12,board='FAST',blink=False); s.mb(s.tr.root,(3,0,0)); s.groups([4+8.64*k for k in range(-1,3)]); s.keyl((4.5,-9,10),(.4,-2,7.8),120,2)
    def m13_2(s,t,u,D,q):
        l=wat('m13_2','late',0); al=wat('m13_2','alive'); e2=wat('m13_2','late',1); s.light('gold'); s.use(s.plat); k=io(t,l-.05,al+.15); s.view(mix((4.0,7.72,2.75),(2.75,7.86,2.86),k),mix((-1.6,7.0,2.62),(-.2,7.92,2.80),k),lerp(44,33,k),f=4,focus=lerp(4.2,2.75,k)); r=t<l-.12; x=lerp(-2.6,0,out(t,s.a-.2,l-.2))
        X=-4.6+2.6*u+1.5*u*u; s.tr.set(X,YB,1,mood='wink' if t<al else 'happy',mouth='smile',look=(.35,-.05),t=t,v=6,board='FAST',blink=False); s.mb(s.tr.root,(2.6+3.0*u,0,0)); s.keyl((3.0,6.4,3.9),(x,8.0,2.7),70,1.4)
        sp=io(t,al-.2,al+.05)*(1-io(t,al+.65,al+.85)); ch=io(t,e2-.45,e2-.1); R=tuple(mix(a,b,sp) for a,b in zip(CHEST(-1,.05),SIP(-1))); R=tuple(mix(a,b,ch) for a,b in zip(R,((-.26,-.22,.34),(-.17,-.42,.58)))); p=s.act('raj',(x,8.02,1.24),PI/2,walk=t*13 if r else None,eyes='worry' if r else 'bored' if t<al-.25 else 'happy',mouth='o' if r else 'flat' if t<al-.25 else 'smile' if ch<.3 else 'grin',R=R if not r else CHEST(-1),L=None if r else HIP(1),hands=('fist','fist' if not r else 'open'),head=(-.25 if r else 0,.02,.05*sin(t*2)*(not r)),look=(-.3 if r else 0,0)); s.hold(p,0,s.chai,(0,-.085,-.02),(.45*sp,0,0)); s.keyl((3.4,9.0,4.0),(0,8,2.7),70,1.2)
def mix2(A,B,k): return tuple(mix(a,b,k) for a,b in zip(A,B))
