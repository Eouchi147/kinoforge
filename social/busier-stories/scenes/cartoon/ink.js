// ink.js: the drawing hand of the cartoon scene.
// Everything a cel animator's line does, as pure functions of (points, seed):
//   - seeded noise, easing
//   - point paths (splines, ellipses, tubes, capsules) in plain arrays
//   - the boil: a warp field that re-seeds every 3 frames, so every outline re-wobbles like a retraced drawing
//   - variable-width ink (thicker on the side away from the light, tapered open strokes)
//   - groups: outlines first, fills second, so parts of one body share a single silhouette line
//   - cel shadow as a crescent (one shadow tone), paper and gouache textures
export const TAU = Math.PI * 2;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const hash = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453123; return x - Math.floor(x); };
export const hash2 = (x, y) => { const v = Math.sin(x * 127.1 + y * 311.7) * 43758.5453123; return v - Math.floor(v); };
export function rng(seed = 1) { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
export function n1(x, seed = 0) { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash(i + seed * 57.3), hash(i + 1 + seed * 57.3), u) * 2 - 1; }
export function n2(x, y, seed = 0) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf), s = seed * 17.17;
  const a = hash2(xi + s, yi - s), b = hash2(xi + 1 + s, yi - s), c = hash2(xi + s, yi + 1 - s), d = hash2(xi + 1 + s, yi + 1 - s);
  return (lerp(lerp(a, b, u), lerp(c, d, u), v)) * 2 - 1;
}
export const E = {
  lin: (t) => t,
  i: (t) => t * t * t, o: (t) => 1 - Math.pow(1 - t, 3), io: (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  i2: (t) => t * t, o2: (t) => 1 - (1 - t) * (1 - t), io2: (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2),
  o4: (t) => 1 - Math.pow(1 - t, 4), i4: (t) => t * t * t * t,
  ob: (t) => { const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); },
  ob2: (t) => { const c = 3.4; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); },
  ib: (t) => { const c = 1.9; return (c + 1) * t * t * t - c * t * t; },
  oe: (t) => (t === 0 ? 0 : t === 1 ? 1 : Math.pow(2, -9 * t) * Math.sin((t * 8 - 0.75) * (TAU / 3)) + 1),
  step: (t) => (t < 1 ? 0 : 1),
};

// ---------------------------------------------------------------- colour
export function hex(h) { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
export function rgb(c, a = 1) { return a >= 1 ? `rgb(${c[0] | 0},${c[1] | 0},${c[2] | 0})` : `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`; }
export function mixc(a, b, t, al = 1) { const A = hex(a), B2 = hex(b); return rgb([lerp(A[0], B2[0], t), lerp(A[1], B2[1], t), lerp(A[2], B2[2], t)], al); }
export function alpha(h, a) { return rgb(hex(h), a); }

// ---------------------------------------------------------------- points
export const mat = (tx, ty, rot = 0, sx = 1, sy = sx) => { const c = Math.cos(rot), s = Math.sin(rot); return [c * sx, s * sx, -s * sy, c * sy, tx, ty]; };
export const xf = (m, pts) => pts.map((p) => [m[0] * p[0] + m[2] * p[1] + m[4], m[1] * p[0] + m[3] * p[1] + m[5]]);
export const xp = (m, x, y) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]];
export const rot2 = (x, y, a) => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)];

