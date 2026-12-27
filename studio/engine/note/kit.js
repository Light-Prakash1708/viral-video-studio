// engine/note/kit.js — "Living Banknote" look: cream paper, engraved guilloche, gouache paper cut-outs, real photos printed in ink.
import { E, clamp, lerp, prog, ease, rng, noise, alpha, rgb, mix, wordTime, linGrad } from '../core.js';
export { E, clamp, lerp, prog, ease, rng, noise, alpha, mix, wordTime, linGrad };
export const C = { ink: '#142A28', green: '#2F6B54', leaf: '#5E9A6B', mint: '#B5D6BB', paper: '#F5ECD6', paper2: '#E8D8B4', red: '#D8492C', gold: '#E5A62F', yellow: '#F6CC4B', sky: '#9CCBC8', teal: '#2B7A78', navy: '#1D3B53', night: '#13293D', blush: '#F0B794', plum: '#6B2D43', brown: '#8A5A3B', wood: '#C98F55', white: '#FFFBF0', grey: '#8E9C93', rose: '#E98A78' };
const TAU = Math.PI * 2;
export const wob = (t, seed = 0, amp = 1, f = 6) => noise(Math.floor(t * f) * 1.7, seed) * amp;      // stop-motion wobble "on fours"
// soft mode: calm motion for shots listed in config.softShots (set per shot by D). no overshoot, shake or impact lines
export let SOFT = false; export const setSoft = v => { SOFT = !!v; };
const glide = q => 1 - (1 - q) ** 3.2, smooth = q => q * q * (3 - 2 * q);
const LY = []; let ld = 0;
// layer(): draws fn as one flattened picture, then fades / blurs it as a whole
export function layer(g, a, blur, fn) { if (a <= 0) return; if (a >= 1 && blur < .2) { fn(g); return; } const W = g.canvas.width, H = g.canvas.height; let c = LY[ld]; if (!c || c.width !== W || c.height !== H) { c = LY[ld] = document.createElement('canvas'); c.width = W; c.height = H; } ld++; const x = c.getContext('2d'); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.clearRect(0, 0, W, H); x.setTransform(g.getTransform()); x.save(); fn(x); x.restore(); ld--; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha *= a; if (blur >= .2) g.filter = `blur(${blur * E.PX}px)`; g.drawImage(c, 0, 0); g.restore(); }
export const pop = (t, a, d = .45) => t <= a ? 0 : SOFT ? glide(prog(t, a, a + d * 1.9)) : ease.outBack(prog(t, a, a + d));   // exactly 0 before its cue
// punch(): text slams in from large, squashes, settles. returns {s, a, w} scale / alpha / wobble (null before the cue)
export function punch(t, t0, amp = .9) { if (SOFT) { const v = t - t0 + .22; if (v < 0) return null; const q = clamp(v / 1.05), e = glide(q); return { s: 1 + (.045 + .02 * Math.min(1, amp)) * (1 - e), a: smooth(clamp(v / .7)), w: 0, u: 9, y: 30 * (1 - e), b: 9 * (1 - smooth(clamp(v / .55))) }; } const u = t - t0; if (u < 0) return null; const a = .1; if (u < a) { const q = u / a; return { s: 1 + amp * (1 - q * q), a: Math.min(1, .25 + q), w: 0, u }; } const v = u - a, e = Math.exp(-v * 9); return { s: 1 - .13 * amp * e * Math.cos(v * 27), a: 1, w: e * Math.sin(v * 24), u }; }
// comic impact lines shooting out of a w x h box
export function burst(g, w, h, u, col = C.ink, n = 18, len = 1) { const k = clamp((u - .07) / .34); if (k <= 0 || k >= 1) return; g.save(); g.strokeStyle = col; g.lineCap = 'round'; for (let i = 0; i < n; i++) { const q = (i + .5) / n * TAU, c = Math.cos(q), z = Math.sin(q), m = Math.min((w / 2 + 16) / Math.max(.001, Math.abs(c)), (h / 2 + 16) / Math.max(.001, Math.abs(z))), L = (i % 2 ? 70 : 110) * len, a = m + L * ease.out(k), b = m + L * ease.out(clamp(k * 1.5 - .5)); g.lineWidth = 11 * (1 - k) * len + 1; g.beginPath(); g.moveTo(c * a, z * a); g.lineTo(c * b, z * b); g.stroke(); } g.restore(); }
// quake(): shakes everything fn draws at each cue
export function quake(g, t, cues, fn, amp = 16) { if (SOFT) { fn(g); return; } let x = 0, y = 0; for (const c of [].concat(cues)) { const u = t - c - .08; if (u > 0 && u < .45) { const k = (1 - u / .45) ** 2 * amp; x += Math.sin(u * 92) * k; y += Math.cos(u * 77) * k; } } g.save(); if (x || y) { g.translate(960, 540); g.scale(1 + amp * .0012, 1 + amp * .0012); g.translate(-960 + x, -540 + y); } fn(g); g.restore(); }
export const inn = (t, a, d = .5) => ease.out(prog(t, a, a + d));
export const io = (t, a, b) => ease.inOut(prog(t, a, b));
// local time at which a word is spoken inside this shot (d = fallback)
export function at(info, word, d = 0) { const w = wordTime(word, info.shot.start - .15); return w == null || w > info.shot.end + .2 ? d : w - info.shot.start; }

