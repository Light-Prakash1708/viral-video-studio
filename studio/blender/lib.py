import bpy,bmesh,math,random
from mathutils import Vector,Matrix,Euler
PI=math.pi; sin,cos=math.sin,math.cos
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def lerp(a,b,k): return a+(b-a)*k
def mix(a,b,k): return tuple(lerp(x,y,k) for x,y in zip(a,b))
def prog(t,a,b): return clamp((t-a)/(b-a)) if b>a else float(t>=a)
def smooth(k): k=clamp(k); return k*k*k*(k*(k*6-15)+10)
def io(t,a,b): return smooth(prog(t,a,b))
def out(t,a,b): return 1-(1-prog(t,a,b))**3
def back(t,a,b,s=1.4):
    k=prog(t,a,b)-1; return 0. if k<=-1 else 1+(s+1)*k**3+s*k*k
def spring(t,t0,f=9,d=5): return math.exp(-(t-t0)*d)*sin((t-t0)*f) if t>t0 else 0.
def lin(h):
    h=h.lstrip('#'); return tuple((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v in (int(h[i:i+2],16)/255 for i in (0,2,4)))
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); _g.clear()
_m={}
def M(c,r=.5,metal=0,coat=0,emit=0,sheen=0,bump=None,sss=0,name=None):
    k=(c,r,metal,coat,emit,sheen,bump,sss)
    if k in _m: return _m[k]
    m=bpy.data.materials.new(name or 'M'+c); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=(*lin(c),1); I['Roughness'].default_value=r; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.04
    if emit: I['Emission Color'].default_value=(*lin(c),1); I['Emission Strength'].default_value=emit
    if sheen: I['Sheen Weight'].default_value=sheen
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.06,.025,.015); I['Subsurface Scale'].default_value=1
    if bump:   # (scale, strength, colour variation)
        tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bump[0]; n.inputs['Detail'].default_value=4; nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump[1]; bp.inputs['Distance'].default_value=.02; nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
        if len(bump)>2:
            cr=nt.nodes.new('ShaderNodeValToRGB'); a=lin(c); v=bump[2]; cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[1].position=.65; cr.color_ramp.elements[0].color=(*[x*(1-v) for x in a],1); cr.color_ramp.elements[1].color=(*[min(1,x*(1+v)) for x in a],1); nt.links.new(n.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],I['Base Color'])
    _m[k]=m; return m
def paint(c): return M(c,.32,.0,1.)
def chrome(): return M('#dfe3e8',.16,1)
def rubber(): return M('#1b1c20',.75)
_g={}
def glass(tint='#cfe6f2',a=.12):
    if (tint,a) in _g: return _g[(tint,a)]
    m=bpy.data.materials.new('glass'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); t=nt.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*lin(tint),1); g=nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.03; f=nt.nodes.new('ShaderNodeFresnel'); f.inputs[0].default_value=1.35
    mt=nt.nodes.new('ShaderNodeMath'); mt.operation='ADD'; mt.inputs[1].default_value=a*.25; nt.links.new(f.outputs[0],mt.inputs[0]); x=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(mt.outputs[0],x.inputs[0]); nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(g.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0]); _g[(tint,a)]=m; return m
def imgmat(img,emit=0,r=.5,alpha=False):
    m=bpy.data.materials.new('img'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=r; n=nt.nodes.new('ShaderNodeTexImage'); n.image=img; n.extension='EXTEND'
    if emit: b.inputs['Base Color'].default_value=(0,0,0,1); nt.links.new(n.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    else: nt.links.new(n.outputs[0],b.inputs['Base Color'])
    if alpha: nt.links.new(n.outputs[1],b.inputs['Alpha'])
    return m
COL=[None]
def coll(n):
    c=bpy.data.collections.get(n) or bpy.data.collections.new(n)
    if n not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(c)
    COL[0]=c; return c
def link(o,parent=None,loc=(0,0,0),rot=(0,0,0)):
    COL[0].objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot; return o
def empty(parent=None,loc=(0,0,0),rot=(0,0,0)): return link(bpy.data.objects.new('e',None),parent,loc,rot)
def finish(me,ang=38):
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(ang)); return me
def obj(me,mat,parent=None,loc=(0,0,0),rot=(0,0,0),wn=False):
    if mat is not None: me.materials.clear(); me.materials.append(mat)
    o=link(bpy.data.objects.new('o',me),parent,loc,rot)
    if wn: o.modifiers.new('w','WEIGHTED_NORMAL').keep_sharp=True
    return o
def bm2(bm,ang=38): me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free(); return finish(me,ang)
def rbox(s,r,mat,parent=None,loc=(0,0,0),rot=(0,0,0),seg=4):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=s,verts=bm.verts)
    if r: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(r,min(s)*.49),segments=seg,profile=.5,affect='EDGES')
    return obj(bm2(bm),mat,parent,loc,rot,wn=True)
