import bpy,math,random,sys,numpy as np
from mathutils import Vector
OUT=sys.argv[-2]; PCT=int(sys.argv[-1]); random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection
def lin(h): h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
def mat(n,base='#808080',rough=.5,metal=0,em=None,es=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(base),1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if em: b.inputs['Emission Color'].default_value=(*lin(em),1); b.inputs['Emission Strength'].default_value=es
    return m
def mesh(n,V,F,m): me=bpy.data.meshes.new(n); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new(n,me); C.objects.link(o); me.materials.append(m); return o
def tube(n,P,r,m,cyc=False):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; s=c.splines.new('POLY'); s.points.add(len(P)-1)
    for q,p in zip(s.points,P): q.co=(*p,1)
    s.use_cyclic_u=cyc; o=bpy.data.objects.new(n,c); C.objects.link(o); c.materials.append(m); return o
def bevel(o,w=.05,k=4): b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=k; return o
def box(n,c,s,m): x,y,z=c; a,b,d=s[0]/2,s[1]/2,s[2]/2; return mesh(n,[(x+i*a,y+j*b,z+k*d) for i in(-1,1) for j in(-1,1) for k in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
HX,HY=2.35,4.6; LX=HX+.92
# ---- the house: chalk outline, warm life inside
chalk=mat('chalk','#fff2d0',.6,0,'#ffe9bd',3.4); HW,WH,RH=3.05,3.55,5.98
O=[(HX-HW,HY,0.05),(HX-HW,HY,WH),(HX-HW-.55,HY,WH-.12),(HX,HY,RH),(HX+1.45,HY,RH-1.18),(HX+1.45,HY,RH+.1),(HX+2.15,HY,RH+.1),(HX+2.15,HY,RH-1.74),(HX+HW+.55,HY,WH-.12),(HX+HW,HY,WH),(HX+HW,HY,.05)]
tube('outline',O,.085,chalk); 
pan=bpy.data.materials.new('pan'); pan.use_nodes=True; nt=pan.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); g=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(g.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],r.inputs[0]); nt.links.new(r.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],o.inputs[0]); e.inputs[1].default_value=.92
R=r.color_ramp; R.elements[0].color=(*lin('#ff8a24'),1); R.elements[1].color=(*lin('#ffa52e'),1); q=R.elements.new(.42); q.color=(*lin('#ffc95a'),1)
mesh('panel',[(x,HY+.35,z) for x,_,z in [O[0],O[1],(HX,0,RH-.1),O[9],O[10]]],[(0,1,2,3,4)],pan); mesh('chim',[(HX+1.45,HY+.36,4.4),(HX+2.15,HY+.36,4.4),(HX+2.15,HY+.36,RH+.1),(HX+1.45,HY+.36,RH+.1)],[(0,1,2,3)],pan)
ins=mat('ins','#7a3208',.9,0,'#c4641a',.62); iy=HY+.3
def flat(P,m=ins,y=iy): return mesh('f',[(HX+x,y,z) for x,z in P],[tuple(range(len(P)))],m)
ell=lambda cx,cz,a,b,n=28,t0=0,t1=2*math.pi:[(cx+a*math.cos(t0+(t1-t0)*i/n),cz+b*math.sin(t0+(t1-t0)*i/n)) for i in range(n+(t1-t0<6))]
flat([(-.03,3.95),(.03,3.95),(.03,5.6),(-.03,5.6)]); flat([(-.55,3.55),(.55,3.55),(.22,4.0),(-.22,4.0)])                       # lamp over the table
for x0 in(-2.45,):                                                                                                       # window with a cross
    for P in([(x0,2.2),(x0+1.15,2.2),(x0+1.15,2.3),(x0,2.3)],[(x0,3.3),(x0+1.15,3.3),(x0+1.15,3.4),(x0,3.4)],[(x0,2.2),(x0+.1,2.2),(x0+.1,3.4),(x0,3.4)],[(x0+1.05,2.2),(x0+1.15,2.2),(x0+1.15,3.4),(x0+1.05,3.4)],[(x0+.54,2.2),(x0+.61,2.2),(x0+.61,3.4),(x0+.54,3.4)],[(x0,2.77),(x0+1.15,2.77),(x0+1.15,2.84),(x0,2.84)]): flat(P)
