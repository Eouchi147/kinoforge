// sets.js: paper stocks, set scaffolding and the shared props of this film (pizza, pineapple rings, the can, map
// pins, tags, the Busier lockup). Scaffolding copied from ../../ben-jerry/video/sets.js; there is no proscenium here:
// the film is a paper map that folds like a road map, and the cut-paper places that pop up from it.
// Coordinates: stage px, y down, floor line at FLOOR. z is the depth the lamp sees.
import * as THREE from 'three';
import { piece, put, brad, glowMaterial, painted, kraft, stripes, rng, rgb, shade, mixc, lerp, clamp, circle, ellipse, poly, rect, rrect, mk, ctx2d, TN } from './paper.js';

export const FLOOR = 1600;
export const ST = {};
export function buildStocks() {
  // the map: sea, land, lakes, the printed paper
  ST.sea = painted([58, 118, 150], 201, { dir: 0.08, contrast: 0.08, strokes: 80, wid: [20, 70] });
  ST.seaD = painted([40, 92, 128], 202, { dir: 0.12, contrast: 0.1 });
  ST.land = kraft([226, 206, 160], 203, { fib: 260, laid: 0.02 });
  ST.landG = painted([166, 180, 120], 204, { dir: 0.5, contrast: 0.1 });
  ST.landD = painted([196, 168, 120], 205, { dir: 0.9, contrast: 0.1 });
  ST.lake = painted([96, 160, 196], 206, { dir: 0.2, contrast: 0.08 });
  ST.mapPaper = kraft([240, 232, 210], 207, { fib: 200, laid: 0.03 });
  ST.street = kraft([236, 228, 206], 208, { fib: 160, laid: 0.02 });
  ST.block = painted([214, 200, 172], 209, { dir: 0.3, contrast: 0.06 });
  ST.park = painted([150, 186, 128], 210, { dir: 1.1, contrast: 0.12 });
  // the diner, 1962: cherry red, mint, cream, chrome, checker, a boomerang formica
  ST.cherry = painted([196, 42, 50], 211, { dir: 0.3, contrast: 0.1 });
  ST.cherryD = painted([146, 28, 40], 212, { dir: 1.2, contrast: 0.12 });
  ST.mint = painted([156, 210, 192], 213, { dir: 0.4, contrast: 0.07 });
  ST.mintD = painted([96, 164, 150], 214, { dir: 1.0, contrast: 0.1 });
  ST.cream = painted([240, 230, 206], 215, { dir: 0.1, contrast: 0.05 });
  ST.cream2 = kraft([232, 222, 196], 216, { fib: 240 });
  ST.white = kraft([246, 243, 234], 217, { fib: 140, laid: 0.015 });
  ST.chrome = painted([176, 184, 192], 218, { dir: 0.0, spread: 0.02, contrast: 0.16, strokes: 120, wid: [4, 16] });
  ST.steel = painted([110, 118, 128], 219, { dir: 1.57, spread: 0.03, contrast: 0.14, strokes: 100, wid: [4, 18] });
  ST.checker = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(kraft([240, 236, 224], 220, { fib: 120 }), 0, 0); g.fillStyle = 'rgba(30,30,36,0.92)'; for (let y = 0; y < TN; y += 64) for (let x = (y / 64) % 2 * 64; x < TN; x += 128) g.fillRect(x, y, 64, 64); return c; })();
  ST.formica = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(painted([226, 220, 200], 221, { dir: 0.0, contrast: 0.04 }), 0, 0); const r = rng(22); g.lineCap = 'round';
    for (let k = 0; k < 26; k++) { const x = r() * TN, y = r() * TN, a = r() * 6.3; g.strokeStyle = ['rgba(220,80,70,0.7)', 'rgba(60,150,150,0.7)', 'rgba(40,40,50,0.55)'][k % 3]; g.lineWidth = 4; g.beginPath(); g.moveTo(x - 16 * Math.cos(a), y - 16 * Math.sin(a)); g.quadraticCurveTo(x + 10 * Math.sin(a), y - 10 * Math.cos(a), x + 16 * Math.cos(a + 0.8), y + 16 * Math.sin(a + 0.8)); g.stroke(); }
    for (let k = 0; k < 90; k++) { g.fillStyle = 'rgba(60,60,70,0.35)'; g.fillRect(r() * TN, r() * TN, 2, 2); } return c; })();
  ST.tile = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(painted([170, 216, 200], 222, { dir: 0.2, contrast: 0.05 }), 0, 0); g.fillStyle = 'rgba(255,255,250,0.55)'; for (let k = 0; k < TN; k += 64) { g.fillRect(k, 0, 3, TN); g.fillRect(0, k, TN, 3); } return c; })();
  ST.wood = painted([196, 140, 84], 223, { dir: 0.04, spread: 0.05, contrast: 0.14, strokes: 110, wid: [6, 26], len: [260, 520] });
  ST.woodD = painted([140, 92, 56], 224, { dir: 1.55, spread: 0.05, contrast: 0.14, strokes: 100, wid: [6, 22] });
  ST.black = painted([32, 30, 36], 225, { dir: 0.5, contrast: 0.2 });
  ST.dark = painted([44, 34, 40], 226, { dir: 0.8 });
  // food
  ST.crust = painted([214, 156, 86], 227, { dir: 0.7, contrast: 0.12 });
  ST.sauce = painted([188, 56, 34], 228, { dir: 0.3, contrast: 0.12 });
  ST.cheese = painted([248, 214, 128], 229, { dir: 1.0, contrast: 0.1, strokes: 90, wid: [8, 30] });
  ST.pine = painted([248, 204, 70], 230, { dir: 1.2, contrast: 0.08 });
  ST.leaf = painted([70, 138, 74], 231, { dir: 1.5, contrast: 0.16 });
  ST.tin = painted([196, 202, 206], 232, { dir: 0.0, spread: 0.02, contrast: 0.14, strokes: 120, wid: [3, 12] });
  // skies and sea
  ST.skyDawn = painted([244, 196, 150], 233, { dir: 0.05, contrast: 0.06, strokes: 60, wid: [30, 80] });
  ST.skyDay = painted([140, 196, 226], 234, { dir: 0.1, contrast: 0.06, strokes: 60, wid: [30, 80] });
  ST.skyDusk = painted([236, 150, 120], 235, { dir: 0.05, contrast: 0.08, strokes: 60, wid: [30, 80] });
  ST.skyNight = painted([30, 40, 82], 236, { dir: 0.15, contrast: 0.12, strokes: 80 });
  ST.wave1 = painted([70, 140, 170], 237, { dir: 0.05, contrast: 0.1 });
  ST.wave2 = painted([46, 108, 146], 238, { dir: 0.05, contrast: 0.1 });
  ST.wave3 = painted([30, 80, 120], 239, { dir: 0.05, contrast: 0.12 });
  ST.hull = painted([236, 232, 222], 240, { dir: 0.0, contrast: 0.05 });
  ST.red = painted([200, 62, 48], 241, { dir: 0.3, contrast: 0.12 });
  ST.navy = painted([38, 50, 86], 242, { dir: 0.8, contrast: 0.12 });
  ST.brick = (() => { const c = mk(TN, TN), g = ctx2d(c); g.drawImage(painted([170, 84, 62], 243, { dir: 0.1, contrast: 0.12 }), 0, 0); const r = rng(9); for (let y = 0, j = 0; y < TN; y += 32, j++) for (let x = (j % 2) * 32 - 32; x < TN; x += 64) { g.fillStyle = rgb(mixc([150, 70, 52], [186, 96, 70], r()), 0.8); g.fillRect(x + 2, y + 2, 60, 28); } return c; })();
  ST.awning = stripes(ST.cream, [196, 42, 50], { pitch: 56, w: 28, a: 0.95 });
  ST.grass = painted([110, 150, 84], 244, { dir: 1.5, spread: 0.3, contrast: 0.18, strokes: 120, wid: [3, 10], len: [20, 60] });
  ST.asphalt = painted([88, 90, 98], 245, { dir: 0.0, contrast: 0.1 });
  ST.blue = painted([47, 125, 246], 246, { dir: 0.3, contrast: 0.06 });
  ST.teal = painted([60, 130, 128], 247, { dir: 0.4, contrast: 0.1 });
}

