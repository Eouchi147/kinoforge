// world.js: the paper world of "Up a flight of stairs". One tall cut-paper street in Vancouver, built on real depth
// layers: a sky flat, layered paper mountains, a far skyline, then the street itself: a narrow two storey building
// in cutaway (a drab flight of stairs behind a plain street door, the quiet shop upstairs), its two facade flats on
// strings (they fly out to open the house and drop back in to hide it), the neighbours, the wet road, rain.
// Coordinates: stage px, y down, sidewalk line at FLOOR. z is the depth the lamp sees; renderOrder follows z.
// Scaffolding (layers, flaps, strings, cards, text) is copied from ben-jerry/video/sets.js.
import * as THREE from 'three';
import { piece, put, brad, glowMaterial, painted, kraft, stripes, rng, rgb, shade, mixc, lerp, clamp, circle, ellipse, poly, rect, rrect, mk, ctx2d, TN } from './paper.js';

export const FLOOR = 1600;     // the sidewalk
export const UP = 980;         // the shop floor upstairs
export const BX0 = 120, BX1 = 960; // the building
// the stairs: 12 steps from the street door (bottom, right) up to the shop floor (top, left)
export const STAIR = { x0: 760, y0: FLOOR, n: 12, run: 41.5, rise: (FLOOR - UP) / 12 };
export const stepTop = (k) => FLOOR - STAIR.rise * (k + 1);              // tread k (0 = lowest)
export const stairY = (x) => { // ground height under x anywhere in the stairwell (stepped)
  if (x >= STAIR.x0) return FLOOR; const k = Math.floor((STAIR.x0 - x) / STAIR.run); return k >= STAIR.n ? UP : stepTop(k);
};
export const ST = {};
export function buildStocks() {
  ST.rainSky = painted([200, 206, 214], 11, { dir: 0.05, contrast: 0.05, strokes: 60, wid: [30, 90] });
  ST.cloud = kraft([214, 218, 224], 12, { fib: 120, laid: 0, mott: 0.08 });
  ST.mtnFar = painted([150, 164, 186], 13, { dir: 0.7, contrast: 0.1 });
  ST.mtnNear = painted([78, 100, 112], 14, { dir: 0.9, contrast: 0.12 });
  ST.snow = kraft([244, 244, 240], 15, { fib: 100, laid: 0, mott: 0.04 });
  ST.fir = painted([40, 72, 66], 16, { dir: 1.5, contrast: 0.18 });
  ST.firD = painted([28, 52, 50], 17, { dir: 1.4, contrast: 0.18 });
  ST.tower = painted([92, 104, 122], 18, { dir: 1.57, spread: 0.04, contrast: 0.08 });
  ST.towerD = painted([70, 80, 98], 19, { dir: 1.57, spread: 0.04, contrast: 0.08 });
  ST.stucco = kraft([186, 176, 160], 20, { fib: 260, laid: 0.0, mott: 0.1 });
  ST.stuccoD = kraft([150, 140, 126], 21, { fib: 260, laid: 0.0, mott: 0.1 });
  ST.brick = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(painted([134, 70, 54], 22, { dir: 0.1, contrast: 0.1 }), 0, 0); const r = rng(9); for (let y = 0, j = 0; y < TN; y += 24, j++) for (let x = (j % 2) * 26 - 26; x < TN; x += 52) { g.fillStyle = rgb(mixc([120, 60, 46], [164, 86, 64], r()), 0.85); g.fillRect(x + 2, y + 2, 48, 20); } return c; })();
  ST.brickG = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(painted([96, 104, 104], 23, { dir: 0.1, contrast: 0.1 }), 0, 0); const r = rng(10); for (let y = 0, j = 0; y < TN; y += 24, j++) for (let x = (j % 2) * 26 - 26; x < TN; x += 52) { g.fillStyle = rgb(mixc([84, 92, 94], [118, 126, 124], r()), 0.85); g.fillRect(x + 2, y + 2, 48, 20); } return c; })();
  ST.drab = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(kraft([150, 146, 112], 24, { fib: 200, mott: 0.14 }), 0, 0); g.fillStyle = 'rgba(96,92,62,0.32)'; for (let x = 0; x < TN; x += 32) g.fillRect(x, 0, 9, TN); const r = rng(3); for (let k = 0; k < 9; k++) { g.fillStyle = `rgba(110,90,50,${0.06 + 0.08 * r()})`; g.beginPath(); g.ellipse(r() * TN, r() * TN, 20 + 40 * r(), 30 + 70 * r(), 0, 0, 7); g.fill(); } return c; })();
  ST.stairWood = painted([112, 96, 80], 25, { dir: 0.0, spread: 0.04, contrast: 0.14, strokes: 100, wid: [5, 18] });
  ST.plaster = kraft([226, 218, 198], 26, { fib: 160, laid: 0.0, mott: 0.06 });
  ST.sage = painted([170, 182, 158], 27, { dir: 1.5, contrast: 0.06 });
  ST.boards = painted([176, 124, 80], 28, { dir: 0.0, spread: 0.03, contrast: 0.16, strokes: 120, wid: [6, 24], len: [300, 520] });
  ST.wood = painted([150, 100, 64], 29, { dir: 0.02, spread: 0.04, contrast: 0.14, strokes: 100, wid: [6, 20] });
  ST.woodD = painted([96, 64, 44], 30, { dir: 1.55, spread: 0.05, contrast: 0.14 });
  ST.cream = kraft([238, 230, 210], 31, { fib: 160, laid: 0.015 });
  ST.white = kraft([244, 240, 232], 32, { fib: 140, laid: 0.01 });
  ST.kraft = kraft([194, 152, 104], 33);
  ST.kraftD = kraft([150, 110, 74], 34);
  ST.black = painted([34, 34, 38], 35, { dir: 0.5, contrast: 0.18 });
  ST.char = painted([66, 68, 74], 36, { dir: 1.2, contrast: 0.14 });
  ST.steel = painted([150, 156, 162], 37, { dir: 1.57, spread: 0.03, contrast: 0.12, wid: [4, 14] });
  ST.door = painted([92, 106, 112], 38, { dir: 1.57, spread: 0.04, contrast: 0.12 });
  ST.asphalt = painted([52, 56, 64], 39, { dir: 0.02, spread: 0.05, contrast: 0.16, strokes: 120, wid: [10, 50] });
  ST.concrete = kraft([170, 168, 160], 40, { fib: 200, mott: 0.1 });
  ST.green = painted([62, 112, 76], 41, { dir: 0.9, contrast: 0.16 });
  ST.greenL = painted([112, 150, 86], 42, { dir: 1.1, contrast: 0.14 });
  ST.leaf = painted([84, 128, 70], 43, { dir: 1.2, contrast: 0.18 });
  ST.terra = painted([184, 104, 70], 44, { dir: 0.4, contrast: 0.12 });
  ST.sign = painted([38, 104, 76], 45, { dir: 0.05, contrast: 0.08 });
  ST.coral = painted([222, 88, 76], 46, { dir: 0.2, contrast: 0.1 });
  ST.teal = painted([52, 140, 142], 47, { dir: 0.3, contrast: 0.1 });
  ST.plum = painted([110, 62, 104], 48, { dir: 0.3, contrast: 0.1 });
  ST.mustard = painted([226, 172, 62], 49, { dir: 0.4, contrast: 0.1 });
  ST.heather = kraft([150, 152, 160], 50, { fib: 500, mott: 0.06 });
  ST.navy = painted([40, 50, 84], 51, { dir: 0.6, contrast: 0.12 });
  ST.salonWall = painted([214, 198, 176], 52, { dir: 1.5, contrast: 0.06 });
  ST.awning = stripes(painted([236, 230, 214], 53, { dir: 0.02, contrast: 0.05 }), [46, 120, 124], { pitch: 56, w: 28, a: 0.95 });
  ST.awningL = stripes(painted([236, 230, 214], 54, { dir: 0.02, contrast: 0.05 }), [170, 70, 52], { pitch: 48, w: 24, a: 0.95 });
  ST.fabric = painted([70, 80, 96], 55, { dir: 0.2, contrast: 0.1 });
  ST.yellowCoat = painted([232, 190, 60], 56, { dir: 0.4, contrast: 0.1 });
}

// ------------------------------------------------------------------ scaffolding (from ben-jerry/video/sets.js)
export const LAYERS = {};
export function makeLayers(S) { LAYERS.back = S.layer(S.G.bg, -130); LAYERS.deco = S.layer(S.G.bg, -118); LAYERS.cab = S.layer(S.G.bg, -104); LAYERS.mid = S.layer(S.G.mid, 0); LAYERS.front = S.layer(S.G.fg, 130); }
const wrap = (parent, px, py) => { const outer = new THREE.Group(), inner = new THREE.Group(); outer.position.set(px, -py, 0); inner.position.set(-px, py, 0); outer.add(inner); parent.add(outer); outer.userData.base = [px, -py, 0]; return { outer, inner }; };
export function addTo(cont, m, x = 0, y = 0, rot = 0, dz = 0, sx = 1, sy = 1) { put(m, x, y, rot, dz, sx, sy); cont.add(m); return m; }
export function flap(cont, py, px = 540) { return wrap(cont, px, py); }      // hinged on the line y = py (fold) or turned about x = px
export function foldFlap(f, a) { f.outer.rotation.x = a; f.outer.visible = a > -1.565; }
export function hang(cont, m, attach = [[-100, 0], [100, 0]], dz = 0, col = [236, 228, 208]) {
  const g = new THREE.Group(); cont.add(g); g.add(m); m.position.z = dz; m.renderOrder = dz;
  for (const [ax, ay] of attach) { const s = piece({ d: rect(-1.3, -2400, 2.6, 2400), fill: col, res: 1, coreW: 0, edge: 'none', shadow: true }); put(s, ax, ay, 0, dz - 0.1); g.add(s); }
  return g;
}
export function placeHang(g, x, y, rot = 0, s = 1) { g.position.x = x; g.position.y = -y; g.rotation.z = -rot; g.scale.set(s, s, 1); }
export function text(g, s, x, y, { font = '700 40px "Playfair Display"', fill = 'rgb(40,30,24)', align = 'center', base = 'alphabetic', ls = 0, shadow = null } = {}) {
  g.save(); g.font = font; g.textAlign = align; g.textBaseline = base; g.letterSpacing = ls + 'px';
  if (shadow) { g.fillStyle = shadow; g.fillText(s, x + 2, y + 2); }
  g.fillStyle = fill; g.fillText(s, x, y); g.restore();
}
export function makeCard(lines, { w = 360, h = 110, font = '700 46px "Playfair Display"', fill = 'rgb(40,30,24)', stock = ST.cream, lh = 52, border = 'rgba(176,70,56,0.7)', y0 = null } = {}) {
  return piece({ d: rrect(-w / 2, 0, w, h, 8), stock, res: 3.5, prot: 0, paint: (g) => {
    g.strokeStyle = border; g.lineWidth = 2.4; g.strokeRect(-w / 2 + 9, 9, w - 18, h - 18);
    const fonts = Array.isArray(font) ? font : lines.map(() => font), fills = Array.isArray(fill) ? fill : lines.map(() => fill);
    const yy = y0 === null ? h / 2 - (lines.length - 1) * lh / 2 + 15 : y0;
    lines.forEach((s, k) => text(g, s, 0, yy + k * lh, { font: fonts[k], fill: fills[k] }));
    for (const x of [-w / 2 + 22, w / 2 - 22]) { g.fillStyle = 'rgba(80,60,40,0.5)'; g.beginPath(); g.arc(x, 18, 4, 0, 7); g.fill(); }
  } });
}
const glow = (m, op = 1) => { m.material = glowMaterial(m.userData.tex); m.material.opacity = op; m.castShadow = false; return m; };

