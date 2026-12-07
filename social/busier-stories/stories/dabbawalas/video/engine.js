// engine.js: the pixel engine for "The lunch relay" (copied from stories/shopify/video, which was adapted from scenes/pixel/scene.js (same 180x320 index
// buffer, hue-shifted 5-step ramps with a cool twin, 2x2 ordered dither, sprite outline pass), made general:
// a camera, layers, a list of point lights per scene, and Press Start 2P rasterised into the buffer as the pixel font.
export const W = 180, H = 320;

// ---------- palette: ramps of 5 hue-shifted shades (0 darkest .. 4 lightest), each with a cool (moonlit) twin ----------
export const RAMPS = {
  INK: ['#0b0a16', '#151228', '#201a38', '#2c2449', '#3c3260'], WALL: ['#1b1735', '#27214a', '#352d5c', '#473b70', '#5f4f86'],
  WOOD: ['#2a1420', '#47232d', '#6b3a38', '#965a44', '#c8895a'], SKA: ['#47283a', '#7a4147', '#b0654f', '#d9906b', '#f5c392'],
  SKB: ['#2e1a2c', '#54303b', '#835042', '#a96f4f', '#d19a6c'], HOOD: ['#0f2a3a', '#154250', '#1f6a62', '#36956f', '#6cc47f'],
  SHIRT: ['#331229', '#5c1d3b', '#9a2f45', '#d04f42', '#f7875a'], HAIRA: ['#0e0b19', '#1b1425', '#2e2030', '#4a3238', '#6a4a45'],
  HAIRB: ['#38232d', '#6a4538', '#a8773f', '#d9a65a', '#f6d98c'], PAPER: ['#35335a', '#615f88', '#9c99bb', '#d4cfdd', '#fff4e0'],
  YEL: ['#4a2418', '#8c4616', '#d8851c', '#f6b52e', '#ffe46a'], BLUE: ['#0f1946', '#1a2d78', '#2851b0', '#4281e0', '#86bbff'],
  RED: ['#380d24', '#6a122e', '#b0223a', '#e23c3c', '#ff7e66'], SKY: ['#08081f', '#101036', '#1b1b52', '#2c2b78', '#4745a0'],
  AMB: ['#54250f', '#9c5412', '#df8d26', '#ffc447', '#fff2a6'], TVC: ['#0a1838', '#112f66', '#1d54a6', '#3a9ee0', '#a6f2ff'],
  FLOOR: ['#120e1e', '#1c162d', '#2a2140', '#3a2f58', '#4f4272'],
  SNOW: ['#2f3463', '#55639a', '#8ea0cf', '#c8d7f0', '#f6f9ff'], PINE: ['#0a1a22', '#10322f', '#1a5144', '#2b7553', '#559d64'],
  STEEL: ['#17161f', '#2f2e3c', '#4f4e60', '#7d7c8c', '#b7b6c2'], DUSK: ['#1d1340', '#43225e', '#86356a', '#d2606a', '#ffad78'],
  ROSE: ['#3a1430', '#6e2448', '#ae3f63', '#e0708a', '#ffb3c0'], DAY: ['#1d3a78', '#2f63b0', '#4f94dc', '#86c2f0', '#cdeeff'],
  // new for this story: sandstone walls, marigold, the train's teal, terracotta, palm green, morning haze, tiffin steel
  SAND: ['#3a2a22', '#6a4c38', '#a67c54', '#d8b07c', '#f6dcaa'], MARI: ['#4a1c10', '#8a3410', '#d2641a', '#f89a28', '#ffd060'],
  TEAL: ['#062226', '#0c4044', '#146a68', '#2a9c8c', '#74d8be'], BRICK: ['#2e1218', '#58201f', '#8e3a2a', '#c05e3c', '#ea9462'],
  PALM: ['#0c1e16', '#143a22', '#22602e', '#3e8c3c', '#84c05a'], HAZE: ['#5a3a52', '#96586a', '#d48a78', '#f6bc8c', '#ffe6b8'],
  TIN: ['#20242e', '#444c5e', '#7c869c', '#b8c2d4', '#f2f6ff'], CREAM: ['#45362a', '#82684f', '#c2a684', '#e8d3b0', '#fff5e2'],
  MINT: ['#0b2622', '#124a40', '#1d7c60', '#3cbc86', '#a0f2c4'],
};
const RN = Object.keys(RAMPS); export const R = {}; RN.forEach((k, i) => (R[k] = i));
const hx = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const WARM = [], COOL = [];
for (const k of RN) for (let l = 0; l < 5; l++) {
  const c = hx(RAMPS[k][l]); WARM.push(c);
  COOL.push([Math.min(255, c[0] * 0.5 + 8), Math.min(255, c[1] * 0.74 + 26), Math.min(255, c[2] * 0.86 + 74)].map((v) => v | 0));
}
export const rgbOf = (r, l) => WARM[r * 5 + l];

