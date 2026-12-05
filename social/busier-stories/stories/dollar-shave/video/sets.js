// sets.js: the painted backgrounds, made once and cached (warehouse, stage, street, barber shop interior), in two-strip
// colour washes with watercolour blotches and paper tooth (technique from scenes/vintage/set.js). The parts of a set
// that move (light beams, the loading door, the barber pole, the footlights) are drawn live by scene.js.
import { S, TAU, clamp, lerp, hash, rng, P, INK, WHITE, poly, rrect, seg, qcurve, spline, ell } from './ink.js';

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
function textures() { if (!BLOT) { BLOT = noiseCanvas(256, 11, 4, 165, 255); TOOTH = noiseCanvas(256, 23, 2, 210, 255); } }
function watercolour(c, w, h, k = 1) {
  textures(); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'multiply';
  c.globalAlpha = 0.5 * k; c.imageSmoothingEnabled = true; const b = 900; for (let y = 0; y < h; y += b) for (let x = 0; x < w; x += b) c.drawImage(BLOT, x, y, b, b);
  c.globalAlpha = 0.45 * k; const t = 190; for (let y = 0; y < h; y += t) for (let x = 0; x < w; x += t) c.drawImage(TOOTH, x, y, t, t);
  c.restore();
}
export function paperTexture(c, w, h, k = 1) { watercolour(c, w, h, k); }

// painter helpers: a wash is a soft gradient fill, an edge a thin dark brown brush line (never the cel's black ink)
const hex = (h) => { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; };
const rgba = (h, a) => { const [r, g, b] = hex(h); return `rgba(${r},${g},${b},${a})`; };
function lg(c, x0, y0, x1, y1, stops) { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, col, a]) => g.addColorStop(o, a == null ? col : rgba(col, a))); return g; }
function rg(c, x, y, r0, r1, stops) { const g = c.createRadialGradient(x, y, r0, x, y, r1); stops.forEach(([o, col, a]) => g.addColorStop(o, a == null ? col : rgba(col, a))); return g; }
function wash(c, p, style) { c.fillStyle = style; c.fill(p); }
function edge(c, p, w = 2.6, a = 0.72) { c.save(); c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = `rgba(40,22,14,${a})`; c.lineWidth = w; c.stroke(p); c.restore(); }
const R = (x, y, w, h) => { const p = new Path2D(); p.rect(x, y, w, h); return p; };
export { rgba, lg, rg };

function layer(fn, k, r, opaque = true) {
  const w = Math.ceil((r.x1 - r.x0) * k), h = Math.ceil((r.y1 - r.y0) * k); const cv = new OffscreenCanvas(w, h), c = cv.getContext('2d');
  c.setTransform(k, 0, 0, k, -r.x0 * k, -r.y0 * k); S.boil = 1.0; S.n = 0; fn(c);
  if (opaque) watercolour(c, w, h);
  return { cv, k, r };
}
export function blit(c, L, dx = 0, dy = 0) { c.drawImage(L.cv, L.r.x0 + dx, L.r.y0 + dy, L.cv.width / L.k, L.cv.height / L.k); }

