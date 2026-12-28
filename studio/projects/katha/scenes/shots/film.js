globalThis.LEAN = 1; globalThis.ACT = 1; import { registerShot } from '/engine/core.js'; import { show } from '/engine/lens/show.js'; import './cover.js'; import './a.js'; import './b1.js'; import './b2.js'; import './b3.js'; import './c1.js'; import './c2.js'; import './d1.js'; import './d2.js'; import './e.js';
registerShot('film', { draw(g, t) { show(g, t); } });
