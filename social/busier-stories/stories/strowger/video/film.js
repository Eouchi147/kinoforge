// film.js: the reel itself (copied from stories/dollar-shave/video/film.js). Each shot arrives already dyed in its own tint
// bath (scene.js, tint()); this pass adds the print: gate weave, flicker, halation, grain, dust, hairs and scratches.
// The original note: Gate weave, exposure
// flicker, halation, grain, dust, hairs and scratches, all seeded by the frame number and running on ones (the drawings
// underneath run on twos). o.dirt (0..1) scales grain, dust, hairs and scratches: the lockup runs it light.
import { TAU, clamp, hash, rng, n1 } from './ink.js';

export function makeFilm(W, H) {
  const u = W / 1080;
  // grain tiles
  const tiles = []; for (let k = 0; k < 4; k++) { const n = 512, cv = new OffscreenCanvas(n, n), c = cv.getContext('2d'), im = c.createImageData(n, n), r = rng(900 + k); for (let i = 0; i < n * n; i++) { const g = (r() + r() + r()) / 3; const v = 128 + (g - 0.5) * 300; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = clamp(v, 0, 255); im.data[i * 4 + 3] = 255; } c.putImageData(im, 0, 0); tiles.push(cv); }
  // vignette (soft, a little off centre like an old lens)
  const vig = new OffscreenCanvas(W, H); { const c = vig.getContext('2d'); const g = c.createRadialGradient(W * 0.5, H * 0.46, H * 0.3, W * 0.5, H * 0.48, H * 0.74); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(0.6, 'rgba(0,0,0,0.12)'); g.addColorStop(1, 'rgba(0,0,0,0.6)'); c.fillStyle = g; c.fillRect(0, 0, W, H); }
  const small = new OffscreenCanvas(Math.ceil(W / 6), Math.ceil(H / 6)), sc = small.getContext('2d');

  return function apply(out, scene, i, o = {}) {
    const dirt = o.dirt == null ? 1 : o.dirt;
    const h = (k) => hash(i * 131 + k);
    out.setTransform(1, 0, 0, 1, 0, 0); out.globalCompositeOperation = 'source-over'; out.globalAlpha = 1; out.filter = 'none';
    out.fillStyle = '#050505'; out.fillRect(0, 0, W, H);
    // gate weave: slow drift plus frame jitter, now and then a hop
    const hop = h(1) > 0.972 ? (h(2) - 0.3) * 9 : 0;
    const dx = (1.6 * n1(i * 0.31, 2) + (h(3) - 0.5) * 1.6) * u, dy = (2.4 * n1(i * 0.23, 7) + (h(4) - 0.5) * 2.2 + hop) * u, ra = 0.0011 * n1(i * 0.17, 4);
    out.save(); out.translate(W / 2 + dx, H / 2 + dy); out.rotate(ra); out.scale(1.016, 1.016); out.translate(-W / 2, -H / 2);
    out.imageSmoothingQuality = 'high'; out.filter = `blur(${(0.45 * u).toFixed(2)}px) contrast(1.06) brightness(1.03)`; out.drawImage(scene, 0, 0); out.filter = 'none';
    out.restore();
    // halation: the whites bleed a little
    sc.globalCompositeOperation = 'source-over'; sc.filter = 'none'; sc.drawImage(scene, 0, 0, small.width, small.height); sc.globalCompositeOperation = 'multiply'; sc.drawImage(small, 0, 0); sc.globalCompositeOperation = 'source-over';
    out.save(); out.globalCompositeOperation = 'screen'; out.globalAlpha = 0.22; out.filter = `blur(${(9 * u).toFixed(1)}px)`; out.drawImage(small, dx, dy, W, H); out.restore(); out.filter = 'none';
    // exposure flicker
    const fl = ((h(5) - 0.5) * 0.07 + 0.022 * Math.sin(i * 0.9) + (h(6) > 0.955 ? -0.06 : 0)) * (0.4 + 0.6 * dirt);
    out.fillStyle = fl < 0 ? `rgba(0,0,0,${-fl})` : `rgba(255,255,255,${fl * 0.7})`; out.fillRect(0, 0, W, H);
    out.drawImage(vig, (h(7) - 0.5) * 6, (h(8) - 0.5) * 6, W, H);
    // grain
    out.save(); out.globalCompositeOperation = 'overlay'; out.globalAlpha = 0.24 * dirt; const tl = tiles[i % 4], gs = 1.7 * u * 512; const ox = -h(9) * gs, oy = -h(10) * gs;
    out.imageSmoothingEnabled = true; for (let y = oy; y < H; y += gs) for (let x = ox; x < W; x += gs) out.drawImage(tl, x, y, gs, gs); out.restore();
    // dust and specks
    if (dirt < 0.5) return grade(out);
    const r = rng(i * 7 + 13); const nd = 2 + Math.floor(r() * 6);
    for (let k = 0; k < nd; k++) { const x = r() * W, y = r() * H, s = (0.8 + r() * r() * 5) * u; out.fillStyle = r() > 0.3 ? `rgba(8,8,8,${0.55 + r() * 0.4})` : `rgba(245,245,240,${0.5 + r() * 0.4})`; out.beginPath(); out.ellipse(x, y, s, s * (0.5 + r() * 0.8), r() * 3, 0, TAU); out.fill(); }
    if (r() > 0.93) { const x = r() * W, y = r() * H, s = (7 + r() * 12) * u; out.fillStyle = 'rgba(8,8,8,0.7)'; out.beginPath(); for (let k = 0; k < 7; k++) { const a = k / 7 * TAU, rr = s * (0.5 + r() * 0.7); out.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } out.closePath(); out.fill(); }
    // a hair caught in the gate, a few frames at a time
    { const seg = Math.floor(i / 5), hr = rng(seg * 97 + 5); if (hr() > 0.74) { const x = hr() * W, y = hr() * H, L = (50 + hr() * 110) * u, a = hr() * TAU; const jx = (h(11) - 0.5) * 3, jy = (h(12) - 0.5) * 3; out.strokeStyle = 'rgba(8,8,8,0.75)'; out.lineWidth = 1.5 * u; out.lineCap = 'round'; out.beginPath(); out.moveTo(x + jx, y + jy); out.bezierCurveTo(x + Math.cos(a) * L * 0.4 + (hr() - 0.5) * L, y + Math.sin(a) * L * 0.4 + (hr() - 0.5) * L, x + Math.cos(a) * L * 0.7 + (hr() - 0.5) * L, y + Math.sin(a) * L * 0.7 + (hr() - 0.5) * L, x + Math.cos(a) * L + jx, y + Math.sin(a) * L + jy); out.stroke(); } }
    // scratches: tracks that wander and blink
    for (let k = 0; k < 3; k++) { const seg = Math.floor((i + k * 37) / 46), sr = rng(seg * 53 + k * 11); if (sr() > 0.62) continue; const bx = sr() * W; if (h(20 + k) > 0.72) continue; const x = bx + n1(i * 0.5, k * 9) * 5 * u; const lightc = sr() > 0.3; const y0 = h(30 + k) > 0.5 ? 0 : h(31 + k) * H * 0.6, y1 = h(32 + k) > 0.4 ? H : y0 + h(33 + k) * H * 0.7; out.strokeStyle = lightc ? `rgba(240,240,235,${0.16 + h(34 + k) * 0.3})` : `rgba(8,8,8,${0.25 + h(34 + k) * 0.3})`; out.lineWidth = (0.8 + sr() * 1.1) * u; out.beginPath(); out.moveTo(x, y0); out.lineTo(x + (h(35 + k) - 0.5) * 3, y1); out.stroke(); }
    grade(out);
  };
  function grade(out) { // print tone: a faint warm cast, lifted blacks (the dye baths do the real colour work)
    out.save(); out.setTransform(1, 0, 0, 1, 0, 0);
    out.globalCompositeOperation = 'soft-light'; out.fillStyle = 'rgba(222,180,140,0.16)'; out.fillRect(0, 0, W, H);
    out.globalCompositeOperation = 'lighten'; out.fillStyle = 'rgb(18,14,12)'; out.fillRect(0, 0, W, H);
    out.restore();
  }
}
