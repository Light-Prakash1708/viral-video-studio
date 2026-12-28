// small helpers shared by all scenes of the film
import * as G from '/engine/lens/gl.js'; import * as W from './world.js'; import * as F from './figure.js'; import { mix } from '/engine/lens/toon.js'; const { clamp, lerp, sm, seg, U } = G, { sin, cos, PI, abs, max, min } = Math;
// a person in the painting: feet at sheet point x, y; hpx = body height in sheet pixels
export const act = (sc, k, d, x, y, hpx, fn, o = {}) => { const m = F.hero(k, W.M(d, hpx), fn, { ro: -d * 10 + 5, fogK: 0, lit: 0, emit: 1, ...o }); W.place(m, d, x, y); m.userData.d = d; m.userData.hpx = hpx; sc.add(m); return m; };
export const go = (m, x, y) => W.place(m, m.userData.d, x, y);
export const flash = (g, a, c = '255,244,214') => { if (a <= .004) return; g.save(); g.globalAlpha = 1; g.fillStyle = `rgba(${c},${min(1, a)})`; g.fillRect(0, 0, 1920, 1080); g.restore(); };
export const fadeIn = (t, a, d = .6) => 1 - sm(seg(t, a, a + d)), fadeOut = (t, a, d = .6) => sm(seg(t, a - d, a));
// breathing speech, mouth from the real voice
export const talk = (t, id) => G.mouth(t, id);
// a soft dark pool under the feet
export const shade = (sc, d, x, y, w, a = .5, h = .22) => { const m = G.card(W.M(d, w), W.M(d, w * h), { a: G.paint(256, 64, g => { const z = g.createRadialGradient(128, 32, 0, 128, 32, 128); z.addColorStop(0, `rgba(12,5,26,${a})`); z.addColorStop(.6, `rgba(12,5,26,${a * .55})`); z.addColorStop(1, 'rgba(12,5,26,0)'); g.save(); g.scale(1, .25); g.translate(0, 96); g.fillStyle = z; g.fillRect(0, -200, 256, 600); g.restore(); }), emit: 1, lit: 0, fogK: 0, ro: -d * 10 + 4 }); W.place(m, d, x, y); sc.add(m); return m; };
// running legs and arms: ph = phase in turns, s = stride
export const run = (ph, s = 1, o = {}) => { const a = ph * PI * 2, f = q => { const u = a + (q > 0 ? PI : 0), c = cos(u), z = sin(u); return [c * 190 * s + 20, 884 - max(0, z) * 190 * s - (z > 0 ? 10 : 0)]; }, h = q => { const u = a + (q > 0 ? 0 : PI); return [cos(u) * 150 * s + 40, 330 - sin(u) * 60 * s - abs(cos(u)) * 30]; }; return { fl: f(-1), fr: f(1), hl: h(-1), hr: h(1), kl: -1, kr: -1, el: 1, er: 1, lean: .24, hip: [0, -26 * abs(sin(a)) * s + 6], face: 1, legF: cos(a) > 0 ? 'l' : 'r', front: 'r', wind: [-1.3, -.05], tol: .5 * max(0, sin(a)), tor: .5 * max(0, -sin(a)), ...o }; };
export const mood3 = (a, b, k) => k < .5 ? a : b;
// a soft dark cloud behind lettering on a bright picture
export const veil = (sc, w, h, c = '30,10,60', a = .8) => { const m = G.card(w, h, { a: G.paint(256, 128, g => { const z = g.createRadialGradient(128, 64, 0, 128, 64, 128); z.addColorStop(0, `rgba(${c},${a})`); z.addColorStop(.55, `rgba(${c},${a * .62})`); z.addColorStop(1, `rgba(${c},0)`); g.save(); g.scale(1, .5); g.translate(0, 64); g.fillStyle = z; g.fillRect(0, -200, 256, 600); g.restore(); }), emit: 1, lit: 0, fogK: 0, dt: false, ro: 899 }); sc.add(m); return m; };
export { mix };
