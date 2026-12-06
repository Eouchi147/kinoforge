// sets.js: the painted backgrounds, made once and cached, as Technicolor watercolour washes with blotches and paper
// tooth (helpers copied from stories/dollar-shave/video/sets.js; every painting is new). The film's stage is ONE ROAD
// THAT ONLY CLIMBS: a vertical strip of country (Edmonton in the snow at the bottom, the Rockies above it, the Okanagan
// valley at Penticton on top), a head office tower climbed floor by floor, and a roadside billboard on a hill that
// carries the film's words. Parts that move (snow, lamps, wires, faces, words) are drawn live by scene.js.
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

function cloudBank(c, y, seed, col = '#fbf6ec', a = 1) { // a painted band of puffy cloud (hides where one storey meets the next)
  const r = rng(seed); c.save(); c.globalAlpha = a;
  for (let k = 0; k < 16; k++) { const x = -160 + k * 90 + r() * 40, rr = 90 + r() * 70, yy = y + (r() - 0.5) * 90; c.fillStyle = col; c.beginPath(); c.arc(x, yy, rr, 0, TAU); c.fill(); }
  c.fillStyle = 'rgba(150,170,200,0.25)'; for (let k = 0; k < 10; k++) { const x = -100 + k * 140 + r() * 50; c.beginPath(); c.ellipse(x, y + 70, 120, 26, 0, 0, TAU); c.fill(); }
  c.restore();
}
function mountains(c, base, peaks, col, snow, seed) { // a ridge of peaks with painted snow caps
  const r = rng(seed); const p = new Path2D(); p.moveTo(-200, base);
  for (const [x, h] of peaks) { p.lineTo(x - 120 - r() * 40, base - h * 0.45); p.lineTo(x, base - h); p.lineTo(x + 120 + r() * 40, base - h * 0.5); }
  p.lineTo(1300, base); p.closePath(); wash(c, p, col); edge(c, p, 2.4, 0.5);
  if (snow) for (const [x, h] of peaks) { const q = poly([[x - 70, base - h + 110], [x, base - h], [x + 76, base - h + 120], [x + 40, base - h + 96], [x + 10, base - h + 130], [x - 24, base - h + 98]], true, 0.6); wash(c, q, snow); }
  c.save(); c.clip(p); for (const [x, h] of peaks) { c.fillStyle = 'rgba(20,10,40,0.16)'; c.beginPath(); c.moveTo(x, base - h); c.lineTo(x + 170, base - h * 0.5); c.lineTo(x + 140, base); c.lineTo(x + 10, base); c.closePath(); c.fill(); } c.restore();
}

function ppine(c, x, y, s, col = P.pine) { // a painted pine (background only)
  const p = poly([[x - 40 * s, y], [x, y - 150 * s], [x + 40 * s, y]], true, 0.5); wash(c, p, col); edge(c, p, 1.6, 0.45);
  wash(c, poly([[x - 30 * s, y - 60 * s], [x, y - 190 * s], [x + 30 * s, y - 60 * s]], true, 0.5), col);
}
function ptree(c, x, y, s) { // a painted round orchard tree with apples
  wash(c, R(x - 5 * s, y - 40 * s, 10 * s, 40 * s), P.wood);
  const p = new Path2D(); p.ellipse(x, y - 64 * s, 46 * s, 38 * s, 0, 0, TAU); wash(c, p, lg(c, 0, y - 100 * s, 0, y - 26 * s, [[0, P.basilL], [1, P.basil]])); edge(c, p, 1.6, 0.4);
  for (let k = 0; k < 5; k++) { const a = k * 1.3 + x; c.fillStyle = P.apple; c.beginPath(); c.arc(x + Math.cos(a) * 30 * s, y - 64 * s + Math.sin(a) * 24 * s, 5 * s, 0, TAU); c.fill(); }
}
function house(c, x, y, w, h, wall, roof, snow) { // a painted little house
  const b = R(x - w / 2, y - h, w, h); wash(c, b, wall); edge(c, b, 2, 0.6);
  const rf = poly([[x - w / 2 - 14, y - h], [x, y - h - h * 0.7], [x + w / 2 + 14, y - h]], true, 0.4); wash(c, rf, roof); edge(c, rf, 2, 0.6);
  if (snow) wash(c, poly([[x - w / 2 - 16, y - h + 2], [x, y - h - h * 0.7 - 4], [x + w / 2 + 16, y - h + 2], [x + w / 2 - 4, y - h + 12], [x, y - h - h * 0.5], [x - w / 2 + 4, y - h + 12]], true, 0.4), P.snow);
  wash(c, R(x - w * 0.28, y - h * 0.62, w * 0.2, h * 0.26), P.ochreL); wash(c, R(x + w * 0.1, y - h * 0.5, w * 0.2, h * 0.5), P.woodD);
}