// ---------------------------------------------------------------- shared painted pieces
function bricks(c, x0, y0, x1, y1, base, seed) {
  wash(c, R(x0, y0, x1 - x0, y1 - y0), base);
  const bw = 74, bh = 30; const r = rng(seed);
  for (let y = y0, row = 0; y < y1; y += bh, row++) for (let x = x0 - (row % 2) * bw / 2; x < x1; x += bw) {
    const v = r(); c.fillStyle = v > 0.7 ? 'rgba(255,220,190,0.10)' : v < 0.25 ? 'rgba(60,20,10,0.14)' : 'rgba(0,0,0,0)'; c.fillRect(x + 2, y + 2, bw - 4, bh - 4);
  }
  c.fillStyle = 'rgba(245,226,200,0.30)'; for (let y = y0; y < y1; y += bh) c.fillRect(x0, y, x1 - x0, 3);
  for (let y = y0, row = 0; y < y1; y += bh, row++) for (let x = x0 - (row % 2) * bw / 2; x < x1; x += bw) c.fillRect(x, y, 3, bh);
}
function paintBox(c, x, y, w, h, tone = 0) { // a painted kraft carton (backgrounds only; live boxes are props.box)
  const d = h * 0.16; const base = tone ? P.kraftD : P.kraft;
  const f = poly([[x - w / 2, y - h], [x + w / 2, y - h], [x + w / 2, y], [x - w / 2, y]], true, 0.4); wash(c, f, base);
  const tp = poly([[x - w / 2, y - h], [x - w / 2 + d, y - h - d * 0.7], [x + w / 2 + d, y - h - d * 0.7], [x + w / 2, y - h]], true, 0.4); wash(c, tp, P.tan);
  const sd = poly([[x + w / 2, y - h], [x + w / 2 + d, y - h - d * 0.7], [x + w / 2 + d, y - d * 0.7], [x + w / 2, y]], true, 0.4); wash(c, sd, P.woodD);
  c.fillStyle = rgba(P.tan, 0.7); c.fillRect(x - w * 0.07, y - h, w * 0.14, h * 0.36);
  edge(c, f, 2.4, 0.75); edge(c, tp, 2, 0.6); edge(c, sd, 2, 0.6);
}
function planks(c, vx, vy, y0, y1, x0, x1, spacing, cols, seed) { // a wooden floor running to a vanishing point
  wash(c, R(x0, y0, x1 - x0, y1 - y0), lg(c, 0, y0, 0, y1, [[0, cols[0]], [1, cols[1]]]));
  const r = rng(seed);
  for (let i = -40; i < 40; i++) {
    const xa = vx + i * spacing * (y0 - vy) / (y0 - vy), xb = vx + i * spacing * (y1 - vy) / (y0 - vy);
    const px = (y) => vx + i * spacing * (y - vy) / (y0 - vy);
    const v = r(); c.fillStyle = v > 0.6 ? 'rgba(255,230,190,0.08)' : v < 0.3 ? 'rgba(40,18,8,0.10)' : 'rgba(0,0,0,0)';
    c.beginPath(); c.moveTo(px(y0), y0); c.lineTo(vx + (i + 1) * spacing * (y0 - vy) / (y0 - vy), y0); c.lineTo(vx + (i + 1) * spacing * (y1 - vy) / (y0 - vy), y1); c.lineTo(xb, y1); c.closePath(); c.fill();
    edge(c, seg(xa, y0, xb, y1), 1.8, 0.45);
    // butt joints, staggered
    for (let k = 0; k < 6; k++) { const yy = y0 + (y1 - y0) * Math.pow((k + r()) / 6, 1.6); if (yy > y1) continue; const xl = px(yy), xr = vx + (i + 1) * spacing * (yy - vy) / (y0 - vy); edge(c, seg(xl, yy, xr, yy), 1.4, 0.35); }
  }
}

