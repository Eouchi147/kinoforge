// ink.js: the pen (copied from stories/dollar-shave/video/ink.js). Every cel shape goes through here: one even black
// outline, flat greys, a little boil on twos.
export const TAU = Math.PI * 2;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (t) => { t = clamp(t); return t * t * (3 - 2 * t); };
export const remap = (x, a, b, c, d) => c + (d - c) * clamp((x - a) / (b - a));
export function hash(n) { n = Math.imul((n | 0) ^ 0x9e3779b9, 0x85ebca6b); n ^= n >>> 13; n = Math.imul(n, 0xc2b2ae35); n ^= n >>> 16; return (n >>> 0) / 4294967296; }
export function rng(seed) { let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export const n1 = (t, s = 0) => 0.5 * Math.sin(t + s) + 0.3 * Math.sin(t * 2.3 + s * 1.7 + 1.1) + 0.2 * Math.sin(t * 5.1 + s * 0.3 + 2.2);
export const rot = (x, y, a) => { const c = Math.cos(a), s = Math.sin(a); return [x * c - y * s, x * s + y * c]; };
export const INK = '#121110';
export const WHITE = '#f4f2ec';
// black and white: a silver-print grey scale (keys kept from the two-strip palette of the source so the copied rig works;
// every value is a neutral grey now). The only colour in the whole film is the Busier mark in the last beat.
export const P = {
  ink: '#121110', cream: '#f4f2ec', paper: '#e2e0da', tan: '#c6c3bc', kraft: '#a6a39c', kraftD: '#7c7974', wood: '#66635e', woodD: '#41403c',
  coral: '#57554f', coralL: '#b9b6ae', brick: '#33322f', brickD: '#232220', ochre: '#d3d0c8', ochreL: '#fbfaf6', gold: '#9c9990',
  teal: '#2a2927', tealL: '#9c9a93', tealD: '#1d1c1b', tealK: '#121212', sage: '#bebbb3', grey: '#8a8780', greyD: '#4a4844', night: '#262625',
  steel: '#6f6d68', glow: '#fffdf4',
};
export function grey(v) { const c = Math.round(clamp(v) * 255); return `rgb(${c},${c},${c})`; }

// pen state: ctx, outline weight in world units (kept even on screen by the camera), boil amount and its seed
export const S = { ctx: null, ink: 6.5, boil: 0.9, seed: 1, n: 0 };
export function use(ctx) { S.ctx = ctx; }
export function jit(k = 1) { return (hash(S.seed * 7919 + (S.n++)) - 0.5) * 2 * S.boil * k; }

// ---------------------------------------------------------------- paths
export function ell(cx, cy, rx, ry, r = 0) { const p = new Path2D(); p.ellipse(cx + jit(), cy + jit(), Math.max(0.2, rx + jit(0.5)), Math.max(0.2, ry + jit(0.5)), r, 0, TAU); return p; }
export function spline(pts, closed = true, k = 1) { // Catmull-Rom through the points
  const p = new Path2D(); const n = pts.length; if (n < 2) return p;
  const q = pts.map((a) => [a[0] + jit(k), a[1] + jit(k)]);
  const g = (i) => closed ? q[(i + n) % n] : q[clamp(i, 0, n - 1)];
  p.moveTo(q[0][0], q[0][1]);
  const m = closed ? n : n - 1;
  for (let i = 0; i < m; i++) {
    const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
    p.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]);
  }
  if (closed) p.closePath(); return p;
}
export function poly(pts, closed = true, k = 1) { const p = new Path2D(); pts.forEach((a, i) => { const x = a[0] + jit(k), y = a[1] + jit(k); i ? p.lineTo(x, y) : p.moveTo(x, y); }); if (closed) p.closePath(); return p; }
export function rrect(x, y, w, h, r) { const p = new Path2D(); x += jit(); y += jit(); p.roundRect(x, y, w, h, r); return p; }
export function seg(x0, y0, x1, y1) { const p = new Path2D(); p.moveTo(x0 + jit(), y0 + jit()); p.lineTo(x1 + jit(), y1 + jit()); return p; }
export function qcurve(x0, y0, cx, cy, x1, y1) { const p = new Path2D(); p.moveTo(x0 + jit(), y0 + jit()); p.quadraticCurveTo(cx + jit(), cy + jit(), x1 + jit(), y1 + jit()); return p; }
export function star(cx, cy, r0, r1, n = 5, a0 = -Math.PI / 2) { const pts = []; for (let i = 0; i < n * 2; i++) { const r = i % 2 ? r1 : r0, a = a0 + i * Math.PI / n; pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } return poly(pts, true, 0.5); }

// ---------------------------------------------------------------- inking
// a "shape" is [path, fill] (filled, outlined) or { p, fill, w } (a stroked tube of width w: the rubber hose)
function outline(it) { const c = S.ctx; if (it.p) { c.lineWidth = it.w + 2 * S.ink; c.stroke(it.p); } else { c.lineWidth = 2 * S.ink; c.stroke(it[0]); c.fill(it[0]); } }
function paint(it) { const c = S.ctx; if (it.p) { c.strokeStyle = it.fill; c.lineWidth = it.w; c.stroke(it.p); } else { c.fillStyle = it[1]; c.fill(it[0]); } }
export function group(items) { // one silhouette: all outlines first, then all fills
  const c = S.ctx; c.save(); c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = INK; c.fillStyle = INK;
  for (const it of items) outline(it);
  for (const it of items) paint(it);
  c.restore();
}
export function shape(p, fill) { group([[p, fill]]); }
export function hose(p, w, fill) { group([{ p, fill, w }]); }
export function line(p, w = S.ink, col = INK) { const c = S.ctx; c.save(); c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = col; c.lineWidth = w; c.stroke(p); c.restore(); }
export function fill(p, col) { const c = S.ctx; c.fillStyle = col; c.fill(p); }

// a noodle limb: from a to b with rest length L; slack bows it out to one side (bend = +1 or -1, or any factor)
export function noodle(ax, ay, bx, by, L, bend = 1, cap = 150, side = 0, rest = true) {
  const dx = bx - ax, dy = by - ay, d = Math.hypot(dx, dy) || 1e-3;
  const sag = d < L ? Math.min(cap, Math.sqrt(L * L - d * d) * 0.62) : 0;
  let nx = -dy / d * bend, ny = dx / d * bend;
  if (side) { // slack hangs like a chain: elbows down and a little out, but never below the lower end (it rests on something)
    const gx = side * 0.5, gy = 0.86; if (nx * gx + ny * gy < 0) { nx = -nx; ny = -ny; }
    nx = nx * 0.6 + gx * 0.4; ny = ny * 0.6 + gy * 0.4; const m = Math.hypot(nx, ny) || 1; nx /= m; ny /= m;
  }
  let cx = (ax + bx) / 2 + nx * sag, cy = (ay + by) / 2 + ny * sag;
  if (side) { const my = rest ? Math.max(ay, by) + 6 : Math.min(Math.max(ay, by) + 130, 1080); if (cy > my) { cx += side * (cy - my) * 0.9; cy = my; } }
  const p = new Path2D(); p.moveTo(ax, ay); p.quadraticCurveTo(cx + jit(), cy + jit(), bx, by);
  return { p, ang: Math.atan2(by - cy, bx - cx), cx, cy };
}
