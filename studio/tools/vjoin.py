import subprocess,sys,numpy as np
new,old,K=sys.argv[1],sys.argv[2],int(sys.argv[3])
p=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0',new],capture_output=True,text=True).stdout.split()
t=sorted(float(x.strip(',')) for x in p); d=np.diff(t); print(new.split('/')[-1],len(t),'frames; start',t[0],'step min/max',round(d.min(),5),round(d.max(),5))
def dec(f): # small decode of whole video
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-map','0:v','-vf','scale=64:36,format=gray','-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True); print('  decode errors:',r.stderr.decode()[:200] or 'none'); return np.frombuffer(r.stdout,np.uint8).reshape(-1,36,64).astype(np.int16)
a,b=dec(new),dec(old); print('  decoded',len(a),len(b)); n=min(len(a),len(b)); e=np.abs(a[:n]-b[:n]).mean((1,2)); print('  body difference after join: max %.3f'%e[K:].max(),'| last 15 frames before join: %.2f'%e[K-15:K].max())
