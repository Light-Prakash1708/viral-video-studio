import numpy as np,sys; from PIL import Image,ImageDraw,ImageFont,ImageFilter
MODE,O=sys.argv[1:3]; W,H=1920,1080; r=np.random.default_rng(5); D='/root/blend/poster/'
def L(f,size=(W,H)): return np.asarray(Image.open(D+f).convert('RGB').resize(size,Image.LANCZOS)).astype(np.float32)/255
def B(a,s):
    if a.ndim==2: return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s))).astype(np.float32)/255
    return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s))).astype(np.float32)/255
S=lambda a,b:1-(1-a)*(1-np.clip(b,0,1)); Y,X=np.mgrid[0:H,0:W].astype(np.float32); C=lambda *c:np.array(c,np.float32)
b,w=L('cb.png'),L('cw.png'); a=1-np.clip((w-b).mean(2),0,1); a=np.clip((a-.02)/.96,0,1); col=np.clip(b/np.maximum(a,.02)[...,None],0,1); A=a[...,None]
if MODE=='house':
    q=.86; hs=Image.open(D+'house.png').convert('RGB'); hw,hh=int(W*q*1.0),int(H*q); hs=hs.resize((hw,hh),Image.LANCZOS); bg=Image.new('RGB',(W,H),'#070a20'); ox,oy=(W-hw)//2,int(452-556*q); big=Image.open(D+'house.png').convert('RGB').resize((W+260,H+146),Image.LANCZOS).filter(ImageFilter.GaussianBlur(26)); bg.paste(big,(-130,oy-60)); m=np.clip(np.minimum((np.mgrid[0:hh,0:hw][1])/170,(hw-1-np.mgrid[0:hh,0:hw][1])/170),0,1); bg.paste(hs,(ox,oy),Image.fromarray((m*255).astype(np.uint8))); x=np.asarray(bg).astype(np.float32)/255
    x=B(x,.6); hx=np.clip((x[...,0]-x[...,2]-.30)/.25,0,1)*np.clip((x.mean(2)-.33)/.12,0,1); hx=B(hx,3)[...,None]; pool=np.exp(-(((X-960)/330)**2+((Y-420)/330)**2))[...,None]; x=np.clip(x*(1-hx)+x*hx*((1-pool)*C(.80,.52,.26)+pool*C(1.12,1.06,1.0)),0,1); br=x*np.clip((x.mean(2,keepdims=True)-.42)/.3,0,1); x=S(x,B(br,22)*.30); x=S(x,B(br,110)*C(.55,.34,.16)); gc=(960,430)
else:
    x=B(L('bg.png'),5)*C(.40,.47,.74); g=np.exp(-(((X-960)/420)**2+((Y-470)/380)**2))[...,None]; x=S(x*1.0,g*C(.95,.50,.14)*.62); gc=(960,470)
# lift the couple off the background: dark contact shadow, then a gold halo
x*=1-.55*B(a,60)[...,None]*np.clip(1.25-np.abs(X-960)/420,0,1)[...,None]*0-.0; x*=1-.42*np.clip(B(a,34)-a*0,0,1)[...,None]
halo=np.clip(B(a,16)*1.6,0,1)*(1-a); x=S(x,halo[...,None]*C(1.,.66,.20)*.62)
# light on them: warm from the middle, cool falloff outside
d=np.hypot((X-gc[0])/760,(Y-gc[1])/640); k=np.clip(1.18-.30*d,.72,1.2)[...,None]; c=np.clip(col*k,0,1); side=np.where(X<960,1,-1); al=a
def sh(m,dx,dy): return np.roll(np.roll(m,dx,1),dy,0)
inner=np.where(X<960,np.clip(al-sh(al,-13,5),0,1),np.clip(al-sh(al,13,5),0,1)); inner=B(inner,2.4)*al; outer=np.where(X<960,np.clip(al-sh(al,9,4),0,1),np.clip(al-sh(al,-9,4),0,1)); outer=B(outer,2.2)*al
c=S(c,inner[...,None]*C(1.,.80,.38)*1.05); c=S(c,outer[...,None]*C(.42,.62,1.)*.55); c=c*.6+(3*c**2-2*c**3)*.4+.015
o=x*(1-A)+c*A
# rain in front and behind
R=Image.new('L',(W,H),0); dr=ImageDraw.Draw(R)
for i in range(430): p,q_=r.uniform(-60,W+60),r.uniform(-60,H); l=r.uniform(26,64); dr.line([p,q_,p-l*.16,q_+l],fill=int(r.uniform(50,140)),width=2 if r.random()<.3 else 1)
o=S(o,(np.asarray(R.filter(ImageFilter.GaussianBlur(.7))).astype(np.float32)/255*.42*(1-.55*a))[...,None]*C(.9,.95,1))
# floor of shadow for the words, vignette, grain
o*=1-.90*np.clip((Y-690)/230,0,1)[...,None]**1.1*C(1,.97,.90); v=1-.5*np.clip(((X-960)/1180)**2+((Y-470)/830)**2-.35,0,1); o*=v[...,None]; o=np.clip(o+r.normal(0,.010,(H,W,1)),0,1); im=Image.fromarray((o*255).astype(np.uint8))
F=D+'anton.ttf'; f=ImageFont.truetype(F,100); T=[('FINANCIAL',((1,1,1),(.86,.90,1)),(.10,.14,.26)),('NIHILISM',((1,.42,.30),(.95,.12,.14)),(.42,.06,.05))]; gap=.26; wd=lambda s,ff:ff.getbbox(s,anchor='ls')[2]-ff.getbbox(s,anchor='ls')[0]; sz=int(100*1770/(wd(T[0][0],f)+wd(T[1][0],f)+gap*100)); f=ImageFont.truetype(F,sz); tot=wd(T[0][0],f)+wd(T[1][0],f)+gap*sz; x0=(W-tot)/2; base=1002
for s,fill,glow in T:
    bb=f.getbbox(s,anchor='ls'); M=Image.new('L',(W,H),0); ImageDraw.Draw(M).text((x0-bb[0],base),s,font=f,fill=255,anchor='ls'); K=Image.new('L',(W,H),0); ImageDraw.Draw(K).text((x0-bb[0],base),s,font=f,fill=255,anchor='ls',stroke_width=12); im=Image.composite(Image.new('RGB',(W,H),'#05050f'),im,K.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(min(255,v*1.5)*.92))); z=np.asarray(im).astype(np.float32)/255; z=S(z,(np.asarray(M.filter(ImageFilter.GaussianBlur(24))).astype(np.float32)/255)[...,None]*C(*glow)); t=np.clip((Y-(base+bb[1]))/(-bb[1]),0,1)[...,None]; cc=C(*fill[0])*(1-t)+C(*fill[1])*t; m=(np.asarray(M).astype(np.float32)/255)[...,None]; im=Image.fromarray((np.clip(z*(1-m)+cc*m,0,1)*255).astype(np.uint8)); x0+=wd(s,f)+gap*sz
im.save(O,quality=94,subsampling=0); print(sz,base+bb[1])
