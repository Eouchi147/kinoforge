// sets.js: the paper theatre. A universal wooden stage and proscenium, plus one set per beat. Every set lives in
// wrapper groups (one per depth layer) so a whole set can slide on rails, fly, fold flat or turn like a page, and
// every pop-up element sits in its own flap (a group hinged on its floor line) so it can fold up from the stage.
// Coordinates: stage px, y down, stage floor line at FLOOR. z is the depth the lamp sees.
import * as THREE from 'three';
import { piece, put, brad, glowMaterial, painted, kraft, newsprint, stripes, dots, gingham, stars, starPath, rng, rgb, shade, mixc, lerp, clamp, circle, ellipse, poly, rect, rrect, mk, ctx2d, TN } from './paper.js';

export const FLOOR = 1600;
export const ST = {};
export function buildStocks() {
  // 1970s kitchen palette: harvest gold, avocado, burnt orange, walnut
  ST.gold = painted([214, 160, 64], 101, { dir: 1.45, strokes: 90, contrast: 0.1, wid: [14, 60] });
  ST.wallpaper = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(ST.gold, 0, 0); for (let y = 0, j = 0; y < TN; y += 64, j++) for (let x = (j % 2) * 32; x < TN; x += 64) { g.fillStyle = 'rgba(150,84,30,0.38)'; g.beginPath(); g.arc(x + 16, y + 16, 15, 0, 7); g.fill(); g.fillStyle = 'rgba(246,226,170,0.42)'; g.beginPath(); g.arc(x + 16, y + 16, 8, 0, 7); g.fill(); g.fillStyle = 'rgba(120,64,24,0.5)'; g.beginPath(); g.arc(x + 16, y + 16, 3, 0, 7); g.fill(); } return c; })();
  ST.avocado = painted([132, 140, 62], 102, { dir: 0.6, contrast: 0.12 });
  ST.avocadoD = painted([96, 104, 46], 103, { dir: 1.2, contrast: 0.12 });
  ST.orange = painted([212, 102, 44], 104, { dir: 0.3, contrast: 0.12 });
  ST.walnut = painted([108, 70, 42], 105, { dir: 1.55, spread: 0.06, contrast: 0.14, strokes: 100, wid: [6, 22] });
  ST.walnutL = painted([142, 96, 58], 106, { dir: 1.55, spread: 0.05, contrast: 0.14, strokes: 100, wid: [6, 22] });
  ST.dark = painted([40, 28, 26], 16, { dir: 0.8 });
  ST.night = painted([30, 36, 78], 14, { dir: 0.3, contrast: 0.16, strokes: 90 });
  ST.sky2 = painted([44, 54, 100], 15, { dir: 0.2 });
  ST.cream = painted([232, 222, 198], 17, { dir: 0.1, contrast: 0.06 });
  ST.cream2 = kraft([226, 214, 186], 18, { fib: 260 });
  ST.white = kraft([242, 238, 228], 19, { fib: 160, laid: 0.02 });
  ST.kraft = kraft([198, 156, 108], 20);
  ST.kraftD = kraft([150, 108, 70], 21);
  ST.wood = painted([210, 156, 92], 22, { dir: 0.04, spread: 0.05, contrast: 0.14, strokes: 110, wid: [6, 26], len: [260, 520] });
  ST.woodD = painted([168, 112, 62], 23, { dir: 1.55, spread: 0.05, contrast: 0.14, strokes: 100, wid: [6, 22] });
  ST.woodDk = painted([116, 80, 52], 24, { dir: 1.55, spread: 0.06, contrast: 0.14 });
  ST.boards = painted([176, 120, 70], 25, { dir: 0.0, spread: 0.03, contrast: 0.16, strokes: 120, wid: [6, 24], len: [300, 520] });
  ST.mustard = painted([228, 172, 58], 26, { dir: 0.5, contrast: 0.1 });
  ST.red = painted([200, 62, 48], 27, { dir: 0.3, contrast: 0.12 });
  ST.redD = painted([150, 40, 40], 28, { dir: 1.2, contrast: 0.12 });
  ST.velvet = painted([150, 30, 40], 128, { dir: 1.57, spread: 0.04, contrast: 0.2, strokes: 120, wid: [10, 40] });
  ST.blue = painted([44, 84, 160], 29, { dir: 0.4, contrast: 0.12 });
  ST.blueD = painted([30, 50, 110], 30, { dir: 1.0, contrast: 0.14 });
  ST.green = painted([52, 104, 72], 31, { dir: 0.9, contrast: 0.16, strokes: 90 });
  ST.greenD = painted([30, 70, 56], 32, { dir: 0.6, contrast: 0.16 });
  ST.greenL = painted([110, 150, 84], 33, { dir: 1.1, contrast: 0.14 });
  ST.grass = painted([96, 140, 70], 133, { dir: 1.5, spread: 0.3, contrast: 0.18, strokes: 120, wid: [3, 10], len: [20, 60] });
  ST.teal = painted([78, 122, 120], 34, { dir: 0.2, contrast: 0.1 });
  ST.tealD = painted([44, 92, 100], 134, { dir: 1.4, contrast: 0.12 });
  ST.terra = painted([196, 112, 76], 37, { dir: 0.4, contrast: 0.12 });
  ST.news = newsprint(38);
  ST.grey = painted([120, 126, 130], 40, { dir: 0.2, contrast: 0.1 });
  ST.greyD = painted([62, 66, 74], 41, { dir: 1.3, contrast: 0.12 });
  ST.steel = painted([92, 100, 110], 141, { dir: 1.57, spread: 0.03, contrast: 0.14, strokes: 100, wid: [4, 18] });
  ST.black = painted([30, 28, 32], 42, { dir: 0.5, contrast: 0.2 });
  ST.pink = painted([236, 150, 160], 43, { dir: 0.3, contrast: 0.08 });
  ST.yellow = painted([244, 206, 96], 44, { dir: 0.2, contrast: 0.08 });
  ST.glass = painted([150, 190, 196], 45, { dir: 1.3, contrast: 0.08 });
  ST.sky = painted([150, 196, 226], 46, { dir: 0.1, contrast: 0.06, strokes: 60, wid: [30, 80] });
  ST.skyDay = painted([126, 184, 228], 47, { dir: 0.1, contrast: 0.06, strokes: 60, wid: [30, 80] });
  ST.skyNight = painted([26, 34, 74], 48, { dir: 0.15, contrast: 0.12, strokes: 80 });
  ST.dusk = painted([214, 128, 92], 49, { dir: 0.05, contrast: 0.08, strokes: 60, wid: [30, 80] });
  ST.plum = painted([70, 46, 78], 50, { dir: 0.3, contrast: 0.12 });
  ST.brick = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(painted([150, 66, 50], 51, { dir: 0.1, contrast: 0.12 }), 0, 0); const r = rng(9); for (let y = 0, j = 0; y < TN; y += 32, j++) for (let x = (j % 2) * 32 - 32; x < TN; x += 64) { g.fillStyle = rgb(mixc([140, 60, 46], [176, 84, 60], r()), 0.8); g.fillRect(x + 2, y + 2, 60, 28); } return c; })();
  ST.clap = stripes(painted([238, 232, 214], 52, { dir: 0.02, contrast: 0.05 }), [190, 180, 160], { pitch: 34, w: 3, angle: 1, a: 0.6 });
  ST.clapY = stripes(painted([240, 214, 140], 53, { dir: 0.02, contrast: 0.06 }), [180, 150, 90], { pitch: 34, w: 3, angle: 1, a: 0.55 });
  ST.sage = painted([128, 156, 128], 54, { dir: 0.4, contrast: 0.1 });
  ST.sageD = painted([92, 120, 100], 55, { dir: 0.8, contrast: 0.12 });
  ST.snow = kraft([246, 246, 242], 56, { fib: 120, laid: 0.0, mott: 0.04 });
  ST.mtn = painted([120, 142, 176], 57, { dir: 0.6, contrast: 0.1 });
  ST.mtnD = painted([84, 108, 142], 58, { dir: 0.9, contrast: 0.12 });
  ST.pine = painted([36, 78, 64], 59, { dir: 1.5, contrast: 0.18 });
  ST.money = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(kraft([196, 214, 176], 60, { fib: 200, laid: 0.0 }), 0, 0); g.strokeStyle = 'rgba(60,100,70,0.22)'; g.lineWidth = 1; for (let k = 0; k < TN; k += 6) { g.beginPath(); g.moveTo(0, k); g.bezierCurveTo(TN / 3, k + 12, TN * 2 / 3, k - 12, TN, k); g.stroke(); } return c; })();
  ST.awning = stripes(ST.cream, [196, 60, 50], { pitch: 56, w: 28, a: 0.95 });
  ST.rugStripe = stripes(ST.orange, [236, 200, 120], { pitch: 46, w: 12, angle: 1, a: 0.9 });
}