// Catmull-Rom through control points, sampled to short segments
export function spline(c, closed = false, step = 7) {
  const n = c.length, out = []; if (n < 2) return c.slice();
  const g = (i) => (closed ? c[(i + n) % n] : c[clamp(i, 0, n - 1)]);
  const segs = closed ? n : n - 1;
  for (let i = 0; i < segs; i++) {
    const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
    const d = Math.hypot(p2[0] - p1[0], p2[1] - p1[1]); const k = Math.max(2, Math.ceil(d / step));
    for (let j = 0; j < k; j++) {
      const t = j / k, t2 = t * t, t3 = t2 * t;
      out.push([
        0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
        0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)]);
    }
  }
  if (!closed) out.push(c[n - 1].slice());
  return out;
}
export function ell(cx, cy, rx, ry, rot = 0, a0 = 0, a1 = TAU, n = 0) {
  const k = n || Math.max(10, Math.ceil(Math.abs(a1 - a0) * Math.max(rx, ry) / 6)); const out = []; const full = Math.abs(a1 - a0) >= TAU - 1e-6;
  const c = Math.cos(rot), s = Math.sin(rot);
  for (let i = 0; i < (full ? k : k + 1); i++) { const a = a0 + (a1 - a0) * i / k; const x = Math.cos(a) * rx, y = Math.sin(a) * ry; out.push([cx + x * c - y * s, cy + x * s + y * c]); }
  return out;
}
export function quad(x0, y0, cx, cy, x1, y1, step = 6) {
  const k = Math.max(3, Math.ceil((Math.hypot(cx - x0, cy - y0) + Math.hypot(x1 - cx, y1 - cy)) / step)); const out = [];
  for (let i = 0; i <= k; i++) { const t = i / k, u = 1 - t; out.push([u * u * x0 + 2 * u * t * cx + t * t * x1, u * u * y0 + 2 * u * t * cy + t * t * y1]); }
  return out;
}
export function poly(c, step = 9) { // straight-edged polygon, subdivided so the boil can bend its edges
  const out = []; const n = c.length;
  for (let i = 0; i < n; i++) { const a = c[i], b = c[(i + 1) % n]; const k = Math.max(1, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / step)); for (let j = 0; j < k; j++) out.push([lerp(a[0], b[0], j / k), lerp(a[1], b[1], j / k)]); }
  return out;
}
export function line(x0, y0, x1, y1, step = 8) { const k = Math.max(1, Math.ceil(Math.hypot(x1 - x0, y1 - y0) / step)); const o = []; for (let j = 0; j <= k; j++) o.push([lerp(x0, x1, j / k), lerp(y0, y1, j / k)]); return o; }
export function rrect(x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2); const o = []; const q = (cx, cy, a) => { for (let i = 0; i <= 4; i++) { const t = a + (Math.PI / 2) * i / 4; o.push([cx + Math.cos(t) * r, cy + Math.sin(t) * r]); } };
  q(x + w - r, y + r, -Math.PI / 2); q(x + w - r, y + h - r, 0); q(x + r, y + h - r, Math.PI / 2); q(x + r, y + r, Math.PI);
  return poly(o, 9);
}
export function capsule(x0, y0, x1, y1, r0, r1 = r0) {
  const a = Math.atan2(y1 - y0, x1 - x0); const o = [];
  for (let i = 0; i <= 8; i++) { const t = a - Math.PI / 2 + Math.PI * i / 8; o.push([x1 + Math.cos(t) * r1, y1 + Math.sin(t) * r1]); }
  for (let i = 0; i <= 8; i++) { const t = a + Math.PI / 2 + Math.PI * i / 8; o.push([x0 + Math.cos(t) * r0, y0 + Math.sin(t) * r0]); }
  return poly(o, 8);
}
// a limb: centre line + width function -> closed outline. Returns {pts, left, right} (sides as open point lists)
export function tube(center, wf, capA = true, capB = false) {
  const n = center.length; const L = [], R = []; let tot = 0; const len = [0];
  for (let i = 1; i < n; i++) { tot += Math.hypot(center[i][0] - center[i - 1][0], center[i][1] - center[i - 1][1]); len.push(tot); }
  for (let i = 0; i < n; i++) {
    const a = center[Math.max(0, i - 1)], b = center[Math.min(n - 1, i + 1)]; let tx = b[0] - a[0], ty = b[1] - a[1]; const l = Math.hypot(tx, ty) || 1; tx /= l; ty /= l;
    const h = wf(tot ? len[i] / tot : 0) / 2; L.push([center[i][0] - ty * h, center[i][1] + tx * h]); R.push([center[i][0] + ty * h, center[i][1] - tx * h]);
  }
  const pts = []; const cap = (c, from, to) => { const r = Math.hypot(from[0] - c[0], from[1] - c[1]); const a0 = Math.atan2(from[1] - c[1], from[0] - c[0]); for (let i = 1; i < 6; i++) { const a = a0 - Math.PI * i / 6; pts.push([c[0] + Math.cos(a) * r, c[1] + Math.sin(a) * r]); } };
  for (let i = 0; i < n; i++) pts.push(L[i]);
  if (capB) cap(center[n - 1], L[n - 1], R[n - 1]);
  for (let i = n - 1; i >= 0; i--) pts.push(R[i]);
  if (capA) cap(center[0], R[0], L[0]);
  return { pts, left: L, right: R };
}

