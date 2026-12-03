// scene.js: "Saved by cereal" as 16-bit pixel art. Everything is drawn into a 180x320 index buffer (palette ramps,
// dither-lit by the lamp, the TV and the window) and scaled to 1080x1920 with nearest neighbour.
// Shots: 1 wide kitchen 0..5.0 (1x), 2 punch-in 5.0..9.5 (2x), 3 hero 9.5..13.9 (2x). Pure function of the frame time.
import { F7, F5, F3, textW, drawText } from './font.js';

const W = 180, H = 320;
const q = new URLSearchParams(location.search);
const OW = +(q.get('w') || 1080), OH = +(q.get('h') || 1920);

// ---------- palette: 17 ramps of 5 hue-shifted shades; each also has a cool (TV/moon lit) twin ----------
const RAMPS = {
  INK: ['#0b0a16', '#151228', '#201a38', '#2c2449', '#3c3260'], WALL: ['#1b1735', '#27214a', '#352d5c', '#473b70', '#5f4f86'],
  WOOD: ['#2a1420', '#47232d', '#6b3a38', '#965a44', '#c8895a'], SKA: ['#47283a', '#7a4147', '#b0654f', '#d9906b', '#f5c392'],
  SKB: ['#2e1a2c', '#54303b', '#835042', '#a96f4f', '#d19a6c'], HOOD: ['#0f2a3a', '#154250', '#1f6a62', '#36956f', '#6cc47f'],
  SHIRT: ['#331229', '#5c1d3b', '#9a2f45', '#d04f42', '#f7875a'], HAIRA: ['#0e0b19', '#1b1425', '#2e2030', '#4a3238', '#6a4a45'],
  HAIRB: ['#38232d', '#6a4538', '#a8773f', '#d9a65a', '#f6d98c'], PAPER: ['#35335a', '#615f88', '#9c99bb', '#d4cfdd', '#fff4e0'],
  YEL: ['#4a2418', '#8c4616', '#d8851c', '#f6b52e', '#ffe46a'], BLUE: ['#0f1946', '#1a2d78', '#2851b0', '#4281e0', '#86bbff'],
  RED: ['#380d24', '#6a122e', '#b0223a', '#e23c3c', '#ff7e66'], SKY: ['#08081f', '#101036', '#1b1b52', '#2c2b78', '#4745a0'],
  AMB: ['#54250f', '#9c5412', '#df8d26', '#ffc447', '#fff2a6'], TVC: ['#0a1838', '#112f66', '#1d54a6', '#3a9ee0', '#a6f2ff'],
  FLOOR: ['#120e1e', '#1c162d', '#2a2140', '#3a2f58', '#4f4272'],
};
const RN = Object.keys(RAMPS); const R = {}; RN.forEach((k, i) => (R[k] = i));
const hx = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const warm = [], cool = [];
for (const k of RN) for (let l = 0; l < 5; l++) {
  const c = hx(RAMPS[k][l]); warm.push(c);
  cool.push([Math.min(255, c[0] * 0.5 + 8), Math.min(255, c[1] * 0.74 + 26), Math.min(255, c[2] * 0.86 + 74)].map((v) => v | 0));
}

// ---------- buffers and primitives ----------
let cur = new Uint16Array(W * H), EM = 0;
const newLayer = () => new Uint16Array(W * H);
const px = (x, y, r, l) => { x |= 0; y |= 0; if (x < 0 || y < 0 || x >= W || y >= H) return; cur[y * W + x] = (r * 8 + l + 1) | (EM ? 1024 : 0); };
const rect = (x, y, w, h, r, l) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) px(x + i, y + j, r, l); };
function line(x0, y0, x1, y1, r, l, f) { x0 |= 0; y0 |= 0; x1 |= 0; y1 |= 0; const dx = Math.abs(x1 - x0), dy = -Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1; let e = dx + dy; for (;;) { (f || px)(x0, y0, r, l); if (x0 === x1 && y0 === y1) break; const e2 = 2 * e; if (e2 >= dy) { e += dy; x0 += sx; } if (e2 <= dx) { e += dx; y0 += sy; } } }
const ell = (cx, cy, rx, ry, r, l) => { for (let j = -ry; j <= ry; j++) for (let i = -rx; i <= rx; i++) if ((i * i) / (rx * rx + 0.5) + (j * j) / (ry * ry + 0.5) <= 1) px(cx + i, cy + j, r, l); };
const B2 = [[0, 2], [3, 1]];
const bay2 = (x, y) => (B2[y & 1][x & 1] + 0.5) / 4;
const B4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]];
const bay = (x, y) => (B4[y & 3][x & 3] + 0.5) / 16;
const hash = (n) => { n = (n ^ 61) ^ (n >>> 16); n = (n + (n << 3)) | 0; n = n ^ (n >>> 4); n = Math.imul(n, 0x27d4eb2d); return ((n ^ (n >>> 15)) >>> 0) / 4294967296; };
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
function kf(t, a) { if (t <= a[0][0]) return a[0][1]; for (let i = 0; i < a.length - 1; i++) if (t < a[i + 1][0]) { const u = (t - a[i][0]) / (a[i + 1][0] - a[i][0]); return a[i][1] + (a[i + 1][1] - a[i][1]) * (u * u * (3 - 2 * u)); } return a[a.length - 1][1]; }
function textE(s, x, y, f, sc, r, l) { text(s, x, y, f, sc, r, l, true); }
function text(s, x, y, f, sc, r, l, em) { const e = EM; if (em) EM = 1; drawText(s, x, y, f, sc, (a, b) => px(a, b, r, l)); EM = e; }

// outline + composite a layer onto cur
function composite(layer, outR = R.INK, outL = 1) {
  const o = [];
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = y * W + x; if (layer[i]) continue;
    if ((x > 0 && layer[i - 1]) || (x < W - 1 && layer[i + 1]) || (y > 0 && layer[i - W]) || (y < H - 1 && layer[i + W])) o.push(i);
  }
  for (const i of o) cur[i] = outR * 8 + outL + 1;
  for (let i = 0; i < W * H; i++) if (layer[i]) cur[i] = layer[i] | 2048;
}

