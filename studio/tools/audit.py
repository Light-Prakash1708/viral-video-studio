import json,subprocess,sys
import numpy as np
from PIL import Image,ImageDraw
V,ids,fr,out=sys.argv[1],sys.argv[2].split('+'),[float(x) for x in sys.argv[3].split(',')],sys.argv[4]
S=json.load(open('/root/growkaz-stickman-studio/'+(sys.argv[5] if len(sys.argv)>5 else 'projects/pom1')+'/story/shots.json'))['shots']
T=[(f"{s['id']} {f}",round((s['start']+(s['end']-s['start'])*f)*24)) for s in S if any(s['id'].startswith(i) for i in ids) for f in fr]
w,h,c=480,270,len(fr) if len(fr)>3 else len(fr)*2
sel='+'.join(f'eq(n,{n})' for _,n in T)
raw=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f"select='{sel}',scale={w}:{h}",'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
A=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3); im=Image.new('RGB',(c*(w+4),((len(A)+c-1)//c)*(h+4)))
for k,a in enumerate(A):
    q=Image.fromarray(a); ImageDraw.Draw(q).text((4,2),T[k][0],fill=(255,0,255)); im.paste(q,((k%c)*(w+4),(k//c)*(h+4)))
im.save(out,quality=88); print(out,len(A))
