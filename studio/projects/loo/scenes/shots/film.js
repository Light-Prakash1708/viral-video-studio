// THE RING: how a plane toilet works
import { registerShot } from '/engine/core.js'; import { show, T } from '/project/scenes/parts/common.js';
import '/project/scenes/parts/p1.js'; import '/project/scenes/parts/p2.js'; import '/project/scenes/parts/p3.js'; import { caps } from '/project/scenes/parts/cuts.js';
registerShot('film', { draw(g, t) { show(g, t); T.post(g, t); caps(g, t); } });
