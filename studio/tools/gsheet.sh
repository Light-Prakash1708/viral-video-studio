# gsheet.sh PROJECT frac out cols scale width from to : one still per cut of a film that lists its cuts
cd ~/growkaz-stickman-studio; P=projects/$1; C=$P/config.json; T=/tmp/claude-0/s/898210679818/scratchpad; cp $C $T/gs_$1.json; python3 -c "
import json; c=json.load(open('$C')); c['list']=1; json.dump(c,open('$C','w'))"; timeout 40 node render.mjs --project $P --scale .15 --stills 1 --format jpeg 2>&1 | grep -iE "error" | cut -c1-3000 > $T/gs_$1.txt; cp $T/gs_$1.json $C; grep -v CUTS $T/gs_$1.txt | sort -u | head
L=$(python3 -c "
import json,re
t=[float(x) for x in re.search(r'CUTS ([\d.,]+)',open('$T/gs_$1.txt').read()).group(1).split(',')]; t.append(json.load(open('$C'))['duration']); f=$2; q=[(a+(b-a)*f) for a,b in zip(t,t[1:])]; print(','.join('%.2f'%x for x in q[${7:-1}-1:${8:-999}]))"); echo "$L" | tr ',' '\n' | wc -l
rm -f $P/build/stills/*; timeout 100 nice node render.mjs --project $P --scale ${5:-.3} --stills $L --format jpeg 2>&1 | grep -iE "ERROR" | sort | uniq -c | sort -rn | head -12; cd $P/build/stills; montage $(ls *s_*.jpeg | sort -n) -tile ${4:-8}x -geometry ${6:-320}x+3+3 $3