// ---------- state ----------
export const main = new Uint16Array(W * H);
export const S = { cur: main, em: 0, cx: 0, cy: 0, clip: null, dis: 0 };
export const uiBuf = new Uint16Array(W * H);
// draw UI (HUD, dialogue) into its own buffer: never zoomed, never lit
export function ui(fn) { const c = S.cur, cx = S.cx, cy = S.cy, d = S.dis, cl = S.clip; S.cur = uiBuf; S.cx = 0; S.cy = 0; S.dis = 0; S.clip = null; fn(); S.cur = c; S.cx = cx; S.cy = cy; S.dis = d; S.clip = cl; }
export function resolveUI(data) {
  for (let i = 0; i < W * H; i++) { const v = uiBuf[i]; if (!v) continue; const idx = (v & 1023) - 1, c = WARM[(idx >> 3) * 5 + (idx & 7)], o = i * 4; data[o] = c[0]; data[o + 1] = c[1]; data[o + 2] = c[2]; }
}
// nearest-neighbour 2x punch-in of the region starting at (ox, oy)
const ZT = new Uint8ClampedArray(W * H * 4);
export function zoom2(data, ox, oy) {
  ZT.set(data);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const s = ((oy + (y >> 1)) * W + ox + (x >> 1)) * 4, o = (y * W + x) * 4; data[o] = ZT[s]; data[o + 1] = ZT[s + 1]; data[o + 2] = ZT[s + 2]; }
}
const LAYERS = []; for (let i = 0; i < 12; i++) LAYERS.push(new Uint16Array(W * H));
export const lay = (i) => LAYERS[i];

// ---------- math ----------
export const clamp = (v, a = 0, b = 1) => (v < a ? a : v > b ? b : v);
export const lerp = (a, b, t) => a + (b - a) * t;
export const hash = (n) => { n = (n ^ 61) ^ (n >>> 16); n = (n + (n << 3)) | 0; n = n ^ (n >>> 4); n = Math.imul(n, 0x27d4eb2d); return ((n ^ (n >>> 15)) >>> 0) / 4294967296; };
export const hash2 = (a, b) => hash(Math.imul(a | 0, 73856093) ^ Math.imul(b | 0, 19349663));
const B2 = [[0, 2], [3, 1]]; export const bay2 = (x, y) => (B2[y & 1][x & 1] + 0.5) / 4;
const B4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]; export const bay = (x, y) => (B4[y & 3][x & 3] + 0.5) / 16;
export const sm = (t) => t * t * (3 - 2 * t);
export const ease = {
  io: sm, o: (t) => 1 - (1 - t) * (1 - t), o3: (t) => 1 - Math.pow(1 - t, 3), i: (t) => t * t, i3: (t) => t * t * t,
  back: (t) => { const s = 1.9, u = t - 1; return 1 + u * u * ((s + 1) * u + s); },
  bounce: (t) => { const n = 7.5625, d = 2.75; if (t < 1 / d) return n * t * t; if (t < 2 / d) return n * (t -= 1.5 / d) * t + 0.75; if (t < 2.5 / d) return n * (t -= 2.25 / d) * t + 0.9375; return n * (t -= 2.625 / d) * t + 0.984375; },
};
export const seg = (t, a, b, e = sm) => (b <= a ? (t >= a ? 1 : 0) : e(clamp((t - a) / (b - a))));
// keyframes [[t, v], [t, v]] with smoothstep between keys (or ease per key: [t, v, easeFn])
export function kf(t, a) {
  if (t <= a[0][0]) return a[0][1];
  for (let i = 0; i < a.length - 1; i++) if (t < a[i + 1][0]) { const u = (t - a[i][0]) / (a[i + 1][0] - a[i][0]); const e = a[i + 1][2] || sm; return a[i][1] + (a[i + 1][1] - a[i][1]) * e(u); }
  return a[a.length - 1][1];
}

