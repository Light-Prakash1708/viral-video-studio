// render.mjs — deterministic frame renderer (headless Chromium -> ffmpeg), parallel workers.
//   node render.mjs --project projects/my-video                      full video  -> build/video_silent.mp4
//   node render.mjs --project P --from 30 --to 45 --scale 0.5         preview a range
//   node render.mjs --project P --sheet                               one still per shot -> build/sheets/*.png
//   node render.mjs --project P --stills 3.5,12,40                    stills at times -> build/stills
//   node render.mjs --project P --styles emerald,ember,arctic,sakura,retro --at 3.5,12,40   style comparison grid
// Options: --workers N  --scale K  --style ID  --debug  --format png|jpeg  --crf 18  --gl auto|gpu|swiftshader  --out FILE
import http from 'node:http';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const args = {}; { const a = process.argv.slice(2); for (let i = 0; i < a.length; i++) { if (a[i].startsWith('--')) { const k = a[i].slice(2); const v = a[i + 1] && !a[i + 1].startsWith('--') ? a[++i] : true; args[k] = v; } } }
if (!args.project) { console.error('usage: node render.mjs --project projects/<name> [options]'); process.exit(1); }
const PROJECT = path.resolve(args.project);
const BUILD = path.join(PROJECT, 'build'); fs.mkdirSync(BUILD, { recursive: true });
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml' };

function listScenes(dir, base) { let out = []; if (!fs.existsSync(dir)) return out; for (const f of fs.readdirSync(dir).sort()) { const p = path.join(dir, f); if (fs.statSync(p).isDirectory()) out = out.concat(listScenes(p, `${base}/${f}`)); else if (f.endsWith('.js') && !f.startsWith('_')) out.push(`${base}/${f}`); } return out; }
const server = http.createServer((req, res) => {
  const url = decodeURIComponent(req.url.split('?')[0]);
  if (url === '/__manifest') { res.writeHead(200, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }); return res.end(JSON.stringify(listScenes(path.join(PROJECT, 'scenes'), '/project/scenes'))); }
  const p = url.startsWith('/project/') ? path.join(PROJECT, url.slice(9)) : path.join(ROOT, url);
  if (!(p.startsWith(ROOT) || p.startsWith(PROJECT)) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream', 'Cache-Control': 'no-store' }); fs.createReadStream(p).pipe(res);
}).listen(0);
const PORT = server.address().port;
const gl = args.gl || (process.platform === 'linux' ? 'swiftshader' : 'auto');
const LAUNCH = { ...(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {}), args: [...(gl === 'cpu' ? [] : ['--ignore-gpu-blocklist', '--enable-unsafe-swiftshader']), '--disable-dev-shm-usage', ...(gl === 'swiftshader' ? ['--use-angle=swiftshader'] : []), ...(gl === 'cpu' ? ['--disable-gpu', '--disable-accelerated-2d-canvas', '--disable-gpu-compositing'] : []), ...(gl === 'gpu' ? ['--enable-gpu', '--use-angle=default'] : [])] };
const FORMAT = args.format === 'jpeg' ? 'jpeg' : 'png';
const CFG = JSON.parse(fs.readFileSync(path.join(PROJECT, 'config.json'), 'utf8'));
const FPS = CFG.fps || 24;

async function openPlayer(browser, style) {
  const qs = new URLSearchParams(); if (args.scale) qs.set('scale', args.scale); if (style || args.style) qs.set('style', style || args.style); if (args.debug) qs.set('debug', '1');
  const page = await browser.newPage({ viewport: { width: 640, height: 360 } });
  page.on('pageerror', e => console.log('[pageerror]', e.message));
  page.on('console', m => { const t = m.text(); if (/ERROR|missing/i.test(t)) console.log('[page]', t); });
  await page.goto(`http://localhost:${PORT}/player.html?${qs}`);
  await page.waitForFunction('window.READY === true || !!window.BOOT_ERROR', null, { timeout: 120000 });
  const boot = await page.evaluate('window.BOOT_ERROR'); if (boot) throw new Error('Player failed to boot: ' + boot);
  const [w, h] = await page.evaluate('window.OUT'); await page.setViewportSize({ width: w, height: h });
  return page;
}
// grab: the picture straight from the canvas (much faster than a page screenshot); only for films drawn on one canvas
const grab = (page, f) => page.evaluate(async i => { await window.renderFrame(i); const c = document.getElementById('main'), b = await new Promise(r => c.toBlob(r, 'image/jpeg', .95)), u = new Uint8Array(await b.arrayBuffer()); let s = ''; for (let k = 0; k < u.length; k += 32768) s += String.fromCharCode.apply(null, u.subarray(k, k + 32768)); return btoa(s); }, f).then(s => Buffer.from(s, 'base64'));
const shot = (page, f) => args.grab ? grab(page, f) : page.evaluate(i => window.renderFrame(i), f).then(() => page.screenshot({ type: FORMAT, ...(FORMAT === 'jpeg' ? { quality: 94 } : {}) }));
const fmtT = s => `${Math.floor(s / 60)}m${String(Math.round(s % 60)).padStart(2, '0')}s`;

