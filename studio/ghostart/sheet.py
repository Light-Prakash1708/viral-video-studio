# the sheet drawn over the head and the hand
import cv2,numpy as np
I=cv2.imread('/root/ghostart/raw/s_room_a.png'); S=4; h,w=I.shape[:2]; f=w/1000*S; B=cv2.resize(I,(w*S,h*S),interpolation=cv2.INTER_CUBIC).astype('f4'); rng=np.random.default_rng(5)
def sp(P,n=14,closed=True):
    P=np.array(P,float); N=len(P); o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=[P[(i+k)%N] if closed else P[min(max(i+k,0),N-1)] for k in (-1,0,1,2)]
        for u in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    if not closed: o.append(P[-1])
    return np.round(np.array(o)*f).astype('i4')
def patch(P,light,dark,axis):
    global B
    q=sp(P); m=np.zeros(B.shape[:2],'u1'); cv2.fillPoly(m,[q],255); m=(cv2.GaussianBlur(m,(0,0),2)/255.)[...,None]; yy,xx=np.mgrid[0:B.shape[0],0:B.shape[1]].astype('f4'); (x0,y0),(x1,y1)=np.array(axis)*f; t=(((xx-x0)*(x1-x0)+(yy-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2)).clip(0,1)[...,None]; C=np.array(light)*(1-t)+np.array(dark)*t; B=B*(1-m)+C*m; return q
def ink(P,wd,closed=False,c=(14,16,12)): 
    global B
    U=B.astype('u1').copy(); cv2.polylines(U,[sp(P,closed=closed)],closed,c,max(1,int(wd*f)),cv2.LINE_AA); B=U.astype('f4')
def shade(P,a):
    global B
    m=np.zeros(B.shape[:2],'u1'); cv2.fillPoly(m,[sp(P)],255); m=(cv2.GaussianBlur(m,(0,0),2.2*f)/255.)[...,None]*a; B=B*(1-m)+np.array([92,96,78])*m
def drape(P,soft,light,dark,axis,ramp=9):
    # sheet over a shape: hard at the top edge, melting into the painted sheet along "soft"
    global B
    m=np.zeros(B.shape[:2],'u1'); cv2.fillPoly(m,[sp(P)],255); z=np.full(B.shape[:2],255,'u1'); cv2.polylines(z,[sp(soft,closed=False)],False,0,2); d=cv2.distanceTransform(z,cv2.DIST_L2,5)/(ramp*f); m=(cv2.GaussianBlur(m,(0,0),1.6)/255.)*np.clip(d,0,1); m=m[...,None]
    yy,xx=np.mgrid[0:B.shape[0],0:B.shape[1]].astype('f4'); (x0,y0),(x1,y1)=np.array(axis)*f; t=(((xx-x0)*(x1-x0)+(yy-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2)).clip(0,1)[...,None]; B=B*(1-m)+(np.array(light)*(1-t)+np.array(dark)*t)*m
def fold(P,wd,a,c=(84,92,78)):
    global B
    m=np.zeros(B.shape[:2],'u1'); cv2.polylines(m,[sp(P,closed=False)],False,255,int(wd*f),cv2.LINE_AA); m=(cv2.GaussianBlur(m,(0,0),wd*.42*f)/255.)[...,None]*a; B=B*(1-m)+np.array(c)*m
TOP=[(480,247),(497,239),(511,231),(521,226),(529,219),(537,221),(546,224),(558,231),(568,242),(574,257),(576,274),(574,294)]
drape(TOP+[(556,296),(530,290),(505,276),(486,262)],[(480,252),(490,268),(508,280),(532,294),(556,300)],(216,236,238),(160,176,168),((516,226),(566,292)),7)
fold([(558,236),(567,254),(568,288)],9,.55); fold([(540,226),(546,244),(540,266),(546,290)],5,.42); fold([(524,230),(520,246),(506,262)],5,.4); fold([(498,243),(498,256),(508,270)],4,.3)
ink(TOP,2.4); ink([(541,240),(539,262),(544,284)],1.1); ink([(520,240),(514,254),(504,264)],1.1); ink([(562,250),(565,268),(563,290)],1.2)
HT=[(300,262),(312,253),(328,245),(346,240),(364,236),(382,234),(396,235)]
drape(HT+[(398,250),(384,268),(358,282),(330,290),(306,288),(296,276)],[(290,270),(306,292),(332,294),(362,286),(388,270),(402,250),(402,236)],(214,232,234),(172,190,184),((346,236),(340,290)),8)
fold([(384,238),(362,254),(330,276)],8,.42); fold([(350,241),(330,256),(308,272)],5,.35); fold([(396,240),(380,262),(356,282)],5,.3)
ink(HT,2.4); ink([(372,244),(352,260),(328,276)],1.1); ink([(340,248),(324,260),(310,270)],1.0)
J=cv2.resize(B.clip(0,255).astype('u1'),(w,h),interpolation=cv2.INTER_AREA).astype('f4'); d=(np.abs(J-I).max(2,keepdims=True)>10); J=J+rng.normal(0,4.5,(h,w,1))*d; cv2.imwrite('/root/ghostart/raw/s_room.png',J.clip(0,255).astype('u1'))
