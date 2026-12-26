from lib import *
import look
def leafblob(seed,blobs,n=2600,cols=('#5fae3c','#7cc64a','#4a9434'),size=.13):
    r=random.Random(seed); o=[]
    e=empty()
    bm=[bmesh.new() for _ in cols]
    for k in range(n):
        x,y,z,R=blobs[r.randrange(len(blobs))]; a=r.uniform(0,2*PI); c=r.uniform(-.75,1); q=math.sqrt(1-c*c); d=Vector((q*cos(a),q*sin(a),c)); p=Vector((x,y,z))+d*R*r.uniform(.86,1.06); b=bm[r.randrange(len(cols))]
        n2=(d+Vector((r.uniform(-.6,.6),r.uniform(-.6,.6),r.uniform(-.3,.7)))).normalized(); m=n2.to_track_quat('Z','Y').to_matrix(); s=size*r.uniform(.7,1.25); an=r.uniform(0,6)
        P=[(-1,0,0),(-.35,.42,.12),(.5,.36,.06),(1,0,-.1),(.5,-.36,.06),(-.35,-.42,.12)]; vs=[b.verts.new(p+m@(Matrix.Rotation(an,3,'Z')@(Vector(v)*s))) for v in P]; b.faces.new(vs)
    for b,c in zip(bm,cols): obj(bm2(b,180),M(c,.55,0,0,0,.15),e)
    for x,y,z,R in blobs: ball(R*.9,M('#2f6b26',.95),e,(x,y,z),(1,1,1),(0,0,0),20,14)
    return e
def tree(h=5.2,seed=1,parent=None,loc=(0,0,0)):
    r=random.Random(seed); e=empty(parent,loc); bk=M('#7a5236',.9,bump=(9,.7,.25)); t=h*.42
    lathe([(.24,0),(.17,.18),(.135,t*.5),(.12,t),(.05,t+.9)],bk,e,seg=20,ang=180)
    for a in(.4,2.6,4.6): tube([(0,0,t*.85),(.45*cos(a),.45*sin(a),t+.35),(.8*cos(a),.8*sin(a),t+1)],.06,bk,e)
    b=[(0,0,h*.72,h*.24)]+[(h*.17*cos(a)*r.uniform(.85,1.1),h*.17*sin(a),h*r.uniform(.56,.68),h*r.uniform(.15,.19)) for a in[k*2*PI/5+seed for k in range(5)]]+[(h*.06,h*.03,h*.87,h*.15)]
    q=leafblob(seed,b,3400); q.parent=e; cyl(.75,.05,M('#5a4636',.95,bump=(30,.6,.2)),e,(0,0,.0)); lathe([(.75,0),(.82,0),(.82,.09),(.75,.09)],M('#b9b3a8',.8),e); return e
def bush(seed=1,w=1.4,parent=None,loc=(0,0,0),flowers=None):
    r=random.Random(seed); q=leafblob(seed,[(r.uniform(-w/2,w/2),r.uniform(-.2,.2),.32,.33) for _ in range(5)],900,size=.085); q.parent=parent; q.location=loc
    if flowers:
        for k in range(16): a=r.uniform(0,PI*2); ball(.045,M(flowers,.6),q,(r.uniform(-w/2,w/2),-.34+r.uniform(0,.15),r.uniform(.25,.62)),(1,1,.8),(0,0,0),12,8)
    return q
WIN=lambda lit=False:M('#8fc3df',.06,.35,1) if not lit else M('#ffd98a',.2,0,1,2.2)
def window(w,h,parent,loc,frame='#ffffff',bars=(1,1),sill=True,arch=False,box=None):
    e=empty(parent,loc); fm=M(frame,.5); g=rbox((w,.05,h),.0,WIN(),e,(0,.03,0)); g['win']=1; f=.075
    for x in(-1,1): rbox((f,.14,h+f*2),.018,fm,e,(x*(w/2+f/2),0,0),seg=2)
    for z in(-1,1): rbox((w+f*2,.14,f),.018,fm,e,(0,0,z*(h/2+f/2)),seg=2)
    for k in range(bars[0]): rbox((.045,.08,h),.01,fm,e,(w*((k+1)/(bars[0]+1)-.5),-.0,0),seg=2)
    for k in range(bars[1]): rbox((w,.08,.045),.01,fm,e,(0,-.0,h*((k+1)/(bars[1]+1)-.5)),seg=2)
    if sill: rbox((w+.36,.26,.08),.02,M('#e4ded2',.7),e,(0,-.07,-h/2-.13),seg=2)
    if box:
        rbox((w+.1,.24,.2),.03,M('#7a4a2e',.7),e,(0,-.17,-h/2+.02),seg=2); r=random.Random(int(loc[0]*97+loc[2]*13)); 
        for k in range(12): ball(.065,M(('#4f9a3c',box)[k%2],.7),e,(r.uniform(-w/2,w/2),-.2+r.uniform(-.05,.05),-h/2+.16+r.uniform(0,.08)),(1,1,1),(0,0,0),12,8)
    return e
