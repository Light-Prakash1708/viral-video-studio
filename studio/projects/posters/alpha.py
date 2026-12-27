import numpy as np; from PIL import Image
P='/root/growkaz-stickman-studio/projects/ctest/build/stills/'
b=np.asarray(Image.open(P+'20.5s_20.50.png').convert('RGB')).astype(np.float32)/255; w=np.asarray(Image.open(P+'21.5s_21.50.png').convert('RGB')).astype(np.float32)/255
a=1-np.clip((w-b).mean(2),0,1); c=np.where(a[...,None]>1e-3,b/np.maximum(a[...,None],1e-3),0)
ys,xs=np.where(a>.02); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; m=24; y0=max(0,y0-m); x0-=m; x1+=m
o=np.dstack([np.clip(c,0,1),a])[y0:y1,x0:x1]; Image.fromarray((o*255+.5).astype(np.uint8),'RGBA').save('/root/blend/poster/couple.png'); print(o.shape, a.shape,(x0,x1,y0,y1))
