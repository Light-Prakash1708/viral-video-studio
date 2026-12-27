# Mumbai world: railway, stylised local train with a face, chawls, station, props
from town import *
SP=.72; P=SP*48; ZR=.55; YB=4.6   # sleeper pitch, scenery period, rail top, far-track centre
YEL=[k for k in range(48) if k%12<4]
def gravel(name,n,x0,x1,y0,y1,z,seed,s=(.035,.075)):
    r=random.Random(seed); cols=('#8d8478','#a59a8b','#6f675e'); bms=[bmesh.new() for _ in cols]
    for k in range(n):
        b=bms[k%3]; a=r.uniform(*s); q=bmesh.ops.create_icosphere(b,subdivisions=1,radius=a)['verts']; m=Matrix.Translation((r.uniform(x0,x1),r.uniform(y0,y1),z+r.uniform(-.02,.03)))@Euler((r.random()*6,r.random()*6,r.random()*6)).to_matrix().to_4x4()@Matrix.Diagonal((1,r.uniform(.6,1),r.uniform(.5,.8),1)); bmesh.ops.transform(b,matrix=m,verts=q)
    e=empty(); [obj(bm2(b,20),M(c,.95),e) for b,c in zip(bms,cols)]; return e
def track(seed=1):   # one period of track centred on x=0
    e=empty(); bal=M('#7d7468',.98,bump=(26,1.0,.3)); cs=M('#b9b1a4',.85,bump=(22,.35,.1)); st=M('#7a4a34',.55,.6); top=M('#dfe3e6',.16,1)
    extr([[(-2.15,0),(2.15,0),(1.55,.33),(-1.55,.33)]],P+.01,bal,e,(0,0,0),(PI/2,0,PI/2))
    g=gravel('g',2600,-P/2,P/2,-1.75,1.75,.31,seed); g.parent=e; g2=gravel('g',900,-P/2,P/2,-2.3,2.3,.12,seed+7); g2.parent=e
    b=rbox((.25,2.6,.2),.03,cs,e,(-P/2+SP/2,0,.36),seg=2)
    for k in range(1,48): link(bpy.data.objects.new('s',b.data),e,(-P/2+SP*(k+.5),0,.36))
    for y in(-.84,.84): rbox((P,.14,.03),0,st,e,(0,y,.475)); rbox((P,.03,.08),0,st,e,(0,y,.5)); rbox((P,.075,.04),.0,top,e,(0,y,.53))
    return flat(e)
def yelgroup(parent=None,x=0,y=0):   # four painted sleepers, each its own object so they can wipe on or be eaten
    m=M('#ffc400',.42,0,.35,.12); L=[]; R=empty(parent,(x,y,0))
    for k in range(4): e=empty(R,((k-1.5)*SP,-1.32,.36)); o=rbox((.27,2.64,.215),.03,m,e,(0,1.32,0),seg=2); L.append(e)
    return R,L
def livery():
    k='livery'
    if k in bpy.data.materials: return bpy.data.materials[k]
    m=bpy.data.materials.new(k); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.3; b.inputs['Coat Weight'].default_value=.8; b.inputs['Coat Roughness'].default_value=.05
    tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sp.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.6; mr.inputs[2].default_value=4.1; nt.links.new(sp.outputs[2],mr.inputs[0]); cr=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(mr.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs['Base Color']); cr.color_ramp.interpolation='CONSTANT'
    S=[(.6,'#5b2a86'),(1.22,'#ffc21a'),(1.34,'#fff3dc'),(2.02,'#5b2a86'),(3.12,'#fff3dc'),(3.44,'#d9d5cc')]; E=cr.color_ramp.elements
    while len(E)<len(S): E.new(.5)
    for e,(z,c) in zip(E,S): e.position=(z-.6)/3.5; e.color=(*lin(c),1)
    return m
def section(hw=1.6,z0=.72,zt=3.9,rr=.62):   # half outline -> closed (y,z)
    q=[(-hw+.06,z0),(hw-.06,z0),(hw,z0+.08)]+[(hw-rr+rr*cos(a),zt-.30-rr*.55+rr*.55*sin(a)) for a in[k*PI/2/8 for k in range(9)]]
    top=[(lerp(hw-rr,-(hw-rr),k/10),zt-.30+.30*sin(PI*k/10)) for k in range(1,10)]
    return q+top+[(-y,z) for y,z in reversed(q[2:])]
