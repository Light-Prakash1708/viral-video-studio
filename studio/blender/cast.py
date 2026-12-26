from lib import *
def skinm(c): return M(c,.5,0,0,0,0,None,.14)
def lock(P,pts,r,mat,taper=(.75,1,.8,.08)):   # tapered hair clump
    cu=bpy.data.curves.new('h','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=5; cu.use_fill_caps=True; cu.resolution_u=7; s=cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); n=len(pts)-1
    for i,(b,p) in enumerate(zip(s.bezier_points,pts)): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'; k=i/n*(len(taper)-1); j=min(len(taper)-2,int(k)); b.radius=lerp(taper[j],taper[j+1],k-j)
    cu.materials.append(mat); return link(bpy.data.objects.new('h',cu),P)
def partial(prof,a0,a1,mat,parent,th=.018,seg=44,sy=1):   # open garment shell: angle 0 = front (-Y)
    bm=bmesh.new(); R=[[bm.verts.new((r*sin(a),-r*cos(a)*sy,z)) for a in [lerp(a0,a1,i/seg) for i in range(seg+1)]] for r,z in prof]
    for a,b in zip(R,R[1:]):
        for i in range(seg): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    me=bm2(bm,180); o=obj(me,mat,parent); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=th; m.offset=1; b=o.modifiers.new('b','BEVEL'); b.width=th*.4; b.segments=2; return o
def plaid(a,b,c):
    k='plaid'+a+b
    if k in bpy.data.materials: return bpy.data.materials[k]
    m=M(a,.85,0,0,0,.2).copy(); m.name=k; nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); prev=None; I=nt.nodes['Principled BSDF'].inputs['Base Color']; col=lin(a)
    last=None
    for ax,cc,sc in((0,b,17),(2,b,17),(0,c,17),(2,c,17)):
        sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sp.inputs[0]); w=nt.nodes.new('ShaderNodeMath'); w.operation='MULTIPLY_ADD'; w.inputs[1].default_value=sc*1.0; w.inputs[2].default_value=.0 if cc==b else .5; nt.links.new(sp.outputs[ax],w.inputs[0]); f=nt.nodes.new('ShaderNodeMath'); f.operation='FRACT'; nt.links.new(w.outputs[0],f.inputs[0]); g=nt.nodes.new('ShaderNodeMath'); g.operation='LESS_THAN'; g.inputs[1].default_value=.42 if cc==b else .1; nt.links.new(f.outputs[0],g.inputs[0]); s=nt.nodes.new('ShaderNodeMath'); s.operation='MULTIPLY'; s.inputs[1].default_value=.5 if cc==b else .8; nt.links.new(g.outputs[0],s.inputs[0])
        x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; nt.links.new(s.outputs[0],x.inputs[0]); x.inputs[6].default_value=(*col,1); x.inputs[7].default_value=(*lin(cc),1)
        if last: nt.links.new(last.outputs[2],x.inputs[6])
        last=x
    nt.links.new(last.outputs[2],I); return m
