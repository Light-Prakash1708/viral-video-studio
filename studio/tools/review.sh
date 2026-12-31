#!/bin/bash
# review.sh VIDEO.mp4 [OUT_FOLDER] [LINES.json] : everything to check on a finished film, in one command, about a minute.
#   review.txt     size and format, decode errors, loudness and peak, black, frozen, flashing or flickering moments, cuts, words that can't be understood
#   motion_N.jpg   ten pictures of every second, in reading order. Look at all of them: jumps, clipped things, letters on faces, captions that stay too long
#   cuts.jpg       the last picture before and the first after every cut
V="$1"; O="${2:-${V%.*}_review}"; J="$3"; mkdir -p "$O"; T="$O/review.txt"; : > "$T"; PY=~/voicekit/.venv/bin/python; [ -x $PY ] || PY=python3
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V"); R=$(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0:s=x "$V"); W=${R%x*}; H=${R#*x}; [ "$H" -gt "$W" ] && { TW=104; COL=20; } || { TW=208; COL=10; }
( ffprobe -v error -show_entries format=duration,size:stream=codec_name,codec_tag_string,width,height,r_frame_rate,pix_fmt,sample_rate -of compact "$V" | sed 's/|/  /g'; echo "decode errors: $(ffmpeg -v error -i "$V" -f null - 2>&1 | wc -l)" ) > "$O/.a" &
( ffmpeg -hide_banner -nostats -i "$V" -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|LRA:|Peak:" | tail -3 | tr -s ' ' | tr '\n' ' '; echo; ffmpeg -hide_banner -nostats -i "$V" -vf "scale=270:-2,blackdetect=d=0.12:pix_th=0.06,freezedetect=n=-68dB:d=0.5" -an -f null - 2>&1 | grep -oE "black_start:[0-9.]+ black_end:[0-9.]+|freeze_start: [0-9.]+|freeze_duration: [0-9.]+" ) > "$O/.b" &
( $PY - "$V" "$O" <<'P'
import sys, subprocess, numpy as np
V, O = sys.argv[1:3]; h = 96; r = subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',V],capture_output=True,text=True).stdout.strip().split(','); w = int(int(r[0])*h/int(r[1]))//2*2; a, b = map(int, r[2].split('/')); fps = a/b
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f'scale={w}:{h},format=gray','-f','rawvideo','-'],capture_output=True).stdout, np.uint8).reshape(-1, h, w).astype(np.float32); m = x.mean((1,2)); d = np.abs(np.diff(x, axis=0)).mean((1,2)); q = lambda t: '%.2f' % (t/fps)
c = [i+1 for i in range(2, len(d)-2) if d[i] > 14 and d[i] > 3.2*np.median(d[max(0,i-6):i+7])+2]; C = []
for i in c:
    if not C or i - C[-1] > fps*.2: C.append(i)
print(len(C), 'hard cuts at', ' '.join(q(i) for i in C[:60])); L = np.diff([0]+C+[len(x)])/fps; print('longest stretch without a hard cut: %.1f s' % L.max())
j = np.diff(m); f = [i for i in range(3, len(j)-3) if j[i]*j[i+1] < 0 and min(abs(j[i]), abs(j[i+1])) > 9 and abs(m[i]-m[i+2]) < 4]; f and print('LOOK  single flashing frames at', ' '.join(q(i+1) for i in f[:20]))
k = [i for i in range(4, len(x)-4) if np.abs((x[i-1]+x[i+1])/2-x[i]).mean() > 6 and np.abs(x[i-1]-x[i+1]).mean() < 2.5]; k and print('LOOK  one frame that does not fit its neighbours at', ' '.join(q(i) for i in k[:20]))
s = int(fps*1.5); still = [i for i in range(0, len(d)-s, s) if d[i:i+s].mean() < .12]; still and print('LOOK  almost nothing moves around', ' '.join(q(i) for i in still[:20]))
open(O+'/.cuts','w').write(' '.join('%d %d' % (i-1, i) for i in C[:48]))
P
) > "$O/.c" 2>&1 &
( N=$(awk -v d=$D 'BEGIN{print int((d+11.999)/12)}'); for i in $(seq 0 $((N-1))); do echo $i; done | xargs -P 2 -I{} bash -c 'ffmpeg -v error -y -ss $(( {} * 12 )) -t 12 -i "'"$V"'" -vf "fps=10,scale='$TW':-2,tile='$COL'x'$((120/COL))':padding=2" -frames:v 1 "'"$O"'/motion_$(printf %02d {}).jpg"' ) &
( [ -f "$J" ] && $PY - "$V" "$J" <<'P'
import sys, json, re, difflib
from faster_whisper import WhisperModel
n = lambda s: re.sub(r"[^\w']", '', s.lower()); L = json.load(open(sys.argv[2]))['lines']; H = [n(w.word) for g in WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2).transcribe(sys.argv[1], beam_size=3, word_timestamps=True)[0] for w in g.words]; T = [(n(w[0]), l['id']) for l in L for w in l['words']]; ok = {b.b+k for b in difflib.SequenceMatcher(None, H, [t for t, _ in T], autojunk=False).get_matching_blocks() for k in range(b.size)}; print('%d of %d words understood in the finished sound' % (len(ok), len(T))); [print('  not heard as written:', i, ' '.join(t for k, (t, j) in enumerate(T) if j == i and k not in ok)) for i in dict.fromkeys(j for k, (_, j) in enumerate(T) if k not in ok)]
P
) > "$O/.d" 2>/dev/null &
wait; F=$(cat "$O/.cuts" 2>/dev/null | tr ' ' '\n' | sed 's/.*/eq(n,&)/' | paste -sd+); [ -n "$F" ] && [ "$F" != "eq(n,)" ] && ffmpeg -v error -y -i "$V" -vf "select='$F',scale=$TW:-2,tile=${COL}x$(( (96 + COL - 1) / COL )):padding=2" -fps_mode passthrough -frames:v 1 "$O/cuts.jpg"
cat "$O/.a" "$O/.b" "$O/.c" "$O/.d" > "$T"; rm -f "$O/.a" "$O/.b" "$O/.c" "$O/.d" "$O/.cuts"; cat "$T"; ls "$O" | tr '\n' ' '; echo
