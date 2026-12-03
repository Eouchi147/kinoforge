// set.js: the kitchen. Grey watercolour paintings (wall, floor, table) made once and cached, plus the parts of the
// world that never stop moving: the television, the hanging lamp, the wall clock, the kettle, the city in the window.
import { S, TAU, clamp, lerp, smooth, hash, rng, n1, INK, WHITE, grey, ell, spline, poly, rrect, seg, qcurve, star, group, shape, hose, line, fill } from './ink.js';

export const TV = { x: 128, y: 262, w: 250, h: 200, sx: 146, sy: 280, sw: 166, sh: 136 }; // set and its screen
export const FRIDGE = { x: 108, y: 462, w: 296, h: 776 };
export const LAMP = { px: 600, py: -300, L: 400 };
export const CLOCK = { x: 486, y: 372, r: 44 };
export const WIN = { x: 800, y: 290, w: 216, h: 350 };
export const TABLE = { yb: 1020, yf: 1150, xb0: 128, xb1: 952, xf0: 56, xf1: 1024 };
export const WORLD = { x0: -90, y0: -120, x1: 1170, y1: 2040 };

// ---------------------------------------------------------------- paper tooth and wash blotches
function noiseCanvas(n, seed, oct = 5, lo = 0, hi = 255) {
  const r = rng(seed); const G = 64; const g = new Float32Array(G * G); for (let i = 0; i < G * G; i++) g[i] = r();
  const at = (x, y) => { const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi; const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf); const a = g[(yi & 63) * G + (xi & 63)], b = g[(yi & 63) * G + ((xi + 1) & 63)], c = g[((yi + 1) & 63) * G + (xi & 63)], d = g[((yi + 1) & 63) * G + ((xi + 1) & 63)]; return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; };
  const cv = new OffscreenCanvas(n, n), c = cv.getContext('2d'), im = c.createImageData(n, n);
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    let s = 0, a = 1, f = 4 / n * 2, nm = 0; for (let o = 0; o < oct; o++) { s += a * at(x * f, y * f); nm += a; a *= 0.5; f *= 2; }
    const v = lo + (hi - lo) * clamp((s / nm - 0.25) * 2), i = (y * n + x) * 4; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255;
  }
  c.putImageData(im, 0, 0); return cv;
}
let BLOT = null, TOOTH = null;
function textures() { if (!BLOT) { BLOT = noiseCanvas(256, 11, 4, 150, 255); TOOTH = noiseCanvas(256, 23, 2, 205, 255); } }
function watercolour(c, w, h) { // multiply soft blotches, then fine paper tooth, over whatever is painted
  textures(); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'multiply';
  c.globalAlpha = 0.55; c.imageSmoothingEnabled = true; const b = 900; for (let y = 0; y < h; y += b) for (let x = 0; x < w; x += b) c.drawImage(BLOT, x, y, b, b);
  c.globalAlpha = 0.5; const t = 190; for (let y = 0; y < h; y += t) for (let x = 0; x < w; x += t) c.drawImage(TOOTH, x, y, t, t);
  c.restore();
}

// painter helpers: a wash is a soft gradient fill, an edge is a thin dark brush line (never the cel's black ink)
function lg(c, x0, y0, x1, y1, stops) { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, v, a]) => g.addColorStop(o, a == null ? grey(v) : `rgba(${Math.round(v * 255)},${Math.round(v * 255)},${Math.round(v * 255)},${a})`)); return g; }
function rg(c, x, y, r0, r1, stops) { const g = c.createRadialGradient(x, y, r0, x, y, r1); stops.forEach(([o, v, a]) => g.addColorStop(o, `rgba(${Math.round(v * 255)},${Math.round(v * 255)},${Math.round(v * 255)},${a})`)); return g; }
function wash(c, p, style) { c.fillStyle = style; c.fill(p); }
function edge(c, p, w = 2.6, a = 0.72) { c.save(); c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = `rgba(22,20,17,${a})`; c.lineWidth = w; c.stroke(p); c.restore(); }
const R = (x, y, w, h) => { const p = new Path2D(); p.rect(x, y, w, h); return p; };

