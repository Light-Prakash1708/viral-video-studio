# face marks measured on the original paintings (lm.json) -> art.json in the coordinates of the cropped, enlarged cut-outs
import json,os,sys; PR=sys.argv[1] if len(sys.argv)>1 else 'projects/khunia'; A=PR+'/assets/'; M=json.load(open(A+'crop.json')); L=json.load(open(PR+'/lm.json')) if os.path.exists(PR+'/lm.json') else {}; O={}
for n,c in M.items():
    k,x,y=c['k'],c['x'],c['y']; d={}; l=dict(L.get(n,{})); 
    if 'like' in l: l={**L[l['like']],**{a:b for a,b in l.items() if a!='like'}}; l.pop('iris',None) if n.endswith(('_dead','_false')) else None; l.pop('eyes',None) if n.endswith(('_dead','_false')) else None
    P=lambda q:[q[0]*k-x,q[1]*k-y]
    if 'neck' in l: d['neck']=P(l['neck'])
    if 'face' in l: d['face']=P(l['face'])+[l['face'][2]*k,l['face'][3]*k]
    if 'eyes' in l: d['eyes']=[P(e)+[e[2]*k,e[3]*k]+e[4:] for e in l['eyes']]
    if 'mouth' in l: d['mouth']=P(l['mouth'])+[l['mouth'][2]*k]+l['mouth'][3:]
    if 'iris' in l: d['iris']=[P(e)+[e[2]*k] for e in l['iris']]
    if 'foot' in l: d['foot']=P(l['foot'])
    if 'headY' in l: d['headY']=l['headY']*k-y
    if 'seg' in l: d['seg']=[v*k-y for v in l['seg']]
    if 'jaw' in l: d['jaw']=l['jaw']*k
    for a in ('skin','lid','lip'): 
        if a in l: d[a]=l[a]
    for q,v in l.get('pts',{}).items(): d[q]=P(v)          # points on a cut-out, in its own pixels
    d.update(l.get('raw',{}))                              # points on a place, in frame coordinates
    O[n]=d
    if not c.get('bg') and os.path.exists(A+n+'_b.webp'): O[n+'_b']={}
json.dump(O,open(A+'art.json','w'),indent=0); print(len(O),'pieces')
