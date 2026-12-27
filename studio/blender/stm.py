import sys,os
from film_m import *
o,pct,spp,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); os.makedirs(o,exist_ok=True); F=Film(pct,spp); bpy.context.scene.cycles.max_bounces=4; bpy.context.scene.render.threads_mode='FIXED'; bpy.context.scene.render.threads=th
import traceback; T=time.time(); n=0
for a in sys.argv[5:]:
    b,f=a.split(':'); q=BT[b]
    try: F.frame(lerp(q['start'],q['end'],float(f))); shoot(f'{o}/{b}_{float(f):.2f}.jpg'); n+=1
    except Exception as e: print('FAIL',a,repr(e)); traceback.print_exc(limit=-2)
print('sec/frame',round((time.time()-T)/max(1,n),2))
