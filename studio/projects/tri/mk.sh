# mk.sh expr... : seconds from cut names
cd ~/growkaz-stickman-studio; node -e "
const fs=require('fs');let s=fs.readFileSync('projects/tri/scenes/parts/common.js','utf8');const L=JSON.parse(fs.readFileSync('projects/tri/build/lines.json')).lines,D=Object.fromEntries(L.map(l=>[l.id,l])),cl=x=>x.toLowerCase().replace(/[^a-z0-9']/g,'');const s1=i=>D[i].start,e1=i=>D[i].end,w1=(i,q,n=0)=>{const a=D[i].words.filter(x=>cl(x[0]).startsWith(q));return (a[n]||a[0])[1]};const b=s.match(/const m = \{\};([\s\S]*?)return m;/)[1];const m=new Function('w','s','e','const m={};'+b+'return m;')(w1,s1,e1);m.END=JSON.parse(fs.readFileSync('projects/tri/build/lines.json')).duration;fs.writeFileSync('/root/media/tri/marks.json',JSON.stringify(m));"
python3 -c "
import json,sys,re
m=json.load(open('/root/media/tri/marks.json')); print(','.join('%.3f'%(m[re.match(r'[A-Z0-9a-z]+',x)[0]]+float(x[len(re.match(r'[A-Z0-9a-z]+',x)[0]):] or 0)) for x in sys.argv[1:]))" "$@"
