// core.js: shared drawing context, math, easing, colour, seeded random, soft light and shadow, and text that is
// checked against the narration (an on-screen word that the narration does not say throws, with its name).
// Every coordinate is in 1080x1920 design units; the engine scales the context to the output size.

export let c = null;
export function setCtx(ctx) { c = ctx; }

export const TAU = Math.PI * 2;
export const clamp = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const lerp = (a, b, t) => a + (b - a) * t;
export const P = (t, a, d) => (d <= 0 ? (t >= a ? 1 : 0) : clamp((t - a) / d));
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const E = {
  lin: (t) => t,
  inOut: (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  out: (t) => 1 - Math.pow(1 - t, 3),
  in: (t) => t * t * t,
  outQuart: (t) => 1 - Math.pow(1 - t, 4),
  outExpo: (t) => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * t)),
  inOutQuint: (t) => (t < 0.5 ? 16 * t * t * t * t * t : 1 - Math.pow(-2 * t + 2, 5) / 2),
  outBack: (t, k = 1.6) => (t <= 0 ? 0 : t >= 1 ? 1 : 1 + (k + 1) * Math.pow(t - 1, 3) + k * Math.pow(t - 1, 2)),
  sine: (t) => -(Math.cos(Math.PI * t) - 1) / 2,
};
// damped spring step response: 0 before t=0, overshoots and settles at 1
export function spring(t, f = 2.2, z = 0.45) {
  if (t <= 0) return 0;
  const w = TAU * f, wd = w * Math.sqrt(1 - z * z);
  return 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + ((z * w) / wd) * Math.sin(wd * t));
}
// damped wobble (secondary motion)
export const wob = (t, f = 16, d = 5) => (t < 0 ? 0 : Math.sin(t * f) * Math.exp(-t * d));

export function rng(seed = 1) {
  let a = (seed * 2654435761) >>> 0;
  const f = () => {
    a |= 0; a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  f.pick = (arr) => arr[Math.floor(f() * arr.length)];
  f.range = (a0, b0) => a0 + (b0 - a0) * f();
  return f;
}
// smooth deterministic noise in [-1, 1]
export function noise1(x, seed = 0) {
  const h = (n) => { const s = Math.sin(n * 127.1 + seed * 311.7) * 43758.5453; return (s - Math.floor(s)) * 2 - 1; };
  const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f);
  return lerp(h(i), h(i + 1), u);
}

