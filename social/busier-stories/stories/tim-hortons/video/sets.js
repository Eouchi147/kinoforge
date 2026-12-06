// sets.js: the painted backgrounds, made once and cached, in grey washes with watercolour blotches and paper tooth
// (technique and helpers copied from stories/dollar-shave/video/sets.js; every painting here is new for this film).
// The parts of a set that move (the roll-up door, flames, gates, skies, doors) are drawn live by scene.js.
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

function blocks(c, x0, y0, x1, y1, base, seed, bw = 120, bh = 60) { // painted cinder block
  wash(c, R(x0, y0, x1 - x0, y1 - y0), base); const r = rng(seed);
  for (let y = y0, row = 0; y < y1; y += bh, row++) for (let x = x0 - (row % 2) * bw / 2; x < x1; x += bw) { const v = r(); c.fillStyle = v > 0.7 ? 'rgba(255,255,255,0.07)' : v < 0.3 ? 'rgba(0,0,0,0.08)' : 'rgba(0,0,0,0)'; c.fillRect(x + 3, y + 3, bw - 6, bh - 6); }
  c.fillStyle = 'rgba(20,20,20,0.18)'; for (let y = y0; y < y1; y += bh) c.fillRect(x0, y, x1 - x0, 3);
  for (let y = y0, row = 0; y < y1; y += bh, row++) for (let x = x0 - (row % 2) * bw / 2; x < x1; x += bw) c.fillRect(x, y, 3, bh);
}
function stain(c, x, y, rx, ry, a) { c.fillStyle = rg(c, x, y, 0, rx, [[0, P.ink, a], [0.7, P.ink, a * 0.5], [1, P.ink, 0]]); c.save(); c.translate(x, y); c.scale(1, ry / rx); c.beginPath(); c.arc(0, 0, rx, 0, TAU); c.restore(); c.fill(); }
function tiles(c, x0, y0, x1, y1, vx, vy, n, seed) { // a checker floor in perspective
  for (let row = 0; row < n; row++) { const v0 = row / n, v1 = (row + 1) / n; const ya = y0 + (y1 - y0) * Math.pow(v0, 1.4), yb = y0 + (y1 - y0) * Math.pow(v1, 1.4);
    const sc = (y) => (y - vy) / (y0 - vy); for (let i = -14; i < 14; i++) { const xa = vx + i * 90 * sc(ya), xb = vx + (i + 1) * 90 * sc(ya), xc = vx + (i + 1) * 90 * sc(yb), xd = vx + i * 90 * sc(yb);
      c.fillStyle = (i + row) % 2 ? P.paper : P.greyD; c.beginPath(); c.moveTo(xa, ya); c.lineTo(xb, ya); c.lineTo(xc, yb); c.lineTo(xd, yb); c.closePath(); c.fill(); } }
  c.fillStyle = lg(c, 0, y0, 0, y1, [[0, P.ink, 0.5], [0.3, P.ink, 0.1], [1, P.ink, 0.45]]); c.fillRect(x0, y0, x1 - x0, y1 - y0);
}
function stacks(c, list, col) { // smokestacks and mill sheds, a silhouette band
  for (const [x, w, h, base] of list) { const p = poly([[x - w / 2, base], [x - w * 0.42, base - h], [x + w * 0.42, base - h], [x + w / 2, base]], true, 0.3); wash(c, p, col); wash(c, R(x - w * 0.5, base - h - 10, w, 14), col); for (let k = 1; k < 4; k++) wash(c, R(x - w * 0.46, base - h * k / 4, w * 0.92, 5), 'rgba(255,255,255,0.08)'); }
}
function cloudBank(c, x, y, w, h, col, seed) { const r = rng(seed); for (let k = 0; k < 9; k++) { const cx = x + (k / 8 - 0.5) * w, cy = y + (r() - 0.5) * h * 0.4, rr = h * (0.4 + r() * 0.4); c.fillStyle = col; c.beginPath(); c.arc(cx, cy, rr, 0, TAU); c.fill(); } }