def roofhip(w,d,h,mat,parent,loc,ridge=.55,over=.3):
    W,D=w/2+over,d/2+over; r=W*ridge; bm=bmesh.new(); v=[bm.verts.new(p) for p in((-W,-D,0),(W,-D,0),(W,D,0),(-W,D,0),(-r,0,h),(r,0,h),(-W,-D,-.12),(W,-D,-.12),(W,D,-.12),(-W,D,-.12))]
    for f in((0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(0,6,7,1),(1,7,8,2),(2,8,9,3),(3,9,6,0),(9,8,7,6)): bm.faces.new([v[i] for i in f])
    o=obj(bm2(bm),mat,parent,loc); return o
def tiles(c):   # clay roof rows via wave bump
    k='tiles'+c
    if k in bpy.data.materials: return bpy.data.materials[k]
    m=bpy.data.materials.new(k); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(c),1); b.inputs['Roughness'].default_value=.7
    tc=nt.nodes.new('ShaderNodeTexCoord'); bk=nt.nodes.new('ShaderNodeTexBrick'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(PI/2,0,0); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],bk.inputs['Vector']); I=bk.inputs; I['Scale'].default_value=1; I['Brick Width'].default_value=.34; I['Row Height'].default_value=.2; I['Mortar Size'].default_value=.018; I['Mortar Smooth'].default_value=.6; a=lin(c); I['Color1'].default_value=(*a,1); I['Color2'].default_value=(*[x*.78 for x in a],1); I['Mortar'].default_value=(*[x*.35 for x in a],1); nt.links.new(bk.outputs[0],b.inputs['Base Color']); bp=nt.nodes.new('ShaderNodeBump'); bp.invert=True; bp.inputs['Distance'].default_value=.05; nt.links.new(bk.outputs[1],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); return m
def bricks(c,mortar='#e6dccb',w=.42,h=.14,rot=(PI/2,0,0),name='br'):
    k=name+c
    if k in bpy.data.materials: return bpy.data.materials[k]
    m=tiles(c).copy(); m.name=k; n=[x for x in m.node_tree.nodes if x.type=='TEX_BRICK'][0].inputs; n['Brick Width'].default_value=w; n['Row Height'].default_value=h; n['Mortar Size'].default_value=.012; n['Mortar'].default_value=(*lin(mortar),1); mp=[x for x in m.node_tree.nodes if x.type=='MAPPING'][0]; mp.inputs['Rotation'].default_value=rot; return m
def school(loc=(0,13,0)):
    R=empty(None,loc); wl=bricks('#e8b04a','#f3dca6'); wh=M('#fbf5e8',.6); rf=tiles('#c8402c'); st=M('#cfc6b6',.8,bump=(20,.3,.08))
    rbox((21,8,6.6),.05,wl,R,(0,4,3.6)); rbox((21.4,8.3,.7),.04,st,R,(0,4,.35)); rbox((21.5,8.5,.28),.05,wh,R,(0,4,6.95)); rbox((21.2,8.15,.2),.04,wh,R,(0,4,3.72)); roofhip(21,8,2.6,rf,R,(0,4,7.15),.72,.55)
    rbox((5.2,1.6,8.4),.05,wl,R,(0,-.2,4.2)); rbox((5.5,1.9,.25),.05,wh,R,(0,-.2,8.4))   # central bay
    g=extr([[(-3.0,0),(3.0,0),(0,1.75)]],1.9,rf,R,(0,-.2,8.52),(PI/2,0,0),bev=.03); extr([[(-2.3,.12),(2.3,.12),(0,1.42)]],.1,wh,R,(0,-1.17,8.55),(PI/2,0,0),bev=.02)
    for x in(-1,1):
        for i in range(3):
            for z in(2.25,5.3): window(1.45,1.75,R,(x*(4.1+i*2.45),-.04,z),bars=(1,2),box='#e8506a' if z<3 else None)
    for x in(-1.55,0,1.55): window(1.05,1.55,R,(x,-1.04,6.95-.0),bars=(1,1),sill=False) if False else None
    ck=empty(R,(0,-1.05,7.1)); lathe([(0,0),(.74,0),(.8,.03),(.8,.1),(.72,.12),(.7,.07),(0,.07)],M('#c99a35',.25,1),ck,(0,0,0),(PI/2,0,0),64); cyl(.7,.075,M('#ffffff',.35),ck,(0,.0,0),(PI/2,0,0),0); 
    for k in range(12): a=k*PI/6; rbox((.035 if k%3 else .055,.02,.12 if k%3 else .17),.004,M('#22242c',.5),ck,(.56*sin(a),-.085,.56*cos(a)),(0,a,0),2)
    rbox((.06,.025,.36),.015,M('#22242c',.5),ck,(.13,-.1,.1),(0,.9,0),2); rbox((.045,.025,.5),.015,M('#22242c',.5),ck,(-.06,-.115,.2),(0,-.3,0),2)
    rbox((4.5,.16,.92),.08,M('#1f5fb4',.35,0,.7),R,(0,-1.12,5.45)); rbox((4.62,.1,1.04),.1,wh,R,(0,-1.07,5.45)); text('SCHOOL',.78,.08,M('#fff6d8',.35),R,(0,-1.24,5.44))
    # entrance
    rbox((3.6,.35,3.5),.05,wh,R,(0,-1.0,2.3)); rbox((3.0,.2,3.0),.02,M('#a8301f',.4,0,.4),R,(0,-1.16,2.1))
    for x in(-1,1): rbox((1.32,.1,2.7),.03,M('#c23a26',.35,0,.6),R,(x*.7,-1.25,2.02)); rbox((.8,.06,1.05),.03,WIN(),R,(x*.7,-1.29,2.55),seg=3); rbox((.8,.05,.5),.03,M('#9c2c1c',.4),R,(x*.7,-1.29,1.25),seg=3); capsule(.025,.35,chrome(),R,(x*.14,-1.36,1.7))
    for k in range(4): rbox((4.2+.55*(3-k),1.0+.36*(3-k),.16),.02,st,R,(0,-1.5-.18*(3-k),.08+.16*k),seg=2)
    for x in(-2.35,2.35): lathe([(.13,0),(.13,.1),(.09,.16),(.09,2.2),(.13,2.26),(.13,2.36)],wh,R,(x,-2.0,.6),seg=24); 
    rbox((5.3,1.5,.16),.05,wh,R,(0,-1.6,3.95)); roofhip(5.3,1.5,.55,rf,R,(0,-1.6,4.08),.75,.12)
    # flag
    fp=empty(R,(7.6,-3.6,0)); cyl(.055,8.2,M('#f4f4f4',.35),fp); ball(.12,M('#d9a93a',.2,1),fp,(0,0,8.25)); F=[]
    fl=empty(fp,(.05,0,7.2)); 
    bmx=bmesh.new(); NX,NZ=32,16; g=[[bmx.verts.new((i/NX*2.2,0,j/NZ*1.35)) for j in range(NZ+1)] for i in range(NX+1)]
    for i in range(NX):
        for j in range(NZ): f=bmx.faces.new((g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1])); x,z=(i+.5)/NX,(j+.5)/NZ; f.material_index=1 if(.31<x<.44 or .4<z<.6) else 0
    fo=obj(bm2(bmx,180),None,fl); fo.data.materials.append(M('#1f6ab8',.8)); fo.data.materials.append(M('#ffd02a',.8)); R['x']=1
    base=[v.co.copy() for v in fo.data.vertices]
    def flag(t):
        for v,c in zip(fo.data.vertices,base): k=c.x/2.2; v.co=(c.x,.2*k*sin(c.x*3.2-t*5),c.z+.05*k*sin(c.x*2-t*4))
        fo.data.update()
    return R,flag
