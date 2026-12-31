# splice the re-rendered seconds into the main render, add the mix, encode QuickTime-safe H.264
import subprocess,os; H='/root/media/loo/'; R=[(126,240),(500,576),(600,624),(912,936),(1188,1212),(1546,1560),(1690,1704),(1888,1904),(2076,2208),(2298,2314),(2400,2424),(3384,3449)]; N=3449
D='/home/user/viral-video-studio/deliverables/plane-toilet-short/'; O=D+'He_Flushed_The_Ring_Plane_Toilet_Short_1080x1920.mp4'
X=[1,2,3,4,5,6,7,8,9,11,10,12]          # which seg file belongs to which range
for n,(a_,b_) in ((11,R[9]),(12,R[11])): subprocess.run(['bash',H+'one.sh',str(n),str(a_/48),str(b_/48)],check=True)
P=[]; a=0
for i,(x,y) in enumerate(R): P+=[('m',a,x),('s',i+1,y-x)]; a=y
P.append(('m',a,N)); m=[p for p in P if p[0]=='m']
F=f"[0:v]split={len(m)}"+''.join(f'[a{i}]' for i in range(len(m)))+';'; seq=''; k=0
for p in P:
    if p[0]=='m': F+=f'[a{k}]trim=start_frame={p[1]}:end_frame={p[2]},setpts=PTS-STARTPTS[p{k}];'; seq+=f'[p{k}]'; k+=1
    else: F+=f'[{p[1]}:v]trim=start_frame=0:end_frame={p[2]},setpts=PTS-STARTPTS[q{p[1]}];'; seq+=f'[q{p[1]}]'
F+=seq+f'concat=n={len(P)}:v=1[v]'; I=['-i',H+'raw.mp4']+sum([['-i',H+f'seg{X[i]}.mp4'] for i in range(len(R))],[])
subprocess.run(['ffmpeg','-v','error','-y',*I,'-i','/root/growkaz-stickman-studio/projects/loo/build/mix.wav','-filter_complex',F,'-map','[v]','-map',f'{len(R)+1}:a','-c:v','libx264','-profile:v','high','-level','4.2','-b:v','11000k','-maxrate','24000k','-bufsize','40000k','-g','96','-bf','3','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-tag:v','avc1','-aq-mode','3','-preset','medium','-r','48','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-map_metadata','-1','-shortest',O],check=True)
print(os.path.getsize(O)); print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_name,codec_tag_string,width,height,r_frame_rate,pix_fmt,nb_frames','-of','compact',O],capture_output=True,text=True).stdout)