// ---------------------------------------------------------------- the warehouse (shots 0, 2, 3, 5, 6)
export const WH = { floor: 1080, vx: 560, vy: 640, win: [[60, 250, 240, 560], [460, 250, 240, 560]], door: { x: 790, y: 520, w: 320, h: 560 }, clock: [380, 330], r: { x0: -340, y0: -240, x1: 1560, y1: 2140 } };
function paintWarehouse(c) {
  const r = WH.r;
  // upper wall in shadow, steel trusses
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, 420), lg(c, 0, r.y0, 0, 180, [[0, P.tealK], [1, P.tealD]]));
  for (let x = r.x0; x < r.x1; x += 200) { edge(c, seg(x, 20, x + 100, 150), 7, 0.55); edge(c, seg(x + 100, 150, x + 200, 20), 7, 0.55); }
  wash(c, R(r.x0, 10, r.x1 - r.x0, 22), P.greyD); wash(c, R(r.x0, 146, r.x1 - r.x0, 18), P.greyD);
  // brick wall
  bricks(c, r.x0, 170, r.x1, WH.floor, lg(c, 0, 170, 0, WH.floor, [[0, P.brickD], [0.35, P.brick], [1, '#8a3426']]), 7);
  // tall windows with daylight
  for (const [x, y, w, h] of WH.win) {
    const fr = rrect(x - 16, y - 16, w + 32, h + 46, 10); wash(c, fr, P.woodD); edge(c, fr, 3, 0.8);
    const gl = R(x, y, w, h); wash(c, gl, lg(c, 0, y, 0, y + h, [[0, '#f8ecc8'], [0.6, '#f1d9a0'], [1, '#e6c27e']]));
    c.save(); c.clip(gl); c.fillStyle = rgba(P.tealL, 0.35); for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(x - 40 + k * 120, y + h); c.lineTo(x + k * 120 + 40, y + h - 140 - k * 30); c.lineTo(x + k * 120 + 110, y + h); c.fill(); } c.restore();
    for (let k = 1; k < 4; k++) wash(c, R(x + k * w / 4 - 5, y, 10, h), P.woodD);
    for (let k = 1; k < 6; k++) wash(c, R(x, y + k * h / 6 - 5, w, 10), P.woodD);
    wash(c, R(x - 26, y + h + 22, w + 52, 22), P.wood); edge(c, R(x - 26, y + h + 22, w + 52, 22), 2, 0.7);
  }
  // the loading door opening: the street outside in full daylight (the shutter is drawn live)
  const D = WH.door; const op = R(D.x, D.y, D.w, D.h);
  c.save(); c.clip(op);
  wash(c, op, lg(c, 0, D.y, 0, D.y + D.h, [[0, '#f6e7c0'], [1, '#efd49a']]));
  for (const [bx, bw, bh] of [[D.x - 20, 120, 300], [D.x + 110, 90, 380], [D.x + 210, 140, 250]]) { wash(c, R(bx, D.y + D.h - bh, bw, bh), rgba(P.coral, 0.55)); for (let yy = D.y + D.h - bh + 30; yy < D.y + D.h - 40; yy += 60) for (let xx = bx + 16; xx < bx + bw - 20; xx += 34) wash(c, R(xx, yy, 16, 26), rgba(P.brickD, 0.5)); }
  wash(c, R(D.x, D.y + D.h - 60, D.w, 60), rgba(P.tan, 0.9));
  c.restore();
  const df = poly([[D.x - 30, D.y - 40], [D.x + D.w + 30, D.y - 40], [D.x + D.w + 30, D.y + D.h], [D.x + D.w, D.y + D.h], [D.x + D.w, D.y], [D.x, D.y], [D.x, D.y + D.h], [D.x - 30, D.y + D.h]], true, 0.4);
  wash(c, df, P.greyD); edge(c, df, 3, 0.8);
  // racks of boxes against the wall (left), and piles between the windows
  const rack = (x0, x1, shelves) => {
    for (const x of [x0, x1]) { wash(c, R(x - 10, 360, 20, WH.floor - 360), P.greyD); edge(c, R(x - 10, 360, 20, WH.floor - 360), 2, 0.7); }
    shelves.forEach((y, j) => { wash(c, R(x0 - 14, y, x1 - x0 + 28, 18), P.grey); edge(c, R(x0 - 14, y, x1 - x0 + 28, 18), 2, 0.7);
      let x = x0 + 20; let n = 0; while (x < x1 - 60) { const w = 90 + hash(j * 17 + n) * 70, h = 80 + hash(j * 31 + n) * 70; if (x + w > x1 - 10) break; paintBox(c, x + w / 2, y, w, h, (n + j) % 3 === 0); x += w + 8; n++; } });
  };
  rack(-330, 20, [560, 820, WH.floor]);
  // piles along the wall base
  const pile = (x, y, seed) => { const rr = rng(seed); let yy = y; for (let k = 0; k < 3; k++) { const w = 120 + rr() * 60, h = 90 + rr() * 50; paintBox(c, x + (rr() - 0.5) * 30, yy, w, h, k % 2); yy -= h * 0.98; } };
  pile(1250, WH.floor, 9); pile(1440, WH.floor, 15);
  rack(1180, 1560, [600, 840, WH.floor]);
  // the floor: boards running to the vanishing point, a warm pool of light, a dark band at the wall
  planks(c, WH.vx, WH.vy, WH.floor, r.y1, r.x0, r.x1, 92, [P.kraft, P.wood], 21);
  c.fillStyle = lg(c, 0, WH.floor, 0, WH.floor + 60, [[0, P.ink, 0.45], [1, P.ink, 0]]); c.fillRect(r.x0, WH.floor, r.x1 - r.x0, 60);
  c.fillStyle = lg(c, 0, 1700, 0, r.y1, [[0, P.ink, 0], [1, P.ink, 0.35]]); c.fillRect(r.x0, 1700, r.x1 - r.x0, r.y1 - 1700);
  edge(c, seg(r.x0, WH.floor, r.x1, WH.floor), 3, 0.8);
}
export function makeWarehouse(k) { return layer(paintWarehouse, k, WH.r); }

