// How one shot turns into the next, and the running words
import { G, T, H, N, LC, M, W, HH, CX, END, say } from './common.js'; const { clamp, seg, out, inn, io, lerp, sm, hsh } = G, { sin, cos, PI, max, min, abs, floor } = Math;
const c = (t, o) => T.cut(t, o);
// time stops: the picture rings once, like a struck glass
c(M.FZ, { b: .30, inn: T.both(T.zoom(540, 980, .22, .35), T.flash('196,238,255', .62)) });
T.live(M.FZ, M.FZ + .55, (g, u) => { const o = out(u), a = (1 - u) ** 1.6; g.save(); g.globalCompositeOperation = 'screen'; for (const [k, w, q] of [[1, 26, .8], [.86, 9, .6], [1.1, 5, .5]]) { g.strokeStyle = `rgba(190,238,255,${a * q})`; g.lineWidth = w * (1 - u * .7); g.beginPath(); g.ellipse(540, 1010, 1180 * o * k, 1180 * o * k, 0, 0, 7); g.stroke(); } for (let i = 0; i < 40; i++) { const an = hsh(i * 3) * 2 * PI, r = 1180 * o * (.55 + .5 * hsh(i * 7)), x = 540 + cos(an) * r, y = 1010 + sin(an) * r, z = 5 + 12 * hsh(i * 5); g.fillStyle = `rgba(226,248,255,${a * .9})`; g.beginPath(); g.moveTo(x, y - z); g.lineTo(x + z * .5, y); g.lineTo(x, y + z); g.lineTo(x - z * .5, y); g.fill(); } g.restore(); });
// into the tea
c(M.A3, { a: .16, b: .22, out: T.whip(-1, 0, .8), inn: T.whip(-1, 0, .8) });
c(M.B1, { a: .30, b: .34, out: T.zoom(560, 1180, 1.6, .6), inn: T.zoom(540, 900, .6, .5) });
T.live(M.B1 - .24, M.B1 + .22, (g, u) => { const k = u < .52 ? inn(u / .52) : 1 - out((u - .52) / .48), R = 1500 * k, x = 590, y = lerp(1120, 960, clamp(u * 2)); if (R < 4) return; g.save(); const P = new Path2D(); for (let i = 0; i <= 90; i++) { const a = i / 90 * 2 * PI, r = R * (1 + .07 * sin(a * 3 + u * 9) + .05 * sin(a * 7 - u * 14) + .02 * sin(a * 13 + u * 30)); i ? P.lineTo(x + cos(a) * r, y + sin(a) * r) : P.moveTo(x + cos(a) * r, y + sin(a) * r); } const z = g.createRadialGradient(x - R * .3, y - R * .4, 0, x, y, R * 1.1); z.addColorStop(0, '#f0bd84'); z.addColorStop(.35, '#cf8344'); z.addColorStop(.8, '#a85c28'); z.addColorStop(1, '#6d3513'); g.fillStyle = z; g.fill(P); g.clip(P); g.lineCap = 'round'; for (let i = 0; i < 9; i++) { const a = hsh(i * 3) * 2 * PI + u * 2, r = R * (.25 + .6 * hsh(i * 7)), q = R * (.02 + .03 * hsh(i)), X = x + cos(a) * r, Y = y + sin(a) * r; g.fillStyle = 'rgba(255,236,206,.22)'; g.strokeStyle = 'rgba(255,244,226,.6)'; g.lineWidth = R * .006; g.beginPath(); g.arc(X, Y, q, 0, 7); g.fill(); g.stroke(); } g.strokeStyle = 'rgba(255,248,232,.85)'; g.lineWidth = R * .035; g.beginPath(); g.arc(x, y, R * .80, PI * 1.08, PI * 1.38); g.stroke(); g.beginPath(); g.arc(x, y, R * .80, PI * 1.43, PI * 1.47); g.stroke(); g.restore(); g.save(); g.lineWidth = 7; g.strokeStyle = '#3a1a0c'; g.stroke(P); g.restore(); });
c(M.B2b, { a: .20, b: .26, out: T.zoom(540, 1120, 1.1, .6), inn: T.zoom(540, 1000, .5, .5) });
c(M.C1, { a: .16, b: .22, out: T.whip(0, -1, .9), inn: T.whip(0, -1, .9) });
c(M.D1, { a: .14, b: .22, out: T.spin(.9), inn: T.spin(.9) });
c(M.D1b, { a: .12, b: .20, out: T.whip(1, 0, .7), inn: T.whip(1, 0, .7) });
// the wheel sails off, its light becomes the spotlight of the stage
c(M.E1, { a: .16, b: .34, out: T.zoom(600, 760, 1.4, .5), inn: T.flash('190,240,255', .9) });
c(M.E1b, { a: .14, b: .20, out: T.whip(-1, 0, .8), inn: T.whip(-1, 0, .8) });
c(M.E2, { a: .12, b: .22, out: T.zoom(620, 980, .8, .5), inn: T.zoom(540, 900, .4, .4) });
c(M.E3, { a: .14, b: .22, out: T.whip(1, 0, .9), inn: T.whip(1, 0, .9) });
// down out of the sky, back into the stopped street
c(M.F1, { a: .22, b: .30, out: T.zoom(760, 1240, 1.8, .7), inn: T.both(T.zoom(540, 960, .8, .6), T.flash('150,220,255', .5)) });
c(M.UF, { b: .26, inn: T.both(T.flash('255,246,226', .7), T.jolt(26)) });
c(M.SL, { b: .36, inn: T.jolt(44) });
c(M.F2c, { a: .08, b: .18, out: T.whip(1, 0, .8), inn: T.whip(1, 0, .8) });
c(M.CX, { a: .06, b: .12, out: T.zoom(540, 900, .5, .4), inn: T.zoom(540, 900, .3, .3) });
c(M.CY, { a: .05, b: .12, out: T.zoom(540, 900, .3, .3), inn: T.zoom(540, 900, .4, .3) });
c(M.F3, { a: .14, b: .22, out: T.whip(0, 1, .8), inn: T.whip(0, 1, .8) });
c(M.F4, { a: .10, b: .18, out: T.whip(-1, 0, .6), inn: T.whip(-1, 0, .6) });
// ---- running words
const L = G.TL.lines, GO = new Set(['twenty', 'nine', 'left', 'road', 'wheel', 'nobody', 'somebody', 'four', 'three', 'wobble', 'any', 'ground', 'forward', 'back', 'just', 'goes', 'never', 'puncture', 'years', 'problem', 'hold', 'tight', 'slow', 'okay', 'days']), cl = x => x.toLowerCase().replace(/[^a-z']/g, '');
const GROUPS = []; for (const l of L) { let q = []; const fl = () => { if (q.length) GROUPS.push({ who: l.who, w: q }); q = []; }; l.words.forEach((x, i) => { q.push(x); const n = l.words[i + 1], len = q.reduce((a, b) => a + b[0].length + 1, 0); if (/[.?!,:]$/.test(x[0]) && len > 7 || q.length >= 4 || len > 20 || n && n[1] - (x[2] ?? x[1] + .3) > .42) fl(); }); fl(); }
GROUPS.forEach((g, i) => { g.a = g.w[0][1] - .05; const n = GROUPS[i + 1]; g.b = min(n ? n.w[0][1] - .05 : END, (g.w[g.w.length - 1][2] ?? g.w[g.w.length - 1][1] + .4) + .35); });
const COLW = { nar: '#ffffff', drv: '#ffdf8a', pax: '#bfe6ff' };
export const caps = (g, t) => { const q = GROUPS.find(x => t >= x.a && t < x.b); if (!q) return; const y = q.a > M.F3 - .1 ? 1690 : q.a > M.E2 - .05 && q.a < M.F1 - .1 ? 1640 : q.a > M.A3 + .1 && q.a < M.CW ? 1676 : 1452, z = 74; g.save(); g.font = `900 ${z}px Int`; g.letterSpacing = '-1.5px'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.lineJoin = 'round'; const sp = z * .27, ws = q.w.map(x => g.measureText(x[0]).width), tot = ws.reduce((a, b) => a + b + sp, -sp), k0 = min(1, 940 / tot); g.translate(CX, y); g.scale(k0, k0); let x = -tot / 2; const a = out(seg(t, q.a, q.a + .12)); g.globalAlpha = a; q.w.forEach((wd, i) => { const on = t >= wd[1] - .04, nx = q.w[i + 1], cur = on && (!nx || t < nx[1] - .04), d = t - wd[1] + .04, p = cur ? 1 + .10 * Math.exp(-d * 11) : 1, hot = GO.has(cl(wd[0])); g.save(); g.translate(x + ws[i] / 2, on ? -5 * Math.exp(-max(0, d) * 12) : 0); g.scale(p, p); g.strokeStyle = 'rgba(12,8,24,.92)'; g.lineWidth = 17; g.strokeText(wd[0], -ws[i] / 2, 0); g.fillStyle = cur ? (hot ? '#ffc42e' : '#ffe9b0') : on ? COLW[q.who] : 'rgba(255,255,255,.62)'; g.fillText(wd[0], -ws[i] / 2, 0); g.restore(); x += ws[i] + sp; }); g.restore(); };
say(0, END, caps);
