from lib import *; import town,realcar as rc
from town import *
reset(); coll('x')
def go(root,name,ang=None):
    town.flat(root); o=root.children[0]; bpy.ops.object.select_all(action='DESELECT') if False else None
    for x in bpy.data.objects: x.select_set(False)
    o.select_set(True); me=o.data; me.materials.clear(); print(name,len(me.polygons)); bpy.ops.export_scene.gltf(filepath=f'/root/growkaz-stickman-studio/projects/speedcam/assets/{name}.glb',use_selection=True,export_materials='NONE',export_normals=False,export_texcoords=False,export_yup=True)
import os; os.makedirs('/root/growkaz-stickman-studio/projects/speedcam/assets',exist_ok=True)
for k,r in(('chall',.10),('beetle',.6)):
    c=rc.load(k); R=c['root']; rc.drive(c,0,0)
    for l in [o for o in kids(R) if o.type=='LIGHT']: bpy.data.objects.remove(l)
    for o in kids(R):
        if o.type=='MESH': o.modifiers.new('w','WELD').merge_threshold=.004; o.modifiers.new('d','DECIMATE').ratio=r if 'body' in o.name else (.12 if k=='chall' else .7)
    go(R,k)
S=SpeedCam(); S.set(pos=(0,0,0),head=(0,-.35,3.3),aim=(0,-9,2.6),mood='wow',t=1)
for o in list(kids(S.root)):
    if o.hide_render and o is not S.root: bpy.data.objects.remove(o)
go(S.root,'cam')
def simp(w,d,h,roof): e=empty(); rbox((w,d,h),0,M('#ffffff'),e,(0,0,h/2)); roofhip(w,d,roof,M('#ffffff'),e,(0,0,h),.6,.3); return e
