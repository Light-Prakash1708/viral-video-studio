# check.sh : decode test, loudness, black/frozen frames, joins of the patches, and the words, each on the finished file
O=/home/user/viral-video-studio/deliverables/plane-toilet-short/He_Flushed_The_Ring_Plane_Toilet_Short_1080x1920.mp4; S=/tmp/claude-0/s/898210679818/scratchpad
(echo "decode errors: $(ffmpeg -v error -i $O -f null - 2>&1 | wc -l)"; ffmpeg -hide_banner -nostats -i $O -vf "blackdetect=d=0.15:pix_th=0.06,freezedetect=n=-70dB:d=0.4" -an -f null - 2>&1 | grep -E "black_start|freeze_start|freeze_dur" | cut -c1-140) &
(ffmpeg -hide_banner -nostats -i $O -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|LRA:|Peak:" | tail -3 | tr '\n' ' ') &
for t in 126 240 500 576 600 624 912 936 1188 1212 1546 1560 1690 1704 1888 1904 2076 2208 2298 2314 2400 2424 3384; do echo "$((t-1)) $t"; done > $S/j.txt
wait; echo; ffprobe -v error -show_entries format=duration,size:stream=codec_name,codec_tag_string,profile,width,height,r_frame_rate,pix_fmt,nb_frames,sample_rate -of compact $O
