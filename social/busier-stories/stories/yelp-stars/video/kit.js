// kit.js: math, easing and flat vector primitives for the "One more star" motion graphics film (canvas 2D).
// Engine copied from the Mailchimp film; palette and star primitives are this film's own.
// Every drawing call uses the shared context set by setCtx; coordinates are in 1080x1920 design units.
export let c = null;
export let SC = 1; // pixels per design unit (for shadow blur, which ignores the transform)
export function setCtx(ctx) { c = ctx; }
export function setSC(s) { SC = s; }

// palette: espresso night field, warm bone paper, marigold star, sage, apricot and plum for independents, slate for
// chains. Busier blues only in the last beat. No brand red anywhere.
export const C = {
  esp: '#1d1510', esp2: '#2b2019', esp3: '#3d2e24', esp4: '#54402f', ink: '#120c08',
  bone: '#f4e9d6', bone2: '#e2d1b4', paper: '#fbf4e6', paper2: '#efe3cc',
  gold: '#f5b73b', goldD: '#c98a1f', goldL: '#ffd98a',
  sage: '#7fb59a', sageD: '#4f8a70', apricot: '#e9935e', apricotD: '#c06d3c', plum: '#9a6487', plumD: '#6e4260',
  slate: '#7a8591', slateD: '#56606b', slateL: '#a7b0ba',
  night: '#121624', night2: '#1c2236',
  blue: '#2f7df6', blue2: '#79b4ff',
};

export const clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a, b, t) => a + (b - a) * t;
export const P = (t, a, d) => clamp((t - a) / d);
export const E = {
  inOut: (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  out: (t) => 1 - Math.pow(1 - t, 3),
  in: (t) => t * t * t,
  inQuad: (t) => t * t,
  outQuart: (t) => 1 - Math.pow(1 - t, 4),
  outExpo: (t) => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * t)),
  inExpo: (t) => (t <= 0 ? 0 : Math.pow(2, 10 * t - 10)),
  inBack: (t) => { const k = 1.70158; return (k + 1) * t * t * t - k * t * t; },
  outBack: (t, k = 1.70158) => t <= 0 ? 0 : t >= 1 ? 1 : 1 + (k + 1) * Math.pow(t - 1, 3) + k * Math.pow(t - 1, 2),
  sine: (t) => -(Math.cos(Math.PI * t) - 1) / 2,
};
// damped spring step response: 0 before t=0, overshoots and settles at 1
export function spring(t, f = 2.4, z = 0.42) {
  if (t <= 0) return 0;
  const w = 2 * Math.PI * f, wd = w * Math.sqrt(1 - z * z);
  return 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + (z * w / wd) * Math.sin(wd * t));
}
// damped sine kick (secondary motion, punches, wobble)
export const dsin = (t, f = 18, d = 6) => (t < 0 ? 0 : Math.sin(t * f) * Math.exp(-t * d));
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };

export function rng(seed = 1) {
  let a = seed >>> 0;
  const f = () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  f.pick = (arr) => arr[Math.floor(f() * arr.length)];
  return f;
}

const hexCache = {};
export function rgb(h) {
  if (hexCache[h]) return hexCache[h];
  const n = parseInt(h.slice(1), 16);
  return (hexCache[h] = [(n >> 16) & 255, (n >> 8) & 255, n & 255]);
}
export function mix(a, b, t) {
  const A = rgb(a), B = rgb(b); t = clamp(t);
  return `rgb(${Math.round(lerp(A[0], B[0], t))},${Math.round(lerp(A[1], B[1], t))},${Math.round(lerp(A[2], B[2], t))})`;
}
export function rgba(h, a) { const A = rgb(h); return `rgba(${A[0]},${A[1]},${A[2]},${a})`; }