// ---------------------------------------------------------------- the parlour interior (hook, and the Busier beat's shop)
export const IN = { counter: 1170, win: { x: 70, y: 360, w: 400, h: 500 }, oven: [810, 1160], r: { x0: -140, y0: -140, x1: 1220, y1: 2060 } };
function paintInside(c) {
  const r = IN.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, 1200), lg(c, 0, r.y0, 0, 1000, [[0, '#e9d3a6'], [1, '#f6e6c4']]));
  // crown moulding and a picture rail
  wash(c, R(r.x0, 150, r.x1 - r.x0, 34), P.woodD); wash(c, R(r.x0, 184, r.x1 - r.x0, 12), P.wood);
  // glazed green tiles below the rail
  for (let y = 900, row = 0; y < 1180; y += 40, row++) for (let x = r.x0 + (row % 2) * 30, k = 0; x < r.x1; x += 60, k++) { const p = rrect(x + 2, y + 2, 56, 36, 5); wash(c, p, hash(row * 31 + k) > 0.5 ? '#5e9a6a' : '#4f8a5c'); c.fillStyle = 'rgba(255,255,255,0.18)'; c.fillRect(x + 8, y + 6, 20, 5); }
  wash(c, R(r.x0, 886, r.x1 - r.x0, 18), P.woodD);
  // the window: Edmonton in the snow (the street lamp and flakes are live)
  const W = IN.win; const fr = rrect(W.x - 22, W.y - 22, W.w + 44, W.h + 60, 12); wash(c, fr, P.woodD); edge(c, fr, 3, 0.8);
  const gl = R(W.x, W.y, W.w, W.h); c.save(); c.clip(gl);
  wash(c, gl, lg(c, 0, W.y, 0, W.y + W.h, [[0, '#9fc3d6'], [1, '#dbe9ee']]));
  for (const [hx, hw, hh, rc] of [[W.x + 60, 110, 90, P.brick], [W.x + 200, 90, 120, P.basilD], [W.x + 330, 120, 80, P.violet]]) house(c, hx, W.y + W.h - 70, hw, hh, P.cream, rc, true);
  wash(c, R(W.x + 360, W.y + 60, 30, 360), P.greyD); wash(c, R(W.x + 340, W.y + 40, 70, 40), P.greyD); // the grain elevator far away
  wash(c, R(W.x, W.y + W.h - 72, W.w, 72), P.snow); c.restore();
  wash(c, R(W.x + W.w / 2 - 6, W.y, 12, W.h), P.woodD); wash(c, R(W.x, W.y + W.h / 2 - 6, W.w, 12), P.woodD);
  wash(c, R(W.x - 40, W.y + W.h + 30, W.w + 80, 26), P.wood); edge(c, R(W.x - 40, W.y + W.h + 30, W.w + 80, 26), 2, 0.7);
  // red half curtains
  for (const sd of [0, 1]) { const x0 = sd ? W.x + W.w - 70 : W.x - 30; const p = poly([[x0, W.y - 30], [x0 + 100, W.y - 30], [x0 + 70 + sd * 30 - 30, W.y + 260], [x0 + (sd ? 90 : 10), W.y + 300]], true, 1); wash(c, p, P.red); edge(c, p, 2, 0.6); }
  // a shelf with jars and a rolling pin on the right wall
  wash(c, R(560, 560, 470, 20), P.wood); edge(c, R(560, 560, 470, 20), 2, 0.7);
  for (let k = 0; k < 6; k++) { const x = 590 + k * 72, h = 70 + hash(k * 7) * 50; const j = rrect(x, 560 - h, 52, h, 10); wash(c, j, [P.tomato, P.ochre, P.basil, P.cream, P.coral, P.wheat][k]); edge(c, j, 2, 0.6); wash(c, R(x + 4, 560 - h - 12, 44, 14), P.woodD); }
  // the floor
  wash(c, R(r.x0, 1180, r.x1 - r.x0, r.y1 - 1180), lg(c, 0, 1180, 0, r.y1, [[0, P.woodD], [1, '#3b2214']]));
  c.fillStyle = lg(c, 0, 900, 0, 1180, [[0, P.ink, 0], [1, P.ink, 0.18]]); c.fillRect(r.x0, 900, r.x1 - r.x0, 280);
}
export function makeInside(k) { return layer(paintInside, k, IN.r); }
// the counter in front of everyone: a checkered cloth over a wooden counter (its own layer, transparent above it)
function paintCounter(c) {
  const y = IN.counter; const top = poly([[-40, y - 30], [1120, y - 30], [1150, y + 14], [-70, y + 14]], true, 0.3); wash(c, top, lg(c, 0, y - 30, 0, y + 14, [[0, P.wood], [1, P.woodD]])); edge(c, top, 3, 0.9);
  // the wooden front: three carved panels with a sunburst, under a short checkered drape with a scalloped hem
  const front = R(-70, y + 14, 1220, 900); wash(c, front, lg(c, 0, y, 0, y + 900, [[0, P.woodD], [1, '#3b2214']]));
  for (const x of [20, 380, 740]) { const p = rrect(x, y + 190, 320, 420, 14); wash(c, p, P.wood); edge(c, p, 2.5, 0.75); c.save(); c.clip(p); c.translate(x + 160, y + 610); for (let k = 0; k < 9; k++) { c.fillStyle = k % 2 ? rgba(P.ochre, 0.4) : rgba(P.woodD, 0.3); c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 400, Math.PI + k * Math.PI / 9, Math.PI + (k + 1) * Math.PI / 9); c.closePath(); c.fill(); } c.restore(); }
  const hem = new Path2D(); hem.moveTo(-70, y + 14); hem.lineTo(1150, y + 14); hem.lineTo(1150, y + 120); for (let x = 1150; x > -70; x -= 61) hem.quadraticCurveTo(x - 30, y + 168, x - 61, y + 120); hem.closePath();
  c.save(); c.clip(hem); for (let row = 0; row < 5; row++) for (let k = 0; k < 40; k++) { c.fillStyle = (row + k) % 2 ? 'rgba(200,48,42,0.95)' : 'rgba(251,241,220,0.97)'; c.fillRect(-70 + k * 34, y + 14 + row * 34, 34, 34); }
  c.fillStyle = lg(c, 0, y + 14, 0, y + 70, [[0, P.ink, 0.3], [1, P.ink, 0]]); c.fillRect(-70, y + 14, 1220, 60); c.restore(); edge(c, hem, 2.5, 0.8);
  c.fillStyle = lg(c, 0, y + 150, 0, y + 260, [[0, P.ink, 0.35], [1, P.ink, 0]]); c.fillRect(-70, y + 150, 1220, 110);
}
export function makeCounter(k) { return layer(paintCounter, k, IN.r, false); }

