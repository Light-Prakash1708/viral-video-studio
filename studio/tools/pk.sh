# pk.sh OUT.jpg COLS WIDTH from to step : frames straight from finished night-sky parts
O=$1; C=$2; W=$3; T=$(mktemp -d); cd ~/growkaz-stickman-studio/projects/akash/build/parts
python3 - $T $4 $5 $6 $W <<'P'
import sys,subprocess,os
T,a,b,s,W=sys.argv[1],*map(float,sys.argv[2:6]); t=a
while t<b:
    i=int(t//12.125); f='part_%03d.mp4'%i
    if os.path.exists(f): subprocess.run(['nice','ffmpeg','-v','error','-y','-ss','%.3f'%(t-i*12.125),'-i',f,'-frames:v','1','-vf','scale=%d:-2'%W,T+'/%05.1f.jpg'%t],stderr=subprocess.DEVNULL)
    t+=s
P
montage -label '%t' $T/*.jpg -tile ${C}x -geometry +3+3 $O; identify $O | cut -c1-80
