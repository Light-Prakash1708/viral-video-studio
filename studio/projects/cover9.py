from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
S='/root/growkaz-stickman-studio/projects/_st_cuba9/build/stills/'; bg=Image.open(S+'23.25s_23.25.jpeg').convert('RGB').resize((1080,1920)); ph=Image.open(S+'6.6s_6.60.jpeg').convert('RGB').resize((1080,1920)); W,H=1080,1920
base=Image.new('RGB',(W,H),(4,8,20)); f=bg.crop((90,760,990,1520)).resize((W,912),Image.LANCZOS); f=ImageEnhance.Contrast(f).enhance(1.06); m=Image.new('L',f.size,255); d=ImageDraw.Draw(m)
for i in range(220): d.line([(0,i),(W,i)],fill=int(255*(i/220)**1.3))
sky=bg.crop((0,0,1080,900)).resize((W,1200)); base.paste(sky,(0,0)); base.paste(f,(0,H-912),m)
# the phone, rising out of the fire
P=ph.crop((78,168,892,1290)); k=.92; pw,phh=int(P.width*k),int(P.height*k); M=Image.new('L',P.size,0); d=ImageDraw.Draw(M); d.polygon([(8,90),(20,36),(70,8),(110,4),(700,28),(752,44),(775,90),(792,1122),(22,1122)],fill=255); g=Image.new('L',P.size,255); d=ImageDraw.Draw(g)
for i in range(330): d.line([(0,P.height-330+i),(P.width,P.height-330+i)],fill=int(255*(1-i/330)**1.2))
M=ImageChops.multiply(M.filter(ImageFilter.GaussianBlur(2)),g); P=ImageEnhance.Brightness(P).enhance(1.18); P=P.resize((pw,phh),Image.LANCZOS).rotate(4,expand=True,resample=Image.BICUBIC); M=M.resize((pw,phh)).rotate(4,expand=True,resample=Image.BICUBIC); x,y=(W-P.width)//2,560
gl=Image.new('L',(W,H),0); gl.paste(M,(x,y)); gl=gl.filter(ImageFilter.GaussianBlur(46)); base=Image.composite(Image.new('RGB',(W,H),(96,170,255)),base,gl.point(lambda v:int(v*.55))); base.paste(P,(x,y),M)
F='/root/growkaz-stickman-studio/'; import subprocess; fnt='/root/blend/film/Anton.ttf'
d=ImageDraw.Draw(base)
def tx(s,y,z,c):
    ft=ImageFont.truetype(fnt,z); w=d.textlength(s,font=ft)
    while w>W-90: z-=2; ft=ImageFont.truetype(fnt,z); w=d.textlength(s,font=ft)
    l=Image.new('RGBA',(W,H)); q=ImageDraw.Draw(l); q.text(((W-w)/2,y),s,font=ft,fill=(0,0,0,255),stroke_width=16,stroke_fill=(0,0,0,255)); base.paste(l.filter(ImageFilter.GaussianBlur(10)),(0,0),l.filter(ImageFilter.GaussianBlur(10))); d.text(((W-w)/2,y),s,font=ft,fill=c,stroke_width=7,stroke_fill=(5,8,14))
tx('THIS TEXT CAME',70,186,(245,249,255)); tx('4 MINUTES LATE?',285,226,(255,182,72)) if 0 else tx('TOO LATE',262,290,(255,182,72))
base.save('/home/user/viral-video-studio/deliverables/cuba-short/Short_Cover_1080x1920.png'); base.resize((540,960)).save('/root/media/ch/cv.jpg')
