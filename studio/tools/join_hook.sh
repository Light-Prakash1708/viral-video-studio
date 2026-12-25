set -e; name=$1; K=$2; old=$3; out=$4; W=~/media/jh_$name; M=~/media/master; F=$M/${old}_final1080.mp4
SS=$(python3 -c "print(f'{$K/24+.01:.4f}')")
ffmpeg -y -v error -i $W/h.mp4 -c copy -video_track_timescale 24000 $W/h2.mp4
ffmpeg -y -v error -ss $SS -i $F -map 0:v -c copy -avoid_negative_ts make_zero -video_track_timescale 24000 $W/r2.mp4
printf "file '%s'\nfile '%s'\n" $W/h2.mp4 $W/r2.mp4 > $W/l.txt
ffmpeg -y -v error -f concat -safe 0 -i $W/l.txt -i $W/a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -video_track_timescale 24000 -movflags +faststart $out
