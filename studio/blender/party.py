"""Opening of the promise reel: foil 2027 balloons, a party that dies on cue. party.py OUT PCT SPP SHARD N STEP THREADS [frames...]"""
import sys,os,time,json,random
import numpy as np
from lib import *
from look import *
from mathutils import noise,geometry
from scipy import ndimage,sparse
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree
P0='/root/growkaz-stickman-studio/projects/promise/'; FPS=24; FT='/root/blend/film/Fredoka-Bold.ttf'; AN='/root/blend/film/Anton.ttf'
if not os.path.exists(AN):
    from fontTools.ttLib import TTFont; f=TTFont('/root/growkaz-stickman-studio/node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2'); f.flavor=None; f.save(AN)
W=json.load(open(P0+'timeline/words.json'))['words']; BE={b['id']:b for b in json.load(open(P0+'story/shots.json'))['shots'][0]['beats']}
def at(b,s,n=0):
    L=[w['start'] for w in W if ''.join(c for c in w['word'].lower() if c.isalnum()).startswith(s) and BE[b]['start']-.15<=w['start']<BE[b]['end']+.05]; return L[min(n,len(L)-1)] if L else BE[b]['start']
TY=at('r1_1','your'); S1=BE['r1_2']['start']; TT=at('r1_2','this'); S2=at('r1_2','and'); TL=at('r1_2','last'); END=BE['r1_2']['end']+.5
def outline(ch):
    cu=bpy.data.curves.new('t','FONT'); cu.body=ch; cu.size=1.38; cu.font=bpy.data.fonts.load(FT,check_existing=True); cu.align_x='CENTER'; cu.resolution_u=16; o=link(bpy.data.objects.new('t',cu)); bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); V=np.array([v.co[:2] for v in me.vertices]); from collections import Counter
    C=Counter(tuple(sorted(e)) for p in me.polygons for e in p.edge_keys); adj={}
    # weld by position
    key=lambda i:tuple(np.round(V[i],5))
    C=Counter(tuple(sorted((key(a),key(b)))) for p in me.polygons for a,b in p.edge_keys if key(a)!=key(b))
    for (a,b),n in C.items():
        if n==1: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
    loops=[]; seen=set()
    for s in adj:
        if s in seen: continue
        L=[s]; seen.add(s); c=s
        while True:
            nx=[q for q in adj[c] if q not in seen]
            if not nx: break
            c=nx[0]; seen.add(c); L.append(c)
        if len(L)>5: loops.append(np.array(L))
    bpy.data.objects.remove(o); allp=np.concatenate(loops); mid=(allp.min(0)+allp.max(0))/2; h=allp[:,1].max()-allp[:,1].min(); loops=[(l-mid)/h for l in loops]
    R=[]
    for l in loops:
        d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([l,l[:1]]),axis=0),axis=1))]; n=max(20,int(d[-1]/.016)); s=np.linspace(0,d[-1],n,endpoint=False); q=np.vstack([l,l[:1]]); R.append(np.c_[np.interp(s,d,q[:,0]),np.interp(s,d,q[:,1])])
    return R