def lathe(prof,mat,parent=None,loc=(0,0,0),rot=(0,0,0),seg=48,ang=38):
    bm=bmesh.new(); rings=[]
    for r,z in prof: rings.append([bm.verts.new((r*cos(2*PI*i/seg),r*sin(2*PI*i/seg),z)) for i in range(seg)] if r>1e-5 else [bm.verts.new((0,0,z))])
    for a,b in zip(rings,rings[1:]):
        for i in range(seg):
            j=(i+1)%seg
            if len(a)>1 and len(b)>1: bm.faces.new((a[i],a[j],b[j],b[i]))
            elif len(a)>1: bm.faces.new((a[i],a[j],b[0]))
            elif len(b)>1: bm.faces.new((a[0],b[j],b[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return obj(bm2(bm,ang),mat,parent,loc,rot)
def cyl(r,h,mat,parent=None,loc=(0,0,0),rot=(0,0,0),bev=.01,seg=48,r2=None):   # base at z=0
    r2=r if r2 is None else r2; b=min(bev,h*.45,r*.45,max(r2,.001)*.45) if r2 else min(bev,h*.45,r*.45); q=[(0,0)]+[(r-b+b*sin(a),b-b*cos(a)) for a in (0,.4,.8,1.2,PI/2)]+[(r2-b+b*cos(a),h-b+b*sin(a)) for a in (0,.4,.8,1.2,PI/2)]+[(0,h)]; return lathe(q,mat,parent,loc,rot,seg)
def ball(r,mat,parent=None,loc=(0,0,0),sc=(1,1,1),rot=(0,0,0),u=40,v=24):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=v,radius=r); bmesh.ops.scale(bm,vec=sc,verts=bm.verts); return obj(bm2(bm,180),mat,parent,loc,rot)
def capsule(r,h,mat,parent=None,loc=(0,0,0),rot=(0,0,0),r2=None,seg=32):  # along z, total centre distance h
    r2=r2 or r; q=[(r*sin(a),-r*cos(a)) for a in [k*PI/16 for k in range(9)]]+[(r2*cos(a),h+r2*sin(a)) for a in [k*PI/16 for k in range(9)]]; q[-1]=(0,q[-1][1]); return lathe(q,mat,parent,loc,rot,seg,180)
def tube(pts,r,mat,parent=None,loc=(0,0,0),cyc=False,res=6,kind='BEZ',br=6):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=br; cu.use_fill_caps=True; cu.resolution_u=res
    if kind=='BEZ':
        s=cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
        for b,p in zip(s.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    else:
        s=cu.splines.new('POLY'); s.points.add(len(pts)-1)
        for b,p in zip(s.points,pts): b.co=(*p,1)
    s.use_cyclic_u=cyc; s.use_smooth=True; cu.materials.append(mat); return link(bpy.data.objects.new('t',cu),parent,loc)
def tube_set(o,pts):
    for b,p in zip(o.data.splines[0].bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
def smoothpoly(P,n=8,cyc=True):   # catmull-rom through points
    o=[]; N=len(P)
    for i in range(N if cyc else N-1):
        g=lambda k:P[k%N] if cyc else P[max(0,min(N-1,k))]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n):
            t=k/n; o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0,1)))
    return o