// ---------------------------------------------------------------- the garage (hook): an old car repair bay mid-conversion
export const GA = { floor: 1190, door: { x: 600, y: 360, w: 420, h: 830 }, lift: { x: 360, y: 1190 }, r: { x0: -160, y0: -160, x1: 1240, y1: 2080 } };
function paintGarage(c) {
  const r = GA.r, D = GA.door;
  blocks(c, r.x0, r.y0, r.x1, GA.floor, lg(c, 0, r.y0, 0, GA.floor, [[0, P.greyD], [0.4, P.steel], [1, P.kraftD]]), 3);
  // roof beams in the dark
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, 240), lg(c, 0, r.y0, 0, 80, [[0, P.ink], [1, P.night]])); for (let x = r.x0; x < r.x1; x += 260) { edge(c, seg(x, 80, x + 130, 0), 9, 0.6); edge(c, seg(x + 130, 0, x + 260, 80), 9, 0.6); } wash(c, R(r.x0, 78, r.x1 - r.x0, 18), P.ink);
  // the big bay door opening: bright daylight street (the roll-up door is drawn live)
  const op = R(D.x, D.y, D.w, D.h); c.save(); c.clip(op); wash(c, op, lg(c, 0, D.y, 0, D.y + D.h, [[0, P.glow], [0.7, P.paper], [1, P.tan]]));
  stacks(c, [[D.x + 80, 50, 300, D.y + 560], [D.x + 150, 40, 380, D.y + 560], [D.x + 330, 60, 260, D.y + 560]], rgba(P.grey, 0.5)); wash(c, R(D.x, D.y + 520, D.w, 60), rgba(P.grey, 0.45));
  wash(c, R(D.x, D.y + 580, D.w, D.h), lg(c, 0, D.y + 580, 0, D.y + D.h, [[0, P.tan], [1, P.kraft]])); c.restore();
  const fr = poly([[D.x - 36, D.y - 50], [D.x + D.w + 36, D.y - 50], [D.x + D.w + 36, D.y + D.h], [D.x + D.w, D.y + D.h], [D.x + D.w, D.y], [D.x, D.y], [D.x, D.y + D.h], [D.x - 36, D.y + D.h]], true, 0.4); wash(c, fr, P.woodD); edge(c, fr, 3, 0.8);
  wash(c, R(D.x - 40, D.y - 96, D.w + 80, 46), P.greyD); edge(c, R(D.x - 40, D.y - 96, D.w + 80, 46), 2, 0.8); // the door roll housing
  // the pegboard of tools on the left wall (wrenches, a hammer, a hand saw), outlined in paint like a real tool wall
  const pb = R(-120, 300, 420, 360); wash(c, pb, P.kraft); edge(c, pb, 3, 0.8); c.fillStyle = 'rgba(20,20,20,0.35)'; for (let y = 320; y < 650; y += 26) for (let x = -100; x < 290; x += 26) c.fillRect(x, y, 4, 4);
  for (let k = 0; k < 5; k++) { const x = -70 + k * 46, L = 120 + k * 22; const w = poly([[x - 7, 340], [x + 7, 340], [x + 7, 340 + L], [x - 7, 340 + L]], true, 0.5); wash(c, w, P.greyD); c.fillStyle = P.greyD; c.beginPath(); c.arc(x, 336, 17, 0, TAU); c.fill(); c.beginPath(); c.arc(x, 344 + L, 15, 0, TAU); c.fill(); edge(c, w, 1.6, 0.6); }
  wash(c, poly([[170, 360], [270, 360], [270, 390], [170, 390]], true, 0.5), P.woodD); wash(c, R(205, 390, 18, 200), P.wood); // hammer
  // a stack of old tyres by the door
  for (let k = 0; k < 4; k++) { const y = GA.floor - 10 - k * 64; c.fillStyle = P.ink; c.beginPath(); c.ellipse(1080, y, 120, 40, 0, 0, TAU); c.fill(); c.fillStyle = P.greyD; c.beginPath(); c.ellipse(1080, y - 4, 112, 32, 0, 0, TAU); c.fill(); c.fillStyle = P.ink; c.beginPath(); c.ellipse(1080, y - 6, 54, 15, 0, 0, TAU); c.fill(); }
  // concrete floor: the lift pit, oil stains, drain
  wash(c, R(r.x0, GA.floor, r.x1 - r.x0, r.y1 - GA.floor), lg(c, 0, GA.floor, 0, r.y1, [[0, P.grey], [0.4, P.tan], [1, P.kraftD]]));
  for (const [x, y, rx, a] of [[250, 1330, 160, 0.3], [700, 1520, 120, 0.22], [140, 1700, 200, 0.18], [880, 1300, 90, 0.25], [520, 1820, 180, 0.15]]) stain(c, x, y, rx, rx * 0.3, a);
  for (let k = 0; k < 5; k++) edge(c, seg(r.x0, GA.floor + 120 + k * k * 46, r.x1, GA.floor + 120 + k * k * 46), 1.4, 0.25);
  c.fillStyle = lg(c, 0, GA.floor, 0, GA.floor + 70, [[0, P.ink, 0.5], [1, P.ink, 0]]); c.fillRect(r.x0, GA.floor, r.x1 - r.x0, 70); edge(c, seg(r.x0, GA.floor, r.x1, GA.floor), 3, 0.8);
}
export function makeGarage(k) { return layer(paintGarage, k, GA.r); }