def stripes(a,b,n=16):
    k='str'+a+b
    if k in bpy.data.materials: return bpy.data.materials[k]
    m=M(a,.85,0,0,0,.2).copy(); m.name=k; nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sp.inputs[0]); w=nt.nodes.new('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=n; nt.links.new(sp.outputs[2],w.inputs[0]); f=nt.nodes.new('ShaderNodeMath'); f.operation='FRACT'; nt.links.new(w.outputs[0],f.inputs[0]); g=nt.nodes.new('ShaderNodeMath'); g.operation='LESS_THAN'; g.inputs[1].default_value=.5; nt.links.new(f.outputs[0],g.inputs[0]); x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; nt.links.new(g.outputs[0],x.inputs[0]); x.inputs[6].default_value=(*lin(a),1); x.inputs[7].default_value=(*lin(b),1); nt.links.new(x.outputs[2],nt.nodes['Principled BSDF'].inputs['Base Color']); return m
# expression: upper lid, lower lid (degrees above eye centre), tilt, iris size, brow lift, brow tilt
EX=dict(normal=(46,-62,0,1,0,0),wide=(84,-84,0,.86,.035,.05),happy=(40,-4,0,1.05,.018,-.08),star=(80,-80,0,1,.03,-.1),sleepy=(4,-46,0,1,-.004,-.12),blink=(-6,-10,0,1,0,0),angry=(22,-46,20,.95,-.022,.42),smug=(13,-36,4,1,.004,.1),sad=(36,-58,-14,1,.02,-.38),worry=(66,-70,-8,.92,.034,-.34),bored=(9,-52,0,1,-.004,0),proud=(28,-20,0,1,.02,-.05))
class Person:
    """Animated-film style character. Faces -Y, origin at the feet, about 1.7 units tall before scale."""
    def __init__(s,skin='#f0b890',head=(.225,.225,.265),p=2.2,jaw=0.,crown=0.,eye=.078,ex=.098,ez=.03,iris='#5a3a22',nose='button',brow=('#4a2c1c',.017),lash=False,lips=None,cheek=None,freck=False,ear=1.,
                 T=.54,hip=.17,waist=.165,chest=.175,sh=.15,sy=.86,top='#4d8fd6',topm=None,sleeve=None,arm=.05,legL=.52,leg=.066,pants='#33405f',shorts=False,shoe='#f4f4f4',sole='#ffffff',boots=False,neck=.06,headup=0.,scale=1.,mouthw=1.,build=None,tooth=False):
        s.scale=scale; s.root=empty(); s.root.scale=(scale,)*3; s.g=empty(s.root); s.hz=legL; s.body=empty(s.g,(0,0,legL)); s.T=T; s.seated=False; sk=s.sk=skinm(skin); s.skin=skin
        cl=s.cl=topm or M(top,.82,0,0,0,.25); s.sleeve=sleeve and M(sleeve,.82,0,0,0,.25) or cl; pn=M(pants,.82,0,0,0,.2); s.shw=sh; s.sy=sy; s.R=(hip,waist,chest,sh)
        tr=lathe([(0,-.05),(hip*.75,-.05),(hip,-.01),(hip*1.02,.05),(waist,T*.4),(chest,T*.68),(sh,T*.88),(sh*.55,T*.985),(neck,T*1.02),(0,T*1.02)],cl,s.body,seg=48,ang=180); tr.scale=(1,sy,1)
        pv=lathe([(0,-.075),(hip*.7,-.075),(hip*.97,-.04),(hip*1.005,.035),(hip*.9,.04)],pn,s.body,seg=48,ang=180); pv.scale=(1,sy,1)
        cyl(neck,.13+headup,sk,s.body,(0,0,T*.95),bev=0)
        # legs
        s.leg=[]; s.short=[]; s.shoe=[]; s.lx=hip*.52
        for x in(-1,1):
            s.leg.append(tube([(x*s.lx,0,legL+.02),(x*s.lx,-.01,legL*.55),(x*s.lx,0,.1)],leg if not shorts else leg*.72,pn if not shorts else sk,s.g,br=8))
            if shorts: s.short.append(tube([(x*s.lx,0,legL+.02),(x*s.lx,-.01,legL*.55),(x*s.lx,0,legL*.5)],leg*1.18,pn,s.g,br=8))
            q=empty(s.g,(x*s.lx,0,0)); sm=M(shoe,.42,0,.3); so=M(sole,.6); 
            if boots: lathe([(.0,.02),(.075,.02),(.083,.1),(.08,.2),(.092,.215),(.092,.24),(.07,.245),(0,.245)],sm,q,seg=28,ang=180); ball(.094,sm,q,(0,-.07,.07),(.92,1.35,.72)); rbox((.17,.31,.04),.018,so,q,(0,-.05,.02))
            else:
                ball(.09,sm,q,(0,-.055,.07),(.88,1.5,.7)); ball(.078,sm,q,(0,.02,.095),(.86,.95,.85)); rbox((.155,.29,.04),.019,so,q,(0,-.045,.022)); tc=ball(.07,so,q,(0,-.125,.052),(.98,.72,.55)); [tube([(-.032,-.075-.028*k,.128-.012*k*k*.5-.006*k),(0,-.08-.028*k,.137-.013*k),(.032,-.075-.028*k,.128-.012*k*k*.5-.006*k)],.0065,so,q,res=3,br=3) for k in range(3)]
            s.shoe.append(q)
        # arms and hands
        s.arm=[]; s.hand=[]; s.hv=[]
        for x in(-1,1):
            s.arm.append(tube([(x*sh*.9,0,T*.83),(x*(sh+.12),0,T*.48),(x*(sh+.12),-.03,.08)],arm,s.sleeve,s.body,br=8)); h=empty(s.body); s.hand.append(h); lathe([(arm*.7,-.03),(arm*1.12,-.03),(arm*1.16,-.0),(arm*.8,.005)],s.sleeve,h,seg=28,ang=180); ball(.047,sk,h,(0,0,.035),(1,.72,1.1)); V={}
            for n in('open','fist','point'):
                g=empty(h); V[n]=g
                for i,(fx,an) in enumerate(((-.03,-.2),(-.0105,-.06),(.0105,.06),(.03,.2))):
                    if n=='open': capsule(.0145,.052,sk,g,(fx,0,.066),(.14,an,0),.0125,16)
                    elif n=='point' and (i==(1 if x>0 else 2)): capsule(.0148,.075,sk,g,(fx,-.004,.068),(0,0,0),.0128,16)
                    else: capsule(.0155,.026,sk,g,(fx,-.012,.07),(1.5,0,0),.0155,16); 
                if n=='open': capsule(.016,.045,sk,g,(-x*.035,-.005,.03),(.1,-x*.85,0),.0135,16)
                else: capsule(.016,.036,sk,g,(-x*.03,-.03,.045),(.5,x*.5,0),.014,16)
            s.hv.append(V)
        # head
        s.hs=head; s.p=p; s.jaw=jaw; s.crown=crown; s.H=H=empty(s.body,(0,0,T+.03+head[2]*.93+headup)); s.head=H; s.headz=legL+T+.03+head[2]*.93+headup; s.ex=ex; s.ez=ez; s.er=eye
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=72,v_segments=56,radius=1)
        for v in bm.verts:
            z=v.co.z; q=math.hypot(v.co.x,v.co.y); a=math.atan2(v.co.y,v.co.x); w,d=s.ring(z); v.co=(w*cos(a),d*sin(a),z*head[2]) if q>1e-6 else (0,0,z*head[2])
        obj(bm2(bm,180),sk,H)
        for x in(-1,1): w=s.ring(-.05)[0]; ball(.058*ear,sk,H,(x*(w+.005),.02,-.005),(.42,.8,1.1),(0,x*.12,x*-.35)); ball(.034*ear,M('#c9765c' if skin[1] in 'ef' else '#5a3222',.6),H,(x*(w+.022),.008,-.005),(.3,.7,1),(0,x*.12,x*-.35))
        if cheek:
            for x in(-1,1): q=s.on(x*(ex+.05),-.075); ball(.042,M(cheek,.65),H,q,(1.1,.16,.72),s.nr(q))
        if freck:
            for x in(-1,1):
                for i,j in((.0,0),(.026,.012),(.012,-.022),(.045,-.008)): q=s.on(x*(ex*.72+i),-.062+j); ball(.0052,M('#b8683e',.7),H,q,(1,.4,1),s.nr(q),10,8)
        s.nose(nose)
        # eyes
        s.eyes=[]; wt=M('#ffffff',.12,0,1); bk=M('#0c0a10',.1,0,1); irm=M(iris,.25,0,.6); irr=M('#%02x%02x%02x'%tuple(int(int(iris[i:i+2],16)*.45) for i in(1,3,5)),.3,0,.6); hl=M('#ffffff',.2,0,0,1.3); lidm=skinm('#%02x%02x%02x'%tuple(int(int(skin[i:i+2],16)*.93) for i in(1,3,5)))
        capm=lambda r,a0,a1,m,par:lathe([(r*sin(a),-r*cos(a)*-1) for a in[lerp(a0,a1,k/8) for k in range(9)]],m,par,(0,0,0),(PI/2,0,0),40,180)
        for x in(-1,1):
            y=s.fy(x*ex,ez); e=empty(H,(x*ex,y+eye*.52,ez),(0,0,x*.10)); ball(eye,wt,e,(0,0,0),(1,1,1.06),u=40,v=28); g=empty(e); ir=empty(g); capm(eye*1.012,0,.60,irr,ir); capm(eye*1.02,0,.53,irm,ir); capm(eye*1.03,0,.29,bk,ir)
            ball(eye*.15,hl,g,(-eye*.26,-eye*.97,eye*.32),(1,.5,1)); ball(eye*.075,hl,g,(eye*.22,-eye*1.0,-eye*.18),(1,.5,1))
            st=empty(e); P=[((.98 if k%2==0 else .45)*eye*cos(PI/2+k*PI/5),(.98 if k%2==0 else .45)*eye*sin(PI/2+k*PI/5)) for k in range(10)]; extr([P],.02,M('#ffc21a',.2,.15,1,.4),st,(0,-eye*1.0,0),(PI/2,0,0),bev=.005,bres=2)
            L=[]
            for up in(1,-1):
                bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=28,radius=eye*1.075); bmesh.ops.scale(bm,vec=(1,1,1.06),verts=bm.verts); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z*up<-1e-4],context='VERTS'); tl=empty(e); l=obj(bm2(bm,180),lidm,tl); 
                if up>0:
                    tube([(eye*1.09*sin(a),-eye*1.09*cos(a),0) for a in[lerp(-1.35,1.35,k/8) for k in range(9)]],.0052 if not lash else .0085,M('#1c1218',.4),l,res=4,br=3)
                    if lash: [lock(l,[(eye*1.08*sin(a),-eye*1.08*cos(a),0),(eye*1.28*sin(a*1.06),-eye*1.3*cos(a),eye*.12),(eye*1.42*sin(a*1.12),-eye*1.36*cos(a),eye*.36)],.0062,M('#1c1218',.4),(1,.8,.2)) for a in(x*.55,x*.88,x*1.2)]
                L.append((tl,l))
            s.eyes.append((e,g,ir,st,L))
        # brows
        s.brow=[]; bc,bt=brow; hm=M(bc,.6,0,.1)
        for x in(-1,1): zc=ez+eye*1.42; g=empty(H,(x*ex,s.fy(x*ex,zc)-.012,zc)); s.brow.append((g,zc)); f=lambda dx,dz:(x*dx,s.fy(x*(ex+dx),zc+dz)-s.fy(x*ex,zc),dz); lock(g,[f(-.052,-.004),f(-.01,.013),f(.034,.009),f(.066,-.014)],bt,hm,(.75,1.05,.9,.35))
        s.mouths(mouthw,lips,tooth); s.pick=dict(hand=None); s.shades=None; s.tails=[]; s.blinko=random.Random(int(sum(head)*1e4)+len(top)*7).uniform(0,3)
        if build: build(s)
        s.set()
    def ring(s,zz):
        zz=clamp(zz,-1,1); rr=max(0,1-abs(zz)**s.p)**(1/s.p); f=1+s.jaw*smooth(-zz*1.35)+s.crown*smooth(zz*1.35); return s.hs[0]*rr*f,s.hs[1]*rr*(1+.35*s.jaw*smooth(-zz*1.35))
    def fy(s,x,z): w,d=s.ring(z/s.hs[2]); return -d*math.sqrt(max(.03,1-(x/max(w,1e-4))**2))
    def on(s,x,z,o=0): return (x,s.fy(x,z)-o,z)
    def nr(s,p):
        x,y,z=p; e=.012; dx=(s.fy(x+e,z)-s.fy(x-e,z))/(2*e); dz=(s.fy(x,z+e)-s.fy(x,z-e))/(2*e); n=Vector((dx,-1,dz)).normalized(); return (-math.asin(clamp(n.z,-1,1)),0,math.atan2(n.x,-n.y))
    def nose(s,k):
        H=s.H; nz=-.04; y=s.fy(0,nz); m=skinm('#%02x%02x%02x'%tuple(min(255,int(int(s.skin[i:i+2],16)*f)) for i,f in((1,.98),(3,.86),(5,.82))))
        if k=='button': ball(.036,m,H,(0,y-.012,nz),(1.1,1,.92))
        if k=='long': lock(H,[(0,y+.02,.045),(0,y-.03,.0),(0,y-.062,-.045),(0,y-.052,-.075)],.034,m,(.45,.8,1.05,.85))
        if k=='wide': ball(.046,m,H,(0,y-.018,nz-.005),(1.35,1,.85)); [ball(.027,m,H,(x*.046,y-.002,nz-.012)) for x in(-1,1)]
        if k=='point': lock(H,[(0,y+.02,.03),(0,y-.02,-.01),(0,y-.045,-.035),(0,y-.03,-.06)],.026,m,(.5,.85,1.,.7))
    def mouths(s,w,lips,tooth):
        H=s.H; s.mouth={}; ink=M('#4a1620',.45) if not lips else M(lips,.3,0,.6); mz=-s.hs[2]*.52; s.mz=mz; r=.0088 if not lips else .0125; f=lambda x,z:s.on(x*w,mz+z,.003); dk=M('#4b0f1a',.6); tg=M('#e2606a',.35,0,.4); wh=M('#fffdf6',.25,0,.6)
        def line(n,P,rr=r): g=empty(H); tube([f(*p) for p in P],rr,ink,g,res=8); s.mouth[n]=g; return g
        g=line('smile',[(-.066,.02),(-.036,-.004),(0,-.012),(.036,-.004),(.066,.02)]); [ball(.009,ink,g,f(x*.066,.02),(1,.6,1.2)) for x in(-1,1)]
        line('flat',[(-.05,0),(0,.002),(.05,0)]); line('sad',[(-.056,-.018),(-.028,.004),(0,.01),(.028,.004),(.056,-.018)]); g=line('smug',[(-.054,-.008),(-.012,-.012),(.034,.004),(.068,.034)]); ball(.01,ink,g,f(.068,.034),(1,.6,1.2)); line('wavy',[(-.056,-.004),(-.03,.01),(-.006,-.006),(.02,.01),(.052,-.006)])
        def cav(n,P,teeth,tongue):
            g=empty(H); c=s.on(0,mz); q=empty(g,c,s.nr(c)); bm=bmesh.new()
            me=extr_me([[(x*w,z) for x,z in P]],.03,.004,2); side(me)   # xz plane
            me=applied(me,[('REMESH',dict(mode='VOXEL',voxel_size=.0055)),('SMOOTH',dict(factor=.5,iterations=2))]); bend=lambda x,y,z:(x,s.fy(x,mz+z)-.006+y*.35,mz+z); warp(me,bend); obj(finish(me,60),dk,g)
            xs=[p[0]*w for p in P]; zs=[p[1] for p in P]; zt=max(zs); X=max(xs)
            if teeth:
                for sg,on in((1,teeth&1),(-1,teeth&2)):
                    if on:
                        z=(zt-.0165) if sg>0 else (min(zs)+.013); W=X*(1.55 if sg>0 else 1.0); me=side(extr_me([[(-W/2,-.0125),(W/2,-.0125),(W/2,.0125),(-W/2,.0125)]],.014,.004,2)); me=applied(me,[('REMESH',dict(mode='VOXEL',voxel_size=.004)),('SMOOTH',dict(factor=.5,iterations=2))]); warp(me,lambda x,y,zz:(x,s.fy(x,mz+z+zz)-.0115+y*.4,mz+z+zz)); obj(finish(me,60),wh,g)
                        if tooth and sg>0: qg=s.on(0,mz+z,.0165); rbox((.014,.006,.026),.002,dk,g,qg,seg=2)
            if tongue: z=min(zs)+.022; c2=s.on(0,mz+z,.004); ball(.034*w,tg,g,c2,(1.05,.3,.62),s.nr(c2))
            if lips or 1: pts=[(x*1.02,z) for x,z in P]; tube([f(x,z) for x,z in pts[::3]],.0062 if not lips else .0115,ink if lips else M('#8a3a3c',.5),g,cyc=True,res=6,br=4)
            s.mouth[n]=g
        D=[(.085*cos(a),.026+.01*cos(a)**2) for a in[lerp(PI,0,k/10) for k in range(11)]]+[(.085*cos(a),.03+.098*sin(a)) for a in[lerp(0,-PI,k/18) for k in range(1,18)]]; cav('grin',D,1,True)
        cav('o',[(.031*cos(a),-.014+.042*sin(a)) for a in[k*2*PI/24 for k in range(24)]],0,True)
        cav('teeth',[(.078*cos(a)*(1),.0+.03*math.copysign(abs(sin(a))**.7,sin(a))+.012*cos(a)**2) for a in[k*2*PI/30 for k in range(30)]],3,False)
    # ---- hair helpers
    def shell(s,k,keep,m,th=.02,off=(0,0,0),it=3,edge=0):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=72,v_segments=56,radius=1)
        for v in bm.verts:
            z=v.co.z; q=math.hypot(v.co.x,v.co.y); a=math.atan2(v.co.y,v.co.x); w,d=s.ring(z*.999); v.co=((w*k+.0)*cos(a),(d*k)*sin(a),z*s.hs[2]*k)
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if not keep(*v.co)],context='VERTS')
        for _ in range(edge):   # relax the open border so the hairline is a smooth curve, not grid steps
            nv={v:sum((e.other_vert(v).co for e in v.link_edges if e.is_boundary),Vector())/2 for v in bm.verts if sum(e.is_boundary for e in v.link_edges)==2}
            for v,p in nv.items(): v.co=v.co.lerp(p,.6)
        me=bm2(bm,180); me=applied(me,[('SOLIDIFY',dict(thickness=th,offset=1)),('SMOOTH',dict(factor=.5,iterations=it))]); return obj(finish(me,180),m,s.H,off)
    def scalp(s,front=.62,side_=.25,back_=-.35): # hairline test in head heights
        h=s.hs[2]; d=s.hs[1]
        def keep(x,y,z):
            k=y/d; lim=lerp(front,side_,smooth((k+.75)/.6)) if k<-.15 else lerp(side_,back_,smooth((k+.15)/.6)); return z/h>lim
        return keep
    def tuft(s,m,n,r,ln,seed,top=(.55,1),lift=.5,comb=(0,0),front=True,taper=(.8,1,.75,.06)):
        q=random.Random(seed)
        for i in range(n):
            z=q.uniform(*top)**.8; a=q.uniform(0,2*PI) if front else q.uniform(-.15*PI,1.15*PI); w,d=s.ring(z); p=Vector((w*cos(a),d*sin(a),z*s.hs[2])); nrm=Vector((cos(a)*(1-z*.6),sin(a)*(1-z*.6),z+.1)).normalized(); dr=(nrm*lift+Vector((comb[0],comb[1],0))+Vector((q.uniform(-.35,.35),q.uniform(-.35,.35),q.uniform(-.2,.25)))).normalized(); L=ln*q.uniform(.75,1.25); lock(s.H,[p-nrm*.01,p+dr*L*.4+nrm*L*.15,p+dr*L*.8+nrm*L*.08,p+dr*L*1.05-nrm*L*.12],r*q.uniform(.8,1.2),m,taper)
    def glasses(s,c,r=.09,sq=False,lens=True):
        gm=M(c,.22,0,1); H=s.H; ey=min(s.fy(s.ex,s.ez),0)-s.er*.62
        for x in(-1,1):
            P=[(x*s.ex+r*cos(a),ey,s.ez-.004+r*.95*sin(a)) for a in[k*2*PI/16 for k in range(16)]] if not sq else [(x*s.ex+r*1.15*math.copysign(abs(cos(a))**.45,cos(a)),ey,s.ez+r*.8*math.copysign(abs(sin(a))**.45,sin(a))) for a in[k*2*PI/20 for k in range(20)]]
            tube(P,.0095,gm,H,cyc=True); w=s.ring(.1)[0]; tube([(x*(s.ex+r*(1.15 if sq else 1)),ey,s.ez+.015),(x*(w+.012),ey*.45,s.ez+.02),(x*(w+.01),.03,s.ez+.005)],.0075,gm,H)
            if lens: cyl(r*.96,.004,glass('#ffffff',.25),H,(x*s.ex,ey+.002,s.ez-.004),(PI/2,0,0),0)
        tube([(-(s.ex-r),ey,s.ez+.01),(0,ey-.006,s.ez+.02),((s.ex-r),ey,s.ez+.01)],.0085,gm,H)
    def sunglasses(s):
        g=s.shades=empty(s.H); m=M('#0d0d12',.05,0,1); ey=s.fy(s.ex,s.ez)-s.er*.66; gd=M('#d9a93a',.15,1)
        for x in(-1,1):
            P=[(.088*c1+.0,.062*c2) for c1,c2 in[(-1,.75),(-.6,1),(.6,1),(1,.8),(.95,.0),(.55,-.85),(0,-1.02),(-.5,-.85),(-.9,-.1)]]; o=extr([[(x*a,b) for a,b in smoothpoly(P,5)]],.016,m,g,(x*(s.ex+.004),ey,s.ez-.002),(PI/2,0,x*.12),bev=.005); w=s.ring(.1)[0]; tube([(x*(s.ex+.085),ey+.01,s.ez+.03),(x*(w+.012),ey*.4,s.ez+.03),(x*(w+.01),.03,s.ez+.01)],.007,gd,g)
        tube([(-.03,ey-.004,s.ez+.035),(0,ey-.012,s.ez+.042),(.03,ey-.004,s.ez+.035)],.007,gd,g); show(g,False)
    # ---- posing
    def set(s,pos=(0,0,0),yaw=0,eyes='normal',mouth='smile',look=(0,0),head=(0,0,0),lean=(0,0),L=None,R=None,hands=('open','open'),walk=None,bob=0,t=0,shades=False,stretch=0,brow=None,legs=None,blink=True):
        A=EX[eyes]; up,lo,tl,isz,bz,br=A
        if brow: bz,br=brow
        if blink and eyes not in('star','wide','happy') and (t+s.blinko)%3.3<.13: up,lo=EX['blink'][:2]
        s.root.location=pos; s.root.rotation_euler=(0,0,yaw); st=1+stretch; s.root.scale=(s.scale/math.sqrt(st),s.scale/math.sqrt(st),s.scale*st)
        if s.shades: show(s.shades,shades)
        for x,(e,g,ir,star,Ld) in zip((-1,1),s.eyes):
            show(g,eyes!='star'); show(star,eyes=='star'); g.rotation_euler=(look[1]*.42,0,look[0]*.5); ir.scale=(isz,1,isz); star.scale=(1+.08*sin(t*10),)*3; star.rotation_euler=(0,.2*sin(t*6),0)
            for (tt,l),a in zip(Ld,(up,lo)): tt.rotation_euler=(0,math.radians(tl)*x*(1 if l is Ld[0][1] else .3),0); l.rotation_euler=(-math.radians(a),0,0)
        for x,(b,zc) in zip((-1,1),s.brow): b.location.z=zc+bz+(.012*x if eyes=='smug' else 0); b.location.y=s.fy(x*s.ex,zc+bz)-.012; b.rotation_euler=(0,x*br,0)
        for k,o in s.mouth.items(): show(o,k==mouth)
        q=.007*sin(t*2.4+s.blinko); s.body.location=(0,0,s.hz+q+bob); s.body.rotation_euler=(lean[0],lean[1],0); s.H.rotation_euler=(head[1],head[2],head[0])
        k=s.T/.56
        for i,x in enumerate((-1,1)):
            a=(R if x<0 else L); df=a is None
            if df: a=((x*(s.shw+.115),.02,s.T*.45),(x*(s.shw+.125),-.045,.035)) if walk is None else None
            if a is None: sw=sin(walk+(PI if x>0 else 0)); a=((x*(s.shw+.1),.06*-sw,s.T*.46),(x*(s.shw+.11),-.2*sw-.03,.08+.06*abs(sw)))
            elif not df: ox=x*(s.shw-.15); a=tuple((p[0]+ox,p[1],p[2]*k) for p in a)
            e,h=a; d=Vector(h)-Vector(e); d=d.normalized() if d.length else Vector((0,0,-1)); tube_set(s.arm[i],[(x*s.shw*.88,0,s.T*.82),e,h]); o=s.hand[i]; o.location=Vector(h)+d*.012; o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
            for n,g in s.hv[i].items(): show(g,n==hands[i])
            z0=s.hz; lx=x*s.lx
            if s.seated: P=[(lx,0,z0),(lx*1.1,-.3,z0+.0),(lx*1.1,-.38,z0-.36)]; f=(lx*1.1,-.38,z0-.46); fr=0
            elif walk is not None: w=sin(walk+(0 if x>0 else PI)); c=max(0,cos(walk+(0 if x>0 else PI))); f=(lx,-.23*w,c*.11); P=[(lx,0,z0+.02+bob),(lx,-.1*w-.06*c,z0*.56+.05*c),(lx,-.23*w,.1+f[2])]; fr=-.45*c
            else: ls=(legs or (0,0))[i]; f=(lx+x*ls*.1,0,0); P=[(lx,0,z0+.02+bob+q),(lx+x*ls*.06,-.015+min(0,bob)*.6,z0*.55),(lx+x*ls*.1,0,.1)]; fr=0
            tube_set(s.leg[i],P); s.shoe[i].location=f; s.shoe[i].rotation_euler=(fr,0,x*.16 if walk is None else 0)
            if s.short: tube_set(s.short[i],[P[0],tuple(lerp(P[0][j],P[1][j],.55) for j in range(3)),tuple(lerp(P[0][j],P[1][j],1.02) for j in range(3))])
        for o,fn in s.tails: tube_set(o,fn(t))
        show(s.root,True); return s
