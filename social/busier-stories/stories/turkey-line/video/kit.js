// kit.js: this film's own paper kit, on top of paper.js. Stocks in the film's palette, free drawn paper art, layered
// paper inside one drawing, cut letters that flip up on a hinge, and the red coiled phone cords that join every place.
// Coordinates: stage px, y down. Deterministic: seeded rng only.
import * as THREE from 'three';
import { put, paperMaterial, glowMaterial, canvasTex, painted, kraft, rng, rgb, shade, mixc, lerp, clamp, mk, ctx2d, TN, hex } from './paper.js';

export const C = { mauve: hex('#b98a8f'), plum: hex('#2e2338'), cream: hex('#f0e6d0'), walnut: hex('#7a4e34'), gold: hex('#d8963f'), red: hex('#c8323c'), blue: hex('#2f7df6'), blueL: hex('#79b4ff') };
export const ST = {};
export const EASE = { io: (u) => u * u * (3 - 2 * u), o: (u) => 1 - Math.pow(1 - u, 3), i: (u) => u * u * u, l: (u) => u, s: (u) => (u >= 1 ? 1 : 0),
  b: (u) => { const c = 1.9; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); } };
export const ramp = (t, a, b, e = 'io') => EASE[e](clamp((t - a) / Math.max(1e-6, b - a)));
export const settle = (t, t0, amp = 1, f = 18, k = 6) => (t < t0 ? 0 : amp * Math.exp(-(t - t0) * k) * Math.sin((t - t0) * f));

