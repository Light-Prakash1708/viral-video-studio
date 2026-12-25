import subprocess,sys,numpy as np,os,json
H=os.path.expanduser('~'); run=lambda *a:subprocess.run(a,check=True,capture_output=True)
name,K,xa,rate,out=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4],sys.argv[5]
old={'pom1':'p1','pom2':'p2'}[name]; M=f'{H}/media/master'; W=f'{H}/media/jh_{name}'; os.makedirs(W,exist_ok=True)
SR=48000; L=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
a=L(f'{H}/growkaz-stickman-studio/projects/{name}/build/mix.wav').copy(); b=L(f'{H}/media/bk/{old}_old.wav'); n=min(len(a),len(b)); a,b=a[:n],b[:n]
s=slice(int((xa-6)*SR),int((xa+8)*SR)); g=float((a[s]*b[s]).sum()/(a[s]**2).sum()); print(name,'gain match %.3f dB'%(20*np.log10(g)))
i,j=int(xa*SR),int((xa+.25)*SR); w=np.ones(n,np.float32); w[j:]=0; w[i:j]=np.linspace(1,0,j-i); mix=a*g*w[:,None]+b*(1-w)[:,None]
print('peak',float(np.abs(mix[:j]).max())); mix=np.clip(mix,-.88,.88) if np.abs(mix[:j]).max()>.88 else mix
import wave
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',f'{W}/a.wav'],input=mix.astype(np.float32).tobytes(),check=True)
f=f'{M}/{old}_final1080.mp4'
run('ffmpeg','-y','-v','error','-i',f'{H}/media/hkhd_{name}.mp4','-an','-c:v','libx264','-preset','fast','-b:v',rate,'-maxrate','12000k','-bufsize','16000k','-profile:v','high','-pix_fmt','yuv420p','-g','48',f'{W}/h.mp4')
run('ffmpeg','-y','-v','error','-i',f'{W}/h.mp4','-c','copy','-bsf:v','h264_mp4toannexb','-f','h264',f'{W}/h.264')
run('ffmpeg','-y','-v','error','-ss',f'{K/24-.004:.4f}','-i',f,'-map','0:v','-c','copy','-bsf:v','h264_mp4toannexb','-f','h264',f'{W}/r.264')
with open(f'{W}/all.264','wb') as o:
    for q in ('h','r'): o.write(open(f'{W}/{q}.264','rb').read())
run('ffmpeg','-y','-v','error','-fflags','+genpts','-r','24','-i',f'{W}/all.264','-i',f'{W}/a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out)
