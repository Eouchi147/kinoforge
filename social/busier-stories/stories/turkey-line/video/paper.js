// paper.js: colour cut-paper toolkit for the three.js collage theatre (deterministic: seeded rng only).
// A "piece" is one bit of cut or torn paper: its art is drawn once on a 2D canvas (paper stock, lighter core at the
// cut edge, any printed detail), then mapped on a quad that lives in a real 3D stage, so the lamp casts real contact
// shadows between layers. Path language and the fixed hand-cut wobble follow proto/p09-paper-kingdom/paper.js.
import * as THREE from 'three';

export function rng(seed = 1) {
  let a = seed >>> 0;
  const f = () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  f.range = (lo, hi) => lo + (hi - lo) * f();
  return f;
}
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const noise1 = (t, seed = 0) => 0.5 * Math.sin(t + seed) + 0.25 * Math.sin(t * 2.3 + seed * 1.7 + 1.1) + 0.125 * Math.sin(t * 5.1 + seed * 0.3 + 2.2) + 0.0625 * Math.sin(t * 11.7 + 3.3 + seed);
export const mk = (w, h) => { const c = document.createElement('canvas'); c.width = Math.max(1, Math.ceil(w)); c.height = Math.max(1, Math.ceil(h)); return c; };
export const ctx2d = (c) => c.getContext('2d', { willReadFrequently: true });
export const rgb = (c, a = 1) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
export const mixc = (A, B, k) => A.map((v, j) => lerp(v, B[j], k));
export const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
export const shade = (c, k) => c.map((v) => clamp(v * k, 0, 255));

// ------------------------------------------------------------------ paths -> polylines
export function parse(d) {
  const tk = d.match(/[MLQCZ]|-?\d*\.?\d+(?:e-?\d+)?/g); const subs = []; let cur = null, i = 0, cmd = '', x = 0, y = 0;
  const n = () => +tk[i++];
  while (i < tk.length) {
    if (/[MLQCZ]/.test(tk[i])) cmd = tk[i++];
    if (cmd === 'M') { x = n(); y = n(); cur = [[x, y]]; subs.push(cur); cmd = 'L'; }
    else if (cmd === 'L') { x = n(); y = n(); cur.push([x, y]); }
    else if (cmd === 'Q') {
      const a = n(), b = n(), e = n(), f = n(); const k = Math.max(5, Math.ceil((Math.hypot(a - x, b - y) + Math.hypot(e - a, f - b)) / 4));
      for (let j = 1; j <= k; j++) { const t = j / k, m = 1 - t; cur.push([m * m * x + 2 * m * t * a + t * t * e, m * m * y + 2 * m * t * b + t * t * f]); }
      x = e; y = f;
    } else if (cmd === 'C') {
      const a = n(), b = n(), c = n(), dd = n(), e = n(), f = n();
      const L = Math.hypot(a - x, b - y) + Math.hypot(c - a, dd - b) + Math.hypot(e - c, f - dd); const k = Math.max(6, Math.ceil(L / 4));
      for (let j = 1; j <= k; j++) { const t = j / k, m = 1 - t; cur.push([m * m * m * x + 3 * m * m * t * a + 3 * m * t * t * c + t * t * t * e, m * m * m * y + 3 * m * m * t * b + 3 * m * t * t * dd + t * t * t * f]); }
      x = e; y = f;
    } else if (cmd === 'Z') { cmd = ''; }
    else i++;
  }
  return subs;
}
export const circle = (cx, cy, r, n = 0) => ellipse(cx, cy, r, r, 0, n || Math.max(18, Math.ceil(r * 1.2)));
export function ellipse(cx, cy, rx, ry, rot = 0, n = 0) {
  n = n || Math.max(18, Math.ceil(Math.max(rx, ry) * 1.2)); let s = ''; const c = Math.cos(rot), si = Math.sin(rot);
  for (let k = 0; k < n; k++) { const a = k / n * 2 * Math.PI, x = rx * Math.cos(a), y = ry * Math.sin(a); s += (k ? 'L ' : 'M ') + (cx + x * c - y * si).toFixed(2) + ' ' + (cy + x * si + y * c).toFixed(2) + ' '; }
  return s + 'Z ';
}
export const poly = (pts) => 'M ' + pts.map((p) => p[0].toFixed(2) + ' ' + p[1].toFixed(2)).join(' L ') + ' Z ';
export const rect = (x, y, w, h) => poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]);
export function rrect(x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  return `M ${x + r} ${y} L ${x + w - r} ${y} Q ${x + w} ${y} ${x + w} ${y + r} L ${x + w} ${y + h - r} Q ${x + w} ${y + h} ${x + w - r} ${y + h} L ${x + r} ${y + h} Q ${x} ${y + h} ${x} ${y + h - r} L ${x} ${y + r} Q ${x} ${y} ${x + r} ${y} Z `;
}
// a limb: capsule from (0,0) to (0,L), half-widths a (top) and b (bottom)
export function limb(L, a, b) {
  return `M ${-a} 0 C ${-a} ${-a * 1.33} ${a} ${-a * 1.33} ${a} 0 L ${b} ${L} C ${b} ${L + b * 1.33} ${-b} ${L + b * 1.33} ${-b} ${L} Z `;
}