export function buildStocks() {
  const P = painted, K = kraft;
  // the 1981 wallpaper: dusty mauve with a broad darker stripe and a fine gold pinstripe
  ST.mauve = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(P(C.mauve, 301, { dir: 1.57, spread: 0.05, contrast: 0.07 }), 0, 0);
    for (let x = 0; x < TN; x += 128) { g.fillStyle = rgb(shade(C.mauve, 0.84), 0.6); g.fillRect(x + 14, 0, 56, TN); g.fillStyle = rgb(C.gold, 0.5); g.fillRect(x + 96, 0, 3, TN); g.fillRect(x + 108, 0, 3, TN); } return c; })();
  ST.mauveP = P(shade(C.mauve, 0.9), 302, { dir: 0.3, contrast: 0.08 });
  ST.plum = P(C.plum, 303, { dir: 0.5, contrast: 0.22 });
  ST.plumL = P([70, 52, 82], 304, { dir: 0.9, contrast: 0.14 });
  ST.cream = P(C.cream, 305, { dir: 0.1, contrast: 0.05 });
  ST.cream2 = K([228, 216, 190], 306, { fib: 240 });
  ST.white = K([247, 243, 234], 307, { fib: 140, laid: 0.015 });
  ST.walnut = P(C.walnut, 308, { dir: 0.04, spread: 0.05, contrast: 0.16, strokes: 110, wid: [6, 26], len: [260, 520] });
  ST.walnutD = P(shade(C.walnut, 0.68), 309, { dir: 1.55, spread: 0.05, contrast: 0.16, strokes: 100, wid: [6, 22] });
  ST.gold = P(C.gold, 310, { dir: 0.4, contrast: 0.1 });
  ST.goldL = P([238, 196, 120], 311, { dir: 0.2, contrast: 0.08 });
  ST.red = P(C.red, 312, { dir: 0.3, contrast: 0.1 });
  ST.redD = P(shade(C.red, 0.72), 313, { dir: 1.2, contrast: 0.12 });
  ST.carpet = K([104, 66, 80], 314, { fib: 520, laid: 0.05, mott: 0.12 });
  ST.night = P([34, 30, 62], 315, { dir: 0.2, contrast: 0.14, strokes: 90, wid: [20, 70] });
  ST.hill = [P([58, 46, 86], 316, { dir: 0.1 }), P([46, 36, 72], 317, { dir: 0.3 }), P([36, 27, 56], 318, { dir: 0.2 })];
  ST.skin = [K([238, 196, 160], 319, { fib: 60, laid: 0, mott: 0.03 }), K([222, 172, 130], 320, { fib: 60, laid: 0, mott: 0.03 }), K([156, 106, 76], 321, { fib: 60, laid: 0, mott: 0.03 })];
  ST.hair = [P([150, 74, 42], 322, { dir: 1.2, contrast: 0.2 }), P([40, 32, 36], 323, { dir: 1.3, contrast: 0.3 }), P([206, 176, 120], 324, { dir: 1.1, contrast: 0.14 }), P([92, 58, 40], 325, { dir: 1.4, contrast: 0.2 }), P([226, 196, 126], 326, { dir: 1.0, contrast: 0.14 }), P([30, 26, 30], 327, { dir: 0.8, contrast: 0.3 })];
  ST.blouse = [P([214, 160, 70], 328, { dir: 0.5 }), P([236, 226, 204], 329, { dir: 0.3, contrast: 0.05 }), P([142, 166, 180], 330, { dir: 0.7 }), P([96, 60, 96], 331, { dir: 0.4, contrast: 0.14 }), P([150, 160, 116], 332, { dir: 0.6 }), P([214, 150, 150], 333, { dir: 0.2 })];
  ST.wallNow = P([238, 231, 216], 334, { dir: 0.1, contrast: 0.04 });
  ST.steel = P([120, 124, 138], 335, { dir: 0.0, spread: 0.03, contrast: 0.16, strokes: 110, wid: [4, 16] });
  ST.mustard = P([206, 164, 84], 336, { dir: 1.5, contrast: 0.08 });
  ST.tile = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(P([238, 228, 204], 337, { dir: 0.2, contrast: 0.05 }), 0, 0); g.fillStyle = 'rgba(150,120,90,0.35)'; for (let k = 0; k < TN; k += 128) { g.fillRect(k, 0, 4, TN); g.fillRect(0, k, TN, 4); } return c; })();
  ST.sky = P([186, 212, 214], 338, { dir: 0.05, contrast: 0.06, strokes: 80, wid: [30, 80] });
  ST.deck = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(P([168, 116, 78], 339, { dir: 0.02, spread: 0.03, contrast: 0.14, strokes: 120, len: [300, 520] }), 0, 0); g.fillStyle = 'rgba(60,34,20,0.5)'; for (let y = 0; y < TN; y += 128) g.fillRect(0, y, TN, 5); return c; })();
  ST.fence = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(P([236, 226, 204], 340, { dir: 1.57, spread: 0.03, contrast: 0.06 }), 0, 0); g.fillStyle = 'rgba(120,96,70,0.4)'; for (let x = 0; x < TN; x += 128) g.fillRect(x, 0, 6, TN); return c; })();
  ST.towel = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(P([240, 230, 206], 341, { dir: 1.5, contrast: 0.05 }), 0, 0); g.fillStyle = rgb(C.gold, 0.9); for (let x = 0; x < TN; x += 128) g.fillRect(x, 0, 56, TN); return c; })();
  ST.car = P([222, 204, 150], 342, { dir: 0.03, spread: 0.04, contrast: 0.07 });
  ST.road = K([64, 58, 84], 343, { fib: 300, mott: 0.1 });
  ST.shop = P([40, 46, 84], 344, { dir: 0.3, contrast: 0.12 });
  ST.shopL = P([62, 70, 116], 345, { dir: 0.9, contrast: 0.1 });
  ST.frost = K([226, 238, 244], 346, { fib: 300, laid: 0, mott: 0.1 });
}

