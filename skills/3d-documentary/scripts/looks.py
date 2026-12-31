"""Looks: the same sets and people, drawn in a different way. Added for the Viral Video Studio.

    style('ink')                      in scene.py, under the stage() it belongs to
    style('noir', accent='#c8281e')

documentary  the look of the big 3D channels: chalk people, muted colours, lamp light. This is what you get without style()
ink          cartoon: dark outlines, flat bands of light, strong colour. Fetch people with --skin natural for it
clay         everything in soft modelling clay, one colour kept: style('clay', accent='#e0482e') keeps things made with M(..., accent=True) or whose material is called accent...
noir         black and white, only the accent colour stays
newsreel     old film: grey-brown, grain, dust, a frame that is never quite still
blueprint    white lines on blue, for "how it works"
miniature    a toy world: blur above and below, bright colour. Best from high up with a long lens"""
import bpy, math
import numpy as np
NAMES = ('documentary', 'ink', 'clay', 'noir', 'newsreel', 'blueprint', 'miniature')
LINES = ('ink', 'blueprint')          # these need the depth of every pixel, and a picture without blur
def style(name='documentary', accent=None, strength=1.):
    from kit import FILM
    if name not in NAMES: raise ValueError('There is no style "%s". There are: %s' % (name, ', '.join(NAMES)))
    s = FILM['stage']; s['style'] = name; s['style_strength'] = float(strength)
    if accent: from surfaces import rgb; s['accent'] = list(rgb(accent)[:3])
def of(st): return st.get('style', 'documentary')
def needs_post(st): return of(st) not in ('documentary', 'clay')
def needs_depth(st): return of(st) in LINES
def sharp(st): return of(st) in LINES

def _lum(a): return a @ np.float32([.2126, .7152, .0722])
def _blur(a, r):
    """Box blur twice, close to a soft lens. a is (h, w) or (h, w, c)."""
    r = max(1, int(r)); b = a[:, :, None] if a.ndim == 2 else a
    for _ in range(2):
        for ax in (0, 1):
            p = [(0, 0)] * 3; p[ax] = (r + 1, r); c = np.pad(b, p, 'edge').astype(np.float64).cumsum(ax); n = 2 * r + 1; b = ((np.take(c, range(n, c.shape[ax]), ax) - np.take(c, range(0, c.shape[ax] - n), ax)) / n).astype(np.float32)
    return b[:, :, 0] if a.ndim == 2 else b
def _step(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def _hsv(a):
    mx = a.max(2); mn = a.min(2); d = mx - mn + 1e-6; r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]; h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6; return h, d / (mx + 1e-6), mx
def _more(a, k): L = _lum(a)[:, :, None]; return L + (a - L) * k

