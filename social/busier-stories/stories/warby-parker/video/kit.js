// kit.js: math, easing and flat vector primitives (copied from the Mailchimp film, re-paletted for Warby Parker).
// Every drawing call uses the shared context set by setCtx; coordinates are in 1080x1920 design units.
export let c = null;
export let SC = 1; // pixels per design unit (for shadow blur, which ignores the transform)
export function setCtx(ctx) { c = ctx; }
export function setSC(s) { SC = s; }

// palette: bottle green field, warm cream, tortoiseshell amber, signal red, oxblood; Busier blues only in the last beat
export const C = {
  green: '#0f2c26', green2: '#17403a', green3: '#235a4f', ink: '#06140f',
  cream: '#f4ecdc', cream2: '#e3d6bd', paper: '#fffaf0',
  amber: '#eba23c', amberD: '#b9711f', tort: '#7a3d18', tortD: '#3f1d0b',
  red: '#e5473a', redD: '#b32e24', ox: '#2a1012', ox2: '#43191c', lens: '#cfe7e1',
  blue: '#2f7df6', blue2: '#79b4ff',
  navy: '#0f2c26', mint: '#eba23c', coral: '#e5473a', navy2: '#17403a',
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
  if (h[0] === 'r') { const m = h.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2]]; } // rgb(...) strings from mix()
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
export function charRun(parts, cx, y, px, w, fx, align = 'center') {
  font(w, px);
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
  font(o.w || 700, px);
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

// minimal geometric person: rounded body, circle head (ben, clients) or rounded-square head (dan)
export function figure(x, foot, s, kind, o = {}) {
  const col = o.col || (kind === 'ben' ? C.coral : kind === 'dan' ? C.mint : C.cream);
  const sq = o.sq ?? 1, st = 1 + (1 - sq) * 0.6;
  const bw = 100 * s * st, bh = 140 * s * sq, lift = o.lift || 0;
  c.save(); c.translate(x, foot); c.globalAlpha *= o.a ?? 1;
  if (o.ground !== false) {
    const k = 1 / (1 + lift / 160);
    c.save(); c.globalAlpha *= 0.32 * k; c.fillStyle = o.groundCol || '#02040f';
    c.beginPath(); c.ellipse(6 * s, 2 * s, bw * 0.66 * k, 10 * s * k, 0, 0, Math.PI * 2); c.fill(); c.restore();
  }
  c.translate(0, -lift); if (o.rot) c.rotate(o.rot);
  const arms = o.arms || 0;
  if (arms > 0.01) {
    c.strokeStyle = col; c.lineWidth = 17 * s; c.lineCap = 'round';
    for (const sd of [-1, 1]) {
      const sx = sd * bw * 0.36, sy = -bh * 0.8;
      const a0 = sd < 0 ? Math.PI / 2 + 0.25 : Math.PI / 2 - 0.25, a1 = sd < 0 ? Math.PI * 1.5 - 0.5 : -Math.PI / 2 + 0.5;
      const an = lerp(a0, a1, arms), L = 74 * s;
      c.beginPath(); c.moveTo(sx, sy); c.lineTo(sx + Math.cos(an) * L, sy + Math.sin(an) * L); c.stroke();
    }
  }
  rr(-bw / 2, -bh, bw, bh, [bw * 0.48, bw * 0.48, 12 * s, 12 * s]);
  c.fillStyle = col; c.fill();
  // flat depth: a soft side shade on the body
  c.save(); c.clip(); c.globalAlpha *= 0.16; c.fillStyle = '#000';
  c.fillRect(bw * 0.18, -bh, bw, bh); c.restore();
  const look = o.look || 0;
  const hy = -bh - 12 * s;
  if (kind === 'dan') {
    const hs = 74 * s; rr(-hs / 2 + look * 4 * s, hy - hs, hs, hs, 18 * s); c.fillStyle = col; c.fill();
    c.save(); c.clip(); c.globalAlpha *= 0.14; c.fillStyle = '#000'; c.fillRect(hs * 0.16 + look * 4 * s, hy - hs, hs, hs); c.restore();
  } else {
    const hr = (kind === 'ben' ? 38 : 32) * s;
    c.beginPath(); c.arc(look * 4 * s, hy - hr, hr, 0, Math.PI * 2); c.fillStyle = col; c.fill();
    c.save(); c.clip(); c.globalAlpha *= 0.14; c.fillStyle = '#000'; c.beginPath(); c.arc(look * 4 * s + hr * 0.55, hy - hr, hr, 0, Math.PI * 2); c.fill(); c.restore();
  }
  c.restore();
}

// envelope: body, lower folds, flap (open 0 = closed, 1 = open upward)
export function envelope(cx, cy, w, h, o = {}) {
  const col = o.col || C.cream, fold = o.fold || C.navy, d = o.detail ?? 1;
  const r = o.r ?? Math.min(w, h) * 0.1;
  const f = Math.cos((o.open || 0) * Math.PI);
  if (f < 0 && d > 0.01) { // open flap behind the body
    c.save(); c.globalAlpha *= d; c.beginPath();
    c.moveTo(cx - w / 2, cy - h / 2); c.lineTo(cx, cy - h / 2 + h * 0.56 * f); c.lineTo(cx + w / 2, cy - h / 2); c.closePath();
    c.fillStyle = o.flapBack || C.cream2; c.fill(); c.restore();
  }
  if (o.letter > 0) { // a letter rising out of an open envelope
    const lh = h * 0.9 * o.letter;
    rr(cx - w * 0.38, cy - h / 2 - lh + h * 0.3, w * 0.76, lh + h * 0.2, w * 0.03); c.fillStyle = C.paper; c.fill();
    c.fillStyle = rgba(C.navy, 0.25);
    for (let k = 0; k < 3; k++) { const yy = cy - h / 2 - lh + h * 0.42 + k * h * 0.14; if (yy < cy - h * 0.1) { rr(cx - w * 0.28, yy, w * (k === 2 ? 0.34 : 0.56), h * 0.06, h * 0.03); c.fill(); } }
  }
  rr(cx - w / 2, cy - h / 2, w, h, r); c.fillStyle = col; c.fill();
  if (d <= 0.01) return;
  c.save(); c.globalAlpha *= d; c.clip();
  c.beginPath(); c.moveTo(cx - w / 2, cy + h / 2); c.lineTo(cx, cy + h * 0.04); c.lineTo(cx + w / 2, cy + h / 2);
  c.strokeStyle = rgba(fold, 0.2); c.lineWidth = Math.max(1, w * 0.014); c.stroke();
  if (f >= 0) {
    c.beginPath(); c.moveTo(cx - w / 2, cy - h / 2); c.lineTo(cx, cy - h / 2 + h * 0.56 * f); c.lineTo(cx + w / 2, cy - h / 2); c.closePath();
    c.fillStyle = o.flapCol || C.cream2; c.fill();
    c.strokeStyle = rgba(fold, 0.14); c.stroke();
  }
  c.restore();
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