// ---------------------------------------------------------------- the street outside: the converted garage, steel mills over the bay
export const ST = { walk: 1250, shop: { x: 210, y: 560, w: 660, h: 690 }, r: { x0: -200, y0: -200, x1: 1280, y1: 2120 } };
function paintStreet(c) {
  const r = ST.r, S0 = ST.shop;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, 900), lg(c, 0, r.y0, 0, 760, [[0, P.steel], [0.6, P.tan], [1, P.paper]]));
  cloudBank(c, 260, 200, 700, 160, rgba(P.glow, 0.55), 5); cloudBank(c, 900, 330, 600, 120, rgba(P.glow, 0.4), 8);
  // Hamilton's mills across the water: sheds, stacks, a lattice of cranes
  stacks(c, [[-60, 70, 420, 700], [60, 50, 330, 700], [700, 80, 460, 700], [820, 60, 380, 700], [960, 70, 300, 700], [1120, 50, 360, 700]], P.grey);
  for (const [x, w, h] of [[-200, 380, 120], [200, 300, 90], [560, 500, 140], [1000, 300, 110]]) wash(c, R(x, 700 - h, w, h), P.grey);
  wash(c, R(r.x0, 690, r.x1 - r.x0, 40), P.kraftD);
  // the building: flat roof, brick, the old service bay now a big window (filled live), a side door
  bricks(c, S0.x - 120, S0.y, S0.x + S0.w + 60, S0.y + S0.h, lg(c, 0, S0.y, 0, S0.y + S0.h, [[0, P.steel], [1, P.greyD]]), 41);
  wash(c, R(S0.x - 140, S0.y - 40, S0.w + 220, 50), P.paper); edge(c, R(S0.x - 140, S0.y - 40, S0.w + 220, 50), 3, 0.85);
  wash(c, R(S0.x + 120, S0.y + 60, 420, 120), P.paper); edge(c, R(S0.x + 120, S0.y + 60, 420, 120), 3, 0.8); // the blank sign board (a doughnut is painted on it live)
  const bay = R(S0.x + 60, S0.y + 230, 420, 460); wash(c, bay, P.ink);
  const dr = R(S0.x + 520, S0.y + 330, 130, 360); wash(c, dr, P.woodD); edge(c, dr, 3, 0.85); wash(c, R(S0.x + 540, S0.y + 360, 90, 150), P.paper);
  // the old gas pump island out front, kept from the garage days
  wash(c, R(-60, 990, 260, 30), P.tan); const pump = rrect(10, 900, 110, 200, 20); wash(c, pump, P.paper); edge(c, pump, 3, 0.85); c.fillStyle = P.ink; c.beginPath(); c.arc(65, 880, 46, 0, TAU); c.fill(); c.fillStyle = P.glow; c.beginPath(); c.arc(65, 880, 34, 0, TAU); c.fill(); wash(c, R(35, 960, 60, 50), P.greyD);
  // sidewalk, curb, the road
  wash(c, R(r.x0, ST.walk, r.x1 - r.x0, 160), lg(c, 0, ST.walk, 0, ST.walk + 160, [[0, P.tan], [1, P.kraft]])); for (let x = r.x0; x < r.x1; x += 150) edge(c, seg(x, ST.walk, x - 40, ST.walk + 160), 1.6, 0.4);
  wash(c, R(r.x0, ST.walk + 160, r.x1 - r.x0, 26), P.paper); edge(c, seg(r.x0, ST.walk + 160, r.x1, ST.walk + 160), 3, 0.8);
  wash(c, R(r.x0, ST.walk + 186, r.x1 - r.x0, r.y1), lg(c, 0, ST.walk + 186, 0, r.y1, [[0, P.greyD], [1, P.woodD]])); for (let x = r.x0; x < r.x1; x += 220) wash(c, R(x, 1700, 110, 16), rgba(P.paper, 0.6));
}
export function makeStreet(k) { return layer(paintStreet, k, ST.r); }

