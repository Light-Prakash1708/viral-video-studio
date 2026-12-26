import sys,os
from film import *
out,pct,spp,sh,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); rg=[tuple(float(x) for x in a.split('-')) for a in sys.argv[6:]]; os.makedirs(out,exist_ok=True)
B={b['id']:b for b in BE}; end=BE[-1]['end']; bp=[(at('paper')+.45,B['s8']['start']-.001),(B['s13_1']['start']+.45,B['s14']['start']-.001)]
def need(i): t=i/FPS; return not any(a<=t<b for a,b in bp) and (not rg or any(a<=t<b for a,b in rg))
N=int(end*FPS)+1; L=[i for i in range(N) if (i//24)%n==sh and need(i)]; L=[i for i in L if not os.path.exists(f'{out}/{i:05d}.jpg')]
print('todo',len(L),flush=True)
if L:
    F=Film(pct,spp); bpy.context.scene.cycles.max_bounces=4; bpy.context.scene.render.threads_mode='FIXED'; bpy.context.scene.render.threads=4 if n==1 else 3; T=time.time()
    for k,i in enumerate(L):
        F.frame(i/FPS); tmp=f'{out}/t{sh}.jpg'; shoot(tmp); os.rename(tmp,f'{out}/{i:05d}.jpg')
        if k%20==19: print(f'{k+1}/{len(L)} {(time.time()-T)/(k+1):.2f}s/f',flush=True)
print('SHARD DONE',flush=True)