UP=lambda x,t=0,k=1:((x*.3,-.02,.52),(x*(.27+.03*sin(t*9)),-.05,.83+.03*k*sin(t*11+x)))
def POINT(x,d=(0,-1,0),l=.42): return ((x*.24+d[0]*l*.35,-.03+d[1]*l*.45,.36+d[2]*l*.3),(x*.2+d[0]*l,d[1]*l,.42+d[2]*l))
SHRUG=lambda x,t=0:((x*.25,-.05,.22),(x*.4,-.22,.38+.012*sin(t*3)))
HIP=lambda x:((x*.36,.06,.26),(x*.19,-.07,.08))
WHEEL=lambda x:((x*.25,-.14,.2),(x*.14,-.36,.36))
CHIN=lambda x:((x*.26,-.16,.2),(x*.09,-.24,.5))
# ------------------------------------------------------------------ the cast
def hat(s,c):
    m=M(c,.7,0,0,0,.25); s.shell(1.09,lambda x,y,z:z>s.hs[2]*.56,m,.022); lathe([(1,0)]*0+[(0,0),(.016,0),(.014,.012),(0,.014)],m,s.H,(0,0,s.hs[2]*1.11)); w=s.ring(.45)[0]*1.12
    o=[(-w*.92,.02)]+[(w*.92*-cos(a),-.02-.17*sin(a)**.75) for a in[k*PI/14 for k in range(1,14)]]+[(w*.92,.02)]; me=extr_me([smoothpoly(o,3)],.022,.009,2); warp(me,lambda x,y,z:(x,y,z-1.4*x*x+.25*(y*y))); obj(me,m,s.H,(0,-s.ring(.58)[1]*.94,s.hs[2]*.63),(-.16,0,0)); s.shell(1.10,lambda x,y,z:s.hs[2]*.56<z<s.hs[2]*.67,M('#1d2c52',.7),.026)