// ------------------------------------------------------------------ colour
const hexCache = new Map();
export function rgb(h) {
  let v = hexCache.get(h);
  if (v) return v;
  if (h[0] === '#') { const n = parseInt(h.slice(1), 16); v = [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
  else { const m = h.match(/[\d.]+/g).map(Number); v = [m[0], m[1], m[2]]; }
  hexCache.set(h, v);
  return v;
}
const hex2 = (n) => Math.round(clamp(n, 0, 255)).toString(16).padStart(2, '0');
export function mix(a, b, t) {
  if (t <= 0) return a; if (t >= 1) return b;
  const A = rgb(a), B = rgb(b);
  return '#' + hex2(lerp(A[0], B[0], t)) + hex2(lerp(A[1], B[1], t)) + hex2(lerp(A[2], B[2], t));
}
export function rgba(h, a) { const A = rgb(h); return `rgba(${A[0]},${A[1]},${A[2]},${clamp(a)})`; }
export const shade = (h, k) => (k >= 0 ? mix(h, '#ffffff', k) : mix(h, '#0a0d1c', -k));

// ------------------------------------------------------------------ shapes
export function rr(x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  c.beginPath();
  c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r);
  c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath();
}
export function fillRR(x, y, w, h, r, col) { rr(x, y, w, h, r); c.fillStyle = col; c.fill(); }
export function poly(pts, col) {
  c.beginPath(); c.moveTo(pts[0], pts[1]);
  for (let i = 2; i < pts.length; i += 2) c.lineTo(pts[i], pts[i + 1]);
  c.closePath(); if (col) { c.fillStyle = col; c.fill(); }
}
export function circle(x, y, r, col) { c.beginPath(); c.arc(x, y, Math.max(0, r), 0, TAU); if (col) { c.fillStyle = col; c.fill(); } }
export function ellipse(x, y, rx, ry, col) { c.beginPath(); c.ellipse(x, y, Math.max(0, rx), Math.max(0, ry), 0, 0, TAU); if (col) { c.fillStyle = col; c.fill(); } }
export function line(x0, y0, x1, y1, col, w = 4, cap = 'round') {
  c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.strokeStyle = col; c.lineWidth = w; c.lineCap = cap; c.stroke();
}
export function vgrad(y0, y1, stops) {
  const g = c.createLinearGradient(0, y0, 0, y1);
  stops.forEach((s, i) => g.addColorStop(Array.isArray(s) ? s[0] : i / (stops.length - 1), Array.isArray(s) ? s[1] : s));
  return g;
}
// soft elliptical contact shadow (gradient, no blur filter: cheap in software canvas)
export function softShadow(x, y, rx, ry, a = 0.35, col = '#060914') {
  if (rx <= 0 || ry <= 0) return;
  c.save(); c.translate(x, y); c.scale(1, ry / rx);
  const g = c.createRadialGradient(0, 0, 0, 0, 0, rx);
  g.addColorStop(0, rgba(col, a)); g.addColorStop(0.55, rgba(col, a * 0.55)); g.addColorStop(1, rgba(col, 0));
  c.fillStyle = g; c.beginPath(); c.arc(0, 0, rx, 0, TAU); c.fill(); c.restore();
}
// additive light pool
export function glow(x, y, r, col, a = 0.5, op = 'lighter') {
  if (r <= 0 || a <= 0) return;
  c.save(); c.globalCompositeOperation = op;
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(col, a)); g.addColorStop(0.4, rgba(col, a * 0.42)); g.addColorStop(1, rgba(col, 0));
  c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
}
// a light cone (lamp, window beam): from an apex down to a wide base, fading
export function beam(x, y, topW, botW, h, col, a = 0.18) {
  c.save(); c.globalCompositeOperation = 'lighter';
  const g = c.createLinearGradient(0, y, 0, y + h);
  g.addColorStop(0, rgba(col, a)); g.addColorStop(1, rgba(col, 0));
  c.fillStyle = g;
  poly([x - topW / 2, y, x + topW / 2, y, x + botW / 2, y + h, x - botW / 2, y + h]);
  c.fill(); c.restore();
}

