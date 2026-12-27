# swap the redrawn pieces into the finished film at its own keyframes; everything else stays bit for bit
import subprocess as sp,os,glob,hashlib
W='/root/media/kpatch/'; F='/home/user/viral-video-studio/deliverables/khunia-more-hindi/Khunia_More_1080p.mp4'; O=W+'video.mp4'
R=[(0.0,30.166667),(51.416667,56.916667),(89.791667,109.375),(129.625,139.833333),(265.5,279.666667),(315.083333,320.0)]
cuts=sorted({x for r in R for x in r if x>0}); [os.remove(f) for f in glob.glob(W+'seg_*.mp4')]
sp.run(['ffmpeg','-y','-v','error','-i',F,'-map','0:v','-c','copy','-f','segment','-segment_times',','.join('%.6f'%(c-.01) for c in cuts),'-reset_timestamps','1','-segment_format','mp4',W+'seg_%02d.mp4'],check=True)
n=lambda f:int(sp.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
ex=lambda f:sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=extradata_hash','-show_data_hash','md5','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip()
B=[0.0]+cuts; L=[]
for i,b in enumerate(B):
    s=W+'seg_%02d.mp4'%i; k=[j for j,r in enumerate(R) if abs(r[0]-b)<.001]
    if k: p=W+'e%d.mp4'%k[0]; print('swap',i,round(b,2),'old',n(s),'new',n(p),ex(s)==ex(p)); L.append(p)
    else: print('keep',i,round(b,2),n(s)); L.append(s)
open(W+'list.txt','w').write(''.join(f"file '{x}'\n" for x in L)); sp.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'list.txt','-c','copy','-video_track_timescale','12288',O],check=True); print('frames',n(O),'was',n(F))