function densify(P, step) {
  const Q = P.length > 2 && Math.hypot(P[0][0] - P[P.length - 1][0], P[0][1] - P[P.length - 1][1]) < 1e-6 ? P.slice(0, -1) : P;
  const out = []; const N = Q.length;
  for (let k = 0; k < N; k++) {
    const a = Q[k], b = Q[(k + 1) % N]; const n = Math.max(1, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / step));
    for (let j = 0; j < n; j++) out.push([lerp(a[0], b[0], j / n), lerp(a[1], b[1], j / n)]);
  }
  return out;
}
const area = (P) => { let s = 0; for (let k = 0; k < P.length; k++) { const a = P[k], b = P[(k + 1) % P.length]; s += a[0] * b[1] - b[0] * a[1]; } return s / 2; };
function toPath(subs) { const p = new Path2D(); for (const P of subs) { p.moveTo(P[0][0], P[0][1]); for (let k = 1; k < P.length; k++) p.lineTo(P[k][0], P[k][1]); p.closePath(); } return p; }
// scissor cut: slow wobble + small waver, fixed per seed (edges never boil). torn: rough fibrous outline plus an
// inner outline where the printed face stops and the white core shows.
export function cut(d, o = {}) {
  const { seed = 1, step = 3, amp = 0.55, freq = 0.05, hf = 0.2, fib = 0.25, rule = 'nonzero', inset = 0, insetVar = 0 } = o;
  const r = rng(seed * 7919 + 13); const subs = [], inner = [];
  parse(d).forEach((P, si) => {
    const D = densify(P, step); const N = D.length; const out = [], inn = []; let s = 0; const sgn = area(D) > 0 ? 1 : -1;
    for (let k = 0; k < N; k++) {
      const a = D[(k - 1 + N) % N], b = D[(k + 1) % N]; let tx = b[0] - a[0], ty = b[1] - a[1]; const tl = Math.hypot(tx, ty) || 1; tx /= tl; ty /= tl;
      if (k) s += Math.hypot(D[k][0] - D[k - 1][0], D[k][1] - D[k - 1][1]);
      const off = amp * noise1(s * freq, seed * 1.37 + si) + hf * noise1(s * freq * 5.7, seed * 0.71 + 3 + si) + fib * (r() - 0.5);
      const ox = D[k][0] - ty * off, oy = D[k][1] + tx * off; out.push([ox, oy]);
      if (inset) { const w = inset + insetVar * (0.6 * noise1(s * 0.11, seed * 2.1 + si) + 0.5 * noise1(s * 0.43, seed + 9) + 0.5 * (r() - 0.5)); const q = Math.max(0.6, w) * sgn; inn.push([ox - ty * q, oy + tx * q]); }
    }
    subs.push(out); if (inset) inner.push(inn);
  });
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (const P of subs) for (const q of P) { x0 = Math.min(x0, q[0]); y0 = Math.min(y0, q[1]); x1 = Math.max(x1, q[0]); y1 = Math.max(y1, q[1]); }
  return { p: toPath(subs), pin: inset ? toPath(inner) : null, rule, subs, bb: [x0, y0, x1, y1] };
}
export const torn = (d, o = {}) => cut(d, { amp: 1.3, freq: 0.07, hf: 0.8, fib: 0.9, step: 2.2, inset: 1.9, insetVar: 1.5, ...o });

