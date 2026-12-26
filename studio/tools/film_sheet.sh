# sc.sh "beat:frac beat:frac ..." out scale cols
cd ~/growkaz-stickman-studio; T=$(python3 - "$1" <<'P'
import json,sys
B={b['id']:b for b in json.load(open('projects/speedcam/story/shots.json'))['shots'][0]['beats']}
o=[]
for a in sys.argv[1].split():
    i,fr=a.split(':'); 
    for f in fr.split('+'): b=B[i]; o.append(round((b['start']+(b['end']-b['start'])*float(f))*30)/30)
print(','.join(f'{x:.3f}' for x in o))
P
)
D=$(mktemp -d); mkdir -p $D/p; for x in config.json story timeline scenes input; do ln -s ~/growkaz-stickman-studio/projects/speedcam/$x $D/p/$x; done
node render.mjs --project $D/p --scale ${3:-0.4} --stills $T --format jpeg 2>&1 | grep -v "^Wrote"; montage $(ls $D/p/build/stills/*s_*.jpeg | sort -t_ -k2 -n) -tile ${4:-6}x -geometry +4+4 $2
