"""factgate.py PROJECT : does every factual line of the script have two different sources?

Reads PROJECT/script.txt (id | gap | who || text) or a plain text script, and PROJECT/sources.json, a list of
  {"line": "words copied from the script", "by": "Who says it, date", "url": "https://...", "words": "what it says there"}
  {"line": "...", "by": "story"}         made-up story, a joke, a question or an opinion: nothing to prove
  {"line": "...", "by": "repeats"}       only says again what an earlier line said
  {"text": "300+ MPH", "by": ...}        a number, date or place written on the picture needs a source as well
Two pages of one website are one source, and so are two articles that copy the same report. Two newspapers in one archive are two.
Ends with an error while a line is missing something, so it can stand in front of the voice step.   --new writes an empty sources.json
The idea comes from the 3D documentary skill by It's Renzo (MIT)."""
import sys, os, re, json
from urllib.parse import urlparse
P = sys.argv[1]; low = lambda s: re.findall(r'[^\W_]+', re.sub(r"['\u2018\u2019]", '', str(s or '').lower())); src = os.path.join(P, 'sources.json'); L = []
for l in open(os.path.join(P, 'script.txt'), encoding='utf-8'):
    l = l.strip()
    if not l or l[0] == '#': continue
    i, t = (l.split('|')[0].strip(), l.split('||', 1)[1]) if '||' in l else (str(len(L) + 1), l)
    for q in re.split(r'(?<=[.!?\u0964])\s+', re.sub(r'\s*\|\s*', ' ', t).strip()):
        if low(q): L.append((i, q))
if '--new' in sys.argv: json.dump([dict(line=q, by='', url='', words='') for _, q in L], open(src, 'x', encoding='utf-8'), indent=1, ensure_ascii=False); sys.exit(f'Wrote {src}. Fill in "by", "url" and "words", twice for every fact.')
if not os.path.isfile(src): sys.exit(f'There is no {src}. Make one with --new.')
W = []; of = []
for k, (_, q) in enumerate(L): w = low(q); W += w; of += [k] * len(w)
def who(e): h = urlparse(str(e.get('url') or '')).netloc.lower().split('.'); by = str(e.get('by') or ''); return re.split(r'[,(:;]|\d', by)[0].strip().lower(), '.'.join(h[-3 if len(h) > 2 and len(h[-1]) == 2 and len(h[-2]) < 5 else -2:]), bool(re.search(r'\d', by))
have = [[] for _ in L]; odd = []
for e in json.load(open(src, encoding='utf-8')):
    if e.get('text'):
        if not e.get('by') or not e.get('words'): odd.append(f'lettering "{e["text"]}" needs "by" and "words"')
        continue
    k = low(e.get('line')); at = next((i for i in range(len(W) - len(k) + 1) if W[i:i + len(k)] == k), None) if k else None
    if at is None: odd.append('not in the script: ' + str(e.get('line'))[:80]); continue
    n = who(e)
    if n[0] not in ('story', 'repeats') and not low(e.get('words')): odd.append(f'"{str(e.get("line"))[:50]}" from {n[0] or "?"} needs "words": what the source says'); continue
    for i in {q for q in of[at:at + len(k)] if of[at:at + len(k)].count(q) >= min(2, of.count(q))}: have[i].append(n)
two = lambda h: any(x[0] in ('story', 'repeats') for x in h) or any(a[0] != b[0] and (a[1] != b[1] or not a[1] or (a[2] and b[2])) for a in h for b in h if a[0] and b[0]); bad = [(i, q, sorted({x[0] for x in h if x[0]})) for (i, q), h in zip(L, have) if not two(h)]
for i, q, h in bad: print('ONE SOURCE' if h else 'NO SOURCE ', i, f'"{q}"', '   only ' + h[0] if h else '')
for q in odd: print('CHECK     ', q)
print(f'{len(L) - len(bad)} of {len(L)} lines are covered'); sys.exit(1 if bad or odd else 0)