// ---------------------------------------------------------------- the wall, the fridge, the window, the floor
function paintRoom(c) {
  S.boil = 1.2; S.seed = 77; S.n = 0;
  // wall
  wash(c, R(-200, -400, 1500, 1640), lg(c, 0, -300, 0, 1240, [[0, 0.33], [0.4, 0.5], [0.8, 0.52], [1, 0.44]]));
  c.save(); c.beginPath(); c.rect(-200, 110, 1500, 680); c.clip();
  for (let x = -180; x < 1300; x += 64) { c.fillStyle = 'rgba(255,255,255,0.055)'; c.fillRect(x, 0, 30, 900); c.fillStyle = 'rgba(20,18,15,0.10)'; c.fillRect(x + 30, 0, 2, 900); c.fillRect(x - 1, 0, 2, 900); }
  for (let y = 150; y < 800; y += 86) for (let x = -165 + ((y / 86) & 1) * 64; x < 1300; x += 128) { c.fillStyle = 'rgba(20,18,15,0.13)'; c.beginPath(); c.moveTo(x, y - 9); c.lineTo(x + 7, y); c.lineTo(x, y + 9); c.lineTo(x - 7, y); c.closePath(); c.fill(); c.fillStyle = 'rgba(255,255,255,0.10)'; c.beginPath(); c.arc(x, y, 2.4, 0, TAU); c.fill(); }
  c.restore();
  wash(c, R(-200, 92, 1500, 20), grey(0.36)); edge(c, seg(-200, 92, 1300, 92), 2, 0.5); edge(c, seg(-200, 112, 1300, 112), 2.4, 0.6);
  // wainscot
  wash(c, R(-200, 790, 1500, 410), lg(c, 0, 790, 0, 1200, [[0, 0.43], [1, 0.33]]));
  for (let x = -190; x < 1300; x += 46) { edge(c, seg(x, 812, x, 1196), 1.8, 0.28); c.fillStyle = 'rgba(255,255,255,0.05)'; c.fillRect(x + 3, 812, 5, 384); }
  wash(c, R(-200, 772, 1500, 26), lg(c, 0, 772, 0, 798, [[0, 0.66], [1, 0.48]])); edge(c, seg(-200, 772, 1300, 772), 2.2, 0.6); edge(c, seg(-200, 798, 1300, 798), 2.6, 0.7);
  wash(c, R(-200, 1196, 1500, 44), lg(c, 0, 1196, 0, 1240, [[0, 0.36], [1, 0.24]])); edge(c, seg(-200, 1196, 1300, 1196), 2.4, 0.7);
  // floor: checker tiles running to a vanishing point
  const yh = 900, yw = 1240, k0 = 10; const rows = []; for (let k = 0; k <= 9; k++) rows.push(yh + (yw - yh) * k0 / Math.max(0.3, k0 - k * 1.02));
  for (let r = 0; r < rows.length - 1; r++) {
    const ya = rows[r], yb = Math.min(2200, rows[r + 1]); if (ya > 2200) break;
    for (let j = -14; j < 14; j++) {
      const xa = (y, j) => 540 + j * 96 * (y - yh) / (yw - yh);
      const p = poly([[xa(ya, j), ya], [xa(ya, j + 1), ya], [xa(yb, j + 1), yb], [xa(yb, j), yb]], true, 0.4);
      const dark = (j + r) & 1; const v = dark ? 0.2 + 0.03 * hash(r * 31 + j) : 0.6 + 0.06 * hash(r * 17 + j * 3);
      wash(c, p, grey(v)); edge(c, p, 1.6, 0.35);
    }
  }
  wash(c, R(-200, 1240, 1500, 900), lg(c, 0, 1240, 0, 2040, [[0, 0.05, 0.55], [0.18, 0.05, 0.12], [0.6, 0.05, 0.0], [1, 0.02, 0.4]]));
  edge(c, seg(-200, 1240, 1300, 1240), 3, 0.8);

  // window on the night city
  const w = WIN; const glass = rrect(w.x, w.y, w.w, w.h, 6);
  c.save(); c.clip(glass);
  wash(c, glass, lg(c, 0, w.y, 0, w.y + w.h, [[0, 0.04], [0.6, 0.12], [1, 0.2]]));
  const rr = rng(5); for (let i = 0; i < 36; i++) { c.fillStyle = `rgba(255,255,255,${0.25 + rr() * 0.6})`; c.beginPath(); c.arc(w.x + rr() * w.w, w.y + rr() * w.h * 0.55, 0.8 + rr() * 1.3, 0, TAU); c.fill(); }
  c.fillStyle = grey(0.9); c.beginPath(); c.arc(w.x + 150, w.y + 62, 30, 0, TAU); c.fill(); c.fillStyle = grey(0.05); c.beginPath(); c.arc(w.x + 138, w.y + 54, 27, 0, TAU); c.fill();
  const bl = [[0, 150, 44], [36, 196, 40], [70, 120, 50], [112, 210, 36], [140, 168, 46], [178, 138, 50]]; // far skyline
  for (const [bx, bh, bw] of bl) { wash(c, R(w.x + bx, w.y + w.h - bh, bw, bh), grey(0.075)); }
  for (const [bx, bh, bw] of [[-10, 96, 60], [60, 70, 64], [130, 104, 50], [186, 60, 40]]) { wash(c, R(w.x + bx, w.y + w.h - bh, bw, bh), grey(0.03)); }
  wash(c, R(w.x + 92, w.y + w.h - 256, 5, 60), grey(0.075)); // a mast
  c.restore();
  edge(c, glass, 3, 0.9);
  const fr = new Path2D(); fr.rect(w.x - 20, w.y - 20, w.w + 40, w.h + 40); fr.rect(w.x, w.y, w.w, w.h);
  c.fillStyle = lg(c, w.x, 0, w.x + w.w, 0, [[0, 0.72], [1, 0.58]]); c.fill(fr, 'evenodd'); edge(c, R(w.x - 20, w.y - 20, w.w + 40, w.h + 40), 2.6, 0.8);
  wash(c, R(w.x + w.w / 2 - 6, w.y, 12, w.h), grey(0.64)); wash(c, R(w.x, w.y + w.h * 0.46, w.w, 12), grey(0.64));
  edge(c, R(w.x + w.w / 2 - 6, w.y, 12, w.h), 1.6, 0.55); edge(c, R(w.x, w.y + w.h * 0.46, w.w, 12), 1.6, 0.55);
  wash(c, R(w.x - 34, w.y + w.h + 20, w.w + 68, 22), lg(c, 0, w.y + w.h + 20, 0, w.y + w.h + 42, [[0, 0.8], [1, 0.55]])); edge(c, R(w.x - 34, w.y + w.h + 20, w.w + 68, 22), 2.4, 0.8);
  // a short curtain valance with scallops
  { const p = new Path2D(); p.moveTo(w.x - 30, w.y - 30); p.lineTo(w.x + w.w + 30, w.y - 30); p.lineTo(w.x + w.w + 30, w.y + 40); for (let i = 5; i >= 0; i--) { const xa = w.x - 30 + (w.w + 60) * i / 6, xb = w.x - 30 + (w.w + 60) * (i + 1) / 6; p.quadraticCurveTo((xa + xb) / 2, w.y + 74, xa, w.y + 40); } p.closePath(); wash(c, p, lg(c, 0, w.y - 30, 0, w.y + 70, [[0, 0.62], [1, 0.8]])); edge(c, p, 2.4, 0.8); for (let i = 0; i < 12; i++) for (let j = 0; j < 2; j++) { c.fillStyle = 'rgba(20,18,15,0.3)'; c.beginPath(); c.arc(w.x - 14 + i * 23 + j * 11, w.y - 8 + j * 26, 3.6, 0, TAU); c.fill(); } }
  // a plant on the sill
  { const px = w.x + 40, py = w.y + w.h + 20; wash(c, poly([[px - 22, py - 44], [px + 22, py - 44], [px + 16, py], [px - 16, py]]), grey(0.34)); edge(c, poly([[px - 22, py - 44], [px + 22, py - 44], [px + 16, py], [px - 16, py]]), 2.2, 0.8); for (const [a, l] of [[-1.9, 62], [-1.5, 80], [-1.1, 66], [-2.4, 50], [-0.7, 48]]) { const lf = new Path2D(); lf.moveTo(px, py - 44); lf.quadraticCurveTo(px + Math.cos(a) * l * 0.5 - 14, py - 44 + Math.sin(a) * l * 0.6, px + Math.cos(a) * l, py - 44 + Math.sin(a) * l); lf.quadraticCurveTo(px + Math.cos(a) * l * 0.5 + 14, py - 44 + Math.sin(a) * l * 0.5, px, py - 44); wash(c, lf, grey(0.2)); edge(c, lf, 1.6, 0.7); } }

  // stove and kettle under the window
  { const x = 846, y = 852; wash(c, rrect(x, y, 250, 400, 14), lg(c, x, 0, x + 250, 0, [[0, 0.78], [1, 0.6]])); edge(c, rrect(x, y, 250, 400, 14), 2.8, 0.85);
    wash(c, R(x - 8, y - 14, 266, 22), grey(0.25)); edge(c, R(x - 8, y - 14, 266, 22), 2.4, 0.85);
    wash(c, rrect(x + 26, y + 70, 198, 190, 10), lg(c, 0, y + 70, 0, y + 260, [[0, 0.5], [1, 0.66]])); edge(c, rrect(x + 26, y + 70, 198, 190, 10), 2.2, 0.75); wash(c, rrect(x + 50, y + 100, 150, 90, 8), grey(0.16)); edge(c, rrect(x + 50, y + 100, 150, 90, 8), 2, 0.8); wash(c, rrect(x + 40, y + 80, 170, 9, 4), grey(0.86)); edge(c, rrect(x + 40, y + 80, 170, 9, 4), 1.6, 0.7);
    for (let i = 0; i < 4; i++) { const q = new Path2D(); q.arc(x + 48 + i * 52, y + 34, 13, 0, TAU); wash(c, q, grey(0.2)); edge(c, q, 2, 0.8); edge(c, seg(x + 48 + i * 52, y + 34, x + 48 + i * 52 + 6, y + 24), 2.4, 0.9); }
    const kx = 936, ky = y - 14; const kb = spline([[kx - 50, ky], [kx - 56, ky - 44], [kx - 30, ky - 78], [kx + 30, ky - 78], [kx + 56, ky - 44], [kx + 50, ky]]); wash(c, kb, lg(c, kx - 56, 0, kx + 56, 0, [[0, 0.82], [0.5, 0.62], [1, 0.4]])); edge(c, kb, 2.6, 0.9);
    const spout = poly([[kx + 44, ky - 40], [kx + 86, ky - 78], [kx + 78, ky - 88], [kx + 40, ky - 62]]); wash(c, spout, grey(0.55)); edge(c, spout, 2.4, 0.9);
    const hd = new Path2D(); hd.arc(kx, ky - 80, 34, Math.PI, 0); edge(c, hd, 7, 0.9); const kn = new Path2D(); kn.arc(kx, ky - 82, 8, 0, TAU); wash(c, kn, grey(0.2)); }

  // the refrigerator the television stands on
  { const f = FRIDGE; const sh = rrect(f.x + 26, f.y + 16, f.w, f.h, 40); c.fillStyle = 'rgba(15,13,10,0.28)'; c.fill(sh);
    const body = new Path2D(); body.roundRect(f.x, f.y, f.w, f.h + 10, [54, 54, 8, 8]); wash(c, body, lg(c, f.x, 0, f.x + f.w, 0, [[0, 0.62], [0.25, 0.86], [0.8, 0.8], [1, 0.6]])); edge(c, body, 3, 0.9);
    edge(c, seg(f.x + 4, f.y + 236, f.x + f.w - 4, f.y + 236), 2.6, 0.7); edge(c, seg(f.x + 4, f.y + 244, f.x + f.w - 4, f.y + 244), 1.6, 0.4);
    for (const [hy, hh] of [[110, 96], [290, 150]]) { const h = rrect(f.x + f.w - 48, f.y + hy, 18, hh, 9); wash(c, h, lg(c, f.x + f.w - 48, 0, f.x + f.w - 30, 0, [[0, 0.95], [1, 0.5]])); edge(c, h, 2.2, 0.9); }
    // notes held by magnets (blank: unpaid things, no words)
    for (const [nx, ny, nw, nh, na] of [[40, 300, 86, 110, -0.06], [140, 330, 74, 92, 0.08], [60, 86, 96, 70, 0.04]]) { c.save(); c.translate(f.x + nx, f.y + ny); c.rotate(na); wash(c, R(0, 0, nw, nh), grey(0.93)); edge(c, R(0, 0, nw, nh), 1.8, 0.7); for (let i = 0; i < 4; i++) edge(c, seg(10, 22 + i * 16, nw - 12 - (i % 2) * 18, 22 + i * 16), 2, 0.3); const m = new Path2D(); m.arc(nw / 2, 8, 8, 0, TAU); wash(c, m, grey(0.18)); c.restore(); }
    wash(c, R(f.x + 30, f.y + f.h - 30, f.w - 60, 14), grey(0.3)); }

  // wall clock (its pendulum is animated)
  { const k = CLOCK; const box = rrect(k.x - 20, k.y + 30, 40, 96, 8); wash(c, box, grey(0.3)); edge(c, box, 2.4, 0.85);
    const d = new Path2D(); d.arc(k.x, k.y, k.r, 0, TAU); wash(c, d, grey(0.28)); edge(c, d, 2.8, 0.9); const f = new Path2D(); f.arc(k.x, k.y, k.r - 9, 0, TAU); wash(c, f, grey(0.9)); edge(c, f, 2, 0.8);
    for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; edge(c, seg(k.x + Math.cos(a) * (k.r - 15), k.y + Math.sin(a) * (k.r - 15), k.x + Math.cos(a) * (k.r - 21), k.y + Math.sin(a) * (k.r - 21)), i % 3 ? 1.6 : 3, 0.9); }
    edge(c, seg(k.x, k.y, k.x + 12, k.y - 20), 4, 0.95); edge(c, seg(k.x, k.y, k.x - 24, k.y + 8), 3, 0.95); }

  // night: the corners fall away, the lamp keeps a pool of light on the wall and the table
  c.fillStyle = rg(c, 590, 640, 180, 1250, [[0, 1, 0.14], [0.35, 1, 0.0], [0.36, 0, 0.0], [1, 0.02, 0.62]]); c.fillRect(-300, -400, 1700, 2600);
}

