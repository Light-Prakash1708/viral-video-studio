// "This Train Is Lying to Raj": Blender world + three.js Theory Mode, grade, labels and captions.
import { registerShot } from '/engine/core.js';
import { theoryKit, paper, word, tag, captions, E, PI, sin, cos, clamp, lerp, ease, prog, rr } from '/engine/theory/kit.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
const cl = s => s.toLowerCase().replace(/[^a-z0-9]/g, ''), io = (t, a, b) => ease.inOut(prog(t, a, b)), out = (t, a, b) => ease.out(prog(t, a, b)), back = (t, a, b) => ease.outBack(prog(t, a, b));
const load = f => new GLTFLoader().loadAsync(`/project/assets/${f}.glb`).then(g => { let m; g.scene.updateMatrixWorld(true); g.scene.traverse(o => { if (o.isMesh) m = o; }); const q = m.geometry.clone(); q.applyMatrix4(m.matrixWorld); return q; });
const GEO = Object.fromEntries(await Promise.all(['train', 'eyes'].map(async k => [k, await load(k)])));
const FPS = 24, IM = new Map();
const frameImg = t => { const f = Math.max(0, Math.round(t * FPS)), u = `/project/frames/${String(f).padStart(5, '0')}.jpg`; const im = IM.get(u); if (im) return im === 'x' ? null : im; if (E.want) E.want.set(u, new Promise(r => { const i = new Image(); i.onload = () => { IM.set(u, i); if (IM.size > 12) IM.delete(IM.keys().next().value); r(); }; i.onerror = () => { IM.set(u, 'x'); r(); }; i.src = u; })); return null; };
const SP = .72, NG = 5, GX = i => -.6 + i * 2.35; let bloomC;
registerShot('film', { kind: '3d',
  init(T, info) {
    const K = theoryKit(T), { THREE } = T, B = T.stage({ fov: 40, sky: ['#071d5c', '#0d3aa0', '#0a2a7e'], fog: false, bloom: .42, bloomThreshold: .62, ambient: 1 }), L = K.lineM, bp = {};
    const fill = new THREE.MeshBasicMaterial({ color: '#0c3798', polygonOffset: true, polygonOffsetFactor: 2, polygonOffsetUnits: 2 });
    const g = bp.train = new THREE.Group(), e = new THREE.EdgesGeometry(K.bare(GEO.train), 28), e2 = new THREE.EdgesGeometry(K.bare(GEO.eyes), 40); g.add(new THREE.Mesh(GEO.train, fill), K.segs(e.attributes.position.array, L('#d6c2ff', 1.7)), new THREE.Mesh(GEO.eyes, new THREE.MeshBasicMaterial({ color: '#2a5cc8', polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 })), K.segs(e2.attributes.position.array, L('#ffffff', 2.0))); B.add(g);
    const rail = []; for (const z of [-.84, .84]) for (const y of [-.02, -.16]) rail.push(-40, y, z, 22, y, z); B.add(K.segs(rail, L('#bfe8ff', 3.2)));
    const G = []; for (let x = -40; x <= 22; x += 1) G.push(x, -.6, -16, x, -.6, 14); for (let z = -16; z <= 14; z++) G.push(-40, -.6, z, 22, -.6, z); B.add(K.segs(G, L('#4c8dff', 1.2, .24)));
    bp.st = [...Array(NG)].map((_, i) => { const h = new THREE.Group(); h.userData.b = [0, 1, 2].map(j => { const bx = new THREE.BoxGeometry(.42, .14, 2.7), m = new THREE.Group(); m.add(new THREE.Mesh(bx, new THREE.MeshBasicMaterial({ color: '#ffc400' })), K.lines(bx, L('#fff3b0', 2.6))); m.position.set((j - 1) * .66, -.25, 0); h.add(m); return m; }); h.position.x = GX(i); B.add(h); return h; });
    const W = E.words, beats = info.shot.beats, b = Object.fromEntries(beats.map(x => [x.id, x])), at = (id, s, n = 0) => { const q = W.filter(x => cl(x.word).startsWith(s) && x.start >= b[id].start - .15 && x.start < b[id].end + .05); return (q[n] ?? q[0] ?? { start: b[id].start }).start; };
    const st = { THREE, B, bp, beats, at, gl: R(T), b }; st.stage = { render() { if (st.mode !== 'bl') B.render(); }, dispose() { B.dispose(); } }; return st;
    function R() { return K.R.domElement; }
  },
  draw(st, t) {
    const { bp, B, at, b } = st, bi = st.beats.findIndex((x, i) => t < x.end || i === st.beats.length - 1); st.id = st.beats[bi].id; st.t0 = st.beats[bi].start; st.end = st.beats[bi].end;
    const in1 = b.m8_1.start - .1, out1 = b.m9_1.start - .06; st.in1 = in1; st.inv = false; st.w = 0;
    if (t < in1 || t > out1 + .36) { st.mode = 'bl'; return; }
    if (t < in1 + .5) { st.mode = 'mix'; st.w = prog(t, in1, in1 + .5); } else if (t >= out1) { st.mode = 'mix'; st.inv = true; st.w = prog(t, out1, out1 + .36); } else st.mode = 'bp';
    const s0 = at('m8_2', 'paint'), ea = at('m8_2', 'eating'), w = t - in1, cam = B.camera; st.s0 = s0; st.ea = ea;
    const X = t < ea - .5 ? -5.3 + .62 * w : -5.3 + .62 * (ea - .5 - in1) + Math.min(4.3, (t - ea + .5) ** 2 * 2.1); st.X = X; bp.train.position.set(X, .02 + .02 * sin(t * 30) * (t > ea - .5), 0);
    cam.position.set(7.9 - w * .22, 6.0 - w * .10, 14.4 - w * .12); cam.lookAt(-1.25 + w * .05, 1.75, 0); if (cam.fov !== 47) { cam.fov = 47; } cam.setViewOffset(1080, 1920, 0, -225, 1080, 1920); cam.updateMatrixWorld();
    bp.st.forEach((h, i) => h.userData.b.forEach((m, j) => { const k = back(t, s0 - .12 + i * .13 + j * .035, s0 + .2 + i * .13 + j * .035), x = h.position.x + (j - 1) * .66, ek = prog(X + 1.1, x - .2, x + .75); m.visible = k > .01 && ek < 1; m.scale.set(1, 1, Math.max(.01, k * (1 - .6 * ek))); m.position.y = -.25 + 1.9 * sin(ek * PI / 2); m.rotation.z = 1.0 * ek; }));
    st.eaten3 = bp.st.filter(h => X + 1.1 > h.position.x).length; st.eaten = bp.st.filter(h => X + 1.1 > h.position.x + .7).length;
  },
  overlay(g, t, info, st) {
    const W = 1080, H = 1920, { id, t0, end, at, b } = st, V = new st.THREE.Vector3(), pj = p => { V.set(...p).project(st.B.camera); return [(V.x + 1) * W / 2, (1 - V.y) * H / 2]; };
    const dusk = id === 'm5_1' || id === 'm5_2';
    const bl = () => { const im = frameImg(t); g.imageSmoothingQuality = 'high'; if (!im) { g.fillStyle = '#d99a62'; g.fillRect(0, 0, W, H); return; } g.drawImage(im, 0, 0, W, H);
      bloomC ||= Object.assign(document.createElement('canvas'), { width: 270, height: 480 }); const c = bloomC.getContext('2d'); c.globalCompositeOperation = 'source-over'; c.filter = 'blur(9px) brightness(.92) contrast(1.35)'; c.drawImage(im, 0, 0, 270, 480); c.filter = 'none'; g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = dusk ? .34 : .20; g.drawImage(bloomC, 0, 0, W, H); g.restore();   // halation
      g.save(); g.globalCompositeOperation = 'soft-light'; const v = g.createLinearGradient(0, 0, 0, H); v.addColorStop(0, dusk ? 'rgba(20,40,120,.45)' : 'rgba(20,70,140,.22)'); v.addColorStop(.5, 'rgba(255,190,110,.10)'); v.addColorStop(1, dusk ? 'rgba(20,10,40,.5)' : 'rgba(255,150,60,.24)'); g.fillStyle = v; g.fillRect(0, 0, W, H); g.restore();
      if (!dusk && !/^m(7_2|11|6|10_2|12)/.test(id)) { g.save(); g.globalCompositeOperation = 'screen'; const q = g.createRadialGradient(W * .06, H * .30, 0, W * .06, H * .30, 1150); q.addColorStop(0, 'rgba(255,205,130,.34)'); q.addColorStop(.4, 'rgba(255,170,90,.12)'); q.addColorStop(1, 'rgba(255,150,80,0)'); g.fillStyle = q; g.fillRect(0, 0, W, H); g.restore(); } };
    const vig = (a = .40) => { const v = g.createRadialGradient(W / 2, H * .47, 600, W / 2, H * .47, 1230); v.addColorStop(0, 'rgba(18,8,36,0)'); v.addColorStop(1, `rgba(18,8,36,${a})`); g.fillStyle = v; g.fillRect(0, 0, W, H); };
    const BP = () => { g.drawImage(st.gl, 0, 0, W, H); paper(g, W, H); };
    if (st.mode === 'bl') { bl(); vig(dusk ? .55 : .40); } else if (st.mode === 'bp') BP(); else { const A = st.inv ? BP : bl, C = st.inv ? () => { bl(); vig(); } : BP, r = 20 + ease.inOut(st.w) * 1500, c = [540, 900]; A(); if (!st.inv) vig(); g.save(); g.beginPath(); g.arc(...c, r, 0, 7); g.clip(); C(); g.restore(); g.save(); g.globalCompositeOperation = 'lighter'; for (const [w, q] of [[80, .12], [36, .28], [11, .95]]) { g.strokeStyle = `rgba(150,230,255,${q})`; g.lineWidth = w; g.beginPath(); g.arc(...c, r, 0, 7); g.stroke(); } g.restore(); }
    const T = (s, x, y, a, o = {}) => { const z = o.out ?? 1e9; tag(g, s, x, y, { ...o, k: lerp(.86, 1, out(t, a, a + .3)), a: prog(t, a, a + .2) * (1 - prog(t, z - .2, z)) }); }, bt = { edge: '#08246e' };
    const cw = (s, x, y, a, o = {}) => word(g, s, x, y + 26 * (1 - out(t, a, a + .28)), { ...o, k: 1, a: prog(t, a, a + .16) * (1 - prog(t, (o.out ?? 1e9) - .18, o.out ?? 1e9)) });
    if (st.mode !== 'bl' && !st.inv) {   // ---- Theory Mode labels
      g.save(); if (st.mode === 'mix') g.globalAlpha = prog(st.w, .7, 1); const fast = io(t, st.ea - .30, st.ea + .25), on = out(t, st.s0 - .05, st.s0 + .35), tr = pj([st.X + .6, 3.0, 0]), PX = 70, PY = 312, PW = 940, PH = 500, ink = '#eaf7ff', open = out(t, st.in1 + .30, st.in1 + .75), n = at('m8_1', 'nothing'), hotc = fast > .5 ? '#ffc400' : on > .5 ? '#8fe3ff' : '#ff9d92';
      tag(g, 'THEORY MODE', 540, 222, { size: 62, bg: '#eaf7ff', col: '#0b2f86', edge: '#0b2f86', a: prog(t, st.in1 + .35, st.in1 + .6) });
      // sight line: from the bottom of the panel to the train, never through the words
      g.save(); g.globalAlpha *= open; g.setLineDash([20, 18]); g.lineDashOffset = -t * 90; g.lineWidth = 6; g.strokeStyle = hotc; g.beginPath(); g.moveTo(300, PY + PH); g.lineTo(lerp(300, tr[0], .92), lerp(PY + PH, tr[1], .92)); g.stroke(); g.restore();
      // instrument panel
      g.save(); g.translate(0, PY + PH / 2); g.scale(1, Math.max(.01, open)); g.translate(0, -PY - PH / 2); rr(g, PX, PY, PW, PH, 44); g.fillStyle = 'rgba(7,28,92,.94)'; g.fill(); g.lineWidth = 6; g.strokeStyle = 'rgba(190,225,255,.9)'; g.stroke(); g.lineWidth = 3; g.strokeStyle = 'rgba(190,225,255,.35)'; g.beginPath(); g.moveTo(540, PY + 40); g.lineTo(540, PY + 350); g.moveTo(PX + 40, PY + 372); g.lineTo(PX + PW - 40, PY + 372); g.stroke();
      { const ex = 300, ey = PY + 200, o = lerp(.86, .98, fast), look = on > .3 ? clamp((tr[0] - ex) / 420, -1, 1) * 46 + fast * 12 * sin(t * 22) : 46 * sin(t * 2.6), sq = lerp(.55 + .06 * sin(t * 3), 1, fast); g.save(); for (let k = 0; k < 3; k++) { const q = (t * 1.6 + k / 3) % 1; g.globalAlpha = fast * (1 - q) * .6; g.lineWidth = 5; g.strokeStyle = '#ffc400'; g.beginPath(); g.ellipse(ex, ey, 150 + q * 60, 95 + q * 60, 0, 0, 7); g.stroke(); } g.restore();
        g.save(); g.translate(ex, ey); g.scale(o, o); g.beginPath(); g.moveTo(-190, 0); g.quadraticCurveTo(0, -205 * sq, 190, 0); g.quadraticCurveTo(0, 205 * sq, -190, 0); g.closePath(); g.fillStyle = '#0b2f86'; g.fill(); g.lineWidth = 12; g.strokeStyle = ink; g.lineJoin = 'round'; g.stroke(); g.clip(); g.beginPath(); g.arc(look, 14, 74, 0, 7); g.fillStyle = fast > .5 ? '#ffc400' : '#7fb8ff'; g.fill(); g.beginPath(); g.arc(look, 14, lerp(40, 28, fast), 0, 7); g.fillStyle = '#06123c'; g.fill(); g.beginPath(); g.arc(look - 22, -10, 13, 0, 7); g.fillStyle = '#fff'; g.fill(); g.restore(); }
      { const cx = 770, cy = PY + 262, R = 178, a0 = PI * 1.0, a1 = PI * 2.0, v = fast > 0 ? lerp(.16, .90, ease.outBack(fast)) + .012 * sin(t * 40) * fast : on > .2 ? lerp(.10, .22, on) : .5 + .42 * sin(t * 5.1) * sin(t * 3.3); g.lineCap = 'round'; g.lineWidth = 26; for (let k = 0; k < 9; k++) { g.strokeStyle = k / 8 <= v + .02 && on > .2 ? (k > 5 ? '#ffc400' : '#8fe3ff') : 'rgba(150,190,255,.28)'; g.beginPath(); g.arc(cx, cy, R, a0 + (k + .14) * PI / 9, a0 + (k + .86) * PI / 9); g.stroke(); }
        const an = a0 + PI * clamp(v, 0, 1); g.lineWidth = 14; g.strokeStyle = ink; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + cos(an) * 128, cy + sin(an) * 128); g.stroke(); g.beginPath(); g.arc(cx, cy, 24, 0, 7); g.fillStyle = hotc; g.fill(); g.font = '700 46px Fredoka'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#bcd6ff'; g.fillText('slow', cx - R + 4, cy + 58); g.fillStyle = fast > .5 ? '#ffc400' : '#bcd6ff'; g.fillText('fast', cx + R - 4, cy + 58); }
      { const eaten = Math.min(3, st.eaten3), msg = [['how fast is it?', st.in1 + .5, n - .12, ink], ['nothing to measure', n - .1, st.s0 - .05, '#ff9d92'], ['now count the stripes', st.s0, st.ea - .30, '#8fe3ff'], ['whoa. FAST!', st.ea - .28, 1e9, '#ffc400']]; g.save(); g.beginPath(); g.rect(PX, PY + 378, PW, 118); g.clip(); g.font = '700 74px Fredoka'; g.textAlign = 'center'; g.textBaseline = 'middle'; for (const [m, a, z, c] of msg) { const k = out(t, a, a + .3), e = ease.in(prog(t, z - .12, z)); if (k > 0 && e < 1) { g.fillStyle = c; g.fillText(m, 540, PY + 440 + (1 - k) * 110 - e * 110); } } g.restore(); }
      g.restore();
      // speed streaks behind the train once the eye has something to count
      if (fast > 0) { g.save(); g.globalCompositeOperation = 'lighter'; g.lineCap = 'round'; for (let k = 0; k < 9; k++) { const q = (t * 2.6 + k * .37) % 1, y0 = 940 + (k * 71) % 420; g.globalAlpha = fast * .5 * sin(q * PI); g.lineWidth = 6; g.strokeStyle = k % 3 ? '#8fe3ff' : '#ffc400'; const x = 1150 - q * 1400; g.beginPath(); g.moveTo(x, y0 + x * .10); g.lineTo(x + 170, y0 + (x + 170) * .10); g.stroke(); } g.restore(); }
      g.restore();
    } else if (st.mode === 'bl') {
      if (id === 'm2_1') { const a = at('m2_1', 'sixty'); T('60 mph', 540, 262, a - .08, { size: 104, bg: '#ffc400' }); T('almost 100 km/h', 540, 398, a + .22, { size: 50, bg: '#fffaf0' }); }
      if (id === 'm2_2') T('what Raj sees', 540, 255, t0 + .15, { size: 60, bg: '#fffaf0' });
      if (id === 'm4_1') T('the size-speed illusion', 540, 262, at('m4_1', 'slower') - .3, { size: 62, bg: '#fffaf0' });
      if (id === 'm4_2') { const a = at('m4_2', 'same'); T('60 mph', 800, 452, a - .05, { size: 62, bg: '#5b2a86', col: '#fff' }); T('60 mph', 285, 800, a + .15, { size: 62, bg: '#ffc400' }); }
      if (id === 'm5_2') { const a = at('m5_2', 'ten') - .25; g.save(); g.globalAlpha = prog(t, a, a + .6); g.font = '700 74px Fredoka'; g.textAlign = 'center'; g.fillStyle = '#fff3dc'; g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 24; g.fillText('about 10 people. Every day.', 540, 330); g.restore(); }
      if (id === 'm7_1') T('behaviour scientists', 540, 420, at('m7_1', 'team') - .1, { size: 66, bg: '#fffaf0' });
      if (id === 'm9_1') ['one', 'two', 'three'].forEach((w, i) => { const a = at('m9_1', w); if (t > a - .04 && t < a + .52) cw('CHOMP!', [330, 740, 540][i], [330, 300, 320][i], a - .02, { size: 124 + i * 14, col: '#ffd23f', r: [-.12, .1, -.05][i], out: a + .5 }); });
      if (id === 'm10_1') { const l = at('m10_1', 'long'), h = at('m10_1', 'short'); if (t < h - .5) cw('hooooooonk', 540, 300, l - .1, { size: 92, col: '#cfd6ea', out: h - .55 }); [h, h + .34].forEach((a, i) => { if (t > a - .02 && t < a + .9) cw('HONK!', i ? 730 : 350, i ? 430 : 300, a, { size: 150, col: '#ffd23f', r: i ? .1 : -.1, out: a + .85 }); }); }
      if (id === 'm13_2') { const a = Math.max(at('m13_2', 'late', 1) + .35, end - 1.15); T('Never cross the tracks.', 540, 270, a, { size: 62, bg: '#ffc400' }); }
      if (id === 'm1' && t < .3) { } }
    captions(g, t, st, { y: st.mode === 'bl' ? 1560 : 1690, hot: st.mode === 'bl' ? '#ffd23f' : '#ffe28a' });
  } });