// ------------------------------------------------------------------ tileable noise
function tileValue(N, cells, seed) {
  const r = rng(seed); const G = new Float32Array(cells * cells); for (let k = 0; k < G.length; k++) G[k] = r();
  const out = new Float32Array(N * N); const fade = (t) => t * t * (3 - 2 * t);
  for (let y = 0; y < N; y++) {
    const fy = y / N * cells, Y = Math.floor(fy), v = fade(fy - Y), y0 = (Y % cells) * cells, y1 = ((Y + 1) % cells) * cells;
    for (let x = 0; x < N; x++) {
      const fx = x / N * cells, X = Math.floor(fx), u = fade(fx - X), x0 = X % cells, x1 = (X + 1) % cells;
      out[y * N + x] = lerp(lerp(G[y0 + x0], G[y0 + x1], u), lerp(G[y1 + x0], G[y1 + x1], u), v);
    }
  }
  return out;
}
export function tileFbm(N, base, oct, seed, gain = 0.55) {
  const out = new Float32Array(N * N); let norm = 0, a = 1;
  for (let o = 0; o < oct; o++) { const v = tileValue(N, base << o, seed + o * 101); for (let k = 0; k < out.length; k++) out[k] += v[k] * a; norm += a; a *= gain; }
  for (let k = 0; k < out.length; k++) out[k] /= norm; return out;
}
function wrapDraw(N, x0, y0, x1, y1, pad, fn) { // call fn(ox, oy) for each wrap offset that touches the tile
  for (const ox of [-N, 0, N]) for (const oy of [-N, 0, N]) {
    if (Math.max(x0, x1) + ox < -pad || Math.min(x0, x1) + ox > N + pad || Math.max(y0, y1) + oy < -pad || Math.min(y0, y1) + oy > N + pad) continue; fn(ox, oy);
  }
}
function fibres(g, N, count, seed, colorFn, wMin = 0.5, wMax = 1.2, lMin = 8, lMax = 40) {
  const r = rng(seed); g.lineCap = 'round';
  for (let k = 0; k < count; k++) {
    const x = r() * N, y = r() * N, a = r() * Math.PI * 2, L = lMin + r() * (lMax - lMin), b1 = (r() - 0.5) * 1.6, b2 = (r() - 0.5) * 1.6;
    g.strokeStyle = colorFn(r); g.lineWidth = wMin + r() * (wMax - wMin);
    wrapDraw(N, x, y, x + Math.cos(a) * L, y + Math.sin(a) * L, lMax, (ox, oy) => {
      const X = x + ox, Y = y + oy; g.beginPath(); g.moveTo(X, Y);
      g.bezierCurveTo(X + Math.cos(a + b1) * L * 0.35, Y + Math.sin(a + b1) * L * 0.35, X + Math.cos(a + b2) * L * 0.7, Y + Math.sin(a + b2) * L * 0.7, X + Math.cos(a) * L, Y + Math.sin(a) * L); g.stroke();
    });
  }
}
function mottle(g, N, seed, amt, cells = 4, fine = 0.035) {
  const img = g.getImageData(0, 0, N, N), d = img.data, m = tileFbm(N, cells, 4, seed), t = tileFbm(N, 128, 1, seed + 7);
  for (let k = 0; k < N * N; k++) { const v = 1 + amt * (m[k] - 0.5) * 2 + (t[k] - 0.5) * 2 * fine; d[k * 4] = clamp(d[k * 4] * v, 0, 255); d[k * 4 + 1] = clamp(d[k * 4 + 1] * v, 0, 255); d[k * 4 + 2] = clamp(d[k * 4 + 2] * v, 0, 255); }
  g.putImageData(img, 0, 0);
}

