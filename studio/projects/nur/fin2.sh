# fin2.sh a-b a-b ... : render the changed pieces, put them into raw.mp4 frame by frame, encode for YouTube, review
cd ~/growkaz-stickman-studio; rm -f /root/media/nur/seg*.mp4 /root/media/nur/rv.log; bash ~/media/nur/seg.sh "$@"; cat ~/media/nur/seg.done
python3 - "$@" <<'P'
import sys,subprocess
R=[tuple(round(float(x)*48) for x in a.split('-')) for a in sys.argv[1:]]; N=int(open('/root/media/nur/N').read()); D='/root/media/nur/'
inp=['-i',D+'raw.mp4']; f=''; seq=''; k=0; p=0
for i,(a,b) in enumerate(R,1):
    n=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',D+f'seg{i}.mp4'],capture_output=True,text=True).stdout.strip()); assert n>=b-a,(i,n,b-a)
    inp+=['-i',D+f'seg{i}.mp4']
    if a>p: f+=f'[0:v]trim=start_frame={p}:end_frame={a},setpts=PTS-STARTPTS[v{k}];'; seq+=f'[v{k}]'; k+=1
    f+=f'[{i}:v]trim=start_frame=0:end_frame={b-a},setpts=PTS-STARTPTS[v{k}];'; seq+=f'[v{k}]'; k+=1; p=b
f+=f'[0:v]trim=start_frame={p}:end_frame={N},setpts=PTS-STARTPTS[v{k}];'; seq+=f'[v{k}]'; k+=1
f+=f'{seq}concat=n={k}:v=1[o]'
O='/home/user/viral-video-studio/deliverables/nur-jahan-tiger-short/Four_Tigers_Six_Bullets_Nur_Jahan_Short_1080x1920.mp4'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-i','projects/nur/build/mix.wav','-filter_complex',f,'-map','[o]','-map',f'{len(R)+1}:a','-c:v','libx264','-profile:v','high','-level','4.2','-b:v','11000k','-maxrate','24000k','-bufsize','40000k','-g','96','-bf','3','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-tag:v','avc1','-aq-mode','3','-preset','medium','-r','48','-c:a','aac','-aac_coder','fast','-b:a','256k','-ar','48000','-movflags','+faststart','-map_metadata','-1','-shortest',D+'final.mp4'],check=True)
subprocess.run(['mv',D+'final.mp4',O],check=True); print('encoded')
P
rm -rf /root/media/nur/rv; bash tools/review.sh /home/user/viral-video-studio/deliverables/nur-jahan-tiger-short/Four_Tigers_Six_Bullets_Nur_Jahan_Short_1080x1920.mp4 /root/media/nur/rv projects/nur/build/lines.json > /root/media/nur/rv.log 2>&1; cat /root/media/nur/rv/review.txt; echo done >> /root/media/nur/rv.log
