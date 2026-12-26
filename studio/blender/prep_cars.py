import sys; sys.path.insert(0,'/root/blend/film')
from lib import *
CARS=dict(chall=('915d29c2',4.87,PI/2,lambda n:n.startswith('Tire'),0),beetle=('cb6e82e7',4.08,-PI/2,lambda n:n.startswith('Wheel'),0),taxi=('9e8f92a2',5.0,PI,lambda n:n.startswith('Wheel'),1),olds=('78f76d38',5.05,-PI/2,lambda n:n.startswith('wheels'),0),wagon=('aa0becb6',4.9,PI,lambda n:n.startswith('Wheel'),1))
def join(L,name):
    L=[o for o in L if len(o.data.polygons)]
    for o in L: o.data=o.data.copy()
    with bpy.context.temp_override(active_object=L[0],selected_editable_objects=L,selected_objects=L,object=L[0]): bpy.ops.object.join()
    o=L[0]; o.name=name; o.data.name=name; return o
def ap(o,M): o.data.transform(M@o.matrix_world); o.parent=None; o.matrix_world=Matrix()
k=sys.argv[1]; uid,ln,rz,isw,fixf=CARS[k]; reset(); bpy.ops.import_scene.gltf(filepath=f'/root/obj/glb/{uid}.glb'); bpy.context.view_layer.update()
O=[]
for o in list(bpy.data.objects):
    if o.type!='MESH': continue
    if 'ground' in o.name.lower(): bpy.data.objects.remove(o); continue
    O.append(o)
for o in O: o.data=o.data.copy()
W=[o.matrix_world.copy() for o in O]
for o,w in zip(O,W): o.parent=None; o.matrix_world=w
bpy.context.view_layer.update(); P=[o.matrix_world@v.co for o in O for v in list(o.data.vertices)[::7]]; R=Matrix.Rotation(rz,4,'Z'); P=[R@p for p in P]; lo=[min(p[i] for p in P) for i in range(3)]; hi=[max(p[i] for p in P) for i in range(3)]; s=ln/(hi[0]-lo[0]); T=Matrix.Scale(s,4)@Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))@R
for o,w in zip(O,W): o.data.transform(T@w); o.matrix_world=Matrix(); o.data.update()
wh=[o for o in O if isw(o.name)]; bd=[o for o in O if not isw(o.name)]
B=join(bd,k+'_body'); Wj=join(wh,k+'_w'); bpy.context.view_layer.update()
co=[v.co for v in Wj.data.vertices]; xs=sorted(c.x for c in co); out={}
for fx in(1,-1):
    for fy in(1,-1):
        me=Wj.data.copy(); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x*fx<=0 or v.co.y*fy<=0],context='VERTS'); bm.to_mesh(me); bm.free(); out[(fx,fy)]=me
def box(me): a=[min(v.co[i] for v in me.vertices) for i in range(3)]; b=[max(v.co[i] for v in me.vertices) for i in range(3)]; return a,b
C={}
for q,me in out.items(): a,b=box(me); C[q]=Vector([(a[i]+b[i])/2 for i in range(3)])
for fy in(1,-1):
    if fixf: me=out[(-1,fy)].copy(); me.transform(Matrix.Translation(-C[(-1,fy)])); out[(1,fy)]=me
    else: out[(1,fy)].transform(Matrix.Translation(-C[(1,fy)]))
    out[(-1,fy)].transform(Matrix.Translation(-C[(-1,fy)])); 
    if fixf: C[(1,fy)].y=C[(-1,fy)].y; C[(1,fy)].z=C[(-1,fy)].z
bpy.data.objects.remove(Wj); col=bpy.data.collections.new(k); 
for o in list(bpy.context.scene.collection.objects): 
    if o is not B: bpy.data.objects.remove(o)
for o in list(bpy.data.objects):
    if o is not B: bpy.data.objects.remove(o)
for c in list(B.users_collection): c.objects.unlink(B)
col.objects.link(B)
for (fx,fy),me in out.items(): o=bpy.data.objects.new(f'{k}_wheel_{"F" if fx>0 else "R"}{"L" if fy>0 else "R"}',me); o.location=C[(fx,fy)]; a,b=box(me); o['r']=(b[2]-a[2])/2; col.objects.link(o)
a,b=box(B.data); print(k,'body',[round(x,2) for x in a],[round(x,2) for x in b],'wheels',{q:[round(x,2) for x in c] for q,c in C.items()})
for i,m in enumerate(B.data.materials):
    pb=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) if m else None
    n=sum(1 for p in B.data.polygons if p.material_index==i)
    if pb: I=pb.inputs; print('  ',i,m.name,n,'col',[round(x,2) for x in I['Base Color'].default_value[:3]],'tex' if I['Base Color'].is_linked else '','alpha',round(I['Alpha'].default_value,2),I['Alpha'].is_linked,'tr',I['Transmission Weight'].default_value)
if k=='chall':
    for o in list(col.objects):
        r=.30 if 'body' in o.name else .16; m=o.modifiers.new('d','DECIMATE'); m.ratio=r
    bpy.context.scene.collection.children.link(col); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    for o in list(col.objects): me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; print('dec',o.name,len(me.polygons))
    bpy.context.scene.collection.children.unlink(col)
bpy.ops.file.pack_all(); bpy.data.libraries.write(f'/root/obj/car_{k}.blend',{col},fake_user=True)
