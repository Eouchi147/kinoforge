// sets.js: the painted backgrounds, made once and cached, in colour washes with watercolour blotches and paper tooth
// (helpers copied from stories/dollar-shave/video/sets.js; every set below is new for this story). The film tints each
// set in its own dye bath later (scene.js), so the paintings are judged by their values. The parts that move (the
// telephone, the calls, lamps, the sky in the window, the ribbon) are drawn live by scene.js.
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

function layer(fn, k, r, opaque = true, holes = []) {
  const w = Math.ceil((r.x1 - r.x0) * k), h = Math.ceil((r.y1 - r.y0) * k); const cv = new OffscreenCanvas(w, h), c = cv.getContext('2d');
  c.setTransform(k, 0, 0, k, -r.x0 * k, -r.y0 * k); S.boil = 1.0; S.n = 0; fn(c);
  if (opaque) watercolour(c, w, h);
  c.setTransform(k, 0, 0, k, -r.x0 * k, -r.y0 * k); for (const [x, y, hw, hh] of holes) c.clearRect(x, y, hw, hh); // windows the live sky shows through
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


// ---------------------------------------------------------------- shared painted pieces for this story
const RG = { x0: -140, y0: -170, x1: 1220, y1: 2080 };
function pole(c, x, yTop, yBot, arms, w = 26) { // a telephone pole with crossarms and glass insulators
  const p = R(x - w / 2, yTop, w, yBot - yTop); wash(c, p, lg(c, x - w / 2, 0, x + w / 2, 0, [[0, P.woodD], [0.4, P.wood], [1, P.woodD]])); edge(c, p, 2.4, 0.8);
  arms.forEach(([y, half]) => { const a = R(x - half, y, half * 2, 16); wash(c, a, P.woodD); edge(c, a, 2, 0.8); for (let k = -half + 14; k <= half - 14; k += 34) { wash(c, ell(k + x, y - 8, 7, 10), rgba(P.sage, 0.95)); edge(c, ell(k + x, y - 8, 7, 10), 1.4, 0.7); } });
}
function sagWire(c, a, b, sag, w = 2.4, al = 0.85) { const p = new Path2D(); p.moveTo(a[0], a[1]); p.quadraticCurveTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag, b[0], b[1]); c.save(); c.strokeStyle = `rgba(27,19,15,${al})`; c.lineWidth = w; c.lineCap = 'round'; c.stroke(p); c.restore(); }
function drape(c, x0, x1, y0, y1, col, colD, n, tie = 0.55, side = -1) { // a velvet drape gathered by a tie-back
  const w = (x1 - x0) / n, ty = lerp(y0, y1, tie);
  for (let i = 0; i < n; i++) { const xa = x0 + i * w; const pull = side * (x1 - x0) * 0.35 * (side < 0 ? (i + 1) / n : 1 - i / n); const g = c.createLinearGradient(xa, 0, xa + w, 0); g.addColorStop(0, colD); g.addColorStop(0.4, col); g.addColorStop(0.65, col); g.addColorStop(1, colD); c.fillStyle = g;
    c.beginPath(); c.moveTo(xa, y0); c.lineTo(xa + w, y0); c.quadraticCurveTo(xa + w + pull * 0.6, ty - 80, xa + w + pull * 0.4 * 0.9, ty); c.quadraticCurveTo(xa + w + pull * 0.2, y1 - 120, xa + w + 10, y1); c.lineTo(xa - 10, y1); c.quadraticCurveTo(xa + pull * 0.2, y1 - 120, xa + pull * 0.4 * 0.9, ty); c.quadraticCurveTo(xa + pull * 0.6, ty - 80, xa, y0); c.fill(); }
  const tx = side < 0 ? x1 - (x1 - x0) * 0.25 : x0 + (x1 - x0) * 0.25; wash(c, ell(tx, ty, 26, 12), P.gold); edge(c, ell(tx, ty, 26, 12), 2, 0.7);
}
function lily(c, x, y, s = 1) { // a vase of white lilies (tasteful, the trade's flower)
  c.save(); c.translate(x, y); c.scale(s, s);
  const v = poly([[-40, 0], [40, 0], [56, -150], [30, -230], [-30, -230], [-56, -150]], true, 0.5); wash(c, v, lg(c, -56, 0, 56, 0, [[0, P.tealD], [0.4, P.teal], [1, P.tealD]])); edge(c, v, 2.4, 0.8);
  for (let k = 0; k < 7; k++) { const a = -Math.PI / 2 + (k - 3) * 0.28; const L = 260 + (k % 3) * 60; const ex = Math.cos(a) * L, ey = -230 + Math.sin(a) * L; edge(c, qcurve(0, -230, ex * 0.4, ey * 0.5 - 60, ex, ey), 4, 0.7);
    c.fillStyle = rgba(P.sage, 0.9); c.beginPath(); c.ellipse(ex * 0.6, -230 + (ey + 230) * 0.6, 12, 40, a + 1.2, 0, TAU); c.fill();
    for (let j = 0; j < 5; j++) { const pa = a + (j - 2) * 0.45; const p = poly([[ex, ey], [ex + Math.cos(pa - 0.2) * 40, ey + Math.sin(pa - 0.2) * 40], [ex + Math.cos(pa) * 64, ey + Math.sin(pa) * 64], [ex + Math.cos(pa + 0.2) * 40, ey + Math.sin(pa + 0.2) * 40]], true, 0.4); wash(c, p, '#fbf4e2'); edge(c, p, 1.6, 0.6); } }
  c.restore();
}
function frameRect(c, x, y, w, h, col = P.gold, t = 18) { const o = new Path2D(); o.rect(x - t, y - t, w + 2 * t, h + 2 * t); o.rect(x, y, w, h); c.fillStyle = col; c.fill(o, 'evenodd'); edge(c, R(x - t, y - t, w + 2 * t, h + 2 * t), 2.6, 0.85); edge(c, R(x, y, w, h), 2, 0.75); edge(c, R(x - t * 0.5, y - t * 0.5, w + t, h + t), 1.4, 0.5); }
function damask(c, x0, y0, x1, y1, base, motif, step = 110) {
  wash(c, R(x0, y0, x1 - x0, y1 - y0), base);
  for (let y = y0, row = 0; y < y1; y += step, row++) for (let x = x0 + (row % 2) * step / 2; x < x1; x += step) { c.fillStyle = motif; c.beginPath(); c.moveTo(x, y - 30); c.quadraticCurveTo(x + 22, y - 6, x, y + 30); c.quadraticCurveTo(x - 22, y - 6, x, y - 30); c.fill(); c.beginPath(); c.arc(x, y - 40, 6, 0, TAU); c.fill(); c.beginPath(); c.ellipse(x - 20, y + 4, 12, 5, -0.6, 0, TAU); c.ellipse(x + 20, y + 4, 12, 5, 0.6, 0, TAU); c.fill(); }
}
function sky(c, x0, y0, x1, y1, top, bot) { wash(c, R(x0, y0, x1 - x0, y1 - y0), lg(c, 0, y0, 0, y1, [[0, top], [1, bot]])); }
function stars(c, x0, y0, x1, y1, n, seed) { const r = rng(seed); for (let k = 0; k < n; k++) { c.fillStyle = `rgba(255,246,220,${0.4 + r() * 0.6})`; c.beginPath(); c.arc(x0 + r() * (x1 - x0), y0 + r() * (y1 - y0), 1.5 + r() * 2.5, 0, TAU); c.fill(); } }
function floorboards(c, y0, y1, x0, x1, col1, col2, seed) { planks(c, 540, y0 - 700, y0, y1, x0, x1, 96, [col1, col2], seed); c.fillStyle = lg(c, 0, y0, 0, y0 + 60, [[0, P.ink, 0.5], [1, P.ink, 0]]); c.fillRect(x0, y0, x1 - x0, 60); }
function cobbles(c, y0, y1, x0, x1, seed) { wash(c, R(x0, y0, x1 - x0, y1 - y0), lg(c, 0, y0, 0, y1, [[0, P.greyD], [1, '#33302b']])); const rr = rng(seed); for (let y = y0 + 16, row = 0; y < y1; y += 40 + row * 4, row++) for (let x = x0 + (row % 2) * 30; x < x1; x += 60 + row * 2) { const p = ell(x, y, 24 + row, 13 + row * 0.6); wash(c, p, rgba(rr() > 0.5 ? P.grey : '#6d6a61', 0.85)); edge(c, p, 1.3, 0.4); } }

