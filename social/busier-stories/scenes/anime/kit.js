// kit.js: maths, easing, seeded noise, cel layers (rim light by silhouette offset), bloom, grain, speed lines.
// Everything here is a pure function of its arguments: no wall clock, no unseeded random.
export const TAU = Math.PI * 2;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const lin = (a, b, x) => clamp((x - a) / (b - a));
export const ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const eOut = (t) => 1 - Math.pow(1 - clamp(t), 3);
export const eOut5 = (t) => 1 - Math.pow(1 - clamp(t), 5);
export const eIn = (t) => Math.pow(clamp(t), 3);
export const eIO = (t) => { t = clamp(t); return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
export const eBack = (t, s = 1.7) => { t = clamp(t); const u = t - 1; return 1 + u * u * ((s + 1) * u + s); };
// damped spring that goes 0 -> 1 with overshoot and settle (t in seconds from the start of the move)
export const spring = (t, f = 3, d = 6) => t <= 0 ? 0 : 1 - Math.exp(-d * t) * Math.cos(TAU * f * t);
// a decaying wobble around 0 (for hits, shakes, pendulums): starts at 1, rings down
export const ring = (t, f = 3, d = 5) => t <= 0 ? 0 : Math.exp(-d * t) * Math.cos(TAU * f * t);
export const hash = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const noise1 = (x, seed = 0) => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash(i + seed * 57.31), hash(i + 1 + seed * 57.31), u) * 2 - 1; };
export function rng(seed = 1) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
// "on twos": hold a value for n frames, the way drawn animation does
export const onN = (t, n = 2, fps = 30) => Math.floor(t * fps / n) * n / fps;
// blink envelope: 1 open, 0 closed. times = list of blink moments (seconds)
export function blink(t, times, d = 0.14) { let o = 1; for (const b of times) { const u = (t - b) / d; if (u > 0 && u < 1) o = Math.min(o, Math.abs(u * 2 - 1) ** 0.7); } return o; }

export const P = (d) => new Path2D(d);
export function mix(c1, c2, t) { // hex colours
  const a = parseInt(c1.slice(1), 16), b = parseInt(c2.slice(1), 16);
  const r = Math.round(lerp(a >> 16, b >> 16, t)), g = Math.round(lerp(a >> 8 & 255, b >> 8 & 255, t)), bl = Math.round(lerp(a & 255, b & 255, t));
  return '#' + ((1 << 24) | (r << 16) | (g << 8) | bl).toString(16).slice(1);
}
export function rgba(hex, a) { const n = parseInt(hex.slice(1), 16); return `rgba(${n >> 16},${n >> 8 & 255},${n & 255},${a})`; }

// ---- scratch canvases and cel layers ----
let SW = 1080, SH = 1920; const pool = []; let depth = 0;
export function setSize(w, h) { SW = w; SH = h; pool.length = 0; }
export function mk(w = SW, h = SH) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function scratch(i) { if (!pool[i]) { const c = mk(); pool[i] = { c, g: c.getContext('2d') }; } return pool[i]; }
const ID = [1, 0, 0, 1, 0, 0];
// layer(ctx, draw, opts): draws into a scratch canvas with ctx's transform, then optionally
//  rims:  [{dx, dy, color, a}]  hard-edged light on the silhouette edge facing (-dx,-dy)... i.e. light comes FROM (dx,dy) side
//  shade: [{dx, dy, color, a}]  hard-edged core shadow on the edge away from the light (light comes from (dx,dy))
//  blur (px), alpha, op (composite mode), tint {color, a} (flat colour over the whole silhouette, for depth haze)
export function layer(ctx, draw, o = {}) {
  const A = scratch(depth * 2), B = scratch(depth * 2 + 1); depth++;
  const g = A.g; g.setTransform(...ID); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.filter = 'none'; g.clearRect(0, 0, SW, SH);
  g.setTransform(ctx.getTransform()); g.save(); draw(g); g.restore();
  depth--;
  const edge = (list, towards) => { for (const r of list || []) {
    const b = B.g; b.setTransform(...ID); b.globalCompositeOperation = 'source-over'; b.globalAlpha = 1; b.clearRect(0, 0, SW, SH);
    b.drawImage(A.c, 0, 0); b.globalCompositeOperation = 'source-in'; b.fillStyle = r.color; b.fillRect(0, 0, SW, SH);
    b.globalCompositeOperation = 'destination-out'; b.drawImage(A.c, -r.dx * towards, -r.dy * towards);
    if (r.soft) { b.globalCompositeOperation = 'destination-out'; b.globalAlpha = .5; b.drawImage(A.c, -r.dx * towards * .5, -r.dy * towards * .5); b.globalAlpha = 1; }
    g.setTransform(...ID); g.globalCompositeOperation = r.op ? 'source-atop' : 'source-atop'; g.globalAlpha = r.a ?? 1; g.drawImage(B.c, 0, 0); g.globalAlpha = 1;
  } };
  if (o.atop) { g.setTransform(ctx.getTransform()); g.globalCompositeOperation = 'source-atop'; g.save(); o.atop(g); g.restore(); }
  edge(o.shade, -1); edge(o.rims, 1);
  if (o.tint) { g.setTransform(...ID); g.globalCompositeOperation = 'source-atop'; g.globalAlpha = o.tint.a; g.fillStyle = o.tint.color; g.fillRect(0, 0, SW, SH); g.globalAlpha = 1; }
  ctx.save(); ctx.setTransform(...ID); if (o.blur) ctx.filter = `blur(${o.blur}px)`; if (o.alpha != null) ctx.globalAlpha = o.alpha; if (o.op) ctx.globalCompositeOperation = o.op;
  ctx.drawImage(A.c, 0, 0); ctx.restore();
}