// ---------------------------------------------------------------- the boil
export const INK = { color: '#1c1533', seed: 0, amp: 1.3, freq: 0.019, light: [0.62, -0.78], w: 4.2 };
export function W(pts, amp) { // warp points through the boil field
  const a = amp ?? INK.amp, f = INK.freq, s = INK.seed; const out = new Array(pts.length);
  for (let i = 0; i < pts.length; i++) { const x = pts[i][0], y = pts[i][1]; out[i] = [x + a * n2(x * f, y * f, s), y + a * n2(x * f + 31.7, y * f + 11.3, s + 7)]; }
  return out;
}

export function trace(ctx, pts, closed = true) { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); if (closed) ctx.closePath(); }
export function fillPts(ctx, pts, fill) { trace(ctx, pts); ctx.fillStyle = fill; ctx.fill(); }

// variable-width ink stroke
export function inkLine(ctx, pts, o = {}) {
  const n = pts.length; if (n < 2) return;
  const closed = !!o.closed, w = o.w ?? INK.w, vary = o.vary ?? 0.3, sd = (o.seed ?? 0) * 3.1 + INK.seed * 3.7;
  const t0 = o.t0 ?? 0.22, t1 = o.t1 ?? 0.22, lw = o.lightW ?? (closed ? 0.55 : 0);
  const len = new Float32Array(n); let tot = 0;
  for (let i = 1; i < n; i++) { tot += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); len[i] = tot; }
  let sgn = 1;
  if (lw) { let ar = 0; for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n]; ar += a[0] * b[1] - b[0] * a[1]; } sgn = ar >= 0 ? 1 : -1; }
  const L = new Array(n), R = new Array(n);
  for (let i = 0; i < n; i++) {
    const a = pts[closed ? (i - 1 + n) % n : Math.max(0, i - 1)], b = pts[closed ? (i + 1) % n : Math.min(n - 1, i + 1)];
    let tx = b[0] - a[0], ty = b[1] - a[1]; const tl = Math.hypot(tx, ty) || 1; tx /= tl; ty /= tl; const nx = -ty, ny = tx;
    let h = w * 0.5 * (1 + vary * n1(len[i] * 0.028 + sd, 5));
    if (!closed && tot) { const s = len[i] / tot; h *= lerp(t0, 1, smooth(0, 0.32, s)) * lerp(t1, 1, smooth(1, 0.68, s)); }
    if (lw) h *= 1 + lw * Math.max(-0.35, (nx * INK.light[0] + ny * INK.light[1]) * sgn);
    L[i] = [pts[i][0] + nx * h, pts[i][1] + ny * h]; R[i] = [pts[i][0] - nx * h, pts[i][1] - ny * h];
  }
  ctx.fillStyle = o.color ?? INK.color;
  ctx.beginPath();
  if (closed) {
    ctx.moveTo(L[0][0], L[0][1]); for (let i = 1; i < n; i++) ctx.lineTo(L[i][0], L[i][1]); ctx.closePath();
    ctx.moveTo(R[n - 1][0], R[n - 1][1]); for (let i = n - 2; i >= 0; i--) ctx.lineTo(R[i][0], R[i][1]); ctx.closePath();
    ctx.fill();
    ctx.strokeStyle = o.color ?? INK.color; ctx.lineJoin = 'round'; ctx.lineWidth = w * 0.5; trace(ctx, pts, true); ctx.stroke();
  } else {
    ctx.moveTo(L[0][0], L[0][1]); for (let i = 1; i < n; i++) ctx.lineTo(L[i][0], L[i][1]); for (let i = n - 1; i >= 0; i--) ctx.lineTo(R[i][0], R[i][1]); ctx.closePath(); ctx.fill();
  }
}
// cel shadow: the shape in shadow tone, with a lit copy slid toward the light on top
export function crescent(ctx, pts, base, sh, dx, dy) {
  ctx.save(); trace(ctx, pts); ctx.clip(); ctx.fillStyle = sh; ctx.fill(); ctx.translate(dx, dy); trace(ctx, pts); ctx.fillStyle = base; ctx.fill(); ctx.restore();
}
// group: all outlines first, then all fills. Parts that overlap share one silhouette line.
export function group(ctx, shapes, o = {}) {
  for (const s of shapes) { const w = s.w ?? o.w ?? INK.w; if (w > 0) inkLine(ctx, s.pts, { closed: true, w: w * 2, seed: s.seed, color: s.ink ?? o.ink, lightW: s.lightW ?? o.lightW }); }
  for (const s of shapes) {
    if (s.sh) crescent(ctx, s.pts, s.fill, s.sh, s.dx ?? o.dx ?? 9, s.dy ?? o.dy ?? -9); else fillPts(ctx, s.pts, s.fill);
  }
}
export function clipPts(ctx, pts) { trace(ctx, pts); ctx.clip(); }

