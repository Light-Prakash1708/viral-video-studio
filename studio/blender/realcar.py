from lib import *
#  seat = head-centre of the driver (car space, +X forward, +Y = car's left), s = character scale
SPEC=dict(chall=dict(seat=(-.24,.28,.945),s=.68,col=None),beetle=dict(seat=(.02,.33,1.22),s=.80),taxi=dict(seat=(.12,.36,1.2),s=.80),olds=dict(seat=(-.05,.36,1.04),s=.74),wagon=dict(seat=(-.12,.36,1.02),s=.74))
def load(k,paintc=None):
    with bpy.data.libraries.load(f'/root/obj/car_{k}.blend') as (a,b): b.collections=[k]
    R=empty(); B=empty(R); W=[]; 
    for o in list(b.collections[0].objects):
        COL[0].objects.link(o)
        if 'wheel' in o.name:
            L=Vector(o.location); e=empty(R,L); s=empty(e); o.parent=s; o.location=(0,0,0); W.append((e,s,o['r'],L.x>0))
        else: o.parent=B; body=o
    for i,m in enumerate(body.data.materials):
        n=m.name.lower().split('.')[0]; pb=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None); I=pb.inputs if pb else None
        if n in('glass','ucb_glass_clean','m_glass'): body.data.materials[i]=glass('#f4fbff',.0)
        elif n in('body','m_paint','taxi_old_bodycolour') : I['Coat Weight'].default_value=1; I['Coat Roughness'].default_value=.03; I['Metallic'].default_value=.0 if not I['Metallic'].is_linked else 0
        if n=='body' and k=='wagon':
            I['Base Color'].default_value=(*lin(paintc or '#1f6b3f'),1); I['Roughness'].default_value=.35
        if n=='body' and k=='chall': I['Base Color'].default_value=(*lin('#bf040b'),1); I['Roughness'].default_value=.45; I['Specular IOR Level'].default_value=.25; I['Coat Weight'].default_value=.4
        if n in('lens','whiteplastic'): body.data.materials[i]=glass('#ffffff',.3)
        if n=='frontlight': body.data.materials[i]=M('#fff3cf',.1,0,1,1.6)
        if n=='rearlights': body.data.materials[i]=M('#c40d14',.12,0,1,.5)
        if k=='beetle' and I and I['Alpha'].is_linked:
            nt=m.node_tree; src=I['Alpha'].links[0].from_socket; g=nt.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.93; nt.links.new(src,g.inputs[0]); nt.links.new(g.outputs[0],I['Alpha'])
        if n=='chrome': body.data.materials[i]=chrome()
        if n=='leather': body.data.materials[i]=M('#141215',.62,0,.15)
    S=SPEC[k]; seat=empty(B,S['seat']); ld=bpy.data.lights.new('in','POINT'); ld.energy=16; ld.shadow_soft_size=.12; ld.color=(1,.95,.88); lo=link(bpy.data.objects.new('in',ld),B,(S['seat'][0]+.55,S['seat'][1]-.25,S['seat'][2]+.08)); return dict(root=R,body=B,wheels=W,seat=seat,s=S['s'],kind=k)
def drive(c,x,y,d=1,t=0,v=6,brake=0,steer=0,yaw=0):
    show(c['root'],True); c['root'].location=(x,y,0); c['root'].rotation_euler=(0,0,(0 if d>0 else PI)+yaw)
    for e,s,r,f in c['wheels']: s.rotation_euler=(0,(x*d)/r,0); e.rotation_euler=(0,0,steer if f else 0)
    j=clamp(v/8); c['body'].location=(0,0,.006*sin(t*21+y)*j+.004*sin(t*33)*j); c['body'].rotation_euler=(.004*sin(t*9+y)*j,brake*.03,0)
def sit(c,p,yaw=0,**k):   # head of the driver lands on the seat point, facing forward (+X)
    p.root.parent=c['seat']; p.seated=True; h=p.headz*p.scale; p.set((0,0,-h),PI/2+yaw,**k)
