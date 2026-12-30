import sys,subprocess,numpy as np
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32); h=2400; r=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); db=20*np.log10(r+1e-5); k=max(1,len(db)//40); print(f'{f} {len(x)/24000:.1f}s step {k*.1:.1f}s:',' '.join('%d'%v for v in db[::k]))
