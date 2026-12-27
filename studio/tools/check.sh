# check.sh file.mp4 out.jpg : everything a phone, a Mac or YouTube could trip over, in about a minute
F=$1; ffprobe -v error -show_entries stream=codec_name,codec_tag_string,profile,level,width,height,pix_fmt,r_frame_rate,sample_rate,channels -show_entries format=duration,size -of compact $F
python3 -I - "$F" <<'P'
import sys,struct
f=open(sys.argv[1],'rb'); o=[]
while True:
    h=f.read(8)
    if len(h)<8: break
    n,t=struct.unpack('>I4s',h); k=8
    if n==1: n=struct.unpack('>Q',f.read(8))[0]; k=16
    o.append((t.decode(),n)); f.seek(n-k,1)
print(o)
P
(ffmpeg -hide_banner -i $F -map 0:a -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "I:|LRA:|Peak:" | tr -s ' ' | tr '\n' ' '; echo) &
(ffmpeg -hide_banner -v info -i $F -map 0:v -vf "scale=320:-1,blackdetect=d=0.6:pix_th=0.06,freezedetect=n=0.0006:d=2.5" -f null - 2>&1 | grep -E "black_start|freeze_(start|duration)|rror" | tr "\r" "\n" | grep -oE "(black_start|freeze_start|freeze_duration)[:=] ?[0-9.]+" | head -20) &
wait; N=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F); for k in 0 1 2 3; do (ffmpeg -y -v error -ss $(python3 -c "print($N*$k/4)") -t $(python3 -c "print($N/4)") -i $F -vf "fps=1/6,scale=300:-1,tile=8x3:padding=3" -frames:v 1 ${2%.jpg}_$k.jpg) & done; wait; montage ${2%.jpg}_?.jpg -tile 1x -geometry +0+0 $2
