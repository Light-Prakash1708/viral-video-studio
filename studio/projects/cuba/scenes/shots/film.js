// 1:57 A.M. The night America bombed Cuba. One film, five parts.
import { registerShot } from '/engine/core.js'; import { show } from '/engine/lens/show.js';
for (const p of [1, 2, 3, 4, 5, 6, 7, 8, 9]) try { await import(`/project/scenes/parts/p${p}.js`); } catch (e) { console.log('ERROR part', p, e.stack || e); }
registerShot('film', { draw(g, t) { show(g, t); } });