def balloon(ch):
    from PIL import Image,ImageDraw,ImageChops
    L=outline(ch); N=260; S=N/1.2; im=Image.new('1',(N,N))
    for l in L: j=Image.new('1',(N,N)); ImageDraw.Draw(j).polygon([tuple(p) for p in (l*S+N/2)],fill=1); im=ImageChops.logical_xor(im,j)
    A=np.array(im); D=ndimage.distance_transform_edt(A); idx=-np.ones(A.shape,int); ys,xs=np.nonzero(A); idx[ys,xs]=np.arange(len(ys)); n=len(ys); r=[np.arange(n)]; c=[np.arange(n)]; v=[np.full(n,4.)]
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)): k=idx[ys+dy,xs+dx]; m=k>=0; r.append(np.nonzero(m)[0]); c.append(k[m]); v.append(np.full(m.sum(),-1.))
    u=np.zeros(A.shape); u[ys,xs]=spsolve(sparse.csc_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c)))),np.full(n,1/S**2)); H=np.sqrt(np.maximum(u,0))*1.75
    gy,gx=np.gradient(ndimage.gaussian_filter(D,1.5)); smp=lambda F,p:ndimage.map_coordinates(F,[p[:,1]*S+N/2,p[:,0]*S+N/2],order=1); B=np.concatenate(L); pts=[B]; edges=[]; o=0
    for l in L: edges+=[(o+i,o+(i+1)%len(l)) for i in range(len(l))]; o+=len(l)
    nb=len(B); g=np.c_[smp(gx,B),smp(gy,B)]; g/=np.linalg.norm(g,axis=1)[:,None]+1e-9
    for d in(.006,.018,.034): pts.append(B+g*d)
    hx=[(x*.021+(j%2)*.0105,j*.0182) for j in range(-30,31) for x in range(-30,31)]; hx=np.array(hx); hx=hx[smp(D,hx)/S>.046]; pts.append(hx); Q=np.concatenate(pts); keep=np.r_[np.ones(nb,bool),smp(D,Q[nb:])/S>.003]; Q=Q[keep]
    cv,_,cf,*_=geometry.delaunay_2d_cdt([Vector(p) for p in Q],edges,[],0,1e-5); X=np.array([p[:] for p in cv]); F=np.array([f for f in cf if len(f)==3]); ctr=X[F].mean(1); F=F[smp(A.astype(float),ctr)>.5]
    t=cKDTree(B); d,ni=t.query(X); z=smp(H,X); z[d<1e-4]=0; z=np.where(d<.03,np.maximum(z,0)*1.0,z); e=d<1e-4
    s=ni*.016; cr=np.sin(s*62+3*np.sin(s*9))*.55+np.sin(s*141+1.7)*.3; z=z*(1+.30*cr*np.exp(-d/.045)); m=len(X); back=np.where(e,np.arange(m),np.arange(m)+m); V=np.r_[np.c_[X,z],np.c_[X,-z]]; a=X[F]; flip=((a[:,1]-a[:,0])[:,0]*(a[:,2]-a[:,0])[:,1]-(a[:,1]-a[:,0])[:,1]*(a[:,2]-a[:,0])[:,0])<0; F[flip]=F[flip][:,::-1]
    FF=np.r_[F,back[F][:,::-1]]; used=np.unique(FF); mp=-np.ones(2*m,int); mp[used]=np.arange(len(used)); V=V[used]; FF=mp[FF]; nz=np.array([[noise.noise((x*5,y*5,ord(ch))),noise.noise((x*13,y*13,ord(ch)+9)),noise.noise((x*2.2,y*2.2,3))] for x,y,_ in V])
    me=bpy.data.meshes.new(ch); me.from_pydata(V.tolist(),[],FF.tolist()); me.shade_smooth(); return me,V,nz