// ---------- images on demand (the player awaits E.want and redraws) ----------
const IMG = new Map();
export function img(url) {
  const h = IMG.get(url); if (h) { IMG.delete(url); IMG.set(url, h); return h.ok ? h.im : null; }
  const im = new Image(), rec = { im, ok: false }; IMG.set(url, rec); im.src = url;
  E.want?.set(url, im.decode().then(() => { rec.ok = true; }).catch(() => { console.log('ERROR image missing', url); }));
  if (IMG.size > 260) { const k = IMG.keys().next().value; IMG.delete(k); }
  return null;
}
export const still = n => img(`/engine/note/img/${n}.jpg`);
export const CLIPN = {}; // name -> frame count (filled by clips.js)
export const frame = (n, t) => { const N = CLIPN[n] || 60, k = Math.floor(Math.max(0, t) * 12) % (2 * N - 2), i = k < N ? k : 2 * N - 2 - k; return img(`/engine/note/clip/${n}/${String(i + 1).padStart(3, '0')}.jpg`); };
export function cover(g, im, x, y, w, h, z = 1, px = .5, py = .5) { if (!im) return; const s = Math.max(w / im.width, h / im.height) * z, sw = w / s, sh = h / s; g.drawImage(im, (im.width - sw) * px, (im.height - sh) * py, sw, sh, x, y, w, h); }

