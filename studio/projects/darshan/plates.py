# paintings -> film plates: 1) ink-safe upscale (realesr-animevideov3), 2) depth (Depth Anything V2 small), 3) split into far + near layers with the hidden part painted in
import sys,os,json,glob,time,numpy as np,cv2,torch,torch.nn as nn
from PIL import Image
torch.set_num_threads(int(os.environ.get('TH','4'))); SRC=os.environ.get('SRC','/root/paint/out/bg'); A='/root/growkaz-stickman-studio/projects/darshan/assets/'; O=A+'plates/'; os.makedirs(O,exist_ok=True); TW,TH=2208,1262
class SR(nn.Module):
    def __init__(s,nf=64,nc=16,up=4):
        super().__init__(); b=[nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)]
        for _ in range(nc): b+=[nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        b+=[nn.Conv2d(nf,3*up*up,3,1,1)]; s.body=nn.ModuleList(b); s.u=nn.PixelShuffle(up); s.up=up
    def forward(s,x):
        o=x
        for l in s.body: o=l(o)
        return s.u(o)+nn.functional.interpolate(x,scale_factor=s.up,mode='nearest')
sr=SR(); d=torch.load('/root/paint/m/realesr-animevideov3.pth',map_location='cpu'); sr.load_state_dict(d.get('params_ema') or d.get('params') or d); sr.eval()
from transformers import AutoImageProcessor,AutoModelForDepthEstimation
dp=AutoImageProcessor.from_pretrained('/root/paint/m/depth'); dm=AutoModelForDepthEstimation.from_pretrained('/root/paint/m/depth').eval()
# near-layer cut per painting: depth value (0 far .. 1 near) above which things belong to the near layer; None = keep in one piece
CUT=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/cuts.json')) if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/cuts.json') else {}
def gf(I,p,r,e):
    b=lambda x:cv2.boxFilter(x,-1,(r,r)); mI,mp=b(I),b(p); a=(b(I*p)-mI*mp)/(b(I*I)-mI*mI+e); c=mp-a*mI; return b(a)*I+b(c)
man=json.load(open(A+'plates.json')) if os.path.exists(A+'plates.json') else {}
for f in sorted(glob.glob(SRC+'/*.png')):
    n=os.path.basename(f)[:-4]; cut=CUT.get(n,.62); sig=[os.path.getmtime(f),cut]
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    if man.get(n,{}).get('sig')==sig and not sys.argv[1:]: continue
    t=time.time(); im=np.asarray(Image.open(f).convert('RGB')); up=A+'up_'+n+'.png'
    with torch.inference_mode():
        x=torch.from_numpy(im.astype(np.float32)/255).permute(2,0,1)[None]; y=sr(x)[0].clamp(0,1).permute(1,2,0).numpy()
    big=cv2.resize(y,(TW,TH),interpolation=cv2.INTER_AREA); 
    with torch.inference_mode(): z=dm(**dp(images=Image.fromarray(im),return_tensors='pt')).predicted_depth[0].numpy()
    z=cv2.resize(z,(TW,TH),interpolation=cv2.INTER_CUBIC); lo,hi=np.percentile(z,[2,98]); z=np.clip((z-lo)/(hi-lo),0,1).astype(np.float32); cv2.imwrite(A+'depth_'+n+'.jpg',cv2.resize((z*255).astype(np.uint8),(552,315)))
    Image.fromarray((big*255+.5).astype(np.uint8)); far=big; has=False
    if cut is not None:
        m=np.clip((z-cut)/.05+.5,0,1); g=cv2.cvtColor(big,cv2.COLOR_RGB2GRAY); m=np.clip(gf(g,m,13,2e-4),0,1); m=np.where(m<.05,0,m); m=cv2.GaussianBlur(m,(0,0),1.1); share=float(m.mean())
        if .015<share<.7:
            has=True; k=4; s=cv2.resize(big,(TW//k,TH//k),interpolation=cv2.INTER_AREA); h=(cv2.dilate(cv2.resize(m,(TW//k,TH//k)),np.ones((7,7)))>.04).astype(np.uint8); q=cv2.inpaint((s*255).astype(np.uint8),h,9,cv2.INPAINT_TELEA).astype(np.float32)/255; q=cv2.resize(cv2.GaussianBlur(q,(0,0),1.6),(TW,TH),interpolation=cv2.INTER_CUBIC); w=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),3)[...,None]; far=big*(1-w)+q*w
            Image.fromarray(np.dstack([(big*255+.5).astype(np.uint8),(m*255+.5).astype(np.uint8)]),'RGBA').save(O+n+'_near.webp',quality=93,method=3)
    Image.fromarray((np.clip(far,0,1)*255+.5).astype(np.uint8)).save(O+n+'_far.webp',quality=93,method=3); 
    # painted flames: small, bright, warm spots. the film makes each of them flicker
    hs=cv2.cvtColor(cv2.resize((big*255).astype(np.uint8),(1104,631),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2HSV); fm=((hs[...,0]>9)&(hs[...,0]<34)&(hs[...,1]>70)&(hs[...,2]>238)).astype(np.uint8); cnt,_,st,ce=cv2.connectedComponentsWithStats(cv2.morphologyEx(fm,cv2.MORPH_CLOSE,np.ones((3,3)))); L=[(int(st[i,4]),round(ce[i][0]/1104,4),round(ce[i][1]/631,4),round(float(st[i,3])/631,4)) for i in range(1,cnt) if 8<=st[i,4]<=900 and st[i,3]<60 and st[i,2]<46 and st[i,3]>=.7*st[i,2]]; 
    def ring(l): # a flame lights what is around it: the ring must be warm, not leaves or sky
        x,y=int(l[1]*1104),int(l[2]*631); q=max(9,int(l[3]*631*1.1)); w=hs[max(0,y-q):y+q,max(0,x-q):x+q].reshape(-1,3); w=w[w[:,2]<225]; return len(w)>30 and np.mean((w[:,0]>3)&(w[:,0]<24)&(w[:,1]>95))>.52
    L=[l[1:] for l in sorted(L,reverse=True) if ring(l)][:26]
    man[n]=dict(near=has,sig=sig,lamps=L,v=int(time.time())); json.dump(man,open(A+'plates.json','w')); print(n,'near' if has else 'flat','%.2f'%(share if cut is not None else 0),'%.0f s'%(time.time()-t),flush=True)