class Digit:
    def __init__(s,ch,mat):
        s.me,s.V,s.N=balloon(ch); s.o=obj(s.me,mat); s.o.data.shade_smooth(); s.r=empty(); s.o.parent=s.r; s.h=3.05; s.o.scale=(s.h,)*3; s.o.rotation_euler=(PI/2,0,0)
        s.st=tube([(.0,.1,-1.45),(.12,.1,-2.2),(-.12,.12,-3.0),(.1,.1,-3.9)],.012,M('#f6eddc',.4),s.r)
    def set(s,loc,rot=(0,0,0),k=0,sc=1,on=True,bend=1):
        show(s.r,on)
        if not on: return
        V=s.V.copy(); x,y,z=V.T; n1,n2,n3=s.N.T; q=max(0,k); z=z*(1-.70*min(1,q))*(1+max(0,-k)); z=z+q*(.050*n1+.020*n2)*1.6; x=x*(1-.06*q)+.02*q*n1
        if q>0:
            y0=-.18; B=2.5*bend*q**1.6; u=np.clip((y-y0)/.68,0,1.05); th=B*u**1.3*(1+.25*n3); gr=np.linspace(0,1.05,80); tg=B*gr**1.3; dy=np.r_[0,np.cumsum(np.cos(tg[:-1]))]*(gr[1])*.68; dz=np.r_[0,np.cumsum(np.sin(tg[:-1]))]*(gr[1])*.68; m=y>y0; Y=np.interp(u,gr,dy)+y0-np.sin(th)*z*0; Z=np.interp(u,gr,dz); yn=np.where(m,Y-np.sin(th)*z,y); zn=np.where(m,Z+np.cos(th)*z,z); y,z=yn,zn; x=x+.22*q*q*np.clip(y+.3,0,1)*bend
        s.me.vertices.foreach_set('co',np.c_[x,y,z].ravel()); s.me.update(); s.r.location=loc; s.r.rotation_euler=rot; s.r.scale=(sc,)*3
class Bits:   # confetti / foil shards: one mesh, analytic flight with drag, flutter and gravity
    def __init__(s,n,cols,size,seed,metal=.0):
        r=np.random.default_rng(seed); s.n=n; s.r=r; s.a=r.uniform(0,2*PI,n); s.sp=r.uniform(.35,1,n); s.el=r.uniform(-.2,1.2,n); s.ph=r.uniform(0,6.28,(n,3)); s.w=r.uniform(3,9,(n,3)); s.sz=r.uniform(.6,1.2,(n,1,1))*np.array([[-1,-.55,0],[1,-.55,0],[1,.55,0],[-1,.55,0]])[None]*size; s.dy=r.uniform(-1,1,n); s.vt=r.uniform(.7,1.5,n)
        me=s.me=bpy.data.meshes.new('b'); me.from_pydata([(0,0,0)]*(4*n),[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)]); [me.materials.append(M(c,.25,metal,.5,.12)) for c in cols]; me.polygons.foreach_set('material_index',r.integers(0,len(cols),n)); s.o=link(bpy.data.objects.new('b',me))
    def set(s,d,org,V=7.5,g=1.0,on=True):
        s.o.hide_render=not on or d<0
        if s.o.hide_render: return
        f=(1-np.exp(-3.0*d))/3.0; x=org[0]+np.cos(s.a)*s.sp*V*f; z=org[2]+(np.sin(s.a)*.8+s.el)*s.sp*V*f-g*s.vt*np.maximum(0,d-.12)**1.35*1.5; y=org[1]+s.dy*V*.42*f; x=x+.12*np.sin(d*s.w[:,0]+s.ph[:,0]); E=s.ph+s.w*d; c,q=np.cos(E),np.sin(E); O=np.zeros((s.n,3,3)); o1=np.ones(s.n); 
        Rx=np.stack([np.stack([o1,0*o1,0*o1],1),np.stack([0*o1,c[:,0],-q[:,0]],1),np.stack([0*o1,q[:,0],c[:,0]],1)],1); Rz=np.stack([np.stack([c[:,2],-q[:,2],0*o1],1),np.stack([q[:,2],c[:,2],0*o1],1),np.stack([0*o1,0*o1,o1],1)],1)
        v=np.einsum('nij,nkj->nki',Rz@Rx,s.sz)+np.stack([x,y,z],1)[:,None]; s.me.vertices.foreach_set('co',v.ravel()); s.me.update()
