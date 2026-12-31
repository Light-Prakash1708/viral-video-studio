"""Half the frames, all of the movement. Added for computers without a graphics card.

Every second frame is rendered. The renderer also writes down where each pixel is going, so the frame in between can be put
together from its two neighbours: each surface is slid to where it is at that moment, and at the edges the nearer one wins."""
import numpy as np, os, time, threading
import steady
def between(A, va, Za, B, vb, Zb, a, b):
    """The picture a frames after A and b frames before B. va and vb are movement per frame, towards the next and towards the previous frame."""
    h, w = Za.shape; X, Y = steady.grid(h, w)
    def rim(Z):      # next to an edge a pixel holds a bit of both things, and must not be taken along by the one behind
        m = np.zeros((h, w), np.float32)
        for q in ((1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)): m = np.maximum(m, (np.abs(np.roll(Z, q, (0, 1)) - Z) > .05 * Z + .02) * 1.)
        return m
    def slide(P, v, Z, n):
        x, y = X - v[:, :, 0] * n, Y - v[:, :, 1] * n
        for _ in range(2): c = steady.corners(x, y, h, w); m = steady.pull(v, c, h, w); x, y = X - m[:, :, 0] * n, Y - m[:, :, 1] * n
        c = steady.corners(x, y, h, w); m = steady.pull(v, c, h, w); off = np.hypot(x + m[:, :, 0] * n - X, y + m[:, :, 1] * n - Y); return steady.pull(P, c, h, w), steady.pull(Z, c, h, w)[:, :, 0], (off < .8) & (x > -1) & (y > -1) & (x < w) & (y < h), steady.pull(rim(Z), c, h, w)[:, :, 0] > .25
    Pa, za, ok, ea = slide(A, va, Za, a); Pb, zb, kb, eb = slide(B, vb, Zb, b); same = (steady.soften(np.abs(Pa - Pb).max(2), 1) < .07) | (np.abs(za - zb) < .03 * np.minimum(za, zb) + .02); wa = b / (a + b); both = ok & kb
    pick = np.where(both & same, wa, np.where(both, (za <= zb) * 1., np.where(ok, 1., np.where(kb, 0., wa)))).astype(np.float32); pick = np.where(both & ea & ~eb, 0., np.where(both & eb & ~ea, 1., pick)).astype(np.float32); edge = both & ~same; pick = np.where(edge, steady.soften(pick, 1), pick)[:, :, None]; return Pa * pick + Pb * (1 - pick)
class Sparse:
    """Follows the renderer the way Steady does, for frames that are not next to each other."""
    def __init__(s, raw, out, save, percent, post=None, grain=.0055, halves=False): s.raw, s.out, s.save, s.post, s.grain, s.halves = raw, out, save, post, grain, halves; s.stats = {}; s.err = None; s.shots = []; s.stop = False; s.t = threading.Thread(target=s.run, daemon=True); s.t.start()
    def shot(s, name, frames, done, extra): s.shots.append((name, frames, done, extra))
    def paths(s, f): return os.path.join(s.raw, '%04d.png' % f), os.path.join(s.raw, '%04d.exr' % f)
    def write(s, f, x, extra, z=None, suffix=''):
        if s.post: x = s.post(x, f, z, extra)
        L = x @ np.float32([.2126, .7152, .0722])
        if not suffix: s.stats[f] = dict(mean=float(L.mean()), low=float(np.percentile(L, 50)), high=float(np.percentile(L, 98)), dark=float((L < .012).mean())); s.last = getattr(s, 'last', None); s.last and s.last[0] == f - 1 and s.stats[f].update(moved=float(np.abs(x - s.last[1]).mean() * 255)); s.last = (f, x)
        g = np.random.default_rng(f + (5000000 if suffix else 0)); n = g.standard_normal(L.shape, np.float32); n = (n + np.roll(n, 1, 0) + np.roll(n, 1, 1) + np.roll(n, (1, 1), (0, 1))) * .5; y = x + (n * (s.grain * (.35 + 1.3 * np.sqrt(np.clip(L, 0, 1)) * (1 - np.clip(L, 0, 1)))))[:, :, None] + (g.random(x.shape, np.float32) - .5) / 255; s.save(os.path.join(s.out, '%04d%s.png' % (f, suffix)), y)
    def run(s):
        try:
            while s.shots or not s.stop:
                if not s.shots: time.sleep(.05); continue
                name, R, done, extra = s.shots[0]; raw, X = {}, {}
                def get(i):
                    while R[i] not in done:
                        if s.stop: raise RuntimeError('frame %d never came' % R[i])
                        time.sleep(.05)
                    if i not in raw: p, m = s.paths(R[i]); raw[i] = (steady.read_picture(p), *steady.read_motion(m))
                    return raw[i]
                def held(i):      # one frame, laid over two neighbours on each side
                    if i not in X:
                        F = {}
                        for j in range(max(0, i - 2), min(len(R), i + 3)): P, b, a, Z = get(j); F[j] = (P, b * (R[j] - R[j - 1] if j else 1), a * (R[j + 1] - R[j] if j + 1 < len(R) else 1), Z)
                        X[i] = steady.lay_over(F[i][0], F, i, 2, .028, .075)
                    return X[i]
                for i in range(len(R)):
                    A = held(i); _, ba, va, Za = get(i); s.write(R[i], A, extra, Za)
                    if i + 1 < len(R):
                        B = held(i + 1); _, vb, _, Zb = get(i + 1); n = R[i + 1] - R[i]; steps = [q / 2 for q in range(1, 2 * n)] if s.halves else [float(q) for q in range(1, n)]
                        for u in steps: s.write(int(R[i] + u), between(A, va, Za, B, vb, Zb, u, n - u), extra, Za, '_5' if u % 1 else '')
                    for j in [j for j in raw if j < i - 1]:
                        raw.pop(j); X.pop(j, None); [os.remove(p) for p in s.paths(R[j]) if os.path.exists(p)]
                [os.remove(p) for f in R for p in s.paths(f) if os.path.exists(p)]; s.shots.pop(0)
        except Exception: import traceback; s.err = traceback.format_exc()
    def finish(s):
        s.stop = not s.shots or bool(s.err)
        while s.shots and not s.err: time.sleep(.05)
        s.stop = True; s.t.join()
        if s.err: raise RuntimeError(s.err)
