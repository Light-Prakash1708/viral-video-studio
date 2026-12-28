// People on cards, standing in the 3D world. The drawing itself lives in toon.js
import * as T from './toon.js'; import { live, card, paint, hsh, clamp } from './gl.js'; const { sin, cos, PI, abs, round } = Math; export const CAST = T.CAST; export { T };
const hatOf = C => C.hat ? (g, h, sx) => T.hat[C.hat](g, h, sx) : null, UH = 1125, S = 1125 / 1035;
const draw = (g, C, t, q, px, pw) => { const k = px / UH; g.translate(pw / 2, 214 * k); g.scale(k, k); T.full(g, C, t, { onHead: q.back ? null : hatOf(C), ...q }); };
// a full figure. fn(t) -> { walk, back, hands, hold, mood, look, hd ... }. H = height in metres
export const figure = (k, H, fn, o = {}) => { const C = typeof k === 'string' ? CAST[k] : k, px = o.px || 640, pw = o.pw || round(px * .62), m = live(pw, px, H * S * pw / px, H * S, (g, t, ...r) => draw(g, C, t, fn(t, ...r) || {}, px, pw), { base: 1, keep: o.keep, ...o }); return m; };
export const still = (k, H, q = {}, o = {}) => { const C = typeof k === 'string' ? CAST[k] : k, px = o.px || 520, pw = o.pw || round(px * .62); return card(H * S * pw / px, H * S, { base: 1, ...o, a: paint(pw, px, g => draw(g, C, 1.7 + (q.seed || 0), { bl: 0, ...q }, px, pw)) }); };
// head and shoulders on a square card, H metres wide. The eyes sit at .56 of its height
export const bust = (k, H, fn, o = {}) => live(1024, 1024, H, H, (g, t, ...r) => { const q = fn(t, ...r) || {}, C = q.C ? { ...CAST[k], ...q.C } : CAST[k]; const hs = (C.hs || 1) - 1; g.translate(512, 452 + hs * 185); g.scale(2.06 * (1 - .28 * hs), 2.06 * (1 - .28 * hs)); if (q.under) q.under(g, t); T.bustP(g, C, t, { onHead: hatOf(C), seed: k.length + k.charCodeAt(0) % 7, ...q }); if (q.over) q.over(g, t); }, { ...o });