// ------------------------------------------------------------------ set scaffolding (from ben-jerry)
export const LAYERS = {};
export function makeLayers(S) {
  LAYERS.back = S.layer(S.G.bg, -130); LAYERS.deco = S.layer(S.G.bg, -118); LAYERS.cab = S.layer(S.G.bg, -104);
  LAYERS.mid = S.layer(S.G.mid, 0); LAYERS.front = S.layer(S.G.fg, 130);
}
const wrap = (parent, px, py) => { const outer = new THREE.Group(), inner = new THREE.Group(); outer.position.set(px, -py, 0); inner.position.set(-px, py, 0); outer.add(inner); parent.add(outer); outer.userData.base = [px, -py, 0]; return { outer, inner }; };
export function makeSet(name, pivot = [540, FLOOR]) {
  const s = { name, w: {}, pivot, h: {} };
  for (const k in LAYERS) s.w[k] = wrap(LAYERS[k], pivot[0], pivot[1]);
  return s;
}
export function addTo(cont, m, x = 0, y = 0, rot = 0, dz = 0, sx = 1, sy = 1) { put(m, x, y, rot, dz, sx, sy); cont.add(m); return m; }
export function flap(set, k, py, px = 540) { const f = wrap(set.w[k].inner, px, py); f.k = k; return f; }
export function foldFlap(f, a) { f.outer.rotation.x = a; f.outer.visible = a > -1.565; }
// transform a whole set: slide (dx), fly (dy), squeeze (sx, sy about the set's pivot), fold about the pivot line
export function xf(set, { dx = 0, dy = 0, sx = 1, sy = 1, fold = 0, vis = true, dz = 0 } = {}) {
  for (const k in set.w) { const o = set.w[k].outer, b = o.userData.base; o.position.set(b[0] + dx, b[1] - dy, b[2] + dz); o.scale.x = sx; o.scale.y = sy; o.rotation.x = fold; o.visible = vis; }
}
// something hung on strings from above; its group origin is the hang point (top centre)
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