// ---------------------------------------------------------------- primitives
export function rr(x, y, w, h, r) {
  if (w < 0) { x += w; w = -w; }
  if (h < 0) { y += h; h = -h; }
  w = Math.max(w, 0.01); h = Math.max(h, 0.01);
  c.beginPath();
  c.roundRect(x, y, w, h, Array.isArray(r) ? r.map((v) => Math.max(0, Math.min(v, w / 2, h / 2))) : Math.max(0, Math.min(r, w / 2, h / 2)));
}
export function shadow(on, depth = 1, col = 'rgba(2,5,22,0.5)') {
  if (!on) { c.shadowColor = 'rgba(0,0,0,0)'; c.shadowBlur = 0; c.shadowOffsetX = 0; c.shadowOffsetY = 0; return; }
  c.shadowColor = col; c.shadowBlur = 44 * depth * SC; c.shadowOffsetX = 14 * depth * SC; c.shadowOffsetY = 24 * depth * SC;
}
export function font(w, px, fam = 'Inst') { c.font = `${w} ${px}px ${fam}`; }
export function txt(s, x, y, px, o = {}) {
  font(o.w || 700, px, o.fam || 'Inst');
  c.fillStyle = o.col || C.cream; c.textAlign = o.align || 'center'; c.textBaseline = 'alphabetic';
  const a = c.globalAlpha; c.globalAlpha = a * (o.a ?? 1);
  c.fillText(s, x, y); c.globalAlpha = a;
}
export function tw(s, px, w = 700, fam = 'Inst') { font(w, px, fam); return c.measureText(s).width; }

// a run of characters with a per-character transform fx(i, n) -> {dy, dx, a, s, rot}
export function charRun(parts, cx, y, px, w, fx, align = 'center', fam = 'Inst') {
  font(w, px, fam);
  const str = parts.map((p) => p.s).join('');
  const total = c.measureText(str).width;
  const x0 = align === 'center' ? cx - total / 2 : align === 'left' ? cx : cx - total;
  let i = 0; const n = str.length;
  c.textAlign = 'center'; c.textBaseline = 'alphabetic';
  for (const p of parts) for (const ch of p.s) {
    const pre = c.measureText(str.slice(0, i)).width, cw = c.measureText(ch).width;
    const o = fx ? fx(i, n) : {};
    if ((o.a ?? 1) > 0.002 && (o.s ?? 1) > 0.002) {
      c.save(); c.globalAlpha *= o.a ?? 1;
      c.translate(x0 + pre + cw / 2 + (o.dx || 0), y + (o.dy || 0) - px * 0.35);
      c.rotate(o.rot || 0); c.scale(o.s ?? 1, o.s ?? 1);
      c.fillStyle = p.col; c.fillText(ch, 0, px * 0.35); c.restore();
    }
    i++;
  }
  return total;
}

// a word that rises out of a mask line (kinetic type)
export function maskWord(s, x, y, px, p, o = {}) {
  if (p <= 0) return;
  font(o.w || 700, px, o.fam || 'Inst');
  const wdt = c.measureText(s).width;
  const x0 = o.align === 'left' ? x : x - wdt / 2;
  c.save(); c.beginPath(); c.rect(x0 - 20, y - px * 1.05, wdt + 40, px * 1.35); c.clip();
  c.fillStyle = o.col || C.cream; c.textAlign = 'left'; c.textBaseline = 'alphabetic';
  c.fillText(s, x0, y + (1 - p) * px * 1.15);
  c.restore();
}

export function ring(x, y, r, col, lw, a = 1) {
  if (a <= 0.002 || r <= 0) return;
  c.save(); c.globalAlpha *= a; c.strokeStyle = col; c.lineWidth = lw; c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.stroke(); c.restore();
}
export function disc(x, y, r, col, a = 1) {
  if (a <= 0.002 || r <= 0) return;
  c.save(); c.globalAlpha *= a; c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, Math.PI * 2); c.fill(); c.restore();
}

// speech bubble with a tail at the lower left (side -1) or lower right (side 1)
export function bubblePath(cx, cy, w, h, r, tail = 1, side = -1) {
  rr(cx - w / 2, cy - h / 2, w, h, r);
  if (tail > 0.01) {
    const bx = cx + side * (w / 2 - Math.min(r, w / 2) * 0.9 - h * 0.08);
    c.moveTo(bx - h * 0.16, cy + h / 2 - 2);
    c.lineTo(bx + side * h * 0.08 - side * h * 0.3 * tail * 0.4, cy + h / 2 + h * 0.34 * tail);
    c.lineTo(bx + h * 0.16, cy + h / 2 - 2);
    c.closePath();
  }
}

