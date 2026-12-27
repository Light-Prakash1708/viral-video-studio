// covers: the boy, his mother made of smoke, and the question
import * as Z from '/engine/darshan/stage.js';
const { W, H, View, plate, near, light, fig, ghost, glow, smoke, letter, wash, drift, vigw, DAWN, B7, MAA, sun } = Z;
export const thumb = (g, o = {}) => { const v = new View({ z: 1.12, x: 30, y: -30, fx: 960, fy: 500 }), t = 2; light({ ...DAWN, dir: [.9, -.5], amb: [.98, .92, .94] }); plate(g, v, 'ghat', { t, f: 'saturate(1.12) contrast(1.05)' }); sun(g, 1240, 470, 760, '#ffdca0', .5); 
  ghost(g, t, 'maaT', MAA, { f: -.3, hands: [[-64, -112], [-40, -84]], look: [-.6, .5], dn: .5, m: 'smile', tilt: -.06, lean: -.06 }, 1360, 1470, 5.9, 1, { col: '#fffaf2', col2: '#ffe0c4', a: .12, r: 12, body: .86, wob: 3, solid: 1 }); fig(g, t, B7, 600, 1580, 9.0, { f: .28, look: [.7, -.4], e: 'kind', m: 'soft', wor: 1.4, tear: 1, sh: 0, nb: 1 }, { key: '#ffe2b0', keyA: .5, rimA: 1, rimW: 1.1 }); near(g, v, 'ghat', { f: 'brightness(.8)' }); drift(g, t, { n: 60, a: .9 }); vigw(g, .55);
  if (o.text !== 0) { letter(g, 'WHERE DID', 1400, 160, { size: 138, w: 600, ls: 2 }); letter(g, 'SHE GO?', 1400, 300, { size: 178, w: 600, ls: 2 }); } };
