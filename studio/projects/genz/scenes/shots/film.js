import { registerShot } from '/engine/core.js'; import { show } from '/engine/lens/show.js'; import './s1_clocks.js'; import './s2_tired.js'; import './s3_roach.js'; import './s4_three.js'; import './s5_stops.js'; import './s6_slow.js'; import './s8_reply.js';
registerShot('film', { draw(g, t) { show(g, t); } });