def b_hero(s):
    H,B=s.H,s.body; lm=M('#6e3820',.38,0,.5,bump=(40,.15,.1)); wool=M('#f3e3c2',1,0,0,0,.8,bump=(70,1.0,.06)); br=M('#d9a441',.16,1); gi=M('#c9582a',.5,0,.2); h=s.hs[2]
    s.shell(1.085,lambda x,y,z:z>h*(.50 if y<-.05 else .1),lm,.024); s.shell(1.12,lambda x,y,z:h*.44<z<h*.6 and y<.3,wool,.03)
    for x in(-1,1):
        w=s.ring(.05)[0]; ball(.098,lm,H,(x*(w+.022),.03,-.03),(.36,.86,1.35),(0,x*.1,0)); ball(.088,wool,H,(x*(w+.03),-.015,-.05),(.42,.8,1.3),(0,x*.1,0)); lock(H,[(x*(w+.02),.03,-.13),(x*(w+.05),.0,-.22),(x*(w+.03),-.02,-.31)],.016,lm,(1,.9,.7)); ball(.02,br,H,(x*(w+.03),-.02,-.31))
        q=s.on(x*.092,h*.68,.03); g=empty(H,q,(-.62,0,x*.32)); lathe([(.06,-.02),(.098,-.02),(.098,.035),(.085,.05),(.068,.045),(.064,.02)],br,g,(0,0,0),(PI/2,0,0),44); ball(.069,M('#3fb8ec',.03,.35,1),g,(0,-.018,0),(1,.45,1)); lathe([(.098,-.01),(.112,-.01),(.112,.012),(.098,.012)],lm,g,(0,0,0),(PI/2,0,0),44)
    rbox((.05,.03,.032),.01,br,H,s.on(0,h*.7,.062)); w=s.ring(.66)[0]; tube([(x*w*1.2,y,h*.66) for x,y in((.82,-.12),(1.0,.02),(.75,.19),(0,.27),(-.75,.19),(-1.0,.02),(-.82,-.12))],.02,M('#38190e',.5),H)
    for i,(x,l) in enumerate(((-.1,.09),(-.05,.12),(.01,.11),(.06,.12),(.115,.08))): a=s.on(x,h*.53,.01); lock(H,[a,(a[0]-.012,a[1]-.035,a[2]-l*.25),(a[0]-.03,a[1]-.03,a[2]-l*.62)],.026,gi,(.8,1,.12))
    ct=s.cl; T=s.T; hp,wa,ch,sh=s.R; cream=M('#efdcb0',.95,0,0,0,.6)
    partial([(hp*1.42,-.27),(hp*1.28,-.12),(hp*1.12,.02),(wa*1.12,T*.4),(ch*1.12,T*.68),(sh*1.1,T*.88)],.16,2*PI-.16,ct,B,.02,sy=s.sy); partial([(hp*1.46,-.285),(hp*1.45,-.235)],.15,2*PI-.15,wool,B,.03,sy=s.sy)
    lathe([(wa*1.17,T*.32),(wa*1.21,T*.32),(wa*1.19,T*.4),(wa*1.15,T*.4)],M('#5b2f1a',.45,0,.4),B,ang=60).scale=(1,s.sy,1); rbox((.075,.02,.06),.012,br,B,(0,-wa*1.2*s.sy-.008,T*.36))
    for z in(T*.52,T*.66): [ball(.016,br,B,(x*.052,-ch*1.17*s.sy*.97,z),(1,.5,1)) for x in(-1,1)]
    red=M('#e23b2e',.9,0,0,0,.6,bump=(60,.5,.08)); tube([(.115*cos(a),.1*sin(a)-.008,T*1.0+.014*sin(3*a)) for a in[k*2*PI/9 for k in range(9)]],.05,red,B,cyc=True)
    a=tube([(.09,.06,T),(.2,.2,T-.05),(.32,.32,T-.1),(.42,.42,T-.12)],.043,red,B); s.tails.append((a,lambda t:[(.08,.07,T),(.2+.015*sin(t*4),.19,T-.02+.025*sin(t*5)),(.32+.03*sin(t*4+1),.3,T-.05+.045*sin(t*5+1)),(.44+.05*sin(t*4+2),.4,T-.05+.07*sin(t*5+2))]))
    tube([(-sh*.95,-.03,T*.86),(-.02,-ch*1.16*s.sy,T*.55),(hp*1.2,-.03,.02)],.013,M('#5b2f1a',.5),B); g=empty(B,(hp*1.36,.0,-.03),(0,.06,PI/2)); rbox((.2,.075,.15),.025,M('#8a4c28',.5,0,.2),g); rbox((.205,.02,.09),.012,M('#6e3820',.5),g,(0,.035,.035)); ball(.013,br,g,(0,.05,0),(1,.5,1))
