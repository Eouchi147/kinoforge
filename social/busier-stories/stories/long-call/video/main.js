// "The 10 hour call" (Zappos, 2016), kinetic typography. Canvas 2D; the words act the story.
// Engine (maths, type helpers, grain, smear) copied from stories/instagram/video/main.js, then directed afresh:
// a call timer that will not stop, a voice line that runs under the whole film, split flap dates, a high bar that drops.
// Every action is keyed to a word in ../timeline.json (looked up by text and beat); a word that cannot be found throws.
// Every frame is a pure function of its frame number (seeded noise only).
const Q = new URLSearchParams(location.search);
const W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920), FPS = 30;
const out = document.getElementById('kf'); out.width = W; out.height = H;
const octx = out.getContext('2d');
const F = document.createElement('canvas'); F.width = W; F.height = H;
const cF = F.getContext('2d');
// the type layer is drawn on its own canvas so roll smears move the words, not the background
const TC = document.createElement('canvas'); TC.width = W; TC.height = H; const cT = TC.getContext('2d');
const UC = document.createElement('canvas'); UC.width = W; UC.height = H; const cU = UC.getContext('2d');
let c = cF;
const S = Math.min(W / 1080, H / 1920), OX = (W - 1080 * S) / 2, OY = (H - 1920 * S) / 2;
const CX = 482; // centre of the safe area (x 119..842)

// ------------------------------------------------------------------ maths
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const P = (t, t0, d) => cl((t - t0) / d);
const E = {
  inQuad: (t) => t * t, outQuad: (t) => t * (2 - t),
  inCubic: (t) => t * t * t, outCubic: (t) => 1 - Math.pow(1 - t, 3),
  inOutCubic: (t) => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
  inQuart: (t) => t * t * t * t, outQuart: (t) => 1 - Math.pow(1 - t, 4),
  outExpo: (t) => t >= 1 ? 1 : 1 - Math.pow(2, -10 * t),
  inOutSine: (t) => -(Math.cos(Math.PI * t) - 1) / 2,
  outBack: (t, k = 1.70158) => 1 + (k + 1) * Math.pow(t - 1, 3) + k * Math.pow(t - 1, 2),
};
const noise1 = (t, s = 0) => 0.5 * Math.sin(t + s) + 0.25 * Math.sin(t * 2.3 + s * 1.7 + 1.1) + 0.125 * Math.sin(t * 5.1 + s * 0.3 + 2.2) + 0.0625 * Math.sin(t * 11.7 + 3.3 + s);
function rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const mixc = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const rgba = (a, al = 1) => `rgba(${a[0] | 0},${a[1] | 0},${a[2] | 0},${al})`;

const C = { cream: '#f1e9d6', creamD: '#a9a291', green: '#5cf2a0', greenD: '#2c9a68', peach: '#ff8a5c', lamp: '#ffc27a', blue: '#2f7df6', blueL: '#79b4ff', navy: '#071228', tile: '#141b1c' };