// ---------------------------------------------------------------- 1. the parlour inside, evening (the hook, the suspicion)
export const PA = { win: { x: 440, y: 290, w: 400, h: 390 }, rw: { x: 650, y: 448, w: 150, h: 118 }, phone: [250, 560], floor: 1300, table: { x: 800, y: 1150 }, pole: [520, 300], r: RG };
function paintParlour(c) {
  const r = PA.r, W0 = PA.win;
  damask(c, r.x0, r.y0, r.x1, 960, lg(c, 0, r.y0, 0, 960, [[0, '#4a1c16'], [1, P.brickD]]), rgba(P.ochre, 0.16));
  // the view through the window: dusk street, the near pole, the rival's lit shop across the way
  const gl = R(W0.x, W0.y, W0.w, W0.h); c.save(); c.clip(gl);
  sky(c, W0.x, W0.y, W0.x + W0.w, W0.y + W0.h, '#e9b07a', '#f6dcae');
  wash(c, R(W0.x, W0.y + 300, W0.w, 120), rgba(P.greyD, 0.9)); // the street
  // the rival's building across the street
  const rb = R(600, 380, 300, 330); wash(c, rb, lg(c, 0, 380, 0, 700, [[0, P.tan], [1, P.kraftD]])); edge(c, rb, 2, 0.6);
  wash(c, R(590, 370, 320, 22), P.woodD);
  const aw = poly([[PA.rw.x - 20, PA.rw.y - 6], [PA.rw.x + PA.rw.w + 20, PA.rw.y - 6], [PA.rw.x + PA.rw.w + 4, PA.rw.y - 46], [PA.rw.x + 4, PA.rw.y - 46]], true, 0.4); wash(c, aw, P.ochre); c.save(); c.clip(aw); for (let x = PA.rw.x - 20; x < PA.rw.x + PA.rw.w + 20; x += 30) { c.fillStyle = P.brick; c.fillRect(x, PA.rw.y - 50, 15, 50); } c.restore(); edge(c, aw, 2, 0.7);
  wash(c, R(PA.rw.x, PA.rw.y, PA.rw.w, PA.rw.h), rg(c, PA.rw.x + PA.rw.w / 2, PA.rw.y + PA.rw.h / 2, 10, 120, [[0, '#fff1c4'], [1, '#f0b860']])); edge(c, R(PA.rw.x, PA.rw.y, PA.rw.w, PA.rw.h), 2.4, 0.8);
  wash(c, R(820, 590, 60, 110), P.woodD);
  // the near pole and its wires
  pole(c, PA.pole[0], 250, 760, [[PA.pole[1], 70]], 20);
  sagWire(c, [W0.x - 10, 330], [PA.pole[0] - 50, PA.pole[1] - 8], 14); sagWire(c, [PA.pole[0] + 50, PA.pole[1] - 8], [W0.x + W0.w + 20, 280], 20);
  sagWire(c, [PA.pole[0] + 16, PA.pole[1] - 8], [PA.rw.x + 30, 392], 28);
  c.restore();
  // window frame, mullions, sill
  frameRect(c, W0.x, W0.y, W0.w, W0.h, P.woodD, 20);
  wash(c, R(W0.x + W0.w / 2 - 6, W0.y, 12, W0.h), P.woodD); wash(c, R(W0.x, W0.y + W0.h * 0.42 - 6, W0.w, 12), P.woodD);
  c.save(); c.clip(gl); c.fillStyle = 'rgba(255,255,255,0.18)'; c.beginPath(); c.moveTo(W0.x + 40, W0.y); c.lineTo(W0.x + 110, W0.y); c.lineTo(W0.x + 10, W0.y + W0.h); c.lineTo(W0.x - 60, W0.y + W0.h); c.fill(); c.restore();
  wash(c, R(W0.x - 40, W0.y + W0.h + 10, W0.w + 80, 26), P.wood); edge(c, R(W0.x - 40, W0.y + W0.h + 10, W0.w + 80, 26), 2, 0.8);
  drape(c, W0.x - 120, W0.x + 30, 240, 820, P.brick, '#4a1c16', 4, 0.58, -1);
  drape(c, W0.x + W0.w - 30, W0.x + W0.w + 120, 240, 820, P.brick, '#4a1c16', 4, 0.58, 1);
  wash(c, R(W0.x - 140, 226, W0.w + 280, 40), P.woodD); edge(c, R(W0.x - 140, 226, W0.w + 280, 40), 2, 0.8);
  for (let x = W0.x - 140; x < W0.x + W0.w + 140; x += 18) wash(c, R(x, 266, 9, 22), P.gold);
  // picture rail, and the telephone wire on porcelain knobs from the window to the telephone
  wash(c, R(r.x0, 196, r.x1 - r.x0, 14), P.wood);
  const run = [[W0.x - 24, 330], [W0.x - 24, 214], [PA.phone[0], 214], [PA.phone[0], PA.phone[1] - 24]];
  c.save(); c.strokeStyle = 'rgba(27,19,15,0.9)'; c.lineWidth = 3; c.beginPath(); run.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.stroke(); c.restore();
  for (const [x, y] of run.slice(1, 3)) { wash(c, ell(x, y, 9, 9), P.cream); edge(c, ell(x, y, 9, 9), 1.4, 0.7); }
  // a framed landscape (no words)
  frameRect(c, 90, 700, 120, 150, P.gold, 14); wash(c, R(90, 700, 120, 150), lg(c, 0, 700, 0, 850, [[0, '#f1dcae'], [1, P.sage]])); wash(c, ell(150, 840, 80, 30), rgba(P.teal, 0.7));
  // the gas sconce (the flame glow is live)
  wash(c, R(392, 600, 10, 60), P.gold); wash(c, poly([[372, 600], [422, 600], [432, 560], [362, 560]], true, 0.3), rgba(P.ochreL, 0.95)); edge(c, poly([[372, 600], [422, 600], [432, 560], [362, 560]], true, 0.3), 2, 0.7);
  // wainscot and dado
  wash(c, R(r.x0, 940, r.x1 - r.x0, PA.floor - 940), P.woodD); for (let x = r.x0; x < r.x1; x += 140) { const p = rrect(x + 16, 980, 108, PA.floor - 1020, 8); wash(c, p, P.wood); edge(c, p, 2, 0.6); }
  wash(c, R(r.x0, 928, r.x1 - r.x0, 20), P.gold); edge(c, R(r.x0, 928, r.x1 - r.x0, 20), 2, 0.7);
  // the carpet
  wash(c, R(r.x0, PA.floor, r.x1 - r.x0, r.y1 - PA.floor), lg(c, 0, PA.floor, 0, r.y1, [[0, '#5a2018'], [1, P.brick]]));
  for (let y = PA.floor + 40, row = 0; y < r.y1; y += 50 + row * 10, row++) for (let x = r.x0 + (row % 2) * 60; x < r.x1; x += 120) { c.fillStyle = rgba(P.ochre, 0.22); c.beginPath(); c.moveTo(x, y - 14 - row); c.lineTo(x + 26 + row * 2, y); c.lineTo(x, y + 14 + row); c.lineTo(x - 26 - row * 2, y); c.fill(); }
  c.fillStyle = lg(c, 0, PA.floor, 0, PA.floor + 70, [[0, P.ink, 0.55], [1, P.ink, 0]]); c.fillRect(r.x0, PA.floor, r.x1 - r.x0, 70);
  // lilies on a plinth at the right edge
  const pl = R(940, 1040, 180, 270); wash(c, pl, P.woodD); edge(c, pl, 2, 0.8); lily(c, 1030, 1040, 0.9);
}
export function makeParlour(k) { return layer(paintParlour, k, PA.r); }