// ---------- the kitchen ----------
function bgWall(t) {
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    let l = y < 70 ? 1 : 2; if (y >= 60 && y < 76) l = bay(x, y) < (y - 60) / 16 ? 2 : 1;
    if (x % 12 < 1 && y < 112) l = Math.max(0, l - 1); // faint wallpaper stripe
    px(x, y, R.WALL, l);
  }
  // backsplash tiles behind the table
  for (let y = 112; y < 162; y++) for (let x = 0; x < W; x++) { const tx = x + ((((y - 112) / 7) | 0) % 2) * 5; px(x, y, R.WALL, (y - 112) % 7 === 6 || tx % 10 === 9 ? 1 : 3); }
  rect(0, 110, W, 2, R.WOOD, 3); rect(0, 112, W, 1, R.WOOD, 1);
  // fridge at far left
  rect(0, 30, 17, 180, R.PAPER, 2); rect(0, 30, 17, 3, R.PAPER, 3); rect(15, 30, 2, 180, R.PAPER, 1); rect(0, 88, 17, 2, R.PAPER, 0);
  rect(12, 50, 2, 22, R.INK, 2); rect(12, 98, 2, 30, R.INK, 2); rect(3, 60, 6, 5, R.RED, 3); rect(4, 61, 4, 3, R.PAPER, 4);
  // upper cabinets right
  rect(142, 20, 38, 56, R.WOOD, 2); rect(142, 20, 38, 2, R.WOOD, 4); rect(160, 20, 1, 56, R.WOOD, 0); rect(142, 74, 38, 2, R.WOOD, 0);
  rect(156, 44, 2, 8, R.WOOD, 4); rect(163, 44, 2, 8, R.WOOD, 4);
  // window with night city
  rect(21, 60, 28, 52, R.WOOD, 3); rect(23, 62, 24, 48, R.SKY, 1);
  for (let y = 62; y < 110; y++) for (let x = 23; x < 47; x++) { const g = (y - 62) / 48; px(x, y, R.SKY, bay(x, y) < g * 1.6 - 0.1 ? 3 : g > 0.15 ? 2 : 1); }
  for (let i = 0; i < 7; i++) px(25 + ((i * 11 + 3) % 21), 64 + ((i * 7) % 12), R.PAPER, 3 + (i & 1));
  ell(40, 70, 3, 3, R.PAPER, 4); ell(41, 69, 2, 2, R.PAPER, 3);
  const bl = [[23, 92, 6, 18], [29, 86, 7, 24], [36, 94, 5, 16], [41, 88, 6, 22]];
  for (const b of bl) { rect(b[0], b[1], b[2], b[3], R.INK, 2); rect(b[0], b[1], b[2], 1, R.INK, 3); }
  EM = 1; for (let k = 0; k < 14; k++) { const b = bl[k % 4]; const wx = b[0] + 1 + (k * 3) % (b[2] - 1), wy = b[1] + 3 + ((k * 5) % (b[3] - 5)); if (hash(k * 7 + ((t * 0.5) | 0) * (k % 3 === 0 ? 1 : 0)) > 0.28) px(wx, wy, R.AMB, 3); } EM = 0;
  if (((t * 10) | 0) % 14 < 2) { EM = 1; px(35, 84, R.RED, 4); EM = 0; }
  rect(34, 62, 1, 48, R.WOOD, 3); rect(23, 85, 24, 1, R.WOOD, 3); rect(21, 110, 28, 3, R.WOOD, 4); rect(21, 112, 28, 1, R.WOOD, 1);
  // calendar-free wall: a clock above the fridge side, a shelf with jars
  rect(102, 52, 24, 2, R.WOOD, 3); for (let i = 0; i < 3; i++) { rect(104 + i * 7, 42, 5, 10, R.PAPER, 2); rect(104 + i * 7, 42, 5, 2, R.YEL, 3); rect(105 + i * 7, 46, 1, 5, R.PAPER, 3); }
  // wall clock (no numerals) and election bunting
  ell(118, 70, 8, 8, R.WOOD, 2); ell(118, 70, 6, 6, R.PAPER, 4); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; px(118 + Math.round(Math.sin(a) * 5), 70 - Math.round(Math.cos(a) * 5), R.INK, 2); }
  { const ma = (t * 0.35) % (Math.PI * 2); line(118, 70, 118 + Math.round(Math.sin(ma) * 4), 70 - Math.round(Math.cos(ma) * 4), R.INK, 0); line(118, 70, 118 + 2, 70 - 2, R.INK, 1); }
  for (let x = 50; x < 142; x++) { const yy = 40 + Math.round(Math.sin((x - 50) / 92 * Math.PI) * 8); px(x, yy, R.INK, 3); if ((x - 50) % 7 === 3) { const c = [R.RED, R.PAPER, R.BLUE][((x - 50) / 7 | 0) % 3]; for (let k = 0; k < 4; k++) for (let j = 0; j < 5 - k * 1.3 | 0; j++) px(x - 1 + k, yy + 1 + j, c, c === R.PAPER ? 3 : 2); } }
  // floor
  for (let y = 206; y < H; y++) for (let x = 0; x < W; x++) px(x, y, R.FLOOR, (y - 206) % 11 === 0 || (x + (((y - 206) / 11) | 0) * 17) % 34 === 0 ? 1 : 2);
  rect(0, 204, W, 2, R.WALL, 1);
  // rug
  for (let y = 236; y < 300; y++) { const inset = (y - 236) * 0.18; for (let x = 18 + inset | 0; x < 162 - inset; x++) px(x, y, R.RED, ((x - 18) % 14 < 7 ? 1 : 0) + ((y - 236) % 8 === 0 ? 1 : 0)); }
  for (let x = 24; x < 156; x += 6) px(x, 240, R.YEL, 1);
}

function lampDraw(sw, dy) {
  const lx = 80 + sw; for (let y = 0; y < 72 + dy; y++) px(80 + Math.round(sw * y / (72 + dy)), y, R.PAPER, 1);
  EM = 1; for (let j = 0; j < 11; j++) { const w = 4 + j; for (let i = -w; i <= w; i++) px(lx + i, 71 + dy + j, R.AMB, j < 2 ? 2 : i < -w + 2 ? 4 : i > w - 2 ? 2 : 3); } rect(lx - 6, 82 + dy, 13, 2, R.AMB, 4); EM = 0;
  for (let i = -5; i <= 5; i++) px(lx + i, 70 + dy, R.INK, 1);
}

const TVX = 63, TVY = 84;
function tvDraw(t) {
  rect(TVX - 6, TVY + 27, 40, 3, R.WOOD, 3); rect(TVX - 6, TVY + 29, 40, 1, R.WOOD, 1);
  rect(TVX, TVY, 34, 26, R.INK, 2); rect(TVX, TVY, 34, 1, R.INK, 4); rect(TVX + 30, TVY + 3, 2, 2, R.RED, 3); rect(TVX + 30, TVY + 7, 2, 6, R.INK, 1);
  line(TVX + 12, TVY, TVX + 6, TVY - 9, R.INK, 4); line(TVX + 20, TVY, TVX + 27, TVY - 8, R.INK, 4);
  const sx = TVX + 2, sy = TVY + 3, f = ((t * 12) | 0);
  EM = 1;
  rect(sx, sy, 28, 20, R.TVC, 2);
  rect(sx, sy + 3, 28, 11, R.BLUE, 2); for (let i = 0; i < 6; i++) px(sx + 7 + ((i * 5) % 14), sy + 4 + ((i * 3) % 6), R.PAPER, 4);
  for (let x = 0; x < 28; x++) px(sx + x, sy + 1, R.TVC, 0 + 0), 0;
  for (let i = 0; i < 7; i++) { const c = i % 2 ? R.PAPER : R.RED; for (let k = 0; k < 4; k++) for (let j = 0; j < 3 - Math.abs(k - 1.5) | 0; j++) px(sx + i * 4 + k, sy + j, c, 3); }
  for (let i = 0; i < 4; i++) { rect(sx + 1, sy + 4 + i * 2, 5, 1, i % 2 ? R.PAPER : R.RED, 3); rect(sx + 22, sy + 4 + i * 2, 5, 1, i % 2 ? R.PAPER : R.RED, 3); } // flags
  rect(sx + 9, sy + 8, 10, 7, R.INK, 1); rect(sx + 9, sy + 8, 10, 1, R.PAPER, 4); px(sx + 14, sy + 6, R.PAPER, 3); px(sx + 14, sy + 7, R.PAPER, 2); // podium + mic
  rect(sx, sy + 14, 28, 6, R.TVC, 0); text('2008', sx + 8, sy + 15, F3, 1, R.PAPER, 4);
  // rolling bright band + noise: the TV flicker
  const band = (f * 3) % 26; for (let y = band; y < band + 3; y++) if (y < 20) for (let x = 0; x < 28; x++) if (bay(x, y + f) < 0.5) px(sx + x, sy + y, R.TVC, 4);
  for (let i = 0; i < 9; i++) px(sx + ((hash(f * 13 + i) * 28) | 0), sy + ((hash(f * 7 + i * 3) * 20) | 0), R.TVC, 4);
  if (t > 5.0 && ((t * 12) | 0) % 36 === 7) for (let x = 0; x < 28; x++) for (let y = 0; y < 20; y++) if (bay(x, y) < 0.4) px(sx + x, sy + y, R.PAPER, 4);
  EM = 0;
}