function paintTable(c) {
  S.boil = 1.0; S.seed = 91; S.n = 0; const t = TABLE; const hem = 1470;
  // front legs (only their feet show below the cloth)
  for (const [x0, x1] of [[78, 124], [956, 1002]]) { const p = poly([[x0, 1196], [x1, 1196], [x1 - 9, 1672], [x0 + 9, 1672]]); wash(c, p, lg(c, x0, 0, x1, 0, [[0, 0.5], [0.5, 0.36], [1, 0.26]])); edge(c, p, 3, 0.9); }
  // shadow the cloth throws on whatever is under the table
  c.fillStyle = lg(c, 0, hem - 20, 0, hem + 90, [[0, 0.02, 0.5], [1, 0.02, 0]]); c.fillRect(60, hem - 20, 960, 110);
  // the cloth's front drop: soft folds, a dark band, a scalloped lace hem
  const x0 = t.xf0 + 2, x1 = t.xf1 - 2, n = 17, sw = (x1 - x0) / n;
  const drop = new Path2D(); drop.moveTo(x0 + 6, t.yf - 6); drop.lineTo(x1 - 6, t.yf - 6); drop.quadraticCurveTo(x1 + 10, (t.yf + hem) / 2, x1 - 4, hem);
  for (let i = n - 1; i >= 0; i--) { const xa = x0 + i * sw + 4 * (i === 0 ? 1 : 0), xb = x0 + (i + 1) * sw; drop.quadraticCurveTo((xa + xb) / 2, hem + 30, xa, hem); }
  drop.quadraticCurveTo(x0 - 10, (t.yf + hem) / 2, x0 + 6, t.yf - 6); drop.closePath();
  wash(c, drop, lg(c, 0, t.yf, 0, hem + 20, [[0, 0.5], [0.12, 0.68], [1, 0.6]]));
  c.save(); c.clip(drop);
  for (let i = 0; i < 9; i++) { const fx = x0 + 40 + i * 112 + (hash(i * 7) - 0.5) * 40; const g = c.createLinearGradient(fx - 46, 0, fx + 46, 0); g.addColorStop(0, 'rgba(20,18,15,0)'); g.addColorStop(0.5, 'rgba(20,18,15,0.2)'); g.addColorStop(0.62, 'rgba(255,255,255,0.14)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(fx - 30, t.yf); c.lineTo(fx + 30, t.yf); c.lineTo(fx + 56, hem + 30); c.lineTo(fx - 56, hem + 30); c.closePath(); c.fill(); }
  c.fillStyle = 'rgba(20,18,15,0.5)'; c.fillRect(0, hem - 92, 1100, 15); c.fillStyle = 'rgba(20,18,15,0.34)'; c.fillRect(0, hem - 68, 1100, 5);
  c.fillStyle = 'rgba(244,241,234,0.85)'; c.fillRect(0, hem - 40, 1100, 80);
  for (let i = 0; i < n; i++) { const cx = x0 + (i + 0.5) * sw; c.fillStyle = 'rgba(20,18,15,0.55)'; c.beginPath(); c.arc(cx, hem - 8, 6.5, 0, TAU); c.fill(); for (const d of [-17, 17]) { c.beginPath(); c.arc(cx + d, hem - 22, 3.4, 0, TAU); c.fill(); } }
  c.fillStyle = 'rgba(20,18,15,0.26)'; c.fillRect(0, t.yf - 8, 1100, 26);
  c.restore();
  edge(c, seg(x0 + 6, hem - 40, x1 - 6, hem - 40), 1.8, 0.5); edge(c, drop, 3, 0.9);
  // the top
  const top = new Path2D(); top.moveTo(t.xb0 + 30, t.yb); top.lineTo(t.xb1 - 30, t.yb); top.quadraticCurveTo(t.xb1 + 6, t.yb, t.xb1 + 16, t.yb + 26); top.lineTo(t.xf1 - 6, t.yf - 34); top.quadraticCurveTo(t.xf1 + 6, t.yf + 6, t.xf1 - 30, t.yf + 8); top.lineTo(t.xf0 + 30, t.yf + 8); top.quadraticCurveTo(t.xf0 - 6, t.yf + 6, t.xf0 + 6, t.yf - 34); top.lineTo(t.xb0 - 16, t.yb + 26); top.quadraticCurveTo(t.xb0 - 6, t.yb, t.xb0 + 30, t.yb); top.closePath();
  wash(c, top, lg(c, 0, t.yb, 0, t.yf + 12, [[0, 0.5], [0.25, 0.64], [1, 0.72]]));
  c.save(); c.clip(top);
  c.fillStyle = rg(c, 590, 1080, 20, 520, [[0, 1, 0.3], [1, 1, 0]]); c.fillRect(0, 980, 1080, 220);
  for (let i = -6; i < 7; i++) { const xa = 540 + i * 150; c.fillStyle = 'rgba(20,18,15,0.07)'; c.beginPath(); c.moveTo(540 + i * 118, t.yb); c.lineTo(540 + i * 118 + 40, t.yb); c.lineTo(xa + 52, t.yf + 12); c.lineTo(xa, t.yf + 12); c.closePath(); c.fill(); }
  c.fillStyle = 'rgba(20,18,15,0.3)'; c.fillRect(0, t.yf - 30, 1100, 5); c.fillStyle = 'rgba(20,18,15,0.2)'; c.fillRect(0, t.yf - 18, 1100, 3);
  c.restore();
  edge(c, top, 3.2, 0.92);
}

// cached paintings: a world rectangle rendered at k pixels per world unit
function layer(fn, k, r, opaque) {
  const w = Math.ceil((r.x1 - r.x0) * k), h = Math.ceil((r.y1 - r.y0) * k); const cv = new OffscreenCanvas(w, h), c = cv.getContext('2d');
  c.setTransform(k, 0, 0, k, -r.x0 * k, -r.y0 * k); fn(c);
  if (opaque) watercolour(c, w, h);
  else { textures(); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'source-atop'; c.globalAlpha = 0.16; for (let y = 0; y < h; y += 512) for (let x = 0; x < w; x += 512) c.drawImage(BLOT, x, y, 512, 512); c.restore(); }
  return { cv, k, r };
}
export function makeRoom(k, r = WORLD) { return layer(paintRoom, k, r, true); }
export function makeTable(k, r = WORLD) { return layer(paintTable, k, r, false); }
export function blit(c, L, dy = 0) { c.drawImage(L.cv, L.r.x0, L.r.y0 + dy, L.cv.width / L.k, L.cv.height / L.k); }

// ---------------------------------------------------------------- the television (an election plays: no person, only the stage)
// o: { t (seconds, on twos), flick (0..1 per frame), card (0..1.5 scale of the big 2008 card, 0 = lower third only), sq (squash), ant (antenna swing) }
export function drawTV(c, o) {
  const T = TV; const cx = T.x + T.w / 2, by = T.y + T.h; const sq = o.sq || 0;
  c.save(); c.translate(cx, by); c.scale(1 + sq * 0.5, 1 - sq); c.translate(-cx, -by);
  const ink0 = S.ink; S.ink = ink0 * 0.8;
  // antenna
  for (const s of [-1, 1]) { const a = -Math.PI / 2 + s * 0.62 + (o.ant || 0) * (s > 0 ? 1 : 0.7); const ex = cx + Math.cos(a) * 120, ey = T.y + 6 + Math.sin(a) * 120; line(qcurve(cx + s * 8, T.y + 4, cx + s * 8 + (o.ant || 0) * 40, T.y - 50, ex, ey), ink0 * 0.75); shape(ell(ex, ey, 7, 7), grey(0.85)); }
  shape(ell(cx, T.y + 2, 22, 10), grey(0.3));
  group([[rrect(T.x + 20, by - 8, 26, 14, 4), grey(0.2)], [rrect(T.x + T.w - 46, by - 8, 26, 14, 4), grey(0.2)]]);
  shape(rrect(T.x, T.y, T.w, T.h, 26), grey(0.26));
  line(qcurve(T.x + 16, T.y + 10, T.x + T.w / 2, T.y + 4, T.x + T.w - 18, T.y + 10), 3, grey(0.5));
  // knobs and grille
  const kx = T.x + T.w - 38; shape(ell(kx, T.y + 52, 15, 15), grey(0.8)); line(seg(kx, T.y + 52, kx + 6, T.y + 42), 3.2); shape(ell(kx, T.y + 96, 12, 12), grey(0.8)); line(seg(kx, T.y + 96, kx - 7, T.y + 90), 3.2);
  for (let i = 0; i < 4; i++) line(seg(kx - 14, T.y + 128 + i * 11, kx + 14, T.y + 128 + i * 11), 3.2, grey(0.6));
  // screen
  const scr = rrect(T.sx, T.sy, T.sw, T.sh, 22); shape(scr, grey(0.8));
  c.save(); c.clip(scr); c.translate(T.sx, T.sy); const w = T.sw, h = T.sh; const t = o.t;
  c.fillStyle = grey(0.72); c.fillRect(0, 0, w, h);
  for (let i = 0; i < 9; i++) { c.fillStyle = i % 2 ? grey(0.66) : grey(0.78); c.fillRect(i * 19 - 2, 0, 19, h); } // drapes
  // bunting along the top: half rosettes
  for (let i = 0; i < 4; i++) { const bx = 20 + i * 42, sway = Math.sin(t * 5 + i) * 0.05; c.save(); c.translate(bx, 2); c.rotate(sway); for (let j = 0; j < 6; j++) { c.fillStyle = j % 2 ? grey(0.92) : grey(0.16); c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 21, j * Math.PI / 6, (j + 1) * Math.PI / 6); c.closePath(); c.fill(); } c.strokeStyle = INK; c.lineWidth = 1.6; c.beginPath(); c.arc(0, 0, 21, 0, Math.PI); c.stroke(); c.fillStyle = grey(0.92); c.beginPath(); c.arc(0, 0, 6, 0, Math.PI); c.fill(); c.restore(); }
  // two flags on poles, waving
  for (const s of [-1, 1]) {
    const px = w / 2 + s * 56; c.fillStyle = INK; c.fillRect(px - 1.5, 26, 3, 80); c.beginPath(); c.arc(px, 25, 3.4, 0, TAU); c.fill();
    const fw = 36, fh = 24; const wv = (u, ph) => Math.sin(t * 9 + u * 5 + ph) * 2.6 * u;
    for (let r = 0; r < 6; r++) { c.fillStyle = r % 2 ? grey(0.95) : grey(0.22); c.beginPath(); for (let i = 0; i <= 6; i++) { const u = i / 6; c.lineTo(px + s * u * fw, 30 + r * fh / 6 + wv(u, s)); } for (let i = 6; i >= 0; i--) { const u = i / 6; c.lineTo(px + s * u * fw, 30 + (r + 1) * fh / 6 + wv(u, s) + 0.4); } c.closePath(); c.fill(); }
    c.fillStyle = grey(0.12); c.beginPath(); c.moveTo(px, 30); c.lineTo(px + s * 15, 30 + wv(0.42, s)); c.lineTo(px + s * 15, 42 + wv(0.42, s)); c.lineTo(px, 42); c.closePath(); c.fill();
    c.fillStyle = WHITE; for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(px + s * (4 + (i % 2) * 7), 33.5 + ((i / 2) | 0) * 5.5, 1.1, 0, TAU); c.fill(); }
  }
  // the empty podium, its microphones and seal
  c.fillStyle = grey(0.5); c.fillRect(0, 104, w, h - 104); c.fillStyle = INK; c.fillRect(0, 103, w, 2.5);
  c.strokeStyle = INK; c.lineWidth = 1.8; for (const s of [-1, 1]) { c.beginPath(); c.moveTo(w / 2 + s * 5, 66); c.quadraticCurveTo(w / 2 + s * 9, 54, w / 2 + s * 8, 47); c.stroke(); c.fillStyle = INK; c.beginPath(); c.ellipse(w / 2 + s * 8, 45, 2.8, 4, 0, 0, TAU); c.fill(); }
  c.fillStyle = grey(0.18); c.beginPath(); c.moveTo(w / 2 - 24, 64); c.lineTo(w / 2 + 24, 64); c.lineTo(w / 2 + 19, 112); c.lineTo(w / 2 - 19, 112); c.closePath(); c.fill(); c.strokeStyle = INK; c.lineWidth = 2; c.stroke();
  c.fillStyle = grey(0.3); c.fillRect(w / 2 - 27, 61, 54, 6); c.strokeRect(w / 2 - 27, 61, 54, 6);
  c.fillStyle = WHITE; c.beginPath(); c.arc(w / 2, 87, 10.5, 0, TAU); c.fill(); c.stroke(); { const st = new Path2D(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 3.2 : 7.4, a = -Math.PI / 2 + i * Math.PI / 5; st.lineTo(w / 2 + Math.cos(a) * r, 87 + Math.sin(a) * r); } st.closePath(); c.fillStyle = INK; c.fill(st); }
  // confetti
  for (let i = 0; i < 16; i++) { const sp = 26 + hash(i * 7) * 30, ph = hash(i * 13) * 200; const y = ((t * sp + ph) % 120) - 6, x = hash(i * 29) * w + Math.sin(t * 3 + i) * 5; c.fillStyle = i % 3 ? WHITE : INK; c.save(); c.translate(x, y); c.rotate(t * 4 + i); c.fillRect(-2.2, -1.2, 4.4, 2.4); c.restore(); }
  // lower third or the big year card
  const card = o.card || 0;
  if (card > 0.02) {
    c.save(); c.translate(w / 2, 72); c.scale(card, card); c.rotate(-0.045);
    c.fillStyle = INK; c.beginPath(); c.roundRect(-74, -31, 148, 62, 8); c.fill(); c.strokeStyle = WHITE; c.lineWidth = 2.4; c.beginPath(); c.roundRect(-69, -26, 138, 52, 5); c.stroke();
    c.fillStyle = WHITE; c.font = '900 50px "Playfair Display"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('2008', 0, 3);
    c.restore();
  } else {
    c.fillStyle = INK; c.fillRect(0, 111, w, 21); c.fillStyle = WHITE; c.fillRect(0, 110, w, 1.6);
    c.font = '700 13px "Oswald"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('ELECTION 2008', w / 2, 122);
  }
  // the tube: scanlines, a rolling bar, flicker, glass
  c.fillStyle = 'rgba(10,9,8,0.14)'; for (let y = 0; y < h; y += 4) c.fillRect(0, y, w, 1.4);
  const bar = ((o.tf || 0) * 37) % (h + 60) - 30; c.fillStyle = 'rgba(255,255,255,0.10)'; c.fillRect(0, bar, w, 18);
  const fl = o.flick || 0; c.fillStyle = fl > 0.5 ? `rgba(255,255,255,${(fl - 0.5) * 0.24})` : `rgba(0,0,0,${(0.5 - fl) * 0.22})`; c.fillRect(0, 0, w, h);
  const vg = c.createRadialGradient(w / 2, h / 2, h * 0.3, w / 2, h / 2, w * 0.72); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,0.5)'); c.fillStyle = vg; c.fillRect(0, 0, w, h);
  c.restore();
  line(scr, S.ink);
  line(qcurve(T.sx + 14, T.sy + 34, T.sx + 18, T.sy + 16, T.sx + 40, T.sy + 11), 4, 'rgba(255,255,255,0.55)');
  S.ink = ink0; c.restore();
}
export function tvGlow(c, fl) { // the set lights the wall around it
  const T = TV; const x = T.sx + T.sw / 2, y = T.sy + T.sh / 2; const g = c.createRadialGradient(x, y, 40, x, y, 330); const a = 0.13 + 0.09 * fl; g.addColorStop(0, `rgba(255,255,255,${a})`); g.addColorStop(1, 'rgba(255,255,255,0)');
  c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = g; c.fillRect(x - 340, y - 340, 680, 680); c.restore();
}

