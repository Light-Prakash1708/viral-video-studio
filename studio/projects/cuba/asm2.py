import subprocess,sys
# asm2.py 1|full|light : the new film = newly drawn pieces + pieces of version 1, joined on whole frames (48 a second)
G='/root/media/cuba/seg/'; OLD=[('seg_000',0,7),('fix_007',0,3),('seg_000',10,27),('fix_037',0,6),('seg_000',43,17),('seg_060',0,42),('fix_102',0,8),('seg_060',50,10),('seg_120',0,29),('fix_149',0,4),('seg_120',33,27),('seg_180',0,37),('fix_217',0,6),('seg_180',43,17),('seg_240',0,60),('seg_300',0,60),('seg_360',0,60),('seg_420',0,60),('seg_480',0,47),('fix_527',0,9),('seg_480',56,4),('seg_540',0,60)]
F=48; NEW=[(0,22),(22,25),(25,40),(40,80),(135,140),(187,196),(200,204),(214,220),(244,249),(302,306),(386,387),(387,395),(395,412),(412,415),(415,417),(502,526)]; END=27526
S=[]; t=0
for f,a,d in OLD: S.append((t,t+d,f,a)); t+=d
def old(a,b):                                   # frames of version 1, a..b
    out=[]
    for x,y,f,s in S:
        p,q=max(a,x*F),min(b,y*F)
        if q>p: out.append((f,s*F+p-x*F,q-p))
    return out
P=[]; cur=0
for a,b in NEW+[(None,None)]:
    e=END if a is None else a*F
    if e>cur: sh=-432 if cur<510*F else 681; P+=old(cur-sh,e-sh)
    if a is None: break
    P.append(('v2_000',a*F,(b-a)*F) if a==25 else ('v2_386',(a-386)*F,(b-a)*F) if a in(386,395,415) else (f'v2_{a:03d}',0,(b-a)*F)); cur=b*F
if __name__=='__main__':
    print(len(P),'pieces',sum(p[2] for p in P),'frames'); 
    if sys.argv[1]=='list': [print(p) for p in P]; sys.exit()
    inp=[]
    for f,a,n in P: inp+=['-ss',f'{max(0,a/F-.004):.6f}','-i',G+f+'.mp4']
    n=len(P); fc=''.join(f'[{i}:v]trim=end_frame={P[i][2]},setpts=N/48/TB[v{i}];' for i in range(n))+''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0,fps=48,format=yuv420p,setsar=1[v]'
    X=lambda b:['-c:v','libx264','-profile:v','high','-level','4.2','-b:v',f'{b}k','-maxrate',f'{int(b*3.2)}k','-bufsize',f'{b*6}k','-g','96','-bf','3','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-tag:v','avc1','-aq-mode','3']
    D=END/F; B=int(131*8000/D)-200; O='/home/user/viral-video-studio/deliverables/cuba-film/'; mode=sys.argv[1]
    if mode=='1': cmd=['ffmpeg','-v','error','-stats','-y',*inp,'-filter_complex',fc,'-map','[v]',*X(B),'-preset','medium','-pass','1','-passlogfile','/root/media/cuba/x264v2','-an','-f','null','/dev/null']
    else:
        b=B if mode=='full' else int(78*8000/D)-200; name='Cuba_1_57_AM_v2_1080p.mp4' if mode=='full' else 'Cuba_1_57_AM_v2_1080p_light.mp4'
        cmd=['ffmpeg','-v','error','-stats','-y',*inp,'-i','/root/growkaz-stickman-studio/projects/cuba/build/mix.wav','-filter_complex',fc,'-map','[v]','-map',f'{n}:a',*X(b),'-preset','medium','-pass','2','-passlogfile','/root/media/cuba/x264v2','-af','aresample=192000,alimiter=limit=0.8:attack=2:release=60:level=false,aresample=48000','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-map_metadata','-1','-shortest',O+name]
    print(mode,'kbps',B,flush=True); sys.exit(subprocess.run(cmd).returncode)