// ------------------------------------------------------------------ paper stocks (512 px tiles at TS texture px per stage px)
export const TS = 2, TN = 512;
// hand-painted paper: dry-brush streaks in a dominant direction over a flat coat (the Eric Carle kind of sheet)
export function painted(base, seed, { strokes = 70, dir = 0.15, spread = 0.2, contrast = 0.13, mott = 0.07, hue = 7, wid = [10, 40], len = [150, 460] } = {}) {
  const N = TN, c = mk(N, N), g = ctx2d(c), r = rng(seed * 31 + 5);
  g.fillStyle = rgb(base); g.fillRect(0, 0, N, N); g.lineCap = 'round';
  for (let k = 0; k < strokes; k++) {
    const x = r() * N, y = r() * N, a = dir + (r() - 0.5) * 2 * spread, L = lerp(len[0], len[1], r()), W = lerp(wid[0], wid[1], r() * r());
    const v = 1 + (r() - 0.5) * 2 * contrast, col = [clamp(base[0] * v + (r() - 0.5) * hue, 0, 255), clamp(base[1] * v + (r() - 0.5) * hue, 0, 255), clamp(base[2] * v + (r() - 0.5) * hue, 0, 255)];
    const ca = Math.cos(a), sa = Math.sin(a), bend = (r() - 0.5) * 30, nb = Math.max(3, Math.round(W / 2.4));
    const B = []; for (let j = 0; j < nb; j++) B.push([(j / (nb - 1) - 0.5) * W, 0.08 + 0.3 * r(), r() * 0.25 * L, r() * 0.25 * L, 1.2 + r() * 1.8]);
    wrapDraw(N, x, y, x + ca * L, y + sa * L, W + 40, (ox, oy) => {
      for (const [off, al, s0, s1, lw] of B) {
        const X0 = x + ox - sa * off + ca * s0, Y0 = y + oy + ca * off + sa * s0, X1 = x + ox - sa * off + ca * (L - s1), Y1 = y + oy + ca * off + sa * (L - s1);
        g.strokeStyle = rgb(col, al); g.lineWidth = lw; g.beginPath(); g.moveTo(X0, Y0); g.quadraticCurveTo((X0 + X1) / 2 - sa * bend, (Y0 + Y1) / 2 + ca * bend, X1, Y1); g.stroke();
      }
    });
  }
  mottle(g, N, seed + 3, mott);
  fibres(g, N, 60, seed + 11, (q) => `rgba(255,250,235,${0.03 + 0.05 * q()})`, 0.5, 1.0, 8, 30);
  return c;
}
// kraft / sugar paper: flat colour, visible fibres, faint laid lines
export function kraft(base, seed, { fib = 420, laid = 0.035, mott = 0.07 } = {}) {
  const N = TN, c = mk(N, N), g = ctx2d(c);
  g.fillStyle = rgb(base); g.fillRect(0, 0, N, N);
  mottle(g, N, seed + 1, mott, 4, 0.05);
  g.fillStyle = `rgba(40,20,5,${laid})`; for (let y = 0; y < N; y += 8) g.fillRect(0, y, N, 1.4);
  fibres(g, N, fib, seed + 3, (q) => rgb(shade(base, 0.62), 0.10 + 0.2 * q()), 0.5, 1.3, 8, 44);
  fibres(g, N, fib * 0.5, seed + 5, (q) => rgb(mixc(base, [255, 245, 225], 0.55), 0.10 + 0.18 * q()), 0.5, 1.1, 6, 30);
  return c;
}
// newsprint: greeked columns (bars, never letters), a rule, a halftone block
export function newsprint(seed, base = [226, 219, 202], ink = [58, 54, 50]) {
  const N = TN, c = mk(N, N), g = ctx2d(c), r = rng(seed * 17 + 3);
  g.fillStyle = rgb(base); g.fillRect(0, 0, N, N);
  const colW = N / 4;
  for (let ci = 0; ci < 4; ci++) {
    const x0 = ci * colW + 7, x1 = (ci + 1) * colW - 7; let y = 6;
    while (y < N - 4) {
      const kind = r();
      if (kind < 0.07 && y < N - 70) { // halftone picture block
        const h = 48 + (r() * 3 | 0) * 8; g.fillStyle = rgb(ink, 0.16); g.fillRect(x0, y, x1 - x0, h);
        for (let yy = y + 3; yy < y + h - 2; yy += 5) for (let xx = x0 + 3; xx < x1 - 2; xx += 5) { const rad = 0.6 + 1.6 * (0.5 + 0.5 * Math.sin(xx * 0.05 + yy * 0.07 + ci * 2)); g.fillStyle = rgb(ink, 0.6); g.beginPath(); g.arc(xx + ((yy / 5 | 0) % 2) * 2.5, yy, rad, 0, 7); g.fill(); }
        y += h + 8;
      } else if (kind < 0.16) { // headline bars
        g.fillStyle = rgb(ink, 0.8); let x = x0; while (x < x1 - 12) { const w = 10 + r() * 26; g.fillRect(x, y, Math.min(w, x1 - x), 5.5); x += w + 5; } y += 11;
      } else { // body line of word bars
        g.fillStyle = rgb(ink, 0.5 + 0.2 * r()); let x = x0; const end = r() < 0.12 ? lerp(x0, x1, 0.3 + 0.5 * r()) : x1;
        while (x < end - 4) { const w = 4 + r() * 13; g.fillRect(x, y, Math.min(w, end - x), 2.3); x += w + 2.6; } y += 5.6;
      }
    }
  }
  mottle(g, N, seed + 2, 0.05, 4, 0.04);
  fibres(g, N, 160, seed + 4, (q) => `rgba(120,100,70,${0.06 + 0.08 * q()})`, 0.4, 0.9, 6, 26);
  return c;
}
// printed pattern papers, drawn over a stock tile
export function stripes(tile, col, { pitch = 24, w = 8, angle = 0, a = 0.9 } = {}) {
  const N = TN, c = mk(N, N), g = ctx2d(c); g.drawImage(tile, 0, 0); g.fillStyle = rgb(col, a);
  if (angle === 0) for (let x = 0; x < N; x += pitch) g.fillRect(x, 0, w, N); else for (let y = 0; y < N; y += pitch) g.fillRect(0, y, N, w);
  return c;
}
export function dots(tile, col, { pitch = 32, r = 5, a = 0.9 } = {}) {
  const N = TN, c = mk(N, N), g = ctx2d(c); g.drawImage(tile, 0, 0); g.fillStyle = rgb(col, a);
  for (let y = 0, j = 0; y < N; y += pitch / 2, j++) for (let x = (j % 2) * pitch / 2; x < N; x += pitch) { g.beginPath(); g.arc(x + pitch / 4, y + pitch / 4, r, 0, 7); g.fill(); }
  return c;
}
export function gingham(tile, col, { pitch = 32, a = 0.4 } = {}) {
  const N = TN, c = mk(N, N), g = ctx2d(c); g.drawImage(tile, 0, 0); g.fillStyle = rgb(col, a);
  for (let x = 0; x < N; x += pitch) g.fillRect(x, 0, pitch / 2, N); for (let y = 0; y < N; y += pitch) g.fillRect(0, y, N, pitch / 2);
  return c;
}
export function starPath(g, cx, cy, R, r2 = 0.45, rot = -Math.PI / 2) { g.beginPath(); for (let k = 0; k < 10; k++) { const a = rot + k * Math.PI / 5, q = k % 2 ? R * r2 : R; g[k ? 'lineTo' : 'moveTo'](cx + q * Math.cos(a), cy + q * Math.sin(a)); } g.closePath(); }
export function stars(tile, col, { pitch = 64, R = 11, a = 0.95 } = {}) {
  const N = TN, c = mk(N, N), g = ctx2d(c); g.drawImage(tile, 0, 0); g.fillStyle = rgb(col, a);
  for (let y = 0, j = 0; y < N; y += pitch / 2, j++) for (let x = (j % 2) * pitch / 2; x < N; x += pitch) { starPath(g, x + pitch / 4, y + pitch / 4, R); g.fill(); }
  return c;
}

