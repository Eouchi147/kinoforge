// The words of a short film, drawn over its finished pictures. over.mjs <film> <plain.mp4> <out.mp4> <first frame> <last frame, not included>
import { createRequire } from 'module'; import { spawn, execFileSync } from 'child_process'; import fs from 'fs'; import http from 'http'; import os from 'os'; import path from 'path';
const { chromium } = createRequire(import.meta.url)('playwright'); const [film, src, out, a, b] = process.argv.slice(2), root = path.resolve(import.meta.dirname, '../..'), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'over')), A = +a, B = +b;
execFileSync('ffmpeg', ['-nostdin', '-v', 'error', '-i', src, '-vf', `select=between(n\\,${A}\\,${B - 1}),scale=in_color_matrix=bt709:out_range=pc`, '-fps_mode', 'passthrough', '-q:v', '1', '-start_number', String(A), `${tmp}/%06d.jpg`]);
const ty = { '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.png': 'image/png' };
const s = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]), f = u.startsWith('/_f/') ? path.join(tmp, u.slice(4)) : path.join(root, u); if (!fs.existsSync(f)) { r.writeHead(404); return r.end() } r.writeHead(200, { 'content-type': ty[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r) }).listen(0);
const w = await chromium.launch(), p = await w.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => { console.error(e); process.exit(1) });
await p.goto(`http://127.0.0.1:${s.address().port}/long/short/over.html?film=${film}`); await p.evaluate(() => window.ready); const fps = await p.evaluate(() => S.length && 24);
const x = spawn('ffmpeg', ['-nostdin', '-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', String(fps), '-i', '-', '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-video_track_timescale', '12288', out], { stdio: ['pipe', 'inherit', 'inherit'] });
for (let i = A; i < B; i++) {
  await p.evaluate(async ([u, t]) => { const m = document.querySelector('#f'); m.src = u; await m.decode(); draw(t) }, [`/_f/${String(i).padStart(6, '0')}.jpg`, i / fps]);
  if (!x.stdin.write(await p.screenshot({ type: 'jpeg', quality: 96 }))) await new Promise(r => x.stdin.once('drain', r)) }
x.stdin.end(); await new Promise((r, j) => x.on('close', c => c ? j(c) : r())); await w.close(); s.close(); fs.rmSync(tmp, { recursive: true }); console.log(out, B - A);
