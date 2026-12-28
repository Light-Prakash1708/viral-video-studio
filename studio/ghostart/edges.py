# edges.py names : cut the torn paper border off a painting and paint over what is left of it in the corners
import sys,os,shutil,numpy as np,cv2
for n in sys.argv[1:]:
    p=f'/root/ghostart/raw/{n}.png'; o=f'/root/ghostart/orig/{n}.png'
    if not os.path.exists(o): shutil.copy(p,o)
    I=cv2.imread(o); h,w=I.shape[:2]; L=I.min(2); m=(cv2.GaussianBlur(L,(0,0),1.5)>150).astype('u1'); k,lb,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); e=np.zeros_like(m)
    for q in range(1,k):
        x,y,ww,hh,a=st[q]
        if (x<=2 or y<=2 or x+ww>=w-2 or y+hh>=h-2) and a>30: e|=(lb==q).astype('u1')
    if n in ('s_track','s_station','s_grass','s_room','l_house','l_hall','l_window','s_room_a','s_room_b'): b=np.zeros_like(e); q=round(w*.045); b[:q]=1; b[-q:]=1; b[:,:q]=1; b[:,-q:]=1; e&=b        # only the rim: rails and lamps that touch the edge stay
    e=cv2.dilate(e,np.ones((13,13),'u1')); z=.034 if n[0]=='l' and n!='l_window' else .018; c=round(w*z); r=round(h*z); J=cv2.inpaint(I,e,9,cv2.INPAINT_TELEA); g=cv2.GaussianBlur(e.astype('f4'),(0,0),4)[...,None]; J=(J*(1-.45*g)).clip(0,255).astype('u1')
    J=cv2.resize(J[r:h-r,c:w-c],(w,h),interpolation=cv2.INTER_CUBIC); cv2.imwrite(p,J); print(n,'paper px',int(e.sum()))