// --prof t1,t2,... : how long one frame takes to draw at these moments
async function catprof() { const b = await chromium.launch(LAUNCH), pg = await openPlayer(b); for (const t of String(args.cat).split(',').map(Number)) { const r = await pg.evaluate(async t => { const G = await import('/engine/lens/gl.js'); await window.renderFrame(Math.round(t * 24)); await window.renderFrame(Math.round(t * 24) + 1); const R = G.rr(), S = SCN(), gl = R.getContext(), px = new Uint8Array(4), A = []; S.traverse(o => { if (o.material && o.visible) A.push(o); }); const T = n => { let m = 1e9; for (let i = 0; i < n; i++) { const a = performance.now(); R.render(S, G.cam); gl.readPixels(5, 5, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); m = Math.min(m, performance.now() - a); } return m; }; const all = T(2), o = []; for (const x of A) { const v = A.map(q => q.visible); A.forEach(q => { q.visible = q === x; }); const d = T(1); A.forEach((q, i) => { q.visible = v[i]; }); const F = x.material.fragmentShader || ''; o.push([d, (x.isPoints ? 'motes' + x.geometry.attributes.sd.count + '/' + x.material.uniforms.sz?.value : F.includes('uFocus') ? 'card' : F.slice(0, 200).replace(/\s+/g, ' ').slice(-60)) + '@' + x.position.z.toFixed(0)]); } A.forEach(q => { q.visible = false; }); const none = T(2); A.forEach(q => { q.visible = true; }); o.sort((a, b) => b[0] - a[0]); return 'all ' + all.toFixed(0) + ' empty ' + none.toFixed(0) + ' n' + A.length + ' | ' + o.slice(0, 14).map(q => q[1] + '=' + (q[0] - none).toFixed(0)).join('  '); }, t); console.log(t, r); } await b.close(); }
async function cpuprof() { const b = await chromium.launch(LAUNCH), pg = await openPlayer(b), c = await pg.context().newCDPSession(pg); for (const t of String(args.cpu).split(',').map(Number)) { await pg.evaluate(t => window.renderFrame(Math.round(t * 24)), t); await c.send('Profiler.enable'); await c.send('Profiler.start'); await pg.evaluate(async t => { for (let i = 1; i < 4; i++) await window.renderFrame(Math.round(t * 24) + i); }, t); const { profile: P } = await c.send('Profiler.stop'); const S = {}, dt = P.timeDeltas; const N = new Map(P.nodes.map(n => [n.id, n])); P.samples.forEach((id, i) => { const n = N.get(id).callFrame, k = n.functionName + ' ' + n.url.split('/').pop() + ':' + n.lineNumber; S[k] = (S[k] || 0) + dt[i] / 3000; }); console.log(t, Object.entries(S).sort((a, b) => b[1] - a[1]).slice(0, 16).map(([k, v]) => k + '=' + v.toFixed(0)).join('  ')); } await b.close(); }
async function profile() { const b = await chromium.launch(LAUNCH), pg = await openPlayer(b); for (const t of String(args.prof).split(',').map(Number)) { const r = await pg.evaluate(async t => { const c = document.getElementById('main'), g = c.getContext('2d'), o = []; for (let i = 0; i < 2; i++) { const a = performance.now(); await window.renderFrame(Math.round(t * 24) + i); const m = performance.now(); g.getImageData(5, 5, 1, 1); o.push(Math.round(m - a), Math.round(performance.now() - m)); } return o; }, t); const a = Date.now(); await shot(pg, Math.round(t * 24) + 2); console.log(t, 'draw,flush x2 ms:', r.join(' '), 'shot', Date.now() - a); } await b.close(); }
async function renderVideo() {
  const b0 = await chromium.launch(LAUNCH); const p0 = await openPlayer(b0);
  const total = await p0.evaluate('window.TOTAL_FRAMES'), fps = FPS;
  const missing = (await p0.evaluate('window.SHOT_LIST')).filter(s => !s.ok); if (missing.length) console.log(`WARNING: ${missing.length} shots have no scene file yet: ${missing.slice(0, 12).map(s => s.id).join(', ')}${missing.length > 12 ? ' …' : ''}`);
  await b0.close();
  const f0 = Math.max(0, Math.round((+args.from || 0) * fps)), f1 = Math.min(total, args.to ? Math.round(+args.to * fps) : total);
  const W = Math.max(1, Math.min(+(args.workers || Math.max(1, Math.min(8, Math.floor(os.cpus().length / 2)))), Math.ceil((f1 - f0) / 24)));
  const partsDir = path.join(BUILD, 'parts'); fs.rmSync(partsDir, { recursive: true, force: true }); fs.mkdirSync(partsDir, { recursive: true });
  const N = Math.max(W, Math.min(W * 10, Math.ceil((f1 - f0) / 120))), chunk = Math.ceil((f1 - f0) / N); let done = 0, next = 0; const t0 = Date.now(); const errs = new Set(), made = [];
  console.log(`Rendering frames ${f0}-${f1} (${((f1 - f0) / fps).toFixed(1)} s) with ${W} worker(s), ${N} parts…`);
  // every worker takes the next free part, so that no worker waits while another one draws the heavy scenes
  const work = async () => {
    const browser = await chromium.launch(LAUNCH); const page = await openPlayer(browser);
    for (let k; (k = next++) < N;) {
      const a = f0 + k * chunk, b = Math.min(f1, a + chunk); if (a >= b) continue; const out = path.join(partsDir, `part_${String(k).padStart(3, '0')}.mp4`);
      const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-preset', args.preset || 'medium', '-crf', String(args.crf || 18), '-pix_fmt', 'yuv420p', '-r', String(fps), out], { stdio: ['pipe', 'inherit', 'inherit'] });
      for (let f = a; f < b; f++) {
        const img = await shot(page, f); if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once('drain', r)); done++;
        if (done % 48 === 0) { const el = (Date.now() - t0) / 1000, eta = (el / done) * (f1 - f0 - done); process.stdout.write(`  ${done}/${f1 - f0} frames  ${(done / el).toFixed(2)} fps  elapsed ${fmtT(el)}  eta ${fmtT(eta)}\n`); }
      }
      ff.stdin.end(); await new Promise(r => ff.on('close', r)); made[k] = out;
    }
    (await page.evaluate('window.ERRORS')).forEach(e => errs.add(e)); await browser.close();
  };
  await Promise.all([...Array(W)].map(() => work())); const parts = made.filter(Boolean);
  const list = path.join(partsDir, 'list.txt'); fs.writeFileSync(list, parts.map(p => `file '${p.replace(/\\/g, '/').replace(/'/g, "'\\''")}'`).join('\n'));
  const out = path.resolve(args.out || path.join(BUILD, args.from || args.to ? 'preview.mp4' : 'video_silent.mp4'));
  await new Promise((res, rej) => spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', '-movflags', '+faststart', out], { stdio: 'inherit' }).on('close', c => (c ? rej(new Error('concat failed')) : res())));
  if (errs.size) { console.log(`\n${errs.size} shot error(s):`); [...errs].slice(0, 40).forEach(e => console.log('  ' + e)); }
  console.log(`\nDone: ${out}  (${fmtT((Date.now() - t0) / 1000)})`);
}
// grid of labelled images, laid out by the browser (works on every OS)
async function contactSheet(browser, items, outFile, cols = 4, cellW = 480) {
  const page = await browser.newPage({ viewport: { width: cols * (cellW + 12) + 12, height: 400 } });
  const html = `<html><body style="margin:0;background:#111;font:600 15px sans-serif;color:#eee"><div style="display:grid;grid-template-columns:repeat(${cols},${cellW}px);gap:12px;padding:12px">${items.map(it => `<div><img src="data:image/${FORMAT};base64,${it.img.toString('base64')}" style="width:${cellW}px;display:block;border-radius:4px"><div style="padding:5px 2px">${it.label.replace(/</g, '&lt;')}</div></div>`).join('')}</div></body></html>`;
  await page.setContent(html); await page.screenshot({ path: outFile, fullPage: true }); await page.close();
}
async function renderStills() {
  const browser = await chromium.launch(LAUNCH); const styles = args.styles ? String(args.styles).split(',') : [args.style || null];
  const dir = path.join(BUILD, args.styles ? 'styles' : args.sheet ? 'sheets' : 'stills'); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const all = [];
  for (const st of styles) {
    const page = await openPlayer(browser, st); const fps = FPS;
    let targets;
    if (args.sheet) targets = (await page.evaluate('window.SHOT_LIST')).map(s => ({ t: s.start + (s.end - s.start) * 0.45, label: `${s.id}  ${s.start.toFixed(1)}s${s.ok ? '' : '  (MISSING)'}` }));
    else targets = String(args.stills || args.at || '1').split(',').map(Number).map(t => ({ t, label: `${t}s` }));
    for (const tg of targets) { const img = await shot(page, Math.round(tg.t * fps)); const name = `${st ? st + '_' : ''}${tg.label.split(' ')[0].replace(/[^\w.]/g, '')}_${tg.t.toFixed(2)}.${FORMAT}`; fs.writeFileSync(path.join(dir, name), img); all.push({ img, label: `${st ? `[${st}] ` : ''}${tg.label}`, st }); }
    (await page.evaluate('window.ERRORS')).forEach(e => console.log('  shot error:', e)); await page.close();
  }
  if (args.styles) { const n = all.length / styles.length; await contactSheet(browser, all, path.join(dir, 'style_grid.png'), n, 420); }
  else { const per = 24; for (let i = 0; i < all.length; i += per) await contactSheet(browser, all.slice(i, i + per), path.join(dir, `sheet_${String(i / per + 1).padStart(2, '0')}.png`), 4, 440); }
  await browser.close(); console.log(`Wrote ${all.length} stills + contact sheet(s) to ${dir}`);
}
try { if (args.cat) await catprof(); else if (args.cpu) await cpuprof(); else if (args.prof) await profile(); else if (args.sheet || args.stills || args.styles) await renderStills(); else await renderVideo(); }
catch (e) { console.error('RENDER FAILED:', e.message); process.exitCode = 1; }
finally { server.close(); }