// pen.k scales every outline, so close-ups keep thin lines and wide shots keep readable ones
export const pen = { k: 1 };
// fill + optional stroke of a Path2D
export function fs(g, p, fill, line, lw = 2.2) { if (fill) { g.fillStyle = fill; g.fill(p); } if (line) { g.strokeStyle = line; g.lineWidth = lw * pen.k; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(p); } }
// union look: stroke every path first, then fill them all, so only the outer outline shows
export function union(g, paths, fill, line, lw = 2.2) { g.strokeStyle = line; g.lineWidth = lw * 2 * pen.k; g.lineJoin = 'round'; g.lineCap = 'round'; if (line) for (const p of paths) g.stroke(p); g.fillStyle = fill; for (const p of paths) g.fill(p); }
// paint inside a clip
export function inside(g, clipPath, draw) { g.save(); g.clip(clipPath); draw(g); g.restore(); }
// a pointed lock of hair (or cloth fold): root from a to b, tip at t, bend pushes both sides sideways
export function lock(a, b, t, bend = 0) {
  const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, dx = t[0] - mx, dy = t[1] - my, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
  const c1 = [a[0] + dx * .55 + nx * bend * L, a[1] + dy * .55 + ny * bend * L], c2 = [b[0] + dx * .55 + nx * bend * L, b[1] + dy * .55 + ny * bend * L];
  return P(`M${a[0]},${a[1]} Q${c1[0]},${c1[1]} ${t[0]},${t[1]} Q${c2[0]},${c2[1]} ${b[0]},${b[1]} Z`);
}
// tapered limb: a capsule from (x0,y0) radius r0 to (x1,y1) radius r1
export function limb(x0, y0, r0, x1, y1, r1) {
  const a = Math.atan2(y1 - y0, x1 - x0), p = new Path2D();
  p.arc(x0, y0, r0, a + Math.PI / 2, a - Math.PI / 2); p.arc(x1, y1, r1, a - Math.PI / 2, a + Math.PI / 2); p.closePath(); return p;
}
// two-bone IK: returns the elbow for shoulder s, hand h, lengths l1,l2, bend side dir (+1/-1)
export function ik(sx, sy, hx, hy, l1, l2, dir = 1) {
  let dx = hx - sx, dy = hy - sy, d = Math.hypot(dx, dy); const m = l1 + l2 - .01; if (d > m) { dx *= m / d; dy *= m / d; d = m; }
  const a = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, l1 * l1 - a * a));
  return [sx + dx * a / d - dy * h / d * dir, sy + dy * a / d + dx * h / d * dir];
}

// ---- text ----
export function text(g, s, x, y, font, color, o = {}) {
  g.save(); g.font = font; g.textAlign = o.align || 'center'; g.textBaseline = o.base || 'alphabetic'; if (o.ls != null) g.letterSpacing = o.ls + 'px';
  if (o.stroke) { g.strokeStyle = o.stroke; g.lineWidth = o.sw || 4; g.lineJoin = 'round'; g.strokeText(s, x, y); }
  g.fillStyle = color; g.fillText(s, x, y); g.restore();
}