function tableDraw() {
  rect(14, 160, 152, 22, R.WOOD, 3); rect(14, 160, 152, 1, R.WOOD, 4); rect(14, 161, 152, 1, R.WOOD, 3);
  for (let y = 164; y < 182; y += 5) for (let x = 14; x < 166; x++) if ((x * 7 + y * 3) % 11 < 4) px(x, y, R.WOOD, 2);
  rect(14, 182, 152, 3, R.WOOD, 4); rect(14, 185, 152, 20, R.WOOD, 1); rect(14, 185, 152, 1, R.WOOD, 2);
  rect(70, 190, 40, 9, R.WOOD, 0); rect(71, 191, 38, 7, R.WOOD, 1); rect(88, 194, 4, 2, R.YEL, 3);
  rect(16, 205, 6, 46, R.WOOD, 1); rect(16, 205, 2, 46, R.WOOD, 2); rect(158, 205, 6, 46, R.WOOD, 1); rect(158, 205, 2, 46, R.WOOD, 2);
  ell(90, 252, 74, 3, R.FLOOR, 1);
}

// ---------- props ----------
function box(x, y, kind, o = {}) {
  const text = (a, b, c, d, e, f, g) => textE(a, b, c, d, e, f, g);
  const fw = kind === 'obama' ? 33 : kind === 'capn' ? 36 : 16, bh = kind === 'obama' ? 50 : kind === 'capn' ? 40 : 26, sw = kind === 'plain' ? 4 : 5;
  const base = kind === 'obama' ? R.BLUE : kind === 'capn' ? R.YEL : R.WOOD;
  rect(x, y, fw, bh, base, 2); rect(x, y, 1, bh, base, 3); rect(x + 1, y, fw - 1, 2, base, 3);
  rect(x + fw, y + 1, sw, bh - 1, base, 1); for (let i = 0; i < sw; i++) px(x + fw + i, y + 1 - 0, base, 2); rect(x + fw, y + 1, sw, 1, base, 2);
  rect(x + fw + 1, y + 2, sw - 1, 1, base, 2);
  rect(x, y + bh - 3, fw + sw, 3, kind === 'capn' ? R.BLUE : R.RED, kind === 'plain' ? 1 : 2);
  if (kind === 'plain') { rect(x + 2, y + 5, fw - 4, 3, R.BLUE, 2); ell(x + 8, y + 16, 4, 3, R.PAPER, 4); ell(x + 8, y + 16, 2, 1, R.WOOD, 3); rect(x + 3, y + 22, 10, 1, R.WOOD, 1); }
  if (kind === 'obama') {
    rect(x, y, fw, 12, R.RED, 2); rect(x, y, fw, 1, R.RED, 3); rect(x, y + 11, fw, 1, R.RED, 1);
    text('OBAMA', x + 2, y + 3, F7, 1, R.PAPER, 4);
    text("O's", x + 3, y + 16, F7, 2, R.INK, 1); text("O's", x + 2, y + 15, F7, 2, R.YEL, 4);
    ell(x + 16, y + 40, 9, 3, R.PAPER, 3); rect(x + 7, y + 40, 18, 1, R.PAPER, 2);
    for (let i = 0; i < 5; i++) { const ox = x + 9 + i * 4, oy = y + 36 + (i % 2); px(ox, oy, R.RED, 3); px(ox + 1, oy, R.RED, 3); px(ox, oy - 1, R.RED, 2); px(ox + 1, oy - 1, R.RED, 2); px(ox, oy + 1, R.RED, 2); px(ox + 1, oy + 1, R.RED, 2); }
    for (let i = 0; i < 4; i++) px(x + 4 + i * 8, y + 13 - 1, R.PAPER, 3);
  }
  if (kind === 'capn') {
    rect(x, y, fw, 15, R.BLUE, 2); rect(x, y, fw, 1, R.BLUE, 3); rect(x, y + 14, fw, 1, R.BLUE, 1);
    text("CAP'N", x + 3, y + 6, F7, 1, R.PAPER, 4);
    rect(x, y + 17, fw, 11, R.RED, 2); text("McCAIN'S", x, y + 20, F5, 1, R.PAPER, 4);
    ell(x + 18, y + 33, 8, 2, R.PAPER, 3);
    for (let i = 0; i < 4; i++) { px(x + 11 + i * 4, y + 31, R.YEL, 3); px(x + 12 + i * 4, y + 31, R.YEL, 3); }
  }
}
function bowl(x, y) { ell(x + 7, y + 3, 8, 4, R.PAPER, 2); rect(x, y, 15, 3, R.PAPER, 2); ell(x + 7, y + 2, 7, 3, R.PAPER, 4); ell(x + 7, y + 3, 5, 2, R.YEL, 2); px(x + 5, y + 2, R.YEL, 4); px(x + 9, y + 3, R.YEL, 4); rect(x + 3, y + 7, 9, 1, R.PAPER, 1); }
function mug(x, y, t) { rect(x, y, 7, 8, R.RED, 2); rect(x, y, 2, 8, R.RED, 3); rect(x + 5, y, 2, 8, R.RED, 1); rect(x + 7, y + 2, 2, 4, R.RED, 1); px(x + 8, y + 3, R.INK, 1); rect(x, y, 7, 1, R.RED, 4);
  for (let i = 0; i < 3; i++) { const a = (t * 13 + i * 7) % 22, yy = y - 2 - a, xx = x + 1 + i * 2 + Math.round(Math.sin(t * 2.2 + i * 2 + a * 0.18) * 1.6); px(xx, yy, R.PAPER, a < 8 ? 3 : a < 15 ? 2 : 1); if (a < 12) px(xx, yy - 1, R.PAPER, 2); } }
