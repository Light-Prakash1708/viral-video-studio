from lib import *
def world(top='#3f93e0',hor='#cfe9fb',strength=1.0):
    s=bpy.context.scene; w=bpy.data.worlds.get('W') or bpy.data.worlds.new('W'); s.world=w; w.use_nodes=True; nt=w.node_tree
    if 'R' not in nt.nodes:
        nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputWorld'); b=nt.nodes.new('ShaderNodeBackground'); b.name='B'; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); r.name='R'; nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs[0]); nt.links.new(b.outputs[0],o.inputs[0]); r.color_ramp.elements[0].position=.0; r.color_ramp.elements[1].position=.55
    r=nt.nodes['R'].color_ramp; r.elements[0].color=(*lin(hor),1); r.elements[1].color=(*lin(top),1); nt.nodes['B'].inputs[1].default_value=strength
def setup(w=1080,h=1920,pct=40,samples=12):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=samples; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='BALANCED'; c.denoising_prefilter='FAST'; c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=10; c.transmission_bounces=2; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_adaptive_sampling=False
    s.render.use_persistent_data=True; s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=w,h,pct; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=95; s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=0
def sun(rot=(.85,.15,.6),e=3.6,col='#fff1d6',ang=.03):
    l=bpy.data.lights.get('sun') or bpy.data.lights.new('sun','SUN'); l.energy=e; l.color=lin(col); l.angle=ang
    o=bpy.data.objects.get('sun') 
    if not o: o=bpy.data.objects.new('sun',l); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler=rot; return o
def cam(p,look,fov=30,focus=None,f=4,roll=0):   # fov = horizontal degrees
    s=bpy.context.scene; o=s.camera
    if not o: cd=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cd); s.collection.objects.link(o); s.camera=o; cd.sensor_fit='HORIZONTAL'; cd.clip_end=400
    d=Vector(look)-Vector(p); o.location=p; o.rotation_euler=(d.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); o.data.angle=math.radians(fov); o.data.dof.use_dof=f is not None
    if f: o.data.dof.focus_distance=focus or d.length; o.data.dof.aperture_fstop=f
    return o
def shoot(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