def fence(x0,x1,y,parent=None):
    e=empty(parent); w=M('#ffffff',.55); n=int(abs(x1-x0)/.26)
    for z in(.32,.78): rbox((x1-x0,.05,.09),.015,w,e,((x0+x1)/2,y+.04,z),seg=2)
    P=extr_me([[(-.075,0),(.075,0),(.075,.95),(0,1.06),(-.075,.95)]],.035,.008,2); side(P); P.materials.append(w)
    for k in range(n+1): link(bpy.data.objects.new('p',P),e,(lerp(x0,x1,k/n),y,.06))
    return e
def house(x,y,w,h,col,floors=4,roof='#5a6470',shop=None,seed=1,cols=3,gable=False,parent=None,d=8):
    r=random.Random(seed); R=empty(parent,(x,y,0)); wl=M(col,.85,bump=(14,.25,.05)); wh=M('#f7f1e4',.65); rf=tiles(roof)
    rbox((w,d,h),.05,wl,R,(0,d/2,h/2)); rbox((w+.12,d+.1,.55),.03,M('#a79f93',.8,bump=(16,.4,.1)),R,(0,d/2,.27)); rbox((w+.5,d+.45,.24),.06,wh,R,(0,d/2,h)); 
    for s in(-1,1): 
        for k in range(int(h/.55)): rbox((.42 if k%2 else .3,.09,.42),.02,wh,R,(s*(w/2-.17),-.02,.75+k*.55),seg=2) if .75+k*.55<h-.3 else None
    if gable:
        g=[(-w/2-.1,0),(w/2+.1,0),(w/2+.1,.35),(w*.3,.45),(w*.3,1.5),(w*.16,1.65),(w*.14,2.5)]+arc(0,2.5,w*.14,0,PI,10)+[(-w*.14,2.5),(-w*.16,1.65),(-w*.3,1.5),(-w*.3,.45),(-w/2-.1,.35)]; extr([g],.4,wl,R,(0,.2,h+.1),(PI/2,0,0),bev=.03); window(.8,1,R,(0,-.05,h+1.2),bars=(1,1)); roofhip(w,d,3,rf,R,(0,d/2+.2,h+.1),.5,.1)
    else:
        roofhip(w,d,2.3,rf,R,(0,d/2,h+.12),.5,.32)
        for xx in((-w*.22,w*.22) if w>5 else(0,)): q=empty(R,(xx,1.0,h+.75)); rbox((1.1,1.6,1.2),.04,wh,q,(0,.4,.0)); window(.7,.8,q,(0,-.42,0),bars=(1,1),sill=False); roofhip(1.1,1.9,.5,rf,q,(0,.45,.6),.05,.12)
    rbox((.7,.7,1.5),.03,bricks('#a8553c'),R,(w*.3,d*.5,h+2.2)); rbox((.85,.85,.14),.03,M('#6d6a66',.8),R,(w*.3,d*.5,h+2.95))
    fh=(h-(3.3 if shop else .7))/max(1,floors-(1 if shop else 0)); z0=3.3 if shop else .7
    for f in range(floors-(1 if shop else 0)):
        for c in range(cols): window(min(1.05,w/cols*.5),fh*.6,R,((c-(cols-1)/2)*w/cols*.92,-.03,z0+fh*(f+.52)),bars=(1,1),box=('#e8506a','#ffc23a','#ffffff')[r.randrange(3)] if r.random()<.35 else None)
    if shop:
        nm,sc=shop; rbox((w-.5,.14,.62),.05,M(sc,.4,0,.5),R,(0,-.08,3.05)); text(nm,.42,.05,M('#fff6df',.4),R,(0,-.18,3.04)); rbox((w-1.9,.08,1.75),.02,WIN(),R,(.55,-.02,1.65)); 
        for k in range(4): rbox((.07,.14,1.8),.015,wh,R,(.55+(k/3-.5)*(w-1.9),-.05,1.65),seg=2)
        rbox((w-1.8,.16,.09),.02,wh,R,(.55,-.05,2.56)); rbox((w-1.8,.2,.12),.02,wh,R,(.55,-.06,.74)); rbox((.95,.1,2.25),.03,M(sc,.35,0,.6),R,(-w/2+.8,-.05,1.4)); rbox((.62,.06,1.2),.03,WIN(),R,(-w/2+.8,-.1,1.75)); ball(.04,M('#d9a93a',.2,1),R,(-w/2+1.13,-.14,1.3))
        n=max(6,int((w-1.5)/.42)); aw=empty(R,(.5,-.1,2.72),(-.42,0,0)); W=w-1.5
        for k in range(n): rbox((W/n+.002,1.15,.05),.012,M(sc if k%2 else '#fff8ea',.85),aw,((k+.5)*W/n-W/2,-.55,0),seg=2); cyl(W/n/2,.035,M(sc if k%2 else '#fff8ea',.85),aw,((k+.5)*W/n-W/2,-1.1,-.02),(PI/2,0,0),.008,20)
    return R