// ---------------------------------------------------------------- the rink: boards, stands, the arena roof
export const RK = { boards: 1060, ice: 1150, r: { x0: -240, y0: -200, x1: 1320, y1: 2120 } };
function paintRink(c) {
  const r = RK.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, RK.boards), lg(c, 0, r.y0, 0, RK.boards, [[0, P.ink], [0.35, P.night], [1, P.greyD]]));
  for (let x = r.x0; x < r.x1; x += 180) { edge(c, seg(x, 0, x + 90, 120), 7, 0.5); edge(c, seg(x + 90, 120, x + 180, 0), 7, 0.5); } wash(c, R(r.x0, 118, r.x1 - r.x0, 14), P.greyD);
  // the stands: tiers of faces in the dark, lit from the ice
  const rr = rng(12); for (let row = 0; row < 9; row++) { const y = 420 + row * 72; wash(c, R(r.x0, y + 30, r.x1 - r.x0, 10), rgba(P.ink, 0.6)); for (let x = r.x0 + (row % 2) * 36; x < r.x1; x += 72) { const g = 40 + row * 9 + rr() * 30; c.fillStyle = `rgb(${g},${g},${g - 2})`; c.beginPath(); c.ellipse(x, y, 26, 30, 0, 0, TAU); c.fill(); c.fillRect(x - 32, y + 22, 64, 40); if (rr() > 0.6) { c.fillStyle = `rgb(${g - 20},${g - 20},${g - 20})`; c.fillRect(x - 30, y - 30, 60, 10); c.fillRect(x - 20, y - 50, 40, 22); } } }
  // the boards and the glass rail
  wash(c, R(r.x0, RK.boards - 40, r.x1 - r.x0, 16), P.grey); for (let x = r.x0; x < r.x1; x += 240) wash(c, R(x, RK.boards - 120, 10, 90), rgba(P.paper, 0.4));
  wash(c, R(r.x0, RK.boards - 24, r.x1 - r.x0, 120), lg(c, 0, RK.boards, 0, RK.boards + 100, [[0, P.paper], [1, P.tan]])); wash(c, R(r.x0, RK.boards + 70, r.x1 - r.x0, 26), P.ink); edge(c, seg(r.x0, RK.boards - 24, r.x1, RK.boards - 24), 3, 0.85);
  for (let x = r.x0 + 60; x < r.x1; x += 300) { const p = rrect(x, RK.boards + 4, 200, 56, 8); edge(c, p, 2, 0.35); }
  // the ice: pale, scraped, with a centre line and a faint face-off circle, the stands reflected
  wash(c, R(r.x0, RK.boards + 96, r.x1 - r.x0, r.y1), lg(c, 0, RK.boards + 96, 0, r.y1, [[0, P.tan], [0.25, P.paper], [1, P.glow]]));
  wash(c, R(r.x0, 1460, r.x1 - r.x0, 26), rgba(P.greyD, 0.45)); c.save(); c.translate(540, 1560); c.scale(1, 0.3); c.strokeStyle = rgba(P.greyD, 0.4); c.lineWidth = 16; c.beginPath(); c.arc(0, 0, 420, 0, TAU); c.stroke(); c.restore();
  const sr = rng(5); c.strokeStyle = 'rgba(80,80,80,0.18)'; c.lineWidth = 2; for (let k = 0; k < 60; k++) { const x = sr() * 1400 - 160, y = 1200 + sr() * 800, L = 40 + sr() * 160; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + L * 0.5, y - 10, x + L, y + (sr() - 0.5) * 20); c.stroke(); }
}
export function makeRink(k) { return layer(paintRink, k, RK.r); }