// ---------- primitives (world coordinates; the camera S.cx, S.cy is subtracted) ----------
export function px(x, y, r, l) {
  x = Math.floor(x - S.cx + 0.5); y = Math.floor(y - S.cy + 0.5);
  if (x < 0 || y < 0 || x >= W || y >= H) return;
  const c = S.clip; if (c && (x < c[0] || y < c[1] || x >= c[2] || y >= c[3])) return;
  if (S.dis > 0 && bay(x, y) < S.dis) return; // dithered dissolve of whatever is being drawn
  S.cur[y * W + x] = (r * 8 + l + 1) | (S.em ? 1024 : 0);
}
export function get(x, y) { x = Math.floor(x - S.cx + 0.5); y = Math.floor(y - S.cy + 0.5); if (x < 0 || y < 0 || x >= W || y >= H) return 0; return S.cur[y * W + x]; }
// shift the level of what is already there (shadows, highlights) without changing its material
export function shade(x, y, d) {
  x = Math.floor(x - S.cx + 0.5); y = Math.floor(y - S.cy + 0.5); if (x < 0 || y < 0 || x >= W || y >= H) return;
  const i = y * W + x, v = S.cur[i]; if (!v) return; const idx = (v & 1023) - 1, r = idx >> 3, l = idx & 7;
  S.cur[i] = (v & ~1023) | (r * 8 + clamp(l + d, 0, 4) + 1);
}
export const rect = (x, y, w, h, r, l) => { x = Math.round(x); y = Math.round(y); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, y + j, r, l); };
export function line(x0, y0, x1, y1, r, l, f) {
  x0 = Math.round(x0); y0 = Math.round(y0); x1 = Math.round(x1); y1 = Math.round(y1);
  const dx = Math.abs(x1 - x0), dy = -Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1; let e = dx + dy;
  for (let n = 0; n < 2000; n++) { (f || px)(x0, y0, r, l); if (x0 === x1 && y0 === y1) break; const e2 = 2 * e; if (e2 >= dy) { e += dy; x0 += sx; } if (e2 <= dx) { e += dx; y0 += sy; } }
}
export const ell = (cx, cy, rx, ry, r, l) => { for (let j = Math.floor(-ry); j <= Math.ceil(ry); j++) for (let i = Math.floor(-rx); i <= Math.ceil(rx); i++) if ((i * i) / (rx * rx + 0.5) + (j * j) / (ry * ry + 0.5) <= 1) px(cx + i, cy + j, r, l); };
// shaded ellipse: lit from the upper left (lx, ly), base level b
export function shEll(cx, cy, rx, ry, r, b, o = {}) {
  const lx = o.lx ?? -0.6, ly = o.ly ?? -0.8, hi = o.hi ?? 0.35, lo = o.lo ?? -0.4;
  for (let j = Math.floor(-ry); j <= Math.ceil(ry); j++) for (let i = Math.floor(-rx); i <= Math.ceil(rx); i++) {
    const u = i / (rx + 0.5), v = j / (ry + 0.5); if (u * u + v * v > 1) continue; const d = u * lx + v * ly;
    px(cx + i, cy + j, r, clamp(b + (d > hi ? 1 : 0) - (d < lo ? 1 : 0), 0, 4));
  }
}
// shaded box: top row and left column lit, right and bottom shaded
export function box(x, y, w, h, r, b, o = {}) {
  x = Math.round(x); y = Math.round(y);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { let l = b; if (j === 0 || (o.top && j < o.top)) l = b + 1; else if (i === 0) l = b + (o.left === undefined ? 1 : o.left); if (i >= w - (o.right || 1)) l = b - 1; if (j >= h - (o.bottom || 1)) l = b - 1; px(x + i, y + j, r, clamp(l, 0, 4)); }
}
export function fillPoly(pts, r, l, f) {
  let y0 = Infinity, y1 = -Infinity; for (const p of pts) { y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); }
  for (let y = Math.floor(y0); y <= Math.ceil(y1); y++) { const yc = y + 0.5, xs = [];
    for (let i = 0; i < pts.length; i++) { const a = pts[i], b = pts[(i + 1) % pts.length]; if ((a[1] <= yc && b[1] > yc) || (b[1] <= yc && a[1] > yc)) xs.push(a[0] + (yc - a[1]) / (b[1] - a[1]) * (b[0] - a[0])); }
    xs.sort((p, q) => p - q); for (let k = 0; k + 1 < xs.length; k += 2) for (let x = Math.ceil(xs[k] - 0.5); x <= Math.floor(xs[k + 1] - 0.5); x++) (f || px)(x, y, r, l); }
}
// thick limb: a 3x3 (or d) stamp along a line, lit top-left
export function limb(x0, y0, x1, y1, r, b, d = 3) {
  const h = (d - 1) / 2;
  line(x0, y0, x1, y1, r, b, (x, y) => { for (let j = -Math.floor(h); j <= Math.ceil(h); j++) for (let i = -Math.floor(h); i <= Math.ceil(h); i++) px(x + i, y + j, r, clamp(b + (i < 0 && j <= 0 ? 1 : 0) - (i > 0 && j > 0 ? 1 : 0), 0, 4)); });
}
export function withEm(fn) { const e = S.em; S.em = 1; fn(); S.em = e; }

