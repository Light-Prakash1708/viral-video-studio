# cut.py raw/x.png ... -> cut/x.webp : soft cut-outs with BiRefNet (MIT), colour cleaned at the edge so no grey rim is left
import sys,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
from pathlib import Path
o=ort.SessionOptions(); o.intra_op_num_threads=2; S=ort.InferenceSession('/root/ghostart/m/biref.onnx',o); n=S.get_inputs()[0].name
for f in sys.argv[1:]:
    I=Image.open(f).convert('RGB'); w,h=I.size; x=np.asarray(I.resize((1024,1024),3)).astype('f4')/255; x=(x-[.485,.456,.406])/[.229,.224,.225]; y=S.run(None,{n:x.transpose(2,0,1)[None].astype('f4')})[-1][0,0]; y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1.01 else y
    A=np.asarray(Image.fromarray((y*255).clip(0,255).astype('u1')).resize((w,h),3)).astype('f4')/255; C=np.asarray(I).astype('f4')/255; k=6; bg=np.median(np.concatenate([C[:k].reshape(-1,3),C[:,:k].reshape(-1,3),C[:,-k:].reshape(-1,3)]),0)
    d=np.abs(C-bg).max(2); A=np.maximum(A,0)*np.clip(np.maximum((d-.02)/.10,(A>.97)),0,1); a=A[...,None]; F=np.where(a>.02,(C-(1-a)*bg)/np.maximum(a,.02),0).clip(0,1)
    b=np.dstack([F,A]); ys,xs=np.where(A>.05); m=6; y0,y1,x0,x1=max(0,ys.min()-m),min(h,ys.max()+m),max(0,xs.min()-m),min(w,xs.max()+m); R=Image.fromarray((b[y0:y1,x0:x1]*255).astype('u1'),'RGBA'); p='/root/ghostart/cut/'+Path(f).stem; R.save(p+'.webp',quality=92,alpha_quality=95); print(Path(f).stem,R.size,'cover %.2f'%A.mean(),flush=True)
