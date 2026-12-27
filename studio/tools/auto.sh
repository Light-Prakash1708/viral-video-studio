# auto.sh PROJECT NEXT : when PROJECT's voice is complete, hold NEXT's voice, build timeline + sound, lay out check sheets
cd ~/growkaz-stickman-studio; X=$1; P=projects/$X; PY=~/voicekit/.venv/bin/python; N=$(grep -c '||' $P/script.txt)
while [ $(ls $P/vo/*.wav.json 2>/dev/null | wc -l) -lt $N ]; do sleep 3; pgrep -f "tts_qwen.py $P|q_sark|q_punch" >/dev/null || { [ $(ls $P/vo/*.wav.json 2>/dev/null | wc -l) -lt $N ] && echo "VOICE STOPPED EARLY" && exit 1; }; done
[ -n "$2" ] && (for i in $(seq 1 60); do pkill -STOP -f "tts_qwen.py projects/$2"; sleep 2; done) &
$PY $P/build.py 2>&1 | tail -3 && $PY $P/music.py && $PY audio/mix.py --project $P 2>&1 | tail -4
E0=$(python3 -c "import json;print(json.load(open('$P/story/shots.json'))['duration'])"); T=$(python3 -c "
t=.4
o=[]
while t<$E0-.2: o.append('%.2f'%t); t+=2
print(','.join(o))"); node render.mjs --project $P --scale .28 --stills $T --format jpeg 2>&1 | grep -iE "error" | sort | uniq -c | head
ls $P/build/stills/*s_*.jpeg | awk -F_ '{print $NF" "$0}' | sort -n | cut -d' ' -f2 > /tmp/claude-0/s/898210679818/scratchpad/l_$X.txt; K=$(wc -l < /tmp/claude-0/s/898210679818/scratchpad/l_$X.txt); split -l 54 /tmp/claude-0/s/898210679818/scratchpad/l_$X.txt /tmp/claude-0/s/898210679818/scratchpad/l_${X}_; i=0; for f in /tmp/claude-0/s/898210679818/scratchpad/l_${X}_*; do i=$((i+1)); montage -label '%t' $(cat $f) -tile 9x -geometry 280x+3+3 ~/media/ch/${X}_s$i.jpg; rm $f; done; echo "AUTO $X stills $K sheets $i $(date +%T)"