def loft(rings,mat,parent,cap=True,ang=35):   # rings: (x, scale, z-centre) of the section
    S=section(); bm=bmesh.new(); R=[]
    for x,sy,sz,dz in rings: R.append([bm.verts.new((x,y*sy,(z-2.2)*sz+2.2+dz)) for y,z in S])
    for a,b in zip(R,R[1:]):
        for i in range(len(S)): j=(i+1)%len(S); bm.faces.new((a[i],a[j],b[j],b[i]))
    if cap: bm.faces.new(R[0]); bm.faces.new(R[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return obj(bm2(bm,ang),mat,parent)
class Eye:
    def __init__(s,parent,loc,r=.5,lid='#4a2070'):   # faces +X
        s.r=r; s.e=e=empty(parent,loc,(0,0,PI/2)); ball(r,M('#ffffff',.1,0,1,.25),e,u=48,v=32); s.g=g=empty(e); cap=lambda rr,a1,m:lathe([(rr*sin(a),rr*cos(a)) for a in[lerp(0,a1,k/9) for k in range(10)]],m,g,(0,0,0),(PI/2,0,0),48,180)
        cap(r*1.008,.62,M('#5a2a08',.3,0,.6)); cap(r*1.014,.56,M('#e8892a',.25,0,.8,.35)); cap(r*1.022,.33,M('#08060a',.08,0,1)); hl=M('#ffffff',.2,0,0,1.6); ball(r*.15,hl,g,(-r*.26,-r*.95,r*.32),(1,.5,1)); ball(r*.07,hl,g,(r*.24,-r*.99,-r*.16),(1,.5,1)); s.L=[]
        for up in(1,-1):
            bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=32,radius=r*1.07); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z*up<-1e-4],context='VERTS'); t=empty(e); l=obj(bm2(bm,180),M(lid,.35,0,.7),t)
            tube([(r*1.085*sin(a),-r*1.085*cos(a),0) for a in[lerp(-1.4,1.4,k/8) for k in range(9)]],r*.022,M('#1c0f2a',.4),l,res=5,br=4); s.L.append((t,l))
    def set(s,up=60,lo=-60,look=(0,0),tilt=0,iris=1):
        s.g.rotation_euler=(look[1]*.4,0,look[0]*.55); s.g.scale=(iris,1,iris)
        for (t,l),a in zip(s.L,(up,lo)): t.rotation_euler=(0,math.radians(tilt),0); l.rotation_euler=(-math.radians(a),0,0)