// ------------------------------------------------------------------ the concertina: crease bands laid over a folding sheet
// n bands across the sheet height; while the sheet is squeezed (sy < 1) alternate bands darken and lighten, so the
// squeeze reads as a road map folding up along its creases. Returns the bands (meshes) and an update(u) for 0..1 folded.
export function creases(cont, x0, y0, w, h, n, dz, seed = 1) {
  const bands = [];
  for (let k = 0; k < n; k++) {
    const m = piece({ d: rect(x0, y0 + k * h / n, w, h / n + 1), fill: k % 2 ? [0, 0, 0] : [255, 248, 230], res: 0.12, edge: 'none', coreW: 0, shadow: false, seed: seed * 50 + k });
    m.material = new THREE.MeshBasicMaterial({ map: m.userData.tex, transparent: true, opacity: 0, depthWrite: false });
    m.material.onBeforeCompile = (sh) => { sh.vertexShader = sh.vertexShader.replace('#include <project_vertex>', `vec4 mvPosition = modelViewMatrix * vec4( transformed, 1.0 ); vec4 wpF = modelMatrix * vec4( transformed, 1.0 ); wpF.z = wpF.z > 60.0 ? 6.0 + ( wpF.z - 60.0 ) * 3.2 : ( wpF.z < -60.0 ? -6.0 + ( wpF.z + 60.0 ) * 3.0 : wpF.z * 0.1 ); gl_Position = projectionMatrix * viewMatrix * wpF;`); };
    m.material.customProgramCacheKey = () => 'crease';
    addTo(cont, m, 0, 0, 0, dz); m.renderOrder = 900 + dz; bands.push(m);
  }
  // fine crease lines that stay printed on the sheet (a map that has been folded before)
  const lines = piece({ d: rect(x0, y0, w, h), fill: [255, 255, 255], res: 0.25, edge: 'none', coreW: 0, shadow: false, paint: (g) => { g.clearRect(x0 - 10, y0 - 10, w + 20, h + 20); for (let k = 1; k < n; k++) { const y = y0 + k * h / n; g.fillStyle = 'rgba(60,40,20,0.22)'; g.fillRect(x0, y - 2, w, 3); g.fillStyle = 'rgba(255,250,235,0.35)'; g.fillRect(x0, y + 1, w, 3); } } });
  addTo(cont, lines, 0, 0, 0, dz - 0.05);
  const update = (u) => { const s = Math.sin(clamp(u) * Math.PI / 2); bands.forEach((m, k) => { m.visible = u > 0.002; m.material.opacity = (k % 2 ? 0.5 : 0.22) * s; }); lines.visible = true; };
  return { bands, lines, update };
}