// ---------------------------------------------------------------- 2. the parlour from the street, day (Kansas City)
export const KC = { sign: { x: 160, y: 300, w: 640, h: 130 }, plate: { x: 300, y: 470, w: 360, h: 86 }, door: { x: 560, y: 640, w: 200, h: 560 }, walk: 1250, r: RG };
function paintKC(c) {
  const r = KC.r;
  sky(c, r.x0, r.y0, r.x1, 700, '#e9d3a6', '#f7ecd2');
  for (const [x, w, h] of [[-80, 200, 520], [900, 260, 600]]) wash(c, R(x, 700 - h + 200, w, h), rgba(P.sage, 0.7));
  // the forest of wires from the big pole (right) sweeping off to the left
  pole(c, 960, -80, KC.walk + 20, [[40, 150], [110, 150], [180, 150], [250, 130]], 30);
  for (let a = 0; a < 4; a++) for (let k = 0; k < 7; k++) { const y = 32 + a * 70; sagWire(c, [r.x0, y + k * 9 - 40 + a * 10], [960 - 136 + k * 40, y], 30 + k * 4, 1.8, 0.7); }
  // the facade: dark painted stone, a cornice, pilasters
  const fa = R(60, 230, 880, KC.walk - 230); wash(c, fa, lg(c, 0, 230, 0, KC.walk, [[0, '#3c3a36'], [1, '#2b2926']])); edge(c, fa, 3, 0.85);
  for (let y = 300; y < KC.walk; y += 60) { c.fillStyle = 'rgba(255,255,255,0.04)'; c.fillRect(60, y, 880, 2); }
  wash(c, R(40, 200, 920, 40), P.greyD); for (let x = 50; x < 950; x += 40) wash(c, R(x, 240, 20, 16), P.grey);
  for (const x of [60, 500, 900]) { wash(c, R(x, 460, 40, KC.walk - 460), '#45423d'); edge(c, R(x, 460, 40, KC.walk - 460), 1.6, 0.6); }
  // the signboard (black with a gilt border; the name is set live) and the small plate under it
  const S0 = KC.sign; wash(c, R(S0.x, S0.y, S0.w, S0.h), '#17120f'); c.strokeStyle = P.gold; c.lineWidth = 6; c.strokeRect(S0.x + 12, S0.y + 12, S0.w - 24, S0.h - 24); edge(c, R(S0.x, S0.y, S0.w, S0.h), 3, 0.9);
  const PL = KC.plate; wash(c, R(PL.x, PL.y, PL.w, PL.h), P.cream); c.strokeStyle = P.woodD; c.lineWidth = 4; c.strokeRect(PL.x + 8, PL.y + 8, PL.w - 16, PL.h - 16); edge(c, R(PL.x, PL.y, PL.w, PL.h), 2.6, 0.9);
  for (const x of [PL.x + 40, PL.x + PL.w - 40]) edge(c, seg(x, S0.y + S0.h, x, PL.y), 3, 0.9);
  // the big window: drapes, a vase of lilies, a black ribbon of crepe on top
  const wn = R(110, 620, 360, 520); wash(c, wn, lg(c, 0, 620, 0, 1140, [[0, '#5b4a3c'], [1, '#2c231d']])); c.save(); c.clip(wn); lily(c, 290, 1140, 0.95); c.fillStyle = 'rgba(255,255,255,0.16)'; c.beginPath(); c.moveTo(150, 620); c.lineTo(230, 620); c.lineTo(130, 1140); c.lineTo(50, 1140); c.fill(); c.restore();
  drape(c, 110, 200, 620, 1140, P.brickD, '#2a0f0b', 3, 0.5, -1); drape(c, 380, 470, 620, 1140, P.brickD, '#2a0f0b', 3, 0.5, 1);
  frameRect(c, 110, 620, 360, 520, P.woodD, 16); wash(c, R(90, 1140, 400, 30), P.greyD);
  // the door recess (the door stands open; the dark hall inside) and a laurel wreath on the open leaf
  const D = KC.door; wash(c, R(D.x - 18, D.y - 18, D.w + 36, D.h + 18), '#1d1916'); wash(c, R(D.x, D.y, D.w, D.h), lg(c, 0, D.y, 0, D.y + D.h, [[0, '#2c2016'], [1, '#463424']]));
  const leaf = poly([[D.x + D.w, D.y], [D.x + D.w + 70, D.y + 24], [D.x + D.w + 70, D.y + D.h - 6], [D.x + D.w, D.y + D.h]], true, 0.3); wash(c, leaf, '#3a2a1f'); edge(c, leaf, 2.4, 0.85);
  for (let k = 0; k < 18; k++) { const a = k / 18 * TAU; c.fillStyle = rgba(k % 2 ? P.sage : P.teal, 0.95); c.beginPath(); c.ellipse(D.x + D.w + 36 + Math.cos(a) * 26, D.y + 210 + Math.sin(a) * 34, 7, 13, a, 0, TAU); c.fill(); }
  // gas street lamp at the left edge
  wash(c, R(10, 560, 18, KC.walk - 560), P.ink); const lp = poly([[-12, 560], [50, 560], [62, 470], [-24, 470]], true, 0.4); wash(c, lp, P.ochreL); edge(c, lp, 2.4, 0.8);
  // the sidewalk and the street
  wash(c, R(r.x0, KC.walk, r.x1 - r.x0, 190), lg(c, 0, KC.walk, 0, KC.walk + 190, [[0, P.tan], [1, P.kraft]])); for (let x = r.x0; x < r.x1; x += 60) edge(c, seg(x, KC.walk, x - 20, KC.walk + 190), 1.2, 0.35);
  wash(c, R(r.x0, KC.walk + 190, r.x1 - r.x0, 30), P.woodD);
  wash(c, R(r.x0, KC.walk + 220, r.x1 - r.x0, r.y1 - KC.walk - 220), lg(c, 0, KC.walk + 220, 0, r.y1, [[0, P.kraftD], [1, '#5e4024']]));
  for (const y of [KC.walk + 360, KC.walk + 520]) { edge(c, qcurve(r.x0, y, 540, y + 20, r.x1, y - 10), 3, 0.35); }
}
export function makeKC(k) { return layer(paintKC, k, KC.r); }

