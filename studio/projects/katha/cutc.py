# islands of speech in the character takes; then named cuts -> vo_raw
import numpy as np,subprocess,json,sys,wave,glob,os
S=24000
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def isl(x,gap=.45):
    h=240; e=np.array([np.sqrt((x[j:j+h]**2).mean()) for j in range(0,len(x),h)]); on=np.where(e>max(.004,e.max()*.03))[0]; o=[]
    for j in on:
        if o and (j-o[-1][1])*.01<gap: o[-1][1]=j
        else: o.append([j,j])
    return [(round(a*.01,2),round(b*.01+.01,2)) for a,b in o if b-a>8]
if __name__=='__main__':
    if len(sys.argv)<2:
        for f in sorted(glob.glob('el/*.mp3')):
            if 'hari' in f: continue
            x=rd(f); print(os.path.basename(f)[:-4],round(len(x)/S,2),isl(x))
    else:
        for l in open(sys.argv[1]):
            if not l.strip(): continue
            i,f,a,b=l.split(); x=rd(f'el/{f}.mp3')[int((float(a)-.05)*S if float(a)>.05 else 0):int((float(b)+.18)*S)]; n=min(360,len(x)//4); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); o=wave.open(f'vo_raw/{i}.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(S); o.writeframes((x.clip(-1,1)*32767).astype('<i2').tobytes()); o.close(); print(i,round(len(x)/S,2))