def b_kevin(s):
    H,B=s.H,s.body; hm=M('#7a4525',.42,0,.3); h=s.hs[2]; s.shell(1.05,s.scalp(.66,.18,-.3),hm,.03); r=random.Random(3)
    for i in range(15): x=lerp(-.17,.17,i/14)+r.uniform(-.01,.01); a=Vector((x,-s.hs[1]*.62,h*.72)); lock(H,[a,a+Vector((x*.35,-.09,.07)),a+Vector((x*.8+.03,-.10,.15+r.uniform(-.02,.03))),a+Vector((x*1.1+.075,-.02,.19+r.uniform(-.03,.03)))],.05,hm,(.9,1.1,.8,.08))
    s.tuft(hm,24,.034,.13,5,(.5,.98),.75,(.25,.15)); [lock(H,[(x*s.ring(.35)[0]*1.02,-.05,h*.38),(x*s.ring(.2)[0]*1.09,-.055,h*.12),(x*s.ring(0)[0]*1.03,-.06,-h*.12)],.02,hm,(1,.9,.2)) for x in(-1,1)]
    s.glasses('#1c1f28',.098); T=s.T; ch=s.R[2]; hd=M('#5b43c4',.9,0,0,0,.35); tube([(-.1,-.06,T*.86),(-.115,.05,T*.93),(0,.115,T*.97),(.115,.05,T*.93),(.1,-.06,T*.86),(.045,-.125,T*.76),(-.045,-.125,T*.76)],.04,hd,B,cyc=True); ball(.1,hd,B,(0,.12,T*.86),(1.2,.6,1.1)); [tube([(x*.045,-.13,T*.74),(x*.055,-ch*s.sy-.02,T*.58),(x*.052,-ch*s.sy-.022,T*.46)],.0075,M('#ffffff',.6),B) for x in(-1,1)]
    P=[(-.085,-.055),(.085,-.055),(.115,.04),(.07,.06),(-.07,.06),(-.115,.04)]; me=side(extr_me([smoothpoly(P,3)],.02,.007,2)); warp(me,lambda x,y,z:(x,y-s.sy*math.sqrt(max(.001,.172**2-x*x)),z)); obj(me,M('#4c37aa',.9,0,0,0,.35),B,(0,0,T*.26))
    e=empty(B,(.0,-ch*s.sy-.012,T*.55)); 
    me=side(extr_me([[(-.05,-.022),(-.028,-.022),(-.016,-.006),(.016,-.006),(.028,-.022),(.05,-.022),(.042,.024),(-.042,.024)]],.008)); obj(me,M('#ffd23a',.5),e)
