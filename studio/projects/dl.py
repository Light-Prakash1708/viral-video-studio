# dl.py : fetch chosen Commons files slowly, with licence and author read from each file page
import subprocess as sp,time,json,re,html,os,urllib.parse as U
D='/root/media/cuba/img/'; UA='ToonFilmResearch/1.0 (educational documentary)'
L=dict(l.split('|',1) for l in open('/root/media/cuba/list.txt').read().strip().split('\n')); C=json.load(open(D+'credits.json')) if os.path.exists(D+'credits.json') else {}
def get(u,o):
    for k in range(9):
        r=sp.run(['curl','-sSL','-m','60','-A',UA,'-o',o,'-w','%{http_code} %{content_type}',u],capture_output=True,text=True).stdout
        if r.startswith('200'): return r
        time.sleep(6+5*k)
    return r
for k,n in L.items():
    n=n.strip(); ext='.webm' if n.endswith('webm') else '.img'; f=D+k+ext
    if not os.path.exists(f) or os.path.getsize(f)<9000:
        r=get('https://commons.wikimedia.org/wiki/Special:FilePath/'+U.quote(n)+('' if ext=='.webm' else '?width=1920'),f)
        if not r.startswith('200'): print(k,'FAIL',r,flush=True); os.path.exists(f) and os.remove(f); continue
        time.sleep(3)
    if k not in C:
        p='/tmp/claude-0/s/898210679818/scratchpad/fp.html'; r=get('https://commons.wikimedia.org/wiki/File:'+U.quote(n),p); s=open(p,errors='ignore').read() if r.startswith('200') else ''
        g=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',x.group(1)))).strip()[:90] if x else ''
        C[k]=dict(file=n,by=g(re.search(r'(?s)id="fileinfotpl_aut"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>',s)),lic=g(re.search(r'(?s)class="licensetpl_short"[^>]*>(.*?)</span>',s)),src=g(re.search(r'(?s)id="fileinfotpl_src"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>',s))); json.dump(C,open(D+'credits.json','w'),indent=1,ensure_ascii=False); time.sleep(3)
    print(k,os.path.getsize(f)//1000,'KB',C[k]['lic'],'|',C[k]['by'][:50],flush=True)
print('DOWNLOADS DONE')