// ---------------------------------------------------------------- the steel plant at night (shot: the shift lets out)
export const PL = { ground: 1180, gate: { x: 300, w: 480 }, stacks: [[170, 90, 760], [360, 110, 900], [770, 100, 820], [930, 80, 640]], r: { x0: -200, y0: -200, x1: 1280, y1: 2120 } };
function paintPlant(c) {
  const r = PL.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, PL.ground), lg(c, 0, r.y0, 0, PL.ground, [[0, P.ink], [0.55, P.night], [1, P.greyD]]));
  const sr = rng(3); for (let k = 0; k < 70; k++) { c.fillStyle = `rgba(250,250,245,${0.3 + sr() * 0.6})`; c.beginPath(); c.arc(sr() * 1480 - 200, sr() * 500 - 150, 1 + sr() * 2.4, 0, TAU); c.fill(); }
  // furnace glow low on the horizon
  c.fillStyle = rg(c, 540, PL.ground - 200, 50, 900, [[0, P.glow, 0.5], [1, P.glow, 0]]); c.fillRect(r.x0, 0, r.x1 - r.x0, PL.ground);
  stacks(c, PL.stacks.map(([x, w, h]) => [x, w, h, PL.ground - 240]), P.ink);
  // mill sheds with rows of lit windows
  for (const [x, w, h, rf] of [[-200, 520, 360, 1], [300, 480, 280, 0], [720, 560, 400, 1]]) { const y = PL.ground - h; wash(c, R(x, y, w, h), P.tealK); if (rf) wash(c, poly([[x, y], [x + w / 2, y - 80], [x + w, y]], true, 0.3), P.tealK); for (let yy = y + 50; yy < PL.ground - 60; yy += 70) for (let xx = x + 30; xx < x + w - 40; xx += 64) { c.fillStyle = sr() > 0.25 ? rgba(P.glow, 0.75 + sr() * 0.25) : rgba(P.grey, 0.3); c.fillRect(xx, yy, 34, 40); } }
  // the gate posts and the fence (the gate leaves are drawn live)
  const G = PL.gate; for (const x of [G.x - 40, G.x + G.w]) { const p = R(x, PL.ground - 520, 40, 520); wash(c, p, P.greyD); edge(c, p, 3, 0.9); c.fillStyle = P.glow; c.beginPath(); c.arc(x + 20, PL.ground - 550, 26, 0, TAU); c.fill(); c.fillStyle = rg(c, x + 20, PL.ground - 550, 10, 180, [[0, P.glow, 0.5], [1, P.glow, 0]]); c.fillRect(x - 160, PL.ground - 730, 360, 360); }
  for (const [x0, x1] of [[r.x0, G.x - 40], [G.x + G.w + 40, r.x1]]) { for (let x = x0; x < x1; x += 34) wash(c, R(x, PL.ground - 300, 6, 300), rgba(P.grey, 0.8)); wash(c, R(x0, PL.ground - 300, x1 - x0, 8), P.grey); wash(c, R(x0, PL.ground - 150, x1 - x0, 8), P.grey); }
  // the road out of the gate, glistening
  wash(c, R(r.x0, PL.ground, r.x1 - r.x0, r.y1), lg(c, 0, PL.ground, 0, r.y1, [[0, P.greyD], [1, P.tealK]]));
  c.fillStyle = rg(c, 540, PL.ground + 120, 30, 600, [[0, P.glow, 0.35], [1, P.glow, 0]]); c.fillRect(r.x0, PL.ground, r.x1 - r.x0, 800);
  for (let k = 0; k < 6; k++) { const y = PL.ground + 60 + k * k * 30; wash(c, poly([[520 - 10 - k * 6, y], [560 + 10 + k * 6, y], [560 + 14 + k * 7, y + 30 + k * 6], [520 - 14 - k * 7, y + 30 + k * 6]], true, 0.3), rgba(P.paper, 0.5)); }
}
export function makePlant(k) { return layer(paintPlant, k, PL.r); }