function wallet(x, y, inv, flat) {
  rect(x, y, 10, 7, R.WOOD, 2); rect(x, y, 10, 1, R.WOOD, 3); rect(x, y + 6, 10, 1, R.WOOD, 1);
  if (flat) { rect(x + 1, y + 1, 8, 4, R.RED, 0); rect(x + 1, y + 1, 8, 1, R.INK, 1); rect(x + 2, y + 3, 6, 1, R.RED, 1); }
  else if (!inv) { rect(x + 1, y + 1, 8, 1, R.INK, 1); rect(x + 1, y + 2, 8, 1, R.RED, 0); }
  else { rect(x + 1, y + 5, 8, 1, R.INK, 1); rect(x + 1, y + 4, 8, 1, R.RED, 0); rect(x + 5, y + 7, 4, 2, R.WOOD, 3); }
  for (let i = 0; i < 4; i++) px(x + i * 3 - 1 + 1, y + (inv ? 6 : 0), R.WOOD, 4);
}
function letter(x, y, k, em) { rect(x, y, 20, 13, R.PAPER, 3); rect(x, y + 12, 20, 1, R.PAPER, 1); rect(x + 19, y, 1, 13, R.PAPER, 2); rect(x, y, 20, 1, R.PAPER, 4); for (let i = 0; i < 20; i++) px(x + i, y + (i < 10 ? 1 + (i * 0) : 2) - 0, R.PAPER, 4);
  line(x + 1, y + 1, x + 9, y + 5, R.PAPER, 2); line(x + 18, y + 1, x + 10, y + 5, R.PAPER, 2); textE('NO', x + 5 + (k % 2), y + 3, F7, 1, R.RED, 3); rect(x + 5 + (k % 2), y + 10, 11, 1, R.RED, 1); }
function tagDraw(ax, ay, th) {
  const L = 9, tx = ax + Math.round(Math.sin(th) * 7), ty = ay + Math.round(Math.cos(th) * L);
  line(ax, ay, tx, ty, R.PAPER, 3);
  rect(tx - 12, ty, 25, 14, R.PAPER, 4); rect(tx - 12, ty, 25, 1, R.PAPER, 4); rect(tx - 12, ty + 13, 25, 1, R.PAPER, 2); rect(tx + 12, ty, 1, 14, R.PAPER, 2); rect(tx - 12, ty, 1, 14, R.PAPER, 3);
  rect(tx - 12, ty, 25, 1, R.RED, 3); rect(tx - 12, ty + 13, 25, 1, R.RED, 2); px(tx, ty + 1, R.INK, 1); px(tx - 1, ty + 1, R.INK, 1);
  textE('$40', tx - 8, ty + 3, F7, 1, R.INK, 1); textE('$40', tx - 9, ty + 3, F7, 1, R.RED, 3);
}
const PAD = [62, 161];
const STROKES = [[3, 8, 3, 2], [3, 2, 10, 2], [10, 2, 10, 8], [10, 8, 3, 8], [10, 2, 13, 0], [13, 0, 13, 6], [13, 6, 10, 8], [5, 4, 8, 4], [5, 6, 8, 6]];
const SPTS = []; for (const s of STROKES) { const n = Math.max(Math.abs(s[2] - s[0]), Math.abs(s[3] - s[1])); for (let i = 0; i <= n; i++) SPTS.push([Math.round(lerp(s[0], s[2], i / n)), Math.round(lerp(s[1], s[3], i / n))]); }
function pad(prog) {
  rect(PAD[0], PAD[1], 18, 10, R.PAPER, 4); rect(PAD[0], PAD[1] + 9, 18, 1, R.PAPER, 2); rect(PAD[0] + 17, PAD[1], 1, 10, R.PAPER, 3);
  const n = Math.floor(prog * SPTS.length); for (let i = 0; i < n; i++) px(PAD[0] + 1 + SPTS[i][0], PAD[1] + 1 + SPTS[i][1], R.INK, 2);
  return n > 0 ? [PAD[0] + 1 + SPTS[n - 1][0], PAD[1] + 1 + SPTS[n - 1][1]] : null;
}

