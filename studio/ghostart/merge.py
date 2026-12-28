# merge.py PROJECT dirs... : bring prepared paintings into a film
import json,shutil,glob,os,sys
A=f'/root/growkaz-stickman-studio/projects/{sys.argv[1]}/assets/'; f=A+'crop.json'; M=json.load(open(f)) if os.path.exists(f) else {}
for d in sys.argv[2:]:
    M.update(json.load(open(d+'/crop.json'))); [shutil.copy(x,A) for x in glob.glob(d+'/*.webp')]
json.dump(M,open(f,'w'),indent=0); print(len(M))