// a paper pattern for free drawing
export const pat = (g, st) => { const p = g.createPattern(st, 'repeat'); p.setTransform(new DOMMatrix().scale(0.5)); return p; };
const fillOf = (g, f) => (Array.isArray(f) ? rgb(f) : (f && f.getContext ? pat(g, f) : f));
// free drawn paper: draw(g, e) in local px inside box [x0, y0, x1, y1]; the mesh origin is local (0, 0)
export function art(box, draw, { res = 2, glow = false, shadow = true, dynamic = false } = {}) {
  const [x0, y0, x1, y1] = box, c = mk((x1 - x0) * res, (y1 - y0) * res), g = ctx2d(c); g.R = res;
  const paint = (e) => { g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.setTransform(res, 0, 0, res, -x0 * res, -y0 * res); g.shadowColor = 'transparent'; g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; draw(g, e); };
  paint(null);
  const tex = canvasTex(c, { mips: !dynamic }), geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute([x0, -y0, 0, x1, -y0, 0, x0, -y1, 0, x1, -y1, 0], 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute([0, 1, 1, 1, 0, 0, 1, 0], 2));
  geo.setAttribute('normal', new THREE.Float32BufferAttribute([0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1], 3));
  geo.setIndex([0, 2, 1, 1, 2, 3]);
  const m = new THREE.Mesh(geo, glow ? glowMaterial(tex) : paperMaterial(tex)); m.castShadow = shadow && !glow; m.receiveShadow = !glow; m.frustumCulled = false;
  let key = null; m.userData = { tex, redraw: (e, k) => { if (k !== undefined && k === key) return; key = k; paint(e); tex.needsUpdate = true; } };
  return m;
}
// one layer of cut paper inside a drawing: a soft contact shadow under it and a lighter core along the cut
export function lay(g, d, fill, { sh = 0.3, off = 2.2, core = 0.3, stroke = null } = {}) {
  const p = typeof d === 'string' ? new Path2D(d) : d;
  g.save(); if (sh) { g.shadowColor = `rgba(24,10,26,${sh})`; g.shadowBlur = off * 2.2 * g.R; g.shadowOffsetX = -off * 0.5 * g.R; g.shadowOffsetY = off * g.R; }
  g.fillStyle = fillOf(g, fill); g.fill(p); g.restore();
  if (core) { g.save(); g.clip(p); g.strokeStyle = `rgba(252,246,234,${core})`; g.lineWidth = 2.2; g.stroke(p); g.restore(); }
  if (stroke) { g.strokeStyle = stroke[0]; g.lineWidth = stroke[1]; g.stroke(p); }
  return p;
}
export const add = (cont, m, x = 0, y = 0, rot = 0, z = 0, sx = 1, sy = 1) => { put(m, x, y, rot, z, sx, sy); cont.add(m); return m; };
// a second mesh of the same paper (shares the drawing)
export const dup = (m) => { const c = new THREE.Mesh(m.geometry, m.material); c.castShadow = m.castShadow; c.receiveShadow = m.receiveShadow; c.frustumCulled = false; return c; };
export const grp = (cont, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, -y, z); if (cont) cont.add(g); return g; };

// ---- cut letters: one piece of paper per letter, hinged on its baseline; they flip up one by one and down again
const MC = ctx2d(mk(8, 8));
export function word(cont, str, x, y, size, { stock = ST.cream, font = '900 {s}px "Playfair Display"', z = 4, ls = 0, align = 'c', res = 2, gap = 0.045, edge = 'rgba(255,250,238,0.42)' } = {}) {
  const f = font.replace('{s}', size); MC.font = f;
  const ws = [...str].map((ch) => MC.measureText(ch).width + ls), total = ws.reduce((a, b) => a + b, 0) - ls;
  let cx = align === 'c' ? x - total / 2 : align === 'r' ? x - total : x; const letters = [];
  [...str].forEach((ch, k) => { const w = ws[k] - ls;
    if (ch !== ' ') { const m = art([-w / 2 - 8, -size * 1.0, w / 2 + 8, size * 0.32], (g) => { g.font = f; g.textAlign = 'center'; g.save(); g.shadowColor = 'rgba(20,8,24,0.28)'; g.shadowBlur = 3 * g.R; g.shadowOffsetY = 2 * g.R; g.fillStyle = fillOf(g, stock); g.fillText(ch, 0, 0); g.restore();
        g.globalCompositeOperation = 'source-atop'; g.strokeStyle = edge; g.lineWidth = Math.max(1.4, size * 0.014); g.strokeText(ch, 0, 0); }, { res });
      const h = grp(cont, cx + w / 2, y, z); h.add(m); h.visible = false; letters.push(h); }
    cx += ws[k]; });
  // up at t0 (letter by letter), down at t1 (if given)
  const flip = (t, t0, t1 = 1e9) => letters.forEach((h, k) => { const u = ramp(t, t0 + k * gap, t0 + k * gap + 0.36, 'b') * (1 - ramp(t, t1 + k * gap * 0.6, t1 + k * gap * 0.6 + 0.2, 'i'));
    h.rotation.x = (1 - u) * Math.PI / 2; h.visible = u > 0.02; });
  return { letters, flip, width: total };
}

