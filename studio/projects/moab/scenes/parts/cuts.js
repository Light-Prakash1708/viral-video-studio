// How one shot turns into the next, and the running words
import { G, T, H, N, M, W, HH, CX, END, say } from './common.js'; const { clamp, seg, out, inn, io, lerp, sm, hsh } = G, { sin, cos, PI, max, min, abs, floor } = Math, INK = '#160c10';
const c = (t, o) => T.cut(t, o);
// out through the door of light
c(M.H2, { a: .20, b: .30, out: T.both(T.zoom(540, 560, 2.4, .8), T.flash('255,238,206', 1)), inn: T.both(T.zoom(540, 900, .5, .5), T.flash('255,240,212', .95)) });
c(M.A1, { a: .14, b: .22, out: T.whip(1, 0, .9), inn: T.whip(1, 0, .9) });
c(M.A1t, { a: .12, b: .20, out: T.whip(0, -1, .9), inn: T.whip(0, -1, .9) });
for (const [t, k] of [[M.TEN - .02, 34], [M.TEN + .34, 44]]) c(t, { b: .30, inn: T.jolt(k) });
c(M.A1b, { a: .16, b: .22, out: T.zoom(330, 1010, 2.6, .8), inn: T.zoom(540, 1180, .5, .5) });
for (const t of [M.LM, M.LO, M.LA, M.LB]) c(t, { b: .18, inn: T.jolt(15) });
c(M.MO, { b: .22, inn: T.jolt(20) }); c(M.BO, { b: .30, inn: T.both(T.jolt(40), T.flash('255,214,120', .45)) });
// a canopy opens over the picture, and its hole lets the next one in
T.live(M.B1 - .26, M.B1 + .24, (g, u) => { const R = 1420, k = out(clamp(u / .50)), hole = inn(clamp((u - .50) / .50)), n = 18, x = 540, y = 960, r1 = R * k, r0 = R * 1.05 * hole; if (r1 < 3) return; g.save(); g.translate(x, y); g.rotate(.5 * u); for (let i = 0; i < n; i++) { const a = i / n * 2 * PI, b = (i + 1) / n * 2 * PI, m = (a + b) / 2; g.fillStyle = i % 2 ? '#e0752c' : '#f1ead8'; g.beginPath(); g.moveTo(cos(a) * r0, sin(a) * r0); g.lineTo(cos(a) * r1, sin(a) * r1); g.quadraticCurveTo(cos(m) * r1 * 1.09, sin(m) * r1 * 1.09, cos(b) * r1, sin(b) * r1); g.lineTo(cos(b) * r0, sin(b) * r0); g.closePath(); g.fill(); g.strokeStyle = INK; g.lineWidth = 7; g.stroke(); g.fillStyle = 'rgba(60,20,10,.16)'; g.beginPath(); g.moveTo(cos(m) * r0, sin(m) * r0); g.lineTo(cos(m) * r1, sin(m) * r1); g.lineTo(cos(b) * r1, sin(b) * r1); g.lineTo(cos(b) * r0, sin(b) * r0); g.fill(); } for (const q of [.32, .62, .88]) { g.strokeStyle = 'rgba(60,20,10,.28)'; g.lineWidth = 9; if (r1 * q > r0) { g.beginPath(); g.arc(0, 0, r1 * q, 0, 7); g.stroke(); } } g.restore(); });
c(M.PU + .02, { b: .26, inn: T.jolt(30) });
c(M.B1b, { a: .12, b: .20, out: T.whip(0, 1, .9), inn: T.whip(0, 1, .9) });
c(M.B1c, { a: .12, b: .20, out: T.zoom(860, 760, 2.0, .7), inn: T.zoom(540, 900, .6, .5) });
c(M.B1d, { a: .14, b: .26, out: T.both(T.zoom(540, 960, 1.4, .6), T.flash('10,14,30', .7)), inn: T.both(T.zoom(620, 700, .7, .5), T.flash('120,210,255', .6)) });
c(M.ST, { a: .16, b: .24, out: T.zoom(440, 900, 3.2, .9), inn: T.both(T.zoom(540, 960, .9, .6), T.flash('255,255,255', .75)) });
c(M.B2, { a: .14, b: .20, out: T.whip(0, -1, 1), inn: T.whip(0, -1, 1) });
c(M.DG, { b: .30, inn: T.jolt(36) });
c(M.B3, { b: .34, inn: T.flash('255,250,232', 1) });
c(M.B3b, { a: .12, b: .20, out: T.zoom(540, 860, 2.0, .7), inn: T.flash('255,244,214', .8) });
c(M.AIR + .08, { b: .34, inn: T.both(T.jolt(64), T.flash('255,250,240', .55)) });
// the wave itself wipes the picture
T.live(M.C1 - .20, M.C1 + .22, (g, u) => { const x = lerp(-900, W + 900, u); g.save(); for (let i = 0; i < 30; i++) { const y = hsh(i * 3) * HH, r = 220 + 260 * hsh(i * 7), X = x + 520 * (hsh(i * 11) - .5); for (const [q, cl] of [[r + 9, INK], [r, ['#f3e2c2', '#e6cfa6', '#fff4dd'][i % 3]]]) { g.fillStyle = cl; g.beginPath(); g.arc(X, y, q, 0, 7); g.fill(); } } for (let i = 0; i < 30; i++) { const y = hsh(i * 3) * HH, r = 220 + 260 * hsh(i * 7), X = x + 520 * (hsh(i * 11) - .5); g.fillStyle = ['#f3e2c2', '#e6cfa6', '#fff4dd'][i % 3]; g.beginPath(); g.arc(X, y, r - 2, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,.35)'; g.beginPath(); g.arc(X - r * .28, y - r * .32, r * .42, 0, 7); g.fill(); } g.restore(); });
c(M.C2, { a: .18, b: .34, out: T.flash('4,6,12', 1), inn: T.both(T.flash('4,6,12', 1), T.zoom(540, 900, .3, .3)) });
c(M.FL1, { b: .22, inn: T.flash('255,236,200', .7) }); c(M.FL1 + .46, { b: .34, inn: T.jolt(26) });
c(M.C3, { a: .16, b: .26, out: T.zoom(660, 760, 1.6, .6), inn: T.both(T.zoom(540, 960, .8, .5), T.flash('40,70,160', .6)) });
c(M.C3b, { a: .18, b: .24, out: T.zoom(540, 960, 4.0, 1), inn: T.zoom(540, 960, 1.0, .7) });
c(M.AG, { b: .50, inn: T.jolt(20) }); c(M.AG + .50, { b: .46, inn: T.jolt(70) });
c(M.D1, { a: .14, b: .34, out: T.zoom(560, 1180, 1.5, .6), inn: T.both(T.zoom(540, 1000, .5, .4), T.flash('255,246,226', .9)) });
c(M.D1b + .32, { b: .26, inn: T.jolt(26) });
c(M.D2, { a: .14, b: .22, out: T.whip(-1, 0, .9), inn: T.whip(-1, 0, .9) });
// silence: the light simply goes, and comes back grey
c(M.D3, { a: .20, b: .60, out: T.flash('8,10,18', 1), inn: T.flash('8,10,18', 1) });
c(M.E1, { a: .26, b: .20, out: T.flash('8,10,20', 1), inn: T.zoom(540, 1000, .5, .4) });
c(M.RR - .14, { b: .20, inn: T.jolt(22) }); c(M.RR + .12, { b: .24, inn: T.jolt(32) });
c(M.E1b, { a: .12, b: .20, out: T.whip(1, 0, .9), inn: T.whip(1, 0, .9) });
c(M.E2, { a: .16, b: .30, out: T.tape(1), inn: T.tape(1) });
c(M.TW + .30, { b: .18, inn: T.jolt(12) });
c(M.E3, { a: .12, b: .22, out: T.zoom(560, 960, 1.6, .6), inn: T.flash('255,170,90', .55) });
// ---- running words
const L = G.TL.lines, GO = new Set(['big', 'cargo', 'bomber', 'nine', 'ten', 'mother', 'all', 'bombs', 'parachute', 'falls', 'fins', 'satellites', 'never', 'ground', 'above', 'thin', 'air', 'weeks', 'seventeen', 'once', 'january', 'again', 'farsi', 'walk', 'minutes', 'threaten', 'nobody', 'rare', 'message', 'tower', 'standing', 'everybody', 'watched']), cl = x => x.toLowerCase().replace(/[^a-z']/g, '');
const GROUPS = []; for (const l of L) { let q = []; const fl = () => { if (q.length) GROUPS.push({ id: l.id, w: q }); q = []; }; l.words.forEach((x, i) => { q.push(x); const n = l.words[i + 1], len = q.reduce((a, b) => a + b[0].length + 1, 0); if (/[.?!,:]$/.test(x[0]) && len > 7 || q.length >= 4 || len > 20 || n && n[1] - (x[2] ?? x[1] + .3) > .42) fl(); }); fl(); }
GROUPS.forEach((g, i) => { g.a = g.w[0][1] - .05; const n = GROUPS[i + 1]; g.b = min(n ? n.w[0][1] - .05 : END, (g.w[g.w.length - 1][2] ?? g.w[g.w.length - 1][1] + .4) + .35); });
// where the words may stand without covering a face: low by default, on top of the night sky for the crowd
const CY = { h1: 1560, h2: 1500, a1: 1560, b1: 1500, b2: 1540, b3: 1560, c1: 1590, c2: 1560, c3: 1560, d1: 1600, d2: 1500, d3: 1420, e1: 1560, e2: 1560, e3: 400 };
export const caps = (g, t) => { const q = GROUPS.find(x => t >= x.a && t < x.b); if (!q || (q.id === 'a1' && t > M.A1b - .1 && t < M.A1c)) return; const y = CY[q.id] ?? 1500, z = 78; g.save(); g.font = `900 ${z}px Int`; g.letterSpacing = '-1.5px'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.lineJoin = 'round'; const sp = z * .27, ws = q.w.map(x => g.measureText(x[0]).width), tot = ws.reduce((a, b) => a + b + sp, -sp), k0 = min(1, 940 / tot); g.translate(CX, y); g.scale(k0, k0); let x = -tot / 2; const a = out(seg(t, q.a, q.a + .12)); g.globalAlpha = a; q.w.forEach((wd, i) => { const on = t >= wd[1] - .04, nx = q.w[i + 1], cur = on && (!nx || t < nx[1] - .04), d = t - wd[1] + .04, p = cur ? 1 + .10 * Math.exp(-d * 11) : 1, hot = GO.has(cl(wd[0])); g.save(); g.translate(x + ws[i] / 2, on ? -5 * Math.exp(-max(0, d) * 12) : 0); g.scale(p, p); g.strokeStyle = 'rgba(12,8,24,.92)'; g.lineWidth = 17; g.strokeText(wd[0], -ws[i] / 2, 0); g.fillStyle = cur ? (hot ? '#ffc42e' : '#ffe9b0') : on ? '#ffffff' : 'rgba(255,255,255,.62)'; g.fillText(wd[0], -ws[i] / 2, 0); g.restore(); x += ws[i] + sp; }); g.restore(); };
say(0, END, caps);