// ---------- layers: a sprite is drawn alone, then composited with a 1 px outline (marked as sprite: smooth lighting) ----------
export function beginLayer(L) { L.fill(0); S.cur = L; }
export function endLayer(L, outR = R.INK, outL = 0) {
  S.cur = main; const ov = (outR * 8 + outL + 1) | 2048;
  if (outR >= 0) for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = y * W + x; if (L[i]) continue;
    if ((x > 0 && L[i - 1]) || (x < W - 1 && L[i + 1]) || (y > 0 && L[i - W]) || (y < H - 1 && L[i + W])) main[i] = ov;
  }
  for (let i = 0; i < W * H; i++) if (L[i]) main[i] = L[i] | 2048;
}
export function sprite(L, fn, outR = R.INK, outL = 0) { beginLayer(L); fn(); endLayer(L, outR, outL); }

// ---------- lighting: indexed buffer -> RGBA ----------
// cfg.amb: level offset everywhere; cfg.lights: [{x, y, r, k}] warm pools (screen coords); cfg.cool: 0..1 base moonlight tint;
// cfg.coolLights: [{x, y, r, k}]; cfg.bg: [r, l] for empty pixels
export function resolve(data, cfg) {
  const amb = cfg.amb || 0, Ls = cfg.lights || [], CLs = cfg.coolLights || [], cb = cfg.cool || 0, nl = Ls.length, nc = CLs.length;
  const bg = cfg.bg ? WARM[cfg.bg[0] * 5 + cfg.bg[1]] : WARM[0];
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = y * W + x, v = main[i], o = i * 4; let c;
    if (!v) c = bg;
    else {
      const idx = (v & 1023) - 1, r = idx >> 3, l = idx & 7;
      if (v & 1024) c = WARM[r * 5 + l];
      else {
        let s = amb, w = 0, cl = cb;
        for (let k = 0; k < nl; k++) { const L = Ls[k], dx = x - L.x, dy = y - L.y, e = L.k * Math.exp(-(dx * dx + dy * dy) / (L.r * L.r)); s += e; w += e; }
        for (let k = 0; k < nc; k++) { const L = CLs[k], dx = x - L.x, dy = y - L.y; cl += L.k * Math.exp(-(dx * dx + dy * dy) / (L.r * L.r)); }
        cl -= w * 0.9;
        const spr = v & 2048, lv = clamp(l + Math.floor(s + (spr ? 0.5 : bay2(x, y))), 0, 4);
        c = cl > (spr ? 0.55 : bay2(x + 1, y)) ? COOL[r * 5 + lv] : WARM[r * 5 + lv];
      }
    }
    data[o] = c[0]; data[o + 1] = c[1]; data[o + 2] = c[2]; data[o + 3] = 255;
  }
}