// ------------------------------------------------------------------ set scaffolding
export const LAYERS = {};
export function makeLayers(S) { // S = { layer(parent, z), G }
  LAYERS.back = S.layer(S.G.bg, -130); LAYERS.deco = S.layer(S.G.bg, -118); LAYERS.cab = S.layer(S.G.bg, -104);
  LAYERS.mid = S.layer(S.G.mid, 0); LAYERS.front = S.layer(S.G.fg, 130);
}
const wrap = (parent, px, py) => { const outer = new THREE.Group(), inner = new THREE.Group(); outer.position.set(px, -py, 0); inner.position.set(-px, py, 0); outer.add(inner); parent.add(outer); outer.userData.base = [px, -py, 0]; return { outer, inner }; };
export function makeSet(name, pivot = [60, FLOOR]) {
  const s = { name, w: {}, pivot, h: {} };
  for (const k in LAYERS) s.w[k] = wrap(LAYERS[k], pivot[0], pivot[1]);
  return s;
}
// add a mesh to a container group (a set layer's inner group or a flap's inner group); dz is the depth inside the layer
export function addTo(cont, m, x = 0, y = 0, rot = 0, dz = 0, sx = 1, sy = 1) { put(m, x, y, rot, dz, sx, sy); cont.add(m); return m; }
export const A = (set, k, m, x, y, rot, dz, sx, sy) => addTo(set.w[k].inner, m, x, y, rot, dz, sx, sy);
// a flap: hinged on the horizontal line y = py (fold = rotation about that line), or a vertical hinge at x = px (turn)
export function flap(set, k, py, px = 540) { const f = wrap(set.w[k].inner, px, py); f.k = k; return f; }
export function foldFlap(f, a) { f.outer.rotation.x = a; f.outer.visible = a > -1.565; }
// transform a whole set: slide (dx), fly (dy), page turn (sx about pivot x), fold flat (fold about the floor line)
export function xf(set, { dx = 0, dy = 0, sx = 1, fold = 0, vis = true, dz = 0 } = {}) {
  for (const k in set.w) { const o = set.w[k].outer, b = o.userData.base; o.position.set(b[0] + dx, b[1] - dy, b[2] + dz); o.scale.x = sx; o.rotation.x = fold; o.visible = vis; }
}
// something hung on strings from the flies; its group origin is the hang point (top centre)
export function hang(cont, m, attach = [[-100, 0], [100, 0]], dz = 0, col = [236, 228, 208]) {
  const g = new THREE.Group(); cont.add(g); g.add(m); m.position.z = dz; m.renderOrder = dz;
  for (const [ax, ay] of attach) { const s = piece({ d: rect(-1.3, -1800, 2.6, 1800), fill: col, res: 1, coreW: 0, edge: 'none', shadow: true }); put(s, ax, ay, 0, dz - 0.1); g.add(s); }
  g.userData.kind = 'hang'; return g;
}
export function placeHang(g, x, y, rot = 0, s = 1) { g.position.x = x; g.position.y = -y; g.rotation.z = -rot; g.scale.set(s, s, 1); }

