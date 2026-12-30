# voice.sh : tighten -> level -> word times -> config
cd ~/growkaz-stickman-studio; P=projects/autono; Y=~/voicekit/.venv/bin/python; $Y tools/tighten.py $P $P/tighten.json vo_long | tr '\n' ';' ; rm -f /root/growkaz-stickman-studio/projects/autono/vo_raw/*; cp $P/vo_t/* $P/vo_raw/; $Y tools/vo_even.py $P; cp $P/vo_raw/*.json $P/vo/; for k in 0 1; do $Y tools/align3d.py autono $k 2 & done; wait; $Y tools/lines3d.py autono --head=0.08 --tail=0.10 | tail -1
~/qtts/v/bin/python tools/force3d.py autono 2>/dev/null
$Y projects/autono/shouts.py; echo
python3 - <<'P'
import json; p='projects/autono/config.json'; c=json.load(open(p)); c['aspect']='9:16'; c['fps']=48; json.dump(c,open(p,'w'),indent=1)
L=json.load(open('projects/autono/build/lines.json')); print(L['duration'])
for l in L['lines']: print(l['id'],round(l['start'],2),round(l['end'],2),' '.join('%s@%.2f'%(w[0],w[1]) for w in l['words']))
P