// ---------------------------------------------------------------- 3. the exchange: the switchboard room (beat 2, the plug close-up)
export const EX = { board: { x0: 330, x1: 1100, y0: 270, y1: 1180 }, jacks: { x0: 432, y0: 420, dx: 92, dy: 104, cols: 7, rows: 6 }, shelf: 1110, floor: 1440, r: RG };
export function jackAt(col, row) { const J = EX.jacks; return [J.x0 + col * J.dx, J.y0 + row * J.dy]; }
function paintExchange(c) {
  const r = EX.r, B = EX.board;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, EX.floor - r.y0), lg(c, 0, r.y0, 0, EX.floor, [[0, '#d9c49a'], [1, '#b89a6a']]));
  // tall arched windows high on the back wall
  for (const x of [-40, 150]) { const p = new Path2D(); p.moveTo(x, 640); p.lineTo(x, 260); p.arc(x + 70, 260, 70, Math.PI, 0); p.lineTo(x + 140, 640); p.closePath(); wash(c, p, lg(c, 0, 190, 0, 640, [[0, '#fbf3dc'], [1, '#efd9a6']])); edge(c, p, 2.6, 0.8); wash(c, R(x + 66, 190, 8, 450), P.woodD); wash(c, R(x, 420, 140, 8), P.woodD); }
  // the boards running back along the left wall, with the backs of other operators
  for (let k = 0; k < 3; k++) { const x = -60 + k * 130, top = 700 + k * 10; const b = R(x, top, 120, EX.floor - top - 120); wash(c, b, P.woodD); edge(c, b, 2, 0.7); for (let j = 0; j < 4; j++) for (let i = 0; i < 3; i++) wash(c, ell(x + 24 + i * 36, top + 40 + j * 40, 5, 5), P.gold); }
  for (let k = 0; k < 2; k++) { const x = 10 + k * 150, y = 1110; wash(c, ell(x, y - 140, 34, 30), INK); wash(c, ell(x, y - 196, 22, 16), INK); wash(c, poly([[x - 50, y], [x + 50, y], [x + 40, y - 110], [x - 40, y - 110]], true, 0.5), rgba(P.cream, 0.95)); edge(c, poly([[x - 50, y], [x + 50, y], [x + 40, y - 110], [x - 40, y - 110]], true, 0.5), 2, 0.6); wash(c, poly([[x - 60, y + 260], [x + 60, y + 260], [x + 50, y], [x - 50, y]], true, 0.5), P.tealD); }
  // the board: a tall oak cabinet; the jack field is inset; a shelf of plugs and keys below
  const cab = R(B.x0, B.y0, B.x1 - B.x0, EX.floor - B.y0); wash(c, cab, lg(c, B.x0, 0, B.x1, 0, [[0, P.wood], [1, P.woodD]])); edge(c, cab, 3, 0.9);
  wash(c, R(B.x0 - 20, B.y0 - 30, B.x1 - B.x0 + 40, 40), P.woodD); edge(c, R(B.x0 - 20, B.y0 - 30, B.x1 - B.x0 + 40, 40), 2.4, 0.85);
  const fld = R(B.x0 + 40, B.y0 + 40, B.x1 - B.x0 - 80, 840); wash(c, fld, '#2e1d12'); edge(c, fld, 2.6, 0.9);
  for (let j = 0; j < 7; j++) { c.fillStyle = 'rgba(255,230,180,0.06)'; c.fillRect(B.x0 + 40, B.y0 + 70 + j * EX.jacks.dy, B.x1 - B.x0 - 80, 3); }
  const sh = poly([[B.x0 - 30, EX.shelf], [B.x1 + 30, EX.shelf], [B.x1 + 10, EX.shelf - 40], [B.x0 - 10, EX.shelf - 40]], true, 0.3); wash(c, sh, P.wood); edge(c, sh, 2.6, 0.9);
  wash(c, R(B.x0 - 30, EX.shelf, B.x1 - B.x0 + 60, 26), P.woodD);
  for (let i = 0; i < 9; i++) { const x = B.x0 + 40 + i * 76; wash(c, ell(x, EX.shelf - 20, 9, 5), INK); wash(c, R(x - 3, EX.shelf - 64, 6, 44), P.gold); wash(c, rrect(x - 8, EX.shelf - 84, 16, 22, 4), INK); }
  for (let i = 0; i < 8; i++) { const x = B.x0 + 80 + i * 76; wash(c, rrect(x - 10, EX.shelf - 34, 20, 12, 4), P.cream); }
  for (let i = 0; i < 4; i++) { const p = rrect(B.x0 + 40 + i * 180, EX.shelf + 60, 160, 240, 8); wash(c, p, P.wood); edge(c, p, 2, 0.6); }
  // floor
  floorboards(c, EX.floor, r.y1, r.x0, r.x1, P.kraftD, P.woodD, 41);
}
export function makeExchange(k) { return layer(paintExchange, k, EX.r); }

