// THE ONE PAISA WAR
import { registerShot } from '/engine/core.js'; import { show, T, sayAll } from '/project/scenes/parts/common.js';
import '/project/scenes/parts/p1.js'; import '/project/scenes/parts/p2.js'; import '/project/scenes/parts/p3.js'; import '/project/scenes/parts/p4.js'; import '/project/scenes/parts/p5.js'; import '/project/scenes/parts/p6.js'; import { caps } from '/project/scenes/parts/cuts.js';
registerShot('film', { draw(g, t) { show(g, t); T.post(g, t); sayAll(g, t); caps(g, t); } });