// ---------------------------------------------------------------- the shop inside the old garage, from the customer side (day or night)
export const SP = { counter: 1170, front: 1480, door: { x: 40, y: 560, w: 200, h: 610 }, win: { x: 620, y: 300, w: 420, h: 560 }, peg: [300, 640], clock: [470, 400], r: { x0: -160, y0: -160, x1: 1240, y1: 2080 } };
function paintShop(c, night) {
  const r = SP.r, Wn = SP.win, D = SP.door;
  blocks(c, r.x0, r.y0, r.x1, SP.counter, lg(c, 0, r.y0, 0, SP.counter, night ? [[0, P.ink], [0.5, P.night], [1, P.greyD]] : [[0, P.grey], [0.5, P.tan], [1, P.paper]]), 9);
  wash(c, R(r.x0, 860, r.x1 - r.x0, 40), night ? P.greyD : P.kraftD); // a painted dado stripe
  // the old garage door, glazed: the street outside (live sky drawn on top at night)
  const gl = R(Wn.x, Wn.y, Wn.w, Wn.h); wash(c, gl, night ? lg(c, 0, Wn.y, 0, Wn.y + Wn.h, [[0, P.ink], [1, P.night]]) : lg(c, 0, Wn.y, 0, Wn.y + Wn.h, [[0, P.glow], [1, P.paper]]));
  c.save(); c.clip(gl); stacks(c, [[Wn.x + 100, 40, 300, Wn.y + Wn.h - 80], [Wn.x + 180, 50, 380, Wn.y + Wn.h - 80], [Wn.x + 340, 40, 260, Wn.y + Wn.h - 80]], night ? P.ink : rgba(P.grey, 0.6)); wash(c, R(Wn.x, Wn.y + Wn.h - 90, Wn.w, 90), night ? P.tealK : rgba(P.grey, 0.5));
  if (night) { c.fillStyle = rg(c, Wn.x + 220, Wn.y + Wn.h - 90, 10, 300, [[0, P.glow, 0.55], [1, P.glow, 0]]); c.fillRect(Wn.x, Wn.y, Wn.w, Wn.h); }
  c.restore();
  for (let k = 1; k < 4; k++) wash(c, R(Wn.x, Wn.y + k * Wn.h / 4 - 6, Wn.w, 12), P.woodD); for (let k = 1; k < 3; k++) wash(c, R(Wn.x + k * Wn.w / 3 - 6, Wn.y, 12, Wn.h), P.woodD);
  edge(c, gl, 4, 0.9); wash(c, R(Wn.x - 20, Wn.y + Wn.h, Wn.w + 40, 26), P.wood);
  // the kitchen door (its swinging leaf is drawn live) and the hat peg beside it
  wash(c, R(D.x, D.y, D.w, D.h), P.ink); const df = R(D.x - 18, D.y - 18, D.w + 36, D.h + 18); edge(c, df, 6, 0.9);
  wash(c, R(SP.peg[0] - 40, SP.peg[1] - 10, 80, 20), P.woodD); edge(c, R(SP.peg[0] - 40, SP.peg[1] - 10, 80, 20), 2, 0.8); for (const dx of [-22, 22]) { c.fillStyle = P.woodD; c.beginPath(); c.arc(SP.peg[0] + dx, SP.peg[1] + 18, 9, 0, TAU); c.fill(); }
  // shelves of doughnuts and mugs where the tool board used to be
  for (const [y, n] of [[700, 0], [800, 1]]) { wash(c, R(280, y, 300, 14), P.woodD); edge(c, R(280, y, 300, 14), 2, 0.7); for (let k = 0; k < 5; k++) { const x = 312 + k * 58; if (n) { const m = rrect(x - 18, y - 46, 36, 46, 5); wash(c, m, P.paper); edge(c, m, 2, 0.8); } else { c.fillStyle = P.kraft; c.beginPath(); c.ellipse(x, y - 18, 26, 18, 0, 0, TAU); c.fill(); c.fillStyle = night ? P.night : P.tan; c.beginPath(); c.ellipse(x, y - 20, 9, 6, 0, 0, TAU); c.fill(); edge(c, ell(x, y - 18, 26, 18), 1.6, 0.7); } } }
  // the counter: a long top and a panelled front (fills the frame below the action, the caption band included)
  wash(c, R(r.x0, SP.counter - 10, r.x1 - r.x0, 50), lg(c, 0, SP.counter - 10, 0, SP.counter + 40, [[0, P.glow], [1, P.tan]])); edge(c, seg(r.x0, SP.counter - 10, r.x1, SP.counter - 10), 3, 0.9); edge(c, seg(r.x0, SP.counter + 40, r.x1, SP.counter + 40), 3, 0.9);
  wash(c, R(r.x0, SP.counter + 40, r.x1 - r.x0, SP.front - SP.counter), lg(c, 0, SP.counter, 0, SP.front, [[0, P.wood], [1, P.woodD]]));
  for (let x = r.x0 + 20; x < r.x1; x += 180) { const pn = rrect(x, SP.counter + 80, 150, SP.front - SP.counter - 120, 10); edge(c, pn, 2.4, 0.6); c.fillStyle = 'rgba(255,255,255,0.06)'; c.fill(pn); }
  wash(c, R(r.x0, SP.front, r.x1 - r.x0, 30), P.ink);
  tiles(c, r.x0, SP.front + 30, r.x1, r.y1, 540, 700, 7, 4);
  if (night) { c.fillStyle = 'rgba(0,0,0,0.25)'; c.fillRect(r.x0, r.y0, r.x1 - r.x0, r.y1 - r.y0); }
}
export function makeShop(k, night) { return layer((c) => paintShop(c, night), k, SP.r); }