def lamp(x,y,parent=None):
    e=empty(parent,(x,y,0)); m=M('#1f3b36',.4,.2,.6); lathe([(.17,0),(.17,.1),(.12,.16),(.1,.7),(.075,.78),(.05,.9),(.042,3.3),(.07,3.36),(.07,3.42)],m,e,seg=24); lathe([(.09,3.42),(.17,3.8),(.17,3.84),(0,3.84)],M('#ffe9b0',.2,0,1,1.0),e,seg=6); lathe([(.22,3.84),(.22,3.88),(.08,4.05),(.03,4.15),(0,4.18)],m,e,seg=6); return e
def warnsign(x,y,parent=None):   # Swedish children-crossing triangle
    e=empty(parent,(x,y,0)); cyl(.038,2.5,M('#aeb6bd',.3,.9),e); T=lambda r:[(r*cos(PI/2+k*2*PI/3),r*sin(PI/2+k*2*PI/3)) for k in range(3)]
    def rt(r,c): 
        P=[]
        for k in range(3): a=PI/2+k*2*PI/3; P+=[((r-c*2)*cos(a)+c*cos(a+q),(r-c*2)*sin(a)+c*sin(a+q)) for q in(-1.05,-.5,0,.5,1.05)]
        return P
    extr([rt(.62,.06)],.03,M('#d8232a',.35,0,.8),e,(0,-.05,2.35),(PI/2,0,0),bev=.008); extr([rt(.47,.03)],.012,M('#ffd21f',.4,0,.6),e,(0,-.073,2.345),(PI/2,0,0)); k=M('#17171c',.5)
    for xx,s in((-.1,1.0),(.11,.8)):
        g=empty(e,(xx,-.084,2.13),(0,0,0)); g.scale=(s,1,s); ball(.042,k,g,(0,0,.33),(1,.25,1)); 
        for p in([(0,0,.28),(0,0,.14)],[(0,0,.14),(-.05,0,.06),(-.06,0,-.02)],[(0,0,.14),(.04,0,.07),(.075,0,-.01)],[(0,0,.25),(-.06,0,.19),(-.04,0,.13)],[(0,0,.25),(.06,0,.2),(.1,0,.17)]): tube([(a,0,c) for a,b,c in p],.02,k,g,kind='POLY',br=3)
    return e