// ---------- characters ----------
const HW = [4, 6, 7, 8, 9, 9, 10, 10, 10, 10, 10, 10, 10, 10, 10, 9, 9, 8, 8, 7, 6, 4];
function head(h) {
  const x = h.x | 0, top = (h.y | 0) - 11, sk = h.skin, hr = h.hair === 'A' ? R.HAIRA : R.HAIRB, wide = h.hair === 'B';
  rect(x - 4, top + 19, 8, 8, sk, 1); // neck
  for (let r = 0; r < 22; r++) {
    let hw = HW[r]; if (wide && r >= 7 && r <= 18) hw++; if (!wide && r >= 16) hw--;
    for (let c = -hw; c < hw; c++) { let l = 2; if (r <= 3) l = 3; else if (c < -hw + 2 && r < 15) l = 3; if (c >= hw - 2) l = 1; if (r >= 18) l = 1; if (r >= 19 && c > hw - 4) l = 0 + 1; px(x + c, top + r, sk, l); }
    if (r >= 9 && r <= 13) { px(x - hw - 1, top + r, sk, 2); px(x + hw, top + r, sk, 1); if (r >= 10 && r <= 12) { px(x - hw, top + r, sk, 1); px(x + hw - 1, top + r, sk, 1); } }
  }
  // hair
  if (h.hair === 'A') {
    for (let r = 0; r < 8; r++) for (let c = -11; c < 11; c++) { const hw = HW[r] + (r < 7 ? 1 : 0); if (c < -hw || c >= hw) continue; const jag = r === 6 ? ((c + 20) * 5) % 4 < 2 : r === 7 ? ((c + 20) * 7) % 5 < 1 : true; const side = r >= 5 && Math.abs(c + 0.5) > 8.5; if (r < 6 || jag || (side && r < 9)) px(x + c, top + r, hr, r < 2 ? 3 : (c + r) % 5 === 0 ? 3 : 2); }
    for (let i = 0; i < 4; i++) px(x - 8 + i * 5, top - 1, hr, 2); px(x - 3, top - 2, hr, 2); px(x + 3, top - 2, hr, 3); px(x + 8, top - 1, hr, 1);
    for (let r = 6; r < 12; r++) { px(x - HW[r] , top + r, hr, 1); px(x + HW[r] - 1, top + r, hr, 1); }
  } else {
    for (let r = 0; r < 7; r++) for (let c = -11; c < 11; c++) { const hw = HW[r] + (wide && r >= 3 ? 1 : 0) + (r < 5 ? 1 : 0); if (c < -hw || c >= hw) continue; const part = r >= 4 && r <= 5 && c > -3 && c < 5 ? (c - 0 + r) % 3 !== 0 : false; const cut = r === 6 && c > -hw + 3 && c < hw - 3; const cut2 = r === 5 && c > -4 && c < 4 + (c % 2 === 0 ? 0 : -1); if (!cut && !cut2 && !(r === 5 && c > 4 && c < hw - 2)) px(x + c, top + r, hr, r < 2 ? 4 : r < 4 ? 3 : 2); }
    for (let c = -12; c < -7; c++) px(x + c, top + 5, hr, 2); for (let r = 4; r < 11; r++) { px(x - HW[r] - 1, top + r, hr, r > 8 ? 1 : 2); px(x + HW[r], top + r, hr, 1); }
    for (let i = 0; i < 5; i++) px(x - 4 + i * 2, top - 1 + (i % 2), hr, 4 - (i % 2));
    for (let c = 3; c < 9; c++) px(x + c, top + 4, hr, 1);
  }
  // face
  const ey = top + 9, e = h.eye, brHair = h.hair === 'A' ? R.HAIRA : R.HAIRB, brL = h.hair === 'A' ? 1 : 2;
  const eyeAt = (ex, mirror) => {
    if (e === -1) { px(ex, ey + 2, sk, 0); px(ex + 1, ey + 1, sk, 0); px(ex + 2, ey + 1, sk, 0); px(ex + 3, ey + 2, sk, 0); return; }
    if (e < 0.2) { rect(ex, ey + 2, 4, 1, sk, 0); return; }
    const eh = e >= 1.5 ? 5 : e >= 0.8 ? 4 : 2, y0 = e >= 1.5 ? ey - 1 : ey + (4 - eh);
    rect(ex, y0, 4, eh, R.PAPER, 4); rect(ex, y0 + eh - 1, 4, 1, R.PAPER, 3);
    if (eh < 4) rect(ex, ey, 4, 4 - eh, sk, 1);
    const pxo = clamp(1 + h.px, 0, 2), pyo = clamp(1 + h.py, 0, eh - 2); rect(ex + pxo, y0 + pyo, 2, 2, R.INK, 0);
    if (eh >= 4 && h.spark) px(ex + (mirror ? 2 : 1), y0 + pyo, R.PAPER, 4); else if (eh >= 4) px(ex + pxo + (mirror ? 0 : 1), y0 + pyo, R.PAPER, 3);
    if (eh < 4) rect(ex, y0 - 1, 4, 1, sk, 0);
  };
  eyeAt(x - 7, false); eyeAt(x + 3, true);
  const bw = h.eye >= 1.5 ? 1 : 0; // brows
  const brow = (bx, side) => {
    for (let i = 0; i < 5; i++) {
      const outer = side < 0 ? i : 4 - i; let dy = 0; // outer: 0 = outer end, 4 = inner end
      if (h.btilt > 0) dy = outer <= 1 ? 1 : outer >= 3 ? -1 : 0; // sad: inner ends up
      if (h.btilt < 0) dy = outer >= 3 ? 1 : outer <= 1 ? -1 : 0; // set: inner ends down
      let rise = h.brow + bw; if (h.doubt) rise += side > 0 ? 2 : -1;
      px(bx + i, top + 7 - rise + dy, brHair, brL);
    }
  };
  brow(x - 8, -1); brow(x + 3, 1);
  px(x - 1, top + 14, sk, 1); px(x, top + 14, sk, 1); px(x - 1, top + 13, sk, 3);
  // mouth
  const my = top + 17, m = h.mouth;
  if (m === 'flat') rect(x - 2, my, 4, 1, sk, 0);
  else if (m === 'frown') { rect(x - 2, my, 4, 1, sk, 0); px(x - 3, my + 1, sk, 0); px(x + 2, my + 1, sk, 0); }
  else if (m === 'smile') { rect(x - 2, my, 4, 1, sk, 0); px(x - 3, my - 1, sk, 0); px(x + 2, my - 1, sk, 0); }
  else if (m === 'smirk') { rect(x - 2, my, 3, 1, sk, 0); px(x + 1, my - 1, sk, 0); px(x + 2, my - 1, sk, 0); }
  else if (m === 'grin') { rect(x - 3, my - 1, 6, 3, R.RED, 0); rect(x - 3, my - 1, 6, 1, R.PAPER, 4); px(x - 4, my - 1, sk, 0); px(x + 3, my - 1, sk, 0); px(x - 1, my + 1, R.RED, 2); px(x, my + 1, R.RED, 2); rect(x - 3, my + 2, 6, 1, sk, 1); }
  else if (m === 'o') { rect(x - 1, my - 1, 3, 3, R.RED, 0); px(x, my, R.RED, 1); }
  else if (m === 'wow') { rect(x - 2, my - 1, 4, 4, R.RED, 0); rect(x - 1, my + 1, 2, 1, R.RED, 2); rect(x - 2, my - 1, 4, 1, R.PAPER, 4); }
  else if (m === 'grimace') { for (let i = -3; i < 3; i++) px(x + i, my + ((i + 3) % 2), sk, 0); }
  if (h.hair === 'A') { px(x - 5, my + 2, sk, 1); px(x + 4, my + 2, sk, 1); }
}
function body(b) {
  const cx = b.x | 0, sy = (b.sy | 0), A = b.hair === 'A', hw = A ? 16 : 13, r = A ? R.HOOD : R.SHIRT;
  for (let y = sy; y < 192; y++) { const k = y - sy, w = hw - (k < 1 ? 5 : k < 2 ? 3 : k < 4 ? 1 : 0); for (let c = -w; c < w; c++) { let l = 2; if (c < -w + 2) l = 3; if (c >= w - 3) l = 1; if (k < 3) l = 3; px(cx + c, y, r, l); } }
  if (A) {
    for (let c = -7; c < 7; c++) { px(cx + c, sy - 2, R.HOOD, 1); } rect(cx - 8, sy - 1, 16, 3, R.HOOD, 1); rect(cx - 6, sy + 1, 12, 1, R.HOOD, 0);
    line(cx - 3, sy + 2, cx - 3, sy + 12, R.PAPER, 3); line(cx + 3, sy + 2, cx + 3, sy + 10, R.PAPER, 3); px(cx - 3, sy + 13, R.PAPER, 4); px(cx + 3, sy + 11, R.PAPER, 4);
    rect(cx - 9, sy + 22, 18, 1, R.HOOD, 1);
  } else {
    for (let i = 0; i < 6; i++) { rect(cx - 5 + i, sy + i, 1, 1, R.PAPER, 4); rect(cx + 4 - i, sy + i, 1, 1, R.PAPER, 4); } rect(cx - 5, sy, 10, 1, R.PAPER, 4);
    for (let i = 0; i < 5; i++) { px(cx - 5 + i, sy + 1 + i, R.PAPER, 3); px(cx + 4 - i, sy + 1 + i, R.PAPER, 3); }
    line(cx, sy + 6, cx, 190, R.SHIRT, 1); for (let i = 0; i < 4; i++) px(cx + 1, sy + 9 + i * 8, R.PAPER, 4);
  }
}
function arm(l1, sh, el, ha, A, hand) {
  const prev = cur; cur = l1; const r = A ? R.HOOD : R.SHIRT, sk = A ? R.SKA : R.SKB;
  const stamp = (x, y, rr, ll) => { for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) px(x + i, y + j, rr, (i < 0 && j < 0) ? 4 : (i > 0 && j > 0) ? 2 : 3); };
  line(sh[0], sh[1], el[0], el[1], r, 2, stamp); line(el[0], el[1], ha[0], ha[1], r, 2, stamp);
  const hw = hand.w || 4, hh = hand.h || 4, x0 = Math.round(ha[0] - hw / 2), y0 = Math.round(ha[1] - hh / 2);
  rect(x0, y0, hw, hh, sk, 2); rect(x0, y0, hw, 1, sk, 3); rect(x0, y0 + hh - 1, hw, 1, sk, 1); rect(x0 + hw - 1, y0, 1, hh, sk, 1);
  if (hand.fist) { for (let i = 1; i < hw - 1; i++) px(x0 + i, y0 + (hh > 4 ? 2 : 1), sk, 1); }
  if (hand.point) { rect(x0 - 3, y0 + 1, 3, 1, sk, 3); px(x0 - 3, y0 + 2, sk, 1); }
  cur = prev;
}