// ---------- paper cut-outs ----------
const pool = []; let depth = 0;
export let PASS = 0;                       // 1 = paper edge pass, 0 = colour pass
// cut(g, fn, {edge, shadow}) : everything fn draws with sh() becomes one paper piece with a cream edge and a soft drop shadow
export function cut(g, fn, { edge = 7, shadow = 16, sx = 5, sy = 9, a = 1, sa = .42 } = {}) {
  const W = g.canvas.width, H = g.canvas.height; let c = pool[depth]; if (!c || c.width !== W || c.height !== H) { c = pool[depth] = document.createElement('canvas'); c.width = W; c.height = H; }
  depth++; const x = c.getContext('2d'); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.clearRect(0, 0, W, H); const m = g.getTransform(); x.setTransform(m);
  const old = PASS; if (edge) { PASS = edge; x.save(); fn(x); x.restore(); } PASS = 0; x.save(); fn(x); x.restore(); PASS = old; depth--;
  const k = E.PX; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha *= a; if (shadow) { g.shadowColor = `rgba(16,30,30,${sa})`; g.shadowBlur = shadow * k; g.shadowOffsetX = sx * k; g.shadowOffsetY = sy * k; } g.drawImage(c, 0, 0); g.restore();
}
// sil(): flat one-colour paper silhouette of whatever fn draws
export function sil(g, fn, col, { shadow = 22 } = {}) { const W = g.canvas.width, H = g.canvas.height, c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'); x.setTransform(g.getTransform()); const o = PASS; PASS = 1; fn(x); PASS = o; x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = col; x.fillRect(0, 0, W, H); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.shadowColor = 'rgba(16,30,30,.42)'; g.shadowBlur = shadow * E.PX; g.shadowOffsetY = 9 * E.PX; g.drawImage(c, 0, 0); g.restore(); }
let HP = {};
function hatchPat(g, col, gap, ang) { const key = col + gap + ang; if (HP[key]) return HP[key]; const s = gap * 4, c = document.createElement('canvas'); c.width = s * 2; c.height = s * 2; const x = c.getContext('2d'); x.scale(2, 2); x.strokeStyle = col; x.lineWidth = gap * .3; const d = ang > 0 ? 1 : -1; for (let i = -8; i < 12; i++) { x.beginPath(); x.moveTo(i * gap, d > 0 ? 0 : s); x.lineTo(i * gap + s, d > 0 ? s : 0); x.stroke(); } const p = g.createPattern(c, 'repeat'); p.setTransform(new DOMMatrix().scale(.5)); return (HP[key] = p); }
// sh(g, path(g), fill, {hatch:[x,y,w,h] region of engraved shading, line})
export function sh(g, path, fill, o = {}) {
  g.beginPath(); path(g);
  if (PASS) { if (o.noEdge) return; g.fillStyle = g.strokeStyle = C.white; g.lineWidth = PASS * 2; g.lineJoin = g.lineCap = 'round'; g.fill(); g.stroke(); return; }
  g.fillStyle = fill; g.fill(o.rule || 'nonzero');
  if (o.hatch) { g.save(); g.clip(); g.fillStyle = hatchPat(g, o.hcol || 'rgba(20,42,40,.34)', o.gap || 8, o.ang ?? 1); g.fillRect(...o.hatch); g.restore(); }
  if (o.line) { g.strokeStyle = o.lcol || C.ink; g.lineWidth = o.line; g.lineJoin = 'round'; g.stroke(); }
}
export function ln(g, pts, w, col, curve) {     // ink / limb line
  g.beginPath(); g.moveTo(...pts[0]); if (curve) g.quadraticCurveTo(...pts[1], ...pts[2]); else pts.slice(1).forEach(p => g.lineTo(...p));
  g.lineCap = g.lineJoin = 'round'; g.strokeStyle = PASS ? C.white : col; g.lineWidth = PASS ? w + PASS * 2 : w; g.stroke();
}
export const R = (x, y, w, h, r = 0) => g => (r ? g.roundRect(x, y, w, h, r) : g.rect(x, y, w, h));
export const O = (x, y, rx, ry = rx, a = 0) => g => g.ellipse(x, y, Math.max(0, rx), Math.max(0, ry), a, 0, TAU);
export const P = pts => g => { pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.closePath(); };
export const at2 = (g, x, y, s, r, fn, flip) => { g.save(); g.translate(x, y); if (r) g.rotate(r); g.scale(flip ? -s : s, s); fn(g); g.restore(); };

// ---------- camera ----------
export function cam(g, z, x, y, fn, r = 0) { g.save(); g.translate(960, 540); if (r) g.rotate(r); g.scale(z, z); g.translate(-960 - x, -540 - y); fn(g); g.restore(); }
export const push = (g, info, t, fn, a = 1, b = 1.07, dx = 0, dy = 0) => { const k = ease.sine(clamp(t / info.dur)) ; cam(g, lerp(a, b, k), dx * k, dy * k, fn); };

// ---------- paper & guilloche ----------
export function bg(g, col = C.paper, col2 = null) { g.fillStyle = col2 ? linGrad(g, 0, 0, 0, 1080, [col, col2]) : col; g.fillRect(-960, -540, 3840, 2160); }
export function finish(g, a = 1) { const p = still('paper'); if (p) { g.save(); g.globalCompositeOperation = 'multiply'; g.globalAlpha = a; g.drawImage(p, 0, 0, 1920, 1080); g.restore(); } }
export function rosette(g, x, y, r, t, col, { k = 12, n = 10, amp = .16, base = .8, w = 1.6, k2 = 5, a = 1, draw = 1 } = {}) {
  g.save(); g.translate(x, y); g.rotate(t * .04); g.strokeStyle = col; g.lineWidth = w; g.globalAlpha *= a; const N = 200, M = Math.max(2, Math.floor(N * clamp(draw)));
  for (let i = 0; i < n; i++) { g.beginPath(); const ph = i / n * TAU; for (let j = 0; j <= M; j++) { const q = j / N * TAU, rr = r * (base + amp * Math.sin(k * q + ph) + amp * .35 * Math.cos(k2 * q - ph * 2 + t * .3)); j ? g.lineTo(rr * Math.cos(q), rr * Math.sin(q)) : g.moveTo(rr * Math.cos(q), rr * Math.sin(q)); } g.stroke(); }
  g.restore();
}
export function waves(g, y, h, t, col, { n = 9, len = 260, w = 1.6, a = .5, x0 = -40, x1 = 1960 } = {}) { g.save(); g.globalAlpha *= a; g.strokeStyle = col; g.lineWidth = w; for (let i = 0; i < n; i++) { g.beginPath(); for (let x = x0; x <= x1; x += 16) { const v = y + h * Math.sin(x / len * TAU / 2 + i / n * TAU + t * .25) * Math.cos(x / len * .37 + t * .1); x === x0 ? g.moveTo(x, v) : g.lineTo(x, v); } g.stroke(); } g.restore(); }
export function rays(g, x, y, r, t, col, n = 28, a = .35) { g.save(); g.translate(x, y); g.rotate(t * .03); g.globalAlpha *= a; g.fillStyle = col; for (let i = 0; i < n; i++) { const q = i / n * TAU; g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, r, q, q + TAU / n / 2); g.fill(); } g.restore(); }
export function banner(g, t, col, col2, line) { bg(g, col, col2); rays(g, 960, 560, 1500, t, line, 36, .10); rosette(g, 960, 540, 760, t, line, { a: .20, n: 12, k: 18 }); }