class TrafficLight:
    def __init__(s,x,y,yaw=0,parent=None):
        s.root=e=empty(parent,(x,y,0),(0,0,yaw)); pm=M('#2b2f36',.35,.3,.6); lathe([(.2,0),(.2,.06),(.13,.1),(.1,.5),(.07,.56),(.065,3.0),(.09,3.02),(.09,3.06),(0,3.06)],pm,e,seg=32)
        lathe([(.105,.9),(.115,.9),(.115,1.25),(.105,1.25)],M('#ffcf24',.4),e); b=empty(e,(0,-.17,2.55)); rbox((.46,.3,1.22),.09,M('#1b1e23',.35,0,.8),b); rbox((.56,.04,1.34),.1,M('#0f1114',.5),b,(0,.1,0)); rbox((.58,.03,1.36),.1,M('#f4f4f4',.5),b,(0,.125,0)); s.l={}
        for n,z,c,d in(('red',.37,'#ff2a1f','#4a1210'),('yellow',0,'#ffb81c','#4d3a0c'),('green',-.37,'#2ef27a','#0d4024')):
            g=empty(b,(0,-.15,z)); lathe([(.135,0),(.165,0),(.165,.05),(.135,.05)],M('#0d0f12',.4),g,(0,0,0),(PI/2,0,0)); on=ball(.133,M(c,.15,0,1,5),g,(0,-.01,0),(1,.4,1)); of=ball(.133,M(d,.08,0,1),g,(0,-.01,0),(1,.4,1)); s.l[n]=(on,of)
            bm=bmesh.new(); N=26; A=[lerp(-.35,PI+.35,k/N) for k in range(N+1)]; q=[[bm.verts.new((r*cos(a),y1*(1 if y1>-.1 else .55+.45*max(0,sin(a))),r*sin(a))) for a in A] for r,y1 in((.165,-.02),(.17,-.27))]
            for k in range(N): bm.faces.new((q[0][k],q[0][k+1],q[1][k+1],q[1][k]))
            o=obj(bm2(bm,180),M('#14161a',.45),g); o.modifiers.new('s','SOLIDIFY').thickness=.014
        rbox((.13,.08,.2),.03,M('#ffcf24',.4,0,.5),e,(0,-.13,1.12)); ball(.03,M('#e8e8e8',.2,.5),e,(0,-.175,1.1),(1,.5,1)); s.set('green')
    def set(s,c):
        for n,(on,of) in s.l.items(): show(on,n==c); show(of,n!=c)