// ---------- choreography (word times from scenes/cereal-scene/timeline.json) ----------
const LET_T = [3.55, 4.0, 4.41], LET_END = [[27, 167], [31, 171], [26, 175]];
const BL_A = [6.55, 8.6, 11.7, 13.0], BL_B = [1.1, 6.9, 11.2, 12.6];
const inWin = (t, arr, d = 0.14) => arr.some((a) => t >= a && t < a + d);
function mouthA(t) {
  if (t >= 9.5) return t > 10.85 && t < 11.1 ? 'smile' : 'grin';
  if (t < 2.78) return 'frown'; if (t < 3.3) return 'flat'; if (t < 3.5) return 'frown';
  if ((t >= 3.52 && t < 3.9) || (t >= 4.02 && t < 4.3) || (t >= 4.42 && t < 4.7)) return 'grimace';
  if (t < 5.85) return 'frown'; if (t < 7.5) return 'flat'; if (t < 7.9) return 'wow'; if (t < 8.7) return 'smirk'; return 'grin';
}
function mouthB(t) {
  if (t >= 9.5) return (t >= 10.25 && t < 10.7) || (t >= 12.4 && t < 12.7) ? 'wow' : 'grin';
  if (t < 1.5) return 'flat'; if (t < 2.7) return 'o'; if (t < 3.5) return 'frown';
  if ((t >= 3.52 && t < 3.9) || (t >= 4.02 && t < 4.3) || (t >= 4.42 && t < 4.7)) return 'grimace';
  if (t < 6.5) return 'frown'; if (t < 7.0) return 'flat'; if (t < 8.85) return 'smirk'; if (t < 9.1) return 'wow'; if (t < 9.4) return 'smile'; return 'grin';
}
function poseA(t, f) {
  const hero = t >= 9.5, cx = hero ? 50 : 60;
  let hy = hero ? kf(t, [[9.5, -24], [9.6, -21], [9.8, -28], [10.0, -26], [10.2, -26]]) : kf(t, [[0, 4], [2.6, 4], [2.8, 2], [3.1, 2], [3.3, 4], [3.5, 4], [3.58, -1], [3.8, 6], [3.98, 6], [4.04, 1], [4.28, 10], [4.4, 10], [4.46, 5], [4.78, 16], [5.8, 16], [6.15, 6], [6.6, 3], [7.4, 3], [7.52, -1], [7.74, 3], [8.0, 6], [8.4, 4], [8.8, 6], [9.1, 3], [9.5, 3]]);
  hy = Math.round(hy + (hero ? Math.round(Math.sin(t * 3.0) * 0.8) : Math.round(Math.sin(t * 2.4) * 0.6)));
  const lean = hero ? 0 : Math.round(kf(t, [[7.7, 0], [8.0, 3], [9.3, 3], [9.5, 0]]));
  let e = hero ? kf(t, [[9.5, 2], [9.8, 2], [10.0, 1]]) : kf(t, [[0, 0.3], [2.7, 0.3], [2.82, 1], [3.2, 1], [3.32, 0.3], [3.5, 0.3], [3.56, 0], [5.6, 0], [5.78, 1], [7.5, 1], [7.56, 2], [7.8, 2], [7.95, 1], [9.5, 1]]);
  if (e >= 0.8 && inWin(t, BL_A)) e = 0;
  const happy = hero && ((t >= 10.0 && t < 10.55) || (t >= 12.1 && t < 12.3));
  const px_ = hero ? kf(t, [[9.5, 1], [10.6, 1], [10.7, 1], [11.6, 1], [11.8, 1], [13.9, 1]]) : kf(t, [[0, 0], [2.78, 0], [2.85, 1], [3.25, 1], [3.3, 0], [5.7, 0], [5.85, 1], [7.9, 1], [8.0, 0], [9.3, 0], [9.4, 1]]);
  const py_ = hero ? kf(t, [[9.5, -1], [10.6, -1], [10.8, 0], [11.5, 0], [11.7, 1], [12.4, 1], [12.6, 0], [13.9, 0]]) : kf(t, [[0, 1], [3.3, 1], [5.7, 1], [5.85, -1], [7.0, -1], [7.1, 1], [7.5, 1], [7.56, 0], [7.9, 0], [8.0, 1], [9.4, 1], [9.5, 0]]);
  const brow = Math.round(hero ? kf(t, [[9.5, 2], [10.5, 2], [11.5, 1]]) : kf(t, [[0, 0], [2.78, 1], [3.2, 1], [3.3, 0], [3.5, 0], [3.6, -1], [5.7, -1], [5.85, 0], [6.0, 1], [7.0, 1], [7.1, 0], [7.5, 0], [7.56, 3], [7.8, 3], [8.0, 0], [9.3, 1], [9.5, 1]]));
  const btilt = hero ? 0 : Math.round(kf(t, [[0, 1], [5.8, 1], [6.0, 0], [7.9, 0], [8.0, -1], [8.7, -1], [8.9, 0]]));
  const cover = hero ? 0 : kf(t, [[0, 1], [2.75, 1], [2.85, 0.55], [3.2, 0.55], [3.3, 1], [4.6, 1], [4.75, 0], [7.5, 0]]);
  const sketch = hero ? 0 : kf(t, [[7.6, 0], [7.8, 1], [9.3, 1], [9.45, 0]]);
  return { cx, hx: cx + lean, hy: 124 + hy, e: happy ? -1 : e, pxx: Math.round(px_), pyy: Math.round(py_), brow, btilt, mouth: mouthA(t), cover, sketch, hero, spark: hero && t < 11.5 };
}
function poseB(t, f) {
  const hero = t >= 9.5, cx = hero ? 112 : 100;
  let hy = hero ? kf(t, [[9.5, -26], [9.6, -23], [9.8, -28], [10.0, -27], [10.3, -27]]) : kf(t, [[0, 3], [1.4, 3], [1.6, 1], [2.0, 0], [2.5, 0], [2.75, 4], [3.0, 5], [3.5, 5], [3.58, 1], [3.82, 7], [3.98, 7], [4.05, 3], [4.28, 10], [4.4, 10], [4.46, 6], [4.78, 13], [6.3, 13], [6.6, 8], [7.0, 6], [7.7, 6], [7.95, 2], [8.5, 2], [8.9, 0], [9.5, 0]]);
  hy = Math.round(hy + Math.round(Math.sin(t * (hero ? 3.3 : 2.1) + 1) * 0.7));
  const lean = hero ? 0 : Math.round(kf(t, [[7.6, 0], [8.0, -4], [8.7, -4], [9.3, -2], [9.5, 0]]));
  let e = hero ? kf(t, [[9.5, 2], [10.2, 2], [10.4, 1.6]]) : kf(t, [[0, 1], [1.4, 1], [2.0, 1.5], [2.6, 1.5], [2.8, 0.5], [3.4, 0.5], [3.54, 0], [4.6, 0], [4.78, 0.5], [6.3, 0.5], [6.5, 1], [8.8, 1], [8.95, 2], [9.5, 2]]);
  if (e >= 0.8 && e < 1.5 && inWin(t, BL_B)) e = 0;
  const happy = hero && ((t >= 10.7 && t < 11.3) || (t >= 12.8 && t < 13.0));
  const px_ = hero ? kf(t, [[9.5, -1], [10.7, -1], [11.0, -1], [13.9, -1]]) : kf(t, [[0, 0], [6.4, 0], [6.5, -1], [9.5, -1]]);
  const py_ = hero ? kf(t, [[9.5, 1], [10.5, 1], [10.6, 0], [13.9, 0]]) : kf(t, [[0, 1], [1.5, 1], [1.8, -1], [2.1, 0], [2.7, 1], [6.4, 1], [6.5, 0], [9.5, 0]]);
  const brow = Math.round(hero ? 2 : kf(t, [[0, -1], [1.6, 0], [2.0, 2], [2.6, 2], [2.8, -1], [3.6, -1], [6.5, 0], [8.8, 0], [8.95, 3], [9.5, 2]]));
  const btilt = hero ? 0 : Math.round(kf(t, [[0, 1], [1.5, 0], [2.7, 1], [6.5, 0]]));
  const cheek = hero ? 0 : kf(t, [[0, 0], [3.3, 0], [3.6, 0.7], [4.7, 1], [4.85, 0.4], [6.3, 0.4], [6.5, 0]]);
  const chin = hero ? 0 : kf(t, [[6.4, 0], [6.7, 1], [7.9, 1], [8.1, 0]]);
  return { cx, hx: cx + lean, hy: 128 + hy, e: happy ? -1 : e, pxx: Math.round(px_), pyy: Math.round(py_), brow, btilt, doubt: !hero && t >= 7.0 && t < 8.85, mouth: mouthB(t), cheek, chin, hero, spark: hero && t < 11.8 };
}
const mix2 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
const mid = (a, b, side) => [(a[0] + b[0]) / 2 + side * 4, (a[1] + b[1]) / 2 + 6];

