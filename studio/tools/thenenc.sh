# thenenc.sh PROJECT OUTDIR NAME : wait for the running HD render, then join sound and encode
while pgrep -f "render.mjs --project projects/$1 " > /dev/null; do sleep 2; done; tail -3 ~/media/ch/r_$1.log; bash ~/media/ch/enc.sh $1 $2 $3 ${4:-medium}; echo THENENC