// ---------------------------------------------------------------- the stage (shot 7: the director)
export const ST = { floor: 1180, apron: 1590, r: { x0: -120, y0: -120, x1: 1200, y1: 2040 } };
function curtainFolds(c, x0, x1, y0, y1, col, colD, n, sway = 0) {
  const w = (x1 - x0) / n;
  for (let i = 0; i < n; i++) { const xa = x0 + i * w; const g = c.createLinearGradient(xa, 0, xa + w, 0); g.addColorStop(0, colD); g.addColorStop(0.35, col); g.addColorStop(0.6, col); g.addColorStop(1, colD); c.fillStyle = g; c.beginPath(); c.moveTo(xa, y0); c.lineTo(xa + w, y0); c.quadraticCurveTo(xa + w + sway, (y0 + y1) / 2, xa + w + sway * 0.5, y1); c.lineTo(xa + sway * 0.5, y1); c.quadraticCurveTo(xa + sway, (y0 + y1) / 2, xa, y0); c.fill(); }
}
function paintStage(c) {
  const r = ST.r;
  // backdrop: a painted sunburst
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, ST.floor - r.y0), P.tealD);
  c.save(); c.beginPath(); c.rect(r.x0, r.y0, r.x1 - r.x0, ST.floor - r.y0); c.clip(); c.translate(540, 1100);
  for (let k = 0; k < 28; k++) { c.fillStyle = k % 2 ? rgba(P.teal, 0.9) : rgba(P.tealD, 0.9); c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 2200, Math.PI + k * Math.PI / 28, Math.PI + (k + 1) * Math.PI / 28); c.closePath(); c.fill(); }
  c.fillStyle = rg(c, 0, 0, 0, 900, [[0, P.ochreL, 0.55], [1, P.ochreL, 0]]); c.fillRect(-1200, -1300, 2400, 1300);
  c.restore();
  // stage floor
  planks(c, 540, 700, ST.floor, ST.apron, r.x0, r.x1, 110, [P.wood, P.kraftD], 33);
  c.fillStyle = lg(c, 0, ST.floor, 0, ST.floor + 50, [[0, P.ink, 0.5], [1, P.ink, 0]]); c.fillRect(r.x0, ST.floor, r.x1 - r.x0, 50);
  // apron edge and footlight trough
  wash(c, R(r.x0, ST.apron, r.x1 - r.x0, 70), P.woodD); edge(c, seg(r.x0, ST.apron, r.x1, ST.apron), 3, 0.9);
  wash(c, R(r.x0, ST.apron + 70, r.x1 - r.x0, 40), P.ink);
  // the house: rows of audience silhouettes in the dark
  wash(c, R(r.x0, ST.apron + 110, r.x1 - r.x0, r.y1 - ST.apron), P.tealK);
  const rr = rng(4); for (let row = 0; row < 3; row++) for (let x = r.x0 + (row % 2) * 50; x < r.x1; x += 100) { const y = ST.apron + 230 + row * 110 + rr() * 10; c.fillStyle = row === 0 ? '#2a1d18' : '#1f1612'; c.beginPath(); c.ellipse(x, y, 44, 50, 0, 0, TAU); c.fill(); c.beginPath(); c.ellipse(x, y + 90, 70, 60, 0, 0, TAU); c.fill(); if (rr() > 0.6) { c.beginPath(); c.ellipse(x, y - 40, 56, 12, 0, 0, TAU); c.fill(); c.fillRect(x - 32, y - 82, 64, 44); } }
  // side curtains, swagged, and the valance with a gold fringe
  curtainFolds(c, r.x0, 150, r.y0, ST.apron, P.coral, P.brickD, 4, -30);
  curtainFolds(c, 930, r.x1, r.y0, ST.apron, P.coral, P.brickD, 4, 30);
  curtainFolds(c, r.x0, r.x1, r.y0, 210, P.coral, P.brickD, 14);
  for (let x = r.x0; x < r.x1; x += 70) { c.fillStyle = P.brick; c.beginPath(); c.moveTo(x, 200); c.quadraticCurveTo(x + 35, 280, x + 70, 200); c.fill(); }
  wash(c, R(r.x0, 186, r.x1 - r.x0, 18), P.gold);
  for (let x = r.x0; x < r.x1; x += 14) wash(c, R(x, 204, 7, 26), P.ochre);
  edge(c, seg(r.x0, 204, r.x1, 204), 2, 0.6);
}
export function makeStage(k) { return layer(paintStage, k, ST.r); }