// ------------------------------------------------------------------ the paper material (one shader for every piece)
// The canvas is uploaded premultiplied (so texture filtering never drags black into the edge); the shader takes
// the premultiply back out and decodes sRGB itself.
// Depth: true z is what the lamp sees (so shadows are real). The camera sees a remapped z: the middle of the stage
// is flattened (hands stay registered with what they hold), the back and the front are pushed apart (parallax).
export const D0 = 3000; // camera distance of the 1:1 wide
export const camZ = (z) => z > 60 ? 6 + (z - 60) * 3.2 : z < -60 ? -6 + (z + 60) * 3.0 : z * 0.1;
const PROJ = `
  vec4 mvPosition = modelViewMatrix * vec4( transformed, 1.0 );
  vec4 wpF = modelMatrix * vec4( transformed, 1.0 );
  wpF.z = wpF.z > 60.0 ? 6.0 + ( wpF.z - 60.0 ) * 3.2 : ( wpF.z < -60.0 ? -6.0 + ( wpF.z + 60.0 ) * 3.0 : wpF.z * 0.1 );
  gl_Position = projectionMatrix * viewMatrix * wpF;`;
const MAP = `
  vec4 sampledDiffuseColor = texture2D( map, vMapUv );
  sampledDiffuseColor.rgb = pow( sampledDiffuseColor.rgb / max( sampledDiffuseColor.a, 0.004 ), vec3( 2.2 ) );
  diffuseColor *= sampledDiffuseColor;`;