// ------------------------------------------------------------------ garments, racks, mats, umbrellas
const GCOL = [['coral', [222, 88, 76]], ['black', [34, 34, 38]], ['teal', [52, 140, 142]], ['heather', [150, 152, 160]], ['plum', [110, 62, 104]], ['char', [66, 68, 74]], ['mustard', [226, 172, 62]]];
export function garment(kind, k, seed) {
  const [sk, col] = GCOL[k % GCOL.length];
  const d = kind === 'leg' ? 'M -26 0 L 26 0 L 30 150 L 8 150 L 2 34 L -4 34 L -10 150 L -32 150 Z'
    : kind === 'tank' ? 'M -16 0 Q 0 14 16 0 L 22 0 Q 22 22 34 30 L 34 120 L -34 120 L -34 30 Q -22 22 -22 0 Z'
      : 'M -14 0 Q 0 12 14 0 L 40 10 L 62 66 L 46 74 L 34 44 L 34 126 L -34 126 L -34 44 L -46 74 L -62 66 L -40 10 Z';
  return piece({ d, stock: ST[sk], res: 2, seed, pivot: [0, -18], paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.10)'; g.fillRect(-60, 0, 26, 160); g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(-60, kind === 'leg' ? 20 : 110, 130, 4); if (kind === 'leg') { g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(-26, 0, 52, 10); } },
    over: (g) => { g.strokeStyle = 'rgb(160,164,170)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-30, 2); g.lineTo(0, -10); g.lineTo(30, 2); g.stroke(); g.beginPath(); g.arc(0, -15, 5, -3.6, 0.6); g.stroke(); } });
}
// a rolling clothes rack: its group origin sits on the floor at the rack's centre; garments swing from the rail
export function makeRack(cont, z, seed, n = 5, w = 230) {
  const g = new THREE.Group(); cont.add(g); g.position.z = z;
  const part = (m, x, y, dz) => { put(m, x, y, 0, z + dz); m.position.z = dz; g.add(m); return m; };
  for (const x of [-w / 2, w / 2]) { part(piece({ d: rect(-4, -300, 8, 286), stock: ST.steel, res: 2 }), x, 0, 0.2); part(piece({ d: circle(0, 0, 10, 14), stock: ST.black, res: 2 }), x, -9, 0.3); }
  part(piece({ d: rect(-w / 2 - 14, -306, w + 28, 9), stock: ST.steel, res: 2 }), 0, 0, 0.25); part(piece({ d: rect(-w / 2 - 6, -30, w + 12, 8), stock: ST.steel, res: 2 }), 0, 0, 0.25);
  const items = [];
  for (let k = 0; k < n; k++) { const kind = ['top', 'leg', 'tank', 'top', 'leg', 'tank'][(k + seed) % 6]; const m = garment(kind, k + seed, seed * 10 + k); const x = -w / 2 + 24 + k * (w - 48) / Math.max(1, n - 1); part(m, x, -296, 0.1 + k * 0.01); items.push({ m, x, ph: k * 1.7 + seed }); }
  return { g, items, w, z, swing: 0 };
}
export function poseRack(R, x, y, t, kick = 0, rot = 0) {
  R.g.position.x = x; R.g.position.y = -y; R.g.rotation.z = -rot;
  for (const it of R.items) { it.m.position.x = it.x; it.m.position.y = 296; it.m.rotation.z = -(0.025 * Math.sin(t * 1.6 + it.ph) + kick * Math.sin(t * 9 + it.ph) * 0.5 + kick * 0.4); }
}
// a yoga mat seen from the side: a flat strip that unrolls from a roll (u = 0 rolled, 1 flat)
export function makeMat(cont, st, z, len = 210) {
  const g = new THREE.Group(); cont.add(g); g.position.z = z;
  const strip = piece({ d: rect(0, -9, len, 9), stock: st, res: 2, pivot: [0, 0], paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(0, -9, len, 2.5); } }); strip.position.z = 0; g.add(strip);
  const roll = piece({ d: circle(0, 0, 18, 22), stock: st, res: 3, paint: (g2) => { g2.strokeStyle = 'rgba(0,0,0,0.3)'; g2.lineWidth = 1.6; g2.beginPath(); for (let a = 0; a < 14; a += 0.2) { const r = 2 + a * 1.1; g2.lineTo(r * Math.cos(a), r * Math.sin(a)); } g2.stroke(); } });
  roll.position.z = 0.2; g.add(roll);
  return { g, strip, roll, len, z };
}
export function poseMat(M, x, y, u, dir = 1) {
  const L = M.len * clamp(u, 0, 1), r = lerp(18, 6, clamp(u, 0, 1));
  M.g.position.set(x, -y, M.z); M.g.scale.x = dir;
  M.strip.scale.x = Math.max(0.001, L / M.len); M.strip.visible = L > 1;
  M.roll.position.set(L, r, 0.2); M.roll.scale.setScalar(r / 18); M.roll.rotation.z = -L / Math.max(4, r); M.roll.visible = u < 0.999;
}
// a rolled mat carried under the arm (a short cylinder from the side)
export function rolledMat(st) { return piece({ d: rrect(-70, -17, 140, 34, 16), stock: st, res: 2.5, paint: (g) => { g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(-70, 8, 140, 9); g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 2; g.beginPath(); g.ellipse(64, 0, 6, 15, 0, 0, 7); g.stroke(); } }); }
export function umbrella(st, seed) {
  const g = new THREE.Group();
  const can = piece({ d: 'M -150 0 Q -140 -96 0 -110 Q 140 -96 150 0 Q 125 -16 100 0 Q 75 -16 50 0 Q 25 -16 0 0 Q -25 -16 -50 0 Q -75 -16 -100 0 Q -125 -16 -150 0 Z', stock: st, res: 1.5, seed, paint: (g2) => { g2.strokeStyle = 'rgba(0,0,0,0.25)'; g2.lineWidth = 2; for (const x of [-100, -50, 0, 50, 100]) { g2.beginPath(); g2.moveTo(0, -108); g2.lineTo(x, -4); g2.stroke(); } g2.fillStyle = 'rgba(255,255,255,0.14)'; g2.beginPath(); g2.ellipse(-50, -70, 50, 16, -0.3, 0, 7); g2.fill(); } });
  const shaft = piece({ d: rect(-2.5, -120, 5, 250) + 'M -2.5 128 Q -2 152 -22 150 L -22 144 Q -8 146 -8 128 Z', fill: [40, 36, 34], res: 2, coreW: 0 });
  put(can, 0, 0, 0, 0.2); put(shaft, 0, 0, 0, 0.1); g.add(shaft, can); g.userData.parts = [can, shaft];
  return g;
}

// ------------------------------------------------------------------ the world
export function buildWorld() {
  const H = {};
  const BK = LAYERS.back, DC = LAYERS.deco, CB = LAYERS.cab, M = LAYERS.mid, F = LAYERS.front;
  // ---- sky: one painted flat (self lit, tinted per hour), stars, the sun and moon on strings, torn clouds
  H.sky = glow(addTo(BK, piece({ d: rect(-2600, -3400, 5800, 6200), fill: [255, 255, 255], edge: 'none', coreW: 0, res: 0.12, shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, -2600, 0, 1500); gr.addColorStop(0, 'rgb(150,150,156)'); gr.addColorStop(0.7, 'rgb(236,236,240)'); gr.addColorStop(1, 'rgb(255,255,255)'); g.fillStyle = gr; g.fillRect(-2600, -3400, 5800, 6200); const r = rng(2); g.fillStyle = 'rgba(255,255,255,0.08)'; for (let k = 0; k < 60; k++) { g.beginPath(); g.ellipse(-2400 + r() * 5400, -3000 + r() * 4200, 200 + r() * 400, 30 + r() * 60, 0, 0, 7); g.fill(); } } }), 0, 0, 0, -2));
  H.stars = glow(addTo(BK, piece({ d: rect(-2400, -2600, 5400, 3200), fill: [255, 255, 255], edge: 'none', coreW: 0, res: 0.4, shadow: false, paint: (g) => { g.clearRect(-2400, -2600, 5400, 3200); const r = rng(4); for (let k = 0; k < 420; k++) { g.fillStyle = `rgba(255,248,220,${0.4 + 0.6 * r()})`; g.beginPath(); g.arc(-2400 + r() * 5400, -2600 + r() * 3200, 2 + r() * 4, 0, 7); g.fill(); } } }), 0, 0, 0, -1.5), 0);
  H.moon = hang(BK, piece({ d: circle(0, 0, 70, 40) + circle(30, -18, 60, 40), rule: 'evenodd', stock: ST.cream, res: 2 }), [[0, -70]], -1, [210, 210, 220]);
  H.sun = hang(BK, piece({ d: circle(0, 0, 90, 44), stock: ST.mustard, res: 2, paint: (g) => { g.fillStyle = 'rgba(255,240,180,0.6)'; g.beginPath(); g.arc(-22, -22, 36, 0, 7); g.fill(); } }), [[0, -90]], -1.1, [220, 200, 150]);
  H.clouds = [];
  for (const [x, y, s] of [[-500, -260, 1.6], [400, -480, 1.9], [1300, -200, 1.5], [150, 120, 1.2], [900, 240, 1.0], [-900, 300, 1.4], [1800, 60, 1.3]]) H.clouds.push(addTo(BK, piece({ d: `M ${-120 * s} 0 Q ${-130 * s} ${-50 * s} ${-70 * s} ${-56 * s} Q ${-44 * s} ${-110 * s} ${10 * s} ${-92 * s} Q ${50 * s} ${-126 * s} ${92 * s} ${-70 * s} Q ${136 * s} ${-64 * s} ${126 * s} 0 Z`, stock: ST.cloud, edge: 'torn', res: 1 }), x, y, 0, 1));
  H.clouds.forEach((c, k) => { c.userData.x0 = c.position.x; c.userData.k = k; });
  // ---- the mountains across the water: two ranges of torn paper with snow caps, and a band of sea
  const ridge = (seed, y0, amp, n) => { const r = rng(seed); let s = `M -2600 1400 L -2600 ${y0} `; for (let k = 0; k <= n; k++) { const x = -2600 + k * 5800 / n; s += `L ${x.toFixed(0)} ${(y0 - amp * (0.4 + 0.6 * r()) * (k % 2 ? 1 : 0.55)).toFixed(0)} `; } return s + 'L 3200 1400 Z'; };
  H.mtnFar = addTo(DC, piece({ d: ridge(5, 120, 520, 18), stock: ST.mtnFar, edge: 'torn', res: 0.35, prot: 0, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.75)'; const r = rng(6); for (let k = 0; k < 18; k++) { const x = -2600 + k * 5800 / 18; g.beginPath(); g.moveTo(x - 100, -150 + r() * 40); g.lineTo(x, -380 - r() * 60); g.lineTo(x + 110, -140 + r() * 40); g.fill(); } } }), 0, 0, 0, 0);
  H.mtnNear = addTo(DC, piece({ d: ridge(8, 420, 380, 14), stock: ST.mtnNear, edge: 'torn', res: 0.35 }), 0, 0, 0, 1);
  H.sea = addTo(DC, piece({ d: rect(-2600, 420, 5800, 1000), fill: [96, 120, 138], res: 0.3, paint: (g) => { g.fillStyle = 'rgba(220,230,240,0.25)'; const r = rng(7); for (let k = 0; k < 90; k++) g.fillRect(-2600 + r() * 5800, 440 + r() * 300, 40 + r() * 120, 3); } }), 0, 0, 0, 2);
  // ---- the far city: towers and firs, windows that light at night
  H.towers = addTo(CB, piece({ d: (() => { const r = rng(11); let s = ''; for (let x = -2400; x < 3200; x += 120 + r() * 140) { const w = 90 + r() * 120, top = 120 + r() * 520; s += rect(x, top, w, 1400 - top); } return s; })(), stock: ST.tower, res: 0.3, prot: 0 }), 0, 0, 0, 0);
  H.towerLights = glow(addTo(CB, piece({ d: rect(-2400, 100, 5600, 1300), fill: [255, 214, 140], edge: 'none', coreW: 0, res: 0.25, shadow: false, paint: (g) => { g.clearRect(-2400, 100, 5600, 1300); const r = rng(11); for (let x = -2400; x < 3200; x += 120 + r() * 140) { const w = 90 + r() * 120, top = 120 + r() * 520; for (let y = top + 30; y < 1360; y += 46) for (let xx = x + 14; xx < x + w - 16; xx += 30) if (r() < 0.35) { g.fillStyle = `rgba(255,${200 + r() * 40},${120 + r() * 60},0.9)`; g.fillRect(xx, y, 14, 20); } } } }), 0, 0, 0, 0.5), 0);
  H.firs = addTo(CB, piece({ d: (() => { const r = rng(12); let s = ''; for (let x = -2400; x < 3200; x += 70 + r() * 90) { const h = 240 + r() * 260, w = 70 + r() * 50, b = 1250 + r() * 60; s += `M ${x - w} ${b} L ${x} ${b - h} L ${x + w} ${b} Z `; } return s; })(), stock: ST.firD, res: 0.4 }), 0, 0, 0, 1);

  // ================================================================ the street (mid layer)
  // the neighbours: a tall brick block on the left with a busy lit shop, a low block on the right (the salon of the last beat)
  addTo(M, piece({ d: rect(-1300, -420, 1430, 2040), stock: ST.brick, res: 0.6, prot: 0, paint: (g) => { g.fillStyle = 'rgba(30,20,20,0.18)'; for (let y = -300; y < 1000; y += 300) g.fillRect(-1300, y, 1430, 14); } }), 0, 0, 0, -44);
  H.leftWins = [];
  for (let fl = 0; fl < 4; fl++) for (let k = 0; k < 4; k++) { const x = -1180 + k * 300, y = -300 + fl * 300; addTo(M, piece({ d: rect(x, y, 150, 190), stock: ST.navy, res: 0.8 }), 0, 0, 0, -43.6); const w = glow(addTo(M, piece({ d: rect(x + 8, y + 8, 134, 174), fill: [255, 206, 130], res: 0.4, coreW: 0, edge: 'none', shadow: false, paint: (g) => { g.fillStyle = 'rgba(170,110,60,0.5)'; g.fillRect(x + 8, y + 120, 134, 62); } }), 0, 0, 0, -43.5), 0); w.userData.on = rng(fl * 7 + k)() < 0.55; H.leftWins.push(w); addTo(M, piece({ d: rect(x - 10, y + 186, 170, 16), stock: ST.stucco, res: 1 }), 0, 0, 0, -43.4); }
  // left ground floor: a lit shop window full of goods (no words), a striped awning
  addTo(M, piece({ d: rect(-1300, 1080, 1430, 520), stock: ST.brickG, res: 0.6, prot: 0 }), 0, 0, 0, -43.8);
  H.leftShop = glow(addTo(M, piece({ d: rect(-760, 1200, 780, 330), fill: [255, 226, 170], res: 0.7, paint: (g) => { g.fillStyle = 'rgb(250,226,176)'; g.fillRect(-760, 1200, 780, 330); const r = rng(14); for (let s = 0; s < 3; s++) { g.fillStyle = 'rgb(150,100,70)'; g.fillRect(-740, 1300 + s * 80, 740, 8); for (let x = -730; x < 0; x += 30 + r() * 20) { g.fillStyle = rgb(mixc([200, 80, 60], [60, 120, 150], r())); g.fillRect(x, 1300 + s * 80 - 30 - r() * 20, 20, 50); } } g.fillStyle = 'rgba(80,50,40,0.5)'; for (let k = 0; k < 3; k++) { const x = -600 + k * 220; g.beginPath(); g.arc(x, 1300, 28, 0, 7); g.fill(); g.fillRect(x - 36, 1320, 72, 210); } } }), 0, 0, 0, -43.7), 1);
  for (const [x, y, w, h] of [[-780, 1180, 820, 22], [-780, 1520, 820, 22], [-780, 1180, 22, 360], [18, 1180, 22, 360], [-380, 1180, 14, 360]]) addTo(M, piece({ d: rect(x, y, w, h), stock: ST.black, res: 1.2 }), 0, 0, 0, -43.2);
  addTo(M, piece({ d: (() => { let p = 'M -800 1090 L 60 1090 L 80 1170 '; for (let x = 80; x > -820; x -= 60) p += `Q ${x - 30} 1196 ${x - 60} 1170 `; return p + 'Z'; })(), stock: ST.awningL, res: 0.9, prot: 0 }), 0, 0, 0, -42.8);
  // the right neighbour: the salon (a present-day small business in the last beat), awning, barber pole, upstairs flat
  addTo(M, piece({ d: rect(950, 560, 1500, 545), stock: ST.stuccoD, res: 0.6, prot: 0 }), 0, 0, 0, -44);
  addTo(M, piece({ d: rect(940, 520, 1520, 60), stock: ST.woodD, res: 0.8 }), 0, 0, 0, -43.9);
  H.rightWins = []; for (let k = 0; k < 3; k++) { const x = 1060 + k * 300; addTo(M, piece({ d: rect(x, 680, 170, 220), stock: ST.navy, res: 0.8 }), 0, 0, 0, -43.6); const w = glow(addTo(M, piece({ d: rect(x + 8, 688, 154, 204), fill: [255, 210, 140], res: 0.4, coreW: 0, edge: 'none', shadow: false }), 0, 0, 0, -43.5), 0); w.userData.on = k !== 1; H.rightWins.push(w); }
  H.salonIn = addTo(M, piece({ d: rect(1040, 1150, 620, 380), stock: ST.salonWall, res: 0.9, paint: (g) => { // a present-day studio and shop: mirror wall, mats, a rail of clothes, a desk
    g.fillStyle = 'rgb(176,124,80)'; g.fillRect(1040, 1470, 620, 60); g.fillStyle = 'rgba(60,40,20,0.3)'; for (let x = 1040; x < 1660; x += 50) g.fillRect(x, 1470, 2, 60);
    g.fillStyle = 'rgb(138,160,172)'; g.fillRect(1060, 1180, 330, 240); g.fillStyle = 'rgba(70,90,100,0.5)'; g.fillRect(1060, 1360, 330, 60); g.fillStyle = 'rgba(222,88,76,0.6)'; g.fillRect(1090, 1395, 80, 6); g.fillStyle = 'rgba(52,140,142,0.6)'; g.fillRect(1200, 1395, 80, 6); g.strokeStyle = 'rgb(150,120,80)'; g.lineWidth = 6; g.strokeRect(1060, 1180, 330, 240); g.fillStyle = 'rgba(255,255,255,0.4)'; g.fillRect(1090, 1190, 18, 220); g.fillRect(1260, 1190, 10, 220);
    [[1080, 'rgb(222,88,76)'], [1180, 'rgb(52,140,142)'], [1280, 'rgb(110,62,104)']].forEach(([x, c]) => { g.fillStyle = c; g.fillRect(x, 1462, 90, 8); });
    g.fillStyle = 'rgb(150,156,162)'; g.fillRect(1420, 1250, 160, 6); g.fillRect(1420, 1250, 5, 220); g.fillRect(1575, 1250, 5, 220);
    ['rgb(34,34,38)', 'rgb(222,88,76)', 'rgb(150,152,160)', 'rgb(52,140,142)'].forEach((c, k) => { g.fillStyle = c; g.beginPath(); g.moveTo(1436 + k * 36, 1262); g.lineTo(1462 + k * 36, 1262); g.lineTo(1466 + k * 36, 1360); g.lineTo(1432 + k * 36, 1360); g.fill(); });
    g.fillStyle = 'rgb(84,128,70)'; g.beginPath(); g.ellipse(1620, 1400, 26, 56, 0, 0, 7); g.fill(); g.fillStyle = 'rgb(184,104,70)'; g.fillRect(1602, 1440, 36, 34);
  } }), 0, 0, 0, -46);
  H.salonGlow = glow(addTo(M, piece({ d: rect(1040, 1150, 620, 380), fill: [255, 214, 150], res: 0.3, coreW: 0, edge: 'none', shadow: false }), 0, 0, 0, -45.9), 0);
  addTo(M, piece({ d: rect(950, 1100, 1500, 500) + rect(1040, 1150, 620, 380) + rect(1720, 1200, 140, 400), rule: 'evenodd', stock: ST.brickG, res: 0.6, prot: 0 }), 0, 0, 0, -43);
  for (const [x, y, w, h] of [[1030, 1140, 640, 16], [1030, 1520, 640, 20], [1030, 1140, 16, 400], [1654, 1140, 16, 400], [1710, 1190, 160, 14], [1710, 1190, 14, 410], [1856, 1190, 14, 410]]) addTo(M, piece({ d: rect(x, y, w, h), stock: ST.cream, res: 1.2 }), 0, 0, 0, -42.6);
  H.salonDoor = addTo(M, piece({ d: rect(1724, 1204, 132, 396), stock: ST.door, res: 1, paint: (g) => { g.fillStyle = 'rgba(255,220,160,0.55)'; g.fillRect(1740, 1230, 100, 200); } }), 0, 0, 0, -42.8);
  addTo(M, piece({ d: rect(1040, 1150, 620, 380), fill: [255, 255, 255], res: 0.5, coreW: 0, shadow: false, edge: 'none', paint: (g) => { g.clearRect(1030, 1140, 640, 400); g.fillStyle = 'rgba(255,255,255,0.16)'; g.beginPath(); g.moveTo(1100, 1150); g.lineTo(1190, 1150); g.lineTo(1110, 1530); g.lineTo(1070, 1530); g.fill(); g.beginPath(); g.moveTo(1450, 1150); g.lineTo(1490, 1150); g.lineTo(1420, 1530); g.lineTo(1400, 1530); g.fill(); } }), 0, 0, 0, -42.7);
  addTo(M, piece({ d: (() => { let p = 'M 1010 1040 L 1690 1040 L 1712 1112 '; for (let x = 1712; x > 990; x -= 51.5) p += `Q ${x - 26} 1138 ${x - 51.5} 1112 `; return p + 'Z'; })(), stock: ST.awning, res: 0.9, prot: 0 }), 0, 0, 0, -42.4);
  H.pole = null;
  // ---- our building: the shell (roof, cornice, side walls), seen in cutaway
  addTo(M, piece({ d: rect(BX0 - 30, 330, BX1 - BX0 + 60, 56), stock: ST.stuccoD, res: 1, paint: (g) => { g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(BX0 - 30, 376, BX1 - BX0 + 60, 10); for (let x = BX0 - 20; x < BX1 + 30; x += 34) { g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(x, 336, 20, 14); } } }), 0, 0, 0, -10);
  addTo(M, piece({ d: rect(BX0, 386, BX1 - BX0, 34), stock: ST.woodD, res: 1 }), 0, 0, 0, -11);
  addTo(M, piece({ d: 'M 760 330 L 760 250 L 840 250 L 840 330 Z M 780 250 L 780 220 L 820 220 L 820 250 Z', stock: ST.steel, res: 1.5 }), 0, 0, 0, -11.5);
  addTo(M, piece({ d: rect(BX0 - 24, 386, 24, FLOOR - 386), stock: ST.stuccoD, res: 1 }), 0, 0, 0, -9);
  addTo(M, piece({ d: rect(BX1, 386, 24, FLOOR - 386), stock: ST.stuccoD, res: 1 }), 0, 0, 0, -9);
  // ---- upstairs: the quiet shop
  H.backWall = addTo(M, piece({ d: rect(BX0, 420, BX1 - BX0, UP - 420) + rect(330, 520, 180, 270) + rect(700, 520, 180, 270), rule: 'evenodd', stock: ST.sage, res: 1, prot: 0, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.18)'; g.fillRect(BX0, 860, BX1 - BX0, 6); g.fillStyle = 'rgba(80,70,50,0.16)'; g.fillRect(BX0, 866, BX1 - BX0, UP - 866); } }), 0, 0, 0, -30);
  H.winSky = glow(addTo(M, piece({ d: rect(320, 510, 570, 290), fill: [255, 255, 255], res: 0.6, coreW: 0, edge: 'none', shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, 510, 0, 800); gr.addColorStop(0, 'rgb(200,200,210)'); gr.addColorStop(1, 'rgb(255,255,255)'); g.fillStyle = gr; g.fillRect(320, 510, 570, 290); } }), 0, 0, 0, -34));
  H.winHills = addTo(M, piece({ d: 'M 320 800 L 320 720 Q 400 650 470 700 Q 560 610 650 690 Q 740 640 800 700 Q 850 670 890 690 L 890 800 Z', stock: ST.mtnNear, res: 1, edge: 'torn' }), 0, 0, 0, -33.5);
  H.winSun = addTo(M, piece({ d: circle(0, 0, 34, 30), stock: ST.mustard, res: 2 }), 0, 0, 0, -33.8);
  H.winMoon = addTo(M, piece({ d: circle(0, 0, 28, 30) + circle(12, -8, 24, 30), rule: 'evenodd', stock: ST.cream, res: 2 }), 0, 0, 0, -33.7);
  H.winRain = glow(addTo(M, piece({ d: rect(320, 510, 570, 290), fill: [255, 255, 255], res: 1, coreW: 0, edge: 'none', shadow: false, paint: (g) => { g.clearRect(320, 510, 570, 290); const r = rng(21); g.strokeStyle = 'rgba(230,236,246,0.5)'; g.lineWidth = 1.6; for (let k = 0; k < 70; k++) { const x = 320 + r() * 570, y = 510 + r() * 290; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 3, y + 14 + r() * 10); g.stroke(); } } }), 0, 0, 0, -33.2), 0);
  for (const x0 of [330, 700]) { for (const [x, y, w, h] of [[x0 - 14, 506, 208, 16], [x0 - 14, 786, 208, 22], [x0 - 14, 506, 16, 300], [x0 + 178, 506, 16, 300], [x0 + 84, 514, 12, 276], [x0, 646, 180, 10]]) addTo(M, piece({ d: rect(x, y, w, h), stock: ST.white, res: 1.5 }), 0, 0, 0, -29.5); }
  H.clock = { x: 920, y: 470 }; addTo(M, piece({ d: circle(0, 0, 30, 30), stock: ST.cream, res: 3, paint: (g) => { g.strokeStyle = 'rgb(60,50,40)'; g.lineWidth = 3; g.beginPath(); g.arc(0, 0, 27, 0, 7); g.stroke(); for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6; g.fillStyle = 'rgb(60,50,40)'; g.fillRect(22 * Math.cos(a) - 1.5, 22 * Math.sin(a) - 1.5, 3, 3); } } }), 920, 470, 0, -28);
  H.clockH = addTo(M, piece({ d: rect(-2.5, -16, 5, 18), fill: [50, 40, 34], res: 3, coreW: 0 }), 920, 470, 0, -27.8); H.clockM = addTo(M, piece({ d: rect(-1.6, -24, 3.2, 26), fill: [50, 40, 34], res: 3, coreW: 0 }), 920, 470, 0, -27.7);
  // wall shelves of folded clothes, a tall mirror, a counter with a till and bell, a plant, two pendant lamps
  for (let s = 0; s < 3; s++) { addTo(M, piece({ d: rect(140, 640 + s * 90, 160, 10), stock: ST.wood, res: 1.5 }), 0, 0, 0, -27); for (let k = 0; k < 3; k++) addTo(M, piece({ d: rrect(150 + k * 50, 600 + s * 90, 44, 40, 4), stock: [ST.coral, ST.char, ST.teal, ST.heather, ST.plum, ST.black, ST.mustard, ST.coral, ST.teal][s * 3 + k], res: 2, paint: (g) => { g.fillStyle = 'rgba(0,0,0,0.16)'; for (let y = 610; y < 1000; y += 10) g.fillRect(140, y + s * 90, 200, 2); } }), 0, 0, 0, -26.8 + k * 0.01); }
  addTo(M, piece({ d: rrect(560, 560, 80, 300, 30), stock: ST.wood, res: 1.5 }), 0, 0, 0, -28.5);
  addTo(M, piece({ d: rrect(570, 570, 60, 280, 24), fill: [196, 210, 214], res: 1.5, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.4)'; g.beginPath(); g.moveTo(580, 600); g.lineTo(600, 590); g.lineTo(590, 840); g.lineTo(578, 840); g.fill(); } }), 0, 0, 0, -28.4);
  H.counter = addTo(M, piece({ d: rect(790, 830, 160, 150), stock: ST.wood, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(0,0,0,0.14)'; g.fillRect(800, 860, 140, 4); g.strokeStyle = 'rgba(60,40,20,0.35)'; g.lineWidth = 3; g.strokeRect(805, 870, 130, 96); } }), 0, 0, 0, -14);
  addTo(M, piece({ d: rect(780, 818, 180, 16), stock: ST.woodD, res: 1.5 }), 0, 0, 0, -13.9);
  addTo(M, piece({ d: 'M 820 818 L 820 780 L 880 780 L 890 818 Z M 830 780 L 836 760 L 874 760 L 880 780 Z', stock: ST.char, res: 2 }), 0, 0, 0, -13.8);
  H.bell = addTo(M, piece({ d: 'M -12 0 Q -12 -20 0 -22 Q 12 -20 12 0 Z M -3 -22 L 3 -22 L 3 -28 L -3 -28 Z', fill: [214, 170, 70], res: 3 }), 920, 818, 0, -13.7);
  addTo(M, piece({ d: 'M -34 0 L 34 0 L 28 -64 L -28 -64 Z', stock: ST.terra, res: 2 }), 158, UP, 0, -15);
  for (let k = 0; k < 7; k++) addTo(M, piece({ d: ellipse(0, -30, 22, 34, 0), stock: k % 2 ? ST.green : ST.leaf, res: 2, edge: 'torn' }), 158 + (k - 3) * 10, UP - 90 - (k % 3) * 40 - (k === 3 ? 60 : 0), (k - 3) * 0.32, -15.2 + k * 0.01);
  H.lamps = [];
  for (const x of [440, 760]) { addTo(M, piece({ d: rect(-1.5, 0, 3, 150), fill: [40, 36, 34], res: 2, coreW: 0 }), x, 420, 0, -20); addTo(M, piece({ d: 'M -46 0 L 46 0 L 22 -40 L -22 -40 Z', stock: ST.black, res: 2 }), x, 610, 0, -19.9); const gl = glow(addTo(M, piece({ d: ellipse(0, 0, 30, 9), fill: [255, 230, 170], res: 2, coreW: 0, shadow: false }), x, 612, 0, -19.8)); H.lamps.push(gl); }
  H.lampCone = H.lamps.map((l, k) => glow(addTo(M, piece({ d: poly([[-40, 0], [40, 0], [170, 360], [-170, 360]]), fill: [255, 226, 160], res: 0.4, coreW: 0, edge: 'none', shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, 0, 0, 360); gr.addColorStop(0, 'rgba(255,255,255,0.9)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.globalCompositeOperation = 'destination-in'; g.fillStyle = gr; g.fillRect(-180, 0, 360, 360); } }), [440, 760][k], 616, 0, -19.7), 0));
  // the "Lululemon" sign: hand lettered on kraft, it drops on strings onto the back wall
  H.sign = hang(M, piece({ d: rrect(-150, 0, 300, 96, 6), stock: ST.kraft, res: 3.5, prot: 0, paint: (g) => { text(g, 'Lululemon', 0, 64, { font: '400 38px "Permanent Marker"', fill: 'rgb(170,52,44)' }); g.strokeStyle = 'rgba(90,60,30,0.5)'; g.lineWidth = 2; g.strokeRect(-140, 8, 280, 80); } }), [[-110, 0], [110, 0]], -24, [200, 190, 170]);
  // the cutting table (the founding beat): fabric roll, a cut piece, big paper scissors
  H.table = new THREE.Group(); M.add(H.table);
  for (const [m, x, y, z] of [[piece({ d: rect(-130, 0, 260, 16), stock: ST.woodD, res: 1.5 }), 0, 0, -6], [piece({ d: rect(-120, 16, 12, 190) + rect(108, 16, 12, 190), stock: ST.woodD, res: 1.5 }), 0, 0, -6.2], [piece({ d: rect(-120, -12, 200, 12), stock: ST.fabric, res: 2 }), 0, 0, -5.9], [piece({ d: circle(0, 0, 22, 20), stock: ST.coral, res: 2, paint: (g) => { g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 2; g.beginPath(); g.arc(0, 0, 12, 0, 6); g.stroke(); } }), -110, -22, -5.8]]) { put(m, x, y, 0, z); m.position.z = z; H.table.add(m); }
  H.cloth = piece({ d: 'M -60 -6 L 60 -6 L 56 6 L -56 6 Z', stock: ST.coral, res: 2 }); H.table.add(H.cloth);
  H.scBlade = [0, 1].map((k) => { const m = piece({ d: 'M 0 -5 L 90 -2 L 92 2 L 0 5 Z M -8 0 C -30 -18 -54 -14 -50 4 C -46 18 -22 14 -8 0 Z', fill: k ? [80, 84, 92] : [100, 104, 112], res: 3, pivot: [0, 0] }); H.table.add(m); return m; });
  // ---- the ground floor: a drab stairwell
  addTo(M, piece({ d: rect(BX0, 1000, BX1 - BX0, FLOOR - 1000), stock: ST.drab, res: 0.9, prot: 0, paint: (g) => { const r = rng(31); for (let k = 0; k < 6; k++) { const x = BX0 + 60 + r() * 700, y = 1060 + r() * 460; g.fillStyle = 'rgb(206,196,170)'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 30 + r() * 30, y + 6); g.lineTo(x + 20, y + 40 + r() * 40); g.lineTo(x - 10, y + 24); g.fill(); } g.fillStyle = 'rgba(40,36,26,0.25)'; g.fillRect(BX0, 1000, BX1 - BX0, 26); } }), 0, 0, 0, -30);
  addTo(M, piece({ d: rect(BX0, UP, BX1 - BX0, 34), stock: ST.boards, res: 1.2, prot: 0, paint: (g) => { g.fillStyle = 'rgba(60,40,20,0.4)'; g.fillRect(BX0, UP, BX1 - BX0, 4); for (let x = BX0; x < BX1; x += 60) g.fillRect(x, UP + 10, 3, 24); } }), 0, 0, 0, -12);
  addTo(M, piece({ d: rect(BX0, UP - 18, BX1 - BX0, 18), stock: ST.woodD, res: 1.2 }), 0, 0, 0, -26);
  H.bulbAt = [470, 1100];
  H.bulbCord = addTo(M, piece({ d: rect(-1.5, 0, 3, 90), fill: [40, 36, 34], res: 2, coreW: 0 }), 470, 1012, 0, -20);
  H.bulb = glow(addTo(M, piece({ d: circle(0, 0, 13, 18), fill: [255, 236, 180], res: 3, coreW: 0, shadow: false }), 470, 1110, 0, -19.9));
  H.bulbHalo = glow(addTo(M, piece({ d: circle(0, 0, 120, 40), fill: [255, 220, 150], res: 0.6, coreW: 0, edge: 'none', shadow: false, paint: (g) => { const gr = g.createRadialGradient(0, 0, 0, 0, 0, 120); gr.addColorStop(0, 'rgba(255,255,255,0.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.globalCompositeOperation = 'destination-in'; g.fillStyle = gr; g.fillRect(-130, -130, 260, 260); } }), 470, 1110, 0, -21), 0);
  for (const [x, y, w, h] of [[150, 1490, 120, 110], [280, 1520, 90, 80], [190, 1420, 80, 70]]) addTo(M, piece({ d: rect(x, y, w, h), stock: ST.kraft, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(120,90,50,0.5)'; g.fillRect(x, y + h / 2 - 4, w, 8); } }), 0, 0, 0, -22);
  // the stairs in section: stepped treads, a sloped soffit, worn nosings; a handrail above
  const S = STAIR; let sp = `M ${S.x0 + 40} ${FLOOR} `;
  for (let k = 0; k < S.n; k++) { const xr = S.x0 - S.run * k, xl = S.x0 - S.run * (k + 1), y = stepTop(k); sp += `L ${xr} ${y} L ${xl} ${y} `; }
  sp += `L ${S.x0 - S.run * S.n - 30} ${UP} L ${S.x0 - S.run * S.n - 30} ${UP + 70} L ${S.x0 - 60} ${FLOOR} Z`;
  H.stairs = addTo(M, piece({ d: sp, stock: ST.stairWood, res: 1.2, prot: 0, paint: (g) => { for (let k = 0; k < S.n; k++) { const xr = S.x0 - S.run * k, xl = S.x0 - S.run * (k + 1), y = stepTop(k); g.fillStyle = 'rgba(200,190,170,0.5)'; g.fillRect(xl, y, S.run, 5); g.fillStyle = 'rgba(40,30,20,0.35)'; g.fillRect(xr - 4, y, 4, S.rise); g.fillStyle = 'rgba(160,150,130,0.25)'; g.fillRect(xl + 10, y + 1, S.run - 20, 3); } } }), 0, 0, 0, -6);
  const rx0 = S.x0 + 20, ry0 = FLOOR - 230, rx1 = S.x0 - S.run * S.n - 10, ry1 = UP - 230;
  addTo(M, piece({ d: poly([[rx0, ry0], [rx1, ry1], [rx1, ry1 + 10], [rx0, ry0 + 10]]), stock: ST.woodD, res: 1.5 }), 0, 0, 0, -5);
  for (let k = 0; k < S.n; k += 2) { const x = S.x0 - S.run * (k + 0.5); addTo(M, piece({ d: rect(-3, 0, 6, 200), stock: ST.woodD, res: 1.5 }), x, stepTop(k) - 200 + (rx0 - x) * 0, 0, -5.2); }
  // a dim doorway at the foot of the stairs, behind the street door
  addTo(M, piece({ d: rect(780, 1170, 140, 430), fill: [40, 42, 46], res: 1, paint: (g) => { g.fillStyle = 'rgba(160,170,180,0.3)'; g.fillRect(780, 1500, 140, 100); } }), 0, 0, 0, -29);
  // ---- the two facade flats, on strings: they hide the house and fly out to open it
  H.facG = new THREE.Group(); M.add(H.facG); H.facU = new THREE.Group(); M.add(H.facU);
  const fa = (g, m, z) => { put(m, 0, 0, 0, z); g.add(m); return m; };
  fa(H.facG, piece({ d: rect(BX0 - 26, 1000, BX1 - BX0 + 52, FLOOR - 1000) + rect(780, 1170, 140, 430), rule: 'evenodd', stock: ST.stucco, res: 0.9, prot: 0, paint: (g) => { g.fillStyle = 'rgba(60,56,50,0.35)'; g.fillRect(BX0 - 26, FLOOR - 70, BX1 - BX0 + 52, 70); g.fillStyle = 'rgba(0,0,0,0.12)'; for (let y = 1040; y < 1600; y += 70) g.fillRect(BX0 - 26, y, BX1 - BX0 + 52, 2); const r = rng(41); g.fillStyle = 'rgba(70,80,70,0.2)'; for (let k = 0; k < 20; k++) g.fillRect(BX0 + r() * 800, 1000 + r() * 40, 3, 30 + r() * 90); } }), 28);
  fa(H.facG, piece({ d: rect(300, 1190, 300, 240), stock: ST.black, res: 1, paint: (g) => { g.fillStyle = 'rgb(176,170,156)'; for (let y = 1196; y < 1424; y += 12) g.fillRect(306, y, 288, 8); } }), 28.1);
  for (const [x, y, w, h] of [[290, 1180, 320, 14], [290, 1426, 320, 20], [290, 1180, 14, 266], [596, 1180, 14, 266], [770, 1158, 160, 16], [770, 1158, 12, 442], [918, 1158, 12, 442]]) fa(H.facG, piece({ d: rect(x, y, w, h), stock: ST.stuccoD, res: 1.5 }), 28.2);
  H.doorG = new THREE.Group(); H.facG.add(H.doorG); H.doorG.position.set(918, -1385, 0);
  const dp = piece({ d: rect(782, 1172, 136, 428), stock: ST.door, res: 1.4, pivot: [918, 1385], paint: (g) => { g.strokeStyle = 'rgba(30,40,46,0.45)'; g.lineWidth = 4; g.strokeRect(800, 1196, 100, 150); g.strokeRect(800, 1370, 100, 200); g.fillStyle = 'rgba(30,30,30,0.6)'; g.fillRect(820, 1400, 60, 8); g.fillStyle = 'rgba(255,255,255,0.1)'; g.fillRect(786, 1176, 8, 420); } });
  put(dp, 0, 0, 0, 28.3); H.doorG.add(dp); const kn = brad(8); put(kn, 798 - 918, 1400 - 1385, 0, 28.5); kn.position.z = 0.4; H.doorG.add(kn); dp.position.z = 0.3;
  H.doorGlow = glow(addTo(M, piece({ d: rect(782, 1172, 136, 428), fill: [255, 214, 150], res: 0.4, coreW: 0, edge: 'none', shadow: false }), 0, 0, 0, 27.6), 0);
  fa(H.facG, piece({ d: rect(BX0 - 40, 985, BX1 - BX0 + 80, 30), stock: ST.stuccoD, res: 1.2, paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.14)'; g.fillRect(BX0 - 40, 986, BX1 - BX0 + 80, 5); } }), 28.4);
  fa(H.facU, piece({ d: rect(BX0 - 26, 420, BX1 - BX0 + 52, 580) + rect(250, 560, 220, 270) + rect(610, 560, 220, 270), rule: 'evenodd', stock: ST.stucco, res: 0.9, prot: 0, paint: (g) => { g.fillStyle = 'rgba(0,0,0,0.12)'; for (let y = 460; y < 1000; y += 70) g.fillRect(BX0 - 26, y, BX1 - BX0 + 52, 2); } }), 28.5);
  H.facWin = [];
  for (const x0 of [250, 610]) {
    const w = glow(fa(H.facU, piece({ d: rect(x0, 560, 220, 270), fill: [255, 255, 255], res: 0.6, coreW: 0, edge: 'none', shadow: false, paint: (g) => { g.fillStyle = 'rgb(255,214,150)'; g.fillRect(x0, 560, 220, 270); g.fillStyle = 'rgb(236,196,140)'; for (let y = 566; y < 700; y += 10) g.fillRect(x0, y, 220, 6); g.fillStyle = 'rgba(160,110,70,0.5)'; g.fillRect(x0, 700, 220, 6); } }), 28.4)); H.facWin.push(w);
    for (const [x, y, w2, h] of [[x0 - 12, 548, 244, 16], [x0 - 18, 826, 256, 20], [x0 - 12, 548, 14, 290], [x0 + 218, 548, 14, 290], [x0 + 104, 560, 12, 270]]) fa(H.facU, piece({ d: rect(x, y, w2, h), stock: ST.white, res: 1.5 }), 28.6);
  }
  // ---- the street: sidewalk, kerb, the wet road with reflections, a street tree, a lamp, a newspaper box
  addTo(M, piece({ d: rect(-2000, FLOOR - 2, 5200, 30), stock: ST.concrete, res: 0.5, prot: 0, paint: (g) => { g.fillStyle = 'rgba(0,0,0,0.2)'; for (let x = -2000; x < 3200; x += 160) g.fillRect(x, FLOOR, 3, 26); } }), 0, 0, 0, 33);
  addTo(M, piece({ d: rect(-2000, FLOOR + 28, 5200, 22), stock: ST.stuccoD, res: 0.5, prot: 0 }), 0, 0, 0, 33.1);
  H.road = addTo(M, piece({ d: rect(-2000, FLOOR + 50, 5200, 1200), stock: ST.asphalt, res: 0.35, prot: 0, paint: (g) => { g.fillStyle = 'rgba(230,220,180,0.55)'; for (let x = -2000; x < 3200; x += 260) g.fillRect(x, FLOOR + 330, 130, 12); } }), 0, 0, 0, 33);
  H.refl = glow(addTo(M, piece({ d: rect(-2000, FLOOR + 50, 5200, 600), fill: [255, 255, 255], res: 0.4, coreW: 0, edge: 'none', shadow: false, paint: (g) => { g.clearRect(-2000, FLOOR + 50, 5200, 600); const r = rng(44);
    const col = (x0, x1, c, a) => { for (let y = FLOOR + 56; y < FLOOR + 520; y += 7 + r() * 9) { const fade = 1 - (y - FLOOR - 56) / 470, j = (r() - 0.5) * 40, w = (x1 - x0) * (0.5 + 0.5 * r()); g.fillStyle = `rgba(${c},${a * fade * fade * (0.3 + 0.7 * r())})`; g.fillRect(x0 + (x1 - x0 - w) / 2 + j, y, w, 3 + r() * 3); } };
    col(-760, 20, '255,214,150', 0.55); col(250, 470, '255,200,130', 0.6); col(610, 830, '255,200,130', 0.6); col(1040, 1660, '255,214,150', 0.5); col(985, 1035, '255,236,190', 0.8); col(-1180, -1030, '255,206,130', 0.3);
    for (let k = 0; k < 50; k++) { g.fillStyle = 'rgba(200,214,236,0.18)'; g.fillRect(-2000 + r() * 5200, FLOOR + 80 + r() * 500, 60 + r() * 140, 2); } } }), 0, 0, 0, 33.2), 0);
  H.tree = new THREE.Group(); M.add(H.tree);
  addTo(H.tree, piece({ d: 'M -12 0 L 12 0 L 10 -330 Q 30 -400 60 -420 L 54 -428 Q 20 -410 2 -360 Q -20 -420 -60 -440 L -64 -432 Q -24 -400 -10 -330 Z', stock: ST.woodD, res: 1.5 }), 40, FLOOR, 0, 34);
  H.leaves = []; { const r = rng(51); for (let k = 0; k < 26; k++) { const a = r() * Math.PI * 2, rr = Math.sqrt(r()); const m = addTo(H.tree, piece({ d: ellipse(0, 0, 34 + r() * 20, 26 + r() * 14, r() * 3), stock: k % 3 ? ST.leaf : ST.green, res: 1.5, edge: 'torn' }), 40 + Math.cos(a) * rr * 170, FLOOR - 470 + Math.sin(a) * rr * 120, r() * 3, 34.2 + k * 0.01); m.userData.p0 = [m.position.x, m.position.y, k]; H.leaves.push(m); } }
  addTo(M, piece({ d: rect(-6, -640, 12, 640), stock: ST.black, res: 1.5 }), 1010, FLOOR, 0, 34);
  addTo(M, piece({ d: 'M -40 0 L 40 0 L 26 -46 L -26 -46 Z', stock: ST.black, res: 2 }), 1010, FLOOR - 640, 0, 34.1);
  H.lampHead = glow(addTo(M, piece({ d: ellipse(0, 0, 28, 8), fill: [255, 236, 190], res: 2, coreW: 0, shadow: false }), 1010, FLOOR - 638, 0, 34.2));
  H.lampPool = glow(addTo(M, piece({ d: poly([[-26, 0], [26, 0], [200, 636], [-200, 636]]), fill: [255, 230, 180], res: 0.4, coreW: 0, edge: 'none', shadow: false, paint: (g) => { const gr = g.createLinearGradient(0, 0, 0, 636); gr.addColorStop(0, 'rgba(255,255,255,0.7)'); gr.addColorStop(1, 'rgba(255,255,255,0.05)'); g.globalCompositeOperation = 'destination-in'; g.fillStyle = gr; g.fillRect(-210, 0, 420, 640); } }), 1010, FLOOR - 634, 0, 34.05), 0);
  addTo(M, piece({ d: rect(-40, -120, 80, 120) + rect(-30, 0, 8, 20) + rect(22, 0, 8, 20), stock: ST.sign, res: 1.5, paint: (g) => { g.fillStyle = 'rgba(200,220,210,0.5)'; g.fillRect(-30, -110, 60, 50); } }), -250, FLOOR - 20, 0, 33.6);
  // ---- the street sign "West 4th Avenue" pops up from the sidewalk
  H.signF = flap(M, FLOOR, 360);
  addTo(H.signF.inner, piece({ d: rect(-6, -560, 12, 560), stock: ST.steel, res: 1.5 }), 360, FLOOR, 0, 35);
  H.signBlade = addTo(H.signF.inner, piece({ d: rrect(-170, -40, 340, 80, 8), stock: ST.sign, res: 3.5, prot: 0, paint: (g) => { g.strokeStyle = 'rgba(240,240,230,0.9)'; g.lineWidth = 3; g.strokeRect(-162, -32, 324, 64); text(g, 'West 4th Avenue', 0, 15, { font: '700 40px "Oswald"', fill: 'rgb(246,244,236)' }); } }), 360, FLOOR - 560, 0, 35.2);
  // ---- hung cards: words only from the narration
  H.cardChip = hang(M, makeCard(['Chip Wilson'], { w: 330, h: 92, font: '700 46px "Playfair Display"', y0: 62 }), [[-140, 0], [140, 0]], 44);
  H.banner = hang(M, piece({ d: 'M -330 0 L 330 0 L 300 60 L 330 120 L -330 120 L -300 60 Z', stock: ST.sign, res: 3, prot: 0, paint: (g) => { g.strokeStyle = 'rgba(240,236,220,0.85)'; g.lineWidth = 3; g.strokeRect(-280, 12, 560, 96); text(g, 'Vancouver', 0, 84, { font: '700 68px "Playfair Display"', fill: 'rgb(248,244,232)' }); } }), [[-300, 0], [300, 0]], 45);
  H.year = hang(M, piece({ d: rrect(-190, 0, 380, 190, 12), stock: ST.cream, res: 3, prot: 0, paint: (g) => { g.fillStyle = 'rgb(176,58,48)'; g.fillRect(-190, 0, 380, 40); for (const x of [-120, 120]) { g.fillStyle = 'rgb(240,232,214)'; g.beginPath(); g.arc(x, 20, 8, 0, 7); g.fill(); } text(g, '1998', 0, 168, { font: '400 140px "Bebas Neue"', fill: 'rgb(40,36,40)', ls: 4 }); } }), [[-120, 0], [120, 0]], 45.5);
  // ---- racks (two upstairs; the first is the one that goes down the stairs), mats, carried things
  H.racks = [makeRack(M, -8, 1, 5), makeRack(M, -8.5, 4, 5)];
  H.mats = [makeMat(M, ST.coral, -2), makeMat(M, ST.teal, -2.2), makeMat(M, ST.plum, -2.4)];
  H.welcome = makeMat(M, ST.coral, 34.4, 420);
  H.rolled = [rolledMat(ST.coral), rolledMat(ST.teal), rolledMat(ST.plum)]; for (const m of H.rolled) M.add(m);
  H.umbrellas = [umbrella(ST.navy, 61), umbrella(ST.coral, 62), umbrella(ST.char, 63), umbrella(ST.teal, 64)]; for (const u of H.umbrellas) M.add(u);
  H.held = garment('top', 0, 90); M.add(H.held);
  // ---- rain: paper streaks in the front layer (soft) and in the street (sharp)
  H.rain = [];
  for (const [L, n, z] of [[F, 46, 0], [M, 60, 58]]) { const r = rng(n); for (let k = 0; k < n; k++) { const len = 30 + r() * 40; const m = glow(addTo(L, piece({ d: rect(-1.4, 0, 2.8, len), fill: [214, 226, 240], res: 2, coreW: 0, edge: 'none', shadow: false }), 0, 0, 0.12, z), 0.55); m.userData.r = [r(), r(), r()]; m.userData.front = L === F; H.rain.push(m); } }
  return H;
}

// ------------------------------------------------------------------ the last beat: the phone, the pin, the Booked card, the lockup blind
export function buildEnd(H) {
  const M = LAYERS.mid;
  H.phone = new THREE.Group(); M.add(H.phone);
  const body = piece({ d: rrect(-120, -230, 240, 460, 34), stock: ST.black, res: 2.5 }); put(body, 0, 0, 0, 52); body.position.z = 0; H.phone.add(body);
  H.screen = piece({ d: rrect(-104, -204, 208, 408, 20), fill: [244, 242, 236], res: 3.2, edge: 'none', coreW: 0, dynamic: true, shadow: false, paint: (g, sh, e) => phoneScreen(g, e || { mode: 0, f: 0 }) });
  H.screen.material = glowMaterial(H.screen.userData.tex); put(H.screen, 0, 0, 0, 52.2); H.screen.position.z = 0.2; H.phone.add(H.screen);
  const rod = piece({ d: rect(-5, 230, 10, 900), stock: ST.woodD, res: 1.5 }); put(rod, 0, 0, 0, 51.9); rod.position.z = -0.1; H.phone.add(rod);
  H.pin = new THREE.Group(); M.add(H.pin);
  const pinP = piece({ d: 'M 0 0 C -9 -21 -45 -51 -45 -87 C -45 -147 45 -147 45 -87 C 45 -51 9 -21 0 0 Z', fill: [214, 64, 52], res: 3, paint: (g) => { g.fillStyle = 'rgb(255,250,240)'; g.beginPath(); g.arc(0, -87, 22, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,0.35)'; g.beginPath(); g.ellipse(-20, -105, 8, 14, -0.5, 0, 7); g.fill(); } });
  put(pinP, 0, 0, 0, 40); pinP.position.z = 0; H.pin.add(pinP);
  const pstr = piece({ d: rect(-1.3, -2400, 2.6, 2260), fill: [220, 210, 196], res: 1, coreW: 0, edge: 'none' }); put(pstr, 0, 0, 0, 39.9); pstr.position.z = -0.1; H.pin.add(pstr);
  H.profile = hang(M, piece({ d: rrect(-170, 0, 340, 300, 16), fill: [252, 250, 246], res: 3.2, dynamic: true, prot: 0, paint: (g, sh, e) => profileCard(g, (e && e.n) || 0) }), [[-130, 0], [130, 0]], 50);
  H.profile.children[0].material = glowMaterial(H.profile.children[0].userData.tex);
  H.bookedF = flap(M, 1430, 1350);
  addTo(H.bookedF.inner, piece({ d: rrect(1230, 1330, 240, 100, 12), fill: [46, 150, 92], res: 3.5, prot: 0, paint: (g) => { text(g, 'Booked', 1350, 1396, { font: '600 46px "Instrument Sans"', fill: 'rgb(255,255,255)' }); } }), 0, 0, 0, -42.5);
  // the lockup on a paper roller blind: a wooden roller, the blind, a pull cord with a tassel
  H.blind = new THREE.Group(); M.add(H.blind);
  const roller = piece({ d: rrect(-380, -22, 760, 44, 20), stock: ST.wood, res: 2.5, paint: (g) => { g.fillStyle = 'rgba(255,240,210,0.25)'; g.fillRect(-380, -16, 760, 8); } }); put(roller, 0, 0, 0, 57); roller.position.z = 0.3; H.blind.add(roller);
  for (const x of [-380, 380]) { const b = piece({ d: circle(0, 0, 18, 20), stock: ST.woodD, res: 3 }); put(b, x, 0, 0, 57.1); b.position.z = 0.35; H.blind.add(b); }
  for (const x of [-300, 300]) { const s = piece({ d: rect(-1.3, -2400, 2.6, 2380), fill: [220, 210, 196], res: 1, coreW: 0, edge: 'none' }); put(s, x, 0, 0, 56.8); s.position.z = -0.2; H.blind.add(s); }
  H.blindCard = lockupCard(); H.blindCard.material = glowMaterial(H.blindCard.userData.tex); put(H.blindCard, 0, 0, 0, 57); H.blindCard.position.z = 0.1; H.blind.add(H.blindCard);
  H.cord = new THREE.Group(); H.blind.add(H.cord);
  const cd = piece({ d: rect(-1.5, 0, 3, 110), fill: [200, 190, 170], res: 2, coreW: 0 }); put(cd, 0, 0, 0, 57.2); cd.position.z = 0.4; H.cord.add(cd);
  const ts = piece({ d: 'M -6 0 L 6 0 L 14 44 L -14 44 Z', stock: ST.coral, res: 3 }); put(ts, 0, 110, 0, 57.3); ts.position.z = 0.45; H.cord.add(ts);
  return H;
}
export function profileCard(g, n) { // "Google profile" in plain words (no logo); its parts tick complete one by one (n = 0..4)
  g.fillStyle = 'rgb(252,250,246)'; g.fillRect(-180, -10, 360, 320);
  text(g, 'Google profile', -150, 46, { font: '600 34px "Instrument Sans"', fill: 'rgb(30,36,52)', align: 'left' });
  const rows = [(y) => { g.fillStyle = 'rgb(214,226,206)'; g.fillRect(-150, y, 70, 44); g.fillStyle = 'rgb(84,128,70)'; g.beginPath(); g.moveTo(-150, y + 44); g.lineTo(-124, y + 18); g.lineTo(-100, y + 36); g.lineTo(-88, y + 26); g.lineTo(-80, y + 44); g.fill(); },
    (y) => { g.strokeStyle = 'rgb(90,96,110)'; g.lineWidth = 4; g.beginPath(); g.arc(-115, y + 22, 18, 0, 7); g.stroke(); g.beginPath(); g.moveTo(-115, y + 22); g.lineTo(-115, y + 10); g.moveTo(-115, y + 22); g.lineTo(-105, y + 26); g.stroke(); },
    (y) => { g.fillStyle = 'rgb(226,232,236)'; g.fillRect(-150, y, 70, 44); g.strokeStyle = 'rgb(255,255,255)'; g.lineWidth = 5; g.beginPath(); g.moveTo(-150, y + 30); g.lineTo(-80, y + 14); g.stroke(); g.fillStyle = 'rgb(214,64,52)'; g.beginPath(); g.arc(-112, y + 18, 8, 0, 7); g.fill(); },
    (y) => { g.strokeStyle = 'rgb(90,96,110)'; g.lineWidth = 4; g.beginPath(); g.roundRect(-128, y + 4, 26, 40, 6); g.stroke(); }];
  rows.forEach((draw, k) => { const y = 70 + k * 56; draw(y); g.fillStyle = 'rgba(80,84,96,0.35)'; g.fillRect(-60, y + 12, 130, 8); g.fillRect(-60, y + 28, 90, 7);
    const on = n > k; g.fillStyle = on ? 'rgb(46,150,92)' : 'rgb(226,226,222)'; g.beginPath(); g.arc(128, y + 22, 17, 0, 7); g.fill(); if (on) { g.strokeStyle = 'rgb(255,255,255)'; g.lineWidth = 4.5; g.lineCap = 'round'; g.beginPath(); g.moveTo(119, y + 22); g.lineTo(126, y + 29); g.lineTo(138, y + 15); g.stroke(); } });
}
export function phoneScreen(g, e) { // a search, then a ringing call, the call answered, then Booked (no claims, no copy)
  const { mode, f } = e;
  g.fillStyle = 'rgb(246,244,238)'; g.fillRect(-110, -210, 220, 420);
  g.fillStyle = 'rgb(232,230,224)'; g.fillRect(-104, -204, 208, 34);
  if (mode === 0 || mode === 4) { // search: a bar with a magnifier, then result cards (greyed bars, no words)
    g.fillStyle = 'rgb(255,255,255)'; g.beginPath(); g.roundRect(-90, -150, 180, 44, 22); g.fill(); g.strokeStyle = 'rgb(200,200,196)'; g.lineWidth = 2; g.stroke();
    g.strokeStyle = 'rgb(90,96,110)'; g.lineWidth = 4; g.beginPath(); g.arc(-62, -130, 10, 0, 7); g.stroke(); g.beginPath(); g.moveTo(-55, -122); g.lineTo(-46, -113); g.stroke();
    const typed = Math.min(5, Math.floor(f / 3)); g.fillStyle = 'rgba(80,84,96,0.6)'; for (let k = 0; k < typed; k++) g.fillRect(-36 + k * 22, -134, 16, 8);
    for (let k = 0; k < 3; k++) { const y = -80 + k * 80; g.fillStyle = mode === 4 && k === 0 ? 'rgb(226,240,255)' : 'rgb(255,255,255)'; g.beginPath(); g.roundRect(-90, y, 180, 64, 10); g.fill(); g.fillStyle = mode === 4 && k === 0 ? 'rgb(47,125,246)' : 'rgb(214,214,210)'; g.fillRect(-76, y + 14, 40, 36); g.fillStyle = 'rgba(80,84,96,0.4)'; g.fillRect(-26, y + 18, 90, 8); g.fillRect(-26, y + 36, 60, 7); }
  } else if (mode === 1) { // ringing
    const p = 1 + 0.08 * Math.sin(f * 1.3);
    g.fillStyle = 'rgb(46,170,90)'; g.beginPath(); g.arc(0, 40, 40 * p, 0, 7); g.fill();
    g.save(); g.translate(0, 40); g.rotate(-0.6); g.fillStyle = 'rgb(255,255,255)'; g.beginPath(); g.roundRect(-22, -7, 44, 14, 7); g.fill(); g.fillRect(-22, -7, 11, 22); g.fillRect(11, -7, 11, 22); g.restore();
    g.strokeStyle = 'rgba(46,170,90,0.8)'; g.lineWidth = 5; for (let k = 1; k <= 2; k++) { g.beginPath(); g.arc(0, 40, 40 + k * 16 + (f % 6), -0.9, 0.9); g.stroke(); g.beginPath(); g.arc(0, 40, 40 + k * 16 + (f % 6), Math.PI - 0.9, Math.PI + 0.9); g.stroke(); }
    g.fillStyle = 'rgba(80,84,96,0.35)'; g.fillRect(-50, -110, 100, 10); g.fillRect(-34, -88, 68, 8);
  } else if (mode === 3) { // answered: a voice line moves
    g.fillStyle = 'rgb(46,170,90)'; g.beginPath(); g.arc(0, -40, 28, 0, 7); g.fill();
    g.save(); g.translate(0, -40); g.rotate(-0.6); g.fillStyle = 'rgb(255,255,255)'; g.beginPath(); g.roundRect(-15, -5, 30, 10, 5); g.fill(); g.fillRect(-15, -5, 8, 15); g.fillRect(7, -5, 8, 15); g.restore();
    g.fillStyle = 'rgb(46,150,92)'; for (let k = 0; k < 9; k++) { const h = 10 + 34 * Math.abs(Math.sin(f * 0.55 + k * 1.3) * Math.sin(f * 0.21 + k * 0.7)); g.beginPath(); g.roundRect(-70 + k * 16, 60 - h / 2, 9, h, 4.5); g.fill(); }
  } else if (mode === 5) { // a website that shows what you do: header, a picture of the studio, class pictograms, a button
    const sc = Math.min(1, f / 12);
    g.fillStyle = 'rgb(52,140,142)'; g.fillRect(-104, -170, 208, 30); g.fillStyle = 'rgba(255,255,255,0.8)'; g.fillRect(-90, -160, 50, 10); for (let k = 0; k < 3; k++) g.fillRect(30 + k * 20, -160, 12, 10);
    g.save(); g.beginPath(); g.rect(-104, -140, 208, 400); g.clip(); g.translate(0, -60 * sc);
    g.fillStyle = 'rgb(250,226,176)'; g.fillRect(-104, -140, 208, 130); g.fillStyle = 'rgb(176,124,80)'; g.fillRect(-104, -40, 208, 30);
    [[-70, 'rgb(222,88,76)'], [-10, 'rgb(52,140,142)'], [50, 'rgb(110,62,104)']].forEach(([x, c]) => { g.fillStyle = c; g.fillRect(x - 22, -46, 46, 6); g.fillStyle = 'rgb(60,50,46)'; g.beginPath(); g.arc(x, -96, 7, 0, 7); g.fill(); g.lineWidth = 5; g.strokeStyle = 'rgb(60,50,46)'; g.beginPath(); g.moveTo(x, -88); g.lineTo(x, -64); g.moveTo(x, -64); g.lineTo(x - 10, -46); g.moveTo(x, -64); g.lineTo(x + 10, -46); g.moveTo(x - 14, -100); g.lineTo(x, -84); g.lineTo(x + 14, -100); g.stroke(); });
    g.fillStyle = 'rgba(40,44,56,0.75)'; g.fillRect(-84, 8, 140, 12); g.fillStyle = 'rgba(80,84,96,0.4)'; g.fillRect(-84, 30, 168, 7); g.fillRect(-84, 44, 120, 7);
    for (let k = 0; k < 3; k++) { g.fillStyle = ['rgb(222,88,76)', 'rgb(52,140,142)', 'rgb(226,172,62)'][k]; g.beginPath(); g.roundRect(-84 + k * 58, 66, 50, 50, 8); g.fill(); g.fillStyle = 'rgba(255,255,255,0.85)'; g.fillRect(-74 + k * 58, 100, 30, 6); }
    g.fillStyle = 'rgb(47,125,246)'; g.beginPath(); g.roundRect(-70, 136, 140, 40, 20); g.fill(); g.fillStyle = 'rgba(255,255,255,0.9)'; g.fillRect(-36, 152, 72, 8);
    g.restore();
  } else if (mode === 6) { // online booking: a calendar strip, time slots, one is picked
    g.fillStyle = 'rgba(40,44,56,0.75)'; g.fillRect(-84, -160, 120, 12);
    for (let k = 0; k < 5; k++) { const sel = k === 2; g.fillStyle = sel ? 'rgb(47,125,246)' : 'rgb(255,255,255)'; g.beginPath(); g.roundRect(-92 + k * 38, -132, 32, 48, 8); g.fill(); g.fillStyle = sel ? 'rgba(255,255,255,0.9)' : 'rgba(80,84,96,0.45)'; g.fillRect(-84 + k * 38, -118, 16, 6); g.fillRect(-86 + k * 38, -102, 20, 10); }
    const pick = e.pick || 0;
    for (let k = 0; k < 6; k++) { const x = -90 + (k % 2) * 94, y = -60 + Math.floor(k / 2) * 62, sel = k === 3 && pick > 0; g.fillStyle = sel ? 'rgb(47,125,246)' : 'rgb(255,255,255)'; g.beginPath(); g.roundRect(x, y, 86, 50, 10); g.fill(); g.strokeStyle = sel ? 'rgb(47,125,246)' : 'rgb(210,210,206)'; g.lineWidth = 2; g.stroke(); g.fillStyle = sel ? 'rgb(255,255,255)' : 'rgba(80,84,96,0.5)'; g.fillRect(x + 20, y + 20, 46, 10); }
    if (pick > 0) { g.fillStyle = 'rgb(47,125,246)'; g.beginPath(); g.roundRect(-80, 136, 160, 44, 22); g.fill(); g.fillStyle = 'rgba(255,255,255,0.9)'; g.fillRect(-40, 154, 80, 8); }
  } else if (mode === 2) { // booked
    g.fillStyle = 'rgb(46,150,92)'; g.beginPath(); g.roundRect(-80, -40, 160, 64, 32); g.fill();
    text(g, 'Booked', 0, 4, { font: '600 34px "Instrument Sans"', fill: 'rgb(255,255,255)' });
    g.strokeStyle = 'rgb(46,150,92)'; g.lineWidth = 8; g.lineCap = 'round'; g.beginPath(); g.moveTo(-22, 66); g.lineTo(-4, 84); g.lineTo(30, 50); g.stroke();
  }
}
// the Busier lockup, crisp on a cream blind: ring #2f7df6 (stroke 18% of its diameter), node #79b4ff on the ring at the
// upper right (45 degrees), wordmark Instrument Sans 600, then "More booked customers." and "busier.ca"
export function lockupCard() {
  const Wc = 680, Hc = 420;
  return piece({ d: `M ${-Wc / 2} 0 L ${Wc / 2} 0 L ${Wc / 2} ${Hc} L ${Wc / 2 - 40} ${Hc + 14} L ${-Wc / 2 + 40} ${Hc + 14} L ${-Wc / 2} ${Hc} Z`, fill: [250, 247, 240], res: 4, prot: 0, edge: 'cut', cutOpts: { amp: 0.3, hf: 0.1, fib: 0.05 }, core: [255, 255, 255], paint: (g) => {
    const grd = g.createLinearGradient(0, 0, 0, Hc); grd.addColorStop(0, 'rgb(252,250,245)'); grd.addColorStop(1, 'rgb(244,240,231)'); g.fillStyle = grd; g.fillRect(-Wc / 2, 0, Wc, Hc + 20);
    g.fillStyle = 'rgba(0,0,0,0.05)'; g.fillRect(-Wc / 2, 0, Wc, 10); g.fillStyle = 'rgba(150,130,100,0.35)'; g.fillRect(-Wc / 2 + 30, Hc - 6, Wc - 60, 3);
    g.font = '600 128px "Instrument Sans"'; g.letterSpacing = '-2px'; const tw = g.measureText('Busier').width; g.letterSpacing = '0px';
    const D = 112, gap = 30, total = D + gap + tw, x0 = -total / 2, cy = 160;
    const cx = x0 + D / 2, sw = 0.18 * D, Rm = D / 2 - sw / 2;
    g.strokeStyle = '#2f7df6'; g.lineWidth = sw; g.beginPath(); g.arc(cx, cy, Rm, 0, Math.PI * 2); g.stroke();
    const a = -Math.PI / 4, nx = cx + Rm * Math.cos(a), ny = cy + Rm * Math.sin(a);
    g.fillStyle = 'rgb(250,248,242)'; g.beginPath(); g.arc(nx, ny, sw * 1.05, 0, 7); g.fill();
    g.fillStyle = '#79b4ff'; g.beginPath(); g.arc(nx, ny, sw * 0.78, 0, 7); g.fill();
    text(g, 'Busier', x0 + D + gap, cy + 45, { font: '600 128px "Instrument Sans"', fill: 'rgb(18,28,52)', align: 'left', ls: -2 });
    text(g, 'More booked customers.', 0, 296, { font: '500 42px "Instrument Sans"', fill: 'rgb(40,48,66)' });
    text(g, 'busier.ca', 0, 358, { font: '600 42px "Instrument Sans"', fill: '#2f7df6' });
  } });
}