class Word:   # extruded letters that flip up one after another
    def __init__(s,t,z,size,col,x0=None):
        from fontTools.ttLib import TTFont; f=TTFont(AN); cm=f.getBestCmap(); hm=f['hmtx']; up=f['head'].unitsPerEm; adv=[hm[cm[ord(c)]][0]/up*size for c in t]; w=sum(adv); cu=text('H',size,.16,M(col,.32,0,.6),None,bev=.0,font=AN); bpy.context.view_layer.update(); s.k=(f['OS/2'].sCapHeight/up*size)/max(.01,cu.dimensions.y); bpy.data.objects.remove(cu); x=-w/2 if x0 is None else x0; s.w=w; s.L=[]; s.z=z
        for c,a in zip(t,adv):
            if c!=' ':
                e=empty(None,(x+a/2,-.9,z)); o=text(c,size*s.k,.2,M(col,.35,0,.5,.42),e,(0,0,0),bev=.018,font=AN); s.L.append((e,x+a/2))
            x+=a
    def set(s,t,a,b=99,shake=0):
        for i,(e,x) in enumerate(s.L):
            k=back(t,a+i*.035,a+.42+i*.035,1.3); q=io(t,b+i*.02,b+.26+i*.02); on=t>a+i*.035 and q<1; show(e,on)
            if on: e.rotation_euler=(lerp(-1.75,0,k)+1.75*q,0,.03*math.sin(t*2.1+i)*(1-q)); e.location=(x,-.9,s.z+lerp(-.55,0,min(1,k))+.55*q)
