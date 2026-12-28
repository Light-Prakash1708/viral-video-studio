# thenenc.sh PROJECT OUTDIR NAME : wait for the running HD render, then join sound and encode
L=~/media/ch/r_$1.log; while pgrep -f "render.mjs --project projects/$1 " > /dev/null; do if tr '\r' '\n' < $L | grep -q "^Done:"; then sleep 5; pkill -f "render.mjs --project projects/$1 "; fi; sleep 2; done; tail -3 $L; bash ~/media/ch/enc.sh $1 $2 $3 ${4:-medium}; echo THENENC
