import numpy as np,sys; from PIL import Image,ImageDraw,ImageFont,ImageFilter
O=sys.argv[1]; W,H=1920,1080; r=np.random.default_rng(5); D='/root/blend/poster/'; C=lambda *c:np.array(c,np.float32)
def L(f): return np.asarray(Image.open(D+f).convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)/255
B=lambda a,s:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s))).astype(np.float32)/255
S=lambda a,b:1-(1-a)*(1-np.clip(b,0,1)); Y,X=np.mgrid[0:H,0:W].astype(np.float32)
b,w=L('ab.png'),L('aw.png'); a=np.clip((1-np.clip((w-b).mean(2),0,1)-.02)/.96,0,1); col=np.clip(b/np.maximum(a,.02)[...,None],0,1); A=a[...,None]
# the zoo hill from the film, at night, out of focus, one warm lamp behind them
z=L('zoo.png'); x=B(z,9); l=x.mean(2,keepdims=True); x=(x*.35+l*.65)*C(.20,.27,.52)*1.25; g=np.exp(-(((X-1400)/520)**2+((Y-430)/430)**2))[...,None]; x=S(x,g*C(1.,.55,.16)*.80); g2=np.exp(-(((X-1400)/250)**2+((Y-380)/230)**2))[...,None]; x=S(x,g2*C(1.,.82,.46)*.55)
for a0,wd_,k in((-.52,.05,.16),(-.30,.035,.12),(.22,.05,.14),(.46,.04,.12),(-.05,.03,.10)):   # rays
    an=np.arctan2(X-1400,Y+260); m=np.exp(-((an-a0*.75)/wd_)**2)*np.clip(1-Y/1080,0,1); x=S(x,m[...,None]*C(1.,.78,.42)*k)
x*=1-.45*B(a,36)[...,None]; x=S(x,(np.clip(B(a,18)*1.6,0,1)*(1-a))[...,None]*C(1.,.66,.20)*.70)
sh=lambda m,dx,dy:np.roll(np.roll(m,dx,1),dy,0); rim=B(np.clip(a-sh(a,-7,11),0,1),2.6)*a+B(np.clip(a-sh(a,8,10),0,1),2.6)*a*.6; cool=B(np.clip(a-sh(a,10,-2),0,1),2.4)*a
c=np.clip(col*np.clip(1.10-.00055*np.hypot(X-1420,(Y-380)*1.1),.6,1.12)[...,None],0,1); c=S(c,rim[...,None]*C(1.,.82,.42)*.95); c=S(c,cool[...,None]*C(.40,.58,1.)*.45); c=c*.55+(3*c**2-2*c**3)*.45; o=x*(1-A)+c*A
# dust in the light
R=Image.new('L',(W,H),0); d=ImageDraw.Draw(R)
for i in range(150): p,q,s=r.uniform(820,W),r.uniform(0,H*.9),r.uniform(1,4.5); d.ellipse([p-s,q-s,p+s,q+s],fill=int(r.uniform(60,190)))
o=S(o,(np.asarray(R.filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32)/255*np.exp(-(((X-1400)/560)**2+((Y-420)/480)**2)))[...,None]*C(1,.86,.55)*.8)
o*=1-.62*np.clip((1000-X)/800,0,1)[...,None]; o*=(1-.5*np.clip(((X-1150)/1250)**2+((Y-500)/780)**2-.35,0,1))[...,None]; o*=1-.35*np.clip((Y-880)/200,0,1)[...,None]; o=np.clip(o+r.normal(0,.010,(H,W,1)),0,1); im=Image.fromarray((o*255).astype(np.uint8))
F=D+'anton.ttf'
def word(im,s,x0,base,width,fill,glow):
    f=ImageFont.truetype(F,400); bb=f.getbbox(s,anchor='ls'); f=ImageFont.truetype(F,int(400*width/(bb[2]-bb[0]))); bb=f.getbbox(s,anchor='ls'); M=Image.new('L',(W,H),0); ImageDraw.Draw(M).text((x0-bb[0],base),s,font=f,fill=255,anchor='ls'); K=Image.new('L',(W,H),0); ImageDraw.Draw(K).text((x0-bb[0],base),s,font=f,fill=255,anchor='ls',stroke_width=12)
    im=Image.composite(Image.new('RGB',(W,H),'#05050f'),im,K.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(min(255,v*1.5)*.92))); q=np.asarray(im).astype(np.float32)/255; q=S(q,(np.asarray(M.filter(ImageFilter.GaussianBlur(24))).astype(np.float32)/255)[...,None]*C(*glow)); t=np.clip((Y-(base+bb[1]))/(-bb[1]),0,1)[...,None]; cc=C(*fill[0])*(1-t)+C(*fill[1])*t; m=(np.asarray(M).astype(np.float32)/255)[...,None]; print(s,base+bb[1]); return Image.fromarray((np.clip(q*(1-m)+cc*m,0,1)*255).astype(np.uint8))
im=word(im,'NOT HIS',66,560,745,((1,1,1),(.86,.90,1)),(.10,.14,.26)); im=word(im,'MOTHER',66,832,745,((1,.42,.30),(.95,.12,.14)),(.42,.06,.05)); im.save(O,quality=94,subsampling=0)