// ------------------------------------------------------------------ fonts + timeline
const NM = '/harness/node_modules/@fontsource/';
const FONTS = [
  ['Osw', NM + 'oswald/files/oswald-latin-500-normal.woff2', { weight: '500' }],
  ['Osw', NM + 'oswald/files/oswald-latin-700-normal.woff2', { weight: '700' }],
  ['Corm', NM + 'cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2', { style: 'italic', weight: '500' }],
  ['Corm', NM + 'cormorant-garamond/files/cormorant-garamond-latin-600-italic.woff2', { style: 'italic', weight: '600' }],
  ['Mono', '/social/busier-stories/fonts/jetbrains-mono-latin-wght-normal.woff2', { weight: '100 800' }],
  ['Inst', '/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2', { weight: '400 700' }],
];
await Promise.all(FONTS.map(async ([fam, url, d]) => { const f = new FontFace(fam, `url(${url})`, d); await f.load(); document.fonts.add(f); }));
const TL = await (await fetch(Q.get('tl') || '../timeline.json')).json();
const DUR = TL.duration;
const NB = TL.beats.length;
const norm = (s) => s.toLowerCase().replace(/^[^a-z0-9]+|[^a-z0-9]+$/g, '');
// word lookup by beat, text and occurrence; a miss is an error, never a silent fallback
const BW = TL.beats.map((bt, bi) => (key, n = 0) => {
  let k = 0;
  for (const w of TL.words) if (w.beat === bi && norm(w.w) === key) { if (k === n) return { t: w.start, e: w.end, s: w.w }; k++; }
  const msg = `long-call: word not found in timeline: beat ${bi} "${key}" #${n}`;
  console.error(msg); (window.KF_MISSES = window.KF_MISSES || []).push(bi + ':' + key + ':' + n);
  throw new Error(msg);
});
// beat starts: the earlier of the beat start and its first word, minus 2 frames of anticipation
const BS = TL.beats.map((bt, i) => i === 0 ? 0 : Math.min(bt.start, TL.words[bt.word0].start) - 0.07);
const beatAt = (t) => { let i = 0; for (let k = 0; k < BS.length; k++) if (t >= BS[k]) i = k; return i; };
const bEnd = (i) => i < NB - 1 ? BS[i + 1] : DUR;
const up = (s) => s.toUpperCase();
const bare = (s) => s.replace(/[^A-Za-z0-9'\-]+$/g, '');
const ANT = 0.1; // a word starts entering 3 frames before it is spoken

// ------------------------------------------------------------------ type helpers (design space 1080x1920)
let GA = 1;
function font(o) {
  const z = o.size;
  if (o.f === 'C') c.font = `italic ${o.wt || 500} ${z}px Corm`;
  else if (o.f === 'I') c.font = `${o.wt || 500} ${z}px Inst`;
  else if (o.f === 'M') c.font = `${o.wt || 500} ${z}px Mono`;
  else c.font = `${o.wt || 700} ${z}px Osw`;
  c.letterSpacing = ((o.ls || 0) * z).toFixed(2) + 'px';
  c.fontKerning = 'normal';
}
const ASC = {};
for (const f of ['O', 'C', 'I', 'M']) { font({ f, size: 100 }); ASC[f] = c.measureText('H').actualBoundingBoxAscent / 100; }
function mw(s, o) { font(o); return c.measureText(s).width - (o.ls || 0) * o.size; }
const fit = (s, o, maxW) => { const w = mw(s, o); return w > maxW ? o.size * maxW / w : o.size; };
// draw one word: o = {f, size, wt, ls, color, x, y (baseline), align, alpha, rot, sc, rv (mask reveal 0..1), stroke, ko}
function dt(s, o) {
  const al = (o.alpha ?? 1) * GA;
  if (al <= 0.003) return 0;
  font(o);
  const ww = c.measureText(s).width - (o.ls || 0) * o.size;
  const ax = o.align === 'center' ? -ww / 2 : o.align === 'right' ? -ww : 0;
  c.save();
  c.translate(o.x, o.y);
  if (o.rot) c.rotate(o.rot);
  const sc = o.sc ?? 1; if (sc !== 1) c.scale(sc, sc);
  c.globalAlpha = cl(al);
  const rv = o.rv ?? 1;
  if (rv < 1) {
    if (rv <= 0) { c.restore(); return ww; }
    const top = -o.size * (ASC[o.f || 'O'] + 0.12), bot = o.size * 0.3;
    c.beginPath(); c.rect(ax - o.size * 0.2, top, ww + o.size * 0.4, bot - top); c.clip();
    c.translate(0, (1 - rv) * (bot - top) * (o.rvDir || 1));
  }
  if (o.glow) { c.save(); c.globalAlpha = cl(al) * o.glow; c.lineWidth = o.size * 0.08; c.strokeStyle = o.color; c.lineJoin = 'round'; c.filter = `blur(${(o.size * 0.06).toFixed(1)}px)`; c.strokeText(s, ax, 0); c.restore(); }
  if (o.ko) { c.lineWidth = o.ko; c.strokeStyle = 'rgba(4,7,8,0.9)'; c.lineJoin = 'round'; c.strokeText(s, ax, 0); }
  if (o.stroke) { c.lineWidth = o.stroke; c.strokeStyle = o.color; c.lineJoin = 'round'; c.strokeText(s, ax, 0); }
  else { c.fillStyle = o.color; c.fillText(s, ax, 0); }
  c.restore();
  return ww;
}
// a line of words on one baseline, each revealed on its own spoken time. items: [{s, t, o}]
function line(items, x, y, align, t, opt = {}) {
  const ws = items.map((it) => mw(it.s, it.o));
  const gaps = items.map((it, i) => i === 0 ? 0 : (opt.gap ?? 0.24) * Math.min(it.o.size, items[i - 1].o.size) + (opt.gapAdd || 0));
  const total = ws.reduce((a, b) => a + b, 0) + gaps.reduce((a, b) => a + b, 0);
  let xx = align === 'center' ? x - total / 2 : align === 'right' ? x - total : x;
  const pos = [];
  items.forEach((it, i) => {
    xx += gaps[i];
    const p = E.outExpo(P(t, it.t - ANT, opt.dur || 0.42));
    dt(it.s, { ...it.o, x: xx, y, align: 'left', rv: p, alpha: (it.o.alpha ?? 1) * cl(p * 3) });
    pos.push([xx, ws[i]]);
    xx += ws[i];
  });
  return { left: align === 'center' ? x - total / 2 : align === 'right' ? x - total : x, width: total, pos };
}
// letters of a word staggered up out of a mask
function stagger(s, o, t0, t, dur = 0.34, st = 0.035) {
  const total = mw(s, o);
  const xx = o.align === 'center' ? o.x - total / 2 : o.align === 'right' ? o.x - total : o.x;
  for (let k = 0; k < s.length; k++) {
    const x0 = xx + mw(s.slice(0, k), o);
    const p = E.outExpo(P(t, t0 - ANT + k * st, dur));
    dt(s[k], { ...o, x: x0, align: 'left', rv: p, alpha: (o.alpha ?? 1) * cl(p * 2.5) });
  }
  return { left: xx, width: total };
}
// a word whose letters tremble (a ringing phone)
function tremble(s, o, t, amp, seed = 1) {
  const total = mw(s, o);
  const xx = o.align === 'center' ? o.x - total / 2 : o.x;
  for (let k = 0; k < s.length; k++) {
    const x0 = xx + mw(s.slice(0, k), o), wk = mw(s[k], o);
    const jx = amp * Math.sin(t * 70 + k * 1.9), jy = amp * 0.5 * Math.sin(t * 61 + k * 2.7);
    dt(s[k], { ...o, x: x0 + wk / 2 + jx, y: o.y + jy, align: 'center', rot: (o.rot || 0) + amp * 0.006 * Math.sin(t * 55 + k) });
  }
  return { left: xx, width: total };
}
function group(px, py, sc, dx, dy, rot, alpha, fn) {
  if (alpha <= 0.003) return;
  c.save(); const g = GA; GA *= alpha;
  c.translate(px + dx, py + dy); if (rot) c.rotate(rot); c.scale(sc, sc); c.translate(-px, -py);
  fn(); GA = g; c.restore();
}
// a word that slams in: scale from big to 1 with a fast fade up
function slam(s, o, tw, t, from = 1.35, d = 0.24) {
  const q = P(t, tw - ANT, d);
  if (q <= 0) return 0;
  return dt(s, { ...o, sc: lerp(from, 1, E.outQuart(q)) * (o.sc ?? 1), alpha: (o.alpha ?? 1) * cl(q * 4) });
}
function rrect(x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
function bar(x, y, w, h, col, a) { if (w <= 0 || a <= 0) return; c.save(); c.globalAlpha = GA * a; c.fillStyle = col; c.fillRect(x, y, w, h); c.restore(); }
function strike(x, y, w, p, col, th = 8, rot = -0.04) { if (p <= 0) return; c.save(); c.globalAlpha = GA; c.translate(x, y); c.rotate(rot); c.fillStyle = col; c.fillRect(0, -th / 2, w * p, th); c.restore(); }

// ------------------------------------------------------------------ hits (shake + light flare)
const HITS = [];
const hit = (t, a) => HITS.push([t, a]);
function shake(t) {
  let x = 0, y = 0, r = 0;
  for (const [h, a] of HITS) { const u = t - h; if (u < 0 || u > 0.6) continue; const k = a * Math.exp(-u * 13); x += k * 12 * Math.sin(u * 61 + h); y += k * 16 * Math.sin(u * 53 + h * 2); r += k * 0.004 * Math.sin(u * 47 + h); }
  return { x, y, r };
}
const flare = (t) => HITS.reduce((s, [h, a]) => { const u = t - h; return u >= -0.03 && u < 1.2 ? s + a * Math.exp(-Math.max(0, u) * 5) : s; }, 0);

// ------------------------------------------------------------------ the call clock: one value for the whole film, keyed to words
let CK = null;
function clockKeys() {
  const b2 = BW[2], b3 = BW[3], b4 = BW[4], b5 = BW[5];
  const t0 = b2('phone').t, tK = b3('keep').t;
  return [[t0, 0, 'lin'], [tK, tK - t0, 'lin'], [b4('one').t, 3600, 'in'], [b4('five').t, 18000, 'io'], [b4('ten').t, 36000, 'io'], [b5('minutes').t, 38580, 'out']];
}
function callSec(t) {
  const K = CK || (CK = clockKeys());
  if (t <= K[0][0]) return 0;
  for (let i = 1; i < K.length; i++) {
    const [ta, va] = K[i - 1], [tb, vb, mode] = K[i];
    if (t <= tb) {
      const u = (t - ta) / Math.max(1e-3, tb - ta);
      const e = mode === 'lin' ? u : mode === 'in' ? E.inCubic(u) : mode === 'out' ? E.outCubic(u) : E.inOutCubic(u);
      return lerp(va, vb, e);
    }
  }
  return K[K.length - 1][1];
}
const callVel = (t) => (callSec(t) - callSec(t - 1 / FPS)) * FPS;
// HH:MM:SS with rolling digit columns; a column rolls only in the last moment before it changes
const UNITS = [[36000, 10], [3600, 10], null, [600, 6], [60, 10], null, [10, 6], [1, 10]];
function clock(sec, vel, o, x, y, opt = {}) {
  const dw = mw('0', o), cwid = dw * 0.62;
  const total = dw * 6 + cwid * 2;
  let xx = opt.align === 'left' ? x : x - total / 2;
  const asc = ASC.M * o.size, h = asc * 1.5;
  const win = Math.max(0.45, Math.abs(vel) * 0.28);
  for (let k = 0; k < 8; k++) {
    const u = UNITS[k];
    if (!u) {
      const blink = opt.blink ? 0.55 + 0.45 * Math.cos(sec * Math.PI * 2) : 1;
      dt(':', { ...o, x: xx + cwid / 2, y: y - o.size * 0.04, align: 'center', alpha: (o.alpha ?? 1) * blink });
      xx += cwid; continue;
    }
    const [un, base] = u;
    const pos = sec / un, d = Math.floor(pos) % base, frac = pos - Math.floor(pos);
    const rem = (1 - frac) * un;
    let rp = win >= un ? frac : E.inOutCubic(cl(1 - rem / win));
    const blur = win >= un ? cl(vel / un / 6) : 0;
    const lead = opt.dimLead && sec < un && k < 2;
    const a = (o.alpha ?? 1) * (lead ? 0.28 : 1) * (1 - 0.5 * blur);
    c.save(); c.beginPath(); c.rect(xx - 2, y - asc * 1.25, dw + 4, h); c.clip();
    dt(String(d), { ...o, x: xx + dw / 2, y: y - rp * h, align: 'center', alpha: a });
    if (rp > 0.001) dt(String((d + 1) % base), { ...o, x: xx + dw / 2, y: y + (1 - rp) * h, align: 'center', alpha: a });
    c.restore();
    xx += dw;
  }
  return { left: opt.align === 'left' ? x : x - total / 2, width: total };
}
const fmt = (sec) => { const s = Math.round(sec), hh = Math.floor(s / 3600), mm = Math.floor(s / 60) % 60, ss = s % 60; return [hh, mm, ss].map((v) => String(v).padStart(2, '0')).join(':'); };

// ------------------------------------------------------------------ voice activity (drives the call line)
function voice(t) {
  let a = 0;
  for (const w of TL.words) {
    if (t < w.start - 0.08 || t > w.end + 0.15) continue;
    const k = Math.min(P(t, w.start - 0.08, 0.08), 1 - P(t, w.end, 0.15));
    a = Math.max(a, k * (0.65 + 0.35 * Math.abs(Math.sin(w.start * 13.7))));
  }
  return a;
}

// ------------------------------------------------------------------ background: night field, lamp, time tape, call line, grain
const PAL = [
  ['#0c1817', '#030706', '#0f4d3b', '#4d2c12'],
  ['#130f1e', '#05040a', '#3a1748', '#4f2f0e'],
  ['#0d1716', '#030706', '#0f4637', '#53310f'],
  ['#0e1615', '#040707', '#114a3a', '#4a2c10'],
  ['#0e1317', '#040608', '#123a4a', '#4f2a10'],
  ['#0f1613', '#040807', '#105442', '#5e2b14'],
  ['#18110b', '#070504', '#40290f', '#164037'],
  ['#0f1418', '#05070a', '#1b3448', '#4d2c11'],
  ['#0a1832', '#040a16', '#13408c', '#0c2758'],
].map((p) => p.map(hex));
const DUSK = ['#2a1a1a', '#0a0608', '#7a3a18', '#3a1a3a'].map(hex), NIGHT = ['#070b18', '#020308', '#122050', '#0a1030'].map(hex), DAWN = ['#1c1a24', '#06060a', '#6a4a20', '#20406a'].map(hex);
function pal(t) {
  const i = beatAt(t);
  if (i === 4) {
    const b = BW[4], p = cl((t - b('one').t) / Math.max(0.5, b('ten').t - b('one').t + 0.6));
    const base = p < 0.5 ? DUSK.map((v, j) => mixc(v, NIGHT[j], E.inOutSine(p * 2))) : NIGHT.map((v, j) => mixc(v, DAWN[j], E.inOutSine(p * 2 - 1)));
    const k = E.inOutSine(P(t, BS[4] - 0.05, 0.5));
    return base.map((v, j) => mixc(PAL[3][j], v, k));
  }
  if (i === 0) return PAL[0];
  const k = E.inOutSine(P(t, BS[i] - 0.05, 0.6));
  const prev = i === 5 ? DAWN : PAL[i - 1];
  return PAL[i].map((v, j) => mixc(prev[j], v, k));
}
const grain = [0, 1, 2].map((g) => {
  const z = 256, cv = document.createElement('canvas'); cv.width = cv.height = z;
  const x = cv.getContext('2d'), im = x.createImageData(z, z), r = rng(77 + g * 31);
  for (let i = 0; i < z * z; i++) { const v = 128 + (r() + r() + r() - 1.5) * 120; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
  x.putImageData(im, 0, 0); return cv;
});
const vig = (() => {
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const x = cv.getContext('2d');
  const g = x.createRadialGradient(W * 0.45, H * 0.4, H * 0.2, W * 0.5, H * 0.5, H * 0.78);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.66)'); x.fillStyle = g; x.fillRect(0, 0, W, H); return cv;
})();
function glow(x, y, r, col, a) {
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(col, a)); g.addColorStop(0.55, rgba(col, a * 0.35)); g.addColorStop(1, rgba(col, 0));
  c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2);
}
// the time tape: faint columns of clock numbers at both edges; they race when the call clock races
function tape(t, cam) {
  const i = beatAt(t);
  const sec = callSec(t);
  const pos = (i >= 2 && i <= 5 ? sec / 60 : 0) + t * 0.35;
  const o = { f: 'M', wt: 400, size: 44, color: C.cream };
  const sp = 96, al = i === 8 ? 0.04 : 0.075;
  const blur = cl(Math.abs(callVel(t)) / 60 / 40);
  for (const [x, dir, off] of [[52, 1, 0], [1028, -1, 17]]) {
    const base = pos * dir + off, f0 = Math.floor(base);
    for (let k = -2; k < 24; k++) {
      const n = ((f0 + k) % 60 + 60) % 60, y = (k - (base - f0)) * sp + 40 - cam.y * 0.1;
      dt(String(n).padStart(2, '0'), { ...o, x: x - cam.x * 0.1, y, align: 'center', alpha: al * (1 - 0.6 * blur) });
      if (blur > 0.05) dt(String(n).padStart(2, '0'), { ...o, x: x - cam.x * 0.1, y: y - sp * 0.4 * dir, align: 'center', alpha: al * 0.4 * blur });
    }
  }
}
// the call line: a voice trace across the lower frame, alive while the call is on
function callLine(t, cam) {
  const i = beatAt(t);
  const b2 = BW[2], tOn = b2('phone').t;
  let on;
  if (i === 0) on = 1;
  else if (i === 1) on = 1 - P(t, BS[1], 0.4);
  else if (i === 2) on = E.outCubic(P(t, tOn - 0.2, 0.5));
  else on = 1;
  if (on <= 0.01) return;
  const col = i <= 5 ? hex(C.green) : i <= 7 ? hex(C.lamp) : hex(C.blueL);
  const prevCol = i === 6 ? hex(C.green) : i === 8 ? hex(C.lamp) : col;
  const cc = mixc(prevCol, col, E.inOutSine(P(t, BS[i], 0.8)));
  const lockT = BW[8]('busier.ca').t;
  const calm = i === 8 ? E.inOutCubic(P(t, lockT - 0.3, 1.0)) : 0;
  const v = voice(t), vp = voice(t - 0.12);
  const amp = (6 + 70 * Math.max(v, vp * 0.7)) * (i >= 6 && i <= 7 ? 0.5 : 1) * (1 - 0.7 * calm);
  const y0 = 1395 - cam.y * 0.05;
  c.save(); c.globalAlpha = on * (i >= 6 && i <= 7 ? 0.55 : 0.9);
  for (const [lw, a] of [[16, 0.08], [6, 0.22], [2.6, 1]]) {
    c.beginPath();
    for (let x = -20; x <= 1100; x += 6) {
      const env = Math.sin(Math.PI * cl(x / 1080)) * 0.75 + 0.25;
      const y = y0 + amp * env * (0.62 * Math.sin(x * 0.031 - t * 10.5) + 0.38 * Math.sin(x * 0.083 + t * 6.1 + noise1(t * 2, 4))) + 2.5 * noise1(x * 0.02 + t * 3, 9);
      if (x === -20) c.moveTo(x, y); else c.lineTo(x, y);
    }
    c.lineWidth = lw; c.strokeStyle = rgba(cc, a); c.lineJoin = 'round'; c.stroke();
  }
  c.restore();
}
function background(t, cam) {
  const p = pal(t);
  c.setTransform(1, 0, 0, 1, 0, 0);
  c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1;
  const g = c.createLinearGradient(0, 0, W * 0.3, H); g.addColorStop(0, rgba(p[0])); g.addColorStop(1, rgba(p[1]));
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.globalCompositeOperation = 'lighter';
  const px = -cam.x * 0.12 * S, py = -cam.y * 0.12 * S;
  const i = beatAt(t);
  // beat 4: the hours pass as a light that crosses the sky
  if (i === 4) {
    const b = BW[4], q = cl((t - BS[4]) / (bEnd(4) - BS[4]));
    const ax = lerp(-0.1, 1.1, q), ay = 0.36 - 0.2 * Math.sin(Math.PI * q);
    glow(W * ax + px, H * ay + py, W * 0.9, p[2], 0.75);
  } else glow(W * (0.25 + 0.1 * Math.sin(t * 0.13)) + px, H * (0.3 + 0.07 * Math.sin(t * 0.09 + 1)) + py, W * 1.0, p[2], 0.55);
  // the desk lamp: a warm pool low right, breathing
  glow(W * (0.84 + 0.05 * Math.sin(t * 0.11 + 2)) + px, H * (0.78 + 0.04 * Math.sin(t * 0.07)) + py, W * 0.95, p[3], 0.5 + 0.04 * Math.sin(t * 1.3));
  const fl = Math.min(1.2, flare(t));
  // soft horizontal scan band, a slow drift down the frame
  const s = ((t * 0.045 + 0.2) % 1.3) - 0.15;
  const sw = c.createLinearGradient(0, 0, 0, H);
  const sa = 0.035 + 0.05 * fl;
  sw.addColorStop(cl(s - 0.08), 'rgba(220,255,236,0)'); sw.addColorStop(cl(s), `rgba(220,255,236,${sa})`); sw.addColorStop(cl(s + 0.08), 'rgba(220,255,236,0)');
  c.fillStyle = sw; c.fillRect(0, 0, W, H);
  if (fl > 0.01) { c.fillStyle = `rgba(190,255,220,${0.04 * fl})`; c.fillRect(0, 0, W, H); }
  c.globalCompositeOperation = 'source-over';
  c.setTransform(S, 0, 0, S, OX, OY);
  GA = 1;
  tape(t, cam);
  callLine(t, cam);
}
function finish(t, frame) {
  octx.setTransform(1, 0, 0, 1, 0, 0);
  octx.globalCompositeOperation = 'source-over'; octx.globalAlpha = 1;
  octx.drawImage(vig, 0, 0);
  octx.globalCompositeOperation = 'overlay'; octx.globalAlpha = 0.11;
  const r = rng(frame * 7 + 3), tile = grain[frame % 3], z = 256 * Math.max(1, Math.round(S * 1.2));
  const ox = -Math.floor(r() * z), oy = -Math.floor(r() * z);
  for (let y = oy; y < H; y += z) for (let x = ox; x < W; x += z) octx.drawImage(tile, x, y, z, z);
  octx.globalCompositeOperation = 'source-over'; octx.globalAlpha = 1;
}

// ------------------------------------------------------------------ camera: push, drift, shake; beat changes roll up like a clock digit
const ROLL = [false, true, true, true, false, false, true, true, true]; // 4 and 5 cut hard under the running clock
const RIN = 0.1, RD = 0.36, RDIST = 1920;
function rollAt(t) {
  for (let i = 1; i < NB; i++) {
    if (!ROLL[i]) continue;
    const u = t - (BS[i] - RIN);
    if (u >= 0 && u < RD) return { i, e: E.inOutCubic(u / RD) };
  }
  return null;
}
function cameraFor(t) {
  const i = beatAt(t), b0 = BS[i], b1 = bEnd(i);
  const push = 1 + 0.04 * E.inOutSine(P(t, b0, b1 - b0));
  const sh = shake(t);
  const drift = { x: 5 * noise1(t * 0.45, 3), y: 6 * noise1(t * 0.38, 7), r: 0.005 * noise1(t * 0.27, 11) };
  return { x: sh.x + drift.x, y: sh.y + drift.y, rot: drift.r + sh.r, sc: push };
}

// ------------------------------------------------------------------ beat 0: A customer service call lasted ten hours and forty three minutes. And that was the point.
function beat0(t) {
  const b = BW[0];
  const tA = b('a').t, tCu = b('customer').t, tSe = b('service').t, tCa = b('call').t, tLa = b('lasted').t;
  const tTen = b('ten').t, tHo = b('hours').t, tFo = b('forty').t, tTh = b('three').t, tMi = b('minutes').t;
  const tAnd = b('and', 1).t, tThat = b('that').t, tWas = b('was').t, tThe = b('the').t, tPt = b('point').t;
  const rec = E.inOutCubic(P(t, tA - 0.2, 0.6));            // the hook steps back for the intro line
  const back = (tw) => t >= tw - ANT;
  const shrink = E.inOutCubic(P(t, tAnd - 0.22, 0.5));       // the digits rise to make room for "the point."
  group(CX, 330, lerp(1, 0.52, shrink), 0, -10 * shrink, 0, 1, () => {
    // live readout above the digits
    const ra = lerp(1, 0.0, rec) + (back(tMi) ? E.outCubic(P(t, tMi + 0.15, 0.4)) : 0);
    const o = { f: 'M', wt: 600, size: 66, color: C.green, alpha: cl(ra) };
    const r = clock(38580 + (t > tMi + 0.15 ? (t - tMi - 0.15) : 0), 1, o, CX + 30, 400, { blink: false });
    const pulse = 0.5 + 0.5 * Math.sin(t * 6);
    c.save(); c.globalAlpha = GA * cl(ra); c.fillStyle = C.green; c.beginPath(); c.arc(r.left - 42, 400 - 24, 13, 0, Math.PI * 2); c.fill();
    c.globalAlpha = GA * cl(ra) * 0.3 * pulse; c.beginPath(); c.arc(r.left - 42, 400 - 24, 26, 0, Math.PI * 2); c.fill(); c.restore();
    // the digits: 10 / 43, then the labels
    const big = { f: 'O', wt: 700, size: 330 / ASC.O };
    big.size = Math.min(big.size, fit('10', big, 600), fit('43', big, 600));
    const rows = [
      { d: [['1', tTen], ['0', tTen + 0.06]], y: 870, lab: bare(up(b('hours').s)), tl: tHo, col: C.cream },
      { d: [['4', tFo], ['3', tTh]], y: 1250, lab: bare(up(b('minutes').s)), tl: tMi, col: C.cream },
    ];
    rows.forEach((row, ri) => {
      let xx = 150;
      row.d.forEach(([ch, tw], k) => {
        const wch = mw(ch, big);
        const jit = 2.5 * noise1(t * 3 + ri * 4 + k, ri + k);
        if (!back(tw)) {
          dt(ch, { ...big, color: C.cream, x: xx + wch / 2 + jit, y: row.y, align: 'center', sc: lerp(1, 1.08, rec), alpha: lerp(1, 0.1, rec), stroke: rec > 0.5 ? 3 : 0 });
          if (rec < 0.5) dt(ch, { ...big, color: C.green, x: xx + wch / 2, y: row.y, align: 'center', alpha: 0.12 * (1 - rec * 2), glow: 0.6 });
        } else {
          const q = P(t, tw - ANT, 0.24);
          dt(ch, { ...big, color: ri === 0 ? C.cream : C.cream, x: xx + wch / 2 + jit, y: row.y, align: 'center', sc: lerp(1.35, 1, E.outQuart(q)), alpha: lerp(0.1, 1, cl(q * 2)) });
        }
        xx += wch;
      });
      // vertical label beside the row, reads upward
      const lo = { f: 'I', wt: 600, size: 44, ls: 0.32, color: C.green };
      const la = back(row.tl) ? E.outExpo(P(t, row.tl - ANT, 0.5)) : lerp(1, 0, rec);
      c.save(); c.translate(822, row.y); c.rotate(-Math.PI / 2);
      dt(row.lab, { ...lo, x: 0, y: 0, align: 'left', rv: back(row.tl) ? la : 1, alpha: back(row.tl) ? cl(la * 3) : la });
      c.restore();
    });
  });
  // the intro line holds the middle, then lifts away as "ten" lands
  const g = E.inQuart(P(t, tTen - 0.18, 0.26));
  group(CX, 700, 1 - 0.1 * g, 0, -380 * g, 0, 1 - g, () => {
    const sm = { f: 'C', wt: 500, size: 96, color: C.cream };
    line([{ s: b('a').s, t: tA, o: sm }, { s: b('customer').s, t: tCu, o: sm }], CX, 560, 'center', t);
    line([{ s: b('service').s, t: tSe, o: sm }, { s: up(b('call').s), t: tCa, o: { f: 'O', wt: 700, size: 230, color: C.green } }], CX, 760, 'center', t, { gap: 0.3 });
    stagger(up(b('lasted').s), { f: 'O', wt: 500, size: 150, ls: 0.12, color: C.cream, x: CX, y: 960, align: 'center' }, tLa, t, 0.3, 0.04);
  });
  // And that was the point.
  if (t >= tAnd - ANT) {
    const sm = { f: 'C', wt: 500, size: 86, color: C.creamD };
    line([{ s: b('and', 1).s, t: tAnd, o: sm }, { s: b('that').s, t: tThat, o: sm }, { s: b('was').s, t: tWas, o: sm }], CX, 900, 'center', t);
    const big = { f: 'C', wt: 600, size: 200, color: C.cream };
    const sP = bare(b('point').s);
    const L = line([{ s: b('the').s, t: tThe, o: big }, { s: sP, t: tPt, o: big }], CX - 20, 1130, 'center', t, { gap: 0.22 });
    // the full stop is the live call light
    const q = P(t, tPt + 0.18, 0.3);
    if (q > 0) {
      const x = L.left + L.width + 34, y = 1112, s = E.outBack(q, 3), pulse = 0.5 + 0.5 * Math.sin((t - tPt) * 5);
      c.save(); c.globalAlpha = GA * 0.25 * pulse; c.fillStyle = C.green; c.beginPath(); c.arc(x, y, 40 * s, 0, Math.PI * 2); c.fill();
      c.globalAlpha = GA; c.beginPath(); c.arc(x, y, 20 * s, 0, Math.PI * 2); c.fill(); c.restore();
    }
  }
}

// ------------------------------------------------------------------ beat 1: June 2016. Zappos, in Las Vegas. (a split flap board over a night city)
const FLAPCH = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
function flapCell(ch, x, y, cw, chh, size, tLand, t, seed, col, nFlips = 9) {
  const fd = 0.055, tStart = tLand - nFlips * fd;
  const appear = E.outCubic(P(t, tStart - 0.25, 0.3));
  if (appear <= 0) return;
  const r = rng(seed);
  const seq = []; for (let k = 0; k < nFlips; k++) seq.push(FLAPCH[Math.floor(r() * FLAPCH.length)]); seq.push(ch);
  const n = cl(Math.floor((t - tStart) / fd), 0, nFlips), f = n >= nFlips ? 1 : ((t - tStart) / fd) - n;
  const cur = t < tStart ? seq[0] : seq[n], nxt = seq[Math.min(n + 1, nFlips)];
  const o = { f: 'M', wt: 700, size, color: col };
  const mid = y, top = y - chh / 2, base = y + size * ASC.M / 2;
  c.save(); c.globalAlpha = GA * appear;
  c.translate(0, (1 - appear) * 30);
  // tile
  rrect(x - cw / 2, top, cw, chh, cw * 0.1); const g = c.createLinearGradient(0, top, 0, top + chh); g.addColorStop(0, '#1d2626'); g.addColorStop(0.5, '#111818'); g.addColorStop(0.5, '#0b1111'); g.addColorStop(1, '#151d1d'); c.fillStyle = g; c.fill();
  c.lineWidth = 1.5; c.strokeStyle = 'rgba(241,233,214,0.10)'; c.stroke();
  const half = (s, which, sy) => { // draw the top or bottom half of a glyph, squashed about the split line
    c.save(); c.beginPath(); if (which === 'top') c.rect(x - cw / 2, top, cw, chh / 2); else c.rect(x - cw / 2, mid, cw, chh / 2); c.clip();
    c.translate(0, mid); c.scale(1, sy); c.translate(0, -mid);
    if (s !== ' ') dt(s, { ...o, x, y: base, align: 'center' }); c.restore();
  };
  if (n >= nFlips || t < tStart) { half(cur, 'top', 1); half(cur, 'bottom', 1); }
  else {
    half(nxt, 'top', 1); half(cur, 'bottom', 1);
    if (f < 0.5) { half(cur, 'top', Math.cos(f * Math.PI)); c.fillStyle = `rgba(0,0,0,${0.35 * f * 2})`; c.fillRect(x - cw / 2, top, cw, chh / 2); }
    else half(nxt, 'bottom', -Math.cos(f * Math.PI));
  }
  // split line and hinge pins
  c.fillStyle = 'rgba(0,0,0,0.75)'; c.fillRect(x - cw / 2, mid - 1.5, cw, 3);
  c.fillStyle = 'rgba(241,233,214,0.18)'; c.fillRect(x - cw / 2 + 3, mid - 4, 4, 8); c.fillRect(x + cw / 2 - 7, mid - 4, 4, 8);
  c.restore();
}
function flapRow(s, cx, y, size, tLand, t, seed, col, st = 0.035) {
  const cw = size * 0.78, chh = size * 1.12, gap = size * 0.07;
  const total = s.length * cw + (s.length - 1) * gap;
  let x = cx - total / 2 + cw / 2;
  for (let k = 0; k < s.length; k++) { if (s[k] !== ' ') flapCell(s[k], x, y, cw, chh, size, tLand + k * st, t, seed + k * 13, col); x += cw + gap; }
  return { left: cx - total / 2, width: total };
}
const CITY = (() => {
  const r = rng(2016), bl = [];
  let x = -20;
  while (x < 1100) { const w = 40 + r() * 90, h = 90 + r() * 330 * (0.5 + 0.5 * Math.sin(x * 0.006 + 1)); bl.push({ x, w, h, seed: Math.floor(r() * 1e6) }); x += w + 4 + r() * 10; }
  const dots = []; for (let i = 0; i < 90; i++) dots.push({ x: r() * 1080, y: 1250 + r() * 420, r: 6 + r() * 26, c: [C.lamp, C.peach, C.green, '#c58cff', C.lamp][Math.floor(r() * 5)], ph: r() * 6, d: r() });
  return { bl, dots };
})();
function city(t, on, sweep) {
  const base = 1600;
  for (const d of CITY.dots) {
    const a = on * (d.d < sweep ? 1 : 0) * (0.18 + 0.12 * Math.sin(t * 2 + d.ph));
    if (a <= 0.01) continue;
    c.save(); c.globalAlpha = GA * a; const g = c.createRadialGradient(d.x, d.y, 0, d.x, d.y, d.r); g.addColorStop(0, d.c); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(d.x - d.r, d.y - d.r, d.r * 2, d.r * 2); c.restore();
  }
  for (const bd of CITY.bl) {
    const r = rng(bd.seed);
    c.save(); c.globalAlpha = GA * on; c.fillStyle = '#07060c'; c.fillRect(bd.x, base - bd.h, bd.w, bd.h + 400);
    for (let yy = base - bd.h + 14; yy < base + 200; yy += 22) for (let xx = bd.x + 8; xx < bd.x + bd.w - 8; xx += 16) {
      const lit = r(), ph = r();
      if (lit > 0.55 && ph < sweep) { c.globalAlpha = GA * on * (0.35 + 0.4 * lit) * (0.8 + 0.2 * Math.sin(t * 1.5 + ph * 20)); c.fillStyle = lit > 0.9 ? C.peach : C.lamp; c.fillRect(xx, yy, 6, 9); }
    }
    c.restore();
  }
}
function beat1(t) {
  const b = BW[1];
  const tJu = b('june').t, tY = b('2016').t, tZ = b('zappos').t, tIn = b('in').t, tLas = b('las').t, tVe = b('vegas').t;
  const sweep = E.inOutSine(P(t, tLas - 0.2, Math.max(0.6, tVe - tLas + 0.6)));
  city(t, E.outCubic(P(t, BS[1], 0.6)), 0.12 + 0.88 * sweep);
  flapRow(up(b('june').s), CX, 470, 92, tJu, t, 11, C.cream);
  flapRow(bare(b('2016').s), CX, 720, 236, tY, t, 31, C.green, 0.05);
  flapRow(bare(up(b('zappos').s)), CX, 1000, 122, tZ, t, 57, C.cream);
  const L = line([{ s: b('in').s, t: tIn, o: { f: 'C', wt: 500, size: 74, color: C.creamD } }], 170, 1192, 'left', t);
  flapRow(bare(up(b('las').s)) + ' ' + bare(up(b('vegas').s)), CX + 48, 1170, 62, tLas, t, 91, C.lamp, 0.03);
}

// ------------------------------------------------------------------ beat 2: A rep named Steven Weinstein picks up the phone.
function handset(x, y, s, rot, col) {
  // a classic desk handset in silhouette: two cups joined by a curved grip
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  c.beginPath();
  c.moveTo(-250, -10); c.bezierCurveTo(-250, -70, -200, -95, -140, -95); c.lineTo(140, -95); c.bezierCurveTo(200, -95, 250, -70, 250, -10);
  c.lineTo(250, 40); c.bezierCurveTo(250, 70, 230, 80, 200, 80); c.lineTo(140, 80); c.bezierCurveTo(115, 80, 105, 60, 110, 40);
  c.bezierCurveTo(115, 10, 100, -30, 60, -30); c.lineTo(-60, -30); c.bezierCurveTo(-100, -30, -115, 10, -110, 40);
  c.bezierCurveTo(-105, 60, -115, 80, -140, 80); c.lineTo(-200, 80); c.bezierCurveTo(-230, 80, -250, 70, -250, 40); c.closePath();
  const g = c.createLinearGradient(0, -95, 0, 80); g.addColorStop(0, '#2a3333'); g.addColorStop(1, '#0d1313'); c.fillStyle = g; c.fill();
  c.lineWidth = 4 / s; c.strokeStyle = col; c.stroke();
  c.globalAlpha *= 0.35; c.lineWidth = 2 / s; c.beginPath(); c.moveTo(-130, -78); c.lineTo(130, -78); c.stroke();
  c.restore();
}
function rings(x, y, t, t0, t1, col, r0 = 120) {
  for (let k = 0; k < 3; k++) {
    const ph = ((t * 1.6 + k / 3) % 1);
    const a = (1 - ph) * cl((t - t0) * 4) * (1 - P(t, t1 - 0.1, 0.15));
    if (a <= 0.01) continue;
    c.save(); c.globalAlpha = GA * a * 0.7; c.strokeStyle = col; c.lineWidth = 5;
    for (const sgn of [-1, 1]) { c.beginPath(); c.arc(x, y, r0 + ph * 160, sgn > 0 ? -0.55 : Math.PI - 0.55 + 1.1 - 1.1, sgn > 0 ? 0.55 : Math.PI + 0.55); c.stroke(); }
    c.restore();
  }
}
function beat2(t) {
  const b = BW[2];
  const tA = b('a').t, tRep = b('rep').t, tNam = b('named').t, tSt = b('steven').t, tWe = b('weinstein').t;
  const tPi = b('picks').t, tUp = b('up').t, tThe = b('the').t, tPh = b('phone').t;
  const lift = E.inOutCubic(P(t, tPi - 0.3, 0.45));
  // the name, set like a credit, then lifted to the top as he picks up
  group(CX, 330, lerp(1, 0.46, lift), 0, lerp(0, -40, lift), 0, 1, () => {
    const sm = { f: 'C', wt: 500, size: 88, color: C.creamD };
    const L = line([{ s: b('a').s, t: tA, o: sm }, { s: up(b('rep').s), t: tRep, o: { f: 'M', wt: 700, size: 60, ls: 0.1, color: C.green } }, { s: b('named').s, t: tNam, o: sm }], CX, 440, 'center', t, { gap: 0.4 });
    const tb = E.outCubic(P(t, tRep - 0.05, 0.3));
    if (tb > 0) { const [x0, w0] = L.pos[1]; c.save(); c.globalAlpha = GA * tb; c.strokeStyle = C.green; c.lineWidth = 2.5; rrect(x0 - 14, 440 - 58, w0 + 28 * tb, 74, 10); c.stroke(); c.restore(); }
    const nm = { f: 'O', wt: 700, size: 260, color: C.cream };
    nm.size = Math.min(fit(up(b('steven').s), nm, 700), fit(up(b('weinstein').s), nm, 700));
    stagger(up(b('steven').s), { ...nm, x: CX, y: 690, align: 'center' }, tSt, t, 0.32, 0.035);
    stagger(bare(up(b('weinstein').s)), { ...nm, color: C.green, x: CX, y: 690 + nm.size * 0.95, align: 'center' }, tWe, t, 0.32, 0.03);
  });
  // the phone rings from the first frame of the beat, and he picks it up
  const hx = CX, hy0 = 1150, hy1 = 700;
  const lp = E.outBack(P(t, tPi - 0.08, 0.5), 1.4);
  const ring = t < tPi - 0.08 ? Math.sin(t * 62) * 0.05 * (0.5 + 0.5 * Math.sin(t * 9)) : 0;
  const hs = lerp(0.62, 1.15, lift), hy = lerp(hy0, hy1, lp);
  const ha = E.outCubic(P(t, BS[2], 0.3));
  group(hx, hy, 1, 0, 0, 0, ha, () => {
    // the cradle stays put and fades as the camera follows the handset up
    c.save(); c.globalAlpha = GA * (1 - lift); c.fillStyle = '#0b1010'; c.strokeStyle = 'rgba(241,233,214,0.35)'; c.lineWidth = 3;
    c.beginPath(); c.moveTo(hx - 200, hy0 + 150); c.lineTo(hx - 150, hy0 + 40); c.lineTo(hx + 150, hy0 + 40); c.lineTo(hx + 200, hy0 + 150); c.closePath(); c.fill(); c.stroke(); c.restore();
    rings(hx, hy0 - 20, t, BS[2], tPi, C.green, 190);
    handset(hx, hy, hs, ring - 0.18 * lp, lift > 0.5 ? C.green : C.cream);
  });
  // picks UP the phone.
  if (t >= tPi - ANT) {
    const it = { f: 'C', wt: 500, size: 92, color: C.creamD };
    line([{ s: b('picks').s, t: tPi, o: it }], CX - 110, 1100, 'right', t);
    const q = P(t, tUp - ANT, 0.4);
    if (q > 0) dt(bare(up(b('up').s)), { f: 'O', wt: 700, size: 200, color: C.cream, x: CX - 80, y: 1130 - 70 * E.outBack(q, 2.2), align: 'left', alpha: cl(q * 4) });
    line([{ s: b('the').s, t: tThe, o: it }, { s: b('phone').s, t: tPh, o: it }], CX + 150, 1100, 'left', t);
  }
}

// ------------------------------------------------------------------ beat 3: The customer orders a few things. Then they just keep talking.
function parcel(x, y, w, h, p, seed) {
  if (p <= 0) return;
  const drop = (1 - E.outBack(p, 1.8)) * -260, rot = (1 - E.outCubic(p)) * (seed % 2 ? 0.3 : -0.3) + 0.03 * (seed % 3 - 1);
  c.save(); c.globalAlpha = GA * cl(p * 4); c.translate(x, y + drop); c.rotate(rot);
  rrect(-w / 2, -h, w, h, 6); c.fillStyle = '#3a2a1c'; c.fill(); c.lineWidth = 3; c.strokeStyle = C.lamp; c.stroke();
  c.fillStyle = 'rgba(255,194,122,0.5)'; c.fillRect(-7, -h, 14, h);
  c.restore();
}
function beat3(t) {
  const b = BW[3];
  const tThe = b('the').t, tCu = b('customer').t, tOr = b('orders').t, tA = b('a').t, tFew = b('few').t, tThi = b('things').t;
  const tThen = b('then').t, tThey = b('they').t, tJu = b('just').t, tKe = b('keep').t, tTa = b('talking').t;
  const ex = E.inCubic(P(t, tThen - 0.2, 0.3));
  group(CX, 800, 1 - 0.1 * ex, 0, -200 * ex, 0, 1 - ex, () => {
    const sm = { f: 'C', wt: 500, size: 92, color: C.creamD };
    line([{ s: b('the').s, t: tThe, o: sm }, { s: b('customer').s, t: tCu, o: sm }], CX, 590, 'center', t);
    stagger(up(b('orders').s), { f: 'O', wt: 700, size: 230, color: C.cream, x: CX, y: 820, align: 'center' }, tOr, t, 0.3, 0.035);
    line([{ s: b('a').s, t: tA, o: sm }, { s: b('few').s, t: tFew, o: sm }], CX, 940, 'center', t);
    slam(bare(up(b('things').s)) + '.', { f: 'O', wt: 700, size: 170, color: C.lamp, x: CX, y: 1110, align: 'center' }, tThi, t);
    const sh = E.outCubic(P(t, tFew - 0.2, 0.4));
    bar(CX - 260 * sh, 1240, 520 * sh, 4, C.lamp, 0.6);
    parcel(CX - 150, 1238, 120, 86, P(t, tFew - 0.05, 0.42), 1);
    parcel(CX, 1238, 96, 120, P(t, tThi - 0.05, 0.42), 2);
    parcel(CX + 140, 1238, 130, 70, P(t, tThi + 0.14, 0.42), 3);
  });
  if (t < tThen - ANT) return;
  const sm = { f: 'C', wt: 500, size: 92, color: C.creamD };
  line([{ s: b('then').s, t: tThen, o: sm }, { s: b('they').s, t: tThey, o: sm }, { s: b('just').s, t: tJu, o: sm }], CX, 600, 'center', t);
  slam(up(b('keep').s), { f: 'O', wt: 700, size: 250, color: C.cream, x: CX, y: 840, align: 'center' }, tKe, t, 1.25);
  // TALKING. and it keeps going: the word repeats into a ribbon that never ends
  const sT = bare(up(b('talking').s));
  if (t >= tTa - ANT) {
    const rows = [[1040, 190, C.green, -1, 0, 0], [1200, 120, C.cream, 1, 1, 0.25], [1300, 84, C.creamD, -1, 1, 0.45]];
    rows.forEach(([y, size, col, dir, outline, delay], ri) => {
      const o = { f: 'O', wt: 700, size, color: col };
      const unit = mw(sT, o) + size * 0.4;
      const q = P(t, tTa - ANT + delay, 0.3);
      if (q <= 0) return;
      const run = (t - (tTa + delay)) * (260 + ri * 90) * E.inQuad(cl((t - tTa - delay) / 0.6 + 0.01));
      const x0 = ri === 0 ? CX - unit / 2 + size * 0.2 + dir * Math.max(0, run) : CX - unit / 2 + dir * run;
      for (let k = -4; k <= 4; k++) {
        const x = x0 + k * unit;
        if (x > 1180 || x + unit < -100) continue;
        const main = ri === 0 && k === 0;
        const a = main ? cl(q * 4) : cl(q * 3) * (ri === 0 ? E.outCubic(P(t, tTa + 0.35 + Math.abs(k) * 0.12, 0.3)) * 0.55 : 0.4);
        dt(sT + (main ? '.' : ''), { ...o, x, y, align: 'left', alpha: a, stroke: outline ? 2.5 : 0, rv: main ? E.outExpo(q) : 1 });
      }
    });
  }
}

// ------------------------------------------------------------------ beat 4: One hour. Five hours. Ten.
function beat4(t) {
  const b = BW[4];
  const tOne = b('one').t, tH1 = b('hour').t, tFive = b('five').t, tH2 = b('hours').t, tTen = b('ten').t;
  const items = [
    { s: up(b('one').s), lab: bare(up(b('hour').s)) + '.', t: tOne, tl: tH1, col: C.cream },
    { s: up(b('five').s), lab: bare(up(b('hours').s)) + '.', t: tFive, tl: tH2, col: C.cream },
    { s: bare(up(b('ten').s)) + '.', lab: '', t: tTen, tl: tTen, col: C.green },
  ];
  // the newest number is huge at the bottom; each one before it is pushed up and shrinks, a tally of hours
  items.forEach((it, k) => {
    if (t < it.t - ANT) return;
    let level = 0;
    for (let j = k + 1; j < items.length; j++) level += E.inOutCubic(P(t, items[j].t - 0.2, 0.4));
    const size = lerp(k === 2 ? 470 : 380, 150, cl(level)) * (level > 1 ? lerp(1, 0.75, level - 1) : 1);
    const y = 940 - cl(level) * 336 - (level > 1 ? (level - 1) * 160 : 0);
    const al = level > 0 ? lerp(1, 0.55, cl(level)) * (level > 1 ? lerp(1, 0.6, level - 1) : 1) : 1;
    const o = { f: 'O', wt: 700, size, color: level > 0.5 ? C.creamD : it.col };
    const q = P(t, it.t - ANT, 0.22);
    const sc = lerp(1.45, 1, E.outQuart(q));
    const wN = mw(it.s, o);
    const x0 = it.lab ? 150 : CX - wN / 2;
    dt(it.s, { ...o, x: x0, y, align: 'left', sc: level > 0 ? 1 : sc, alpha: al * cl(q * 4) });
    if (it.lab) {
      const lo = { f: 'I', wt: 600, size: Math.max(34, size * 0.13), ls: 0.25, color: C.green };
      const ql = E.outExpo(P(t, it.tl - ANT, 0.4));
      const beside = x0 + wN + 28 + mw(it.lab, lo) <= 842;
      dt(it.lab, { ...lo, x: beside ? x0 + wN + 28 : x0 + 6, y: beside ? y - size * ASC.O + lo.size * ASC.I : y + lo.size * 1.5, align: 'left', rv: ql, alpha: al * cl(ql * 3) });
    }
  });
}

// ------------------------------------------------------------------ beat 5: Ten hours, forty three minutes. A new company record. The old one was nine hours thirty seven.
function beat5(t) {
  const b = BW[5];
  const tTen = b('ten').t, tHo = b('hours').t, tFo = b('forty').t, tTh = b('three').t, tMi = b('minutes').t;
  const tA = b('a').t, tNew = b('new').t, tCo = b('company').t, tRe = b('record').t;
  const tThe = b('the').t, tOld = b('old').t, tOne = b('one').t, tWas = b('was').t, tNi = b('nine').t, tH2 = b('hours', 1).t, tTh2 = b('thirty').t, tSe = b('seven').t;
  const out = E.inCubic(P(t, tA - 0.2, 0.3));
  group(CX, 800, 1 - 0.08 * out, 0, -160 * out, 0, 1 - out, () => {
    const o = { f: 'O', wt: 700, size: 170, color: C.cream };
    line([{ s: up(b('ten').s), t: tTen, o }, { s: bare(up(b('hours').s)) + ',', t: tHo, o: { ...o, color: C.creamD, wt: 500 } }], CX, 560, 'center', t, { gap: 0.25 });
    const o2 = { f: 'O', wt: 500, size: 96, color: C.creamD };
    line([{ s: up(b('forty').s), t: tFo, o: o2 }, { s: up(b('three').s), t: tTh, o: o2 }, { s: bare(up(b('minutes').s)) + '.', t: tMi, o: { ...o2, color: C.green, wt: 700 } }], CX, 1080, 'center', t, { gap: 0.3 });
  });
  if (t < tA - ANT) return;
  // A new company RECORD.
  const sm = { f: 'C', wt: 500, size: 84, color: C.creamD };
  line([{ s: b('a').s, t: tA, o: sm }, { s: b('new').s, t: tNew, o: { ...sm, color: C.green, wt: 600 } }, { s: b('company').s, t: tCo, o: sm }], CX, 560, 'center', t);
  const oR = { f: 'O', wt: 700, size: 250, color: C.cream }; oR.size = fit(bare(up(b('record').s)) + '.', oR, 700);
  slam(bare(up(b('record').s)) + '.', { ...oR, x: CX, y: 790, align: 'center' }, tRe, t, 1.4);
  // two call lines measured against each other: the new one, then the old one
  const X0 = 140, FULL = 700, wNew = FULL, wOld = FULL * 34620 / 38580;
  const pN = E.inOutCubic(P(t, tNew - 0.05, Math.max(0.5, tRe - tNew + 0.3)));
  const lab = { f: 'I', wt: 600, size: 34, ls: 0.25, color: C.creamD };
  const yN = 920, yO = 1150, th = 26;
  if (pN > 0) {
    bar(X0, yN, wNew * pN, th, C.green, 1);
    dt(bare(up(b('new').s)), { ...lab, color: C.green, x: X0, y: yN - 18, align: 'left', alpha: cl(pN * 3) });
    const vn = fmt(38580).slice(0, 5);
    dt(vn, { f: 'M', wt: 700, size: 54, color: C.cream, x: Math.max(X0 + 170, X0 + wNew * pN), y: yN + th + 58, align: 'right', alpha: cl(pN * 3) });
  }
  line([{ s: b('the').s, t: tThe, o: sm }, { s: b('old').s, t: tOld, o: sm }, { s: b('one').s, t: tOne, o: sm }, { s: b('was').s, t: tWas, o: sm }], CX, 1090, 'center', t);
  const pO = E.inOutCubic(P(t, tNi - 0.1, Math.max(0.5, tSe - tNi + 0.2)));
  if (pO > 0) {
    bar(X0, yO, wOld * pO, th, C.creamD, 0.8);
    dt(bare(up(b('old').s)), { ...lab, x: X0, y: yO + th + 40, align: 'left', alpha: cl(pO * 3) });
    const vo = fmt(34620 * pO).slice(0, 5);
    dt(pO >= 1 ? '9:37' : vo.replace(/^0/, ''), { f: 'M', wt: 700, size: 46, color: C.creamD, x: Math.max(X0 + 140, X0 + wOld * pO), y: yO - 16, align: 'right', alpha: cl(pO * 3) });
  }
  // the margin between them lights up when the old figure is complete
  const g = E.outCubic(P(t, tSe + 0.05, 0.45));
  if (g > 0) {
    c.save(); c.globalAlpha = GA * g; c.strokeStyle = C.peach; c.lineWidth = 3; c.setLineDash([10, 9]);
    c.beginPath(); c.moveTo(X0 + wOld, yO + th + 6); c.lineTo(X0 + wOld, yN - 30); c.stroke(); c.setLineDash([]);
    c.fillStyle = 'rgba(255,138,92,0.35)'; c.fillRect(X0 + wOld, yN - 6, (wNew - wOld) * g, th + 12); c.restore();
  }
}

// ------------------------------------------------------------------ beat 6: Zappos trains its people to build relationships, not rush sales.
function beat6(t) {
  const b = BW[6];
  const tZ = b('zappos').t, tTr = b('trains').t, tIts = b('its').t, tPe = b('people').t, tTo = b('to').t, tBu = b('build').t;
  const tRel = b('relationships').t, tNot = b('not').t, tRu = b('rush').t, tSa = b('sales').t;
  stagger(up(b('zappos').s), { f: 'O', wt: 700, size: 190, ls: 0.04, color: C.cream, x: CX, y: 520, align: 'center' }, tZ, t, 0.32, 0.04);
  const sm = { f: 'C', wt: 500, size: 90, color: C.creamD };
  line([{ s: b('trains').s, t: tTr, o: sm }, { s: b('its').s, t: tIts, o: sm }, { s: b('people').s, t: tPe, o: { ...sm, color: C.cream, wt: 600 } }], CX, 650, 'center', t);
  line([{ s: b('to').s, t: tTo, o: sm }, { s: b('build').s, t: tBu, o: { ...sm, color: C.lamp, wt: 600 } }], CX, 790, 'center', t);
  // RELATIONSHIPS, built letter by letter: each one drops in and settles on the course below
  const sR = bare(up(b('relationships').s));
  const oR = { f: 'O', wt: 700, size: 170, color: C.cream }; oR.size = fit(sR, oR, 720);
  const wR = mw(sR, oR), x0 = CX - wR / 2, yR = 990;
  const t0 = tBu + 0.05, span = Math.max(0.6, tRel - tBu + 0.45);
  const found = E.outCubic(P(t, tBu - 0.1, 0.5));
  bar(CX - (wR / 2 + 10) * found, yR + 18, (wR + 20) * found, 5, C.lamp, 0.7);
  for (let k = 0; k < sR.length; k++) {
    const tk = t0 + span * k / sR.length, q = P(t, tk, 0.32);
    if (q <= 0) continue;
    const xk = x0 + mw(sR.slice(0, k), oR) + mw(sR[k], oR) / 2;
    const y = yR - (1 - E.outBack(q, 1.6)) * 300;
    dt(sR[k], { ...oR, color: k >= sR.length - 5 ? C.lamp : C.cream, x: xk, y, align: 'center', alpha: cl(q * 5), rot: (1 - E.outCubic(q)) * (k % 2 ? 0.2 : -0.2) });
  }
  dt(',', { ...oR, x: x0 + wR + 4, y: yR, align: 'left', alpha: cl(P(t, t0 + span, 0.2) * 3), color: C.creamD });
  // not RUSH SALES: the words rush in from the right and are cut short
  line([{ s: b('not').s, t: tNot, o: sm }], CX, 1110, 'center', t);
  const oS = { f: 'O', wt: 700, size: 150, color: C.creamD };
  const sS = up(b('rush').s) + ' ' + bare(up(b('sales').s)) + '.';
  const wS = mw(sS, oS);
  const qr = P(t, tRu - 0.16, 0.26);
  if (qr > 0) {
    const x = CX - wS / 2 + (1 - E.outQuart(qr)) * 900;
    const dim = E.outCubic(P(t, tSa + 0.25, 0.4));
    for (let k = 1; k <= 4; k++) if (qr < 1) dt(sS, { ...oS, x: x + k * 70 * (1 - qr), y: 1250, align: 'left', alpha: 0.15 * (1 - qr) });
    dt(sS, { ...oS, x, y: 1250, align: 'left', alpha: lerp(1, 0.45, dim) });
    strike(CX - wS / 2 - 20, 1250 - oS.size * 0.36, wS + 40, E.outQuart(P(t, tSa + 0.2, 0.22)), C.peach, 10, -0.03);
  }
}

// ------------------------------------------------------------------ beat 7: For a small business, the bar isn't ten hours. It's picking up.
function beat7(t) {
  const b = BW[7];
  const tFor = b('for').t, tA = b('a').t, tSm = b('small').t, tBus = b('business').t, tThe = b('the').t, tBar = b('bar').t, tIsn = b("isn't").t;
  const tTen = b('ten').t, tHo = b('hours').t, tIts = b("it's").t, tPi = b('picking').t, tUp = b('up').t;
  const lab = { f: 'I', wt: 600, size: 44, ls: 0.26, color: C.creamD };
  line([{ s: up(b('for').s), t: tFor, o: lab }, { s: up(b('a').s), t: tA, o: lab }, { s: up(b('small').s), t: tSm, o: { ...lab, color: C.cream } }, { s: bare(up(b('business').s)) + ',', t: tBus, o: { ...lab, color: C.cream } }], CX, 370, 'center', t, { gap: 0.5 });
  const sm = { f: 'C', wt: 500, size: 88, color: C.creamD };
  line([{ s: b('the').s, t: tThe, o: sm }, { s: b('bar').s, t: tBar, o: { ...sm, color: C.cream, wt: 600 } }, { s: b("isn't").s, t: tIsn, o: { ...sm, color: C.peach, wt: 600 } }], CX, 480, 'center', t);
  // the uprights and the bar, set high; the bar falls to the floor on "It's"
  const XL = 150, XR = 814, yHigh = 720, yLow = 1185;
  const posts = E.outCubic(P(t, tThe - 0.1, 0.5));
  c.save(); c.globalAlpha = GA * posts; c.fillStyle = 'rgba(241,233,214,0.55)';
  const pt = lerp(1250, 560, posts);
  c.fillRect(XL - 4, pt, 8, 1250 - pt); c.fillRect(XR - 4, pt, 8, 1250 - pt);
  for (const yy of [yHigh, yLow]) { c.fillRect(XL - 4, yy + 8, 22, 6); c.fillRect(XR - 18, yy + 8, 22, 6); }
  c.restore();
  const drawn = E.inOutCubic(P(t, tBar - 0.1, 0.35));
  const fq = P(t, tIts - 0.25, 0.55);
  const fall = fq <= 0 ? 0 : 1 - Math.abs(Math.cos(Math.PI * 1.5 * fq)) * Math.pow(1 - fq, 2) * (fq > 0.33 ? 1 : 0) - (fq < 0.33 ? 1 - E.inQuad(fq / 0.33) : 0);
  const yb = lerp(yHigh, yLow, cl(fall));
  const tilt = fq > 0 && fq < 0.5 ? 0.06 * Math.sin(fq * Math.PI * 2) : 0;
  c.save(); c.translate(CX, yb); c.rotate(tilt);
  c.globalAlpha = GA; c.fillStyle = C.lamp; c.fillRect(XL - CX, 0, (XR - XL) * drawn, 12);
  c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(XL - CX, 0, (XR - XL) * drawn, 3);
  c.restore();
  // TEN HOURS. sits on the high bar, is struck through, then tumbles off as the bar drops
  const oT = { f: 'O', wt: 700, size: 170, color: C.cream };
  const sT = up(b('ten').s) + ' ' + bare(up(b('hours').s)) + '.';
  const tq = P(t, tTen - ANT, 0.3);
  if (tq > 0) {
    const off = E.inQuad(P(t, tIts - 0.25, 0.6));
    group(CX, yHigh - 20, 1, 60 * off, 700 * off, 0.25 * off, (1 - off) * cl(tq * 4), () => {
      const L = line([{ s: up(b('ten').s), t: tTen, o: oT }, { s: bare(up(b('hours').s)) + '.', t: tHo, o: oT }], CX, yHigh - 16, 'center', t, { gap: 0.25 });
      strike(L.left - 14, yHigh - 16 - oT.size * ASC.O * 0.45, L.width + 28, E.outQuart(P(t, b('hours').e - 0.05, 0.2)), C.peach, 9, -0.03);
    });
  }
  // It's PICKING UP. standing on the low bar
  if (t >= tIts - ANT) {
    line([{ s: b("it's").s, t: tIts, o: { ...sm, size: 96, color: C.cream } }], CX, 880, 'center', t);
    const oP = { f: 'O', wt: 700, size: 230, color: C.green };
    const sP = up(b('picking').s), sU = bare(up(b('up').s)) + '.';
    oP.size = fit(sP + ' ' + sU, oP, 640);
    const base = yb - 14;
    const L = line([{ s: sP, t: tPi, o: oP }, { s: sU, t: tUp, o: { ...oP, color: C.cream } }], CX, base, 'center', t, { gap: 0.25, dur: 0.35 });
    void L;
  }
}

// ------------------------------------------------------------------ beat 8: So, who answers when your phone rings? For a trade out on a job, Busier ... busier.ca
function van(x, y, s, t, a) {
  // a generic trades van in side view, ladder on the roof, no lettering
  if (a <= 0) return;
  c.save(); c.globalAlpha = GA * a; c.translate(x, y); c.scale(s, s);
  const bob = 1.5 * Math.sin(t * 2.2);
  c.translate(0, bob);
  rrect(-260, -190, 380, 170, 16); c.fillStyle = '#e9e1cc'; c.fill();
  c.beginPath(); c.moveTo(120, -190); c.lineTo(190, -190); c.quadraticCurveTo(250, -130, 262, -80); c.lineTo(262, -30); c.quadraticCurveTo(262, -20, 250, -20); c.lineTo(120, -20); c.closePath(); c.fillStyle = '#e9e1cc'; c.fill();
  c.beginPath(); c.moveTo(136, -172); c.lineTo(186, -172); c.quadraticCurveTo(226, -132, 236, -104); c.lineTo(136, -104); c.closePath(); c.fillStyle = '#20343a'; c.fill();
  c.fillStyle = C.peach; c.fillRect(-260, -92, 522, 20);
  c.strokeStyle = 'rgba(7,18,40,0.35)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-40, -186); c.lineTo(-40, -24); c.moveTo(120, -186); c.lineTo(120, -24); c.stroke();
  // ladder on the roof
  c.strokeStyle = C.lamp; c.lineWidth = 6; c.beginPath(); c.moveTo(-240, -206); c.lineTo(90, -206); c.moveTo(-240, -222); c.lineTo(90, -222); c.stroke();
  c.lineWidth = 4; for (let k = 0; k < 9; k++) { const lx = -230 + k * 38; c.beginPath(); c.moveTo(lx, -222); c.lineTo(lx, -206); c.stroke(); }
  for (const wx of [-170, 170]) { c.fillStyle = '#0a0d10'; c.beginPath(); c.arc(wx, -18, 40, 0, Math.PI * 2); c.fill(); c.fillStyle = '#8a8676'; c.beginPath(); c.arc(wx, -18, 16, 0, Math.PI * 2); c.fill(); }
  c.fillStyle = 'rgba(0,0,0,0.35)'; c.beginPath(); c.ellipse(0, 26, 300, 12, 0, 0, Math.PI * 2); c.fill();
  c.restore();
}
function phoneBody(x, y, w, h, a) {
  c.save(); c.globalAlpha = GA * a;
  rrect(x, y, w, h, w * 0.14); c.fillStyle = '#0b1a38'; c.fill(); c.lineWidth = 4; c.strokeStyle = C.cream; c.stroke();
  rrect(x + w / 2 - w * 0.13, y + 14, w * 0.26, 12, 6); c.fillStyle = 'rgba(241,233,214,0.35)'; c.fill();
  c.restore();
}
function screenClip(x, y, w, h) { rrect(x + 12, y + 38, w - 24, h - 52, w * 0.1); c.clip(); }
function callCard(x, y, w, p, col, done, tag) {
  if (p <= 0) return;
  c.save(); c.globalAlpha = GA * cl(p * 3); c.translate(0, (1 - E.outCubic(p)) * 30);
  rrect(x, y, w, 62, 16); c.fillStyle = tag ? 'rgba(255,138,92,0.16)' : 'rgba(241,233,214,0.10)'; c.fill();
  if (tag) { c.lineWidth = 2.5; c.strokeStyle = C.peach; c.stroke(); }
  c.fillStyle = col; c.beginPath(); c.arc(x + 32, y + 31, 15, 0, Math.PI * 2); c.fill();
  c.fillStyle = 'rgba(241,233,214,0.5)'; rrect(x + 60, y + 18, w * 0.38, 8, 4); c.fill(); rrect(x + 60, y + 34, w * 0.26, 7, 3.5); c.fill();
  if (tag) dt(tag, { f: 'I', wt: 700, size: 26, ls: 0.12, color: C.peach, x: x + w - 16, y: y + 28, align: 'right' });
  if (done > 0) { // answered: a green handset dot with a tick
    const s = E.outBack(done, 2.2); c.fillStyle = C.green; c.beginPath(); c.arc(x + w - 32, y + (tag ? 44 : 31), 13 * s, 0, Math.PI * 2); c.fill();
    c.strokeStyle = C.navy; c.lineWidth = 3.5; c.beginPath(); c.moveTo(x + w - 38, y + (tag ? 44 : 31)); c.lineTo(x + w - 33, y + (tag ? 49 : 36)); c.lineTo(x + w - 25, y + (tag ? 38 : 25)); c.stroke();
  }
  c.restore();
}
function lockup(t, tB) {
  const ringP = E.inOutCubic(P(t, tB - 0.42, 0.42));
  const nodeP = P(t, tB - 0.04, 0.32);
  const D = 190, sw = 0.18 * D, r = D / 2 - sw / 2;
  const oW = { f: 'I', wt: 600, size: 166, ls: -0.01, color: C.cream };
  const word = 'Busier', ww = mw(word, oW), gap = 36;
  const total = D + gap + ww, lx = CX - total / 2, cx = lx + D / 2, cy = 770;
  const breathe = 1 + 0.006 * Math.sin((t - tB) * 1.9);
  group(CX, cy, breathe, 0, 0, 0, 1, () => {
    if (ringP > 0) {
      c.save(); c.globalAlpha = GA; c.lineCap = 'butt'; c.lineWidth = sw; c.strokeStyle = C.blue;
      const a0 = -Math.PI / 4; c.beginPath(); if (ringP > 0.999) c.arc(cx, cy, r, 0, Math.PI * 2); else c.arc(cx, cy, r, a0, a0 + Math.PI * 2 * ringP); c.stroke();
      if (ringP >= 1) {
        const sa = a0 + (t - tB) * 0.9;
        c.globalAlpha = GA * 0.35; c.strokeStyle = '#a9ccff'; c.lineWidth = sw * 0.34;
        c.beginPath(); c.arc(cx, cy, r, sa, sa + 0.7); c.stroke();
      }
      c.restore();
    }
    if (nodeP > 0) {
      const nx = cx + r * Math.cos(-Math.PI / 4), ny = cy + r * Math.sin(-Math.PI / 4);
      const s = E.outBack(nodeP, 2.4), nr = sw * 0.74;
      const pulse = 0.5 + 0.5 * Math.sin((t - tB) * 2.6);
      c.save(); c.globalAlpha = GA * 0.18 * pulse * cl(nodeP * 2);
      c.fillStyle = C.blueL; c.beginPath(); c.arc(nx, ny, nr * (1.9 + 0.3 * pulse), 0, Math.PI * 2); c.fill();
      c.globalAlpha = GA; c.fillStyle = C.navy; c.beginPath(); c.arc(nx, ny, (nr + 6) * s, 0, Math.PI * 2); c.fill();
      c.fillStyle = C.blueL; c.beginPath(); c.arc(nx, ny, nr * s, 0, Math.PI * 2); c.fill(); c.restore();
    }
    stagger(word, { ...oW, x: lx + D + gap, y: cy + oW.size * 0.35, align: 'left' }, tB + 0.12, t, 0.36, 0.045);
    const sub = { f: 'I', wt: 400, size: 54, color: C.cream };
    const q1 = E.outExpo(P(t, tB + 0.42, 0.5));
    dt('More booked customers.', { ...sub, x: CX, y: cy + 190, align: 'center', rv: q1, alpha: 0.92 * cl(q1 * 3) });
    const q2 = E.outExpo(P(t, tB + 0.62, 0.5));
    dt('busier.ca', { ...sub, wt: 600, color: C.blueL, x: CX, y: cy + 268, align: 'center', rv: q2, alpha: cl(q2 * 3) });
    const rl = E.outCubic(P(t, tB + 0.7, 0.6));
    if (rl > 0) { c.save(); c.globalAlpha = GA * 0.5; c.fillStyle = C.blue; c.fillRect(CX - 60 * rl, cy + 120, 120 * rl, 2); c.restore(); }
  });
}
function beat8(t) {
  const b = BW[8];
  const tSo = b('so').t, tWho = b('who').t, tAn = b('answers').t, tWhen = b('when').t, tYour = b('your').t, tPh = b('phone').t, tRi = b('rings').t;
  const tFor = b('for').t, tA = b('a').t, tTr = b('trade').t, tOut = b('out').t, tOn = b('on').t, tA2 = b('a', 1).t, tJob = b('job').t;
  const tBu = b('busier').t, tIs = b('is').t, tOne = b('one').t, tSys = b('system').t, tThat = b('that').t, tPk = b('picks').t, tUp = b('up').t;
  const tAnA = b('an').t, tAI = b('ai').t, tRec = b('receptionist').t, tAn2 = b('answers', 1).t, tEv = b('every').t, tCall = b('call').t;
  const tIn = b('in').t, tY2 = b('your', 1).t, tBiz = b("business's").t, tName = b('name').t;
  const tBo = b('books').t, tThe = b('the').t, tWork = b('work').t;
  const tAnd = b('and').t, tPuts = b('puts').t, tUrg = b('urgent').t, tCalls = b('calls').t, tThr = b('through').t, tTo = b('to').t, tYou = b('you').t;
  const tB = b('busier.ca').t;
  const tClear = Math.min(b('you').e + 0.25, tB - 0.5);
  const clr = E.inCubic(P(t, tClear, 0.32));
  const cs = { f: 'C', wt: 500, size: 80, color: C.creamD };
  const big = { f: 'O', wt: 700, size: 150, color: C.cream };
  group(CX, 820, 1 - 0.12 * clr, 0, 40 * clr, 0, 1 - clr, () => {
    // part one: So, WHO ANSWERS when your phone RINGS?
    const pa = 1 - E.inCubic(P(t, tFor - 0.3, 0.3));
    if (pa > 0) group(CX, 700, 1, 0, -160 * (1 - pa), 0, pa, () => {
      line([{ s: b('so').s, t: tSo, o: { ...cs, size: 92 } }], CX, 420, 'center', t);
      slam(up(b('who').s), { f: 'O', wt: 700, size: 300, color: C.cream, x: CX, y: 690, align: 'center' }, tWho, t);
      const oA = { f: 'O', wt: 700, size: 220, color: C.green }; oA.size = fit(up(b('answers').s), oA, 700);
      slam(up(b('answers').s), { ...oA, x: CX, y: 690 + oA.size * 0.95, align: 'center' }, tAn, t, 1.25);
      const cw = { ...cs, size: 86 };
      line([{ s: b('when').s, t: tWhen, o: cw }, { s: b('your').s, t: tYour, o: cw }, { s: b('phone').s, t: tPh, o: { ...cw, wt: 600, color: C.cream } }], CX, 1060, 'center', t);
      if (t >= tRi - ANT) {
        const q = P(t, tRi - ANT, 0.22);
        tremble(bare(up(b('rings').s)) + '?', { f: 'O', wt: 700, size: 170, color: C.lamp, x: CX, y: 1235, align: 'center', alpha: cl(q * 4), sc: lerp(1.3, 1, E.outQuart(q)) }, t, 5 * (1 - 0.6 * P(t, tRi + 0.6, 0.5)));
      }
    });
    if (t < tFor - ANT) return;
    // part two: For a TRADE out on a JOB, the van on site, the owner's phone ringing with nobody free
    const pb = 1 - E.inCubic(P(t, tBu - 0.3, 0.3));
    if (pb > 0) group(CX, 500, 1, 0, -120 * (1 - pb), 0, pb, () => {
      line([{ s: b('for').s, t: tFor, o: cs }, { s: b('a').s, t: tA, o: cs }], CX, 400, 'center', t);
      slam(bare(up(b('trade').s)), { ...big, size: 230, x: CX, y: 610, align: 'center' }, tTr, t);
    });
    const vs = E.inOutCubic(P(t, tBu - 0.35, 0.55));
    const vIn = E.outCubic(P(t, tFor - 0.1, 0.5));
    van(lerp(CX + (1 - vIn) * -700, 270, vs), lerp(1010, 1075, vs), lerp(1.05, 0.5, vs), t, cl(vIn * 2));
    // the owner's phone, small, by the van
    const ox = lerp(700, 150, vs), oy = lerp(680, 760, vs), ow = lerp(120, 96, vs), oh = ow * 1.8;
    const oa = E.outCubic(P(t, tOut - 0.2, 0.4));
    const urgIn = P(t, tThr - 0.1, 0.5);
    const ringOwner = t < tBu - 0.2 || (urgIn > 0.6 && t < tClear);
    const vib = ringOwner ? 3 * Math.sin(t * 60) : 0;
    group(ox + ow / 2, oy + oh / 2, 1, vib, 0, vib * 0.01, oa, () => {
      if (ringOwner) rings(ox + ow / 2, oy + oh / 2, t, t < tBu ? tOut : tThr + 0.2, t < tBu ? tBu - 0.2 : tClear + 1, t < tBu ? C.lamp : C.peach, ow * 0.7);
      phoneBody(ox, oy, ow, oh, 1);
      c.save(); screenClip(ox, oy, ow, oh);
      const pr = 0.5 + 0.5 * Math.sin(t * 9);
      c.globalAlpha = GA * (t < tBu ? 0.6 + 0.4 * pr : 0.25); c.fillStyle = t < tBu ? C.lamp : C.creamD; c.beginPath(); c.arc(ox + ow / 2, oy + oh * 0.72, ow * 0.13, 0, Math.PI * 2); c.fill();
      if (urgIn > 0) { c.globalAlpha = GA * cl(urgIn * 2); c.fillStyle = 'rgba(255,138,92,0.25)'; c.fillRect(ox, oy, ow, oh); c.fillStyle = C.peach; c.beginPath(); c.arc(ox + ow / 2, oy + oh * 0.4, ow * 0.18 * E.outBack(cl(urgIn * 1.5), 2), 0, Math.PI * 2); c.fill(); }
      c.restore();
    });
    if (pb > 0) group(CX, 1200, 1, 0, 60 * (1 - pb), 0, pb, () => {
      line([{ s: b('out').s, t: tOut, o: cs }, { s: b('on').s, t: tOn, o: cs }, { s: b('a', 1).s, t: tA2, o: cs }, { s: bare(up(b('job').s)) + ',', t: tJob, o: { ...big, color: C.lamp } }], CX, 1240, 'center', t, { gap: 0.28 });
    });
    if (t < tBu - ANT) return;
    // part three: Busier is ONE SYSTEM, and its phone does the work
    line([{ s: b('busier').s, t: tBu, o: { f: 'I', wt: 600, size: 66, color: C.blueL } }, { s: b('is').s, t: tIs, o: { ...cs, size: 72 } }, { s: up(b('one').s), t: tOne, o: { ...big, size: 110, color: C.green } }, { s: up(b('system').s), t: tSys, o: { ...big, size: 110 } }], CX, 420, 'center', t, { gap: 0.25 });
    const px = 470, py = 520, pw = 330, phh = 560;
    const pIn = E.outCubic(P(t, tBu - 0.15, 0.45));
    const answered = E.inOutCubic(P(t, tPk - 0.05, 0.35));
    const ringing = t < tPk;
    const vb = ringing ? 3.5 * Math.sin(t * 58) * (0.5 + 0.5 * Math.sin(t * 8)) : 0;
    const toBook = E.inOutCubic(P(t, tBo - 0.2, 0.4));
    group(px + pw / 2, py + phh / 2, 1, vb + (1 - pIn) * 500, 0, vb * 0.004, pIn, () => {
      if (ringing) rings(px + pw / 2, py + phh * 0.3, t, tBu, tPk, C.green, 190);
      phoneBody(px, py, pw, phh, 1);
      c.save(); screenClip(px, py, pw, phh);
      const sx = px + 12, sw2 = pw - 24;
      // incoming call, then picked up: the handset lifts off the answer button
      const inc = 1 - answered;
      if (inc > 0) {
        c.globalAlpha = GA * inc; const pr = 0.5 + 0.5 * Math.sin(t * 9);
        c.fillStyle = 'rgba(241,233,214,0.18)'; c.beginPath(); c.arc(px + pw / 2, py + 170, 54, 0, Math.PI * 2); c.fill();
        c.fillStyle = 'rgba(241,233,214,0.3)'; rrect(px + pw / 2 - 80, py + 250, 160, 12, 6); c.fill();
        c.fillStyle = C.green; c.globalAlpha = GA * inc * (0.3 + 0.3 * pr); c.beginPath(); c.arc(px + pw / 2, py + 450, 56, 0, Math.PI * 2); c.fill();
        c.globalAlpha = GA * inc; c.beginPath(); c.arc(px + pw / 2, py + 450, 42, 0, Math.PI * 2); c.fill();
      }
      const hl = E.outBack(P(t, tPk - 0.05, 0.4), 1.6);
      if (hl > 0 && toBook < 1) { c.globalAlpha = GA * (1 - P(t, tAI - 0.2, 0.3)); handset(px + pw / 2, py + 450 - 200 * hl, 0.22 + 0.08 * hl, -0.3 * hl, C.green); }
      c.globalAlpha = GA;
      // the AI receptionist screen
      const scr = P(t, tAI - 0.25, 0.35);
      if (scr > 0) group(px + pw / 2, py + phh / 2, 1, -sw2 * toBook, 0, 0, cl(scr * 3) * (1 - toBook), () => {
        const hdr = E.outExpo(P(t, tAI - ANT, 0.45));
        dt('AI receptionist', { f: 'I', wt: 600, size: 30, color: C.green, x: sx + 24, y: py + 92, align: 'left', rv: hdr });
        // a live voice trace (the film's call line, small)
        const v = voice(t);
        c.save(); c.globalAlpha = GA * hdr; c.strokeStyle = C.green; c.lineWidth = 2.5; c.beginPath();
        for (let x = 0; x <= sw2 - 48; x += 4) { const y = py + 128 + (4 + 20 * v) * Math.sin(Math.PI * x / (sw2 - 48)) * Math.sin(x * 0.09 - t * 11); if (!x) c.moveTo(sx + 24 + x, y); else c.lineTo(sx + 24 + x, y); }
        c.stroke(); c.restore();
        // every call, answered in turn
        const cols = [C.peach, C.lamp, C.blueL];
        for (let k = 0; k < 3; k++) {
          const tk = lerp(tAn2 - 0.1, tCall + 0.15, k / 2);
          callCard(sx + 14, py + 170 + k * 76, sw2 - 28, P(t, tk - 0.15, 0.3), cols[k], P(t, tk + 0.15, 0.3));
        }
        // in your business's name: the greeting carries the owner's business
        const g = E.outCubic(P(t, tBiz - 0.15, 0.4));
        if (g > 0) {
          c.save(); c.globalAlpha = GA * g; rrect(sx + 14, py + 412 + (1 - g) * 20, sw2 - 28, 96, 20); c.fillStyle = C.blue; c.fill(); c.restore();
          dt('Your business', { f: 'I', wt: 600, size: 32, color: '#ffffff', x: sx + 36, y: py + 452 + (1 - g) * 20, align: 'left', alpha: g });
          c.save(); c.globalAlpha = GA * g * 0.8; c.fillStyle = 'rgba(255,255,255,0.8)'; rrect(sx + 36, py + 470, (sw2 - 90) * E.outCubic(P(t, tName - 0.1, 0.5)), 9, 4.5); c.fill(); c.restore();
        }
      });
      // the booking page: a day of slots, one picked, then Booked
      if (toBook > 0) group(px + pw / 2, py + phh / 2, 1, sw2 * (1 - toBook), 0, 0, 1, () => {
        const cx0 = sx + 22, cy0 = py + 76, cw = (sw2 - 44 - 3 * 10) / 4, chh = 52;
        c.save(); c.globalAlpha = GA * 0.5; c.fillStyle = C.cream; for (let d = 0; d < 4; d++) { rrect(cx0 + d * (cw + 10) + cw * 0.2, cy0, cw * 0.6, 8, 4); c.fill(); } c.restore();
        const pick = E.outBack(P(t, tWork - 0.05, 0.3), 2);
        for (let d = 0; d < 4; d++) for (let r = 0; r < 5; r++) {
          const x = cx0 + d * (cw + 10), y = cy0 + 30 + r * (chh + 10), sel = d === 2 && r === 1;
          c.save(); c.globalAlpha = GA * (r === 3 && d === 0 || r === 0 && d === 3 ? 0.35 : 1);
          rrect(x, y, cw, chh, 10); c.fillStyle = 'rgba(241,233,214,0.08)'; c.fill(); c.lineWidth = 1.5; c.strokeStyle = 'rgba(241,233,214,0.22)'; c.stroke();
          if (sel && pick > 0) { c.translate(x + cw / 2, y + chh / 2); c.scale(pick, pick); rrect(-cw / 2, -chh / 2, cw, chh, 10); c.fillStyle = C.green; c.fill(); }
          c.restore();
        }
        const st = P(t, tWork + 0.3, 0.22);
        if (st > 0) {
          const sx2 = px + pw / 2, sy2 = py + 440, s = lerp(1.9, 0.95, E.outQuart(st));
          c.save(); c.globalAlpha = GA * cl(st * 4); c.translate(sx2, sy2); c.rotate(-0.12); c.scale(s, s);
          rrect(-104, -42, 208, 84, 12); c.lineWidth = 5; c.strokeStyle = C.green; c.stroke();
          rrect(-94, -32, 188, 64, 8); c.lineWidth = 2; c.stroke();
          c.font = '700 46px Inst'; c.letterSpacing = '2px'; c.fillStyle = C.green; c.textAlign = 'center'; c.fillText('Booked', 0, 16); c.textAlign = 'left';
          c.globalCompositeOperation = 'destination-out'; const r = rng(91);
          for (let i = 0; i < 140; i++) { c.globalAlpha = 0.5 * r(); c.fillRect(-106 + r() * 212, -44 + r() * 88, 1 + r() * 3, 1 + r() * 3); }
          c.restore();
        }
      });
      c.restore();
    });
    // urgent calls through to you: a call tagged Urgent leaves the system's phone and lands on the owner's phone
    const uc = P(t, tUrg - 0.1, 0.3);
    if (uc > 0) {
      const fly = E.inOutCubic(P(t, tThr - 0.15, 0.55));
      const ax = px + 26, ay = py + 300, bx = ox + 4, by = oy - 110;
      const x = lerp(ax, bx, fly), y = lerp(ay, by, fly) - Math.sin(Math.PI * fly) * 140;
      const sc = lerp(1, 0.8, fly);
      group(x + 140, y + 31, sc, 0, 0, 0, 1 - 0.0 * fly, () => callCard(x, y, 280, uc, C.peach, P(t, tYou, 0.3), bare(up(b('urgent').s))));
      if (fly > 0 && fly < 1) { c.save(); c.globalAlpha = GA * 0.5 * Math.sin(Math.PI * fly); c.strokeStyle = C.peach; c.setLineDash([8, 10]); c.lineWidth = 3; c.beginPath(); c.moveTo(ax + 140, ay + 31); c.quadraticCurveTo((ax + bx) / 2 + 140, Math.min(ay, by) - 200, x + 140, y + 31); c.stroke(); c.restore(); }
    }
    // the words under the stage, one phrase at a time
    const ph = (t0, t1) => (t >= t0 - ANT && t < t1) ? 1 - E.inCubic(P(t, t1 - 0.2, 0.2)) : 0;
    const tP3 = Math.max(tAnA, b('up').e + 0.25);
    let a = ph(tThat, tP3);
    if (a > 0) group(CX, 1200, 1, 0, 0, 0, a, () => {
      line([{ s: b('that').s, t: tThat, o: cs }, { s: up(b('picks').s), t: tPk, o: { ...big, color: C.green } }, { s: bare(up(b('up').s)), t: tUp, o: { ...big, color: C.green } }], CX, 1240, 'center', t, { gap: 0.28 });
    });
    a = ph(tP3, tAn2);
    if (a > 0) group(CX, 1200, 1, 0, 0, 0, a, () => {
      const oR = { ...big, color: C.green }; oR.size = fit('AI ' + up(b('receptionist').s), oR, 700);
      line([{ s: b('an').s, t: tAnA, o: cs }, { s: b('ai').s, t: tAI, o: { ...oR, color: C.cream } }, { s: up(b('receptionist').s), t: tRec, o: oR }], CX, 1240, 'center', t, { gap: 0.25 });
    });
    a = ph(tAn2, tBo);
    if (a > 0) group(CX, 1200, 1, 0, 0, 0, a, () => {
      line([{ s: up(b('answers', 1).s), t: tAn2, o: { ...big, size: 104, color: C.green } }, { s: b('every').s, t: tEv, o: { ...cs, size: 70 } }, { s: up(b('call').s), t: tCall, o: { ...big, size: 104 } }], CX, 1160, 'center', t, { gap: 0.25 });
      const c2 = { ...cs, size: 66 };
      line([{ s: b('in').s, t: tIn, o: c2 }, { s: b('your', 1).s, t: tY2, o: c2 }, { s: b("business's").s, t: tBiz, o: { ...c2, color: C.cream, wt: 600 } }, { s: b('name').s, t: tName, o: c2 }], CX, 1250, 'center', t);
    });
    a = ph(tBo, tAnd);
    if (a > 0) group(CX, 1200, 1, 0, 0, 0, a, () => {
      line([{ s: up(b('books').s), t: tBo, o: { ...big, color: C.green } }, { s: b('the').s, t: tThe, o: cs }, { s: b('work').s, t: tWork, o: { ...cs, color: C.cream, wt: 600 } }], CX, 1240, 'center', t, { gap: 0.28 });
    });
    a = ph(tAnd, 1e9);
    if (a > 0) {
      line([{ s: b('and').s, t: tAnd, o: cs }, { s: b('puts').s, t: tPuts, o: cs }, { s: up(b('urgent').s), t: tUrg, o: { ...big, size: 120, color: C.peach } }, { s: b('calls').s, t: tCalls, o: cs }], CX, 1160, 'center', t, { gap: 0.25 });
      line([{ s: up(b('through').s), t: tThr, o: { ...big, size: 110 } }, { s: b('to').s, t: tTo, o: cs }, { s: b('you').s, t: tYou, o: { ...cs, color: C.cream, wt: 600 } }], CX, 1262, 'center', t, { gap: 0.25 });
    }
  });
  if (t >= tB - 0.5) lockup(t, tB);
}

// ------------------------------------------------------------------ the running clock, drawn over beats 2 to 5 (it never cuts)
function clockLayer(t) {
  const i = beatAt(t);
  if (i < 2 || i > 5) return;
  const b2 = BW[2], b3 = BW[3], b4 = BW[4], b5 = BW[5];
  const tOn = b2('phone').t;
  if (t < tOn - 0.15) return;
  // keyframes: [time, x, y, size, alpha]
  const K = [
    [tOn - 0.15, CX, 1240, 96, 0],
    [tOn + 0.1, CX, 1240, 96, 1],
    [BS[3] + 0.35, CX, 420, 112, 1],
    [b3('keep').t, CX, 420, 112, 1],
    [b3('talking').t, CX, 410, 128, 1],
    [BS[4] + 0.3, CX, 1140, 124, 1],
    [BS[5] - 0.06, CX, 1140, 124, 1],
    [BS[5] + 0.2, CX, 820, 150, 1],
    [b5('a').t - 0.2, CX, 820, 150, 1],
    [b5('a').t + 0.25, CX, 820, 150, 0],
  ];
  let st = K[0].slice(1);
  for (let k = 1; k < K.length; k++) {
    if (t <= K[k - 1][0]) break;
    const u = E.inOutCubic(P(t, K[k - 1][0], Math.max(0.05, K[k][0] - K[k - 1][0])));
    st = K[k - 1].slice(1).map((v, j) => lerp(v, K[k][j + 1], u));
  }
  const [x, y, size, al] = st;
  if (al <= 0.01) return;
  const sec = callSec(t), vel = callVel(t);
  const tMi = b5('minutes').t;
  const land = P(t, tMi - 0.05, 0.45);
  const pop = land > 0 && land < 1 ? 0.07 * Math.sin(Math.PI * land) : 0;
  group(x, y - size * 0.35, 1 + pop, 0, 0, 0, al, () => {
    const o = { f: 'M', wt: 700, size, color: sec >= 38580 - 0.5 ? C.green : C.cream };
    const r = clock(sec, vel, o, x, y, { dimLead: true });
    // the live light
    const pulse = 0.5 + 0.5 * Math.sin(t * 6);
    c.save(); c.globalAlpha = GA; c.fillStyle = C.green; c.beginPath(); c.arc(r.left - size * 0.32, y - size * 0.36, size * 0.11, 0, Math.PI * 2); c.fill();
    c.globalAlpha = GA * 0.3 * pulse; c.beginPath(); c.arc(r.left - size * 0.32, y - size * 0.36, size * 0.22, 0, Math.PI * 2); c.fill(); c.restore();
    if (land > 0) {
      const ring = E.outCubic(land);
      c.save(); c.globalAlpha = GA * (1 - ring) * 0.7; c.strokeStyle = C.green; c.lineWidth = 4;
      rrect(r.left - 40 - 60 * ring, y - size * 0.95 - 30 * ring, r.width + 80 + 120 * ring, size * 1.25 + 60 * ring, 24); c.stroke(); c.restore();
    }
  });
}

// ------------------------------------------------------------------ hits
(() => {
  const b0 = BW[0], b1 = BW[1], b2 = BW[2], b3 = BW[3], b4 = BW[4], b5 = BW[5], b6 = BW[6], b7 = BW[7], b8 = BW[8];
  hit(b0('ten').t, 0.6); hit(b0('forty').t, 0.35); hit(b0('three').t, 0.45); hit(b0('point').t + 0.18, 0.25);
  hit(b1('2016').t + 0.15, 0.45); hit(b1('zappos').t + 0.1, 0.25);
  hit(b2('picks').t, 0.3); hit(b2('up').t, 0.35);
  hit(b3('things').t, 0.3); hit(b3('keep').t, 0.4); hit(b3('talking').t, 0.3);
  hit(b4('one').t, 0.6); hit(b4('five').t, 0.7); hit(b4('ten').t, 1.0);
  hit(b5('minutes').t, 0.8); hit(b5('record').t, 0.6);
  hit(b6('sales').t + 0.2, 0.4);
  hit(b7("it's").t + 0.1, 0.5); hit(b7('picking').t, 0.4);
  hit(b8('who').t, 0.5); hit(b8('rings').t, 0.3); hit(b8('trade').t, 0.35); hit(b8('picks').t, 0.35); hit(b8('work').t + 0.3, 0.5); hit(b8('urgent').t, 0.3); hit(b8('busier.ca').t, 0.3);
})();

// ------------------------------------------------------------------ frame
const BEATS = [beat0, beat1, beat2, beat3, beat4, beat5, beat6, beat7, beat8];
function drawBeat(i, t, cam, dy) {
  c.setTransform(S, 0, 0, S, OX, OY);
  c.globalAlpha = 1; GA = 1;
  const px = CX, py = 800;
  c.translate(px + cam.x, py + cam.y + dy);
  c.rotate(cam.rot); c.scale(cam.sc, cam.sc); c.translate(-px, -py);
  BEATS[i](t);
}
function render(frame) {
  const t = frame / FPS;
  const cam = cameraFor(t), i = beatAt(t);
  c = cF; background(t, cam);
  c = cT; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, W, H);
  const r = rollAt(t);
  if (r) { drawBeat(r.i - 1, t, cam, -RDIST * r.e); drawBeat(r.i, t, cam, RDIST * (1 - r.e)); }
  else drawBeat(i, t, cam, 0);
  // the clock never rolls with the page
  c.setTransform(S, 0, 0, S, OX, OY); GA = 1;
  c.translate(CX + cam.x, 800 + cam.y); c.rotate(cam.rot); c.translate(-CX, -800);
  clockLayer(t);
  // composite: roll frames get a vertical smear
  c = cF;
  octx.setTransform(1, 0, 0, 1, 0, 0); octx.globalCompositeOperation = 'source-over'; octx.globalAlpha = 1;
  octx.drawImage(F, 0, 0);
  const r0 = rollAt(t - 1 / FPS);
  const v = r && r0 && r0.i === r.i ? (r.e - r0.e) * RDIST * S : 0;
  if (Math.abs(v) > 6) {
    const n = 12, len = Math.min(Math.abs(v) * 0.8, 300 * S);
    cU.setTransform(1, 0, 0, 1, 0, 0); cU.globalAlpha = 1; cU.clearRect(0, 0, W, H);
    for (let k = 0; k < n; k++) { const f = (k / (n - 1) - 0.5) * len; cU.globalAlpha = 1 / (k + 1); cU.drawImage(TC, 0, f); }
    octx.drawImage(UC, 0, 0);
  } else octx.drawImage(TC, 0, 0);
  finish(t, frame);
}

// check every word lookup once before reporting ready: a re-voice with a missing word fails loudly here
for (let i = 0; i < NB; i++) for (const u of [0, 0.5, 0.999]) render(Math.floor(lerp(BS[i], bEnd(i), u) * FPS));

window.KF = { width: W, height: H, fps: FPS, duration: DUR, canvas: out, render: async (i) => render(i) };
window.KF_READY = true;
