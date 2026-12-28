import { registerShot } from '/engine/core.js'; import { show } from '/engine/lens/show.js'; import './s1_room.js'; import './s2_kiran.js'; import './s3_tick.js'; import './s4_knife.js'; import './s5_count.js'; import './s6_other.js'; import './s7_law.js'; import './s8_map.js'; import './s9_fair.js'; import './s11_again.js';
registerShot('film', { draw(g, t) { show(g, t); } });