// ---------------------------------------------------------------- 4. two parlours side by side at night, one pole between (the calls go next door)
export const RW = { pole: [540, 236], left: [330, 610], right: [760, 610], from: [-80, 110], walk: 1260, doorL: { x: 160, y: 860, w: 180, h: 400 }, doorR: { x: 720, y: 860, w: 180, h: 400 }, lwin: { x: 120, y: 520, w: 280, h: 230 }, rwin: { x: 680, y: 520, w: 280, h: 230 }, r: RG };
function paintRow(c) {
  const r = RW.r;
  sky(c, r.x0, r.y0, r.x1, 900, '#141c34', '#2c3550'); stars(c, r.x0, r.y0, r.x1, 420, 70, 5);
  wash(c, ell(880, 150, 54, 54), '#f2ead0'); wash(c, ell(902, 138, 50, 50), '#1c2440');
  // the left parlour (the undertaker's): sober stone, dark windows, a top hat emblem on its board
  const L0 = R(-80, 380, 610, RW.walk - 380); wash(c, L0, lg(c, 0, 380, 0, RW.walk, [[0, '#3a3834'], [1, '#262420']])); edge(c, L0, 3, 0.85);
  wash(c, R(-90, 360, 630, 30), P.greyD);
  wash(c, R(110, 410, 300, 70), '#141110'); c.strokeStyle = P.gold; c.lineWidth = 4; c.strokeRect(118, 418, 284, 54);
  c.save(); c.translate(260, 466); c.scale(0.26, 0.26); wash(c, ell(0, 4, 92, 18), P.gold); wash(c, poly([[-56, 4], [-60, -180], [60, -180], [56, 4]], true, 0.6), P.gold); c.restore();
  const lw = RW.lwin; wash(c, R(lw.x, lw.y, lw.w, lw.h), '#1b1a22'); frameRect(c, lw.x, lw.y, lw.w, lw.h, '#4a4640', 12); c.save(); c.beginPath(); c.rect(lw.x, lw.y, lw.w, lw.h); c.clip(); lily(c, 260, lw.y + lw.h, 0.55); c.restore();
  const dl = RW.doorL; wash(c, R(dl.x - 14, dl.y - 14, dl.w + 28, dl.h + 14), '#1b1714'); wash(c, R(dl.x, dl.y, dl.w, dl.h), '#2a221c');
  // the right parlour (the rival's): gaudy stripes, an awning, lit windows, a bowler emblem
  const R0 = R(550, 380, 620, RW.walk - 380); wash(c, R0, lg(c, 0, 380, 0, RW.walk, [[0, P.kraft], [1, P.kraftD]])); edge(c, R0, 3, 0.85);
  for (let x = 560; x < 1170; x += 46) { c.fillStyle = 'rgba(110,42,32,0.18)'; c.fillRect(x, 380, 18, RW.walk - 380); }
  wash(c, R(540, 360, 640, 30), P.brickD);
  wash(c, R(660, 410, 320, 70), P.brick); c.strokeStyle = P.ochreL; c.lineWidth = 4; c.strokeRect(668, 418, 304, 54);
  c.save(); c.translate(820, 466); c.scale(0.26, 0.26); wash(c, ell(0, 4, 110, 20), P.ochreL); wash(c, spline([[-72, 4], [-70, -60], [-38, -104], [0, -112], [38, -104], [70, -60], [72, 4]]), P.ochreL); c.restore();
  const rw = RW.rwin; wash(c, R(rw.x, rw.y, rw.w, rw.h), rg(c, rw.x + rw.w / 2, rw.y + rw.h / 2, 10, 220, [[0, '#fff2c8'], [1, '#e9a65a']])); frameRect(c, rw.x, rw.y, rw.w, rw.h, P.brickD, 12);
  const aw = poly([[640, 790], [1000, 790], [980, 730], [660, 730]], true, 0.4); wash(c, aw, P.ochre); c.save(); c.clip(aw); for (let x = 640; x < 1000; x += 40) { c.fillStyle = P.brick; c.fillRect(x, 720, 20, 80); } c.restore(); edge(c, aw, 2.4, 0.8);
  const dr = RW.doorR; wash(c, R(dr.x - 14, dr.y - 14, dr.w + 28, dr.h + 14), P.brickD); wash(c, R(dr.x, dr.y, dr.w, dr.h), rg(c, dr.x + dr.w / 2, dr.y + dr.h / 2, 10, 260, [[0, '#ffe7b0'], [1, '#d48e48']]));
  // the pole between them and its wires (from the exchange, then to each house)
  pole(c, RW.pole[0], -80, RW.walk + 10, [[RW.pole[1], 120], [RW.pole[1] + 70, 90]], 28);
  sagWire(c, RW.from, [RW.pole[0] - 20, RW.pole[1] - 8], 40, 3);
  sagWire(c, [RW.pole[0] - 50, RW.pole[1] - 8], RW.left, 50, 3); sagWire(c, [RW.pole[0] + 50, RW.pole[1] - 8], RW.right, 50, 3);
  for (const p of [RW.left, RW.right]) { wash(c, ell(p[0], p[1], 9, 9), P.cream); edge(c, ell(p[0], p[1], 9, 9), 1.4, 0.7); }
  // sidewalk and street
  wash(c, R(r.x0, RW.walk, r.x1 - r.x0, 200), lg(c, 0, RW.walk, 0, RW.walk + 200, [[0, '#59544b'], [1, '#403c35']])); for (let x = r.x0; x < r.x1; x += 160) edge(c, seg(x, RW.walk, x - 40, RW.walk + 200), 1.4, 0.4);
  wash(c, R(r.x0, RW.walk + 200, r.x1 - r.x0, 26), P.grey);
  cobbles(c, RW.walk + 226, r.y1, r.x0, r.x1, 12);
}
export function makeRow(k) { return layer(paintRow, k, RW.r); }

// ---------------------------------------------------------------- 5. the attic workshop at night (beat 4)
export const WS = { bench: 1120, sketch: { x: 470, y: 400, w: 230, h: 280 }, win: [770, 420, 110], lamp: [170, 1050], peg: [930, 640], r: RG };
function paintWorkshop(c) {
  const r = WS.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, WS.bench - r.y0), lg(c, 0, r.y0, 0, WS.bench, [[0, '#3b2a1e'], [1, '#6a4a30']]));
  for (let x = r.x0; x < r.x1; x += 70) { c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(x, r.y0, 3, WS.bench - r.y0); }
  // the sloped ceiling and a beam
  wash(c, poly([[r.x0, r.y0], [r.x1, r.y0], [r.x1, 120], [r.x0, 300]], true, 0.4), '#24180f'); for (let k = 0; k < 6; k++) edge(c, seg(r.x0 + k * 240, 300 - k * 36, r.x0 + k * 240 + 60, r.y0), 6, 0.5);
  wash(c, R(r.x0, 300 - 30, r.x1 - r.x0, 0.01), P.ink);
  // the round window with the night outside
  const [wx, wy, wr] = WS.win; wash(c, ell(wx, wy, wr, wr), lg(c, 0, wy - wr, 0, wy + wr, [[0, '#18203a'], [1, '#2f3a5c']])); c.save(); c.beginPath(); c.arc(wx, wy, wr, 0, TAU); c.clip(); stars(c, wx - wr, wy - wr, wx + wr, wy + wr, 16, 9); wash(c, ell(wx + 30, wy - 30, 30, 30), '#f2ead0'); wash(c, ell(wx + 44, wy - 38, 28, 28), '#202a46'); c.restore();
  wash(c, ell(wx, wy, wr + 16, wr + 16), 'rgba(0,0,0,0)'); c.save(); c.lineWidth = 22; c.strokeStyle = P.woodD; c.beginPath(); c.arc(wx, wy, wr + 8, 0, TAU); c.stroke(); c.restore(); wash(c, R(wx - 5, wy - wr, 10, wr * 2), P.woodD); wash(c, R(wx - wr, wy - 5, wr * 2, 10), P.woodD);
  // pegboard with tools (silhouettes, no marks)
  const pb = R(90, 380, 330, 380); wash(c, pb, P.kraft); edge(c, pb, 2.4, 0.8); for (let y = 400; y < 760; y += 30) for (let x = 110; x < 420; x += 30) { c.fillStyle = 'rgba(60,30,10,0.35)'; c.beginPath(); c.arc(x, y, 3, 0, TAU); c.fill(); }
  wash(c, poly([[120, 420], [140, 420], [140, 620], [120, 620]], true, 0.3), P.woodD); wash(c, rrect(100, 400, 60, 30, 6), P.greyD); // hammer
  wash(c, poly([[200, 420], [330, 420], [330, 470], [200, 520]], true, 0.3), P.grey); wash(c, rrect(330, 410, 50, 70, 10), P.woodD); // saw
  c.save(); c.strokeStyle = P.coral; c.lineWidth = 7; for (let k = 0; k < 4; k++) { c.beginPath(); c.ellipse(260, 640, 70 - k * 8, 46 - k * 6, 0, 0, TAU); c.stroke(); } c.restore(); // a coil of copper wire
  edge(c, qcurve(360, 560, 380, 640, 400, 720), 6, 0.8); edge(c, qcurve(380, 560, 360, 640, 380, 720), 6, 0.8); // pliers
  // a shelf with jars and a coil
  wash(c, R(560, 760, 380, 18), P.woodD); for (let k = 0; k < 5; k++) { const jx = 590 + k * 70; wash(c, rrect(jx, 690, 44, 70, 8), rgba(P.sage, 0.8)); edge(c, rrect(jx, 690, 44, 70, 8), 1.6, 0.6); }
  // the peg for the hat
  wash(c, ell(WS.peg[0], WS.peg[1], 12, 12), P.woodD);
  // the bench
  wash(c, R(r.x0, WS.bench, r.x1 - r.x0, 50), lg(c, 0, WS.bench, 0, WS.bench + 50, [[0, P.wood], [1, P.kraftD]])); edge(c, seg(r.x0, WS.bench, r.x1, WS.bench), 3, 0.9);
  wash(c, R(r.x0, WS.bench + 50, r.x1 - r.x0, r.y1 - WS.bench - 50), lg(c, 0, WS.bench, 0, r.y1, [[0, P.woodD], [1, '#2a180e']]));
  for (const x of [20, 380, 740]) { const p = rrect(x, WS.bench + 110, 320, 200, 10); wash(c, p, P.wood); edge(c, p, 2.4, 0.7); wash(c, rrect(x + 130, WS.bench + 196, 60, 18, 8), P.gold); }
  for (let k = 0; k < 9; k++) { c.fillStyle = 'rgba(245,226,190,0.5)'; c.beginPath(); c.ellipse(80 + k * 120 + (k % 2) * 30, WS.bench + 30, 18, 4, k, 0, TAU); c.fill(); } // shavings
  const lp = WS.lamp; wash(c, rrect(lp[0] - 40, lp[1] + 40, 80, 30, 8), P.gold); wash(c, ell(lp[0], lp[1] + 10, 34, 40), rgba(P.ochreL, 0.95)); edge(c, ell(lp[0], lp[1] + 10, 34, 40), 2, 0.7); wash(c, R(lp[0] - 14, lp[1] - 80, 28, 60), rgba(WHITE, 0.6)); edge(c, R(lp[0] - 14, lp[1] - 80, 28, 60), 1.6, 0.6);
}
export function makeWorkshop(k) { return layer(paintWorkshop, k, WS.r); }