// type set in code (real web fonts only)
export function text(g, s, x, y, { font = '700 40px "Playfair Display"', fill = 'rgb(40,30,24)', align = 'center', base = 'alphabetic', ls = 0, shadow = null } = {}) {
  g.save(); g.font = font; g.textAlign = align; g.textBaseline = base; g.letterSpacing = ls + 'px';
  if (shadow) { g.fillStyle = shadow; g.fillText(s, x + 2, y + 2); }
  g.fillStyle = fill; g.fillText(s, x, y); g.restore();
}

// ------------------------------------------------------------------ small shared props
export function bigLeaf(st, s, seed) {
  return piece({ d: `M 0 0 Q ${78 * s} ${-70 * s} ${62 * s} ${-200 * s} Q ${36 * s} ${-262 * s} 0 ${-300 * s} Q ${-40 * s} ${-250 * s} ${-62 * s} ${-186 * s} Q ${-74 * s} ${-64 * s} 0 0 Z`, stock: st, res: 1.25, seed, paint: (g) => { g.strokeStyle = 'rgba(170,205,150,0.42)'; g.lineCap = 'round'; g.lineWidth = 3.2 * s; g.beginPath(); g.moveTo(0, -4); g.lineTo(0, -280 * s); g.stroke(); g.lineWidth = 1.8 * s; for (let k = 1; k < 6; k++) { const y = -k * 46 * s; g.beginPath(); g.moveTo(0, y); g.quadraticCurveTo(26 * s, y - 20 * s, 52 * s * (1 - k * 0.1), y - 44 * s); g.moveTo(0, y); g.quadraticCurveTo(-26 * s, y - 20 * s, -52 * s * (1 - k * 0.1), y - 44 * s); g.stroke(); } } });
}
// a waffle cone with a scoop (or the scoop alone): pivot at the cone tip / scoop bottom
export function coneD() { return 'M -26 -6 L 26 -6 L 2 74 Q 0 78 -2 74 Z'; }
export function makeCone(scale = 1, scoopCol = [240, 170, 176]) {
  const cone = piece({ d: 'M -26 0 L 26 0 L 2 80 Q 0 84 -2 80 Z', stock: ST.mustard, res: 3, pivot: [0, 80], paint: (g) => { g.strokeStyle = 'rgba(140,84,24,0.6)'; g.lineWidth = 1.6; for (let k = -6; k < 8; k++) { g.beginPath(); g.moveTo(k * 9 - 20, 0); g.lineTo(k * 9 + 24, 80); g.stroke(); g.beginPath(); g.moveTo(k * 9 + 20, 0); g.lineTo(k * 9 - 24, 80); g.stroke(); } g.fillStyle = 'rgba(255,236,190,0.35)'; g.fillRect(-26, 0, 52, 5); } });
  const scoop = makeScoop(scoopCol);
  return { cone, scoop };
}
export function makeScoop(col = [240, 170, 176]) {
  return piece({ d: 'M -34 0 Q -40 -30 -18 -46 Q 0 -60 20 -46 Q 40 -30 34 0 Q 26 8 18 2 Q 10 10 0 3 Q -10 10 -18 2 Q -26 8 -34 0 Z', fill: col, res: 3, edge: 'torn', core: [255, 246, 240], paint: (g) => { g.fillStyle = 'rgba(255,255,255,0.4)'; g.beginPath(); g.ellipse(-12, -32, 7, 12, -0.6, 0, 7); g.fill(); g.fillStyle = 'rgba(160,80,90,0.25)'; g.fillRect(-40, -6, 80, 8); const r = rng(5); for (let k = 0; k < 9; k++) { g.fillStyle = ['rgb(120,70,50)', 'rgb(90,140,200)', 'rgb(250,240,200)'][k % 3]; g.save(); g.translate(-24 + r() * 48, -38 + r() * 30); g.rotate(r() * 3); g.fillRect(-3, -1, 6, 2.2); g.restore(); } } });
}
// the correspondence course booklet: cover (front), inside cover, inside page. Pivots on the spine (left edge).
export function makeBooklet(scale = 1) {
  const W = 150, H = 196;
  const cover = piece({ d: rect(0, 0, W, H), stock: ST.cream2, res: 4, prot: 0, pivot: [0, H / 2], paint: (g) => {
    g.fillStyle = 'rgb(38,62,110)'; g.fillRect(0, 0, W, 46); g.fillStyle = 'rgb(38,62,110)'; g.fillRect(0, H - 16, W, 16);
    g.fillStyle = 'rgba(30,40,70,0.25)'; g.fillRect(0, 0, 8, H);
    text(g, 'Penn State', W / 2 + 3, 32, { font: '700 27px "Cormorant Garamond"', fill: 'rgb(246,238,214)' });
    text(g, 'correspondence', W / 2 + 3, 72, { font: '600 17px "Cormorant Garamond"', fill: 'rgb(38,40,60)' });
    text(g, 'course', W / 2 + 3, 92, { font: '600 17px "Cormorant Garamond"', fill: 'rgb(38,40,60)' });
    // a line drawing of a cone
    g.save(); g.translate(W / 2 + 3, 118); g.strokeStyle = 'rgb(160,60,50)'; g.lineWidth = 2.2; g.lineJoin = 'round';
    g.beginPath(); g.moveTo(-16, 14); g.lineTo(0, 58); g.lineTo(16, 14); g.closePath(); g.stroke(); g.beginPath(); g.arc(0, 8, 17, Math.PI * 1.02, -0.02); g.closePath(); g.stroke();
    for (let k = -1; k <= 1; k++) { g.beginPath(); g.moveTo(-10 + k * 8, 18); g.lineTo(4 + k * 8, 46); g.stroke(); } g.restore();
  } });
  const page = (mirror) => piece({ d: rect(0, 0, W, H), stock: ST.white, res: 3, prot: 0, pivot: [0, H / 2], paint: (g) => {
    g.save(); if (mirror) { g.translate(W, 0); g.scale(-1, 1); }
    const r = rng(mirror ? 3 : 4); g.fillStyle = 'rgba(60,58,64,0.5)';
    for (let y = 22; y < H - 14; y += 9) { if (!mirror && y > 70 && y < 150) continue; let x = 14; const end = r() < 0.2 ? 80 : W - 14; while (x < end) { const w = 6 + r() * 18; g.fillRect(x, y, Math.min(w, end - x), 2.6); x += w + 3.5; } }
    g.strokeStyle = 'rgb(160,60,50)'; g.lineWidth = 2; g.lineJoin = 'round';
    if (!mirror) { g.save(); g.translate(W / 2, 110); g.beginPath(); g.moveTo(-22, -16); g.lineTo(0, 34); g.lineTo(22, -16); g.closePath(); g.stroke(); g.beginPath(); g.arc(0, -22, 22, Math.PI * 1.02, -0.02); g.closePath(); g.stroke(); g.beginPath(); g.arc(-10, -40, 12, Math.PI, 0); g.stroke(); g.restore(); }
    else { g.save(); g.translate(W / 2, 112); g.strokeRect(-26, -34, 52, 60); g.beginPath(); g.moveTo(0, -34); g.lineTo(0, -54); g.lineTo(30, -54); g.stroke(); g.beginPath(); g.arc(30, -54, 6, 0, 7); g.stroke(); g.beginPath(); g.moveTo(-26, 0); g.lineTo(26, 0); g.stroke(); g.restore(); }
    g.restore();
  } });
  return { cover, inside: page(true), right: page(false), W, H };
}
// the five dollar bill, torn in two (no figures printed on it: an oval, a border, a seal)
export function makeBillHalves() {
  const W = 190, H = 84;
  const paint = (g) => { g.strokeStyle = 'rgba(40,80,56,0.8)'; g.lineWidth = 3; g.strokeRect(-W / 2 + 7, -H / 2 + 7, W - 14, H - 14); g.lineWidth = 1.2; g.strokeRect(-W / 2 + 12, -H / 2 + 12, W - 24, H - 24);
    g.fillStyle = 'rgba(60,100,72,0.35)'; g.beginPath(); g.ellipse(0, 0, 26, 30, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(40,80,56,0.8)'; g.lineWidth = 2; g.beginPath(); g.ellipse(0, 0, 26, 30, 0, 0, 7); g.stroke();
    g.fillStyle = 'rgba(40,80,56,0.55)'; g.beginPath(); g.arc(-58, 6, 13, 0, 7); g.fill(); g.beginPath(); g.arc(58, 6, 13, 0, 7); g.fill(); };
  const tear = 'Q 4 -30 -3 -18 Q 5 -6 -2 4 Q 6 16 0 26 L 3 42';
  const L = piece({ d: `M ${-W / 2} ${-H / 2} L 1 ${-H / 2} ${tear} L ${-W / 2} ${H / 2} Z`, stock: ST.money, res: 3, prot: 0, paint, cutOpts: { amp: 0.5 } });
  const R = piece({ d: `M ${W / 2} ${-H / 2} L 1 ${-H / 2} ${tear} L ${W / 2} ${H / 2} Z`, stock: ST.money, res: 3, prot: 0, paint, cutOpts: { amp: 0.5 } });
  return { L, R };
}
export function makeEnvelope() {
  return piece({ d: rect(-80, -52, 160, 104), stock: ST.cream2, res: 3, prot: 0, paint: (g) => {
    g.strokeStyle = 'rgba(120,96,70,0.6)'; g.lineWidth = 1.6; g.beginPath(); g.moveTo(-80, -52); g.lineTo(0, 6); g.lineTo(80, -52); g.stroke();
    g.fillStyle = 'rgb(200,72,58)'; g.fillRect(48, -44, 24, 28); g.strokeStyle = 'rgba(250,240,220,0.9)'; g.setLineDash([2, 2]); g.strokeRect(50, -42, 20, 24); g.setLineDash([]);
    g.strokeStyle = 'rgba(40,40,60,0.6)'; g.lineWidth = 1.4; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(14, -40 + k * 6); for (let x = 14; x < 44; x += 3) g.lineTo(x, -40 + k * 6 + 2 * Math.sin(x * 0.5)); g.stroke(); }
    g.beginPath(); g.arc(30, -30, 11, 0, 7); g.stroke();
    g.fillStyle = 'rgba(50,50,70,0.55)'; for (let k = 0; k < 3; k++) g.fillRect(-40, 14 + k * 10, 70 - k * 12, 2.6);
  } });
}
// cards with words, hung on strings: words only from the narration, spelled as in script.json
export function makeCard(lines, { w = 360, h = 110, font = '700 46px "Playfair Display"', fill = 'rgb(40,30,24)', stock = ST.cream2, lh = 52, border = 'rgba(150,60,40,0.7)', y0 = null } = {}) {
  return piece({ d: rrect(-w / 2, 0, w, h, 8), stock, res: 3.5, prot: 0, paint: (g) => {
    g.strokeStyle = border; g.lineWidth = 2.4; g.strokeRect(-w / 2 + 9, 9, w - 18, h - 18);
    const fonts = Array.isArray(font) ? font : lines.map(() => font), fills = Array.isArray(fill) ? fill : lines.map(() => fill);
    const yy = y0 === null ? h / 2 - (lines.length - 1) * lh / 2 + 15 : y0;
    lines.forEach((s, k) => text(g, s, 0, yy + k * lh, { font: fonts[k], fill: fills[k] }));
    for (const x of [-w / 2 + 22, w / 2 - 22]) { g.fillStyle = 'rgba(80,60,40,0.5)'; g.beginPath(); g.arc(x, 18, 4, 0, 7); g.fill(); }
  } });
}

