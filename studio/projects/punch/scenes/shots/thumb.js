// cover: everyone got him wrong
import * as Z from './k.js';
const { zoo, at, hug, vig, W, H } = Z;
export const thumb = g => { const t = 2.1; zoo(g, t, 'dusk', { x: -92, y: -196, z: 3.4 }, { moon: 0, on: g => at(g, 0, -150, 1.5, g => hug(g, t, { e: 'wide', look: [.7, -.1], m: 'soft', br: .6 }), 30) }); vig(g, .5, '#1a0a2a'); g.save(); g.textAlign = 'left'; const big = (s, x, y, size, col) => { g.font = `400 ${size}px "Rozha One"`; g.lineJoin = 'round'; g.strokeStyle = '#140a20'; g.lineWidth = size * .2; g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y); }; big('NOT', 60, 330, 270, '#ffffff'); big('HIS', 60, 590, 270, '#ffffff'); big('MOTHER', 60, 850, 230, '#ffd84a'); g.restore(); };
