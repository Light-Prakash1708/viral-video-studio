// Coverage: where the film leaves the wide shot and goes to a face
import * as G from '/engine/lens/gl.js'; import { cover } from '/engine/katha/perform.js'; const { s, e, w, we } = G; globalThis.PERF.nosnap = 1;
// the roof
cover(w('a3', 'keeps') - .3, w('a3', 'keeps') + 2.0, 'nani', { size: 'mcu', side: -.4, lead: .12 });
cover(w('a4', 'now') - .3, w('a4', 'now') + 1.5, 'nani', { size: 'cu', side: .4, lead: .1 });
cover(w('a5', 'every') - .5, w('a5', 'which') - .5, 'anu', { size: 'cu', side: -.5, lead: -.1 });
cover(w('a5', 'because') + .3, s('a6') - .4, 'anu', { size: 'ecu', side: .2, push: .12 });
// story one
cover(w('b1', 'his') - .4, w('b1', 'and') - .4, 'vrik', { size: 'cu', side: -.6, up: -.35 });
cover(w('b2', 'only') - .2, w('b2', 'lifts') - .35, 'vrik', { size: 'cu', side: .5, up: -.2 });
cover(w('b3', 'why') - .3, w('b3', 'would') + .7, 'shiva', { size: 'cu', side: -.3, lead: .1 });
cover(w('b4', 'no') - .35, w('b4', 'ask') - .3, 'shiva', { size: 'cu', side: .5, lead: .1 });
cover(e('b4') - 1.3, s('b5') - .1, 'vrik', { size: 'cu', side: -.4, lead: -.1 });
cover(w('b6', 'goes') - .9, w('b6', 'but') - .3, 'shiva', { size: 'mcu', side: -.5 });
cover(w('b6', 'dangerous') - .5, w('b6', 'looks') - .2, 'vrik', { size: 'ms', side: .6, up: -.5 });
cover(w('b6', 'empty') + .1, w('b6', 'try') + .1, 'vrik', { size: 'cu', side: -.5, up: -.2 });
cover(w('b9', 'mohini') - .8, w('b9', 'mohini') + 1.0, 'mohini', { size: 'cu', side: .4, lead: -.1 });
cover(w('b9', 'who') - .4, s('b10') - .5, 'vrik', { size: 'mcu', side: -.4, lead: -.1 });
cover(w('b10', "he's") - .1, w('b10', 'happy') + .5, 'vrik', { size: 'cu', side: .4 });
cover(w('b11', 'good') - .5, w('b11', 'evil') + .6, 'nani', { size: 'mcu', side: -.4, lead: .1 });
cover(s('b12') - .35, s('b13') - .56, 'anu', { size: 'cu', side: .3 });
cover(w('b14', 'what') - .2, s('b15') - .42, 'vrik', { size: 'cu', side: .5, up: -.3 });
// story two
cover(w('c1', 'jaya') - .35, w('c1', 'vijaya') - .22, 'jaya', { size: 'mcu', side: .3, lead: -.42, up: -.25 });
cover(w('c1', 'vijaya') - .22, s('c2') - .42, 'vijaya', { size: 'mcu', side: -.3, lead: .42, up: -.25 });
cover(w('c3', 'come') - .25, s('c4') - .36, 'jaya', { size: 'cu', side: .5, up: -.35 });
cover(w('c6', 'nobody') - .3, w('c6', 'and') - .3, 'vijaya', { size: 'cu', side: -.4, up: -.2 });
cover(w('c6', 'to', 2) - .2, w('c6', 'everybody') + .5, 'jaya', { size: 'cu', side: .4 });
cover(w('c8', 'so') - .25, w('c8', 'is') + .1, 'jaya', { size: 'cu', side: .4 });
cover(s('c10') - .1, w('c10', 'but') - .2, 'vishnu', { size: 'cu', side: -.4 });
cover(w('c11', 'seven') + 1.9, w('c11', 'or') - .15, 'vishnu', { size: 'ecu', side: .3 });
cover(w('c15', 'ten') - .3, w('c15', 'and') - .3, 'ravana', { size: 'mcu', side: -.3, up: -.3 });
cover(w('c16', 'flute') - .5, s('c17') - .45, 'krishna', { size: 'cu', side: .4 });
cover(w('c17', 'somebody') - .5, s('c18') - .55, 'krishna', { size: 'cu', side: -.35, push: .12 });
cover(w('c18', 'the', 1) - .15, w('c18', 'a') + .15, 'kingA', { size: 'cu', side: .3 });
cover(w('c18', 'as') - .3, w('c18', 'way') + .45, 'krishna', { size: 'cu', side: -.4 });
cover(w('c20', 'then') + .1, w('c20', 'one') - .2, 'riya', { size: 'cu', side: .4, lead: .1 });
cover(w('c20', "it's") - .2, w('c20', 'look') - .3, 'riya', { size: 'cu', side: -.4 });
// story three
cover(w('d2', 'eighty') - .2, w('d2', 'nobody') - .3, 'drona', { size: 'cu', side: .4, up: -.2 });
cover(w('d3', 'one') - .1, w('d3', 'he') - .5, 'drona', { size: 'ecu', side: -.3 });
cover(w('d3', 'his') - .1, w('d3', 'ashwatthama') + .75, 'kumar', { size: 'cu', side: .4 });
cover(w('d6', "doesn't") - .2, w('d6', 'so') - .15, 'drona', { size: 'cu', side: -.4 });
cover(w('d6', 'never') - .3, w('d6', 'yudhishthira') - .35, 'yudh', { size: 'mcu', side: .3 });
cover(w('d8', 'is') - .25, e('d8') + .4, 'drona', { size: 'ecu', side: .3, push: .12 });
cover(w('d9', 'dead') + .4, w('d9', 'the') - .25, 'yudh', { size: 'ecu', side: -.2 });
cover(w('d11', 'closes') - .2, w('d11', 'and') - .35, 'drona', { size: 'ecu', side: .2 });
cover(w('d12', 'good') - .3, w('d12', 'evil') + .8, 'nani', { size: 'mcu', side: -.4, lead: .1 });
cover(s('d13') - .35, s('d14') - .56, 'anu', { size: 'cu', side: .3 });
cover(w('d15', 'walks') - .1, w('d15', 'camp') - .1, 'ashwa', { size: 'cu', side: -.4, up: -.3 });
cover(w('d16', 'won') - .35, w('d16', 'it') - .25, 'yudh', { size: 'cu', side: .3 });
cover(w('d16', 'somebody') - .25, s('d17') - .55, 'mohini', { size: 'cu', side: -.4 });
cover(w('d17', 'kindness') - .3, w('d17', 'but') - .55, 'nani', { size: 'cu', side: .4 });
cover(w('d17', 'know') - .5, w('d17', 'which') - .25, 'dad', { size: 'cu', side: -.3 });
// the end
cover(w('e3', 'nobody') - .35, w('e3', 'which') - .25, 'dev', { size: 'cu', side: .3 });
cover(w('e4', 'who') - .4, s('e5') - .45, 'nani', { size: 'cu', side: -.4 });
cover(w('e5', 'good') - .2, w('e5', 'now') - .3, 'anug', { size: 'mcu', side: .4 });
cover(s('e6') - .35, s('e6') + 1.0, 'nani', { size: 'cu', side: .3 });