class SpeedCam:
    """Bendy-necked roadside camera: painted steel housing, glass lens with a living eye"""
    def __init__(s,parent=None):
        s.root=R=empty(parent); bl=paint('#1d5fc4'); yl=paint('#ffc61a'); dk=M('#17191f',.4,0,.5); st=M('#c9cfd6',.22,1)
        lathe([(.44,0),(.44,.07),(.38,.12),(.3,.14),(.27,.36),(.22,.42),(0,.42)],M('#3a3f49',.5,0,.3,bump=(20,.2,.05)),R); [cyl(.03,.03,st,R,(.36*cos(a),.36*sin(a),.1),seg=6) for a in[k*PI/3 for k in range(6)]]; s.base=None
        s.seg=[]; s.N=17
        for k in range(s.N): m=(yl if (k//2)%2 else bl); s.seg.append(lathe([(0,-.085),(.118,-.085),(.142,-.06),(.142,.06),(.118,.085),(0,.085)],m,R,seg=32))
        s.neck=tube([(0,0,.3),(0,0,1.2),(0,0,2.2),(0,0,3)],.105,dk,R,br=8,res=10)
        s.head=H=empty(R); s.H=H
        rbox((1.02,.74,.74),.17,bl,H,seg=7); rbox((1.06,.5,.2),.085,yl,H,(0,.04,-.32),seg=5); rbox((.86,.05,.56),.02,M('#164b9e',.4,0,.6),H,(0,.37,0)); [rbox((.5,.03,.03),.01,dk,H,(0,.4,z),seg=2) for z in(-.12,-.04,.04,.12)]
        g=empty(H,(-.0,.0,.44)); rbox((.5,.34,.2),.07,M('#e9edf2',.3,0,.7),g,seg=5); s.flashOn=rbox((.42,.03,.13),.012,M('#ffffff',.2,0,0,14),g,(0,-.17,.0),seg=3); s.flashOff=rbox((.42,.03,.13),.012,M('#dfe7ee',.1,.2,1),g,(0,-.17,.0),seg=3); show(s.flashOn,False)
        for x in(-1,1): cyl(.1,.09,yl,H,(x*.5,0,.02),(0,x*PI/2,0),.03); cyl(.045,.12,st,H,(x*.5,0,.02),(0,x*PI/2,0),.01,24)
        lathe([(.3,0),(.36,0),(.385,.03),(.385,.1),(.4,.115),(.4,.17),(.375,.19),(.345,.19),(.33,.13),(.315,.05)],dk,H,(0,-.35,.0),(PI/2,0,0),64); lathe([(.345,.186),(.372,.186),(.372,.2),(.345,.2)],st,H,(0,-.35,0),(PI/2,0,0),64)
        s.eye=E=empty(H,(0,-.37,0)); ball(.33,M('#ffffff',.2,0,.6,.35),E,(0,0,0),(1,.42,1),u=56,v=36); s.pup=P=empty(E); s.iris={}
        for n,c,c2 in(('blue','#2f9bf0','#0f56a8'),('red','#f03a2e','#8c1410'),('green','#2fcf6a','#0f7a36')):
            g=empty(P); lathe([(0,0),(.17,.0),(.175,.012),(0,.02)],M(c2,.3,0,.6),g,(0,0,0),(PI/2,0,0)); lathe([(0,.014),(.145,.012),(.15,.02),(0,.026)],M(c,.25,0,.8,.45),g,(0,0,0),(PI/2,0,0)); [rbox((.008,.006,.05),.0,M(c2,.4),g,(.105*sin(a),-.024,.105*cos(a)),(0,a,0)) for a in[k*PI/12 for k in range(24)]]; s.iris[n]=g
        ball(.078,M('#07070a',.08,0,1),P,(0,-.022,0),(1,.3,1)); ball(.032,M('#ffffff',.2,0,0,1.2),P,(-.055,-.045,.065),(1,.4,1)); ball(.015,M('#ffffff',.2,0,0,1.2),P,(.06,-.04,-.05),(1,.4,1))
        s.star=empty(E,(0,-.12,0)); q=[((.2 if k%2==0 else .092)*cos(PI/2+k*PI/5),(.2 if k%2==0 else .092)*sin(PI/2+k*PI/5)) for k in range(10)]; s.stm=extr([q],.05,M('#ffc21a',.3,0,1,.9),s.star,(0,-.0,0),(PI/2,0,0),bev=.014)
        # eyelids: two half shells that rotate over the eye
        def lid():
            bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=56,v_segments=40,radius=.338); bmesh.ops.scale(bm,vec=(1,.5,1),verts=bm.verts); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>.02],context='VERTS'); return bm2(bm,180)
        s.lm=lid(); s.lidT=obj(lid(),paint('#1650ad'),E); s.lidB=obj(lid(),paint('#1650ad'),E); s.base0=[v.co.copy() for v in s.lm.vertices]; s._l=None
        s.set()
    def lids(s,top,bot,tilt):   # keep the part of each shell above/below a (tilted) line
        k=(round(top,2),round(bot,2),round(tilt,2))
        if k==s._l: return
        s._l=k
        for o,cut,sg in((s.lidT,.34-.68*top,1),(s.lidB,-.34+.68*bot,-1)):
            for v,c in zip(o.data.vertices,s.base0):
                l=cut+(c.x*c.x*-.35 if sg>0 else c.x*c.x*.35)+c.x*tilt*(1 if sg>0 else 0); z=max(c.z,l) if sg>0 else min(c.z,l); q=1-(c.x/.338)**2-(z/.338)**2; v.co=(c.x,-.5*.338*math.sqrt(max(0,q))*(1.0),z if q>0 else math.copysign(math.sqrt(max(0,.338**2-c.x**2)),z))
            o.data.update(); o.hide_render=(top<.02 if sg>0 else bot<.02) or not s.root.get('_v',1)
    def set(s,pos=(0,0,0),head=(0,0,3.15),aim=(0,-6,1.5),mood='neutral',look=(0,0),flash=0,tilt=0,t=0,lid=None,yaw=0,pole=True,sz=1.42):
        s.root.location=pos; s.root.rotation_euler=(0,0,yaw); inv=Matrix.Translation(pos).inverted(); hd=Vector(head)-Vector(pos); a=(Vector(aim)-Vector(head)).normalized()
        q=a.to_track_quat('-Y','Z'); s.head.location=hd; s.head.rotation_euler=(q.to_matrix()@Matrix.Rotation(tilt,3,'Y')).to_euler(); s.head.scale=(sz,)*3; s.root.scale=(1,1,1)
        upv=(q.to_matrix()@Vector((0,0,1))); end=hd-upv*.36*sz; P0=Vector((0,0,.36)); h=max(.6,(end-P0).length); P1=P0+Vector((0,0,h*.5)); P2=end-upv*h*.28
        bz=lambda k:P0*(1-k)**3+P1*3*k*(1-k)**2+P2*3*k*k*(1-k)+end*k**3
        pts=[bz(k/40) for k in range(41)]; L=[0]
        for u,v in zip(pts,pts[1:]): L.append(L[-1]+(v-u).length)
        for i,o in enumerate(s.seg):
            d=L[-1]*(i+.5)/s.N; j=next((k for k in range(1,41) if L[k]>=d),40); k=(d-L[j-1])/max(1e-6,L[j]-L[j-1]); p=pts[j-1].lerp(pts[j],k); tg=(pts[j]-pts[j-1]).normalized(); o.location=p; o.rotation_euler=tg.to_track_quat('Z','Y').to_euler(); o.scale=(1,1,L[-1]/s.N/.176)
        for b,k in zip(s.neck.data.splines[0].bezier_points,(0,.33,.67,1)): b.co=bz(k); b.handle_left_type=b.handle_right_type='AUTO'
        T,B,tl,ir=dict(neutral=(.12,.05,0,'blue'),angry=(.3,.12,-.42,'red'),curious=(.02,.0,0,'blue'),happy=(.06,.3,0,'green'),star=(0,0,0,None),sleepy=(.62,.1,0,'blue'),shut=(1.0,0,0,'blue'),wow=(0,0,0,'blue'),sly=(.38,.2,.1,'green'))[mood]
        if lid is not None: T=lid
        elif mood not in('star','shut') and ((t+1.6)%3.1)<.13: T=max(T,.95)
        s.lids(T,B,tl)
        for n,g in s.iris.items(): show(g,n==ir)
        show(s.pup,ir is not None and T<.9); show(s.star,ir is None); s.star.rotation_euler=(0,.18*sin(t*6),0); k=1+.07*sin(t*9); s.star.scale=(k,k,k)
        x,z=look[0]*.12,look[1]*.1; s.pup.location=(x,-.142*math.sqrt(max(.1,1-(x/.33)**2-(z/.33)**2))-.004,z); s.pup.rotation_euler=(z*1.0,0,x*1.2)
        show(s.flashOn,flash>.05); show(s.flashOff,flash<=.05); show(s.root,True); return s
