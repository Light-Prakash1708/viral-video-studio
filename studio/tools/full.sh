# full.sh PROJECT STEP T0 T1 : contact sheets of a whole stretch, three processes
cd ~/growkaz-stickman-studio; rm -f /root/media/ch/full_$1_*.jpg
python3 - $2 $3 $4 > /tmp/claude-0/s/898210679818/scratchpad/ft.txt <<'P'
import sys; a,b,c=map(float,sys.argv[1:]); T=[]; t=b
while t<c: T.append('%.2f'%t); t+=a
n=-(-len(T)//3); print('\n'.join(','.join(T[i*n:(i+1)*n]) for i in range(3)))
P
i=0; while read L; do ( T=projects/_f$i; mkdir -p $T/build; rm -rf /root/growkaz-stickman-studio/$T/build/stills; for d in story scenes assets timeline input; do [ -e projects/$1/$d ] && ln -sfn ../$1/$d $T/$d; done; for f in projects/$1/build/*.json; do ln -sf ../../$1/build/$(basename $f) $T/build/; done; cp projects/$1/config.json $T/; nice node render.mjs --project $T --scale .3 --stills $L --format jpeg > ~/media/ch/full_$i.log 2>&1; montage -label '%t' $(find $T/build/stills -name "*s_*.jpeg" | awk -F's_' '{print $NF"|"$0}' | sort -n | cut -d'|' -f2) -tile 10x -geometry 300x+2+2 -pointsize 11 /root/media/ch/full_$1_$i.jpg; echo done $i ) & i=$((i+1)); done < /tmp/claude-0/s/898210679818/scratchpad/ft.txt; wait