// ---- finishing passes ----
let grainTile = null;
export function grain(ctx, i, amt = .07) {
  if (!grainTile) { grainTile = mk(256, 256); const g = grainTile.getContext('2d'), d = g.createImageData(256, 256), r = rng(77); for (let k = 0; k < 256 * 256; k++) { const v = 128 + (r() - .5) * 150; d.data[k * 4] = d.data[k * 4 + 1] = d.data[k * 4 + 2] = v; d.data[k * 4 + 3] = 255; } g.putImageData(d, 0, 0); }
  ctx.save(); ctx.setTransform(...ID); ctx.globalAlpha = amt; ctx.globalCompositeOperation = 'overlay';
  const ox = Math.floor(hash(i * 3.1) * 256), oy = Math.floor(hash(i * 7.7 + 5) * 256);
  for (let y = -oy; y < SH; y += 256) for (let x = -ox; x < SW; x += 256) ctx.drawImage(grainTile, x, y);
  ctx.restore();
}
let bloomC = null, bloomC2 = null;
// bloom: bright parts of the frame glow (threshold by multiply-darkening a small copy, blur, add back)
export function bloom(ctx, canvas, amt = .5, radius = 14, thresh = .55) {
  const w = SW / 4, h = SH / 4; if (!bloomC) { bloomC = mk(w, h); bloomC2 = mk(w, h); }
  const b = bloomC.getContext('2d'); b.globalCompositeOperation = 'source-over'; b.filter = 'none'; b.drawImage(canvas, 0, 0, w, h);
  // threshold: subtract a grey with 'difference' is not a clamp, so use colour-burn style contrast via multiply twice
  b.globalCompositeOperation = 'multiply'; b.drawImage(bloomC, 0, 0); if (thresh > .5) b.drawImage(bloomC, 0, 0);
  const c = bloomC2.getContext('2d'); c.clearRect(0, 0, w, h); c.filter = `blur(${radius / 4}px)`; c.drawImage(bloomC, 0, 0); c.filter = 'none';
  ctx.save(); ctx.setTransform(...ID); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = amt; ctx.drawImage(bloomC2, 0, 0, SW, SH); ctx.restore();
}
export function vignette(ctx, a = .55, cx = .5, cy = .45, color = '8,6,20') {
  ctx.save(); ctx.setTransform(...ID); const g = ctx.createRadialGradient(SW * cx, SH * cy, SH * .28, SW * cx, SH * cy, SH * .78);
  g.addColorStop(0, `rgba(${color},0)`); g.addColorStop(1, `rgba(${color},${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, SW, SH); ctx.restore();
}
// radial speed lines converging on (cx,cy): wedges from the frame edge inward, re-drawn on twos
export function speedLines(g, cx, cy, t, o = {}) {
  const n = o.n || 90, seed = Math.floor(t * 30 / (o.hold || 2)) + (o.seed || 0), R = 2400, inner = o.inner || 380, col = o.color || '#fff';
  g.save(); g.fillStyle = col; g.globalAlpha = o.a ?? 1;
  for (let k = 0; k < n; k++) {
    const a = (k + hash(k * 9.1 + seed * 3.3)) / n * TAU, wd = (.004 + .016 * hash(k * 5.7 + seed)) * (o.w || 1), r0 = inner * (.75 + .9 * hash(k * 2.3 + seed * 1.7));
    g.beginPath(); g.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); g.lineTo(cx + Math.cos(a - wd) * R, cy + Math.sin(a - wd) * R); g.lineTo(cx + Math.cos(a + wd) * R, cy + Math.sin(a + wd) * R); g.closePath(); g.fill();
  }
  g.restore();
}
// parallel streak lines (direction angle), for backgrounds that rush past
export function streaks(g, t, o = {}) {
  const n = o.n || 70, ang = o.ang ?? -Math.PI / 2, speed = o.speed || 2600, col = o.color || '#fff', len = o.len || 700;
  g.save(); g.translate(SW / 2, SH / 2); g.rotate(ang); g.fillStyle = col;
  for (let k = 0; k < n; k++) {
    const y = (hash(k * 3.7 + (o.seed || 0)) - .5) * 2600, L = len * (.35 + hash(k * 8.3) * 1.2), w = 1.5 + hash(k * 4.1) * (o.w || 9), sp = speed * (.5 + hash(k * 6.6));
    let x = ((hash(k * 1.9) * 5200 + t * sp) % 5200) - 2600;
    g.globalAlpha = (o.a ?? 1) * (.25 + .75 * hash(k * 12.1));
    g.beginPath(); g.moveTo(x, y); g.lineTo(x - L, y - w / 2); g.lineTo(x - L, y + w / 2); g.closePath(); g.fill();
  }
  g.restore();
}
// floating dust in a light: slow drifting motes, each a soft dot
export function dust(g, t, o = {}) {
  const n = o.n || 60, [x0, y0, x1, y1] = o.box || [0, 0, SW, SH], col = o.color || '255,236,200';
  g.save(); g.globalCompositeOperation = 'lighter';
  for (let k = 0; k < n; k++) {
    const px = lerp(x0, x1, hash(k * 1.37 + 3)) + Math.sin(t * (.2 + hash(k) * .3) + k) * 30 + t * (hash(k * 2.2) - .5) * 14;
    const py = lerp(y0, y1, (hash(k * 2.91 + 7) + t * (.008 + hash(k * 4.4) * .012)) % 1) + Math.cos(t * .4 + k * 2) * 12;
    const r = 1.2 + hash(k * 6.1) * (o.size || 3.2), a = (.15 + .5 * hash(k * 9.9)) * (.6 + .4 * Math.sin(t * (1 + hash(k * 3)) + k)) * (o.a ?? 1);
    const gr = g.createRadialGradient(px, py, 0, px, py, r * 2.4); gr.addColorStop(0, `rgba(${col},${a})`); gr.addColorStop(1, `rgba(${col},0)`);
    g.fillStyle = gr; g.fillRect(px - r * 3, py - r * 3, r * 6, r * 6);
  }
  g.restore();
}