def zebra(y0,y1,x0,n,w,parent):
    for k in range(n): rbox((w,y1-y0,.012),.004,M('#f6f4ee',.7),parent,(x0+k*w*2,(y0+y1)/2,.007),seg=1)
def ground(parent=None):
    e=empty(parent); asp=M('#565a62',.88,0,.0,bump=(55,.55,.16)); pv=bricks('#c9beab','#9c9182',.6,.6,(0,0,0),'pave'); cb=M('#d9d3c6',.8,bump=(18,.35,.08)); gr=M('#6fae45',.95,bump=(6,.5,.18)); yl=M('#f6f4ee',.7)
    rbox((90,7.2,.1),0,asp,e,(0,0,-.05))
    for s,w in((-1,2.3),(1,2.6)): rbox((90,w,.16),.0,pv,e,(0,s*(3.6+.22+w/2),.06)); [rbox((1.18,.24,.2),.035,cb,e,(-30+k*1.2,s*3.72,.06),seg=3) for k in range(50)]
    rbox((90,40,.1),0,gr,e,(0,26.2,.05)); rbox((90,30,.1),0,gr,e,(0,-21,.05))
    for k in range(-14,15):
        if not -2.9<k*2.6+.5<2.9: rbox((1.3,.12,.012),.004,yl,e,(k*2.6+.5,0,.007),seg=1)
    for s in(-1,1): rbox((90,.1,.012),.0,yl,e,(0,s*3.3,.005),seg=1)
    zebra(-3.2,3.2,-1.65,6,.33,e); rbox((3.4,8,.14),.0,pv,e,(0,9,.08)); 
    # grass tufts
    r=random.Random(3); bm=bmesh.new()
    for k in range(5200):
        x,y=r.uniform(-1.5,1.5),r.uniform(-1.5,1.5); a=r.uniform(0,PI); h=r.uniform(.07,.15); w=.012; dx,dy=cos(a)*w,sin(a)*w; lx,ly=r.uniform(-.05,.05),r.uniform(-.05,.05); v=[bm.verts.new(p) for p in((x-dx,y-dy,0),(x+dx,y+dy,0),(x+lx,y+ly,h))]; bm.faces.new(v)
    g=bm2(bm,180); g.materials.append(M('#7cc04a',.7,0,0,0,.2))
    for i in range(-7,8):
        for y in(-7.7,-10.7,-13.7): link(bpy.data.objects.new('g',g),e,(i*3,y,.1),(0,0,r.randrange(4)*PI/2))
        for y in(8,11): 
            if abs(i*3)>2.6: link(bpy.data.objects.new('g',g),e,(i*3,y,.1),(0,0,r.randrange(4)*PI/2))
    return e
def cloud(x,y,z,s,seed,parent=None):
    r=random.Random(seed); e=empty(parent,(x,y,z)); e.scale=(s,)*3; m=M('#ffffff',1,0,0,.18)
    for k in range(9): a=(k/8-.5)*2; ball(r.uniform(.5,.75)*(1.15-abs(a)*.55),m,e,(a*1.7,r.uniform(-.3,.3),r.uniform(-.05,.3)*(1-abs(a))),(1.1,.8,.85),(0,0,0),28,18)
    return e
def flat(root,keep=None):   # bake a static group into one mesh so each frame loads fast
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); inv=root.matrix_world.inverted(); N=[]; old=[o for o in kids(root)[1:]]
    for o in old:
        if o.type in('MESH','CURVE','FONT') and not(keep and keep(o)): me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(inv@o.matrix_world); N.append(bpy.data.objects.new('n',me))
    bpy.data.batch_remove([o for o in old if not(keep and keep(o))])
    for n in N: COL[0].objects.link(n)
    with bpy.context.temp_override(active_object=N[0],object=N[0],selected_editable_objects=N,selected_objects=N): bpy.ops.object.join()
    N[0].parent=root; return root