// ---------------------------------------------------------------- textures
export function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
// paper: mid grey with grain, fibres and blotches, to be laid over the frame with 'overlay' / 'soft-light'
export function paperCanvas(w, h, seed = 3) {
  const c = canvas(w, h), g = c.getContext('2d'), id = g.createImageData(w, h), d = id.data, r = rng(seed);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const v = 128 + (r() - 0.5) * 34 + n2(x * 0.011, y * 0.011, seed) * 13 + n2(x * 0.004, y * 0.09, seed + 2) * 7 + n2(x * 0.11, y * 0.005, seed + 4) * 6 + n2(x * 0.045, y * 0.045, seed + 6) * 7;
    const i = (y * w + x) * 4; d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255;
  }
  g.putImageData(id, 0, 0); return c;
}
// gouache: lay semi-opaque brush streaks of nearby tones inside a clip
export function streaks(ctx, box, tones, o = {}) {
  const r = rng(o.seed ?? 1), n = o.n ?? 60, ang = o.angle ?? 0, len = o.len ?? 260, wid = o.wid ?? 22, al = o.alpha ?? 0.12;
  const [x0, y0, x1, y1] = box;
  for (let i = 0; i < n; i++) {
    const x = lerp(x0, x1, r()), y = lerp(y0, y1, r()), l = len * (0.4 + r() * 0.9), w = wid * (0.4 + r() * 0.9), a = ang + (r() - 0.5) * (o.jit ?? 0.14);
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.globalAlpha = al * (0.5 + r() * 0.8); ctx.fillStyle = tones[(r() * tones.length) | 0];
    ctx.beginPath(); ctx.moveTo(-l / 2, -w * 0.2); ctx.quadraticCurveTo(0, -w * 0.62, l / 2, -w * 0.1); ctx.quadraticCurveTo(l * 0.1, w * 0.55, -l / 2, w * 0.3); ctx.closePath(); ctx.fill(); ctx.restore();
  }
  ctx.globalAlpha = 1;
}