export function paperMaterial(tex, tint = 0xffffff) {
  const m = new THREE.MeshLambertMaterial({ map: tex, transparent: true, alphaTest: 0.04, color: tint, shadowSide: THREE.DoubleSide });
  m.onBeforeCompile = (sh) => { sh.vertexShader = sh.vertexShader.replace('#include <project_vertex>', PROJ); sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', MAP); };
  m.customProgramCacheKey = () => 'paperpiece';
  return m;
}
// self-lit paper (the TV tube, the bulb): not shaded by the lamp; color is a gain
export function glowMaterial(tex) {
  const m = new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.04, shadowSide: THREE.DoubleSide });
  m.onBeforeCompile = (sh) => { sh.vertexShader = sh.vertexShader.replace('#include <project_vertex>', PROJ); sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', MAP); };
  m.customProgramCacheKey = () => 'paperglow';
  return m;
}
export function canvasTex(c, { mips = true } = {}) {
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; t.premultiplyAlpha = true; t.anisotropy = 4;
  t.generateMipmaps = mips; t.minFilter = mips ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter; t.magFilter = THREE.LinearFilter; return t;
}

// ------------------------------------------------------------------ a piece
let PSEED = 1;
/** piece({ d, stock, edge:'cut'|'torn'|'none', core, coreW, res, pivot:[x,y], seed, prot, paint(g, sh), over(g, sh), rule, shadow:true, canvasOnly })
 *  d is authored in the piece's own px space (y down); pivot is the point that becomes the mesh origin. */