TM=dict(innocent=(30,-34,0),sleepy=(12,-50,0),smug=(16,-30,8),fast=(34,-44,22),wow=(82,-82,0),happy=(48,-8,0),chomp=(26,-30,14),bored=(8,-56,0),blink=(-6,-10,0),wink=(48,-8,0))
class Train:
    """Cartoon Mumbai local. Nose at local x=0, faces +X, wheels rest at z=0."""
    def __init__(s,coaches=3,parent=None):
        s.root=R=empty(parent); s.B=B=empty(R); lv=livery(); dk=M('#1a1722',.4,.2,.4); gm=M('#20222b',.5,.5); L=11.2; s.L=L; s.legs=[]; s.co=[]; lit=s.lit=M('#ffd58a',.4,0,0,.0).copy(); bk=M('#0b0c12',.06,0,1)
        loft([(-L+.05,1,1,0),(-.95,1,1,0),(-.45,.985,.985,0),(-.16,.93,.955,0),(-.03,.85,.90,-.02)],lv,B); bod=B
        for c in range(coaches):
            x0=-c*(L+.35); g=empty(B,(x0,0,0)); s.co.append(g); q=empty(g)
            if c: loft([(-L+.05,1,1,0),(-L+.12,1,1,0),(-.12,1,1,0),(-.05,1,1,0)],lv,q)
            for sd in(-1,1):
                f=empty(q,(0,sd*1.605,0))
                for d in(-2.9,-8.2):   # sliding doorways
                    rbox((1.35,.05,2.25),.05,bk,f,(d,0,2.02),seg=2); rbox((.07,.09,2.3),.02,M('#ffc21a',.35,0,.5),f,(d-.71,sd*.02,2.02),seg=2); rbox((.07,.09,2.3),.02,M('#ffc21a',.35,0,.5),f,(d+.71,sd*.02,2.02),seg=2); rbox((1.0,.02,1.5),.03,lit,f,(d,sd*.03,2.2),seg=2); cyl(.022,1.8,chrome(),f,(d,sd*.07,1.05),bev=0,seg=12)
                for d in(-1.35,-4.55,-5.55,-6.55,-9.85):
                    rbox((.86,.05,.78),.07,bk,f,(d,.0,2.55),seg=3); rbox((.74,.02,.66),.05,lit,f,(d,sd*.028,2.55),seg=2); [rbox((.8,.02,.022),0,M('#c9c4d6',.3,.6),f,(d,sd*.05,2.55+z),seg=1) for z in(-.2,0,.2)]
            rbox((L-.8,2.5,.5),.06,dk,q,(-L/2,0,.62),seg=2); [rbox((1.5,2.0,.24),.06,M('#8b8a94',.6),q,(x,0,3.98),seg=2) for x in(-3,-8.4)]
            if c==1: [tube([(-5.6+a*.9,y,4.0),(-5.6-a*.7,y,4.5),(-5.6+a*.5,y,5.05)],.035,dk,q,kind='POLY') for y in(-.5,.5) for a in(-1,1)]; rbox((.5,1.7,.07),.03,gm,q,(-5.6,0,5.08))
            flat(q); w=empty(g)
            for bx in(-2.0,-8.9):
                rbox((2.7,2.1,.34),.08,dk,w,(bx,0,.52),seg=2)
                for x in(-.85,.85): [cyl(.42,.14,gm,w,(bx+x,y+.07,.42),(PI/2,0,0),.03,28) for y in(-.84,.84)]; [cyl(.12,.03,chrome(),w,(bx+x,y,.42),(PI/2,0,0),.01,16) for y in(-.92,.95)]
            g['w']=1; flat(w); s.co[-1]['i']=c; w['wheel']=1; s.legs.append(w)
        # face
        F=s.F=empty(B,(0,0,0)); fx=.02
        me=extr_me([smoothpoly([(-1.18,2.42),(1.18,2.42),(1.24,3.05),(1.08,3.42),(-1.08,3.42),(-1.24,3.05)],5)],.10,.035,3); me.transform(Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))); obj(me,M('#120d20',.05,0,1),F,(-.02,0,0))
        s.eyes=[Eye(F,(-.16,y,2.88),.53) for y in(-.60,.60)]
        s.brow=[empty(F,(.30,y,3.45)) for y in(-.60,.60)]; [rbox((.09,.86,.10),.045,M('#1a1026',.5),b,seg=3) for b in s.brow]
        for y in(-1.12,1.12): g=empty(F,(-.03,y,1.86),(0,PI/2,0)); lathe([(.21,0),(.27,0),(.27,.07),(.21,.09)],chrome(),g); 
        s.hl=M('#fff2c8',.1,0,1,3.5).copy(); s.hl.name='hl'; [ball(.215,s.hl,F,(.0,y,1.86),(.45,1,1)) for y in(-1.12,1.12)]
        rbox((.14,1.7,.34),.06,M('#0c0b10',.3,0,.6),F,(-.10,0,3.90),seg=3); s.board={}
        for n,c in(('SLOW','#ffb02e'),('FAST','#ff4a2e'),('LIAR','#ff4a2e')): s.board[n]=text(n,.27,.01,M(c,.4,0,0,3.2),F,(-.018,0,3.895),(PI/2,0,PI/2),bev=0)
        jw=s.jaw=empty(F,(0,0,0)); rbox((.42,2.5,.34),.1,M('#2a2436',.45,.2,.4),jw,(-.06,0,.86),seg=4); [rbox((.10,.12,.36),.03,M('#ffc21a',.4,0,.5),jw,(.15,-1.0+k*.4,.84),(0,0,0),seg=2) for k in range(6)]; cyl(.1,.3,gm,jw,(.12,0,.86),(0,PI/2,0),.03,20)
        # mouth: closed smiles + an opening cavity with teeth
        ink=M('#24103a',.45); s.sm={}; mz=1.70
        def ln(n,pts,r=.036): g=empty(F); tube([(.03-.05*abs(y)**2*.5,y,mz+z) for y,z in pts],r,ink,g,res=8); s.sm[n]=g
        ln('smile',[(-.62,.13),(-.34,-.02),(0,-.07),(.34,-.02),(.62,.13)]); ln('smug',[(-.42,-.05),(0,-.06),(.4,.03),(.66,.19)]); ln('flat',[(-.42,0),(0,.01),(.42,0)]); ln('whistle',[(.09*cos(a),.1*sin(a)) for a in[k*2*PI/9 for k in range(10)]],.034); ln('wavy',[(-.5,0),(-.25,.07),(0,-.05),(.25,.07),(.5,-.02)])
        s.cav=empty(F,(0,0,mz+.20)); me=extr_me([smoothpoly([(-.80,-.02),(.80,-.02),(.84,-.5),(.56,-.98),(-.56,-.98),(-.84,-.5)],5)],.10,.03,3); me.transform(Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))); obj(me,M('#3a0a18',.6),s.cav,(.0,0,0)); s.tg=ball(.36,M('#e2505e',.35,0,.5),s.cav,(.03,0,-.78),(.25,1.25,.5)); th=M('#fffaf0',.2,0,.8); s.tu=empty(F,(.045,0,mz+.13)); [rbox((.10,.235,.21),.045,th,s.tu,(0,-.62+k*.248,0),seg=3) for k in range(6)]; s.tl=empty(F,(.075,0,mz)); [rbox((.10,.235,.17),.045,th,s.tl,(0,-.496+k*.248,0),seg=3) for k in range(5)]
        s.feet=empty(B); s.shoes=[]   # sneakers for the "out for a walk" gag
        for x,y in((-1.6,-.8),(-1.6,.8),(-8.6,-.8),(-8.6,.8)):
            t=tube([(x,y,.8),(x,y,.4),(x,y,0)],.17,M('#5b2a86',.6),s.feet,br=8); q=empty(s.feet); ball(.34,M('#ff4b3e',.4,0,.6),q,(.13,0,.24),(1.45,.85,.72)); rbox((1.05,.55,.14),.06,M('#ffffff',.5),q,(.1,0,.07),seg=3); ball(.2,M('#ffffff',.5),q,(.52,0,.2),(.8,1.1,.7)); [rbox((.05,.3,.05),.02,M('#ffffff',.5),q,(.18+k*.12,0,.46-k*.045),(0,.3,0),seg=2) for k in range(3)]; s.shoes.append((t,q,x,y))
        s.spk=bpy.data.lights.new('hl','SPOT'); s.spk.energy=0; s.spk.spot_size=1.0; s.spk.spot_blend=.6; s.spk.shadow_soft_size=.2; s.spk.color=(1,.88,.62); s.sp=link(bpy.data.objects.new('hl',s.spk),B,(.4,0,2.0),(PI/2-.12,0,-PI/2)); s.set()
    def set(s,x=0,y=0,d=1,mood='innocent',mouth='smile',open_=0,look=(0,0),t=0,v=0,board='SLOW',walk=None,n=None,beam=0,lit=0,brow=(0,0),squash=0,tiltv=0,yaw=0,blink=True):
        R=s.root; R.location=(x,y,ZR if walk is None else ZR+.62+.10*abs(sin(walk))); R.rotation_euler=(0,0,(0 if d>0 else PI)+yaw); j=min(1,v/14)
        s.B.location=(0,.014*sin(t*23)*j,.016*sin(t*31)*j); s.B.rotation_euler=((.004*sin(t*17)*j) if walk is None else .045*sin(walk),tiltv,0); s.B.scale=(1-squash*.10,1+squash*.03,1+squash*.05)
        up,lo,tl=TM[mood]; bl=blink and mood not in('wow','fast','chomp') and (t+.7)%2.9<.12
        for i,(e,b) in enumerate(zip(s.eyes,s.brow)):
            sg=-1 if i==0 else 1; u,l=(TM['blink'][:2] if bl or (mood=='wink' and i==1) else (up,lo)); e.set(u,l,look,tl*-sg,.8 if mood=='wow' else 1)
            b.location.z=3.45+dict(wow=.10,innocent=.05,happy=.06).get(mood,0)+brow[0]; b.rotation_euler=(dict(fast=.34,chomp=.26,smug=-.1,innocent=-.16,sleepy=-.12,bored=-.05).get(mood,0)*sg*-1+brow[1]*sg,0,0)
        o=clamp(open_)
        for k,g in s.sm.items(): show(g,o<.04 and k==mouth)
        for g in(s.cav,s.tu,s.tl): show(g,o>=.04)
        s.cav.scale=(1,1,max(.05,o)); s.tl.location.z=1.70+.24-o*.86; s.tu.location.z=1.70+.10; s.jaw.location.z=-.62*max(0,o-.35)
        for k,g in s.board.items(): show(g,k==board)
        for i,g in enumerate(s.co): show(g,n is None or i<n)
        for w in s.legs: show(w,walk is None)
        show(s.feet,walk is not None)
        if walk is not None:
            for i,(tb,q,xx,yy) in enumerate(s.shoes):
                p=walk+(PI if (i%2)^(i//2) else 0); f=(xx+.55*sin(p),yy,-.62-.10*abs(sin(walk))+.34*max(0,cos(p))); tube_set(tb,[(xx,yy,.85),(xx+.30*sin(p)+.12,yy,.2),(f[0],yy,f[2]+.38)]); q.location=f; q.rotation_euler=(0,-.35*max(0,cos(p)),0)
        s.spk.energy=beam; b=s.lit.node_tree.nodes['Principled BSDF'].inputs; b['Emission Strength'].default_value=lit; b['Emission Color'].default_value=(*lin('#ffb24a'),1); b['Base Color'].default_value=(*lin('#ffd58a' if lit else '#2a3350'),1); s.hl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=3.5 if not beam else 9
        show(R,True); s.sp.hide_render=beam<=0; return s
# ------------------------------------------------------------------ city
def sintex(e,x,y,z): m=M('#15161a',.55); cyl(.75,1.15,m,e,(x,y,z),bev=.12,seg=28); cyl(.28,.12,m,e,(x,y,z+1.15),bev=.03,seg=20); [rbox((.12,.12,.4),.01,M('#8b8a90',.8),e,(x+a,y+b,z-.2),seg=1) for a in(-.5,.5) for b in(-.5,.5)]
def chawl(x,y,w,h,col,trim='#fff3dc',fl=4,cols=4,shop=None,seed=1,parent=None,d=7,bal=True):
    r=random.Random(seed); R=empty(parent,(x,y,0)); wl=M(col,.9,bump=(5,.35,.13)); wh=M(trim,.75); sh=M('#2c6e7a' if seed%2 else '#7a3b2a',.6); rbox((w,d,h),.04,wl,R,(0,d/2,h/2)); rbox((w+.3,d+.2,.32),.04,wh,R,(0,d/2,h+.1),seg=2); z0=3.2; fh=(h-z0)/(fl-1); W=w/cols
    for k in range(cols+1): rbox((.16,.12,h-z0),.02,wh,R,(-w/2+k*W,-.03,z0+(h-z0)/2),seg=2)
    for f in range(fl-1):
        z=z0+f*fh; rbox((w+.12,.2,.14),.02,wh,R,(0,-.05,z),seg=2)
        for c in range(cols):
            xx=-w/2+(c+.5)*W; q=empty(R,(xx,0,z)); on=r.random(); rbox((W*.5,.06,fh*.62),.02,M('#33475c',.15,0,.8) if on>.3 else M('#ffcf7a',.4,0,0,.55),q,(0,-.02,fh*.45),seg=1)
            for s in(-1,1): rbox((W*.17,.05,fh*.62),.012,sh,q,(s*(W*.33),-.07,fh*.45),(0,0,s*-.28),seg=1)
            if bal and (c+f+seed)%2==0:
                rbox((W*.86,.95,.1),.02,wh,q,(0,-.5,.10),seg=1); rl=M(('#2c6e7a','#c9502f','#3f8a5a')[seed%3],.5); [rbox((.035,.035,.82),0,rl,q,(-W*.4+W*.8*k/7,-.93,.52),seg=1) for k in range(8)]; rbox((W*.86,.06,.06),.01,rl,q,(0,-.93,.94),seg=1)
                for k in range(r.randint(2,3)): rbox((.34,.02,r.uniform(.5,.75)),.0,M(r.choice(['#ff5f7e','#ffc83a','#3fb8d8','#ffffff','#8a5fd0','#ff8a3a','#4fc08a']),.9),q,(-W*.26+k*.42,-1.0,.62),seg=1)
            elif r.random()<.45: rbox((.62,.36,.42),.04,M('#e9e6de',.5),q,(W*.18,-.2,fh*.12),seg=2); cyl(.15,.02,M('#3a3d44',.6),q,(W*.12,-.39,fh*.12),(PI/2,0,0),0,18)
    if shop:
        nm,c1,c2=shop; rbox((w-.3,.12,.72),.03,M(c1,.4,0,.4),R,(0,-.12,2.82),seg=2); text(nm,.50,.04,M(c2,.4,0,0,.35),R,(0,-.2,2.8),bev=0); rbox((w-.6,.1,2.2),.0,M('#2b2431',.7),R,(0,.0,1.25),seg=1)
        n=int((w-.6)/.5); aw=empty(R,(0,-.12,2.4),(-.40,0,0)); [rbox((w/n-.01,1.25,.04),.01,M(c1 if k%2 else '#fff4dc',.9),aw,((k+.5)*w/n-w/2,-.6,0),seg=1) for k in range(n)]
        for k in range(9): rbox((.42,.4,.32),.04,M(r.choice(['#e8622f','#f0b52c','#5fae4a','#c23a4a','#e9d9b0']),.8),R,(-w/2+.7+k*(w-1.4)/8,-.35,.3+(k%2)*.3),seg=2)
    else: [rbox((w/3-.5,.08,2.4),.02,M(('#4a6a8a','#7a4a3a','#4a7a5a')[k%3],.6,.2),R,((k-1)*w/3,-.03,1.3),seg=1) for k in range(3)]
    sintex(R,-w*.25,d*.4,h+.45); sintex(R,w*.2,d*.6,h+.45); tube([(w*.35,d*.3,h),(w*.35,d*.3,h+2.6)],.03,M('#5a5a62',.5,.5),R,kind='POLY'); 
    return R
def tower(x,y,w,h,col,parent,seed=1):
    R=empty(parent,(x,y,0)); rbox((w,w*.8,h),.05,M(col,.9),R,(0,w*.4,h/2)); wm=M('#5f7f9f',.25,0,.4); wl=M('#ffd995',.4,0,0,.5); r=random.Random(seed); n=int(h/2.6); [rbox((w/4*.55,.06,1.1),0,wl if r.random()<.22 else wm,R,((c-1.5)*w/4,-.02,1.8+f*2.6),seg=1) for f in range(n) for c in range(4)]; [rbox((w+.25,.35,.16),0,M('#f4ead6',.8),R,(0,-.02,.7+f*2.6),seg=1) for f in range(1,n+1)]; sintex(R,0,w*.4,h+.4)
def palm(h=7,seed=1,parent=None,loc=(0,0,0)):
    r=random.Random(seed); e=empty(parent,loc); bk=M('#8a6a4a',.95,bump=(8,.8,.2)); lx=r.uniform(-.8,.8); pt=lambda k:Vector((lx*k*k,.3*k*k,h*k)); [cyl(.19-.08*k/14,h/14*1.06,bk,e,pt(k/14),(0,lx*.10*k/14,0),.03,14,.16-.08*k/14) for k in range(14)]; c=pt(1); G=[M('#4f9a3a',.6,0,0,0,.2),M('#76b84a',.6,0,0,0,.2)]
    for i in range(13):
        a=i*2*PI/13+r.uniform(-.15,.15); L=r.uniform(2.3,3.0); up=r.uniform(.2,1.1); bm=bmesh.new(); N=11; q=[]
        for k in range(N+1): u=k/N; q.append(Vector((L*u*(1-.12*u),0,up*sin(PI*min(1,u*1.05))*.8-1.7*u*u*(1.15-up*.4))))
        for k in range(1,N+1):
            u=k/N; w=.62*sin(PI*(u*.86+.1))**.7
            for s in(-1,1): p=q[k-1]; p2=q[k].lerp(q[k-1],.35); t=q[k]+Vector((.16,s*w,-.24*w-.05)); bm.faces.new([bm.verts.new(v) for v in(p,p2,t)])
        o=obj(bm2(bm,180),G[i%2],e,c,(0,0,a)); tube([tuple(v) for v in q[::2]],.028,M('#6a8a3a',.7),e,tuple(c)).rotation_euler=(0,0,a)
    [ball(.15,M('#7a5a2a',.7),e,c+Vector((.22*cos(a),.22*sin(a),-.2)),(1,1,1.15),u=14,v=10) for a in(0,2,4)]; return e
def mast(x,parent,solo=False):   # overhead-line portal across both tracks
    m=M('#8f959c',.5,.5); e=empty(parent,(x,0,0))
    for y in((7.0,) if solo else (-2.7,7.0)): [rbox((.09,.09,6.9),.0,m,e,(s*.18,y,3.45),seg=1) for s in(-1,1)]; [rbox((.42,.05,.05),0,m,e,(0,y,.6+k*.62),(0,.75*(-1)**k,0),seg=1) for k in range(10)]
    [rbox((.09,9.9,.09),0,m,e,(s*.18,2.15,z),seg=1) for s in(-1,1) for z in(6.4,6.9)]; [rbox((.05,.62,.05),0,m,e,(.18,-2.4+k*.62,6.65),(.75*(-1)**k,0,0),seg=1) for k in range(16)]; [cyl(.07,.5,M('#8a3a2a',.3,0,.6),e,(0,y,5.95),bev=.02,seg=14) for y in(0,YB)]
def nearlegs(parent):   # near posts of the overhead-line portals, kept apart so racing shots can hide them (no post wipes across a face)
    A=empty(parent); m=M('#8f959c',.5,.5)
    for q in range(-2,3):
        for x in(-P/4,P/4): e=empty(A,(q*P+x,0,0)); [rbox((.09,.09,6.9),.0,m,e,(s*.18,-2.7,3.45),seg=1) for s in(-1,1)]; [rbox((.42,.05,.05),0,m,e,(0,-2.7,.6+k*.62),(0,.75*(-1)**k,0),seg=1) for k in range(10)]
    return flat(A)
def scenery(solo=True):   # one repeatable period of everything behind the tracks
    A=empty(); G=empty(A); dirt=M('#c29a68',.97,bump=(3,.45,.14)); rbox((P+.02,60,.1),0,dirt,G,(0,26,-.05)); rbox((P+.02,34,.1),0,dirt,G,(0,-21.02,-.05)); [mast(x,G,solo) for x in(-P/4,P/4)]
    w=M('#2a2c32',.5,.4); [rbox((P+.02,.03,.03),0,w,G,(0,y,z),seg=1) for y in(0,YB) for z in(5.75,6.35)]
    wl=M('#d8c3a0',.95,bump=(6,.5,.16)); rbox((P+.02,.28,1.5),.0,wl,G,(0,10.3,.75),seg=1); rbox((P+.02,.4,.12),.0,M('#a8967a',.9),G,(0,10.3,1.55),seg=1)
    for k,(x,t,c) in enumerate(((-12,'CHAI','#e2472f'),(-1.5,'BHAJI','#1f8a7a'),(9.5,'TAILOR','#5b2a86'))): text(t,.85,.01,M(c,.9),G,(x,10.14,.78),bev=0)
    B=empty(A); chawl(-12.6,15,8.2,13.4,'#f08a5f',fl=4,cols=4,shop=('RAJ SWEETS','#c9242a','#ffe27a'),seed=1,parent=B); chawl(-3.7,15.5,8.4,16.2,'#4fb5b0',fl=5,cols=4,shop=('MOBILE','#2450a8','#ffffff'),seed=2,parent=B); chawl(5.0,15,7.8,12.2,'#ffcf6a','#ffffff',fl=4,cols=3,shop=('CHAI','#1f7a4a','#ffe27a'),seed=3,parent=B); chawl(13.0,15.3,7.6,14.8,'#e88aa0',fl=5,cols=3,shop=('MEDICAL','#ffffff','#1f8a4a'),seed=4,parent=B)
    for k,(x,h,c) in enumerate(((-15,30,'#c9a7a0'),(-6,24,'#b8b4c8'),(3,34,'#d9b48c'),(12.5,27,'#a9bcc4'))): tower(x,40+3*(k%2),7,h,c,B,k)
    [palm(h,k,A,(x,y,0)) for k,(x,y,h) in enumerate(((-8.1,12.2,7.6),(9.2,12.6,8.4),(16.6,12.0,6.8)))]
    r=random.Random(4); bg=M('#8fae4a',.8,0,0,0,.2); bm=bmesh.new()
    for k in range(5200):
        x=r.uniform(-P/2,P/2); y=r.choice((r.gauss(-4.2,1.0),r.gauss(8.6,.8),r.uniform(-12,-3.2))); h=r.uniform(.10,.34); a=r.uniform(0,PI); dx,dy=cos(a)*.022,sin(a)*.022; bm.faces.new([bm.verts.new(p) for p in((x-dx,y-dy,0),(x+dx,y+dy,0),(x+r.uniform(-.1,.1),y+r.uniform(-.1,.1),h))]) if y<-2.7 or y>7.4 else None
    obj(bm2(bm,180),bg,A); gg=gravel('d',500,-P/2,P/2,-9,-2.5,.03,9,(.03,.09)); gg.parent=A
    return flat(A)
def platform(parent=None,L=26):
    e=empty(parent); cn=M('#cbbfa8',.85,bump=(9,.3,.1)); rbox((L,3.4,1.15),.04,M('#a89a84',.9,bump=(9,.4,.12)),e,(0,8.9,.575),seg=2); rbox((L+.1,3.5,.12),.03,cn,e,(0,8.9,1.18),seg=2); rbox((L,.42,.02),0,M('#ffc21a',.6),e,(0,7.5,1.25),seg=1); [rbox((.9,.1,.5),0,M(('#5b2a86','#ffc21a')[k%2],.8),e,(-L/2+.45+k*.9,7.18,.8),seg=1) for k in range(int(L/.9))]
    tl=M('#1f8a80',.5,0,.3)
    for x in range(int(-L/2)+2,int(L/2),5): cyl(.12,3.4,tl,e,(x,9.6,1.2),bev=.03,seg=20); rbox((.12,3.3,.14),.02,tl,e,(x,9.2,4.62),seg=1); [tube([(x,9.6,3.8),(x,9.6+s*.9,4.5)],.05,tl,e,kind='POLY') for s in(-1,1)]
    n=int(L/.4); [cyl(.21,4.1,M('#d9d4cc' if k%2 else '#c9502f',.6,.1),e,(-L/2+.2+k*.4,7.15,4.72),(-PI/2,0,0),0,10) for k in range(n)]
    q=empty(e,(-4.2,8.6,1.24)); [cyl(.05,2.6,M('#2a2c32',.5),q,(x,0,0),bev=.01,seg=14) for x in(-1.35,1.35)]; rbox((3.2,.12,1.25),.05,M('#ffc80f',.4,0,.5),q,(0,0,2.15),seg=3); rbox((3.0,.02,1.08),.03,M('#17151a',.5),q,(0,-.06,2.15),seg=2); rbox((2.9,.02,1.0),.03,M('#ffc80f',.4,0,.5),q,(0,-.07,2.15),seg=2); text('MUMBAI',.56,.01,M('#17151a',.5),q,(0,-.085,2.26),bev=0); text('mind the train',.20,.01,M('#17151a',.5),q,(0,-.085,1.84),bev=0)
    for x in(1.8,6.8): q=empty(e,(x,9.7,1.24)); [rbox((1.9,.14,.05),.02,M('#b8703a',.6),q,(0,y,.46),seg=2) for y in(-.18,0,.18)]; [rbox((1.9,.05,.14),.02,M('#b8703a',.6),q,(0,.28,z),seg=2) for z in(.66,.86)]; [tube([(xx,-.2,0),(xx,-.18,.42),(xx,.2,.42),(xx,.3,.92)],.028,M('#22262c',.4,.4),q,kind='POLY') for xx in(-.75,.75)]
    return flat(e)
def bridge(x=0,parent=None):   # foot over-bridge across the tracks (along y)
    e=empty(parent,(x,0,0)); g=M('#2c8f86',.45,0,.4); dk=M('#b9b1a4',.85,bump=(10,.3,.1)); rbox((2.6,17,.26),.03,dk,e,(0,2,6.9),seg=2); [rbox((.12,17,.34),.02,g,e,(s*1.3,2,6.86),seg=2) for s in(-1,1)]; [rbox((.07,17,.08),.02,g,e,(s*1.28,2,8.12),seg=2) for s in(-1,1)]; [rbox((.04,.04,1.1),0,g,e,(s*1.28,-6.4+k*.35,7.55),seg=1) for s in(-1,1) for k in range(49)]
    [cyl(.17,6.8,g,e,(s*1.05,y,0),bev=.02,seg=20) for s in(-1,1) for y in(-3.6,7.35)]; [rbox((2.2,.12,.12),0,g,e,(0,y,6.6),seg=1) for y in(-3.6,7.35)]
    for k in range(22): rbox((.36,2.0,.12),.01,dk,e,(-1.4-k*.33,-5.4,6.85-k*.31),seg=1)
    for s in(-1,1): tube([(-1.2,-5.4+s*1.0,8.1),(-8.6,-5.4+s*1.0,1.2)],.05,g,e,kind='POLY'); tube([(-1.2,-5.4+s*1.0,6.8),(-8.6,-5.4+s*1.0,.1)],.07,g,e,kind='POLY'); [rbox((.04,.04,1.1),0,g,e,(-1.5-k*.66,-5.4+s,7.35-k*.62),seg=1) for k in range(11)]
    return flat(e)