// ---------------------------------------------------------------- the map (store by store)
export const MP = { r: { x0: -400, y0: -400, x1: 1480, y1: 2320 }, ham: [700, 900] };
function paintMap(c) {
  const r = MP.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, r.y1 - r.y0), lg(c, 0, r.y0, 0, r.y1, [[0, P.tan], [0.5, P.paper], [1, P.tan]]));
  // water hatching at both sides and below
  const sea = (y) => { for (let x = r.x0; x < r.x1; x += 60) edge(c, qcurve(x, y, x + 15, y - 10, x + 30, y), 2, 0.35); };
  for (let y = r.y0; y < r.y1; y += 46) sea(y);
  // a broad generic land mass: an irregular coast drawn once (stylised, not traced from any real map)
  const rr = rng(77); const pts = []; const N = 46; for (let k = 0; k < N; k++) { const a = k / N * TAU; const rx = 700 + 90 * Math.sin(a * 3 + 1) + 60 * (rr() - 0.5), ry = 1060 + 120 * Math.sin(a * 2 + 2) + 80 * (rr() - 0.5); pts.push([540 + Math.cos(a) * rx, 980 + Math.sin(a) * ry]); }
  const land = spline(pts, true, 0); c.save(); c.shadowColor = 'rgba(0,0,0,0.25)'; c.shadowBlur = 30; wash(c, land, P.paper); c.restore(); edge(c, land, 4, 0.85);
  c.save(); c.clip(land); for (let k = 1; k < 4; k++) { c.strokeStyle = `rgba(30,30,30,${0.18 - k * 0.04})`; c.lineWidth = 3; c.setLineDash([12, 10]); c.stroke(land); } c.setLineDash([]);
  // lakes near Hamilton, mountains in the west, forest marks
  for (const [x, y, rx, ry, a] of [[820, 980, 140, 50, -0.3], [600, 1010, 90, 36, 0.2], [930, 870, 80, 34, 0.5], [420, 820, 70, 28, -0.2]]) { c.save(); c.translate(x, y); c.rotate(a); const lk = ell(0, 0, rx, ry); wash(c, lk, P.tan); edge(c, lk, 2.6, 0.7); c.restore(); }
  for (let k = 0; k < 14; k++) { const x = -60 + (k % 4) * 70 + rr() * 30, y = 400 + Math.floor(k / 4) * 220 + rr() * 60; wash(c, poly([[x - 40, y + 30], [x, y - 40], [x + 40, y + 30]], true, 0.6), rgba(P.greyD, 0.35)); edge(c, poly([[x - 40, y + 30], [x, y - 40], [x + 40, y + 30]], false, 0.6), 2, 0.6); }
  for (let k = 0; k < 60; k++) { const x = 100 + rr() * 900, y = 200 + rr() * 1500; if (Math.hypot(x - MP.ham[0], y - MP.ham[1]) < 220) continue; edge(c, qcurve(x - 10, y + 8, x, y - 14, x + 10, y + 8), 2, 0.45); }
  c.restore();
  // a compass rose, the paper's folds
  c.save(); c.translate(930, 1640); edge(c, ell(0, 0, 70, 70), 2, 0.6); for (let k = 0; k < 4; k++) { c.rotate(Math.PI / 2); wash(c, poly([[0, -90], [14, 0], [-14, 0]], true, 0.2), rgba(P.greyD, 0.6)); } c.restore();
  for (const x of [180, 540, 900]) { c.fillStyle = lg(c, x - 20, 0, x + 20, 0, [[0, P.ink, 0], [0.5, P.ink, 0.12], [1, P.ink, 0]]); c.fillRect(x - 20, r.y0, 40, r.y1 - r.y0); }
  for (const y of [640, 1280]) { c.fillStyle = lg(c, 0, y - 20, 0, y + 20, [[0, P.ink, 0], [0.5, P.ink, 0.1], [1, P.ink, 0]]); c.fillRect(r.x0, y - 20, r.x1 - r.x0, 40); }
}
export function makeMap(k) { return layer(paintMap, k, MP.r); }