// ---- cords
export function spline(pts, step = 5) {
  const P = [pts[0], ...pts, pts[pts.length - 1]], out = [];
  for (let i = 1; i < P.length - 2; i++) { const a = P[i - 1], b = P[i], c = P[i + 1], d = P[i + 2], n = Math.max(2, Math.ceil(Math.hypot(c[0] - b[0], c[1] - b[1]) / step));
    for (let j = 0; j < n; j++) { const t = j / n, t2 = t * t, t3 = t2 * t; out.push([0, 1].map((k) => 0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t2 + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t3))); } }
  out.push(pts[pts.length - 1].slice());
  const L = [0]; for (let i = 1; i < out.length; i++) L.push(L[i - 1] + Math.hypot(out[i][0] - out[i - 1][0], out[i][1] - out[i - 1][1]));
  const len = L[L.length - 1];
  const atS = (s) => { s = clamp(s, 0, len); let lo = 1, hi = L.length - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (L[m] < s) lo = m + 1; else hi = m; }
    const f = (s - L[lo - 1]) / Math.max(1e-6, L[lo] - L[lo - 1]), dx = out[lo][0] - out[lo - 1][0], dy = out[lo][1] - out[lo - 1][1], n = Math.hypot(dx, dy) || 1;
    return [lerp(out[lo - 1][0], out[lo][0], f), lerp(out[lo - 1][1], out[lo][1], f), dx / n, dy / n]; };
  return { at: (u) => atS(u * len), atS, len, pts: out };
}
// a coiled phone cord along a path. dyn: redraw(u) paints the first u of it in the second colour (the blue takes it over)
export function cord(pts, { col = C.red, col2 = C.blue, amp = 6.5, pitch = 10, w = 3.2, res = 1.5, dyn = false } = {}) {
  const sp = spline(pts); let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const p of sp.pts) { x0 = Math.min(x0, p[0]); y0 = Math.min(y0, p[1]); x1 = Math.max(x1, p[0]); y1 = Math.max(y1, p[1]); }
  const pad = amp + 10;
  const seg = (g, s0, s1, c) => { if (!c || s1 - s0 < 1) return; const path = new Path2D();
    for (let s = s0; s <= s1; s += 1.1) { const q = sp.atS(s), k = amp * Math.min(1, (s - 0) / 18, (sp.len - s) / 18), ph = s / pitch * Math.PI * 2, X = q[0] - q[3] * k * Math.sin(ph) + q[2] * k * 0.8 * Math.cos(ph), Y = q[1] + q[2] * k * Math.sin(ph) + q[3] * k * 0.8 * Math.cos(ph); if (s === s0) path.moveTo(X, Y); else path.lineTo(X, Y); }
    g.lineCap = 'round'; g.lineJoin = 'round'; g.save(); g.shadowColor = 'rgba(20,8,24,0.3)'; g.shadowBlur = 3 * g.R; g.shadowOffsetY = 2.4 * g.R; g.strokeStyle = rgb(shade(c, 0.62)); g.lineWidth = w + 1.6; g.stroke(path); g.restore();
    g.strokeStyle = rgb(c); g.lineWidth = w; g.stroke(path); g.strokeStyle = rgb(mixc(c, [255, 240, 230], 0.45), 0.55); g.lineWidth = w * 0.32; g.stroke(path); };
  const m = art([x0 - pad, y0 - pad, x1 + pad, y1 + pad], (g, e) => { const u = e || 0; seg(g, 0, u * sp.len, col2); seg(g, u * sp.len, sp.len, col); }, { res, dynamic: dyn, shadow: false });
  m.userData.sp = sp; return m;
}
// a soft round glow (a ring pulse on a cord, a lit window's halo)
export function glowDot(r, col, a = 1) { const m = art([-r, -r, r, r], (g) => { const gr = g.createRadialGradient(0, 0, 0, 0, 0, r); gr.addColorStop(0, rgb(col, a)); gr.addColorStop(0.35, rgb(col, a * 0.55)); gr.addColorStop(1, rgb(col, 0)); g.fillStyle = gr; g.fillRect(-r, -r, 2 * r, 2 * r); }, { res: 1, glow: true }); m.material.alphaTest = 0; m.material.depthWrite = false; return m; }
export { rng, rgb, shade, mixc, lerp, clamp, put, hex };