// ---------------------------------------------------------------- the street and the barber shop (shot 9)
export const SH = { walk: 1170, curb: 1460, door: { x: 560, y: 740, w: 170, h: 430 }, pole: { x: 150, y: 700, h: 360 }, win: { x: 170, y: 760, w: 340, h: 300 }, r: { x0: -140, y0: -140, x1: 1240, y1: 2060 } };
function paintStreet(c) {
  const r = SH.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, 900), lg(c, 0, r.y0, 0, 700, [[0, '#f3dcaa'], [1, '#f7ead0']]));
  // far buildings
  for (const [x, w, h, col] of [[-150, 260, 700, P.tealL], [90, 220, 820, P.sage], [880, 240, 760, P.tealL], [1080, 200, 640, P.sage]]) { wash(c, R(x, 620 - h + 600, w, h), rgba(col, 0.75)); for (let yy = 620 - h + 640; yy < 1100; yy += 90) for (let xx = x + 24; xx < x + w - 30; xx += 60) wash(c, R(xx, yy, 30, 50), rgba(P.tealD, 0.35)); }
  // the barber shop building
  const bx0 = 60, bx1 = 900; bricks(c, bx0, 260, bx1, SH.walk, lg(c, 0, 260, 0, SH.walk, [[0, P.coralL], [1, P.coral]]), 3);
  wash(c, R(bx0 - 20, 240, bx1 - bx0 + 40, 40), P.tealD); edge(c, R(bx0 - 20, 240, bx1 - bx0 + 40, 40), 2.5, 0.8);
  for (let x = bx0; x < bx1; x += 40) { wash(c, R(x, 280, 22, 22), P.teal); }
  // upper windows
  for (const x of [140, 420, 700]) { const p = rrect(x, 350, 140, 190, 70); wash(c, p, lg(c, 0, 350, 0, 540, [[0, P.ochreL], [1, P.ochre]])); edge(c, p, 2.5, 0.8); wash(c, R(x + 66, 350, 8, 190), P.woodD); wash(c, R(x - 10, 540, 160, 16), P.cream); edge(c, R(x - 10, 540, 160, 16), 2, 0.6); }
  // the shop front: a teal frame, a big window (no lettering), the door recess
  const sf = R(110, 700, 720, SH.walk - 700); wash(c, sf, P.teal); edge(c, sf, 3, 0.85);
  const W0 = SH.win; const gl = R(W0.x, W0.y, W0.w, W0.h); wash(c, gl, lg(c, 0, W0.y, 0, W0.y + W0.h, [[0, '#f6e6bf'], [1, '#e8c98a']]));
  c.save(); c.clip(gl);
  for (let k = 0; k < 2; k++) { const cx = W0.x + 90 + k * 170; wash(c, ell(cx, W0.y + 200, 50, 70), rgba(P.brick, 0.5)); wash(c, R(cx - 8, W0.y + 240, 16, 70), rgba(P.greyD, 0.5)); } // barber chairs inside
  c.fillStyle = 'rgba(255,255,255,0.35)'; c.beginPath(); c.moveTo(W0.x + 40, W0.y); c.lineTo(W0.x + 120, W0.y); c.lineTo(W0.x + 20, W0.y + W0.h); c.lineTo(W0.x - 60, W0.y + W0.h); c.fill();
  c.restore(); edge(c, gl, 3, 0.85);
  // gold-leaf flourish on the glass (a scroll, no words)
  c.strokeStyle = P.gold; c.lineWidth = 5; c.beginPath(); c.moveTo(W0.x + 40, W0.y + 60); c.bezierCurveTo(W0.x + 120, W0.y + 20, W0.x + 220, W0.y + 100, W0.x + 300, W0.y + 60); c.stroke();
  wash(c, R(SH.door.x - 14, SH.door.y - 14, SH.door.w + 28, SH.door.h + 14), P.tealD);
  wash(c, R(SH.door.x, SH.door.y, SH.door.w, SH.door.h), '#3b2417'); // the dark inside, seen when the door opens
  wash(c, R(110, SH.walk - 50, 720, 50), P.tealD);
  // sidewalk and curb
  wash(c, R(r.x0, SH.walk, r.x1 - r.x0, SH.curb - SH.walk), lg(c, 0, SH.walk, 0, SH.curb, [[0, P.tan], [1, P.paper]]));
  for (let x = r.x0; x < r.x1; x += 180) edge(c, seg(x, SH.walk, x - 60, SH.curb), 2, 0.4);
  edge(c, seg(r.x0, SH.walk + 110, r.x1, SH.walk + 110), 1.6, 0.3);
  wash(c, R(r.x0, SH.curb, r.x1 - r.x0, 34), P.grey); edge(c, R(r.x0, SH.curb, r.x1 - r.x0, 34), 2.5, 0.8);
  // cobbled street
  wash(c, R(r.x0, SH.curb + 34, r.x1 - r.x0, r.y1 - SH.curb), lg(c, 0, SH.curb, 0, r.y1, [[0, P.greyD], [1, '#33302b']]));
  const rr = rng(8); for (let y = SH.curb + 50, row = 0; y < r.y1; y += 46 + row * 4, row++) for (let x = r.x0 + (row % 2) * 30; x < r.x1; x += 64 + row * 2) { const p = ell(x, y, 26 + row, 15 + row * 0.6); wash(c, p, rgba(rr() > 0.5 ? P.grey : '#6d6a61', 0.85)); edge(c, p, 1.4, 0.4); }
  // lamp post on the right
  wash(c, R(990, 520, 22, SH.walk - 520 + 10), P.tealD); edge(c, R(990, 520, 22, SH.walk - 520 + 10), 2, 0.8);
  const lamp = poly([[970, 520], [1032, 520], [1046, 440], [956, 440]]); wash(c, lamp, P.ochreL); edge(c, lamp, 2.5, 0.8);
}
export function makeStreet(k) { return layer(paintStreet, k, SH.r); }