// ------------------------------------------------------------------ the theatre itself: stage boards, apron, footlights, proscenium
export function buildTheatre(base) {
  const H = {};
  const M = base.w.mid.inner, F = base.w.front.inner, Bk = base.w.back.inner;
  addTo(Bk, piece({ d: rect(-2400, -2600, 5800, 6400), stock: ST.dark, edge: 'none', coreW: 0, res: 0.15, shadow: false }), 0, 0, 0, -1300);
  addTo(M, piece({ d: rect(-500, FLOOR - 70, 2100, 900), stock: ST.boards, res: 1, coreW: 0, prot: 0, cutOpts: { amp: 1.2 }, paint: (g) => {
    const vx = 540, vy = FLOOR - 900, y0 = FLOOR - 70; g.strokeStyle = 'rgba(70,40,20,0.55)'; g.lineWidth = 3;
    for (let k = -16; k <= 16; k++) { const x0 = vx + k * 70, x1 = vx + k * 70 * (FLOOR + 830 - vy) / (y0 - vy); g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, FLOOR + 830); g.stroke(); }
    const r = rng(12); g.fillStyle = 'rgba(70,40,20,0.4)'; for (let k = 0; k < 40; k++) { const y = y0 + 20 + r() * 760, x = -400 + r() * 1900; g.fillRect(x, y, 2, 6 + (y - y0) * 0.04); }
    g.fillStyle = 'rgba(255,230,190,0.12)'; g.fillRect(-500, y0, 2100, 4);
  } }), 0, 0, 0, -40);
  // the apron edge and footlights (at the very bottom of frame)
  addTo(M, piece({ d: rect(-500, 1905, 2100, 40), stock: ST.walnut, res: 1, cutOpts: { amp: 1 } }), 0, 0, 0, 40);
  addTo(M, piece({ d: rect(-500, 1940, 2100, 300), stock: ST.dark, res: 0.6, coreW: 0 }), 0, 0, 0, 40.5);
  H.foot = [];
  for (let k = 0; k < 9; k++) { const x = -60 + k * 150; const m = addTo(M, piece({ d: 'M -40 0 L 40 0 L 30 -26 Q 0 -34 -30 -26 Z', stock: ST.black, res: 2 }), x, 1912, 0, 41); const glow = addTo(M, piece({ d: ellipse(0, 0, 30, 8), fill: [255, 226, 160], res: 2, coreW: 0, shadow: false }), x, 1888, 0, 40.8); glow.material = glowMaterial(glow.userData.tex); H.foot.push(glow); }
  // proscenium: a velvet valance with gold fringe, and the curtain legs at the sides (near the lens, so softly out of focus)
  const val = piece({ shadow: false, d: (() => { let s = 'M -300 -200 L 1400 -200 L 1400 210 '; for (let x = 1400; x > -300; x -= 85) s += `Q ${x - 42} 268 ${x - 85} 210 `; return s + 'Z'; })(), stock: ST.velvet, res: 0.8, paint: (g) => {
    g.fillStyle = 'rgba(60,8,16,0.35)'; for (let x = -300; x < 1400; x += 85) { g.beginPath(); g.ellipse(x + 42, 150, 10, 90, 0, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(230,180,80,0.95)'; g.fillRect(-300, 120, 1700, 14); g.fillStyle = 'rgba(120,70,20,0.5)'; g.fillRect(-300, 132, 1700, 3);
  } });
  H.valance = addTo(F, val, 0, 60, 0, 2);
  H.fringe = [];
  for (let x = -300; x < 1400; x += 85) { const m = addTo(F, piece({ d: 'M -8 0 L 8 0 L 4 26 L -4 26 Z', fill: [230, 180, 80], res: 2, coreW: 0, shadow: false }), x + 42, 322, 0, 2.5); H.fringe.push(m); }
  const leg = (x0, w, seed) => piece({ shadow: false, d: `M ${x0} -200 L ${x0 + w} -200 Q ${x0 + w - 30} 900 ${x0 + w + 10} 2100 L ${x0} 2100 Z`, stock: ST.velvet, res: 0.6, seed, paint: (g) => { g.fillStyle = 'rgba(50,6,14,0.4)'; for (let k = 0; k < 4; k++) { const x = x0 + 20 + k * (w / 4); g.fillRect(x, -200, 12, 2300); } g.fillStyle = 'rgba(255,170,150,0.12)'; for (let k = 0; k < 4; k++) g.fillRect(x0 + 36 + k * (w / 4), -200, 6, 2300); } });
  H.legL = addTo(F, leg(-330, 330, 61), 0, 0, 0, 1);
  H.legR = addTo(F, leg(1000, 360, 62), 0, 0, 0, 1);
  return H;
}
