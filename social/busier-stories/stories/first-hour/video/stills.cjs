#!/usr/bin/env node
// Render chosen frames of this video page (frames or --times in seconds). Same page contract as harness/render.cjs.
//   node social/busier-stories/stories/first-hour/video/stills.cjs --frames 0,45,99 --w 540 --h 960 --out DIR [--param k=v] [--sheet cols]
const path = require('path'), fs = require('fs'), { spawnSync } = require('child_process');
const H = path.resolve(__dirname, '../../../../../harness');
const { chromium } = require(require.resolve('playwright', { paths: [H] }));
const { start, ROOT } = require(path.join(H, 'server.cjs'));
const a = process.argv.slice(2), o = { w: 540, h: 960, out: 'stills', frames: '0', params: [], sheet: 0 };
for (let i = 0; i < a.length; i++) { const k = a[i]; if (k === '--param') o.params.push(a[++i]); else o[k.slice(2)] = a[++i]; }
let frames = [];
for (const part of String(o.frames).split(',')) { const m = part.match(/^(\d+)-(\d+)(?::(\d+))?$/); if (m) for (let f = +m[1]; f <= +m[2]; f += +(m[3] || 1)) frames.push(f); else frames.push(+part); }
if (o.times) frames = String(o.times).split(',').map((x) => Math.round(+x * 30));
(async () => {
  fs.mkdirSync(o.out, { recursive: true });
  const { server, port } = await start(0);
  const browser = await chromium.launch({ headless: true, args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox', '--disable-dev-shm-usage', '--enable-webgl', '--font-render-hinting=none'] });
  const page = await browser.newPage({ viewport: { width: +o.w, height: +o.h }, deviceScaleFactor: 1 });
  page.on('console', (m) => { const t = m.text(); if (!/favicon|GL Driver/.test(t)) console.log('[page]', t); });
  page.on('pageerror', (e) => console.error('[pageerror]', e.message));
  const q = new URLSearchParams({ w: o.w, h: o.h, fps: 30 }); for (const p of o.params) { const [k, v] = p.split('='); q.set(k, v); }
  const rel = path.relative(ROOT, __dirname).split(path.sep).join('/');
  await page.goto(`http://127.0.0.1:${port}/${rel}/index.html?${q}`, { waitUntil: 'load', timeout: 120000 });
  await page.waitForFunction(() => window.KF_READY === true, null, { timeout: 180000 });
  const files = [];
  for (const f of frames) {
    const data = await page.evaluate(async (f) => { await KF.render(f, f / KF.fps); return KF.canvas.toDataURL('image/jpeg', 0.92); }, f);
    const file = path.join(o.out, 'f' + String(f).padStart(4, '0') + '.jpg'); fs.writeFileSync(file, Buffer.from(data.slice(data.indexOf(',') + 1), 'base64')); files.push(file);
  }
  await browser.close(); server.close();
  if (+o.sheet) { const list = path.join(o.out, 'list.txt'); fs.writeFileSync(list, files.map((f) => `file '${f}'\nduration 1`).join('\n'));
    spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-vf', `tile=${o.sheet}x${Math.ceil(files.length / +o.sheet)}`, '-frames:v', '1', '-q:v', '3', path.join(o.out, 'sheet.jpg')], { stdio: 'inherit' }); }
  console.log('wrote', files.length, 'frames to', o.out);
})().catch((e) => { console.error(e); process.exit(1); });
