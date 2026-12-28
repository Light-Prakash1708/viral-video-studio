# patchenc.sh PROJECT OUTDIR NAME PATCHDIR "from to"... : put the corrected shots into the 48 fps picture, add the sound, write full + light copies in one pass
cd ~/growkaz-stickman-studio; PJ=$1; OD=$2; NM=$3; PD=$4; shift 4; L=~/media/ch/r_$PJ.log; while pgrep -f "render.mjs --project projects/$PJ .*--workers 4" > /dev/null; do if tr '\r' '\n' < $L | grep -q "^Done:"; then sleep 5; pkill -f "render.mjs --project projects/$PJ .*--workers 4"; fi; sleep 2; done
B=projects/$PJ/build; D=/home/user/viral-video-studio/deliverables/$OD; rm -rf "$HOME/growkaz-stickman-studio/projects/$PJ/build/parts"
python3 - "$B" "$D/$NM" "$PD" "$@" <<'P'
import sys,subprocess
B,O,PD,*R=sys.argv[1:]; q=lambda f,e:subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries',e,'-of','csv=p=0',f],text=True).strip()
N=int(q(B+'/video_silent.mp4','stream=nb_frames')); S=N/48; R=[tuple(round(float(x)*48) for x in r.split()) for r in R]; inp=['-i',B+'/video_silent.mp4','-i',B+'/mix.wav']; seg=[]; f=[]; cur=0; k=0; tr=[]
for i,(a,b) in enumerate(R):
    p=f'{PD}/p{i}.mp4'; n=int(q(p,'stream=nb_frames')); assert n>=b-a,(p,n,b-a); inp+=['-i',p]
    if a>cur: tr.append((cur,a)); seg.append(('s',len(tr)-1))
    seg.append(('p',i,b-a)); cur=b
if cur<N: tr.append((cur,N)); seg.append(('s',len(tr)-1))
f.append(f'[0:v]split={len(tr)}'+''.join(f'[z{i}]' for i in range(len(tr))))
for i,(a,b) in enumerate(tr): f.append(f'[z{i}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[s{i}]')
for i,(a,b) in enumerate(R): f.append(f'[{i+2}:v]trim=start_frame=0:end_frame={b-a},setpts=PTS-STARTPTS[p{i}]')
f.append(''.join(f'[{x[0]}{x[1]}]' for x in seg)+f'concat=n={len(seg)}:v=1,fps=48,format=yuv420p,setsar=1,split=2[A][C]'); f.append('[1:a]aresample=192000,alimiter=limit=0.8:attack=2:release=60:level=false,aresample=48000,asplit=2[a1][a2]')
def out(v,a,mb,ab,crf,name):
    r=int(mb*8000/S-ab); return ['-map',v,'-map',a,'-c:v','libx264','-profile:v','high','-level','4.2','-preset','medium','-crf',str(crf),'-maxrate',f'{r}k','-bufsize',f'{r*3}k','-g','96','-bf','2','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-tag:v','avc1','-c:a','aac','-b:a',f'{ab}k','-ar','48000','-movflags','+faststart','-map_metadata','-1','-shortest',name]
subprocess.check_call(['ffmpeg','-y','-v','error',*inp,'-filter_complex',';'.join(f),*out('[A]','[a1]',128,256,20,O+'.mp4'),*out('[C]','[a2]',78,192,23,O+'_light.mp4')])
for x in ('','_light'): print(x or 'full',q(O+x+'.mp4','stream=nb_frames'),'of',N)
P
ls -la $D/$NM*.mp4 | awk '{print $5,$9}'; echo "shot errors $(grep -ac 'shot error' $L)"; echo ENCODED $PJ $(date +%T)