// ---------------------------------------------------------------- 6. the desk where the patent arrives (beat 4)
export const PD = { r: RG };
function paintDesk(c) {
  const r = PD.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, r.y1 - r.y0), lg(c, 0, r.y0, 0, r.y1, [[0, '#2e5446'], [1, '#1d3a30']]));
  for (let k = 0; k < 40; k++) { c.fillStyle = 'rgba(0,0,0,0.05)'; c.beginPath(); c.ellipse(hash(k) * 1200, hash(k * 3) * 2000, 120, 60, k, 0, TAU); c.fill(); }
  wash(c, R(r.x0, r.y0, 90, r.y1 - r.y0), P.woodD); wash(c, R(r.x1 - 90, r.y0, 90, r.y1 - r.y0), P.woodD);
  c.strokeStyle = P.gold; c.lineWidth = 4; c.strokeRect(40, 160, 1000, 1520);
  // inkwell and quill (top right), a candle in its stick (bottom left), blotter corners
  wash(c, ell(900, 1300, 70, 34), P.ink); wash(c, rrect(840, 1220, 120, 80, 14), '#1d1b22'); edge(c, rrect(840, 1220, 120, 80, 14), 2, 0.7); wash(c, ell(900, 1222, 40, 12), P.greyD);
  wash(c, poly([[910, 1220], [1000, 860], [1040, 840], [1010, 900]], true, 0.4), '#f3ead6'); edge(c, poly([[910, 1220], [1000, 860], [1040, 840], [1010, 900]], true, 0.4), 1.8, 0.7);
  wash(c, ell(170, 1500, 90, 30), P.gold); wash(c, R(146, 1300, 48, 200), '#f6ecd4'); edge(c, R(146, 1300, 48, 200), 1.8, 0.6);
  for (const [x, y, a] of [[60, 180, 0], [1020, 180, 1], [60, 1660, 3], [1020, 1660, 2]]) { c.save(); c.translate(x, y); c.rotate(a * Math.PI / 2); wash(c, poly([[0, 0], [110, 0], [0, 110]], true, 0.2), P.brickD); c.restore(); }
}
export function makePDesk(k) { return layer(paintDesk, k, PD.r); }

// ---------------------------------------------------------------- 7. La Porte main street, opening day (beat 5)
export const LP = { banner: { x0: 120, x1: 840, y: 300, h: 110 }, door: { x: 440, y: 860, w: 200, h: 380 }, sign: { x: 104, y: 880, w: 300, h: 150 }, walk: 1240, r: RG };
function paintLP(c) {
  const r = LP.r;
  sky(c, r.x0, r.y0, r.x1, 900, '#f2dcb4', '#f8eedb');
  for (const [x, y, s] of [[180, 160, 1], [820, 220, 0.8]]) { for (let k = 0; k < 7; k++) wash(c, ell(x + (k - 3) * 40 * s, y + Math.sin(k) * 10, 50 * s, 34 * s), rgba(WHITE, 0.8)); }
  // trees behind, neighbour frame stores either side
  for (const x of [40, 1040]) { wash(c, R(x - 10, 600, 20, 400), P.woodD); for (let k = 0; k < 6; k++) wash(c, ell(x + Math.cos(k) * 70, 520 + Math.sin(k * 2) * 50, 90, 70), rgba(P.teal, 0.8)); }
  wash(c, R(r.x0, 640, 180, LP.walk - 640), P.tan); edge(c, R(r.x0, 640, 180, LP.walk - 640), 2, 0.6); for (let y = 660; y < LP.walk; y += 34) edge(c, seg(r.x0, y, 100, y), 1, 0.3);
  wash(c, R(920, 600, 260, LP.walk - 600), P.sage); edge(c, R(920, 600, 260, LP.walk - 600), 2, 0.6); for (let y = 620; y < LP.walk; y += 34) edge(c, seg(920, y, 1160, y), 1, 0.3);
  // the exchange building: red brick, two storeys, a stone cornice, arched windows
  bricks(c, 160, 440, 920, LP.walk, lg(c, 0, 440, 0, LP.walk, [[0, P.brick], [1, '#8a3426']]), 17);
  wash(c, R(140, 420, 800, 40), P.tan); edge(c, R(140, 420, 800, 40), 2.4, 0.8); for (let x = 150; x < 930; x += 36) wash(c, R(x, 460, 18, 18), P.tan);
  wash(c, R(160, 820, 760, 22), P.tan);
  for (const x of [220, 480, 740]) { const p = new Path2D(); p.moveTo(x, 760); p.lineTo(x, 580); p.arc(x + 60, 580, 60, Math.PI, 0); p.lineTo(x + 120, 760); p.closePath(); wash(c, p, lg(c, 0, 520, 0, 760, [[0, '#f8ecd0'], [1, '#d9bb84']])); edge(c, p, 2.6, 0.85); wash(c, R(x + 56, 520, 8, 240), P.woodD); wash(c, R(x - 10, 760, 140, 16), P.tan); }
  for (const x of [200, 720]) { const p = R(x, 900, 160, 220); wash(c, p, lg(c, 0, 900, 0, 1120, [[0, '#f0dcae'], [1, '#c9a26a']])); edge(c, p, 2.6, 0.85); wash(c, R(x + 76, 900, 8, 220), P.woodD); wash(c, R(x, 1006, 160, 8), P.woodD); }
  const D = LP.door; const dp = new Path2D(); dp.moveTo(D.x, D.y + D.h); dp.lineTo(D.x, D.y + 100); dp.arc(D.x + D.w / 2, D.y + 100, D.w / 2, Math.PI, 0); dp.lineTo(D.x + D.w, D.y + D.h); dp.closePath(); wash(c, dp, '#3b2417'); edge(c, dp, 3, 0.9);
  for (const sd of [0, 1]) { const p = rrect(D.x + 14 + sd * (D.w / 2 - 4), D.y + 120, D.w / 2 - 24, D.h - 140, 8); wash(c, p, P.woodD); edge(c, p, 2, 0.6); }
  // the banner poles (the banner cloth and its letters are live), the sign posts (the board is live)
  for (const x of [LP.banner.x0 - 30, LP.banner.x1 + 30]) { wash(c, R(x - 8, 200, 16, LP.walk - 200), P.woodD); edge(c, R(x - 8, 200, 16, LP.walk - 200), 1.6, 0.7); wash(c, ell(x, 196, 14, 14), P.gold); }
  // boardwalk and the dirt street
  wash(c, R(r.x0, LP.walk, r.x1 - r.x0, 200), lg(c, 0, LP.walk, 0, LP.walk + 200, [[0, P.kraft], [1, P.kraftD]])); for (let x = r.x0; x < r.x1; x += 56) edge(c, seg(x, LP.walk, x - 16, LP.walk + 200), 1.2, 0.35);
  wash(c, R(r.x0, LP.walk + 200, r.x1 - r.x0, r.y1 - LP.walk - 200), lg(c, 0, LP.walk + 200, 0, r.y1, [[0, P.tan], [1, P.kraft]]));
}
export function makeLP(k) { return layer(paintLP, k, LP.r); }

