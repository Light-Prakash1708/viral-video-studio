import numpy as np,sys; from PIL import Image,ImageDraw,ImageFont,ImageFilter
A,O=sys.argv[1:3]; W,H=1920,1080; T1,T2=(sys.argv[3:5]+['LOCKED','OUT'])[:2] if len(sys.argv)>4 else ('LOCKED','OUT'); im=Image.open(A).convert('RGB').resize((W,H),Image.LANCZOS); x=np.asarray(im).astype(np.float32)/255; r=np.random.default_rng(3)
B=lambda a,s:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s))).astype(np.float32)/255
S=lambda a,b:1-(1-a)*(1-np.clip(b,0,1))
lum=x.mean(2,keepdims=True); br=x*np.clip((lum-.42)/.3,0,1)
# light pouring out of the house towards us
cx,cy=1370,560; ray=np.zeros((H//2,W//2,3),np.float32); src=np.asarray(Image.fromarray((np.clip(br,0,1)*255).astype(np.uint8)).resize((W//2,H//2))).astype(np.float32)/255; yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32)
for k in range(28): q=1/(1+k*.032); X=np.clip(cx/2+(xx-cx/2)*q,0,W//2-1).astype(int); Y=np.clip(cy/2+(yy-cy/2)*q,0,H//2-1).astype(int); ray+=src[Y,X]*(1-k/28)**1.4
ray/=11; ray=np.asarray(Image.fromarray((np.clip(ray,0,1)*255).astype(np.uint8)).resize((W,H),Image.BICUBIC)).astype(np.float32)/255
hx=np.clip((x[...,0]-x[...,2]-.30)/.25,0,1)*np.clip((lum[...,0]-.33)/.12,0,1); hx=B(np.repeat(hx[...,None],3,2),2); YY,XX=np.mgrid[0:H,0:W].astype(np.float32); pool=np.exp(-(((XX-1240)/360)**2+((YY-520)/330)**2))[...,None]; warm2=(1-pool)*np.array([.93,.74,.42])+pool*np.array([1.16,1.13,1.16]); x=np.clip(x*(1-hx)+x*warm2*hx,0,1); br=x*np.clip((lum-.42)/.3,0,1)
out=S(x,B(br,12)*.16); out=S(out,B(br,80)*np.array([.34,.22,.11])); mask=1-np.clip((lum-.35)/.25,0,1); out=S(out,B(ray,5)*mask*np.array([.62,.42,.2])*.8)
# low mist
g=np.zeros((H,W),np.float32); n=np.asarray(Image.fromarray((r.random((9,24))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC)).astype(np.float32)/255; Y,X=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-((Y-905)/75)**2)*(.35+.65*n); warm=np.exp(-((X-1370)/620)**2)[...,None]; out=S(out,g[...,None]*(warm*np.array([.42,.26,.10])+(1-warm)*np.array([.06,.09,.20])))
# the couple, painted back on top at full colour, with a halo behind them and light on their edges
import json
q=json.load(open('/root/blend/poster/quad.json')); cp=Image.open('/root/blend/poster/couple.png').convert('RGBA'); pw,ph=cp.size
def coef(dst,src):
    A=[]; 
    for (u,v),(a,b) in zip(dst,src): A+= [[u,v,1,0,0,0,-a*u,-a*v],[0,0,0,u,v,1,-b*u,-b*v]]
    return np.linalg.solve(np.array(A,float),np.array(src,float).reshape(8))
pm=np.asarray(cp).astype(np.float32)/255; pm[...,:3]*=pm[...,3:]; cw=coef(q,[(0,0),(pw,0),(pw,ph),(0,ph)]); ch=[np.asarray(Image.fromarray(pm[...,k]).transform((W,H),Image.PERSPECTIVE,cw,Image.BICUBIC)) for k in range(4)]; al=np.clip(ch[3],0,1); rgb=np.clip(np.dstack(ch[:3]),0,1)/np.maximum(al,1e-3)[...,None]
G=lambda m,s:np.asarray(Image.fromarray(m.astype(np.float32)).filter(ImageFilter.GaussianBlur(s)) if False else Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s))).astype(np.float32)/255
halo=np.clip(G(al,46)*1.25,0,1)*(1-al); tight=np.clip(G(al,9)*1.5,0,1)*(1-al); out=S(out,halo[...,None]*np.array([.62,.50,.30])); out=S(out,tight[...,None]*np.array([.70,.62,.44]))
edge=np.clip(al-G(np.asarray(Image.fromarray((al*255).astype(np.uint8)).filter(ImageFilter.MinFilter(9))).astype(np.float32)/255,2.2),0,1)
grey=rgb.mean(2,keepdims=True); rgb=np.clip(grey+(rgb-grey)*1.16,0,1); rgb=np.clip(rgb*1.07+.012,0,1); rgb=S(rgb,edge[...,None]*np.array([1.,.86,.52])*.95); out=out*(1-al[...,None])+rgb*al[...,None]
# rain: far fine streaks and a few near ones, brighter where the light is
R=Image.new('L',(W,H),0); d=ImageDraw.Draw(R)
for i in range(520): a,b=r.uniform(-60,W+60),r.uniform(-60,H); l=r.uniform(24,62); d.line([a,b,a-l*.16,b+l],fill=int(r.uniform(50,150)),width=2 if r.random()<.3 else 1)
R1=np.asarray(R.filter(ImageFilter.GaussianBlur(.7))).astype(np.float32)/255; R=Image.new('L',(W,H),0); d=ImageDraw.Draw(R)
for i in range(46): a,b=r.uniform(0,W),r.uniform(-100,H); l=r.uniform(120,230); d.line([a,b,a-l*.16,b+l],fill=int(r.uniform(70,130)),width=5)
R2=np.asarray(R.filter(ImageFilter.GaussianBlur(3))).astype(np.float32)/255; lit=.35+.9*B(np.repeat(lum,3,2),40).mean(2); out=S(out,((R1*.55+R2*.42)*lit)[...,None]*np.array([.92,.95,1.]))
# grade: cool shadows, warm lights, dark left side for the words
l=out.mean(2,keepdims=True); out=np.clip(out,0,1); out=out*.55+(3*out**2-2*out**3)*.45; out=out*(1+.10*(l-.5))+np.array([-.012,.0,.022])*(1-l); out*=1-np.clip((900-X)/900,0,1)[...,None]*.34; v=1-.42*np.clip(((X-1080)/1250)**2+((Y-540)/760)**2-.25,0,1); out*=v[...,None]
out=np.clip(out+r.normal(0,.011,(H,W,1)),0,1); p=Image.fromarray((out*255).astype(np.uint8)).convert('RGB')
# words
F='/root/blend/poster/anton.ttf'
def word(s,x0,base,width,fill,glow):
    f=ImageFont.truetype(F,400); b=f.getbbox(s); f=ImageFont.truetype(F,int(400*width/(b[2]-b[0]))); b=f.getbbox(s,anchor='ls'); L=Image.new('L',(W,H),0); ImageDraw.Draw(L).text((x0-b[0],base),s,font=f,fill=255,anchor='ls'); sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).text((x0-b[0],base),s,font=f,fill=255,anchor='ls',stroke_width=16); global p
    p=Image.composite(Image.new('RGB',(W,H),'#04061a'),p,sh.filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(min(255,v*1.25)*.86))); a=np.asarray(p).astype(np.float32)/255; a=S(a,(np.asarray(L.filter(ImageFilter.GaussianBlur(26))).astype(np.float32)/255)[...,None]*np.array(glow)); top=base+b[1]; k=np.clip((Y-top)/(base-top),0,1)[...,None]; col=np.array(fill[0])*(1-k)+np.array(fill[1])*k; m=(np.asarray(L).astype(np.float32)/255)[...,None]; a=a*(1-m)+col*m; p=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); return top
word('FINANCIAL',58,520,772,((1,1,1),(.86,.90,1)),(.05,.08,.18)); word('NIHILISM',58,770,772,((1,.50,.36),(1,.13,.16)),(.34,.04,.05))
p.save(O,quality=94,subsampling=0)