// ---------- pixel font: Press Start 2P rasterised at its native 8 px into 1-bit glyphs ----------
const GL = {}; let GTOP = 0;
export function initFont(family) {
  const c = document.createElement('canvas'); c.width = 24; c.height = 24; const g = c.getContext('2d', { willReadFrequently: true });
  const chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,:;'!?-()$&/ÜüÖöÄä\"";
  for (const ch of chars) {
    g.clearRect(0, 0, 24, 24); g.font = `8px "${family}"`; g.textBaseline = 'alphabetic'; g.fillStyle = '#fff'; g.fillText(ch, 4, 14);
    const d = g.getImageData(0, 0, 24, 24).data, rows = [];
    for (let y = 0; y < 24; y++) { let s = ''; for (let x = 4; x < 12; x++) s += d[(y * 24 + x) * 4 + 3] > 110 ? '1' : '0'; rows.push(s); }
    GL[ch] = rows;
  }
  // the top of a capital H is row 0 of every glyph
  GTOP = GL.H.findIndex((r) => r.includes('1'));
  for (const ch in GL) GL[ch] = GL[ch].slice(GTOP - 2, GTOP + 10);
}
export const ADV = 8;
export const textW = (s, sc = 1) => s.length * ADV * sc - sc;
// lit pixels of a string at scale sc, origin = top left of the capitals
export function glyphPts(s, x, y, sc = 1, sy = sc) {
  const pts = []; let cx = Math.round(x); y = Math.round(y);
  for (const ch of s) { const g = GL[ch]; if (g) for (let r = 0; r < g.length; r++) for (let c = 0; c < 8; c++) if (g[r][c] === '1') for (let a = 0; a < sc; a++) for (let b = 0; b < sy; b++) pts.push(cx + c * sc + a, y + (r - 2) * sy + b, r - 2); cx += ADV * sc; }
  return pts;
}
// text: o.r/o.l fill (o.grad: lighter top rows), o.sh shadow [r,l], o.ol outline [r,l], o.em emissive (default true), o.center
export function text(s, x, y, o = {}) {
  const sc = o.sc || 1; if (o.center) x = Math.round(x - textW(s, sc) / 2);
  const pts = glyphPts(s, x, y, sc, o.sy || sc), em = S.em; S.em = o.em === false ? 0 : 1;
  if (o.ol) for (let k = 0; k < pts.length; k += 3) for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) px(pts[k] + i, pts[k + 1] + j + (o.sh ? 0 : 0), o.ol[0], o.ol[1]);
  if (o.sh) for (let k = 0; k < pts.length; k += 3) { const d = o.shd || sc; px(pts[k] + d, pts[k + 1] + d, o.sh[0], o.sh[1]); if (o.ol) { px(pts[k] + d + 1, pts[k + 1] + d, o.ol[0], o.ol[1]); px(pts[k] + d, pts[k + 1] + d + 1, o.ol[0], o.ol[1]); px(pts[k] + d + 1, pts[k + 1] + d + 1, o.ol[0], o.ol[1]); } }
  for (let k = 0; k < pts.length; k += 3) { let l = o.l ?? 4; if (o.grad) { const row = pts[k + 2]; l = row < 2 ? Math.min(4, l + 1) : row > 4 ? Math.max(0, l - 1) : l; } px(pts[k], pts[k + 1], o.r ?? R.PAPER, l); }
  S.em = em; return textW(s, sc);
}
export function wrap(s, n) { const out = []; let line = ''; for (const w of s.split(' ')) { if (!line) line = w; else if ((line + ' ' + w).length <= n) line += ' ' + w; else { out.push(line); line = w; } } if (line) out.push(line); return out; }