def build():
    C={}; C['ground']=ground(); C['school'],C['flag']=school(); r=random.Random(5)
    flat(C['ground'],keep=lambda o:o.name.startswith('g')); C['fence']=empty(); fence(-22,-1.9,6.5,C['fence']); fence(1.9,22,6.5,C['fence'])
    for x in(-1.8,1.8): rbox((.32,.32,1.5),.04,bricks('#c96a45'),C['fence'],(x,6.5,.75)); rbox((.42,.42,.1),.03,M('#e4ded2',.7),C['fence'],(x,6.5,1.53))
    H=C['houses']=empty()
    for a in[(-15.6,11.5,7.6,11.5,'#d96b43',4,'#5b6069',('CAFÉ','#1f7a5a'),1,3,False),(-23.6,11.5,7.4,13.2,'#e9b765',5,'#8a3a2a',None,2,3,True),(15.6,11.5,7.4,12.4,'#4f9a92',4,'#5b6069',('BAKERY','#d8452f'),3,3,True),(23.4,11.5,7.4,10.8,'#d98a7a',4,'#8a3a2a',None,4,3,False)]: house(*a[:5],floors=a[5],roof=a[6],shop=a[7],seed=a[8],cols=a[9],gable=a[10],parent=H)
    # skyline
    B=C['sky']=empty(); 
    for k,(x,h,c) in enumerate([(-24,17,'#c9805f'),(-16,20,'#d9a06a'),(-8,16,'#b9a5a0'),(9,18,'#cf8f6d'),(17,21,'#b98a86'),(26,17,'#d5a878')]): house(x,34,7.6,h,c,5,('#6d6f78','#8a4434')[k%2],None,10+k,3,k%3==1,B)
    cp=M('#3f8f80',.5,.2); sp=empty(B,(-5.2,40,0)); rbox((4,4,22),.05,bricks('#b5654a'),sp,(0,0,11)); lathe([(2.4,22),(2.4,22.3),(1.3,25),(.5,31),(.06,37),(0,37)],cp,sp,seg=8); ball(.3,M('#d9a93a',.2,1),sp,(0,0,37))
    th=empty(B,(6.0,44,0)); rbox((4.6,4.6,25),.05,bricks('#a8553c'),th,(0,0,12.5)); 
    for x in(-1,1):
        for y in(-1,1): cyl(.28,3,M('#e9d9b8',.7),th,(x*1.6,y*1.6,25)); 
    lathe([(2.6,28),(2.6,28.3),(1.2,29.6),(1.2,31),(1.4,31.1),(.3,33),(.1,34.5),(0,34.5)],cp,th,seg=8); [ball(.3,M('#d9a93a',.2,1),th,(x,0,34.9 if x==0 else 34.6)) for x in(-.5,0,.5)]
    T=C['trees']=empty(); a=flat(tree(5.4,1)); b=flat(tree(4.6,2)); a.parent=T; a.location=(-7.6,8.8,.1); b.parent=T; b.location=(7.2,8.6,.1)
    for k,(x,y,s,o) in enumerate([(-11.4,9.0,1.0,b),(11.2,9.2,1.05,a),(-19,7.9,1,a),(19,7.9,1,b),(-12.5,5.2,.9,a),(12.6,5.2,.9,b)]): q=dup(o,T,(x,y,.1),(0,0,k*1.3)); q.scale=(s,)*3
    U=C['bush']=empty(); bs=[bush(1,1.6,U,(-5,11.6,.1),'#ff6d8a'),bush(2,1.6,U,(5,11.6,.1),'#ffd23a')]
    for k,x in enumerate((-9.2,-3.4,3.6,9.4,-12,12)): dup(bs[k%2],U,(x,11.9 if abs(x)>4 else 7.5,.1),(0,0,0))
    P=C['props']=empty(); lamp(-9.4,4.6,P); lamp(9.6,4.6,P); 
    q=empty(P,(5.0,5.6,.14)); [rbox((1.7,.1,.05),.02,M('#a8683a',.6),q,(0,y,.46)) for y in(-.16,0,.16)]; [rbox((1.7,.05,.11),.02,M('#a8683a',.6),q,(0,.27,z),(-.15,0,0)) for z in(.68,.84)]; [tube([(x,-.2,0),(x,-.18,.42),(x,.2,.42),(x,.3,.92)],.026,M('#22262c',.4,.4),q,kind='POLY') for x in(-.7,.7)]
    q=empty(P,(-5.4,5.4,.14)); cyl(.25,.8,M('#2f6f5a',.4,0,.6),q,bev=.04); lathe([(.27,.8),(.27,.86),(.18,.95),(.1,.97),(.1,.93)],M('#1f4a3c',.4),q)
    q=empty(P,(7.6,4.5,.14)); rbox((.52,.42,.8),.08,M('#f2b61c',.35,0,.8),q,(0,0,.95)); rbox((.36,.02,.03),.008,M('#1d2430',.5),q,(0,-.215,1.15)); text('POST',.13,.01,M('#1d4fa0',.5),q,(0,-.22,.95),bev=0); cyl(.05,.6,M('#2b2f36',.4),q)
    [flat(C[k]) for k in('fence','houses','sky','props')]; C['clouds']=empty(); [cloud(x,70,z,s,k,C['clouds']) for k,(x,z,s) in enumerate([(-17,36,2.6),(9,42,2.2),(22,30,2.8),(-3,52,2.4),(-28,50,2.2),(30,52,2.6)])]
    C['sign']=warnsign(-4.6,4.2); C['sign'].location.z=.14; C['tl']=TrafficLight(4.3,4.25,0); C['tl'].root.location.z=.14; C['tl2']=TrafficLight(-2.75,4.25,0); C['tl2'].root.location.z=.14; C['cam']=SpeedCam(); return C
