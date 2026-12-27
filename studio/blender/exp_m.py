from mtown import *
reset(); coll('x'); T=Train(1); T.set(0,0,1,mood='happy',mouth='smile'); T.root.location=(0,0,0); R=T.root
D='/root/growkaz-stickman-studio/projects/mumbai/assets/'
def go(objs,name,ratio):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); bm=bmesh.new()
    for o in objs:
        if o.hide_render or o.type not in('MESH','CURVE'): continue
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); bm.from_mesh(me)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); COL[0].objects.link(o); m=o.modifiers.new('w','WELD'); m.merge_threshold=.004; m=o.modifiers.new('d','DECIMATE'); m.ratio=ratio
    for x in bpy.data.objects: x.select_set(False)
    o.select_set(True); bpy.ops.export_scene.gltf(filepath=D+name+'.glb',use_selection=True,export_apply=True,export_materials='NONE',export_normals=False,export_texcoords=False,export_yup=True); print(name,len(me.polygons))
A=[o for o in kids(R)]; face=set(kids(T.F)); eyes=set(x for e in T.eyes for x in kids(e.e))
go([o for o in A if o not in eyes and o not in set(kids(T.sm['smile']))],'train',.35); go([o for o in eyes],'eyes',.5)