flat([(-2.75,.3),(-.95,.3),(-.95,.95),(-1.15,1.0),(-1.15,1.5),(-2.55,1.5),(-2.55,1.0),(-2.75,.95)])                       # sofa
flat([(1.95,.3),(2.45,.3),(2.55,.85),(1.85,.85)]); [flat([(2.2,.8),(2.2+dx-.12,z-.1),(2.2+dx,z),(2.2+dx+.12,z-.14)]) for dx,z in((-.5,1.9),(-.2,2.35),(.12,2.45),(.45,2.0),(.6,1.6))]   # plant
flat([(1.45,2.4),(2.3,2.4),(2.3,3.3),(1.45,3.3)]); 
# ---- chains and padlock
steel=mat('steel','#5b6478',.28,1); dark=mat('dark','#171b2a',.35,.9); gold=mat('gold','#ffb52e',.3,.75)
def chain(a,b,n):
    a,b=Vector(a),Vector(b); d=(b-a); L=d.length; u=d.normalized(); rot=u.to_track_quat('X','Z')
    for i in range(n):
        t=(i+.5)/n; p=a.lerp(b,t); p.z-=.42*math.sin(math.pi*t)*.5; bpy.ops.mesh.primitive_torus_add(major_radius=.17,minor_radius=.05,major_segments=26,minor_segments=10,location=p); k=bpy.context.object; k.scale=(1.42,1,1); k.rotation_mode='QUATERNION'; from mathutils import Quaternion; k.rotation_quaternion=rot@Quaternion((1,0,0),math.pi/2 if i%2 else .25); k.data.materials.append(steel); bpy.ops.object.shade_smooth()
