import cv2,numpy as np
p='raw/s_red.png'; I=cv2.imread(p); X=I[276:576,500:1020]; S=4; B=cv2.resize(X,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); f=520/1000*S
P=lambda q:np.round(np.array(q,float)*f-np.array([0,5*f])).astype('i4')
rng=np.random.default_rng(3)
gap=[(446,286),(462,318),(440,340),(452,372),(428,392),(414,446),(505,540),(530,500),(520,462),(552,440),(538,398),(566,372),(556,344)]
pit=B.copy(); cv2.fillPoly(pit,[P(gap)],(11,11,9)); B=pit
for i in range(26): # rubble in the pit
    x=rng.uniform(440,530); y=rng.uniform(420,520); r=rng.uniform(5,13); c=P([(x,y)])[0]
    if cv2.pointPolygonTest(P(gap).astype('f4'),(float(c[0]),float(c[1])),False)>r*f*.6: cv2.ellipse(B,tuple(int(v) for v in c),(int(r*f),int(r*f*.7)),0,0,360,(58,62,50),-1,cv2.LINE_AA); cv2.ellipse(B,tuple(int(v) for v in c),(int(r*f),int(r*f*.7)),0,0,360,(8,8,6),int(2.2*f),cv2.LINE_AA)
L=[(446,286),(462,318),(440,340),(452,372),(428,392),(414,446),(398,428),(410,378),(432,360),(424,332),(444,312)]; R=[(556,344),(566,372),(538,398),(552,440),(520,462),(530,500),(545,512),(536,470),(568,448),(555,405),(582,380)]
for q,c in ((L,(120,118,96)),(R,(92,96,78))): cv2.fillPoly(B,[P(q)],c,cv2.LINE_AA); cv2.polylines(B,[P(q)],True,(8,8,6),int(3*f),cv2.LINE_AA)
cv2.polylines(B,[P(gap)],True,(8,8,6),int(3*f),cv2.LINE_AA)
for a,b in (((470,300),(478,322)),((540,470),(552,462))): cv2.line(B,tuple(P([a])[0].tolist()),tuple(P([b])[0].tolist()),(8,8,6),int(2*f),cv2.LINE_AA)
n=rng.normal(0,5,X.shape[:2])[...,None]; I[276:576,500:1020]=(cv2.resize(B,(520,300),interpolation=cv2.INTER_AREA)+n*(cv2.absdiff(cv2.resize(B,(520,300),interpolation=cv2.INTER_AREA),X).max(2,keepdims=True)>12)).clip(0,255).astype('u1'); cv2.imwrite(p,I)
I=cv2.imread(p); S=3; f=1024/1500*S; B=cv2.resize(I,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); Q=lambda q:np.round(np.array(q,float)*f).astype('i4'); pit=[(735,614),(752,622),(757,652),(790,650),(808,662),(782,690),(802,722),(832,760),(856,800),(852,846),(676,846),(668,790),(690,744),(686,694),(704,660),(732,654)]
m=np.zeros(B.shape[:2],'u1'); cv2.fillPoly(m,[Q(pit)],255); yy=np.linspace(0,1,B.shape[0])[:,None]; k=np.clip((yy*844-610)/240,0,1)[...,None]; dark=np.array([24,25,19])*(1-k)+np.array([6,6,5])*k; a=(cv2.GaussianBlur(m,(0,0),1.5)/255.)[...,None]; B=(B*(1-a)+dark*a).astype('u1')
for i in range(0):
    x=rng.uniform(690,840); y=rng.uniform(690,840); r=rng.uniform(4,10); c=Q([(x,y)])[0]; v=int(58-24*(y-690)/150)
    if cv2.pointPolygonTest(Q(pit).astype('f4'),(float(c[0]),float(c[1])),True)>r*f: cv2.ellipse(B,(int(c[0]),int(c[1])),(int(r*f),int(r*f*.65)),0,0,360,(v,v+3,v-12),-1,cv2.LINE_AA); cv2.ellipse(B,(int(c[0]),int(c[1])),(int(r*f),int(r*f*.65)),0,0,360,(5,5,4),int(1.8*f),cv2.LINE_AA)
cv2.polylines(B,[Q(pit)],True,(6,6,5),int(2.4*f),cv2.LINE_AA); M=cv2.resize(cv2.dilate(m,np.ones((15,15),'u1')),(I.shape[1],I.shape[0]))[...,None]/255.; J=cv2.resize(B,(I.shape[1],I.shape[0]),interpolation=cv2.INTER_AREA); cv2.imwrite(p,(I*(1-M)+J*M).astype('u1'))