def b_slick(s):
    H,B=s.H,s.body; hm=M('#2a1a14',.42,0,.25); h=s.hs[2]; s.shell(1.045,s.scalp(.70,.2,-.45),hm,.022); r=random.Random(2)
    for i in range(8): x=lerp(-.125,.125,i/7); a=Vector((x,-s.hs[1]*.55,h*.76)); lock(H,[a,a+Vector((x*.2,-.11,.045)),a+Vector((x*.1,-.08,.115)),a+Vector((x*-.1,.06,.115)),a+Vector((x*.1,.2,.03))],.06,hm,(.9,1.2,1.15,.9,.15))
    [lock(H,[(x*s.ring(.4)[0]*1.03,-.03,h*.42),(x*s.ring(.1)[0]*1.08,-.05,h*.05),(x*s.ring(-.2)[0]*1.03,-.07,-h*.25)],.024,hm,(1,1,.5)) for x in(-1,1)]
    s.sunglasses(); T=s.T; hp,wa,ch,sh=s.R; lt=M('#231a1e',.3,0,.55,bump=(50,.12,.1)); partial([(hp*1.1,-.02),(hp*1.12,.04),(wa*1.13,T*.4),(ch*1.12,T*.68),(sh*1.1,T*.89)],.5,2*PI-.5,lt,B,.022,sy=s.sy)
    for x in(-1,1): P=[(0,0),(.09,.04),(.075,-.09),(.02,-.13)]; me=side(extr_me([[(x*a,b) for a,b in smoothpoly(P,4)]],.02,.006,2)); obj(me,lt,B,(x*.062,-.135*s.sy-.01,T*.86),(-.45,0,x*.4)); 
    [ball(.011,M('#d8dde2',.15,1),B,(x*.105,-ch*s.sy*1.02,T*.6),(1,.6,1)) for x in(-1,1)]; tube([(-.08,-.06,T*.93),(-.05,-ch*s.sy*.98,T*.78),(0,-ch*s.sy*1.06,T*.71),(.05,-ch*s.sy*.98,T*.78),(.08,-.06,T*.93)],.0085,M('#e8b53a',.12,1),B); ball(.022,M('#e8b53a',.12,1),B,(0,-ch*s.sy*1.08,T*.68),(1,.35,1))
def b_granny(s):
    H,B=s.H,s.body; hm=M('#cfc4ea',.55,0,.15,0,.3); h=s.hs[2]; s.shell(1.06,s.scalp(.62,.05,-.5),hm,.03); r=random.Random(1)
    for i in range(9): a=lerp(-1.25,1.25,i/8); w,d=s.ring(.62); p=(w*1.02*sin(a),-d*1.02*cos(a),h*.66+.02*cos(a)); g=empty(H,p,(0,0,a)); [tube([(q*cos(k*.9)*.6-.0,-.012*k*.3,q*sin(k*.9)) for k,q in enumerate((.046,.044,.04,.034,.027,.02,.012))],.02,hm,g,res=5)]
    ball(.125,hm,H,(0,.05,h*1.18),(1.1,1,.85)); [tube([(.115*cos(a)*q,.05+.1*sin(a)*q,h*1.18+z) for a in[k*2*PI/10 for k in range(10)]],.026,hm,H,cyc=True) for q,z in((1.05,-.04),(.98,.03),(.6,.085))]
    for x in(-1,1): g=empty(H,(0,.05,h*1.2),(.35,x*.95,0)); cyl(.0085,.44,M('#e8a33a' if x>0 else '#d9536f',.35),g,(0,0,-.22),bev=.003,seg=16); ball(.022,M('#e8a33a' if x>0 else '#d9536f',.35),g,(0,0,.23))
    s.glasses('#d6336c',.105); T=s.T; hp,wa,ch,sh=s.R; shw=M('#e98bb0',.95,0,0,0,.7,bump=(55,.9,.12)); lathe([(sh*.62,T*1.0),(sh*1.15,T*.9),(ch*1.24,T*.66),(ch*1.3,T*.5),(ch*1.22,T*.5),(ch*1.1,T*.66)],shw,B,ang=180).scale=(1,s.sy*1.02,1); [lock(B,[(ch*1.27*sin(a),-ch*1.27*s.sy*cos(a),T*.51),(ch*1.3*sin(a),-ch*1.3*s.sy*cos(a),T*.42)],.012,shw,(1,.6)) for a in[k*2*PI/26 for k in range(26)]]
    [ball(.0165,M('#fff8ec',.15,0,1),B,(.098*sin(a),-.1*cos(a)-.02,T*.955-.028*cos(a))) for a in[lerp(-1.9,1.9,k/14) for k in range(15)]]; [ball(.013,M('#fff8ec',.15,0,1),H,(x*(s.ring(-.3)[0]+.022),.0,-.075)) for x in(-1,1)]
def b_winner(s):
    H,B=s.H,s.body; hm=M('#4a2917',.6,0,.1); h=s.hs[2]; hat(s,'#2f6fd0'); r=random.Random(8); mz=s.mz
    s.shell(1.035,lambda x,y,z:(z<h*.56 and y>-.02 and z>-h*.72),hm,.022,edge=14)
    def keep(x,y,z): return y<.06 and z<max(-h*.24,-h*.24+(abs(x)-.13)*2.2) and not((x/.088)**2+((z-mz-.0)/.055)**2<1 and y<0)
    s.shell(1.03,keep,hm,.03,it=2,edge=14)
    for i in range(26): a=lerp(-1.5,1.5,i/25)+r.uniform(-.04,.04); zz=-.62+r.uniform(-.1,.12)-.22*cos(a); w,d=s.ring(max(-.9,zz)); p=Vector((w*1.03*sin(a),-d*1.03*cos(a),zz*h)); o=Vector((sin(a),-cos(a),0)); lock(H,[p,p+o*.022+Vector((0,0,-.045)),p+o*.008+Vector((0,0,-.1))],.03,hm,(.8,1,.12))
    for x in(-1,1): lock(H,[s.on(x*.004,mz+.062,.02),s.on(x*.05,mz+.062,.036),s.on(x*.098,mz+.034,.03),s.on(x*.128,mz+.046,.03)],.03,hm,(.95,1.1,.8,.12))
    T=s.T; hp,wa,ch,sh=s.R; br=M('#8a4f28',.6)
    for x in(-1,1): tube([(x*.075,-hp*s.sy*1.02,.03),(x*.085,-wa*s.sy*1.06,T*.4),(x*.09,-ch*s.sy*1.03,T*.68),(x*.1,-.03,T*.93),(x*.08,ch*s.sy,T*.6),(x*.04,hp*s.sy,.03)],.0145,br,B); rbox((.036,.014,.03),.006,M('#d8b45a',.2,1),B,(x*.077,-hp*s.sy*1.06-.012,.06))
    for x in(-1,1): P=[(0,0),(.085,.012),(.075,-.06),(.012,-.075)]; obj(side(extr_me([[(x*a,b) for a,b in P]],.016,.005,2)),s.cl,B,(x*.006,-.115*s.sy-.012,T*.945),(-.55,0,x*.3))