def arc(cx,cy,r,a0,a1,n=14): return [(cx+r*cos(lerp(a0,a1,k/n)),cy+r*sin(lerp(a0,a1,k/n))) for k in range(n+1)]
def wk():   # tiny side scene so helper geometry never re-evaluates the whole town
    w=bpy.data.scenes.get('work') or bpy.data.scenes.new('work'); return w
def evalme(o,extra=()):
    w=wk(); w.collection.objects.link(o); vl=w.view_layers[0]; vl.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(vl.depsgraph)); return me
def extr_me(outs,depth,bev=0,bres=4):  # 2D outlines (first solid, others holes) in xy, thickness along z, centred
    cu=bpy.data.curves.new('x','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(0,depth/2-bev); cu.bevel_depth=bev; cu.bevel_resolution=bres; cu.offset=-bev
    for P in outs:
        s=cu.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for b,p in zip(s.points,P): b.co=(p[0],p[1],0,1)
    o=bpy.data.objects.new('x',cu); me=evalme(o); bpy.data.objects.remove(o); bpy.data.curves.remove(cu)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return finish(me)
def extr(outs,depth,mat,parent=None,loc=(0,0,0),rot=(0,0,0),bev=0,bres=4): return obj(extr_me(outs,depth,bev,bres),mat,parent,loc,rot)
def warp(me,f):
    for v in me.vertices: v.co=f(*v.co)
    me.update(); return me
def side(me): me.transform(Matrix.Rotation(PI/2,4,'X')); return me    # xy outline -> xz (thickness along y)
def applied(o,mods):
    tmp=bpy.data.objects.new('a',o) if isinstance(o,bpy.types.Mesh) else o; 
    for k,kw in mods:
        m=tmp.modifiers.new(k,k)
        for a,v in kw.items(): setattr(m,a,v)
    me=evalme(tmp); bpy.data.objects.remove(tmp); return me
def boolean(me,cut,op='DIFFERENCE'):
    c=bpy.data.objects.new('c',cut); wk().collection.objects.link(c); r=applied(me,[('BOOLEAN',dict(object=c,operation=op,solver='EXACT'))]); bpy.data.objects.remove(c); return r
def text(s,size,depth,mat,parent=None,loc=(0,0,0),rot=(PI/2,0,0),bev=.008,font='/root/blend/film/Fredoka-Bold.ttf',align='CENTER'):
    cu=bpy.data.curves.new('tx','FONT'); cu.body=s; cu.size=size; cu.extrude=depth/2; cu.bevel_depth=bev; cu.bevel_resolution=2; cu.align_x=align; cu.align_y='CENTER'
    try: cu.font=bpy.data.fonts.load(font,check_existing=True)
    except Exception as e: print('font',e)
    cu.materials.append(mat); return link(bpy.data.objects.new('tx',cu),parent,loc,rot)
def merge(objs,parent=None):   # join static meshes that share a parent space -> one mesh per material
    return objs
def kids(root):
    o=[root]; i=0
    while i<len(o): o+=list(o[i].children); i+=1
    return o
def show(root,on):
    on=int(bool(on))
    if root.get('_v',1)==on and '_v' in root: return
    root['_v']=on; p=root.parent; ok=on
    while p is not None:
        if p.get('_v',1)==0: ok=0; break
        p=p.parent
    def go(o,v):
        o.hide_render=not v
        for c in o.children: go(c,v and c.get('_v',1))
    go(root,ok)
def dup(root,parent=None,loc=None,rot=None,mat=None):
    mp={}
    for o in kids(root):
        n=o.copy(); COL[0].objects.link(n); mp[o]=n; n.hide_render=False
        if '_v' in n: del n['_v']
        if mat and o.type in('MESH','CURVE','FONT'):
            for s in n.material_slots: s.link='OBJECT'; s.material=mat
    for o,n in mp.items():
        n.parent=mp.get(o.parent,parent if o is root else o.parent); n.matrix_parent_inverse=o.matrix_parent_inverse
    r=mp[root]; r.parent=parent
    if loc is not None: r.location=loc
    if rot is not None: r.rotation_euler=rot
    return r