// ------------------------------------------------------------------ props: the pizza and the pineapple
// a pizza seen face on: crust, sauce rim, cheese; pivot at its centre. r = radius
export function makePizza(r = 150, seed = 1) {
  const g0 = new THREE.Group();
  const base = piece({ d: circle(0, 0, r, 80), stock: ST.crust, res: 2, seed, paint: (g) => {
    g.fillStyle = 'rgba(120,70,30,0.35)'; for (let k = 0; k < 24; k++) { const a = k / 24 * 6.28; g.beginPath(); g.ellipse(Math.cos(a) * r * 0.93, Math.sin(a) * r * 0.93, r * 0.05, r * 0.02, a, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(255,230,180,0.3)'; g.beginPath(); g.arc(-r * 0.2, -r * 0.3, r * 0.95, 3.6, 4.6); g.lineTo(0, 0); g.fill(); } });
  const sauce = piece({ d: circle(0, 0, r * 0.86, 70), stock: ST.sauce, res: 2, edge: 'torn', seed: seed + 1, core: [240, 140, 110] });
  const cheese = piece({ d: (() => { let s = ''; const N = 40, rr = rng(seed + 7); for (let k = 0; k < N; k++) { const a = k / N * 6.283, q = r * (0.72 + 0.08 * Math.sin(a * 5 + seed) + 0.04 * rr()); s += (k ? 'L ' : 'M ') + (Math.cos(a) * q).toFixed(1) + ' ' + (Math.sin(a) * q).toFixed(1) + ' '; } return s + 'Z'; })(), stock: ST.cheese, res: 2, edge: 'torn', seed: seed + 2, core: [255, 244, 210], paint: (g) => {
    const rr = rng(seed + 9); for (let k = 0; k < 40; k++) { g.fillStyle = `rgba(70,110,50,${0.5 + 0.3 * rr()})`; g.save(); g.translate((rr() - 0.5) * r * 1.4, (rr() - 0.5) * r * 1.4); g.rotate(rr() * 3); g.fillRect(-r * 0.012, -r * 0.004, r * 0.024, r * 0.008); g.restore(); }
    for (let k = 0; k < 26; k++) { g.fillStyle = `rgba(214,140,60,${0.25 + 0.2 * rr()})`; g.beginPath(); g.ellipse((rr() - 0.5) * r * 1.3, (rr() - 0.5) * r * 1.3, r * 0.05, r * 0.035, rr() * 3, 0, 7); g.fill(); } } });
  put(base, 0, 0, 0, 0); put(sauce, 0, 0, 0, 0.4); put(cheese, 0, 0, 0, 0.8); g0.add(base, sauce, cheese);
  g0.userData.r = r; return g0;
}
export function ringD(r) { return circle(0, 0, r, 48) + circle(0, 0, r * 0.42, 24); }
export function makeRing(r = 26, seed = 1) {
  return piece({ d: ringD(r), rule: 'evenodd', fill: [252, 214, 80], res: 3, seed, edge: 'cut', core: [255, 246, 200], paint: (g) => {
    const gr = g.createRadialGradient(0, 0, r * 0.42, 0, 0, r); gr.addColorStop(0, 'rgb(255,236,150)'); gr.addColorStop(0.7, 'rgb(250,206,70)'); gr.addColorStop(1, 'rgb(224,160,40)'); g.fillStyle = gr; g.beginPath(); g.arc(0, 0, r + 2, 0, 7); g.fill();
    g.strokeStyle = 'rgba(206,140,30,0.45)'; g.lineWidth = Math.max(1, r * 0.035); for (let k = 0; k < 8; k++) { const a = k / 8 * 6.283 + 0.2; g.beginPath(); g.moveTo(Math.cos(a) * r * 0.5, Math.sin(a) * r * 0.5); g.lineTo(Math.cos(a) * r * 0.8, Math.sin(a) * r * 0.8); g.stroke(); }
    g.strokeStyle = 'rgba(190,120,20,0.8)'; g.lineWidth = Math.max(1.2, r * 0.07); g.beginPath(); g.arc(0, 0, r * 0.93, 0, 7); g.stroke();
    g.strokeStyle = 'rgba(255,250,220,0.6)'; g.lineWidth = Math.max(1, r * 0.06); g.beginPath(); g.arc(0, 0, r * 0.7, 3.6, 4.8); g.stroke(); } });
}
// a pizza slice (pivot at the tip), optional bite out of the crust end
export function makeSlice(L = 150, bite = false, seed = 3) {
  const w = L * 0.62, b = 0.24;
  const d = bite ? `M ${-w / 2 * b} ${-L * b} Q ${-w * 0.02} ${-L * 0.12} ${w * 0.04} ${-L * 0.2} Q ${w * 0.1} ${-L * 0.13} ${w / 2 * b} ${-L * b} L ${w / 2} ${-L} Q 0 ${-L * 1.12} ${-w / 2} ${-L} Z` : `M 0 0 L ${w / 2} ${-L} Q 0 ${-L * 1.12} ${-w / 2} ${-L} Z`;
  return piece({ d, stock: ST.cheese, res: 3, seed, paint: (g) => {
    g.fillStyle = g.createPattern(ST.crust, 'repeat'); g.beginPath(); g.moveTo(-w / 2 - 4, -L - 2); g.quadraticCurveTo(0, -L * 1.14, w / 2 + 4, -L - 2); g.lineTo(w / 2, -L * 0.88); g.quadraticCurveTo(0, -L * 0.98, -w / 2, -L * 0.88); g.closePath(); g.fill();
    g.fillStyle = 'rgba(190,60,36,0.8)'; g.beginPath(); g.moveTo(-w / 2, -L * 0.88); g.quadraticCurveTo(0, -L * 0.98, w / 2, -L * 0.88); g.lineTo(w / 2 * 0.95, -L * 0.84); g.quadraticCurveTo(0, -L * 0.93, -w / 2 * 0.95, -L * 0.84); g.fill();
    for (const [x, y] of [[-w * 0.13, -L * 0.66], [w * 0.11, -L * 0.48], [-w * 0.01, -L * 0.3]]) { g.fillStyle = 'rgb(248,204,70)'; g.beginPath(); g.arc(x, y, L * 0.085, 0, 7); g.fill(); g.fillStyle = 'rgb(236,184,60)'; g.beginPath(); g.arc(x, y, L * 0.03, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(214,140,60,0.35)'; g.beginPath(); g.arc(w * 0.1, -L * 0.75, L * 0.04, 0, 7); g.fill(); g.beginPath(); g.arc(-w * 0.12, -L * 0.4, L * 0.03, 0, 7); g.fill(); } });
}
// the can: a cylinder in paper. Its label is redrawn as it turns (u in turns): the plain word Hawaiian comes round.
// Own type and drawing only (no brand design): a pineapple, the word, two rules.
export function makeCan(W = 150, H = 190) {
  const label = piece({ d: rect(-W / 2, -H / 2 + 22, W, H - 44), fill: [250, 220, 90], res: 3.5, edge: 'none', coreW: 0, dynamic: true, shadow: false, paint: (g, sh, e) => canLabel(g, W, H, e ? e.u : 0) });
  const body = piece({ d: rect(-W / 2, -H / 2, W, H), stock: ST.tin, res: 2.5, edge: 'none', coreW: 0, paint: (g) => {
    const gr = g.createLinearGradient(-W / 2, 0, W / 2, 0); gr.addColorStop(0, 'rgba(40,40,50,0.35)'); gr.addColorStop(0.3, 'rgba(255,255,255,0.35)'); gr.addColorStop(0.55, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(30,30,40,0.45)'); g.fillStyle = gr; g.fillRect(-W / 2, -H / 2, W, H);
    g.fillStyle = 'rgba(60,60,70,0.35)'; for (const y of [-H / 2 + 8, -H / 2 + 14, H / 2 - 14, H / 2 - 8]) g.fillRect(-W / 2, y, W, 2); } });
  const lid = piece({ d: ellipse(0, 0, W / 2, 14), stock: ST.tin, res: 3, paint: (g) => { g.strokeStyle = 'rgba(80,80,90,0.6)'; g.lineWidth = 2; g.beginPath(); g.ellipse(0, 0, W / 2 - 8, 9, 0, 0, 7); g.stroke(); } });
  const shine = piece({ d: rect(-W / 2, -H / 2 + 22, W, H - 44), fill: [255, 255, 255], res: 1, edge: 'none', coreW: 0, shadow: false, paint: (g) => { g.clearRect(-W, -H, 2 * W, 2 * H); const gr = g.createLinearGradient(-W / 2, 0, W / 2, 0); gr.addColorStop(0, 'rgba(0,0,0,0.38)'); gr.addColorStop(0.28, 'rgba(255,255,255,0.28)'); gr.addColorStop(0.45, 'rgba(255,255,255,0)'); gr.addColorStop(0.8, 'rgba(0,0,0,0.12)'); gr.addColorStop(1, 'rgba(0,0,0,0.45)'); g.fillStyle = gr; g.fillRect(-W / 2, -H / 2, W, H); } });
  shine.material = new THREE.MeshBasicMaterial({ map: shine.userData.tex, transparent: true, depthWrite: false }); shine.material.onBeforeCompile = (sh) => { sh.vertexShader = sh.vertexShader.replace('#include <project_vertex>', `vec4 mvPosition = modelViewMatrix * vec4( transformed, 1.0 ); vec4 wpF = modelMatrix * vec4( transformed, 1.0 ); wpF.z = wpF.z > 60.0 ? 6.0 + ( wpF.z - 60.0 ) * 3.2 : ( wpF.z < -60.0 ? -6.0 + ( wpF.z + 60.0 ) * 3.0 : wpF.z * 0.1 ); gl_Position = projectionMatrix * viewMatrix * wpF;`); }; shine.material.customProgramCacheKey = () => 'canshine';
  const g0 = new THREE.Group(); put(body, 0, 0, 0, 0); put(label, 0, 0, 0, 0.3); put(shine, 0, 0, 0, 0.5); put(lid, 0, -H / 2, 0, 0.7); g0.add(body, label, shine, lid);
  g0.userData = { label, W, H, lid, key: '' };
  g0.userData.turn = (u) => { const k = (Math.round(u * 120) / 120).toFixed(3); if (k !== g0.userData.key) { label.userData.redraw({ u: +k }); g0.userData.key = k; } };
  return g0;
}
// the label wraps the can: a strip twice the can's width, mapped onto the visible half with a cosine squeeze
const LABELS = {};
function canLabel(g, W, H, u) {
  const top = -H / 2 + 22, h = H - 44, Lw = W * Math.PI; // full wrap length
  const ck = W + 'x' + H; let src = LABELS[ck]; const fresh = !src; if (fresh) src = LABELS[ck] = mk(Lw * 2, h * 2); const sg = ctx2d(src);
  if (fresh) { sg.scale(2, 2);
  sg.fillStyle = 'rgb(250,216,84)'; sg.fillRect(0, 0, Lw, h);
  sg.fillStyle = 'rgb(46,120,96)'; sg.fillRect(0, 0, Lw, 10); sg.fillRect(0, h - 10, Lw, 10);
  sg.fillStyle = 'rgb(200,60,44)'; sg.fillRect(0, 12, Lw, 3); sg.fillRect(0, h - 15, Lw, 3);
  // the word, centred at a quarter of the wrap; a pineapple drawing at three quarters
  text(sg, 'Hawaiian', Lw * 0.25, h * 0.6, { font: `italic 900 ${Math.round(W * 0.2)}px "Playfair Display"`, fill: 'rgb(150,36,40)' });
  sg.save(); sg.translate(Lw * 0.75, h * 0.56); const s = h / 140;
  sg.fillStyle = 'rgb(70,138,74)'; for (let k = -2; k <= 2; k++) { sg.save(); sg.rotate(k * 0.32); sg.beginPath(); sg.moveTo(-6 * s, -30 * s); sg.quadraticCurveTo(0, -78 * s, 6 * s, -30 * s); sg.fill(); sg.restore(); }
  sg.fillStyle = 'rgb(214,140,40)'; sg.beginPath(); sg.ellipse(0, 4 * s, 26 * s, 36 * s, 0, 0, 7); sg.fill();
  sg.strokeStyle = 'rgba(120,70,20,0.7)'; sg.lineWidth = 2 * s; for (let k = -3; k <= 3; k++) { sg.beginPath(); sg.moveTo(-26 * s, k * 12 * s - 10 * s); sg.lineTo(26 * s, k * 12 * s + 14 * s); sg.stroke(); sg.beginPath(); sg.moveTo(26 * s, k * 12 * s - 10 * s); sg.lineTo(-26 * s, k * 12 * s + 14 * s); sg.stroke(); }
  sg.restore();
  // ring slices along the label
  for (const fx of [0.5, 1.0]) { sg.save(); sg.translate(Lw * fx - Lw * 0.0, h * 0.55); sg.fillStyle = 'rgb(248,196,60)'; sg.beginPath(); sg.arc(0, 0, h * 0.18, 0, 7); sg.arc(0, 0, h * 0.06, 0, 7, true); sg.fill('evenodd'); sg.restore(); }
  }
  g.fillStyle = 'rgb(250,216,84)'; g.fillRect(-W / 2, top, W, h);
  // map: screen x = (W/2) * sin(phi), phi in -90..90; label coordinate = (phi / 2pi + u) * Lw
  const N = 60;
  for (let k = 0; k < N; k++) {
    const p0 = -Math.PI / 2 + k / N * Math.PI, p1 = p0 + Math.PI / N;
    const x0 = W / 2 * Math.sin(p0), x1 = W / 2 * Math.sin(p1); if (x1 - x0 < 0.05) continue;
    let sx = ((p0 / (2 * Math.PI) + u) % 1 + 1) % 1 * Lw; const sw = Lw / (2 * N);
    if (sx + sw > Lw) sx = sx - Lw + 0; sx = ((sx % Lw) + Lw) % Lw;
    g.drawImage(src, sx * 2, 0, Math.min(sw, Lw - sx) * 2, h * 2, x0, top, (x1 - x0) * Math.min(1, (Lw - sx) / sw) + 0.6, h);
  }
}
// a map pin: red head, steel needle; pivot at the needle tip
export function makePin(s = 1, col = [210, 44, 48]) {
  return piece({ d: `M ${-2 * s} 0 L ${2 * s} 0 L ${2 * s} ${-40 * s} L ${-2 * s} ${-40 * s} Z ` + circle(0, -52 * s, 16 * s, 28), stock: null, fill: col, res: 3, paint: (g) => {
    g.fillStyle = 'rgb(150,156,166)'; g.fillRect(-2 * s, -40 * s, 4 * s, 40 * s);
    const gr = g.createRadialGradient(-5 * s, -58 * s, 1, 0, -52 * s, 16 * s); gr.addColorStop(0, 'rgba(255,220,210,0.9)'); gr.addColorStop(0.35, rgb(col)); gr.addColorStop(1, rgb(shade(col, 0.6))); g.fillStyle = gr; g.beginPath(); g.arc(0, -52 * s, 16 * s, 0, 7); g.fill(); } });
}
// a paper tag with a word (words only from the narration, spelled as in script.json)
export function makeTag(word, { font = '700 46px "Playfair Display"', w = null, h = 84, fill = [250, 244, 228], ink = 'rgb(40,34,30)', border = 'rgba(160,50,40,0.7)' } = {}) {
  const c = mk(10, 10), g = ctx2d(c); g.font = font; const tw = g.measureText(word).width; const W = w || Math.ceil(tw + 70);
  return piece({ d: rrect(-W / 2, 0, W, h, 10), fill, res: 3.5, prot: 0, paint: (g) => {
    g.strokeStyle = border; g.lineWidth = 2.4; g.beginPath(); g.roundRect(-W / 2 + 8, 8, W - 16, h - 16, 6); g.stroke();
    text(g, word, 0, h / 2 + 15, { font, fill: ink }); } });
}
// the Busier lockup (from ben-jerry, its own proportions): ring #2f7df6 (stroke 18% of its diameter), node #79b4ff on
// the ring at the upper right (45 degrees), wordmark Instrument Sans 600, then "More booked customers." and "busier.ca"
export function paintLockup(g, cx0, cy0, scale = 1) {
  g.save(); g.translate(cx0, cy0); g.scale(scale, scale);
  g.font = '600 128px "Instrument Sans"'; g.letterSpacing = '-2px'; const tw = g.measureText('Busier').width; g.letterSpacing = '0px';
  const D = 112, gap = 30, total = D + gap + tw, x0 = -total / 2, cy = 0;
  const cx = x0 + D / 2, sw = 0.18 * D, Rm = D / 2 - sw / 2;
  g.strokeStyle = '#2f7df6'; g.lineWidth = sw; g.beginPath(); g.arc(cx, cy, Rm, 0, Math.PI * 2); g.stroke();
  const a = -Math.PI / 4, nx = cx + Rm * Math.cos(a), ny = cy + Rm * Math.sin(a);
  g.fillStyle = 'rgb(250,248,242)'; g.beginPath(); g.arc(nx, ny, sw * 1.05, 0, 7); g.fill();
  g.fillStyle = '#79b4ff'; g.beginPath(); g.arc(nx, ny, sw * 0.78, 0, 7); g.fill();
  text(g, 'Busier', x0 + D + gap, cy + 45, { font: '600 128px "Instrument Sans"', fill: 'rgb(18,28,52)', align: 'left', ls: -2 });
  text(g, 'More booked customers.', 0, 134, { font: '500 42px "Instrument Sans"', fill: 'rgb(40,48,66)' });
  text(g, 'busier.ca', 0, 196, { font: '600 42px "Instrument Sans"', fill: '#2f7df6' });
  g.restore();
}
export const unlit = (m) => { m.material = glowMaterial(m.userData.tex); return m; };