// ---------------------------------------------------------------- 8. the automatic exchange: racks of switches (beat 5)
export const HL = { vx: 540, vy: 640, shelf: 1180, r: RG };
function paintHall(c) {
  const r = HL.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, 1240 - r.y0), lg(c, 0, r.y0, 0, 1240, [[0, '#cbbd9a'], [1, '#a89670']]));
  for (const x of [120, 470, 820]) { const p = rrect(x, 100, 160, 330, 70); wash(c, p, lg(c, 0, 100, 0, 430, [[0, '#fbf3dc'], [1, '#e2cb98']])); edge(c, p, 2.4, 0.7); wash(c, R(x + 76, 100, 8, 330), P.woodD); }
  // racks receding to the vanishing point on both sides, each full of little switches
  for (const sd of [-1, 1]) for (let k = 5; k >= 0; k--) {
    const z = 1 / (1 + k * 0.55); const x = HL.vx + sd * 520 * z, w = 150 * z, top = HL.vy - 420 * z, bot = HL.vy + 560 * z;
    const p = R(x - w / 2, top, w, bot - top); wash(c, p, mixc('#4b4842', '#8a8270', k / 6)); edge(c, p, 2 * z + 0.6, 0.7);
    for (let j = 0; j < 7; j++) for (let i = 0; i < 2; i++) { const cx = x - w / 4 + i * w / 2, cy = top + 50 * z + j * (bot - top - 80 * z) / 7; c.strokeStyle = rgba(P.gold, 0.8); c.lineWidth = 2.4 * z + 0.4; c.beginPath(); c.ellipse(cx, cy, 26 * z, 8 * z, 0, 0, TAU); c.stroke(); c.fillStyle = rgba(P.ochre, 0.9); c.fillRect(cx - 9 * z, cy - 26 * z, 18 * z, 14 * z); }
  }
  // cable runs overhead
  for (let k = 0; k < 5; k++) { c.strokeStyle = 'rgba(27,19,15,0.7)'; c.lineWidth = 6 - k; c.beginPath(); c.moveTo(r.x0, 470 + k * 14); c.quadraticCurveTo(540, 520 + k * 20, r.x1, 470 + k * 14); c.stroke(); }
  // the floor: tiles to the vanishing point
  wash(c, R(r.x0, 1240, r.x1 - r.x0, r.y1 - 1240), P.paper);
  const rows = []; for (let k = 0; k < 12; k++) rows.push(1240 + 60 * Math.pow(1.25, k) - 60);
  for (let i = 0; i < rows.length - 1; i++) for (let j = -12; j < 12; j++) { if ((i + j) & 1) continue; const xa = (y, jj) => HL.vx + jj * 100 * (y - HL.vy) / (1240 - HL.vy); const p = poly([[xa(rows[i], j), rows[i]], [xa(rows[i], j + 1), rows[i]], [xa(rows[i + 1], j + 1), rows[i + 1]], [xa(rows[i + 1], j), rows[i + 1]]], true, 0.3); wash(c, p, P.greyD); }
  // the front rack shelf the live switches stand on
  wash(c, R(r.x0, HL.shelf, r.x1 - r.x0, 40), P.greyD); edge(c, R(r.x0, HL.shelf, r.x1 - r.x0, 40), 2.6, 0.9); wash(c, R(r.x0, HL.shelf + 40, r.x1 - r.x0, 70), '#36332e');
  c.fillStyle = lg(c, 0, HL.shelf + 110, 0, HL.shelf + 200, [[0, P.ink, 0.5], [1, P.ink, 0]]); c.fillRect(r.x0, HL.shelf + 110, r.x1 - r.x0, 90);
}
function mixc(a, b, k) { const pa = hex(a), pb = hex(b); return `rgb(${lerp(pa[0], pb[0], k) | 0},${lerp(pa[1], pb[1], k) | 0},${lerp(pa[2], pb[2], k) | 0})`; }
export function makeHall(k) { return layer(paintHall, k, HL.r); }