function drawFounder(L0, L1, p, A, t) {
  cur = L0;
  head({ x: p.hx, y: p.hy, skin: A ? R.SKA : R.SKB, hair: A ? 'A' : 'B', eye: p.e, px: p.pxx, py: p.pyy, brow: p.brow, btilt: p.btilt, doubt: p.doubt, mouth: p.mouth, spark: p.spark });
  body({ x: p.cx + (p.hx - p.cx) * 0.5, sy: p.hy + 13, hair: A ? 'A' : 'B' });
  cur = L1;
}
function armsA(L1, p, t, f) {
  const cx = p.cx, sy = p.hy + 14, shL = [cx - 14, sy], shR = [cx + 14, sy];
  if (p.hero) {
    const bx = 62, by = Math.round(kf(t, [[9.5, 118], [9.58, 124], [9.8, 75], [9.95, 82], [10.1, 79], [10.3, 80]])) + (t > 10.3 ? Math.round(Math.sin(t * 3.0)) : 0);
    cur = L1; box(bx, by, 'obama');
    const hL = [bx - 1, by + 30], hR = [bx - 1, by + 45];
    arm(L1, shL, [cx - 8, sy + 22], hL, true, { w: 5, h: 5, fist: true }); arm(L1, shR, [cx + 12, sy + 24], hR, true, { w: 5, h: 5, fist: true });
    return { bx, by };
  }
  const L0 = [cx - 15, 167], R0 = [cx + 15, 167];
  const fL = [p.hx - 9, p.hy + 4], fR = [p.hx + 9, p.hy + 4];
  const cv = p.cover, big = cv > 0.6;
  let hL = mix2(L0, fL, cv), hR = mix2(R0, fR, cv); let pen = null;
  if (p.sketch > 0) { const tip = pad(clamp(kf(t, [[7.85, 0], [9.3, 1]]), 0, 1)) || [PAD[0] + 2, PAD[1] + 8]; const jit = (f % 2) ? 1 : 0; pen = [tip[0] + 5 + jit, tip[1] - 3]; hR = mix2(hR, pen, p.sketch); }
  const elL = [cx - 17, 167], elR = [cx + 17, 167];
  arm(L1, shL, elL, hL, true, { w: big ? 5 : 4, h: big ? 7 : 4 }); arm(L1, shR, elR, hR, true, { w: big ? 5 : 4, h: big ? 7 : 4 });
  if (pen && p.sketch > 0.5) { cur = L1; const tip = [pen[0] - 5 - (f % 2 ? 1 : 0), pen[1] + 3]; line(tip[0], tip[1], pen[0] + 2, pen[1] - 6, R.YEL, 3); px(tip[0], tip[1], R.INK, 1); px(pen[0] + 2, pen[1] - 6, R.RED, 3); }
  return null;
}
function armsB(L1, p, t, f) {
  const cx = p.cx, sy = p.hy + 14, shL = [cx - 12, sy], shR = [cx + 12, sy];
  if (p.hero) {
    const pointK = kf(t, [[9.6, 0], [9.8, 1], [10.5, 1], [10.7, 0]]), pump = kf(t, [[10.15, 0], [10.3, 1], [10.5, 0.2], [10.65, 0], [12.3, 0], [12.45, 1], [12.65, 0]]);
    const restL = [cx - 9, 129], pointP = [cx - 24, 128], restR = [cx + 10, 129], pumpP = [cx + 15, 96];
    const hL = mix2(restL, pointP, pointK), hR = mix2(restR, pumpP, pump);
    arm(L1, shL, mid(shL, hL, -1), hL, false, { w: 4, h: 4, point: pointK > 0.7 }); arm(L1, shR, mid(shR, hR, 1), hR, false, { w: 4, h: 4, fist: true });
    return;
  }
  const wx = kf(t, [[0, -15], [1.45, -15], [1.7, -11], [2.0, -9], [2.8, -9], [3.0, -16]]), wy0 = kf(t, [[0, 168], [1.45, 168], [1.7, 154], [2.0, 148], [2.3, 148], [2.7, 149], [2.95, 170], [3.0, 170]]);
  const shake = t > 2.25 && t < 2.68 ? Math.round(Math.sin(f * 2.9) * 2) : 0, shx = t > 2.25 && t < 2.68 ? Math.round(Math.cos(f * 2.3)) : 0;
  const hL = [cx + wx + shx, wy0 + shake];
  const R0 = [cx + 15, 168], fR = [p.hx + 9, p.hy + 5], chinP = [p.hx + 3, p.hy + 12];
  let hR = mix2(R0, fR, p.cheek * 0.8); hR = mix2(hR, chinP, p.chin);
  arm(L1, shL, [cx - 15, 167], hL, false, { w: 4, h: 4 }); arm(L1, shR, [cx + 16, 167], hR, false, p.chin > 0.5 ? { w: 6, h: 5, fist: true } : { w: 4, h: 4 });
  if (t < 3.0) { cur = L1; const inv = t >= 2.08; if (t < 1.45) wallet(hL[0] - 4, hL[1] - 8, false); else wallet(hL[0] - 5, hL[1] - 7, inv); }
}

function sparkles(bx, by, t) {
  EM = 1; const sp = [[bx - 5, by + 4], [bx + 42, by + 9], [bx + 37, by - 5], [bx - 3, by + 32]];
  sp.forEach((s, k) => { const ph = ((t * 4.2 + k * 1.3) % 3); if (ph > 1.5) return; const x = s[0], y = s[1]; px(x, y, R.PAPER, 4); if (ph > 0.4) { px(x - 1, y, R.AMB, 4); px(x + 1, y, R.AMB, 4); px(x, y - 1, R.AMB, 4); px(x, y + 1, R.AMB, 4); } if (ph > 0.9) { px(x - 2, y, R.AMB, 3); px(x + 2, y, R.AMB, 3); px(x, y - 2, R.AMB, 3); px(x, y + 2, R.AMB, 3); } });
  EM = 0;
}

// ---------- frame ----------
const sc = document.createElement('canvas'); sc.width = W; sc.height = H; const sctx = sc.getContext('2d'); const img = sctx.createImageData(W, H);
const cv = document.createElement('canvas'); cv.width = OW; cv.height = OH; document.body.appendChild(cv);
const ctx = cv.getContext('2d'); ctx.imageSmoothingEnabled = false;
const L0 = newLayer(), L1 = newLayer(), main = cur;