// ---------------------------------------------------------------- lamp, clock, kettle steam, city lights
export function lampAngle(t) { return 0.045 * Math.sin(t * TAU / 3.4) + 0.012 * Math.sin(t * TAU / 1.3 + 1); }
export function lampPos(t) { const a = lampAngle(t); return [LAMP.px + Math.sin(a) * LAMP.L, LAMP.py + Math.cos(a) * LAMP.L, a]; }
export function drawLampLight(c, t, flare) { // the cone of light, painted over the room before the cels
  const [x, y, a] = lampPos(t); c.save(); c.globalCompositeOperation = 'screen'; c.translate(x, y); c.rotate(-a);
  const g = c.createLinearGradient(0, 0, 0, 900); const k = 0.16 + 0.34 * flare; g.addColorStop(0, `rgba(255,255,255,${k})`); g.addColorStop(1, 'rgba(255,255,255,0)');
  c.fillStyle = g; c.beginPath(); c.moveTo(-58, 0); c.lineTo(58, 0); c.lineTo(520 + flare * 200, 900); c.lineTo(-520 - flare * 200, 900); c.closePath(); c.fill();
  if (flare > 0.02) { const r = c.createRadialGradient(0, 20, 10, 0, 20, 700); r.addColorStop(0, `rgba(255,255,255,${0.5 * flare})`); r.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = r; c.fillRect(-900, -700, 1800, 1700); }
  c.restore();
}
export function drawLamp(c, t, flare) {
  const [x, y, a] = lampPos(t); const ink0 = S.ink; S.ink = ink0 * 0.8;
  line(seg(LAMP.px, LAMP.py, x - Math.sin(a) * 86, y - Math.cos(a) * 86), 4.5);
  c.save(); c.translate(x, y); c.rotate(-a);
  shape(ell(0, 6, 20 + flare * 4, 24 + flare * 4), flare > 0.3 ? '#ffffff' : grey(0.96));
  group([[rrect(-12, -92, 24, 30, 6), grey(0.3)], [spline([[-66, 0], [-44, -40], [-16, -66], [16, -66], [44, -40], [66, 0], [0, 9]], true, 0.6), grey(0.24)]]);
  line(qcurve(-46, -22, -30, -46, -10, -58), 4, grey(0.6));
  if (flare > 0.05) { for (let i = 0; i < 9; i++) { const an = Math.PI * (0.06 + i / 8 * 0.88); const r0 = 44 + (i % 2) * 8, r1 = r0 + 26 + flare * 44 + (i % 2) * 12; line(seg(Math.cos(an) * r0, 12 + Math.sin(an) * r0, Math.cos(an) * r1, 12 + Math.sin(an) * r1), ink0 * 0.85); } }
  c.restore(); S.ink = ink0;
}
export function drawClockPendulum(c, t) { const k = CLOCK; const a = Math.sin(t * TAU / 1.2) * 0.42; const ex = k.x + Math.sin(a) * 62, ey = k.y + 44 + Math.cos(a) * 62; line(seg(k.x, k.y + 44, ex, ey), 3.2); shape(ell(ex, ey, 10, 10), grey(0.82)); }
export function drawSteam(c, t) { // kettle steam: rings that rise, swell and thin out
  const x0 = 1020, y0 = 760;
  for (let i = 0; i < 4; i++) { const u = ((t * 0.42 + i / 4) % 1); const y = y0 - u * 210, x = x0 + Math.sin(u * 5 + i * 2) * 20 + u * 16, r = 9 + u * 26; c.save(); c.globalAlpha = (1 - u) * 0.85; const p = spline([[x - r, y], [x - r * 0.5, y - r * 0.85], [x + r * 0.4, y - r * 0.8], [x + r, y - r * 0.1], [x + r * 0.5, y + r * 0.7], [x - r * 0.4, y + r * 0.75]], true, 1.4); c.fillStyle = 'rgba(244,241,234,0.55)'; c.fill(p); c.strokeStyle = 'rgba(244,241,234,0.9)'; c.lineWidth = 3; c.stroke(p); c.restore(); }
}
export function drawCityLights(c, t) {
  const w = WIN; c.save(); c.beginPath(); c.rect(w.x, w.y, w.w, w.h); c.clip();
  for (let i = 0; i < 46; i++) { const bx = w.x + 6 + (hash(i * 3 + 1) * (w.w - 14)), byy = w.y + w.h - 12 - hash(i * 5 + 2) * 190; const on = hash(i * 11 + Math.floor(t / (1.4 + hash(i) * 2.5) + hash(i * 7) * 9) * 17) > 0.42; if (!on) continue; if ((bx > w.x + w.w / 2 - 9 && bx < w.x + w.w / 2 + 7)) continue; c.fillStyle = `rgba(240,236,224,${0.5 + hash(i * 19) * 0.45})`; c.fillRect(bx, byy, 5, 7); }
  const bl = 0.5 + 0.5 * Math.sin(t * TAU / 1.2); c.fillStyle = `rgba(255,255,255,${0.25 + bl * 0.75})`; c.beginPath(); c.arc(w.x + 94.5, w.y + w.h - 258, 3 + bl * 1.5, 0, TAU); c.fill();
  c.restore();
}
