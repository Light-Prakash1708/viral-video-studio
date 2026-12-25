import json,subprocess,sys,os
from PIL import Image,ImageDraw
P,frac,out=sys.argv[1],[float(x) for x in sys.argv[2].split(',')],sys.argv[3]; V=P+'/build/video_silent.mp4'
S=json.load(open(P+'/story/shots.json'))['shots']; T=[(s['id'],s['start']+(s['end']-s['start'])*f) for s in S for f in frac]
import numpy as np
fr={round(t*24):(i,t) for i,t in T}; sel='+'.join(f'eq(n,{n})' for n in sorted(fr))
w,h=384,216
raw=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f"select='{sel}',scale={w}:{h}",'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
A=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3); N=sorted(fr); per=40; c=5
for p in range(0,len(A),per):
    im=Image.new('RGB',(c*(w+4),((min(per,len(A)-p)+c-1)//c)*(h+4)))
    for k,a in enumerate(A[p:p+per]):
        q=Image.fromarray(a); ImageDraw.Draw(q).text((4,2),fr[N[p+k]][0],fill=(255,0,255)); im.paste(q,((k%c)*(w+4),(k//c)*(h+4)))
    im.save(f'{out}_{p//per}.jpg',quality=85)
print(len(A))