// sharp rays for bursts
export function rays(cx, cy, n, r0, r1, lw, col, a = 1, rot = 0) {
  if (a <= 0.002) return;
  c.save(); c.globalAlpha *= a; c.strokeStyle = col; c.lineWidth = lw; c.lineCap = 'round';
  for (let k = 0; k < n; k++) {
    const an = rot + (k / n) * Math.PI * 2;
    c.beginPath(); c.moveTo(cx + Math.cos(an) * r0, cy + Math.sin(an) * r0); c.lineTo(cx + Math.cos(an) * r1, cy + Math.sin(an) * r1); c.stroke();
  }
  c.restore();
}

// confetti: precomputed particles, analytic motion (drag + gravity), deterministic
export function makeBurst(seed, n, o) {
  const r = rng(seed);
  return Array.from({ length: n }, () => ({
    a: (o.a0 ?? 0) + r() * (o.spread ?? Math.PI * 2), v: o.v0 + r() * o.dv, rot: r() * 6, w: (r() - 0.5) * 18,
    kind: Math.floor(r() * 4), col: r.pick(o.cols), size: o.s0 + r() * o.ds, drag: 2.2 + r() * 1.6,
  }));
}
export function drawBurst(B, cx, cy, tt, life = 1.2, g = 700) {
  if (tt < 0 || tt > life) return;
  for (const p of B) {
    const k = (1 - Math.exp(-p.drag * tt)) / p.drag;
    const x = cx + Math.cos(p.a) * p.v * k, y = cy + Math.sin(p.a) * p.v * k + 0.5 * g * tt * tt;
    const a = 1 - smooth(life * 0.55, life, tt);
    const sc = Math.min(1, tt * 14);
    c.save(); c.globalAlpha *= a; c.translate(x, y); c.rotate(p.rot + p.w * tt); c.scale(sc, sc);
    c.fillStyle = p.col; c.strokeStyle = p.col; const s = p.size;
    if (p.kind === 0) { c.beginPath(); c.arc(0, 0, s * 0.5, 0, Math.PI * 2); c.fill(); }
    else if (p.kind === 1) { c.beginPath(); c.moveTo(0, -s * 0.6); c.lineTo(s * 0.55, s * 0.4); c.lineTo(-s * 0.55, s * 0.4); c.closePath(); c.fill(); }
    else if (p.kind === 2) { rr(-s * 0.6, -s * 0.22, s * 1.2, s * 0.44, s * 0.12); c.fill(); }
    else { c.lineWidth = s * 0.28; c.lineCap = 'round'; c.beginPath(); c.moveTo(-s * 0.7, 0); c.quadraticCurveTo(-s * 0.35, -s * 0.5, 0, 0); c.quadraticCurveTo(s * 0.35, s * 0.5, s * 0.7, 0); c.stroke(); }
    c.restore();
  }
}

// one odometer digit column: val is continuous (2.4 shows 2 rolling to 3); blur adds vertical ghosts
export function odoDigit(x, y, val, px, col, o = {}) {
  const lh = px * 1.08, base = Math.floor(val), fr = val - base;
  const wdt = o.w || px * 0.62;
  c.save(); c.beginPath(); c.rect(x - wdt / 2 - px * 0.1, y - px * 0.9, wdt + px * 0.2, px * 1.08); c.clip();
  c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'alphabetic'; font(o.weight || 700, px);
  const blur = Math.min(o.blur || 0, 1);
  const draws = blur > 0.02 ? [[-0.16, 0.22], [-0.08, 0.35], [0.08, 0.35], [0.16, 0.22], [0, 0.7]] : [[0, 1]];
  for (const [bo, ba] of draws) {
    for (const [d, off] of [[base, -fr], [base + 1, 1 - fr]]) {
      if (o.blank0 && d <= 0) continue;
      const dd = ((d % 10) + 10) % 10;
      c.globalAlpha = (o.a ?? 1) * ba;
      c.fillText(String(dd), x, y + (off + bo * blur) * lh);
    }
  }
  c.restore();
}