export function piece(o) {
  const { d, stock = null, fill = null, edge = 'cut', core = [246, 240, 228], coreW = edge === 'torn' ? 0 : 0.9, res = 2, pivot = [0, 0], seed = PSEED++, prot = null,
    paint = null, over = null, rule = 'nonzero', shadow = true, cutOpts = {}, pad = 3, dynamic = false } = o;
  const sh = edge === 'torn' ? torn(d, { seed, rule, ...cutOpts }) : edge === 'none' ? cut(d, { seed, amp: 0, hf: 0, fib: 0, rule, ...cutOpts }) : cut(d, { seed, rule, ...cutOpts });
  const [x0, y0, x1, y1] = sh.bb; const bx = x0 - pad, by = y0 - pad, bw = x1 - x0 + 2 * pad, bh = y1 - y0 + 2 * pad;
  const c = mk(bw * res, bh * res), g = ctx2d(c);
  const r = rng(seed * 131 + 7);
  const draw = (extra) => {
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.setTransform(res, 0, 0, res, -bx * res, -by * res);
    const pat = (st) => { const p = g.createPattern(st, 'repeat'); const a = prot === null ? 0 : prot; p.setTransform(new DOMMatrix().translate(pivot[0] + (prot === null ? r() * 300 : 0), pivot[1] + (prot === null ? r() * 300 : 0)).rotate(a * 180 / Math.PI).scale(1 / TS)); return p; };
    if (edge === 'torn') { // white fibrous core all the way out, printed face stops short
      g.fillStyle = rgb(core); g.fill(sh.p, rule);
      g.save(); g.clip(sh.p, rule); g.fillStyle = stock ? pat(stock) : rgb(fill); g.fill(sh.pin, rule);
      if (paint) { g.clip(sh.pin, rule); paint(g, sh, extra); } g.restore();
    } else {
      g.fillStyle = stock ? pat(stock) : rgb(fill || [128, 128, 128]); g.fill(sh.p, rule);
      g.save(); g.clip(sh.p, rule); if (paint) paint(g, sh, extra);
      if (coreW > 0) { g.strokeStyle = rgb(core, 0.34); g.lineWidth = coreW * 2; g.lineJoin = 'round'; g.stroke(sh.p); g.strokeStyle = rgb(core, 0.3); g.lineWidth = coreW * 0.8; g.stroke(sh.p); }
      g.restore();
    }
    if (over) over(g, sh, extra);
  };
  draw(null);
  const tex = canvasTex(c, { mips: !dynamic });
  const geo = new THREE.BufferGeometry();
  const X0 = bx - pivot[0], X1 = bx + bw - pivot[0], Y0 = -(by - pivot[1]), Y1 = -(by + bh - pivot[1]);
  geo.setAttribute('position', new THREE.Float32BufferAttribute([X0, Y0, 0, X1, Y0, 0, X0, Y1, 0, X1, Y1, 0], 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute([0, 1, 1, 1, 0, 0, 1, 0], 2));
  geo.setAttribute('normal', new THREE.Float32BufferAttribute([0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1], 3));
  geo.setIndex([0, 2, 1, 1, 2, 3]);
  const mesh = new THREE.Mesh(geo, paperMaterial(tex));
  mesh.castShadow = shadow; mesh.receiveShadow = true; mesh.frustumCulled = false;
  mesh.userData = { sh, canvas: c, g, tex, redraw: (extra) => { draw(extra); tex.needsUpdate = true; }, bb: sh.bb, pivot };
  return mesh;
}
// place a piece: stage px (y down), rot clockwise-positive as on a canvas, z toward the camera
export function put(m, x, y, rot = 0, z = null, sx = 1, sy = 1) { m.position.x = x; m.position.y = -y; if (z !== null) { m.position.z = z; m.renderOrder = z; } m.rotation.z = -rot; m.scale.x = sx; m.scale.y = sy; return m; }
// a brass split pin (paper fastener) drawn once, cloned per joint
let _brad = null;
export function brad(r = 5) {
  if (!_brad) {
    _brad = piece({ d: circle(0, 0, 10, 20), fill: [196, 150, 62], edge: 'none', coreW: 0, res: 4, seed: 991, paint: (g) => {
      const gr = g.createRadialGradient(-3, -3.5, 1, 0, 0, 10); gr.addColorStop(0, 'rgb(250,226,150)'); gr.addColorStop(0.45, 'rgb(205,160,70)'); gr.addColorStop(1, 'rgb(128,92,34)'); g.fillStyle = gr; g.fillRect(-11, -11, 22, 22);
      g.strokeStyle = 'rgba(70,45,10,0.75)'; g.lineWidth = 1.6; g.beginPath(); g.moveTo(-5.5, 2.5); g.lineTo(5.5, -2.5); g.stroke();
      g.strokeStyle = 'rgba(255,240,190,0.7)'; g.lineWidth = 1; g.beginPath(); g.arc(0, 0, 8.4, 3.4, 5.2); g.stroke();
    } });
  }
  const m = new THREE.Mesh(_brad.geometry, _brad.material); m.castShadow = true; m.receiveShadow = true; m.frustumCulled = false; m.scale.setScalar(r / 10); m.userData = { brad: r / 10 }; return m;
}