class Party:
    def __init__(s,pct,spp):
        reset(); coll('p'); setup(1080,1920,pct,spp); sc=bpy.context.scene; sc.cycles.max_bounces=4; sc.cycles.use_light_tree=False; sc.cycles.glossy_bounces=3
        gold=M('#ffb51c',.13,1,.4,name='gold'); s.wall=M('#4a17a8',.75,0,0); wm=s.wall
        me=bpy.data.meshes.new('w'); pr=[(-9+0*k,0,0) for k in range(1)]; n=24; vs=[];fs=[]
        prof=[(-14,-6.2),(2.2,-6.2)]+[(2.2+2.6*sin(a*PI/2/8),-6.2+2.6*(1-cos(a*PI/2/8))) for a in range(1,9)]+[(4.8,-3),(4.8,14)]
        for x in(-16,16): vs+=[(x,y,z) for y,z in prof]
        q=len(prof); fs=[(i,i+1,q+i+1,q+i) for i in range(q-1)]; me.from_pydata(vs,[],fs); me.shade_smooth(); obj(me,wm); 
        r=random.Random(3); s.bulbs=[]
        for i in range(34):
            c=('#ffcf5a','#ff6a3a','#ff4f9a','#3de0c0','#ffe9b8')[i%5]; m=M(c,.4,0,0,14).copy(); s.bulbs.append((ball(r.uniform(.05,.10),m,None,(r.uniform(-5,5),4.2,r.uniform(-4.5,6.5)),u=14,v=8),m,r.random()))
        s.D={}; s.cards=[]
        for k,ch in(('a','2'),('b','0'),('c','2'),('7','7'),('6','6'),('5','5')): s.D[k]=Digit(ch,gold)
        C=('#ff4f22','#ffbf1f','#3ddc97','#ff7fb0','#f6eddc','#58b8ff'); s.c0=Bits(230,C,.085,1); s.c1=Bits(420,C,.085,2); s.sh=Bits(90,('#ffb51c',),.13,5,1.)
        s.W=[Word('NEXT YEAR',3.78,1.30,'#fff4dc'),Word('JUST LIKE',3.78,1.30,'#fff4dc'),Word('YOUR',-3.98,1.34,'#ff7a2e'),Word('YEAR',-3.98,1.34,'#ff7a2e'),Word('THIS',-3.98,1.34,'#ff7a2e'),Word('LAST',-3.98,1.34,'#ff7a2e'),Word('YEAR',-3.98,1.34,'#ff7a2e'),Word('AND',3.78,1.30,'#fff4dc')]
        def shift(w,dx): w.L=[(e,x+dx) for e,x in w.L]
        g=.30
        for a,b in((2,3),(4,3),(5,3)): t=s.W[a].w+g+s.W[3].w; shift(s.W[a],-(t/2)+s.W[a].w/2)
        s.yx=(s.W[2].w+g)/2; shift(s.W[3],s.yx)
        def area(loc,to,e,size,col): l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=lin(col); o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return l,o
        s.k=area((-5.5,-7,6.5),(0,0,0),1500,3.2,'#fff0d2'); s.rim=area((6.5,1.6,4.5),(0,0,0),1100,2.4,'#ff5a9a'); s.fil=area((5.5,-6.5,-3.5),(0,0,-.5),520,3.5,'#6a7bff'); s.bgl=area((0,1.0,-5.4),(0,4.8,2),900,3,'#ff7a2e')
        for loc,rot,sz,c,e in (((-7.5,-9,3),(PI/2,0,-.75),(5,9),'#fff1d8',4.2),((7.5,-9,1),(PI/2,0,.75),(4,9),'#ffd9b0',2.6),((0,-17,7),(PI/2-.5,0,0),(12,4),'#fff6e6',3.6),((0,-15,-7),(PI/2+.4,0,0),(12,3),'#ff9a5a',1.8)):   # studio cards: only reflections see them
            me=bpy.data.meshes.new('cd'); w,h=sz[0]/2,sz[1]/2; me.from_pydata([(-w,-h,0),(w,-h,0),(w,h,0),(-w,h,0)],[],[(0,1,2,3)]); m=M(c,.5,0,0,e).copy(); o=obj(me,m,None,loc,rot); o.visible_camera=False; o.visible_diffuse=False; o.visible_shadow=False; s.cards.append((m,e))
        world('#1a0a48','#6a2bd0',.55); print('party built',flush=True)
    def frame(s,t):
        d1=io(t,S1-.05,S1+.55); d2=io(t,S2-.05,S2+.5); T7=S1+.12; fl=1 if t<S2 else (.55+.45*(math.sin(t*41)>0) if t<S2+.45 else 1)
        s.k[0].energy=1500*(1-.28*d1-.25*d2)*fl; s.k[0].color=mix(lin('#fff0d2'),lin('#cfe0ff'),.8*d1); s.rim[0].energy=(1100+900*math.exp(-abs(t-TY-.1)*5))*(1-.6*d1-.25*d2); s.rim[0].color=lin('#ff5a9a'); s.fil[0].energy=520*(1+.2*d1-.5*d2); s.bgl[0].energy=900*(1-.75*d1-.2*d2)*(1+.5*math.exp(-abs(t-TY-.1)*6))
        w=bpy.data.worlds['W'].node_tree.nodes['B'].inputs[1]; w.default_value=.55*(1-.45*d1-.25*d2)
        for m,e in s.cards: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e*(1-.35*d1-.35*d2)*fl
        for i,(o,m,p) in enumerate(s.bulbs): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=14*(.55+.45*math.sin(t*(5+4*p)+p*9))*(1-.65*d1)*(0 if d2>.2+.7*p else 1)
        hit=spring(t,TY,15,4.5); X=(-1.13,1.13); Z=(1.52,-1.66); bob=lambda i:.07*math.sin(t*2.3+i*1.7)
        G=.20*d1+.42*d2
        for i,(k,x,z) in enumerate((('a',X[0],Z[0]),('b',X[1],Z[0]),('c',X[0],Z[1]))):
            puff=-.10*max(0,spring(t,.02+i*.06,13,5))-.12*max(0,hit); kk=G*(1,.8,1.15)[i]+puff+.42*(1-out(t,-.25+i*.05,.42+i*.07)); s.D[k].set((x,0,z+bob(i)*(1-d1)+.16*hit-.12*d1-.25*d2),(.05*math.sin(t*1.9+i),.07*math.sin(t*1.5+i*2)+(.05,-.07,.10)[i]*(d1+d2),.13*math.sin(t*1.7+i)),kk)
        i=3; x,z=X[1],Z[1]; s.D['7'].set((x,0,z+bob(3)+.2*hit),(.04,.07*math.sin(t*1.5+6),.13*math.sin(t*1.7+3)),-.12*max(0,hit)-.25*prog(t,S1-.1,T7)+.42*(1-out(t,-.1,.62)),on=t<T7)
        a6=max(TT-.42,T7+.10); q=prog(t,a6,a6+.34); land=spring(t,a6+.34,13,4); f=prog(t,S2-.02,S2+.62); on=a6<t<S2+.62; ff=f*f
        pos=(x+math.sin(f*11)*1.1*f-1.2*ff,-.4*f*3,z+7*(1-q*q)*(q<1)+.22*land+9*ff*f+1.0*f); s.D['6'].set(pos,(.1*land+f*5,.10+.5*land+f*9,.1),.30+.28*out(t,a6+.4,a6+1.3)+.2*f,1-.35*f,on)
        a5=max(TL-.40,S2+.22); q=prog(t,a5,a5+.34); land=spring(t,a5+.34,12,4); s.D['5'].set((x,-.1,z+7*(1-q*q)*(q<1)+.16*land-.55*io(t,a5+.5,a5+1.3)),(.08*land,.14+.3*land,-.1),.50+.52*io(t,a5+.42,a5+1.25),1,t>a5)
        s.c0.set(t+.16,(0,-1.2,-1.4),11,.9); s.c1.set(t-TY,(0,-.8,-2.2),13,1.0,t>=TY); s.sh.set(t-T7,(x,-.3,z),9,1.3,t>=T7)
        s.W[0].set(t,-.22,S1-.1); s.W[1].set(t,S1+.02,S2-.12); s.W[7].set(t,S2-.0,99); s.W[2].set(t,TY-.08,TT-.22); s.W[3].set(t,TY+.10); s.W[4].set(t,TT-.10,TL-.22); s.W[5].set(t,TL-.10); show(s.W[6].L[0][0],False); [show(e,False) for e,_ in s.W[6].L]
        k=out(t,-.14,1.9); wh=1-k; dr=.35*math.sin(t*.9)*(1-.5*d1); L=mix((.75,-3.9,-.6),(dr,-12.2,.05),k); tgt=mix((.95,0,-1.1),(0,0,0),k); zo=io(t,S1-.05,S1+.5)*(1-io(t,S2-.05,S2+.4)); L=mix(L,(1.3,-11.2,-.7),zo*.55); tgt=mix(tgt,(.35,0,-.5),zo*.55); j=.05*math.exp(-abs(t-TY)*9)+.05*(math.exp(-(t-T7)*9) if t>T7 else 0); L=(L[0]+j*math.sin(t*90),L[1]-.5*d2,L[2]+j*math.sin(t*77))
        cam(L,tgt,31,None,3.2,.30*wh+.03*math.sin(t*.8)-.02*d1)
if __name__=='__main__':
    O,pct,spp,sh,n,st,th=sys.argv[1],*map(int,sys.argv[2:8]); os.makedirs(O,exist_ok=True); F=Party(pct,spp); s=bpy.context.scene; s.render.threads_mode='FIXED'; s.render.threads=th; L=[int(x) for x in sys.argv[8:]] or [i for i in range(0,int(END*FPS)+1,st) if (i//(st*6))%n==sh]; T=time.time(); L=[i for i in L if not os.path.exists(f'{O}/{i:05d}.jpg')]
    for i in L: F.frame(i/FPS); shoot(f'{O}/t{sh}.jpg'); os.rename(f'{O}/t{sh}.jpg',f'{O}/{i:05d}.jpg')
    print('DONE',len(L),round((time.time()-T)/max(1,len(L)),2),TY,S1,TT,S2,TL,END,flush=True)