// a value moving along a time function, drawn several times across the shutter for motion blur
export function mblur(t, n, span, fn) {
  const a0 = c.globalAlpha;
  for (let k = n - 1; k >= 1; k--) {
    c.globalAlpha = a0 * 0.22 * (1 - k / n);
    fn(t - (k / (n - 1)) * span, true);
  }
  c.globalAlpha = a0;
  fn(t, false);
}

// ---------------------------------------------------------------- the star (this film's main shape)
// 10 vertices of a five-point star, point up; ratio = inner / outer radius
export function starVerts(R, ratio = 0.47, rot = 0) {
  const V = [];
  for (let k = 0; k < 10; k++) { const a = rot - Math.PI / 2 + (k * Math.PI) / 5, r = k % 2 ? R * ratio : R; V.push([Math.cos(a) * r, Math.sin(a) * r]); }
  return V;
}
// star outline as a path; m morphs it into a circle of radius R (a plate, a lens, a ring)
export function starPath(x, y, R, o = {}) {
  const m = clamp(o.m || 0), V = starVerts(R, o.ratio ?? 0.47, o.rot || 0);
  c.beginPath();
  if (m <= 0.001) { c.moveTo(x + V[0][0], y + V[0][1]); for (let k = 1; k < 10; k++) c.lineTo(x + V[k][0], y + V[k][1]); c.closePath(); return; }
  const seg = 12; let first = true;
  for (let k = 0; k < 10; k++) {
    const A = V[k], B = V[(k + 1) % 10];
    for (let j = 0; j < seg; j++) {
      const u = j / seg, px = lerp(A[0], B[0], u), py = lerp(A[1], B[1], u), an = Math.atan2(py, px);
      const qx = x + lerp(px, Math.cos(an) * R, m), qy = y + lerp(py, Math.sin(an) * R, m);
      if (first) { c.moveTo(qx, qy); first = false; } else c.lineTo(qx, qy);
    }
  }
  c.closePath();
}
// a folded paper star: light and dark facets, soft rounded tips, optional glow
export function facetStar(x, y, R, o = {}) {
  if (R <= 0.5) return;
  const col = o.col || C.gold, rot = o.rot || 0, a = o.a ?? 1;
  c.save(); c.globalAlpha *= a;
  if (o.glow) {
    const g = c.createRadialGradient(x, y, R * 0.2, x, y, R * 2.4);
    g.addColorStop(0, rgba(C.goldL, 0.36 * o.glow)); g.addColorStop(1, rgba(C.goldL, 0));
    c.fillStyle = g; c.fillRect(x - R * 2.5, y - R * 2.5, R * 5, R * 5);
  }
  if (o.shadow) shadow(true, o.shadow, 'rgba(10,5,0,0.45)');
  starPath(x, y, R, { rot }); c.fillStyle = col; c.lineJoin = 'round'; c.lineWidth = R * 0.12; c.strokeStyle = col; c.fill(); c.stroke();
  shadow(false);
  const V = starVerts(R, 0.47, rot);
  for (let k = 0; k < 10; k += 2) {
    const p = V[k], l = V[(k + 9) % 10], r = V[(k + 1) % 10];
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + l[0], y + l[1]); c.lineTo(x + p[0], y + p[1]); c.closePath();
    c.fillStyle = rgba('#fff4d6', 0.32); c.fill();
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + p[0], y + p[1]); c.lineTo(x + r[0], y + r[1]); c.closePath();
    c.fillStyle = rgba('#5a2e00', 0.16); c.fill();
  }
  c.restore();
}
// an empty star slot (outline)
export function starSlot(x, y, R, col, lw, a = 1, rot = 0) {
  if (a <= 0.002 || R <= 0.5) return;
  c.save(); c.globalAlpha *= a; starPath(x, y, R, { rot }); c.strokeStyle = col; c.lineWidth = lw; c.lineJoin = 'round'; c.stroke(); c.restore();
}
