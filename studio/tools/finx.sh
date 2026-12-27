# finx.sh PROJECT OUTDIR NAME : full HD render, join sound, YouTube-ready encode (kept under ~130 MB)
cd ~/growkaz-stickman-studio; P=projects/$1; B=$P/build; D=/home/user/viral-video-studio/deliverables/$2; mkdir -p $D
node render.mjs --project $P --scale 1 --workers 4 --format jpeg --crf 13 --preset veryfast > ~/media/ch/r_$1.log 2>&1; tail -4 ~/media/ch/r_$1.log
S=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $B/video_silent.mp4); R=$(python3 -c "print(min(2600,int(125*8000/float('$S'))-170))")
ffmpeg -y -v error -i $B/video_silent.mp4 -i $B/mix.wav -vf format=yuv420p,setsar=1 -c:v libx264 -profile:v high -level 4.0 -preset medium -crf 21 -maxrate ${R}k -bufsize $((R*3))k -g 48 -bf 2 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -tag:v avc1 -c:a aac -b:a 160k -ar 48000 -movflags +faststart -map_metadata -1 -shortest $D/$3.mp4; ls -la $D/$3.mp4; echo FINX $1 $(date +%T)