def outlines(z, lens, tall, thick=1.):
    """Where a pen would go: round every shape, and along every fold. From depth alone, so rough walls stay clean."""
    h, w = z.shape; z = np.minimum(z, 1e4).astype(np.float32); half = (10.125 if tall else 18.) / lens; px = 2 * half / w; X, Y = np.meshgrid((np.arange(w) - w / 2) * px, (np.arange(h) - h / 2) * px); P = np.stack([X * z, Y * z, z], 2)
    def n(d):
        u = np.roll(P, -d, 1) - np.roll(P, d, 1); v = np.roll(P, -d, 0) - np.roll(P, d, 0); q = np.cross(u, v); return q / (np.linalg.norm(q, axis=2, keepdims=True) + 1e-9)
    N = n(1); fold = np.zeros((h, w), np.float32); rim = np.zeros((h, w), np.float32); facing = np.clip(np.abs(N[:, :, 2]), .12, 1)
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        a, b = np.roll(z, (dy, dx), (0, 1)), np.roll(z, (-dy, -dx), (0, 1)); rim = np.maximum(rim, np.abs(a + b - 2 * z) / (z * (px * 14 / facing + .012)))
        fold = np.maximum(fold, 1 - (np.roll(N, (dy, dx), (0, 1)) * np.roll(N, (-dy, -dx), (0, 1))).sum(2))
    e = np.maximum(_step(rim, .8, 1.8), .8 * _step(fold, .28, .75)); e[:3] = e[-3:] = 0; e[:, :3] = e[:, -3:] = 0; thin = np.zeros((h, w), np.float32); g = _blur(e, 1)
    g = _blur(g, 1); drop = np.full((h, w), -1., np.float32)
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):      # only the ridge of each band, looked for straight across the line, then drawn again as wide as a pen
        a, b = np.roll(g, (2 * dy, 2 * dx), (0, 1)), np.roll(g, (-2 * dy, -2 * dx), (0, 1)); d = (g - (a + b) / 2) / math.hypot(dy, dx); a, b = np.roll(g, (dy, dx), (0, 1)), np.roll(g, (-dy, -dx), (0, 1)); new = d > drop; drop = np.where(new, d, drop); thin = np.where(new, g * ((g >= a) & (g > b)), thin)
    top = np.max([np.roll(g, (y, x), (0, 1)) for y in range(-4, 5, 2) for x in range(-4, 5, 2)] + [np.roll(g, (y, x), (0, 1)) for y in (-1, 1) for x in (-1, 1)], 0); thin = thin * (g >= .72 * top)      # nor is the shadow of a stronger line beside it
    near = sum(np.roll(thin > .05, (y, x), (0, 1)).astype(np.float32) for y in range(-3, 4) for x in range(-3, 4)); thin = thin * (near >= 6)      # a dot is not a line
    pen = max(.9, thick * min(h, w) / 620); r = int(math.ceil(pen)); out = np.zeros((h, w), np.float32); thin = _step(thin, .07, .30)
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            k = np.clip(pen + .5 - math.hypot(x, y), 0, 1)
            if k > 0: out = np.maximum(out, np.roll(thin, (y, x), (0, 1)) * k)
    busy = _step(_blur(out, max(3, w // 90)), .34, .62); return np.clip(out * (1 - .72 * busy), 0, 1)

def post(a, st, f, z=None, lens=50., tall=False):
    """The finished picture of one frame, 0 to 1, in the style of its place."""
    k = of(st); g = float(st.get('style_strength', 1.)); acc = np.float32(st.get('accent', (.58, .02, .015))); h, w = a.shape[:2]; R = np.random.default_rng(f * 7 + 1)
    if k == 'ink':
        L = _lum(a); s = _blur(L, max(1, w // 480)); lift = np.clip(s, 0, 1) ** .80; q = 6.; base = np.floor(lift * q); fr = lift * q - base; band = (base + _step(fr, .36, .64)) / q; a = np.clip(a * ((.35 * lift + .65 * band + .02) / (s + .02))[:, :, None], 0, 1); a = _more(a, 1.42); a = np.clip(a * (1.03, 1.0, .97) + np.float32([.012, .006, .022]), 0, 1); e = outlines(z, lens, tall, 1.25)[:, :, None] * .94 * g; return np.clip(a * (1 - e) + np.float32([.075, .035, .045]) * e, 0, 1)
    if k == 'blueprint':
        L = _lum(a); y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = np.hypot(x / w - .5, (y / h - .5)); bg = np.float32([.030, .135, .330])[None, None] * (1.25 - .9 * d)[:, :, None]; m = max(18, min(h, w) // 24); grid = ((x % m < 1) | (y % m < 1)) * .05 + ((x % (m * 5) < 1.5) | (y % (m * 5) < 1.5)) * .06; e = outlines(z, lens, tall, .9)[:, :, None]; out = bg + grid[:, :, None] * np.float32([.6, .85, 1.]) + (L[:, :, None] ** .8) * np.float32([.10, .26, .42]); return np.clip(out * (1 - e) + np.float32([.90, .97, 1.]) * e, 0, 1)
    if k == 'noir':
        L = _lum(a); hh, sat, v = _hsv(a); ah = _hsv(np.clip(acc[None, None] ** (1 / 2.2), 0, 1))[0][0, 0]; d = np.abs((hh - ah + .5) % 1 - .5); keep = (1 - _step(d, .014, .030)) * _step(sat, .62, .80) * _step(v, .06, .16); keep = _blur(keep.astype(np.float32), 1)[:, :, None]; c = np.clip(L, 0, 1); c = c * c * (3 - 2 * c) * .55 + c * .45; bw = c[:, :, None] * np.float32([1.0, .995, .97]); return np.clip(bw * (1 - keep) + _more(a, 1.35) * keep, 0, 1)
    if k == 'newsreel':
        dy = int(round(1.1 * math.sin(f * 1.7) + (3 if f % 83 == 5 else 0))); dx = int(round(.8 * math.sin(f * 2.9))); a = np.roll(a, (dy, dx), (0, 1)); L = _blur(_lum(a), max(1, w // 900)); L = np.clip(L * 1.08, 0, 1) ** .92; L *= 1 + .035 * math.sin(f * 2.3) + .02 * R.standard_normal(); n = R.standard_normal((h // 2 + 1, w // 2 + 1), np.float32).repeat(2, 0).repeat(2, 1)[:h, :w]; L = L + _blur(n, 1) * .034 * (.4 + L); y, x = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]; L = L * (1 - .42 * _step(np.hypot(x, y), .55, 1.4)); L = L + .045
        for i in range(2):
            if R.random() < .5: q = int(R.integers(4, w - 4)); L[:, q:q + 1] += R.uniform(-.12, .16)
        for i in range(int(R.integers(0, 5))): cy, cx, r = int(R.integers(6, h - 6)), int(R.integers(6, w - 6)), int(R.integers(1, max(2, h // 180))); L[cy - r:cy + r, cx - r:cx + r] = R.choice([.05, .92])
        return np.clip(L[:, :, None] * np.float32([1.02, .955, .83]), 0, 1)
    if k == 'miniature':
        y = np.linspace(0, 1, h)[:, None, None]; m = _step(np.abs(y - .55), .10, .42).astype(np.float32); s1, s2 = _blur(a, w // 160), _blur(a, w // 70); a = a * (1 - np.clip(m * 2, 0, 1)) + s1 * (np.clip(m * 2, 0, 1) - np.clip(m * 2 - 1, 0, 1)) + s2 * np.clip(m * 2 - 1, 0, 1); a = _more(a, 1.45); return np.clip((a - .5) * 1.08 + .52, 0, 1)
    return a

def clay(st):
    """Modelling clay: every colour becomes matt and a little paler, folds stay, and what is called accent keeps its colour."""
    acc = st.get('accent'); done = {}
    for o in st.objects:
        if o.type != 'MESH' or o.hide_render: continue
        for s in o.material_slots:
            m = s.material
            if not m or not m.use_nodes or m.get('pane') or m.name.startswith('clay '): continue
            b = next((x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'), None)
            if not b: continue
            if m.name not in done:
                c = m.copy(); c.name = 'clay ' + m.name; t = c.node_tree; p = next(x for x in t.nodes if x.type == 'BSDF_PRINCIPLED'); i = p.inputs['Base Color']; keep = m.get('accent') or m.name.lower().startswith('accent')
                from surfaces import Nodes; n = Nodes(t); src = i.links[0].from_socket if i.links else None
                if keep and acc:
                    [t.links.remove(l) for l in list(i.links)]; i.default_value = (*acc, 1)
                else:
                    x = n('HueSaturation', Saturation=.55, Value=1.0, Color=src) if src else None; white = (.62, .575, .52, 1)
                    if x: t.links.new(n.mix(.52, x, white), i)
                    else: q = i.default_value; i.default_value = tuple(.48 * q[j] + .52 * white[j] for j in range(3)) + (1,)
                for k, v in (('Metallic', 0.), ('Roughness', .86), ('Coat Weight', 0.), ('Specular IOR Level', .25)):
                    if k in p.inputs: [t.links.remove(l) for l in list(p.inputs[k].links)]; p.inputs[k].default_value = v
                done[m.name] = c
            s.link = 'OBJECT'; s.material = done[m.name]