// ---------------------------------------------------------------- the call: top, a worker at a street phone after his shift; bottom, the dark shop
export const CL = { mid: 790, wall: 600, r: { x0: -120, y0: -120, x1: 1200, y1: 2040 } };
function paintCall(c) {
  const r = CL.r;
  // top panel: night, the mill glow, a brick wall with a lamp
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, CL.mid + 120), lg(c, 0, r.y0, 0, CL.mid, [[0, P.ink], [1, P.night]]));
  stacks(c, [[620, 60, 400, 520], [760, 70, 470, 520], [930, 50, 340, 520]], P.ink); c.fillStyle = rg(c, 800, 520, 20, 360, [[0, P.glow, 0.35], [1, P.glow, 0]]); c.fillRect(400, 100, 800, 500);
  bricks(c, r.x0, 230, 540, CL.mid, lg(c, 0, 230, 0, CL.mid, [[0, P.greyD], [1, P.wood]]), 17);
  wash(c, R(r.x0, CL.mid - 60, r.x1 - r.x0, 60), P.greyD);
  // bottom panel: the shop after hours, dark, a slice of moonlight
  wash(c, R(r.x0, CL.mid, r.x1 - r.x0, r.y1 - CL.mid), lg(c, 0, CL.mid, 0, r.y1, [[0, P.night], [1, P.ink]]));
  blocks(c, r.x0, CL.mid + 20, r.x1, 1190, lg(c, 0, CL.mid, 0, 1190, [[0, P.tealK], [1, P.night]]), 21);
  c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = 'rgba(200,200,205,0.18)'; c.beginPath(); c.moveTo(700, CL.mid + 20); c.lineTo(980, CL.mid + 20); c.lineTo(760, 1900); c.lineTo(300, 1900); c.closePath(); c.fill(); c.restore();
  wash(c, R(r.x0, 1190, r.x1 - r.x0, 40), lg(c, 0, 1190, 0, 1230, [[0, P.grey], [1, P.greyD]])); wash(c, R(r.x0, 1230, r.x1 - r.x0, r.y1), lg(c, 0, 1230, 0, r.y1, [[0, P.woodD], [1, P.ink]]));
  for (let x = r.x0 + 20; x < r.x1; x += 180) edge(c, rrect(x, 1270, 150, 220, 10), 2, 0.4);
  // the divider: a black bar with a fine white rule, like a split-screen matte
  wash(c, R(r.x0, CL.mid - 8, r.x1 - r.x0, 28), P.ink); wash(c, R(r.x0, CL.mid + 4, r.x1 - r.x0, 3), rgba(P.glow, 0.7));
}
export function makeCall(k) { return layer(paintCall, k, CL.r); }

// ---------------------------------------------------------------- a small trades office (the Busier beat): desk, window, a van outside
export const DK = { desk: 1110, win: { x: 520, y: 300, w: 420, h: 440 }, r: { x0: -120, y0: -120, x1: 1200, y1: 2040 } };
function paintDesk(c) {
  const r = DK.r, Wn = DK.win;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, DK.desk), lg(c, 0, r.y0, 0, DK.desk, [[0, P.greyD], [1, P.tan]]));
  for (let x = r.x0; x < r.x1; x += 60) wash(c, R(x, r.y0, 4, DK.desk - r.y0), 'rgba(0,0,0,0.06)'); // striped wallpaper
  wash(c, R(r.x0, 820, r.x1 - r.x0, 300), P.kraftD); for (let x = r.x0; x < r.x1; x += 70) edge(c, seg(x, 820, x, 1110), 2, 0.4); edge(c, seg(r.x0, 820, r.x1, 820), 3, 0.8);
  // the window frame (sky and street drawn live), the van parked outside is in the live layer too
  const fr = rrect(Wn.x - 22, Wn.y - 22, Wn.w + 44, Wn.h + 44, 8); wash(c, fr, P.woodD); edge(c, fr, 3, 0.85); wash(c, R(Wn.x - 40, Wn.y + Wn.h + 20, Wn.w + 80, 26), P.wood);
  // a pipe wrench and a coil of pipe on the wall: a plumber's office
  wash(c, poly([[150, 420], [175, 420], [175, 700], [150, 700]], true, 0.5), P.greyD); wash(c, poly([[130, 400], [210, 390], [215, 440], [130, 446]], true, 0.5), P.greyD); edge(c, R(150, 420, 25, 280), 2, 0.7);
  c.save(); c.strokeStyle = P.greyD; c.lineWidth = 14; for (let k = 0; k < 3; k++) { c.beginPath(); c.ellipse(320, 560 + k * 10, 70, 60, 0, 0, TAU); c.stroke(); } c.restore();
  // the desk top
  wash(c, R(r.x0, DK.desk, r.x1 - r.x0, 70), lg(c, 0, DK.desk, 0, DK.desk + 70, [[0, P.wood], [1, P.woodD]])); edge(c, seg(r.x0, DK.desk, r.x1, DK.desk), 3, 0.85);
  wash(c, R(r.x0, DK.desk + 70, r.x1 - r.x0, r.y1), lg(c, 0, DK.desk + 70, 0, r.y1, [[0, P.woodD], [1, P.ink]])); for (let x = r.x0 + 40; x < r.x1; x += 300) edge(c, rrect(x, DK.desk + 140, 240, 300, 12), 2.4, 0.5);
}
export function makeDesk(k) { return layer(paintDesk, k, DK.r); }