// ---------------------------------------------------------------- the barber shop inside, front desk (shot 10)
export const IN = { desk: 1110, win: { x: 560, y: 280, w: 380, h: 430 }, r: { x0: -120, y0: -120, x1: 1200, y1: 2040 } };
function paintInside(c) {
  const r = IN.r;
  // wallpaper: teal with ochre diamonds
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, 900), P.teal);
  for (let y = r.y0; y < 860; y += 90) for (let x = r.x0 + ((y / 90) & 1) * 45; x < r.x1; x += 90) { c.fillStyle = rgba(P.ochre, 0.35); c.beginPath(); c.moveTo(x, y - 18); c.lineTo(x + 12, y); c.lineTo(x, y + 18); c.lineTo(x - 12, y); c.closePath(); c.fill(); }
  // wainscot
  wash(c, R(r.x0, 840, r.x1 - r.x0, 300), P.woodD); for (let x = r.x0; x < r.x1; x += 120) { const p = rrect(x + 14, 870, 92, 220, 8); wash(c, p, P.wood); edge(c, p, 2, 0.6); }
  wash(c, R(r.x0, 826, r.x1 - r.x0, 22), P.gold); edge(c, R(r.x0, 826, r.x1 - r.x0, 22), 2, 0.7);
  // a big round mirror on the left wall
  const mr = ell(170, 470, 150, 190); wash(c, mr, P.gold); edge(c, mr, 3, 0.85); const mg = ell(170, 470, 124, 164); wash(c, mg, lg(c, 0, 300, 0, 640, [[0, '#cfe0d2'], [1, '#93b3a4']])); c.save(); c.clip(mg); c.fillStyle = 'rgba(255,255,255,0.35)'; c.beginPath(); c.moveTo(80, 360); c.lineTo(140, 320); c.lineTo(260, 560); c.lineTo(200, 600); c.fill(); c.restore(); edge(c, mg, 2, 0.6);
  // the window frame (the view and the shade are live)
  const W0 = IN.win; const fr = rrect(W0.x - 24, W0.y - 24, W0.w + 48, W0.h + 60, 10); wash(c, fr, P.cream); edge(c, fr, 3, 0.85);
  wash(c, R(W0.x - 40, W0.y + W0.h + 24, W0.w + 80, 26), P.wood); edge(c, R(W0.x - 40, W0.y + W0.h + 24, W0.w + 80, 26), 2, 0.7);
  // floor: checker tiles
  const yh = IN.desk, vx = 540, vy = 700;
  wash(c, R(r.x0, 1140, r.x1 - r.x0, r.y1 - 1140), P.cream);
  const rows = []; for (let k = 0; k < 14; k++) rows.push(1140 + 70 * Math.pow(1.22, k) - 70);
  for (let i = 0; i < rows.length - 1; i++) for (let j = -12; j < 12; j++) { if ((i + j) & 1) continue; const xa = (y, jj) => vx + jj * 110 * (y - vy) / (1140 - vy); const p = poly([[xa(rows[i], j), rows[i]], [xa(rows[i], j + 1), rows[i]], [xa(rows[i + 1], j + 1), rows[i + 1]], [xa(rows[i + 1], j), rows[i + 1]]], true, 0.3); wash(c, p, P.brick); }
  c.fillStyle = lg(c, 0, 1140, 0, 1220, [[0, P.ink, 0.5], [1, P.ink, 0]]); c.fillRect(r.x0, 1140, r.x1 - r.x0, 80);
}
export function makeInside(k) { return layer(paintInside, k, IN.r); }
// the desk itself sits in front of the actors' lower bodies: its own layer, transparent around it
function paintDesk(c) {
  const top = poly([[20, IN.desk - 40], [1060, IN.desk - 40], [1110, IN.desk + 10], [-30, IN.desk + 10]], true, 0.3); wash(c, top, lg(c, 0, IN.desk - 40, 0, IN.desk + 10, [[0, P.wood], [1, P.kraftD]])); edge(c, top, 3, 0.9);
  const front = R(-30, IN.desk + 10, 1140, 520); wash(c, front, lg(c, 0, IN.desk, 0, IN.desk + 520, [[0, P.woodD], [1, '#4a2a18']]));
  for (const x of [60, 400, 740]) { const p = rrect(x, IN.desk + 60, 280, 380, 12); wash(c, p, P.wood); edge(c, p, 2.5, 0.75); c.save(); c.clip(p); c.translate(x + 140, IN.desk + 440); for (let k = 0; k < 9; k++) { c.fillStyle = k % 2 ? rgba(P.ochre, 0.45) : rgba(P.woodD, 0.3); c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 360, Math.PI + k * Math.PI / 9, Math.PI + (k + 1) * Math.PI / 9); c.closePath(); c.fill(); } c.restore(); }
  edge(c, seg(-30, IN.desk + 10, 1110, IN.desk + 10), 3, 0.9);
  wash(c, R(-30, IN.desk + 500, 1140, 30), P.ink);
}
export function makeDesk(k) { return layer(paintDesk, k, IN.r, false); }