// ---------- type ----------
const F = { abril: ['Abril Fatface', 400], cond: ['Barlow Condensed', 700], thin: ['Barlow Condensed', 500], hand: ['Caveat', 700], play: ['Playfair Display', 900, 1], ui: ['Nunito', 900], book: ['Libre Baskerville', 400], bookb: ['Libre Baskerville', 700] };
export function tx(g, s, x, y, { f = 'abril', size = 90, col = C.ink, align = 'center', a = 1, sp = 0, r = 0, stroke = 0, scol = C.white, hatch = false, shadow = 0 } = {}) {
  if (a <= 0) return; const [fam, w, it] = F[f]; g.save(); g.globalAlpha *= clamp(a); g.translate(x, y); if (r) g.rotate(r); g.font = `${it ? 'italic ' : ''}${w} ${size}px "${fam}"`; g.textAlign = align; g.textBaseline = 'middle'; g.letterSpacing = sp + 'px';
  if (shadow) { g.fillStyle = 'rgba(16,30,30,.28)'; g.fillText(s, shadow * .6, shadow); }
  if (stroke) { g.lineJoin = 'round'; g.lineWidth = stroke * 2; g.strokeStyle = scol; g.strokeText(s, 0, 0); }
  g.fillStyle = col; g.fillText(s, 0, 0); if (hatch) { g.fillStyle = hatchPat(g, 'rgba(255,251,240,.35)', 6, 1); g.fillText(s, 0, 0); } g.restore();
}
export const wid = (g, s, size, f = 'abril', sp = 0) => { const [fam, w, it] = F[f]; g.save(); g.font = `${it ? 'italic ' : ''}${w} ${size}px "${fam}"`; g.letterSpacing = sp + 'px'; const v = g.measureText(s).width; g.restore(); return v; };
// kinetic line: words rise one by one. t0 = number, or array of times per word
export function kin(g, s, x, y, t, t0 = 0, o = {}) {
  const ws = s.split(' '), size = o.size || 90, f = o.f || 'abril', gap = wid(g, ' ', size, f, o.sp || 0) || size * .25, W = ws.map(w => wid(g, w, size, f, o.sp || 0)), tot = W.reduce((a, b) => a + b, 0) + gap * (ws.length - 1); let cx = o.align === 'left' ? x : x - tot / 2;
  ws.forEach((w, i) => { const s0 = Array.isArray(t0) ? (t0[i] ?? 0) : t0 + i * (o.step ?? .09), k = pop(t, s0, .42), hl = o.hi && o.hi.includes(i); if (t >= s0) { g.save(); g.translate(cx + W[i] / 2, y + (1 - k) * size * (SOFT ? .32 : .7)); g.rotate((1 - k) * (SOFT ? 0 : .12)); tx(g, w, 0, 0, { ...o, align: 'center', size: size, col: hl ? (o.hcol || C.red) : (o.col || C.ink), a: (SOFT ? smooth(prog(t, s0, s0 + .55)) : prog(t, s0, s0 + .12)) * (o.a ?? 1) }); g.restore(); } cx += W[i] + gap; });
}
export const strip = (g, s, x, y, t, t0, { size = 54, col = C.white, bgc = C.red, f = 'cond', r = -.02, sp = 2, align = 'center', amp = null } = {}) => {
  const big = clamp((size - 50) / 60), p = punch(t, t0, amp ?? .35 + .65 * big); if (!p) return; let w = wid(g, s, size, f, sp) + size * 1.1; if (align !== 'left') { const m = 2 * Math.min(x - 30, 1890 - x); if (w > m && m > 200) { size *= m / w; w = m; } } const h = size * 1.5; const paint = g => { g.save(); if (!SOFT) g.globalAlpha *= p.a; g.translate(align === 'left' ? x + w / 2 : x, y + (p.y || 0)); burst(g, w, h, p.u, bgc === C.white ? C.ink : bgc, 18, .35 + .65 * big); g.rotate(r + p.w * .035); g.scale(p.s, p.s); const d = 5 + 7 * big, pt = o => P([[-w / 2 + o, -h / 2 + 3 + o], [w / 2 - 3 + o, -h / 2 + o], [w / 2 + 2 + o, h / 2 - 2 + o], [-w / 2 + 4 + o, h / 2 + 2 + o]]);
  cut(g, c => { sh(c, pt(d), mix(bgc, '#0F1E1C', .5)); }, { edge: 0, shadow: 14 }); cut(g, c => sh(c, pt(0), bgc), { edge: 5, shadow: 0 }); tx(g, s, 0, size * .04, { f, size, col, sp }); g.restore(); }; SOFT ? layer(g, p.a, p.b, paint) : paint(g); };
// slam(): giant extruded word for the loudest beats
export const slam = (g, s, x, y, t, t0, { size = 260, col = C.white, side = C.ink, f = 'abril', r = -.04, sp = 0, amp = 1.5, d = 14, ring = C.white, lines = C.ink } = {}) => { const p = punch(t, t0, amp); if (!p) return; let w = wid(g, s, size, f, sp); const mx = 2 * Math.min(x - 36, 1884 - x); if (w > mx && mx > 200) { size *= mx / w; w = mx; } const h = size * .9; const paint = g => { g.save(); g.translate(x, y + (p.y || 0)); burst(g, w, h, p.u, lines, 26, 1.7); g.rotate(r + p.w * .04); g.scale(p.s, p.s); tx(g, s, d * .8 + 6, d + 12, { f, size, col: 'rgba(16,30,30,.35)', sp, stroke: 14, scol: 'rgba(16,30,30,.35)' }); for (let i = d; i > 0; i -= 2) tx(g, s, i * .8, i, { f, size, col: side, sp, stroke: 10, scol: side }); tx(g, s, 0, 0, { f, size, col, sp, stroke: 10, scol: side }); g.restore(); }; SOFT ? layer(g, p.a, p.b, paint) : paint(g); };
export const cite = (g, s, t = 9) => { const a = inn(t, .3), w = wid(g, s, 26, 'thin', .6) + 36; g.save(); g.globalAlpha *= a * .82; g.fillStyle = '#142A28'; g.beginPath(); g.roundRect(40, 1006, w, 44, 6); g.fill(); g.restore(); tx(g, s, 58, 1029, { f: 'thin', size: 26, col: C.white, align: 'left', a, sp: .6 }); };
export const money = v => '$' + Math.round(v).toLocaleString('en-US');
export function count(t, a, d, from, to, fn = ease.out) { return lerp(from, to, fn(prog(t, a, a + d))); }