def b_curly(s):
    H,B=s.H,s.body; hm=M('#1d1216',.75,0,0,0,.5,bump=(34,1,.25)); h=s.hs[2]; r=random.Random(7); s.shell(1.05,s.scalp(.62,.1,-.6),hm,.04)
    for k in range(150):
        z=r.uniform(-.62,1); a=r.uniform(0,2*PI); q=math.sqrt(1-z*z); y=q*sin(a)
        if y<-.28 and z<.42+.3*abs(q*cos(a)): continue
        ball(r.uniform(.05,.074),hm,H,(q*cos(a)*.335,y*.31+.035,z*.31+.075),(1,1,1),(0,0,0),16,11)
    gd=M('#f0b93c',.14,1); [tube([(x*(s.ring(-.2)[0]+.03),.012+.048*cos(a),-.115+.052*sin(a)) for a in[k*2*PI/14 for k in range(14)]],.0085,gd,H,cyc=True) for x in(-1,1)]
    T=s.T; lathe([(.062,T*.94),(.09,T*.93),(.094,T*1.03),(.085,T*1.09),(.066,T*1.09)],s.cl,B,ang=180); [ball(.019,M(('#e8432f','#2aa39a')[k%2],.3,0,.6),B,(.115*sin(a),-.122*cos(a)-.012,T*.82-.035*cos(a))) for k,a in enumerate([lerp(-1.2,1.2,k/8) for k in range(9)])]
def b_ginger(s):
    H,B=s.H,s.body; hm=M('#d2551e',.4,0,.35); h=s.hs[2]; s.shell(1.06,s.scalp(.64,.05,-.9),hm,.035); r=random.Random(9)
    for i in range(30): a=lerp(-.02*PI,1.02*PI,i/29); w,d=s.ring(.35); p=Vector((w*1.08*cos(a),d*1.08*sin(a),h*.35)); o=Vector((cos(a),sin(a),0)); L=.44+r.uniform(-.05,.05); lock(H,[p,p+o*.045+Vector((0,0,-L*.35)),p+o*.02+Vector((r.uniform(-.02,.02),0,-L*.7)),p+o*.07+Vector((r.uniform(-.03,.03),0,-L))],.042,hm,(1,1.1,1,.15))
    for i in range(9): x=lerp(.1,-.16,i/8); a=Vector((.075,-s.hs[1]*.4,h*.9)); e=Vector((x*1.35,-s.hs[1]*.92+abs(x)*.45,h*.55-abs(x)*.25)); lock(H,[a,(a+e)/2+Vector((0,-.05,.035)),e,e+Vector((-.02 if x<0 else .03,.0,-.07))],.034,hm,(.8,1.1,.9,.1))
    T=s.T; lathe([(.07,T*.96),(.095,T*.95),(.1,T*1.0),(.08,T*1.03),(.062,T*1.02)],s.cl,B,ang=180); [ball(.02,M('#fff1d0',.7),B,(.0,-s.R[2]*s.sy*1.0-.002,T*z),(1,.4,1)) for z in(.3,.45,.6,.75)]
def b_boy(s):
    H,B=s.H,s.body; hm=M('#eab13c',.45,0,.25); h=s.hs[2]; s.shell(1.05,s.scalp(.66,.22,-.3),hm,.025); s.tuft(hm,46,.036,.12,11,(.42,1),1.0,(.05,.12)); r=random.Random(2)
    for i in range(7): x=lerp(-.12,.12,i/6); a=s.on(x,h*.7,.01); lock(H,[a,(a[0]+.01,a[1]-.05,a[2]+.03),(a[0]+.03,a[1]-.075,a[2]-.03)],.032,hm,(.8,1.1,.1))
    pack(s,'#2b6fd6','#ffcf24',1.15)
def b_girl(s):
    H,B=s.H,s.body; hm=M('#1b1114',.7,0,0,0,.4,bump=(36,1,.2)); h=s.hs[2]; s.shell(1.045,s.scalp(.68,.1,-.55),hm,.022); r=random.Random(5)
    for x in(-1,1):
        c=Vector((x*.185,.05,h*.98)); 
        for k in range(34): z=r.uniform(-1,1); a=r.uniform(0,2*PI); q=math.sqrt(1-z*z); ball(.04,hm,H,c+Vector((q*cos(a),q*sin(a),z))*.078,(1,1,1),(0,0,0),14,10)
        ball(.08,hm,H,c); lathe([(.05,-.014),(.066,-.014),(.066,.014),(.05,.014)],M('#ff4f7b',.4,0,.5),H,(x*.135,.035,h*.83),(0,x*.75,0),28,180)
    T=s.T; hp,wa,ch,sh=s.R; pk=M('#ff7aa8',.8,0,0,0,.3); partial([(hp*1.55,-.15),(hp*1.3,-.05),(hp*1.05,.05),(wa*1.06,T*.38)],0,2*PI,pk,B,.014,sy=s.sy); P=[(-.075,0),(.075,0),(.065,.15),(-.065,.15)]; me=side(extr_me([P],.016,.006,2)); warp(me,lambda x,y,z:(x,y-s.sy*math.sqrt(max(.001,(ch*1.05)**2-x*x)),z)); obj(me,pk,B,(0,0,T*.38)); [ball(.014,M('#ffe07a',.3,0,.5),B,(x*.05,-ch*s.sy-.018,T*.38+.13),(1,.5,1)) for x in(-1,1)]; [tube([(x*.055,-ch*s.sy,T*.66),(x*.08,-.03,T*.93),(x*.05,ch*s.sy,T*.6)],.014,pk,B) for x in(-1,1)]
    pack(s,'#8a4fd0','#ff9ac0',1.0)
def pack(s,c,c2,k):
    B=s.body; T=s.T; m=M(c,.75,0,0,0,.2); m2=M(c2,.7); y=s.R[2]*s.sy+.085*k; rbox((.3*k,.17*k,.36*k),.07,m,B,(0,y,T*.52),seg=6); rbox((.22*k,.07*k,.16*k),.03,m2,B,(0,y+.095*k,T*.4),seg=5); tube([(-.035,y,T*.52+.18*k),(0,y,T*.52+.225*k),(.035,y,T*.52+.18*k)],.011,m,B); rbox((.23*k,.015,.012),.004,M('#f0f0f0',.3,1),B,(0,y+.085*k,T*.7),seg=2)
    [tube([(x*.095,y-.07,T*.92),(x*.1,-.03,T*.97),(x*.11,-s.R[2]*s.sy*.94-.012,T*.72),(x*.125,-s.R[1]*s.sy*.7-.012,T*.35),(x*.12,y-.07,T*.2)],.0185,m,B) for x in(-1,1)]
def b_worker(s):
    H,B=s.H,s.body; hm=M('#efc65a',.42,0,.3); h=s.hs[2]; hv=M('#ffd21a',.22,0,1); s.shell(1.05,s.scalp(.6,.0,-.6),hm,.025); s.shell(1.13,lambda x,y,z:z>h*.5,hv,.022); w,d=s.ring(.52); lathe([(w*1.12,h*.5),(w*1.36,h*.47),(w*1.37,h*.5),(w*1.16,h*.56)],hv,H,ang=180).scale=(1,d/w*1.05,1); [rbox((.03,.34,.035),.014,hv,H,(x*.06,-.0,h*1.145-.012*abs(x)),seg=3) for x in(-1,0,1)]
    P=[Vector((.1,.17,-.02)),Vector((.17,.12,-.17)),Vector((.2,-.01,-.3)),Vector((.2,-.1,-.42))]
    for k in range(7): u=k/6*2.999; j=int(u); c=P[j].lerp(P[j+1],u-j); ball(.052-.004*k,hm,H,c+Vector((.016*(-1)**k,0,0)),(1.1,.85,.95))
    ball(.03,M('#e8432f',.5),H,P[3]+Vector((0,0,-.03))); lock(H,[P[3]+Vector((0,0,-.03)),P[3]+Vector((0,0,-.1))],.032,hm,(.9,.3)); T=s.T; hp,wa,ch,sh=s.R; o=M('#ff6a13',.75,0,0,0,.2); re=M('#eef3f6',.22,.2,0,.25); pr=[(hp*1.1,-.03),(hp*1.12,.04),(wa*1.14,T*.4),(ch*1.13,T*.68),(sh*1.08,T*.9)]; partial(pr,.18,2*PI-.18,o,B,.018,sy=s.sy)
    for z0,z1,r0 in((T*.12,T*.24,hp*1.12),(T*.44,T*.55,wa*1.15)): partial([(r0*1.035,z0),(r0*1.035+(.005),z1)],.18,2*PI-.18,re,B,.012,sy=s.sy)
    [tube([(x*.07,-ch*s.sy*1.1,T*.55),(x*.085,-ch*s.sy*1.12,T*.7),(x*.1,-.03,T*.96),(x*.09,ch*s.sy*1.05,T*.6)],.017,re,B) for x in(-1,1)]
