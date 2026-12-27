# runm.py OUT PCT SPP SHARD N STEP THREADS [beats...]
import sys,os,time
from film_m import *
O,pct,spp,sh,n,st,th=sys.argv[1],*map(int,sys.argv[2:8]); only=set(sys.argv[8:]); os.makedirs(O,exist_ok=True); end=BE[-1]['end']; a,b=BT['m8_1']['start']+.42,BT['m9_1']['start']-.08
def bid(t): return next((x['id'] for x in BE if t<x['end']),BE[-1]['id'])
L=[i for i in range(0,int(end*FPS)+1,st) if not(a<=i/FPS<b) and (not only or bid(i/FPS) in only)]; L=[i for i in L if (i//(st*(12 if st==1 else 4)))%n==sh and not os.path.exists(f'{O}/{i:05d}.jpg')]; print('todo',len(L),flush=True)
if L:
    F=Film(pct,spp); bpy.context.scene.cycles.max_bounces=4; bpy.context.scene.cycles.use_light_tree=False; bpy.context.scene.render.threads_mode='FIXED'; bpy.context.scene.render.threads=th; T=time.time()
    for k,i in enumerate(L):
        F.frame(i/FPS); tmp=f'{O}/t{sh}.jpg'; shoot(tmp); os.rename(tmp,f'{O}/{i:05d}.jpg')
        if k%20==19: print(f'{k+1}/{len(L)} {(time.time()-T)/(k+1):.2f}s/f',flush=True)
print('SHARD DONE',flush=True)
