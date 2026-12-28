# prep.py names... : raw painting -> film asset. people/objects: 2x ink upscale + cut-out; backgrounds: upscale to 2208 wide + a soft copy for focus pulls
import sys,os,json,time,numpy as np,torch,torch.nn as nn
from PIL import Image,ImageFilter
torch.set_num_threads(2); A=os.environ.get('AS','/root/growkaz-stickman-studio/projects/khunia/assets/'); os.makedirs(A,exist_ok=True); GLASS={'cab_front':[(.5,.45),(.35,.4),(.65,.4)],'cab_side':[(.5,.4),(.35,.35),(.7,.35)]}; BG={'s_track','s_van','s_station','s_platform','s_tiger','s_local','s_red','s_grass','s_room','n_under','l_house','l_hall','l_window','road1','road2','road3','side1','side2','cab_back','cab_front','cab_side','road','bg_road','stone','crossing','bridge','rain12','morning','top','gorge_down'}
class SR(nn.Module):
    def __init__(s,nf=64,nc=16,up=4):
        super().__init__(); b=[nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)]
        for _ in range(nc): b+=[nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        b+=[nn.Conv2d(nf,3*up*up,3,1,1)]; s.body=nn.ModuleList(b); s.u=nn.PixelShuffle(up); s.up=up
    def forward(s,x):
        o=x
        for l in s.body: o=l(o)
        return s.u(o)+nn.functional.interpolate(x,scale_factor=s.up,mode='nearest')
sr=SR(); d=torch.load('/root/paint/m/realesr-animevideov3.pth',map_location='cpu',weights_only=True); sr.load_state_dict(d.get('params_ema') or d.get('params') or d); sr.eval()
def up(I,w,h):
    x=torch.from_numpy(np.asarray(I).astype('f4')/255).permute(2,0,1)[None]
    with torch.inference_mode(): y=sr(x)[0].clamp(0,1).permute(1,2,0).numpy()
    return Image.fromarray((y*255+.5).astype('u1')).resize((w,h),3)
PALE={'her_up','him_up','couple_hitch','hand','claw'}; ERASE={'s_wrist':[[(373.0, 569.5), (362.0, 585.5), (351.0, 604.5), (347.0, 613.0), (335.0, 630.5), (325.5, 645.0), (325.5, 695.0), (350.0, 695.0), (388.0, 645.0), (388.5, 610.0), (385.5, 575.0), (377.5, 569.0)]],'s_guard_face':[[(0, 0), (160, 0), (160, 162), (168, 204), (202, 269), (200, 339), (210, 361), (0, 361)]],'s_guard':[[(505,1135),(530,1105),(780,1050),(780,1125),(560,1150),(540,1158),(525,1140)],[(519, 1127), (513, 1113), (562, 1096), (643, 1075), (778, 1048), (778, 1119), (670, 1136), (562, 1159), (557, 1167), (550, 1154), (539, 1140)],[(374, 1138), (400, 1127), (424, 1121), (430, 1143), (400, 1147), (368, 1151)]],'couple_hitch':[[(0,768),(250,768),(246,800),(222,825),(205,838),(208,896),(0,896)],[(374,768),(374,800),(398,821),(415,838),(415,857),(452,857),(452,838),(474,823),(500,800),(503,768)],[(592,768),(592,800),(622,823),(652,838),(652,857),(832,857),(832,768)],[(0,857),(832,857),(832,896),(0,896)],[(416,792),(452,792),(450,857),(418,857)],[(284,796),(334,796),(330,857),(288,857)],[(528,796),(556,796),(552,857),(530,857)],[(654,768),(832,768),(832,896),(654,896)]],'him_up':[[(312,1036),(396,1036),(398,1062),(410,1088),(312,1094)],[(464,1036),(600,1020),(600,1110),(520,1106),(500,1082),(472,1064)]],'her_up':[[(558,1005),(767,985),(767,1215),(558,1215)],[(484,1040),(600,1000),(600,1148),(530,1142),(498,1118)],[(362,1098),(441,1092),(446,1156),(366,1156)]]}; FULL={'her_up','him_up','couple_hitch','couple_alive','tr1','tr2','tr3','tr4','bu1','bu2','sumo_r','sumo_f','claw','gud','hand','wheel','h_tuli','h_mum','h_papa','h_bunty'}; HOLES={'s_guard','mum','tuli','tuli_scream','tuli_smile','b_tuli','raj','bunty','bunty_s','papa','papa_s','dadi'}; F=A+'crop.json'; M=json.load(open(F)) if os.path.exists(F) else {}
for n in sys.argv[1:]:
    t=time.time(); I=Image.open(f'raw/{n}.png').convert('RGB'); w,h=I.size
    if n in BG:
        R=up(I,2208,round(2208*h/w))
        if n in GLASS:
            import cv2; C=np.asarray(R); Z=cv2.GaussianBlur(C,(0,0),1.2); HH,WW=C.shape[:2]; mask=np.zeros((HH+2,WW+2),'u1')
            for fx,fy in GLASS[n]: 
                q=(int(fx*WW),int(fy*HH)); 
                if not mask[q[1]+1,q[0]+1]: cv2.floodFill(Z.copy(),mask,q,0,(3,3,3),(3,3,3),4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
            m=cv2.erode(mask[1:-1,1:-1],None); m=cv2.dilate(m,np.ones((5,5),'u1')); al=255-cv2.GaussianBlur(m,(0,0),1.2); Image.fromarray(np.dstack([C,al]),'RGBA').save(A+n+'.webp',quality=90,alpha_quality=96); M[n]=dict(bg=1,k=2208/w,x=0,y=0); print(n,'glass %.2f'%(m>0).mean()); continue
        R.save(A+n+'.webp',quality=90); R.resize((1104,R.size[1]//2),1).filter(ImageFilter.GaussianBlur(9)).save(A+n+'_b.webp',quality=88); M[n]=dict(bg=1,k=2208/w,x=0,y=0,w=R.size[0],h=R.size[1]); M[n+'_b']=dict(bg=1,k=1104/w,x=0,y=0)
    else:
        import cv2; k=1.6; W,H=round(w*k),round(h*k); U=up(I,W,H); C=np.asarray(U).astype('f4')/255; Z=cv2.GaussianBlur((C*255).astype('u1'),(0,0),1.1); mask=np.zeros((H+2,W+2),'u1'); fl=4|(255<<8)|cv2.FLOODFILL_MASK_ONLY
        lum=Z.min(2)
        for p in [(x,0) for x in range(0,W,9)]+[(0,y) for y in range(0,int(H*(.9 if n in FULL else .6)),9)]+[(W-1,y) for y in range(0,int(H*(.9 if n in FULL else .6)),9)]+([(x,H-1) for x in range(0,W,9)] if n in FULL else []):
            if mask[p[1]+1,p[0]+1]==0 and lum[p[1],p[0]]>(120 if n in FULL else 62): cv2.floodFill(Z,mask,p,0,(2,2,2),(2,2,2),fl)
        b0=mask[1:-1,1:-1]>0; bgc=np.median(C[b0],0); near=(np.abs(C-bgc).max(2)<(.075 if n in HOLES else .05))&~b0; nl,lb,st,_=cv2.connectedComponentsWithStats(near.astype('u1'),connectivity=4)
        for q in range(1,nl):
            if st[q,4]>(26 if n in HOLES else 260) and (n in FULL or n in HOLES): b0|=lb==q                                   # daylight between arms, legs and hair
        b1=b0.astype('u1'); far=cv2.distanceTransform(1-b1,cv2.DIST_L2,5); loc=cv2.blur(C*b1[...,None],(41,41))/np.maximum(cv2.blur(b1.astype('f4'),(41,41)),1e-3)[...,None]; dk=np.clip((loc-C)/np.maximum(loc-.06,.05),0,1).mean(2); a=np.where(b0,0,np.where(far<4.5,np.clip(np.maximum(dk*1.08,(far-2.)/2.5),0,1),1)).astype('f4'); a=cv2.GaussianBlur(a,(0,0),.7); a[b0&(cv2.distanceTransform(b1,cv2.DIST_L2,5)>2)]=0
        q=a[...,None]; fg=np.where(q>.02,(C-(1-q)*loc)/np.maximum(q,.02),0).clip(0,1); fg=np.where(q<.98,np.minimum(fg,C),fg)
        if n.startswith('shawl'): op=cv2.dilate(cv2.morphologyEx((a>.5).astype('u1'),cv2.MORPH_OPEN,np.ones((13,13),'u1')),np.ones((9,9),'u1')); a=a*cv2.GaussianBlur(op.astype('f4'),(0,0),.8)
        for poly in ERASE.get(n,[]): cv2.fillPoly((ab:=a.copy()),[np.round(np.array(poly)*k).astype('i4')],0); a=cv2.GaussianBlur(np.minimum(a,ab),(0,0),.8)*(ab>0)
        if n in PALE:                                                                              # dead skin: lift the grey mid tones of the skin towards ash blue, leave ink, hair and cloth
            L1=fg.max(2); sa=(fg.max(2)-fg.min(2))/np.maximum(L1,.02); mk=np.clip((L1-.16)/.08,0,1)*np.clip((.66-L1)/.1,0,1)*np.clip((.34-sa)/.1,0,1); mk=cv2.GaussianBlur(mk.astype('f4'),(0,0),1.6)[...,None]; tg=np.clip((L1[...,None]*1.75+.06),0,.93)*np.array([.86,.94,1.],'f4'); fg=fg*(1-mk)+tg*mk
        ys,xs=np.where(a>.06); m=8; x0,x1,y0,y1=max(0,xs.min()-m),min(W,xs.max()+m),max(0,ys.min()-m),min(H,ys.max()+m); R=Image.fromarray((np.dstack([fg,a])[y0:y1,x0:x1]*255+.5).astype('u1'),'RGBA'); R.save(A+n+'.webp',quality=91,alpha_quality=96); pm=np.asarray(R).astype('f4'); pm[...,:3]*=pm[...,3:]/255; q2=Image.fromarray(np.dstack([np.asarray(Image.fromarray(pm[...,c].astype('u1')).resize((R.size[0]//3,R.size[1]//3),1).filter(ImageFilter.GaussianBlur(5))) for c in range(4)])); z=np.asarray(q2).astype('f4'); z[...,:3]=np.where(z[...,3:]>1,z[...,:3]*255/np.maximum(z[...,3:],1),0).clip(0,255); Image.fromarray(z.astype('u1'),'RGBA').save(A+n+'_b.webp',quality=85); M[n]=dict(k=k,x=int(x0),y=int(y0),w=R.size[0],h=R.size[1])
    print(n,M[n],'%.0f s'%(time.time()-t),flush=True)
json.dump(M,open(F,'w'),indent=0)
