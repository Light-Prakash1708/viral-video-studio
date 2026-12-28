globalThis.LEAN = 1; import { registerShot } from '/engine/core.js'; import { show } from '/engine/lens/show.js'; import './a.js'; import './b.js'; import './c.js'; import './d.js'; import './e.js'; import './f.js';
registerShot('film', { draw(g, t) { show(g, t); } });