// ---------------------------------------------------------------- the strip: one road that only climbs (three storeys)
// storey 0: Edmonton in the snow (y 0..1920); storey 1: the Rockies (y -1920..0); storey 2: Penticton (y -3840..-1920)
export const ST = {
  shop0: { x: 380, y: 1180, w: 480, h: 600, door: { x: 480, y: 900, w: 130, h: 280 }, sign: { x: 620, y: 685 }, peg: [245, 1000] }, walk0: 1190,
  shop2: { x: 340, y: -2740, w: 470, h: 600, door: { x: 515, y: -2990, w: 120, h: 250 }, sign: { x: 575, y: -3254 }, roof: [575, -3490] }, walk2: -2730,
  road1: [[1080, -40], [880, -170], [180, -430], [900, -770], [200, -1110], [860, -1430], [300, -1730], [540, -1990]],
  road2: [[540, -1990], [560, -2300], [600, -2600], [580, -2730]],
  houses2: [[120, -3080], [930, -3130], [220, -3260], [820, -3300], [680, -3380]],
};
function paintStrip(c) {
  // ---- storey 2 (top): the Okanagan at Penticton, summer
  wash(c, R(-200, -4100, 1500, 1300), lg(c, 0, -4100, 0, -3150, [[0, P.skyD], [0.6, P.sky], [1, P.skyL]]));
  mountains(c, -3060, [[60, 420], [330, 300], [760, 470], [1040, 380]], P.violetL, null, 31);
  mountains(c, -2980, [[-40, 260], [250, 200], [880, 260], [1120, 220]], '#c9a26a', null, 32);
  const lake = poly([[540, -3000], [1300, -3010], [1300, -2780], [760, -2800]], true, 0.6); wash(c, lake, lg(c, 0, -3010, 0, -2780, [[0, P.lake], [1, P.lakeD]])); edge(c, lake, 2, 0.5);
  c.fillStyle = 'rgba(255,255,255,0.35)'; for (let k = 0; k < 14; k++) c.fillRect(620 + hash(k) * 600, -2990 + hash(k * 3) * 190, 40 + hash(k * 5) * 50, 3);
  wash(c, R(-200, -2990, 1500, 1100), lg(c, 0, -2990, 0, -1900, [[0, '#d8c274'], [0.4, P.basilL], [1, P.basil]]));
  wash(c, lake, lg(c, 0, -3010, 0, -2780, [[0, P.lake], [1, P.lakeD]])); // the lake sits over the meadow at the right
  for (let row = 0; row < 6; row++) { const y = -2960 + row * 34 + row * row * 10; const s = 0.4 + row * 0.12; for (let x = -60 + (row % 2) * 40; x < 560 - row * 20; x += 90 * s + 30) ptree(c, x, y, s); }
  for (const [hx, hy] of ST.houses2) house(c, hx, hy, 70, 56, P.cream, [P.brick, P.basilD, P.violet, P.tomato, P.woodD][(hx / 10 | 0) % 5]);
  // the road arrives from below and ends at the shop
  { const p = new Path2D(); p.moveTo(470, -1880); p.bezierCurveTo(520, -2300, 640, -2500, 560, -2730); p.lineTo(660, -2730); p.bezierCurveTo(740, -2500, 640, -2300, 640, -1880); p.closePath(); wash(c, p, '#c9a873'); edge(c, p, 2, 0.5); }
  // the Penticton shop (stucco, a tiled roof); the sign board above the door is blank: the scene sets its words
  { const S2 = ST.shop2; const b = R(S2.x, S2.y - S2.h, S2.w, S2.h); wash(c, b, lg(c, 0, S2.y - S2.h, 0, S2.y, [[0, '#f7e2b8'], [1, '#e8c890']])); edge(c, b, 3, 0.85);
    const rf = poly([[S2.x - 40, S2.y - S2.h], [S2.x + S2.w / 2, S2.y - S2.h - 150], [S2.x + S2.w + 40, S2.y - S2.h]], true, 0.6); wash(c, rf, P.tomato); edge(c, rf, 3, 0.85);
    c.save(); c.clip(rf); for (let k = 0; k < 8; k++) { c.strokeStyle = 'rgba(116,38,29,0.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(S2.x - 40, S2.y - S2.h - k * 22); c.lineTo(S2.x + S2.w + 40, S2.y - S2.h - k * 22); c.stroke(); } c.restore();
    wash(c, R(S2.x + 20, S2.y - S2.h + 40, S2.w - 40, 92), P.cream); edge(c, R(S2.x + 20, S2.y - S2.h + 40, S2.w - 40, 92), 3, 0.85);
    for (const wx of [S2.x + 40, S2.x + S2.w - 150]) { const w = R(wx, S2.y - 300, 110, 140); wash(c, w, P.skyD); edge(c, w, 2.5, 0.8); wash(c, R(wx - 10, S2.y - 166, 130, 14), P.woodD); }
    const D = S2.door; wash(c, R(D.x, D.y, D.w, D.h), P.woodD); edge(c, R(D.x, D.y, D.w, D.h), 2.5, 0.8);
    wash(c, R(S2.x - 30, S2.y - 6, S2.w + 60, 26), P.wood); }
  cloudBank(c, -1930, 41);
  // ---- storey 1 (middle): the Rockies, a switchback road
  wash(c, R(-200, -1920, 1500, 1980), lg(c, 0, -1920, 0, 0, [[0, P.skyD], [0.5, P.sky], [1, P.skyL]]));
  mountains(c, -900, [[120, 820], [520, 1000], [900, 760]], P.violet, P.snow, 51);
  mountains(c, -380, [[-20, 640], [360, 560], [760, 700], [1120, 520]], P.violetD, P.snowS, 52);
  wash(c, R(-200, -460, 1500, 520), lg(c, 0, -460, 0, 60, [[0, P.pine], [1, P.pineD]]));
  // the waterfall
  { const p = poly([[640, -1180], [690, -1180], [720, -500], [610, -500]], true, 0.6); wash(c, p, lg(c, 0, -1180, 0, -500, [[0, P.skyL], [1, WHITE]])); }
  // the road, a ribbon of switchbacks
  { const pts = ST.road1; c.save(); c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = 'rgba(40,22,14,0.7)'; c.lineWidth = 92; c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.stroke();
    c.strokeStyle = '#c9a873'; c.lineWidth = 84; c.stroke(); c.setLineDash([26, 30]); c.strokeStyle = 'rgba(251,241,220,0.8)'; c.lineWidth = 5; c.stroke(); c.restore(); }
  for (let k = 0; k < 46; k++) { const x = -60 + hash(k * 3) * 1200, y = -1500 + hash(k * 7) * 1460; if (y > -900) ppine(c, x, y, 0.5 + hash(k) * 0.5, k % 3 ? P.pine : P.pineD); }
  cloudBank(c, 10, 43, '#f4f6f6');
  // ---- storey 0 (bottom): Edmonton in winter
  wash(c, R(-200, 60, 1500, 1000), lg(c, 0, 60, 0, 1000, [[0, '#a9c4d6'], [1, '#e7eef0']]));
  wash(c, R(-200, 960, 1500, 260), lg(c, 0, 960, 0, 1220, [[0, P.snowS], [1, P.snow]]));
  wash(c, R(70, 520, 90, 460), P.greyD); wash(c, R(44, 470, 142, 70), P.greyD); wash(c, poly([[44, 470], [115, 400], [186, 470]], true, 0.4), P.brickD); // grain elevator
  for (const [hx, w, h, rc] of [[260, 120, 90, P.basilD], [400, 100, 110, P.violet], [1060, 120, 100, P.brick]]) house(c, hx, 990, w, h, P.cream, rc, true);
  for (let k = 0; k < 6; k++) { const x = -40 + k * 230; wash(c, R(x, 760, 10, 230), P.woodD); wash(c, R(x - 30, 780, 70, 8), P.woodD); }
  c.save(); c.strokeStyle = 'rgba(40,22,14,0.55)'; c.lineWidth = 2; for (let k = 0; k < 5; k++) { const x = -40 + k * 230; c.beginPath(); c.moveTo(x - 30, 784); c.quadraticCurveTo(x + 85, 810, x + 200, 784); c.stroke(); } c.restore();
  // the Edmonton parlour (brick, a big window, the sign board above the door is blank: the scene sets its words)
  { const S0 = ST.shop0; bricks(c, S0.x, S0.y - S0.h, S0.x + S0.w, S0.y, lg(c, 0, S0.y - S0.h, 0, S0.y, [[0, P.brickD], [1, P.brick]]), 61); edge(c, R(S0.x, S0.y - S0.h, S0.w, S0.h), 3, 0.85);
    wash(c, R(S0.x - 20, S0.y - S0.h - 30, S0.w + 40, 40), P.woodD); wash(c, R(S0.x - 20, S0.y - S0.h - 50, S0.w + 40, 26), P.snow);
    wash(c, R(S0.x + 30, S0.y - S0.h + 50, S0.w - 60, 110), P.cream); edge(c, R(S0.x + 30, S0.y - S0.h + 50, S0.w - 60, 110), 3, 0.85);
    const D = S0.door; wash(c, R(D.x - 12, D.y - 12, D.w + 24, D.h + 12), P.woodD); wash(c, R(D.x, D.y, D.w, D.h), P.basilD); edge(c, R(D.x, D.y, D.w, D.h), 2.5, 0.8); wash(c, R(D.x + 20, D.y + 24, D.w - 40, 90), P.ochreL);
    const w = R(S0.x + 270, S0.y - 300, 180, 170); wash(c, w, P.ochreL); edge(c, w, 3, 0.8); wash(c, R(S0.x + 355, S0.y - 300, 10, 170), P.woodD);
    wash(c, R(S0.x + 260, S0.y - 134, 200, 16), P.wood); wash(c, R(S0.x + 260, S0.y - 146, 200, 12), P.snow);
    wash(c, R(S0.x + 400, S0.y - S0.h - 140, 70, 110), P.brickD); }
  // sidewalk, road, snowbank in front
  wash(c, R(-200, 1180, 1500, 120), lg(c, 0, 1180, 0, 1300, [[0, '#d8dde0'], [1, '#b9c4cc']])); edge(c, seg(-200, 1300, 1300, 1300), 2.5, 0.7);
  wash(c, R(-200, 1300, 1500, 300), lg(c, 0, 1300, 0, 1600, [[0, '#8f8c84'], [1, '#6f6c66']]));
  c.fillStyle = 'rgba(251,251,245,0.7)'; for (let k = 0; k < 9; k++) c.fillRect(-100 + k * 160, 1440, 80, 8);
  { const p = new Path2D(); p.moveTo(-200, 1640); for (let x = -200; x <= 1300; x += 100) p.quadraticCurveTo(x + 50, 1580 + hash(x) * 40, x + 100, 1630 + hash(x + 7) * 20); p.lineTo(1300, 2100); p.lineTo(-200, 2100); p.closePath(); wash(c, p, lg(c, 0, 1580, 0, 2100, [[0, P.snow], [1, P.snowS]])); edge(c, p, 2, 0.4); }
}
const STRIP_R = [{ x0: -140, y0: -140, x1: 1220, y1: 2060 }, { x0: -140, y0: -2060, x1: 1220, y1: 140 }, { x0: -140, y0: -3980, x1: 1220, y1: -1780 }];
export function makeStrip(k) { return STRIP_R.map((r) => layer(paintStrip, k, r)); }
export function blitStrip(c, Ls, cy, z) { // draw only the storeys the camera can see
  const half = 960 / z + 40; for (let n = Ls.length - 1; n >= 0; n--) { const r = Ls[n].r; if (cy + half < r.y0 || cy - half > r.y1) continue; blit(c, Ls[n]); }
}

// ---------------------------------------------------------------- the head office tower (B4), climbed by an outside lift
export const TW = { x0: 330, x1: 790, base: 1180, roof: -1460, face: -1180, rail: 240, r: { x0: -140, y0: -2560, x1: 1220, y1: 2060 } };
function paintTower(c) {
  const r = TW.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, r.y1 - r.y0), lg(c, 0, r.y0, 0, 1200, [[0, '#3f6f96'], [0.45, P.skyD], [0.8, P.sky], [1, '#f2d9a8']]));
  for (const [x, y, s] of [[160, -1600, 1.2], [900, -1100, 1], [120, -500, 0.9], [960, 100, 1.1]]) { c.fillStyle = 'rgba(255,255,255,0.7)'; for (let k = 0; k < 5; k++) { c.beginPath(); c.arc(x + (k - 2) * 50 * s, y + Math.abs(k - 2) * 12 * s, (60 - Math.abs(k - 2) * 12) * s, 0, TAU); c.fill(); } }
  // far skyline
  for (let k = 0; k < 12; k++) { const x = -120 + k * 115, h = 160 + hash(k * 5) * 260; wash(c, R(x, TW.base - h, 100, h), 'rgba(122,106,160,0.55)'); }
  // the tower: cream with tomato bands, stepped crown
  const T = poly([[TW.x0, TW.base], [TW.x0, TW.roof + 120], [TW.x0 + 50, TW.roof + 120], [TW.x0 + 50, TW.roof + 40], [TW.x0 + 110, TW.roof + 40], [TW.x0 + 110, TW.roof], [TW.x1 - 110, TW.roof], [TW.x1 - 110, TW.roof + 40], [TW.x1 - 50, TW.roof + 40], [TW.x1 - 50, TW.roof + 120], [TW.x1, TW.roof + 120], [TW.x1, TW.base]], true, 0.4);
  wash(c, T, lg(c, TW.x0, 0, TW.x1, 0, [[0, '#fff3da'], [0.7, '#f1d9ad'], [1, '#d9b98a']])); edge(c, T, 3.5, 0.9);
  c.save(); c.clip(T);
  for (let y = TW.base - 140, row = 0; y > TW.roof + 160; y -= 120, row++) { wash(c, R(TW.x0, y - 8, TW.x1 - TW.x0, 12), P.tomato);
    for (let x = TW.x0 + 40; x < TW.x1 - 60; x += 86) { if (Math.abs(y - TW.face) < 70) continue; const w = R(x, y - 96, 50, 72); wash(c, w, hash(row * 13 + x) > 0.4 ? P.ochreL : P.skyD); edge(c, w, 1.8, 0.6); } }
  c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(TW.x1 - 70, TW.roof, 70, TW.base - TW.roof); c.restore();
  // the big door at the base
  wash(c, rrect(500, TW.base - 220, 120, 220, 50), P.woodD); edge(c, rrect(500, TW.base - 220, 120, 220, 50), 3, 0.85);
  // the lift rails on the right side
  for (const x of [TW.rail - 40, TW.rail + 40]) { wash(c, R(x - 6, TW.roof - 20, 12, TW.base - TW.roof + 20), P.greyD); }
  for (let y = TW.base; y > TW.roof; y -= 70) edge(c, seg(TW.rail - 40, y, TW.rail + 40, y - 70), 2, 0.5);
  // the street at the base
  wash(c, R(r.x0, TW.base, r.x1 - r.x0, 140), lg(c, 0, TW.base, 0, TW.base + 140, [[0, '#d9d2c2'], [1, '#bdb4a2']]));
  wash(c, R(r.x0, TW.base + 140, r.x1 - r.x0, 900), lg(c, 0, TW.base + 140, 0, 2060, [[0, '#8f8c84'], [1, '#5f5c56']]));
  c.fillStyle = 'rgba(251,251,245,0.7)'; for (let k = 0; k < 9; k++) c.fillRect(-100 + k * 160, 1500, 80, 8);
  for (const x of [60, 1010]) { wash(c, R(x - 7, TW.base - 260, 14, 330), P.greyD); const lp = rrect(x - 26, TW.base - 300, 52, 50, 14); wash(c, lp, P.ochreL); edge(c, lp, 2.5, 0.8); }
  for (let k = 0; k < 7; k++) { const x = -60 + k * 190; wash(c, R(x, 1640, 120, 18), 'rgba(251,251,245,0.5)'); }
}
export function makeTower(k) { return layer(paintTower, k, TW.r); }