// ---------- photographs ----------
export function pic(g, im, x, y, w, h, { r = 0, z = 1, px = .5, py = .5, b = 16, tape = 0, k = 1, label = '', shadow = 22 } = {}) {
  g.save(); g.translate(x, y); g.rotate(r); g.scale(k, k); g.shadowColor = 'rgba(16,30,30,.45)'; g.shadowBlur = shadow * E.PX; g.shadowOffsetY = 12 * E.PX; g.shadowOffsetX = 5 * E.PX; g.fillStyle = C.white; g.fillRect(-w / 2 - b, -h / 2 - b, w + 2 * b, h + 2 * b + (label ? 44 : 0)); g.shadowColor = 'transparent';
  g.fillStyle = C.paper2; g.fillRect(-w / 2, -h / 2, w, h); cover(g, im, -w / 2, -h / 2, w, h, z, px, py); g.strokeStyle = 'rgba(20,42,40,.5)'; g.lineWidth = 2; g.strokeRect(-w / 2, -h / 2, w, h); if (label) tx(g, label, 0, h / 2 + b + 12, { f: 'hand', size: 38 });
  if (tape) { g.fillStyle = 'rgba(229,166,47,.72)'; g.save(); g.translate(0, -h / 2 - b); g.rotate(-.05); g.fillRect(-70, -20, 140, 40); g.restore(); } g.restore();
}
// full-screen photograph / film with slow move and printed vignette
export function full(g, im, info, t, { z0 = 1.02, z1 = 1.14, x0 = .5, x1 = .5, y0 = .5, y1 = .5, dark = .25 } = {}) { const k = clamp(t / info.dur); g.fillStyle = C.ink; g.fillRect(0, 0, 1920, 1080); cover(g, im, 0, 0, 1920, 1080, lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)); vig(g, dark); }
export function vig(g, a = .35, col = '20,42,40') { const v = g.createRadialGradient(960, 540, 480, 960, 540, 1180); v.addColorStop(0, `rgba(${col},0)`); v.addColorStop(1, `rgba(${col},${a})`); g.fillStyle = v; g.fillRect(-200, -200, 2320, 1480); }
// old film: gate weave, scratches, flicker over whatever is drawn
export function oldfilm(g, t, a = 1) { const q = Math.floor(t * 12), r = rng(q + 7); g.save(); g.globalAlpha = a; g.fillStyle = `rgba(20,30,30,${.03 + .06 * r()})`; g.fillRect(0, 0, 1920, 1080); g.strokeStyle = 'rgba(255,248,225,.35)'; g.lineWidth = 2; if (r() < .5) { const x = r() * 1920; g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 6, 1080); g.stroke(); } g.fillStyle = 'rgba(20,30,30,.55)'; for (let i = 0; i < 5; i++) { g.beginPath(); g.ellipse(r() * 1920, r() * 1080, 2 + r() * 4, 2 + r() * 9, r() * 3, 0, TAU); g.fill(); } g.restore(); }
// banknote portrait: engraved photo in an oval guilloche frame
export function portrait(g, im, x, y, h, t, { name = '', sub = '', col = C.green, k = 1, r = 0, px = .5, py = .3, z = 1, pap = C.paper } = {}) {
  const w = h * .8; g.save(); g.translate(x, y); g.rotate(r); g.scale(k, k);
  cut(g, c => { sh(c, O(0, 0, w / 2 + 30, h / 2 + 30), pap); }, { edge: 4, shadow: 24 }); rosette(g, 0, 0, h * .56, t, col, { k: 24, n: 8, amp: .035, base: .93, a: .0, w: 1.4 });
  g.save(); g.beginPath(); g.ellipse(0, 0, w / 2, h / 2, 0, 0, TAU); g.clip(); cover(g, im, -w / 2, -h / 2, w, h, z, px, py); g.restore();
  g.strokeStyle = col; g.lineWidth = 5; g.beginPath(); g.ellipse(0, 0, w / 2 + 2, h / 2 + 2, 0, 0, TAU); g.stroke(); g.lineWidth = 1.6; for (let i = 0; i < 6; i++) { g.beginPath(); for (let j = 0; j <= 240; j++) { const q = j / 240 * TAU, d = 15 + 7 * Math.sin(q * 48 + i / 6 * TAU); const X = (w / 2 + d) * Math.cos(q), Y = (h / 2 + d) * Math.sin(q); j ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.stroke(); }
  if (name) { const nw = Math.max(wid(g, name, 46, 'cond', 3), 160) + 70; cut(g, c => sh(c, P([[-nw / 2, h / 2 - 12], [nw / 2, h / 2 - 12], [nw / 2 - 18, h / 2 + 24], [nw / 2, h / 2 + 60], [-nw / 2, h / 2 + 60], [-nw / 2 + 18, h / 2 + 24]]), col), { edge: 4, shadow: 10 }); tx(g, name, 0, h / 2 + 26, { f: 'cond', size: 46, col: C.white, sp: 3 }); if (sub) tx(g, sub, 0, h / 2 + 92, { f: 'play', size: 34, col: C.ink }); }
  g.restore();
}
// the banknote itself
export function bill(g, x, y, w, t, { r = 0, k = 1, val = '1', title = 'THE PSYCHOLOGY OF MONEY', im = null, col = C.green, pap = '#EAF0D8', centre = null, sub = '' } = {}) {
  const h = w * .44; g.save(); g.translate(x, y); g.rotate(r); g.scale(k, Math.abs(k)); cut(g, c => sh(c, R(-w / 2, -h / 2, w, h, 6), pap), { edge: 0, shadow: 30, sy: 16 });
  g.save(); g.beginPath(); g.rect(-w / 2, -h / 2, w, h); g.clip(); waves(g, 0, h * .32, t, col, { n: 12, len: w * .28, a: .32, x0: -w / 2, x1: w / 2, w: 1.5 }); rosette(g, 0, 0, h * .62, t, col, { k: 16, n: 10, a: .35 }); rosette(g, -w * .36, 0, h * .3, -t, col, { k: 9, n: 8, a: .7 }); rosette(g, w * .36, 0, h * .3, t, col, { k: 9, n: 8, a: .7 }); g.restore();
  g.strokeStyle = col; g.lineWidth = w * .008; g.strokeRect(-w / 2 + w * .018, -h / 2 + w * .018, w * .964, h - w * .036); g.lineWidth = 2; g.strokeRect(-w / 2 + w * .03, -h / 2 + w * .03, w * .94, h - w * .06);
  tx(g, title, 0, -h * .385, { f: 'cond', size: w * .036, col, sp: w * .006 }); for (const s of [-1, 1]) tx(g, val, s * w * .36, 0, { size: h * .34, col: C.ink, stroke: 6, scol: pap }); if (sub) tx(g, sub, 0, h * .385, { f: 'play', size: w * .036, col: C.ink });
  if (im) { const ph = h * .62; g.save(); g.beginPath(); g.ellipse(0, 0, ph * .4, ph / 2, 0, 0, TAU); g.clip(); cover(g, im, -ph * .4, -ph / 2, ph * .8, ph, 1, .5, .2); g.restore(); g.strokeStyle = col; g.lineWidth = 5; g.beginPath(); g.ellipse(0, 0, ph * .4, ph / 2, 0, 0, TAU); g.stroke(); } if (centre) centre(g, h); g.restore();
}
// confetti / falling scraps (deterministic)
export function scraps(g, t, n, cols, { seed = 5, vy = 170, size = 18, y0 = -80, spread = 1920, sway = 50, up = 0 } = {}) { const r = rng(seed); for (let i = 0; i < n; i++) { const x = r() * spread, sp = .6 + r() * .9, p = r() * 1300, w = size * (.6 + r()), c = cols[i % cols.length], q = r() * 6; let y = (p + t * vy * sp) % 1300; if (up) y = 1300 - y; g.save(); g.translate(x + Math.sin(t * 1.6 * sp + q) * sway, y + y0); g.rotate(q + t * sp * 1.4); g.scale(1, Math.cos(t * 3 * sp + q)); g.fillStyle = c; g.fillRect(-w, -w * .5, w * 2, w); g.restore(); } }
export function chart(g, pts, x, y, w, h, k, col, wd = 10) { const n = pts.length - 1, m = clamp(k) * n; g.beginPath(); let last; for (let i = 0; i <= Math.floor(m); i++) { last = [x + w * i / n, y - h * pts[i]]; i ? g.lineTo(...last) : g.moveTo(...last); } const f = m - Math.floor(m); if (f > 0) { const i = Math.floor(m); last = [x + w * m / n, y - h * lerp(pts[i], pts[i + 1], f)]; g.lineTo(...last); } g.strokeStyle = col; g.lineWidth = wd; g.lineJoin = g.lineCap = 'round'; g.stroke(); return last; }
// ---------- book page with marker animation ----------
// marker stroke: rough highlighter bar revealed left -> right by k (multiply, like a real pen)
export function marker(g, x, y, w, h, k, col = '#FFD84A', seed = 1) { if (k <= 0) return; k = clamp(k); const r = rng(seed * 77 + 3), n = 14, top = [], bot = []; for (let i = 0; i <= n; i++) { top.push((r() - .5) * h * .13); bot.push((r() - .5) * h * .13); } g.save(); const A0 = g.globalAlpha; g.globalCompositeOperation = 'multiply'; for (const [o, a] of [[0, .92], [h * .1, .35]]) { g.beginPath(); for (let i = 0; i <= n; i++) g.lineTo(x - h * .16 + (w * k + h * .32 * k) * i / n, y - h / 2 + top[i] + o * .5); for (let i = n; i >= 0; i--) g.lineTo(x - h * .16 + (w * k + h * .32 * k) * i / n + h * .07, y + h / 2 + bot[i] - o * .5); g.closePath(); g.globalAlpha = A0 * a; g.fillStyle = col; g.fill(); } g.restore(); }
export function scribble(g, x, y, rx, ry, k, col = C.red, w = 7, seed = 2) { if (k <= 0) return; g.save(); g.strokeStyle = col; g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); const N = 70, M = Math.floor(N * clamp(k)); for (let i = 0; i <= M; i++) { const q = -2.2 + i / N * 7.1, e = 1 + noise(i * .21, seed) * .06 + i / N * .07; const X = x + rx * e * Math.cos(q), Y = y + ry * e * Math.sin(q); i ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.stroke(); g.restore(); }
export function under(g, x, y, w, k, col = C.red, wd = 7, seed = 4) { if (k <= 0) return; g.save(); g.strokeStyle = col; g.lineWidth = wd; g.lineCap = 'round'; g.beginPath(); for (let i = 0; i <= 24 * clamp(k); i++) { const X = x + w * i / 24, Y = y + noise(i * .4, seed) * 5 - Math.sin(i / 24 * 3.1) * 4; i ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.stroke(); g.restore(); }
export const arrow = (g, x0, y0, cx, cy, x1, y1, k, col = C.red, w = 7) => { if (k <= 0) return; k = clamp(k); g.save(); g.strokeStyle = col; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; g.beginPath(); let X, Y, px = x0, py = y0; for (let i = 0; i <= 30 * k; i++) { const q = i / 30; [px, py] = [X ?? x0, Y ?? y0]; X = (1 - q) ** 2 * x0 + 2 * q * (1 - q) * cx + q * q * x1; Y = (1 - q) ** 2 * y0 + 2 * q * (1 - q) * cy + q * q * y1; i ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.stroke(); if (k > .9) { const a = Math.atan2(Y - py, X - px); g.beginPath(); for (const s of [-1, 1]) { g.moveTo(X, Y); g.lineTo(X - 30 * Math.cos(a + s * .5), Y - 30 * Math.sin(a + s * .5)); } g.stroke(); } g.restore(); };
// handwriting that writes itself on
export function write(g, s, x, y, t, t0, { size = 90, col = C.ink, dur = null, align = 'left', f = 'hand' } = {}) { const k = prog(t, t0, t0 + (dur ?? s.length * .045)); if (k <= 0) return; const w = wid(g, s, size, f), X = align === 'center' ? x - w / 2 : align === 'right' ? x - w : x; g.save(); g.beginPath(); g.rect(X - 20, y - size, (w + 40) * k, size * 2); g.clip(); tx(g, s, X, y, { f, size, col, align: 'left' }); g.restore(); }
// wrap a quote; words -> [{w,x,y,wid}]
function layout(g, s, size, W, lh, f) { const sp = wid(g, ' ', size, f) || size * .28, out = []; let x = 0, y = 0; for (const w of s.split(' ')) { const q = wid(g, w, size, f); if (x + q > W && x > 0) { x = 0; y += lh; } out.push({ w, x, y, q }); x += q + sp; } return { out, h: y + lh, sp }; }
// page(): a page of the book. quote = exact words. marks: [{from,to (word index), t0,t1, col, kind:'hl'|'circle'|'under'}]
export function page(g, quote, t, { x = 960, y = 540, w = 1180, r = -.025, size = 60, lh = 1.62, marks = [], chapter = '', no = '', before = 2, after = 2, k = 1, f = 'book', gutter = 1 } = {}) {
  const M = w * .1, L = layout(g, quote, size, w - 2 * M, size * lh, f), gl = size * .95, bh = before * gl + L.h + after * gl + 210, y0 = -bh / 2;
  g.save(); g.translate(x, y); g.rotate(r); g.scale(k, k); g.shadowColor = 'rgba(16,30,30,.5)'; g.shadowBlur = 40 * E.PX; g.shadowOffsetY = 20 * E.PX; g.fillStyle = '#FBF5E4'; g.fillRect(-w / 2, y0, w, bh); g.shadowColor = 'transparent';
  if (gutter) { const lg = g.createLinearGradient(-w / 2, 0, -w / 2 + 150, 0); lg.addColorStop(0, 'rgba(80,60,30,.38)'); lg.addColorStop(.35, 'rgba(80,60,30,.12)'); lg.addColorStop(1, 'rgba(80,60,30,0)'); g.fillStyle = lg; g.fillRect(-w / 2, y0, 150, bh); }
  tx(g, chapter || 'THE PSYCHOLOGY OF MONEY', 0, y0 + 48, { f: 'thin', size: 25, sp: 4, a: .65 }); if (no) tx(g, no, 0, y0 + bh - 38, { f: 'book', size: 22, a: .6 });
  const grey = (yy, n, sd) => { const rr = rng(sd); for (let i = 0; i < n; i++) { let X = -w / 2 + M; const end = w / 2 - M - (i === n - 1 && sd > 50 ? w * .3 : 0); while (X < end - 20) { const q = Math.min(end - X, size * (.5 + rr() * 1.7)); g.fillStyle = 'rgba(20,42,40,.13)'; g.beginPath(); g.roundRect(X, yy + i * gl - size * .13, q, size * .26, 5); g.fill(); X += q + size * .24; } } };
  grey(y0 + 112, before, 9); const qy = y0 + 112 + before * gl + size * .35, qx = -w / 2 + M; grey(qy + L.h - size * .1, after, 77);
  const NZ = z => z.toLowerCase().replace(/[^a-z0-9%$.]/g, '').replace(/\.$/, ''); marks = marks.map(m => { if (!m.s) return m; const q = m.s.split(' ').map(NZ), ws = L.out.map(o => NZ(o.w)); const i = ws.findIndex((_, a) => q.every((z, b) => ws[a + b] === z)); if (i < 0) console.log('ERROR mark not found', m.s); return { ...m, from: i, to: i + q.length - 1 }; });
  const run = (m, fn) => { const ws = L.out.slice(m.from ?? 0, (m.to ?? L.out.length - 1) + 1), rows = []; for (const o of ws) { const l = rows[rows.length - 1]; if (l && l.y === o.y) l.x1 = o.x + o.q; else rows.push({ y: o.y, x0: o.x, x1: o.x + o.q }); } const tot = rows.reduce((a, b) => a + b.x1 - b.x0, 0); let acc = 0; rows.forEach((l, i) => { const a = lerp(m.t0, m.t1, acc / tot); acc += l.x1 - l.x0; fn(l, prog(t, a, lerp(m.t0, m.t1, acc / tot)), i); }); };
  marks.filter(m => (m.kind || 'hl') === 'hl').forEach((m, j) => run(m, (l, q, i) => marker(g, qx + l.x0, qy + l.y + size * .06, l.x1 - l.x0, size * 1.28, q, m.col, i + j * 5 + 1)));
  for (const o of L.out) tx(g, o.w, qx + o.x, qy + o.y, { f, size, align: 'left', col: '#1A2423' });
  marks.forEach((m, j) => { if (m.kind === 'under') run(m, (l, q, i) => under(g, qx + l.x0, qy + l.y + size * .66, l.x1 - l.x0, q, m.col || C.red, 7, i + j)); if (m.kind === 'circle') run(m, (l, q) => scribble(g, qx + (l.x0 + l.x1) / 2, qy + l.y + 4, (l.x1 - l.x0) / 2 + 26, size * .78, q, m.col || C.red, 7, j)); });
  g.restore(); return L;
}
// graph paper + axes
export function grid(g, x, y, w, h, { col = 'rgba(43,122,120,.28)', step = 48, pap = '#FBF5E4', r = 0, sh: s = 26 } = {}) { g.save(); g.translate(x + w / 2, y + h / 2); g.rotate(r); g.translate(-w / 2, -h / 2); g.shadowColor = 'rgba(16,30,30,.4)'; g.shadowBlur = s * E.PX; g.shadowOffsetY = 12 * E.PX; g.fillStyle = pap; g.fillRect(0, 0, w, h); g.shadowColor = 'transparent'; g.strokeStyle = col; g.lineWidth = 1.5; g.beginPath(); for (let i = step; i < w; i += step) { g.moveTo(i, 0); g.lineTo(i, h); } for (let i = step; i < h; i += step) { g.moveTo(0, i); g.lineTo(w, i); } g.stroke(); g.restore(); }
export function axes(g, x, y, w, h, t, t0, { xl = [], yl = [], col = C.ink, size = 32 } = {}) { const k = ease.out(prog(t, t0, t0 + .6)); g.save(); g.strokeStyle = col; g.lineWidth = 6; g.lineCap = 'round'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + w * k, y); g.moveTo(x, y); g.lineTo(x, y - h * k); g.stroke(); g.restore(); xl.forEach(([p, s]) => { if (k > p * .9) tx(g, s, x + w * p, y + 36, { f: 'cond', size, col }); }); yl.forEach(([p, s]) => { if (k > p * .9) { tx(g, s, x - 18, y - h * p, { f: 'cond', size, col, align: 'right' }); g.fillStyle = alpha(col, .15); g.fillRect(x, y - h * p - 1.5, w * k, 3); } }); }
export function area(g, pts, x, y, w, h, k, col) { const n = pts.length - 1, m = clamp(k) * n; g.save(); g.beginPath(); g.moveTo(x, y); let X = x; for (let i = 0; i <= m; i++) { X = x + w * i / n; g.lineTo(X, y - h * pts[i]); } g.lineTo(X, y); g.closePath(); g.globalAlpha = .35; g.fillStyle = col; g.fill(); g.globalAlpha = 1; g.fillStyle = hatchPat(g, alpha(col, .6), 10, 1); g.fill(); g.restore(); }
