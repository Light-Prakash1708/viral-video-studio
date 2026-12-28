// Coverage: where the film leaves the wide shot and goes to a face
import * as G from '/engine/lens/gl.js'; import { cover } from '/engine/katha/perform.js'; import * as W from '/engine/katha/world.js'; const { s, e, w, we } = G, { P, M } = W; const at = (d, x, y, h) => ({ at: P(d, x, y), h: M(d, h) });
// two strangers on the steps
cover(w('a2', 'she', 1) - .1, s('a3') - .5, 'anuT', { size: 'cu', side: -.4, lead: .1 });
cover(s('a3') - .1, e('a3') + .15, 'sadhu', { size: 'mcu', side: .5, lead: -.14 });
cover(s('a4') - .3, e('a4') + .35, 'anuT', { size: 'cu', side: -.4, lead: .12 });
cover(w('a5', 'ask') - .1, w('a5', 'in', 1) - .3, null, { ...at(9.4, 1010, 985, 330), side: .5, up: .3, push: .14 });
cover(w('a5', 'in', 1) - .3, s('a6') - .35, 'sadhu', { size: 'cu', side: .4 });
cover(s('a6') - .35, e('a6') + .3, 'anuT', { size: 'ecu', side: -.25, push: .12 });
cover(s('a7') - .1, w('a7', 'show') - .35, 'sadhu', { size: 'cu', side: .4, lead: -.1 });
// story one
cover(w('b3', 'bet') + .1, w('b3', 'but') - .2, null, { ...at(10, 1400, 760, 420), side: -.5, up: -.2, push: .16 });
cover(w('b3', 'so') + .4, w('b3', 'to') - .2, 'vinata', { size: 'cu', side: .4, lead: -.1 });
cover(w('b3', 'her') - .3, w('b3', 'asks') + .5, 'gboy', { size: 'mcu', side: -.5, up: -.2 });
cover(w('b5', 'live') - .5, w('b5', 'kept') - .3, null, { ...at(9.6, 960, 520, 360), side: .5, push: .18, roll: .05 });
cover(w('b7', 'everlasting') - .2, w('b7', 'in') - .15, null, { ...at(8.8, 960, 822, 330), side: -.4, push: .12 });
cover(w('b7', 'hands') + .55, w('b7', "doesn't") - .05, 'garuda', { size: 'ecu', side: .25, push: .1 });
cover(w('b7', "doesn't") - .05, s('b8') - .5, 'garuda', { size: 'cu', side: -.35 });
cover(w('b8', 'says') - .1, w('b8', 'let') + .1, 'garuda', { size: 'mcu', side: .4, lead: .12 });
cover(w('b8', 'let') + .1, s('b9') - .48, 'vinata', { size: 'cu', side: -.4 });
cover(w('b9', 'cut') - .4, w('b9', 'look') - .4, null, { ...at(8.6, 960, 350, 560), side: .4, up: -.2, push: .14 });
// story two
cover(w('c2', 'demon') - .3, w('c2', 'who') - .15, 'tarak', { size: 'cu', side: -.5, up: -.3 });
cover(w('c2', 'ask') - .2, w('c2', 'so') - .25, 'tarak', { size: 'mcu', side: .6, up: -.4, lead: .16 });
cover(w('c3', 'baby') - .3, w('c3', 'seven') - .3, 'tarak', { size: 'ecu', side: .3 });
cover(w('c3', 'son') - .5, s('c4') - .5, 'tarak', { size: 'cu', side: -.4, up: -.3, push: .14 });
cover(w('c4', 'lost') - .2, w('c4', 'shut') + .5, 'shiva', { size: 'cu', side: -.35 });
cover(w('c4', "wasn't") - .1, s('c5') - .5, 'shiva', { size: 'ecu', side: .25, push: .12 });
cover(w('c5', "didn't") - .5, w('c5', 'waited') - .5, 'parvati', { size: 'cu', side: .4, lead: -.1 });
cover(w('c5', 'her') - .2, w('c5', 'and', 1) - .25, 'parvati', { size: 'mcu', side: -.4 });
cover(w('c5', 'opened') - .55, w('c5', 'eyes') + .45, 'shiva', { size: 'ecu', side: -.2, push: .14 });
cover(w('c8', 'wives') - .3, w('c8', 'six', 1) - .1, 'kr2', { size: 'mcu', side: -.5, lead: .2, truck: .5 });
cover(w('c8', 'rumour') - .1, w('c8', 'them') + .4, 'kr3', { size: 'mcu', side: .4, lead: .14, dy: .16 });
cover(w('c8', "wasn't") - .1, w('c8', 'they') - .7, 'kr5', { size: 'mcu', side: -.4, dy: .2 });
cover(w('c8', 'same') - .15, s('c9') - .56, 'kr4', { size: 'cu', side: .4 });
cover(w('c9', 'with') - .2, w('c9', 'one') - .3, 'kr6', { size: 'cu', side: -.4, lead: .1 });
cover(w('c9', 'mother') - .4, w('c9', 'you') + .1, null, { ...at(9.6, 1210, 900, 300), side: .5, push: .14 });
cover(w('c10', 'none') - .2, s('c11') - .48, null, { ...at(9.2, 960, 735, 640), side: .3, push: .08 });
cover(w('c12', 'asked') - .2, w('c12', 'wanted') + .4, 'skanda', { size: 'cu', side: -.4 });
cover(w('c12', 'six') - .4, s('c13') - .3, 'kr1', { size: 'mcu', side: .5, lead: .22, truck: .6 });
cover(s('c13') - .15, w('c13', 'come') - .2, 'skanda', { size: 'cu', side: .35 });
cover(s('c15') - .1, w('c15', "who's") - .2, 'anuT', { size: 'cu', side: -.4 });
cover(s('c16') - .25, w('c16', 'she') + .5, 'sadhu', { size: 'cu', side: .4 });
// story three
cover(w('d2', 'war') - .3, w('d2', 'five') - .2, 'yudhO', { size: 'cu', side: .4, lead: .1 });
cover(w('d2', 'their') - .3, w('d2', 'they', 1) - .3, 'drauO', { size: 'cu', side: -.4, lead: .1 });
cover(w('d3', 'draupadi') + .1, w('d3', 'first') + .5, 'drauO', { size: 'mcu', side: -.4 });
cover(w('d3', 'nakula') - .7, w('d3', 'arjuna') - .4, 'yudhO', { size: 'cu', side: .4, lead: .1 });
cover(w('d4', 'gods') - .3, s('d5') - .5, 'yudhO', { size: 'cu', side: -.4, lead: .12 });
cover(w('d5', 'place') - .3, e('d5') - .5, 'indra', { size: 'ecu', side: .3 });
cover(w('d6', "he's", 1) - .2, w('d6', 'and') - .1, 'yudhO', { size: 'ecu', side: .25, push: .12 });
cover(w('d8', 'behind') - .2, w('d8', 'way') + .4, 'yudhO', { size: 'mcu', side: .4 });
// the pair that travels together
cover(s('e3') - .2, w('e3', 'the') - .3, 'sadhu', { size: 'cu', side: .4 });
cover(w('e4', 'priest') - .2, w('e4', 'two') + .2, 'priest', { size: 'mcu', side: -.4, up: -.2 });
cover(w('e4', 'big') - .5, w('e4', 'not', 1) - .15, 'bride', { size: 'cu', side: .4 });
cover(w('e4', 'not', 1) - .15, w('e4', 'the', 6) - .3, 'groom', { size: 'cu', side: -.4 });
cover(w('e6', 'was') - .3, s('f1') - .65, 'anuT', { size: 'cu', side: .3, lead: -.08 });
// the losing side
cover(w('f2', 'best') - .3, w('f2', 'class') + .4, 'shukra', { size: 'mcu', side: -.4, up: -.1 });
cover(w('f2', 'was', 1) - .1, w('f2', 'class', 1) + .55, 'shukra', { size: 'cu', side: .4 });
cover(w('f2', 'demons') - .3, w('f2', 'losing') - .3, 'tarak:2', { size: 'cu', side: -.4, up: -.2 });
cover(w('f3', 'while') - .2, w('f3', 'war') - .4, 'kavya', { size: 'cu', side: .4 });
cover(w('f3', 'house') + .1, w('f3', 'took') - .2, 'kavya', { size: 'ecu', side: -.25 });
cover(s('f5') + .1, w('f5', 'gave') + .1, 'shiva', { size: 'cu', side: .4, up: -.2 });
cover(w('f5', 'it') - .2, s('f6') - .55, 'shukra', { size: 'cu', side: -.4 });
cover(s('f6') - .2, e('f6') + .3, 'anuT', { size: 'cu', side: -.4 });
cover(s('f7') + .1, w('f7', "it's") - .2, 'sadhu', { size: 'cu', side: .4 });
cover(w('f8', 'somebody', 1) - .1, e('f8') + .1, 'anuT', { size: 'cu', side: -.3 });
// morning
cover(s('g2') - .15, e('g2') + .3, 'anuT', { size: 'cu', side: -.4 });
cover(w('g3', 'leave') - .3, w('g3', 'only') + .4, 'sadhu', { size: 'cu', side: .4 });
cover(w('g3', 'bright') - .1, e('g3') + .5, 'anuT', { size: 'cu', side: -.3, up: .15 });
cover(w('g4', 'little') - .3, w('g4', 'looking') + .2, 'bus', { size: 'cu', side: -.4, lead: -.08 });
cover(w('g4', 'empty') - .4, e('g4') + .3, null, { ...at(9.1, 696, 759, 250), side: .35, push: .06 });
cover(s('g5') - .15, e('g5') + .3, 'bus', { size: 'cu', side: .3 });
cover(s('g6') - .3, w('g6', 'long') - .36, 'anuT', { size: 'cu', side: .3 });
cover(s('g7') - .4, e('g7') + .45, 'bus', { size: 'ecu', side: -.2, push: .1 });
