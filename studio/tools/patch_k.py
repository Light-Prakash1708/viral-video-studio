import subprocess,re,json,bisect
R='/root/growkaz-stickman-studio/'; F='/home/user/viral-video-studio/deliverables/khunia-more-hindi/Khunia_More_1080p.mp4'; J=json.load(open(R+'projects/khunia/build/lines.json')); L={q['id']:q for q in J['lines']}; s=lambda i:L[i]['start']; e=lambda i:L[i]['end']
T=sorted(eval(m.group(1)) for m in re.finditer(r"^cut\(((?:[se]\('\w+'\)|[\d.]+)(?: [+-] [\d.]+)?), ",open(R+'projects/khunia/scenes/shots/film.js').read(),re.M))+[J['end']]
nx=lambda t:next(x for x in T if x>t+.02)
ch=[(0,nx(e('a6')+1.2)),(s('b5')-.3,nx(s('b5')-.3)),(s('c1')-1.9,nx(s('c4')+1.75)),(s('d4')-.27,nx(e('d5')+.25)),(s('h6')+.95,nx(s('h8')+1.6)),(e('i5')-1.18,nx(s('i6')-1.2))]
K=[float(x.split(',')[0]) for x in subprocess.run(['ffprobe','-v','error','-select_streams','v','-skip_frame','nokey','-show_entries','frame=pts_time','-of','csv=p=0',F],capture_output=True,text=True).stdout.split() if x.strip(',')]
out=[]
for a,b in ch: i=max(0,bisect.bisect_right(K,a+.001)-1); j=bisect.bisect_left(K,b-.001); out.append((K[i],K[j] if j<len(K) else J['end']))
m=[]
for a,b in out:
    if m and a<=m[-1][1]+.01: m[-1]=(m[-1][0],max(b,m[-1][1]))
    else: m.append((a,b))
print(json.dumps(m)); print([ (round(a,2),round(b,2)) for a,b in ch], 'seconds to draw',round(sum(b-a for a,b in m),1))