// ---------------------------------------------------------------- 9. today: two shops side by side (the turn line)
export const MD = { left: { x: -80, w: 600 }, right: { x: 560, w: 600 }, doorL: { x: 170, y: 880, w: 170, h: 380 }, doorR: { x: 740, y: 880, w: 170, h: 380 }, winL: { x: 90, y: 560, w: 330, h: 230 }, walk: 1260, r: RG };
function paintModern(c) {
  const r = MD.r;
  sky(c, r.x0, r.y0, r.x1, 900, '#cfe0dc', '#eef2e6');
  for (const [x, w, h] of [[-60, 240, 520], [300, 200, 600], [700, 260, 560], [980, 200, 620]]) wash(c, R(x, 600 - h + 300, w, h), rgba(P.tealL, 0.55));
  // left shop: the owner's (cream brick, a teal striped awning, a window of tools)
  bricks(c, -80, 400, 520, MD.walk, lg(c, 0, 400, 0, MD.walk, [[0, '#efe2c4'], [1, '#d9c49a']]), 21);
  wash(c, R(-90, 380, 620, 30), P.tealD);
  const aw = poly([[60, 520], [460, 520], [440, 450], [80, 450]], true, 0.4); wash(c, aw, P.cream); c.save(); c.clip(aw); for (let x = 60; x < 460; x += 44) { c.fillStyle = P.teal; c.fillRect(x, 440, 22, 90); } c.restore(); edge(c, aw, 2.4, 0.8);
  const wl = MD.winL; wash(c, R(wl.x, wl.y, wl.w, wl.h), lg(c, 0, wl.y, 0, wl.y + wl.h, [[0, '#e8f0ea'], [1, '#bccfc6']])); frameRect(c, wl.x, wl.y, wl.w, wl.h, P.tealD, 12);
  c.save(); c.strokeStyle = P.greyD; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(150, 740); c.lineTo(230, 640); c.stroke(); c.beginPath(); c.arc(236, 632, 22, 0, TAU); c.stroke(); c.lineWidth = 12; c.beginPath(); c.moveTo(300, 740); c.lineTo(360, 620); c.stroke(); c.restore();
  const dl = MD.doorL; wash(c, R(dl.x - 12, dl.y - 12, dl.w + 24, dl.h + 12), P.tealD); wash(c, R(dl.x, dl.y, dl.w, dl.h), P.teal); wash(c, R(dl.x + 20, dl.y + 30, dl.w - 40, 150), '#cfe0dc'); wash(c, ell(dl.x + dl.w - 24, dl.y + 220, 8, 8), P.gold);
  // right shop: the competitor's (brick red, a striped awning)
  bricks(c, 560, 400, 1160, MD.walk, lg(c, 0, 400, 0, MD.walk, [[0, P.coral], [1, P.brick]]), 23);
  wash(c, R(550, 380, 620, 30), P.brickD);
  const aw2 = poly([[640, 520], [1040, 520], [1020, 450], [660, 450]], true, 0.4); wash(c, aw2, P.ochreL); c.save(); c.clip(aw2); for (let x = 640; x < 1040; x += 44) { c.fillStyle = P.brick; c.fillRect(x, 440, 22, 90); } c.restore(); edge(c, aw2, 2.4, 0.8);
  wash(c, R(660, 560, 340, 230), lg(c, 0, 560, 0, 790, [[0, '#fbe6bf'], [1, '#e9b97a']])); frameRect(c, 660, 560, 340, 230, P.brickD, 12);
  const dr = MD.doorR; wash(c, R(dr.x - 12, dr.y - 12, dr.w + 24, dr.h + 12), P.brickD); wash(c, R(dr.x, dr.y, dr.w, dr.h), '#5a2a1e');
  wash(c, R(530, 380, 40, MD.walk - 380), P.greyD);
  // sidewalk and road
  wash(c, R(r.x0, MD.walk, r.x1 - r.x0, 200), lg(c, 0, MD.walk, 0, MD.walk + 200, [[0, '#d8d0bc'], [1, '#bdb39c']])); for (let x = r.x0; x < r.x1; x += 150) edge(c, seg(x, MD.walk, x - 40, MD.walk + 200), 1.4, 0.4);
  wash(c, R(r.x0, MD.walk + 200, r.x1 - r.x0, 26), P.grey);
  wash(c, R(r.x0, MD.walk + 226, r.x1 - r.x0, r.y1 - MD.walk - 226), lg(c, 0, MD.walk + 226, 0, r.y1, [[0, '#55524b'], [1, '#3a3833']]));
  for (let x = r.x0; x < r.x1; x += 200) wash(c, R(x, MD.walk + 460, 110, 16), rgba(P.ochreL, 0.8));
}
export function makeModern(k) { return layer(paintModern, k, MD.r); }

// ---------------------------------------------------------------- 10. the owner's shop inside, today: the board of four lines (the Busier beat)
export const CT = { win: { x: 560, y: 330, w: 270, h: 300 }, board: { x0: 130, x1: 830, y0: 690, y1: 1240 }, crest: { y0: 690, y1: 770 }, rows: [[790, 940], [940, 1030], [1030, 1120], [1120, 1236]], counter: 690, r: RG };
function paintCounter(c) {
  const r = CT.r, Bd = CT.board;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, 700 - r.y0), lg(c, 0, r.y0, 0, 700, [[0, '#2f6a62'], [1, '#3d7a6f']]));
  for (let x = r.x0; x < r.x1; x += 64) { c.fillStyle = 'rgba(255,255,255,0.05)'; c.fillRect(x, r.y0, 30, 700 - r.y0); }
  // shelves with tools and parts on the left wall
  for (const y of [420, 580]) { wash(c, R(r.x0, y, 470, 16), P.woodD); edge(c, R(r.x0, y, 470, 16), 1.6, 0.7); }
  for (let k = 0; k < 5; k++) { const x = 0 + k * 90; wash(c, rrect(x, 340, 60, 80, 8), [P.coral, P.ochre, P.cream, P.tealL, P.coralL][k]); edge(c, rrect(x, 340, 60, 80, 8), 1.6, 0.6); }
  for (let k = 0; k < 4; k++) { const x = 20 + k * 110; wash(c, ell(x + 30, 560, 34, 22), [P.ochreL, P.grey, P.coral, P.sage][k]); edge(c, ell(x + 30, 560, 34, 22), 1.6, 0.6); }
  // the window frame (the sky behind it is live)
  const W0 = CT.win; frameRect(c, W0.x, W0.y, W0.w, W0.h, P.cream, 18); wash(c, R(W0.x - 30, W0.y + W0.h + 10, W0.w + 60, 22), P.cream); edge(c, R(W0.x - 30, W0.y + W0.h + 10, W0.w + 60, 22), 2, 0.7);
  // the counter top (the phone stands on it)
  wash(c, R(r.x0, CT.counter - 30, r.x1 - r.x0, 30), lg(c, 0, CT.counter - 30, 0, CT.counter, [[0, P.wood], [1, P.kraftD]])); edge(c, seg(r.x0, CT.counter - 30, r.x1, CT.counter - 30), 2.6, 0.9);
  // the board: a polished cabinet face with four lines (lamp, jack, words) under a crest plate
  wash(c, R(r.x0, CT.counter, r.x1 - r.x0, r.y1 - CT.counter), lg(c, 0, CT.counter, 0, r.y1, [[0, P.woodD], [1, '#3a2214']]));
  const bd = rrect(Bd.x0, Bd.y0, Bd.x1 - Bd.x0, Bd.y1 - Bd.y0, 16); wash(c, bd, lg(c, Bd.x0, 0, Bd.x1, 0, [[0, P.wood], [0.5, '#a86c40'], [1, P.wood]])); edge(c, bd, 3, 0.9);
  wash(c, rrect(Bd.x0 + 140, CT.crest.y0 + 12, Bd.x1 - Bd.x0 - 280, 64, 10), '#f4ead2'); edge(c, rrect(Bd.x0 + 140, CT.crest.y0 + 12, Bd.x1 - Bd.x0 - 280, 64, 10), 2.4, 0.9);
  CT.rows.forEach(([y0, y1]) => { const p = rrect(Bd.x0 + 18, y0 + 6, Bd.x1 - Bd.x0 - 36, y1 - y0 - 12, 10); wash(c, p, '#f6eedb'); edge(c, p, 2, 0.75); wash(c, ell(Bd.x0 + 70, (y0 + y1) / 2, 30, 30), P.gold); edge(c, ell(Bd.x0 + 70, (y0 + y1) / 2, 30, 30), 2, 0.8); wash(c, ell(Bd.x0 + 70, (y0 + y1) / 2, 11, 11), INK); });
  for (const [x, y] of [[Bd.x0 + 20, Bd.y0 + 20], [Bd.x1 - 20, Bd.y0 + 20], [Bd.x0 + 20, Bd.y1 - 20], [Bd.x1 - 20, Bd.y1 - 20]]) { wash(c, ell(x, y, 8, 8), P.gold); edge(c, ell(x, y, 8, 8), 1.4, 0.7); }
  // the kick panel under the board (the caption band: texture, nothing that reads)
  for (let x = r.x0; x < r.x1; x += 120) { const p = rrect(x + 10, 1290, 100, 300, 10); wash(c, p, rgba(P.wood, 0.6)); edge(c, p, 1.6, 0.4); }
}
export function makeCounter(k) { return layer(paintCounter, k, CT.r, true, [[CT.win.x, CT.win.y, CT.win.w, CT.win.h]]); }
