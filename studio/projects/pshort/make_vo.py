# narrator take + the child's voice -> input/vo.wav and build/pw.json (every word with its time in the Short)
import json,subprocess,numpy as np,soundfile as sf
P='/root/growkaz-stickman-studio/projects/pshort'; S=48000
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
N=rd(P+'/el/narr.mp3'); C=rd('/root/growkaz-stickman-studio/projects/darshan/el/child.mp3')
T="He .16 .24|was .32 .56|seven, .76 1.44|when 1.52 1.6|he 1.68 1.76|watched 1.84 2.08|his 2.16 2.24|mother 2.32 2.56|turn 2.72 2.88|into 3 3.12|smoke. 3.2 3.68|For 4.56 4.72|three 4.84 4.96|thousand 5.12 5.52|years, 5.6 6.2|India 6.48 6.8|has 6.88 7.04|argued 7.12 7.52|over 7.6 7.76|that 7.88 8|one 8.08 8.32|question. 8.4 8.85|She 9.76 9.92|became 10 10.24|atoms, 10.32 10.96|said 11.04 11.2|one. 11.28 11.55|Atoms 12 12.32|never 12.4 12.64|die. 12.8 13.0|They 13.4 13.52|only 13.6 13.84|come 13.92 14|apart. 14.08 14.55|She 15.65 15.7|was 15.76 15.92|a 15.96 16|wave, 16.08 16.7|said 16.88 17.04|another. 17.2 17.55|And 18.06 18.16|waves 18.24 18.72|go 18.96 19.12|home. 19.2 19.55|She 20.93 20.97|is 21.04 21.28|ash, 21.36 21.92|laughed 22 22.24|a 22.28 22.32|third. 22.4 22.9|And 23.05 23.12|ash 23.28 23.6|does 23.68 23.84|not 23.92 24.08|come 24.16 24.32|back. 24.4 24.75|And 25.55 25.6|one 25.68 25.92|only 26 26.32|said, 26.4 26.7|bring 27.2 27.36|me 27.44 27.52|a 27.6 27.64|mustard 27.68 28.08|seed. 28.1 28.45|From 29.0 29.12|a 29.16 29.2|house, 29.28 29.8|where 29.92 30.08|nobody 30.16 30.56|has 30.64 30.8|ever 30.96 31.12|died. 31.2 31.6|So 32.6 32.8|he 32.88 33.04|walked. 33.2 33.55|And 34.05 34.16|he 34.24 34.4|asked. 34.48 34.95|Until 35.44 35.68|his 35.76 36|own 36.08 36.24|hair 36.32 36.64|turned 36.72 36.96|white. 37.04 37.45|Then, 38.5 38.82|one 39.12 39.28|morning, 39.36 39.78|at 40.16 40.24|the 40.28 40.32|same 40.48 40.72|river, 40.8 41.12|a 41.56 41.6|little 41.68 41.92|girl 42 42.32|looked 42.4 42.56|up 42.64 42.72|at 42.8 42.88|him. 42.9 43.1|And 44.2 44.24|this 44.32 44.48|time... 44.56 44.85|he 45.4 45.52|knew 45.6 45.76|what 45.84 46|to 46.08 46.16|say. 46.2 46.65"
W=[(a.rsplit(' ',2)[0],float(a.rsplit(' ',2)[1]),float(a.rsplit(' ',2)[2])) for a in T.split('|')]
SEG=[('n1',.08,3.9),('n2',4.45,9.15),('n3',9.66,14.8),('n4',15.48,19.75),('n5',20.12,24.95),('n6',25.4,31.8),('n7',32.45,37.65),('n8',38.34,43.4),('n9',44.05,46.67)]
AT=dict(n1=.30,n2=6.35,n3=11.05,n4=16.2,n5=20.45,n6=25.35,n7=31.95,n8=37.35,n9=44.6); CH=[('c1',0.0,1.62,4.55),('c2',4.60,5.80,42.75)]
END=51.2; O=np.zeros(int(END*S)); L=[]
def put(x,t,g=1.):
    x=x.copy(); k=int(.02*S); x[:k]*=np.linspace(0,1,k); x[-k*3:]*=np.linspace(1,0,k*3); a=int(t*S); O[a:a+len(x)]+=x*g
rms=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean()); R=rms(N)
for i,a,b in SEG:
    x=N[int(a*S):int(b*S)]; g=min(3.2,max(.8,R/rms(x))); put(x,AT[i],g); w=[(q,round(AT[i]+s-a,3),round(AT[i]+e-a,3)) for q,s,e in W if a<=s<b]; L.append(dict(id=i,start=w[0][1],end=w[-1][2],words=w)); print(i,w[0][1],w[-1][2],'%.2f'%g)
for i,a,b,t in CH:
    x=C[int(a*S):int(b*S)]; put(x,t,min(3,R/rms(x)*1.02)); n=['Where','did','she','go?']; d=b-a-.15; w=[(q,round(t+.05+k*d/4.2,3),round(t+.05+(k+1)*d/4.2-.03,3)) for k,q in enumerate(n)]; L.append(dict(id=i,start=t+.05,end=round(t+d,3),words=w)); print(i,w)
L.sort(key=lambda q:q['start']); O=O/np.abs(O).max()*.85; sf.write(P+'/input/vo.wav',O,S); json.dump(dict(end=END,lines=L),open(P+'/build/pw.json','w'))