function legs() { for (const [cx, r, l] of [[60, R.BLUE, 1], [100, R.INK, 3]]) { rect(cx - 12, 205, 9, 38, r, l); rect(cx + 3, 205, 9, 38, r, l); rect(cx - 12, 205, 2, 38, r, l + 1); rect(cx + 3, 205, 2, 38, r, l + 1); rect(cx - 14, 242, 12, 6, R.INK, 1); rect(cx + 2, 242, 12, 6, R.INK, 1); rect(cx - 14, 242, 12, 1, R.INK, 3); rect(cx + 2, 242, 12, 1, R.INK, 3); } }

function frame(t, f) {
  cur = main; EM = 0; L0.fill(0); L1.fill(0);
  const sw = Math.round(1.4 * Math.sin(((Math.floor(t * 12) / 12) * 2 * Math.PI) / 3.2));
  bgWall(t); legs();
  const tq = Math.floor(t * 12 + 0.001) / 12, fq = Math.floor(t * 12 + 0.001);
  const A = poseA(tq, fq), B = poseB(tq, fq);
  tvDraw(t); lampDraw(sw, t >= 9.5 ? -12 : 0);
  cur = L0; drawFounder(L0, L1, B, false, tq); drawFounder(L0, L1, A, true, tq); cur = main; composite(L0);
  tableDraw();
  // table props
  const hero = t >= 9.5;
  bowl(102, 168); if (!hero) box(118, 146, 'plain');
  mug(88, 163, t);
  if (!hero) { const pr = pad(kf(tq, [[7.85, 0], [9.3, 1]])); } else { pad(1); }
  if (t >= 2.98) wallet(88, 176, 0, true);
  LET_T.forEach((lt, k) => { if (t >= lt) { const e = LET_END[k]; letter(e[0], e[1], k); if (t < lt + 0.17) { EM = 0; for (let i = 0; i < 3; i++) { px(e[0] - 2 - i, e[1] + 11 - (t - lt) * 30 * (i % 2), R.PAPER, 3); px(e[0] + 22 + i, e[1] + 11 - (t - lt) * 30 * ((i + 1) % 2), R.PAPER, 3); } } } });
  if (hero) {
    const dy = Math.round(kf(t, [[9.5, -70], [9.62, -70], [9.78, 0], [9.84, 2], [9.9, 0]]));
    box(84, 130 + dy, 'capn');
    if (t > 9.76 && t < 9.95) { for (let i = 0; i < 4; i++) { px(80 - i * 2, 170 - ((t - 9.76) * 22) * (i % 2 ? 1 : 0.4), R.PAPER, 3); px(129 + i * 2, 170 - ((t - 9.76) * 22) * (i % 2 ? 0.4 : 1), R.PAPER, 3); } }
  }
  // arms and hands (front layer)
  cur = L1; armsB(L1, B, tq, fq); const info = armsA(L1, A, tq, fq);
  if (hero && info) { const ay = Math.round(kf(t, [[9.51, -26], [9.68, 3], [9.78, -2], [9.9, 0]])); const th = 1.05 * Math.exp(-(t - 9.51) / 1.7) * Math.cos(((t - 9.51) * 2 * Math.PI) / 1.25); tagDraw(info.bx + 6, info.by + 50 + ay, th); }
  cur = main; composite(L1);
  if (hero && info) sparkles(info.bx, info.by, t);
  // falling letters
  LET_T.forEach((lt, k) => { if (t < lt && t > lt - 0.32) { const u = (t - (lt - 0.32)) / 0.32, e = LET_END[k]; letter(Math.round(e[0] + 8 * (1 - u) + Math.sin(u * 9) * 2), Math.round(lerp(-16, e[1], u * u)), k); } });
  // title card 2008 (pixel type drawn by hand), stamped on "2008."
  if (t >= 0.47 && t < 3.35) {
    const a = t < 2.9 ? 1 : 1 - (t - 2.9) / 0.3, pop = t < 0.6 ? 4 : 3, wd = textW('2008', F7, pop), x0 = Math.round(84 - wd / 2), y0 = pop === 4 ? 58 : 62;
    const put = (r, l, dx, dy) => drawText('2008', x0 + dx, y0 + dy, F7, pop, (a_, b_) => { if (bay(a_, b_) < a) px(a_, b_, r, l); });
    EM = 0; for (let yy = y0 - 4; yy < y0 + pop * 7 + 4; yy++) for (let xx = x0 - 5; xx < x0 + wd + 5; xx++) if (bay(xx, yy) < a * 0.97) px(xx, yy, R.INK, (yy === y0 - 4 || yy === y0 + pop * 7 + 3 || xx === x0 - 5 || xx === x0 + wd + 4) ? 3 : 0);
    EM = 1; put(R.INK, 1, 2, 2); put(R.RED, 2, 1, 1); put(R.PAPER, 4, 0, 0); EM = 0;
  }
  resolve(t, sw);
  const shot = t < 5.0 ? 0 : t < 9.5 ? 1 : 2, crop = [[22, 30, 120, 213], [44, 62, 90, 160], [36, 50, 90, 160]][shot];
  const k = shot === 0 ? 9 : 12; ctx.fillStyle = '#0b0a16'; ctx.fillRect(0, 0, OW, OH); ctx.drawImage(sc, crop[0], crop[1], crop[2], crop[3], 0, 0, crop[2] * k * (OW / 1080), crop[3] * k * (OH / 1920));
}

function resolve(t, sw) {
  const d = img.data, gain = 1 + 0.3 * kf(t, [[9.5, 0], [9.9, 1]]), fl = Math.floor(t * 12), flick = 0.62 + 0.38 * hash(fl * 5 + 1) + (t > 5.0 && fl % 36 === 7 ? 0.5 : 0), lx = 80 + sw;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = y * W + x, v = main[i], chr = v & 2048, idx = (v & 1023) - 1, r = idx >> 3, l = idx & 7; let c;
    if (v & 1024) c = warm[r * 5 + l];
    else {
      const dx = (x - lx) / 62, dy = (y - 150) / 70, w1 = Math.exp(-(dx * dx + dy * dy) * 1.7), w2 = Math.exp(-(((x - lx) ** 2 + (y - (t >= 9.5 ? 68 : 80)) ** 2)) / 500);
      const wl = Math.min(1.2, (w1 * 0.9 + w2) * gain), tx = (x - 80) / 62, ty = (y - 98) / 58, tvc = Math.exp(-(tx * tx + ty * ty) * 2.6) * flick;
      const mn = Math.exp(-(((x - 34) ** 2 + (y - 86) ** 2)) / 2600) * 0.6;
      const s = -1.5 + 2.7 * wl + 0.8 * tvc + 0.4 * mn, th = bay2(x, y);
      const lv = clamp(l + Math.floor(s + (chr ? 0.5 : th)), 0, 4), cp = clamp(tvc * 0.8 + mn * 0.7 - wl * 1.0, 0, 1);
      c = cp > (chr ? 0.55 : bay2(x + 1, y)) ? cool[r * 5 + lv] : warm[r * 5 + lv];
    }
    const o = i * 4; d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 255;
  }
  sctx.putImageData(img, 0, 0);
}

window.KF = { width: OW, height: OH, fps: 30, duration: 13.9, canvas: cv, render: (i, t) => frame(t, i) };
window.KF_READY = true;