// ---------------------------------------------------------------- the billboard on the hill (the lesson, the turn line, the lockup)
export const BB = { x0: 140, x1: 820, y0: 330, y1: 1010, legs: [250, 710], ground: 1200, r: { x0: -140, y0: -140, x1: 1220, y1: 2060 } };
function paintHill(c) {
  const r = BB.r;
  wash(c, R(r.x0, r.y0, r.x1 - r.x0, 1300), lg(c, 0, r.y0, 0, 1150, [[0, P.skyD], [0.6, P.sky], [1, '#f3e1b4']]));
  mountains(c, 1100, [[60, 380], [420, 300], [820, 420], [1120, 330]], P.violetL, P.snow, 71);
  const lake = poly([[-200, 1100], [1300, 1090], [1300, 1180], [-200, 1190]], true, 0.4); wash(c, lake, lg(c, 0, 1090, 0, 1190, [[0, P.lake], [1, P.lakeD]]));
  // the hill
  const h = new Path2D(); h.moveTo(-200, 1240); h.quadraticCurveTo(540, 1120, 1300, 1230); h.lineTo(1300, 2100); h.lineTo(-200, 2100); h.closePath(); wash(c, h, lg(c, 0, 1130, 0, 2100, [[0, P.basilL], [0.4, P.basil], [1, P.basilD]])); edge(c, h, 2.5, 0.6);
  const rr = rng(77); c.strokeStyle = 'rgba(36,87,58,0.5)'; c.lineWidth = 3; for (let k = 0; k < 220; k++) { const x = r.x0 + rr() * (r.x1 - r.x0), y = 1240 + rr() * 800; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (rr() - 0.5) * 10, y - 14 - rr() * 12); c.stroke(); }
  for (const [x, y, s] of [[-30, 1330, 1], [1040, 1300, 0.9], [960, 1500, 1.3], [60, 1560, 1.2]]) ptree(c, x, y, s * 1.6);
  // the billboard: legs, catwalk, frame; the panel is cream paper (its words are set live)
  for (const x of BB.legs) { wash(c, R(x - 16, BB.y1 - 40, 32, BB.ground - BB.y1 + 60), P.woodD); edge(c, R(x - 16, BB.y1 - 40, 32, BB.ground - BB.y1 + 60), 2.5, 0.8); }
  edge(c, seg(BB.legs[0], BB.y1 + 40, BB.legs[1], BB.ground - 20), 8, 0.7); edge(c, seg(BB.legs[1], BB.y1 + 40, BB.legs[0], BB.ground - 20), 8, 0.7);
  wash(c, R(BB.x0 - 30, BB.y1 + 10, BB.x1 - BB.x0 + 60, 22), P.wood); edge(c, R(BB.x0 - 30, BB.y1 + 10, BB.x1 - BB.x0 + 60, 22), 2.5, 0.8);
  const fr = R(BB.x0 - 26, BB.y0 - 26, BB.x1 - BB.x0 + 52, BB.y1 - BB.y0 + 52); wash(c, fr, P.basilD); edge(c, fr, 3.5, 0.9);
  const pn = R(BB.x0, BB.y0, BB.x1 - BB.x0, BB.y1 - BB.y0); wash(c, pn, lg(c, 0, BB.y0, 0, BB.y1, [[0, '#fff6e2'], [1, '#f1dfba']])); edge(c, pn, 3, 0.9);
  wash(c, R(BB.x0 + 14, BB.y0 + 14, BB.x1 - BB.x0 - 28, 10), P.tomato); wash(c, R(BB.x0 + 14, BB.y1 - 24, BB.x1 - BB.x0 - 28, 10), P.tomato);
  for (const x of [BB.x0 + 120, (BB.x0 + BB.x1) / 2, BB.x1 - 120]) { wash(c, R(x - 4, BB.y0 - 80, 8, 56), P.greyD); wash(c, poly([[x - 30, BB.y0 - 96], [x + 30, BB.y0 - 96], [x + 18, BB.y0 - 70], [x - 18, BB.y0 - 70]], true, 0.4), P.greyD); }
}
export function makeHill(k) { return layer(paintHill, k, BB.r); }