// ------------------------------------------------------------------ text (checked)
export const FONT = { ui: 'InterUI', display: 'Inst' };
let wordSet = null;
const okCache = new Set();
// interface labels that state no fact, plus the words the brief allows everywhere
export const ALLOWED = [
  'Example', 'Booked', 'Busier', 'More booked customers.', 'busier.ca',
  'Search', 'Calling', 'Call', 'Confirm', 'Confirmed', 'Open', 'Closed', 'Chat', 'Inbox', 'Calendar', 'Menu', 'Order',
  'Pickup', 'Today', 'Owner', 'Accept', 'Message', 'Reply', 'New', 'Book', 'Website', 'Map', 'Voicemail', 'AI receptionist',
];
// French episodes (script.json "lang": "fr-ca"): the engine's own labels in French, and their French allowed words
export let LANG = 'en';
const FR = {
  'Example': 'Exemple', 'Booked': 'Réservé', 'More booked customers.': 'Plus de clients qui réservent.', 'The lesson': 'La leçon',
  'Calling': 'Appel', 'Voicemail': 'Boîte vocale', 'AI receptionist': 'Réceptionniste IA', 'Owner': 'Propriétaire', 'Chat': 'Clavardage',
  'Book': 'Réserver', 'Confirm': 'Confirmer', 'Confirmed': 'Confirmé', 'Inbox': 'Courriel', 'Calendar': 'Calendrier', 'New': 'Nouveau',
  'Open': 'Ouvert', 'Closed': 'Fermé', 'Menu': 'Menu', 'Order': 'Commande', 'Pickup': 'Ramassage', 'Call': 'Appeler',
};
export const L = (s) => (LANG === 'fr' && FR[s] != null ? FR[s] : s);
export function setLang(l) { LANG = /^fr/i.test(l || '') ? 'fr' : 'en'; }
export const norm = (s) => s.toLowerCase().replace(/[’]/g, "'").replace(/[^a-z0-9:'.]/g, '').replace(/^[.']+|[.']+$/g, '').replace(/:$/, '');
export function setNarration(words) {
  wordSet = new Set();
  for (const w of words) wordSet.add(norm(w));
  for (const a of ALLOWED) for (const w of a.split(/\s+/)) wordSet.add(norm(w));
  if (LANG === 'fr') for (const a of [...Object.values(FR), 'Ouvert', 'Fermé', 'Appeler', 'Message', 'Répondre', 'Accepter', "Aujourd'hui", 'Menu', 'Commande', 'Site Web', 'Carte', 'Recherche'])
    for (const w of a.split(/\s+/)) wordSet.add(norm(w));
}
export function checkText(s) {
  if (okCache.has(s)) return;
  if (/[\u2013\u2014\u2026]|[.]{3}/.test(s)) throw new Error(`banned dash or three dots in on-screen text: "${s}"`);
  if (wordSet) {
    for (const tok of s.split(/\s+/)) {
      const n = norm(tok);
      if (n && !wordSet.has(n)) throw new Error(`on-screen word not in the narration or allowed labels: "${tok}" (in "${s}")`);
    }
  }
  okCache.add(s);
}
export function font(size, weight = 500, fam = FONT.ui) { c.font = `${weight} ${Math.round(size * 10) / 10}px ${fam}`; }
export function text(s, x, y, o = {}) {
  checkText(s);
  font(o.size || 32, o.weight || 500, o.fam || FONT.ui);
  c.textAlign = o.align || 'left'; c.textBaseline = o.base || 'alphabetic';
  if (o.ls != null) c.letterSpacing = o.ls + 'px'; else c.letterSpacing = '0px';
  c.fillStyle = o.color || '#111';
  if (o.alpha != null) { const a = c.globalAlpha; c.globalAlpha = a * o.alpha; c.fillText(s, x, y); c.globalAlpha = a; }
  else c.fillText(s, x, y);
  c.letterSpacing = '0px';
}
export function tw(s, size, weight = 500, fam = FONT.ui, ls = 0) {
  font(size, weight, fam); c.letterSpacing = ls + 'px'; const w = c.measureText(s).width; c.letterSpacing = '0px'; return w;
}
// abstract text lines (stand for content that must not say anything): rounded bars
export function bars(x, y, widths, h, gap, col) {
  c.fillStyle = col;
  widths.forEach((w, i) => { rr(x, y + i * (h + gap), w, h, h / 2); c.fill(); });
}

// ------------------------------------------------------------------ grain and finishing
let grainTiles = null;
export function makeGrain() {
  grainTiles = [];
  for (let g = 0; g < 3; g++) {
    const cv = document.createElement('canvas'); cv.width = cv.height = 256;
    const x = cv.getContext('2d'); const id = x.createImageData(256, 256); const r = rng(91 + g);
    for (let p = 0; p < id.data.length; p += 4) {
      const v = r() < 0.5 ? 20 : 240; id.data[p] = id.data[p + 1] = id.data[p + 2] = v; id.data[p + 3] = Math.floor(r() * 22);
    }
    x.putImageData(id, 0, 0); grainTiles.push(cv);
  }
}
export function grain(frame, W, H, k = 1) {
  if (!grainTiles) return;
  const tile = grainTiles[Math.floor(frame / 2) % grainTiles.length];
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
  c.globalAlpha = 0.55 * k;
  const pat = c.createPattern(tile, 'repeat');
  const r = rng(Math.floor(frame / 2) + 7);
  pat.setTransform(new DOMMatrix([1, 0, 0, 1, Math.floor(r() * 256), Math.floor(r() * 256)]));
  c.fillStyle = pat; c.fillRect(0, 0, W, H); c.restore();
}