def b_singh(s):
    H,B=s.H,s.body; tq=M('#1c8f8a',.8,0,0,0,.35); h=s.hs[2]; hm=M('#17131a',.6,0,.1); s.shell(1.05,lambda x,y,z:z>h*.42-(.35*h if y>0 else 0),tq,.03)
    for k in range(6):
        z=h*(.46+.13*k); w,d=s.ring(min(.97,.46+.12*k)); q=1.22-.01*k; tube([(w*q*cos(a),d*q*sin(a),z+.055*sin(a+PI/2+(k%2)*PI)*(.7)) for a in[j*2*PI/14 for j in range(14)]],.036,tq,H,cyc=True,res=5)
    ball(.07,tq,H,(0,0,h*1.17),(1.6,1.5,.7)); s.shell(1.03,lambda x,y,z:y<.08 and z<max(-h*.24,-h*.24+(abs(x)-.13)*2.2) and not((x/.085)**2+((z-s.mz)/.05)**2<1 and y<0),hm,.035,it=2); r=random.Random(4)
    for i in range(30): a=lerp(-1.4,1.4,i/29); zz=-.68+r.uniform(-.1,.1)-.2*cos(a); w,d=s.ring(max(-.9,zz)); p=Vector((w*1.03*sin(a),-d*1.03*cos(a),zz*h)); o=Vector((sin(a),-cos(a),0)); lock(H,[p,p+o*.03+Vector((0,0,-.05)),p+o*.0+Vector((0,0,-.13))],.032,hm,(.8,1,.1))
    for x in(-1,1): lock(H,[s.on(x*.004,s.mz+.06,.02),s.on(x*.05,s.mz+.06,.036),s.on(x*.1,s.mz+.04,.03),s.on(x*.13,s.mz+.075,.03)],.026,hm,(.95,1.1,.8,.12))
CAST=dict(
 hero=lambda:Person('#f6cba6',(.225,.225,.24),2.15,.08,0,.082,.1,-.0,'#2f8f5b','button',('#b84e24',.02),cheek='#ef8d77',freck=True,T=.5,hip=.165,waist=.165,chest=.17,sh=.14,top='#167f78',arm=.056,legL=.42,leg=.068,pants='#5a4632',shoe='#6e3820',sole='#3a2014',boots=True,scale=.92,build=b_hero,tooth=True),
 kevin=lambda:Person('#f2c39c',(.19,.2,.285),2.15,.0,.08,.07,.094,.04,'#4a6fa8','long',('#5e3218',.017),cheek=None,ear=1.15,T=.6,hip=.135,waist=.135,chest=.155,sh=.14,top='#5b43c4',arm=.044,legL=.66,leg=.052,pants='#2c3553',shoe='#ffc61a',headup=.05,neck=.045,scale=.98,build=b_kevin),
 slick=lambda:Person('#e3a679',(.215,.225,.27),2.75,.16,-.04,.066,.092,.045,'#3a2a20','wide',('#17141c',.022),T=.6,hip=.165,waist=.18,chest=.235,sh=.205,top='#f4f4f0',sleeve='#231a1e',arm=.064,legL=.56,leg=.068,pants='#232a40',shoe='#1c1a20',sole='#d8d8d8',neck=.082,scale=1.0,mouthw=1.12,build=b_slick),
 granny=lambda:Person('#f3cdb2',(.215,.215,.225),2.2,.2,-.06,.07,.092,.02,'#6a8fc0','button',('#b9aee0',.012),lash=True,lips='#d4476a',cheek='#f09aa0',T=.44,hip=.23,waist=.235,chest=.205,sh=.13,sy=.92,top='#7a4fc0',arm=.055,legL=.3,leg=.062,pants='#5a3a8a',shoe='#d6336c',scale=.95,build=b_granny),
 winner=lambda:Person('#d99a6c',(.235,.235,.255),2.45,.1,0,.064,.09,.045,'#5a3a22','wide',('#4a2917',.026),T=.56,hip=.235,waist=.265,chest=.235,sh=.18,sy=.95,topm=plaid('#d8432f','#7a1c1c','#ffe2a8'),arm=.066,legL=.44,leg=.078,pants='#3f5c8c',shoe='#a5652f',sole='#ead8b8',neck=.08,scale=1.0,build=b_winner),
 curly=lambda:Person('#8a5232',(.2,.21,.245),2.1,-.03,.05,.078,.095,.02,'#4a2a18','button',('#1d1216',.014),lash=True,lips='#c2284a',T=.52,hip=.175,waist=.13,chest=.155,sh=.135,top='#ffb81f',arm=.042,legL=.58,leg=.058,pants='#b8324a',shoe='#2a2433',headup=.02,neck=.048,scale=.96,build=b_curly),
 ginger=lambda:Person('#fbd6bd',(.2,.21,.25),2.1,-.02,.03,.08,.096,.02,'#3f8f5a','point',('#b5481a',.014),lash=True,lips='#d8566a',cheek='#f59a8a',freck=True,T=.52,hip=.18,waist=.135,chest=.155,sh=.135,top='#2f8f6a',arm=.042,legL=.58,leg=.058,pants='#33405f',shoe='#c9582a',neck=.046,scale=.96,build=b_ginger),
 boy=lambda:Person('#f8cfa8',(.215,.215,.225),2.2,.08,0,.08,.098,-.0,'#3f86c9','button',('#c98a26',.015),cheek='#f49a80',freck=True,ear=1.25,T=.4,hip=.14,waist=.145,chest=.14,sh=.115,topm=stripes('#e8432f','#fff4e0',14),arm=.043,legL=.34,leg=.06,pants='#2f5fa8',shorts=True,shoe='#e8432f',neck=.045,scale=.88,build=b_boy,tooth=True),
 girl=lambda:Person('#7d482c',(.205,.21,.22),2.15,.06,0,.084,.098,-.0,'#3a2014','button',('#1b1114',.013),lash=True,T=.38,hip=.13,waist=.135,chest=.135,sh=.11,topm=stripes('#fff4e0','#ffc83a',15),arm=.04,legL=.32,leg=.045,pants='#6fc7d8',shoe='#ffc61a',neck=.042,scale=.86,build=b_girl),
 worker=lambda:Person('#f4c7a2',(.205,.215,.25),2.25,.05,0,.074,.095,.02,'#3f7fc0','point',('#c99a34',.016),cheek='#f0937c',T=.56,hip=.18,waist=.165,chest=.18,sh=.16,top='#2b3f73',arm=.052,legL=.54,leg=.068,pants='#2b3f73',shoe='#8a5a2c',sole='#3a2414',boots=True,neck=.055,scale=.98,build=b_worker),
 singh=lambda:Person('#b87a4c',(.215,.22,.25),2.3,.04,0,.07,.093,.03,'#3a2416','wide',('#17131a',.021),T=.56,hip=.19,waist=.19,chest=.2,sh=.17,top='#f2efe6',arm=.055,legL=.52,leg=.068,pants='#4a4a58',shoe='#3a2a22',neck=.066,scale=1.0,build=b_singh))