cy=HY-.35; chain((HX-HW-.1,cy,3.6),(LX,cy,2.15),11); chain((LX,cy,2.15),(HX+HW+.1,cy,.95),7); chain((HX-HW-.1,cy,.95),(LX,cy,2.05),11); chain((LX,cy,2.05),(HX+HW+.1,cy,3.6),7)
PY,PZ=cy-.45,1.95; b=bevel(box('lock',(LX,PY,PZ),(1.65,.6,1.35),gold),.16,6); [setattr(p,'use_smooth',True) for p in b.data.polygons]
tube('shackle',[(LX-.5,PY,PZ+.6),(LX-.5,PY,PZ+1.05)]+[(LX+.5*math.cos(math.pi-a),PY,PZ+1.05+.52*math.sin(a)) for a in [math.pi*i/20 for i in range(21)]]+[(LX+.5,PY,PZ+.6)],.115,steel)
kh=mat('kh','#05060c',.9); mesh('k1',[(LX+x,PY-.312,PZ+z+.1) for x,z in ell(0,0,.17,.17)],[tuple(range(28))],kh); mesh('k2',[(LX+x,PY-.312,PZ+z) for x,z in((-.09,.05),(.09,.05),(.15,-.38),(-.15,-.38))],[(0,1,2,3)],kh)
# ---- wet roof
gm=mat('wet','#0b1226',.2); n=gm.node_tree; B=n.nodes['Principled BSDF']; tx=n.nodes.new('ShaderNodeTexCoord'); no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.55; no.inputs['Detail'].default_value=6; ra=n.nodes.new('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.42; ra.color_ramp.elements[1].position=.62; ra.color_ramp.elements[0].color=(.05,.05,.05,1); ra.color_ramp.elements[1].color=(.36,.36,.36,1)
n.links.new(tx.outputs['Object'],no.inputs[0]); n.links.new(no.outputs[0],ra.inputs[0]); n.links.new(ra.outputs[0],B.inputs['Roughness']); n2=n.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=9; n2.inputs['Detail'].default_value=4; bu=n.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.12; n.links.new(tx.outputs['Object'],n2.inputs[0]); n.links.new(n2.outputs[0],bu.inputs['Height']); n.links.new(bu.outputs[0],B.inputs['Normal']); B.inputs['Specular IOR Level'].default_value=.8
mesh('ground',[(-60,-14,0),(60,-14,0),(60,13,0),(-60,13,0)],[(0,1,2,3)],gm); box('wall',(0,13,.5),(120,.4,1.0),mat('w','#141c36',.7))
# ---- the city that has no room
def win(seed):
    r=np.random.default_rng(seed); w,h=14,44; im=np.zeros((h*8,w*8,4),np.float32); im[...,3]=1; im[...,:3]=lin('#0d1734')
    for j in range(h):
        for i in range(w):
            on=r.random()<.33; c=np.array(lin(r.choice(['#ffcf7a','#ffb45a','#cfe0ff','#ffe2a8'])))*r.uniform(.35,1) if on else np.array(lin('#101d42')); im[j*8+2:j*8+7,i*8+2:i*8+6,:3]=c
    I=bpy.data.images.new(f'w{seed}',w*8,h*8,float_buffer=True); I.pixels.foreach_set(im.ravel()); I.pack(); m=bpy.data.materials.new(f'b{seed}'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); x=t.nodes.new('ShaderNodeTexImage'); x.image=I; x.interpolation='Closest'; t.links.new(x.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); e.inputs[1].default_value=.34; return m
WM=[win(i) for i in range(5)]
for i in range(46):
    y=random.uniform(17,46); x=random.uniform(-1.05,1.05)*y*1.05; w=random.uniform(2.2,4.2); h=random.uniform(5,17)*(.55+y/46); 
    if abs(x-HX*1.6)<4 and y<30: h*=.6
    me=mesh('t',[(x-w/2,y,-2),(x+w/2,y,-2),(x+w/2,y,h),(x-w/2,y,h)],[(0,1,2,3)],WM[i%5]); uv=me.data.uv_layers.new(); k=h/17
    for l,c in zip(uv.data,((0,0),(1,0),(1,k),(0,k))): l.uv=c
    box('tb',(x,y+1.6,h/2-1),(w+.02,3.0,h+2),bpy.data.materials.get('tb') or mat('tb','#0c1430',.8))
# ---- the couple: a flat painting standing in real light
im=bpy.data.images.load('/root/blend/poster/couple.png'); pw,ph=im.size; H=2.72; Wd=H*pw/ph; cx,cyy=.05,-2.9; cm=bpy.data.materials.new('cp'); cm.use_nodes=True; t=cm.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); x=t.nodes.new('ShaderNodeTexImage'); x.image=im; d=t.nodes.new('ShaderNodeBsdfDiffuse'); e=t.nodes.new('ShaderNodeEmission'); ad=t.nodes.new('ShaderNodeAddShader'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader')
for a,b_ in((x.outputs[0],d.inputs[0]),(x.outputs[0],e.inputs[0]),(d.outputs[0],ad.inputs[0]),(e.outputs[0],ad.inputs[1]),(x.outputs[1],mx.inputs[0]),(tr.outputs[0],mx.inputs[1]),(ad.outputs[0],mx.inputs[2]),(mx.outputs[0],o.inputs[0])): t.links.new(a,b_)
e.inputs[1].default_value=.11; cp=mesh('couple',[(cx-Wd/2,cyy,-.03),(cx+Wd/2,cyy,-.03),(cx+Wd/2,cyy,H-.03),(cx-Wd/2,cyy,H-.03)],[(0,1,2,3)],cm); uv=cp.data.uv_layers.new()
for l,c in zip(uv.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
# ---- light
def area(n,p,look,size,e,col): l=bpy.data.lights.new(n,'AREA'); l.energy=e; l.color=lin(col); l.size=size; o=bpy.data.objects.new(n,l); C.objects.link(o); o.location=p; o.rotation_euler=(Vector(look)-Vector(p)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=False; return o
area('cool',(-6,-9,6),(HX,0,1.4),4,240,'#6f9cff'); k_=area('key',(HX-2.2,-4.5,4.6),(LX,HY-1,2.0),3.2,620,'#fff0d8'); k_.visible_glossy=True; area('spill',(HX,HY-1.2,3.2),(HX,-3,.4),3.5,620,'#ffae4e')
w=bpy.data.worlds.new('W'); S.world=w; w.use_nodes=True; wn=w.node_tree; bg=wn.nodes['Background']; tc=wn.nodes.new('ShaderNodeTexCoord'); sx=wn.nodes.new('ShaderNodeSeparateXYZ'); wr=wn.nodes.new('ShaderNodeValToRGB'); wn.links.new(tc.outputs['Generated'],sx.inputs[0]); wn.links.new(sx.outputs[2],wr.inputs[0]); wn.links.new(wr.outputs[0],bg.inputs[0]); wr.color_ramp.elements[0].color=(*lin('#4a3f86'),1); wr.color_ramp.elements[1].color=(*lin('#0a1030'),1); wr.color_ramp.elements[1].position=.38; bg.inputs[1].default_value=.55
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); C.objects.link(co); S.camera=co; cd.angle=math.radians(51); P=Vector((-.75,-9.9,1.15)); co.location=P; co.rotation_euler=(Vector((-.35,4,2.36))-P).to_track_quat('-Z','Y').to_euler(); cd.dof.use_dof=True; cd.dof.focus_distance=8.6; cd.dof.aperture_fstop=.55
S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=72 if PCT>60 else 40; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.transparent_max_bounces=12; c.sample_clamp_indirect=6; S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=1920,1080,PCT; S.render.image_settings.file_format='PNG'; S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.exposure=0; S.render.filepath=OUT
from bpy_extras.object_utils import world_to_camera_view as wc
import json; bpy.context.view_layer.update(); json.dump([[wc(S,co,Vector(v))[0]*1920,(1-wc(S,co,Vector(v))[1])*1080] for v in((cx-Wd/2,cyy,H-.03),(cx+Wd/2,cyy,H-.03),(cx+Wd/2,cyy,-.03),(cx-Wd/2,cyy,-.03))],open('/root/blend/poster/quad.json','w')); bpy.ops.render.render(write_still=True)
