// "The app that did too much" (Instagram), kinetic typography. Canvas 2D; the words are the film.
// Every action is keyed to a word in ../timeline.json (looked up by text and beat), so a re-voice re-times it.
// Every frame is a pure function of its frame number (seeded noise only).
const Q = new URLSearchParams(location.search);
const W = +(Q.get('w') || 1080), H = +(Q.get('h') || 1920), FPS = 30;
const out = document.getElementById('kf'); out.width = W; out.height = H;
const octx = out.getContext('2d');
const F = document.createElement('canvas'); F.width = W; F.height = H;
const c = F.getContext('2d');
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

const C = { cream: '#f3ebdb', creamD: '#b9b09f', amber: '#ffb03a', teal: '#8fd6cb', blue: '#2f7df6', blueL: '#79b4ff', navy: '#071228' };

// ------------------------------------------------------------------ fonts + timeline
const NM = '/harness/node_modules/@fontsource/';
const FONTS = [
  ['Bebas', NM + 'bebas-neue/files/bebas-neue-latin-400-normal.woff2', {}],
  ['Play', NM + 'playfair-display/files/playfair-display-latin-400-italic.woff2', { style: 'italic', weight: '400' }],
  ['Play', NM + 'playfair-display/files/playfair-display-latin-700-italic.woff2', { style: 'italic', weight: '700' }],
  ['Inst', '/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2', { weight: '400 700' }],
];
await Promise.all(FONTS.map(async ([fam, url, d]) => { const f = new FontFace(fam, `url(${url})`, d); await f.load(); document.fonts.add(f); }));
const TL = await (await fetch('../timeline.json')).json();
const DUR = TL.duration;
const norm = (s) => s.toLowerCase().replace(/^[^a-z0-9]+|[^a-z0-9]+$/g, '');
const BW = TL.beats.map((bt, bi) => (key, n = 0) => {
  let k = 0;
  for (const w of TL.words) if (w.beat === bi && norm(w.w) === key) { if (k === n) return { t: w.start, e: w.end, s: w.w }; k++; }
  // a missing word is a broken film: fail loudly, never fall back to a guessed time
  const msg = `word not found in timeline: beat ${bi}, "${key}", occurrence ${n}`;
  console.error(msg); (window.KF_MISSES = window.KF_MISSES || []).push(bi + ':' + key + ':' + n);
  throw new Error(msg);
});
// beat starts: the earlier of the beat start and its first word, minus 2 frames of anticipation
const BS = TL.beats.map((bt, i) => i === 0 ? 0 : Math.min(bt.start, TL.words[bt.word0].start) - 0.07);
const beatAt = (t) => { let i = 0; for (let k = 0; k < BS.length; k++) if (t >= BS[k]) i = k; return i; };
const up = (s) => s.toUpperCase();
const bare = (s) => s.replace(/[^A-Za-z0-9'\-]+$/g, '');
const ANT = 0.1; // anticipation: a word starts entering 3 frames before it is spoken

// ------------------------------------------------------------------ type helpers (design space 1080x1920)
let GA = 1;
function font(o) {
  const z = o.size;
  if (o.f === 'P') c.font = `italic ${o.wt || 400} ${z}px Play`;
  else if (o.f === 'I') c.font = `${o.wt || 500} ${z}px Inst`;
  else c.font = `${z}px Bebas`;
  c.letterSpacing = ((o.ls || 0) * z).toFixed(2) + 'px';
  c.fontKerning = 'normal';
}
function mw(s, o) { font(o); return c.measureText(s).width - (o.ls || 0) * o.size; }
const fit = (s, o, maxW) => { const w = mw(s, o); return w > maxW ? o.size * maxW / w : o.size; };
const capH = (o) => o.size * (o.f === 'B' ? 0.7 : o.f === 'P' ? 0.72 : 0.7);
// draw one word: o = {f, size, wt, ls, color, x, y (baseline), align, alpha, rot, sc, rv (mask reveal 0..1), stroke, rvDir}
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
    const top = -o.size * (o.f === 'B' ? 0.76 : 0.98), bot = o.size * (o.f === 'B' ? 0.08 : 0.3);
    c.beginPath(); c.rect(ax - o.size * 0.15, top, ww + o.size * 0.3, bot - top); c.clip();
    c.translate(0, (1 - rv) * (bot - top) * (o.rvDir || 1));
  }
  if (o.ko) { c.lineWidth = o.ko; c.strokeStyle = 'rgba(5,7,10,0.9)'; c.lineJoin = 'round'; c.strokeText(s, ax, 0); }
  if (o.stroke) { c.lineWidth = o.stroke; c.strokeStyle = o.color; c.lineJoin = 'round'; c.strokeText(s, ax, 0); }
  else { c.fillStyle = o.color; c.fillText(s, ax, 0); }
  c.restore();
  return ww;
}
// a line of words on one baseline, each revealed on its own spoken time. items: [{s, t, o}]
function line(items, x, y, align, t, opt = {}) {
  const ws = items.map((it) => mw(it.s, it.o));
  const gaps = items.map((it, i) => i === 0 ? 0 : (opt.gap ?? 0.24) * Math.min(it.o.size, items[i - 1].o.size) * (it.o.f === 'B' && items[i - 1].o.f === 'B' ? 0.7 : 1) + (opt.gapAdd || 0));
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
  font(o);
  const total = mw(s, o);
  let xx = o.align === 'center' ? o.x - total / 2 : o.align === 'right' ? o.x - total : o.x;
  const prefix = (k) => mw(s.slice(0, k), o);
  for (let k = 0; k < s.length; k++) {
    const x0 = xx + prefix(k);
    const p = E.outExpo(P(t, t0 - ANT + k * st, dur));
    dt(s[k], { ...o, x: x0, align: 'left', rv: p, alpha: (o.alpha ?? 1) * cl(p * 2.5) });
  }
  return { left: xx, width: total };
}
// a word whose letters jostle (cluttered)
function jostle(s, o, t, amp, seed = 1) {
  const total = mw(s, o);
  let xx = o.align === 'center' ? o.x - total / 2 : o.x;
  for (let k = 0; k < s.length; k++) {
    const x0 = xx + mw(s.slice(0, k), o), wk = mw(s[k], o);
    const jx = amp * noise1(t * 9 + k * 2.1, seed + k), jy = amp * 1.4 * noise1(t * 8.3 + k * 1.3, seed + k * 3);
    const jr = amp * 0.008 * noise1(t * 7 + k, seed + k * 5);
    dt(s[k], { ...o, x: x0 + wk / 2 + jx, y: o.y + jy, align: 'center', rot: (o.rot || 0) + jr });
  }
  return { left: xx, width: total };
}
function group(px, py, sc, dx, dy, rot, alpha, fn) {
  if (alpha <= 0.003) return;
  c.save(); const g = GA; GA *= alpha;
  c.translate(px + dx, py + dy); if (rot) c.rotate(rot); c.scale(sc, sc); c.translate(-px, -py);
  fn(); GA = g; c.restore();
}

// an opening line that holds the middle of the frame, then rises into its label place when the next big word lands
function riser(t, tLand, px, py, sc0, dy0, fn) {
  const r = E.inOutCubic(P(t, tLand - 0.34, 0.42));
  group(px, py, lerp(sc0, 1, r), 0, lerp(dy0, 0, r), 0, 1, fn);
}

// ------------------------------------------------------------------ hits (shake + light flare)
const HITS = [];
const hit = (t, a) => HITS.push([t, a]);
function shake(t) {
  let x = 0, y = 0, r = 0;
  for (const [h, a] of HITS) { const u = t - h; if (u < 0 || u > 0.6) continue; const k = a * Math.exp(-u * 13); x += k * 14 * Math.sin(u * 61 + h); y += k * 18 * Math.sin(u * 53 + h * 2); r += k * 0.004 * Math.sin(u * 47 + h); }
  return { x, y, r };
}
const flare = (t) => HITS.reduce((s, [h, a]) => { const u = t - h; return u >= -0.03 && u < 1.2 ? s + a * Math.exp(-Math.max(0, u) * 5) : s; }, 0);

// ------------------------------------------------------------------ background: gradient field, sweep, back type, grain
const PAL = [
  ['#121820', '#06080b', '#123f45', '#46290f'],
  ['#13161c', '#07080b', '#103b42', '#4f2d10'],
  ['#10151a', '#06080b', '#134148', '#3d250f'],
  ['#0f151a', '#05080a', '#11474b', '#36230e'],
  ['#0e151a', '#05080a', '#0f4c50', '#40290f'],
  ['#17130f', '#080706', '#24403b', '#5a3416'],
  ['#0a1832', '#040a16', '#13408c', '#0c2758'],
].map((p) => p.map(hex));
function pal(t) {
  const i = beatAt(t);
  if (i === 0) return PAL[0];
  const k = E.inOutSine(P(t, BS[i] - 0.05, 0.6));
  return PAL[i].map((v, j) => mixc(PAL[i - 1][j], v, k));
}
const grain = [0, 1, 2].map((g) => {
  const z = 256, cv = document.createElement('canvas'); cv.width = cv.height = z;
  const x = cv.getContext('2d'), im = x.createImageData(z, z), r = rng(77 + g * 31);
  for (let i = 0; i < z * z; i++) { const v = 128 + (r() + r() + r() - 1.5) * 120; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
  x.putImageData(im, 0, 0); return cv;
});
const vig = (() => {
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const x = cv.getContext('2d');
  const g = x.createRadialGradient(W * 0.46, H * 0.42, H * 0.22, W * 0.5, H * 0.5, H * 0.78);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.62)'); x.fillStyle = g; x.fillRect(0, 0, W, H); return cv;
})();
function glow(x, y, r, col, a) {
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, rgba(col, a)); g.addColorStop(0.55, rgba(col, a * 0.35)); g.addColorStop(1, rgba(col, 0));
  c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2);
}
const BACK = [
  () => bare(up(BW[0]('much').s)), () => bare(up(BW[1]('burbn').s)), () => up(BW[2]('cut').s), () => bare(BW[3]('2010').s),
  () => up(BW[4]('million').s), () => up(BW[5]('one').s), () => bare(up(BW[6]('work').s)),
];
function background(t, cam) {
  const p = pal(t);
  c.setTransform(1, 0, 0, 1, 0, 0);
  c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1;
  const g = c.createLinearGradient(0, 0, W * 0.35, H); g.addColorStop(0, rgba(p[0])); g.addColorStop(1, rgba(p[1]));
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.globalCompositeOperation = 'lighter';
  const px = -cam.x * 0.12 * S, py = -cam.y * 0.12 * S;
  glow(W * (0.22 + 0.12 * Math.sin(t * 0.13)) + px, H * (0.28 + 0.08 * Math.sin(t * 0.09 + 1)) + py, W * 1.0, p[2], 0.55);
  glow(W * (0.86 + 0.08 * Math.sin(t * 0.11 + 2)) + px, H * (0.8 + 0.06 * Math.sin(t * 0.07)) + py, W * 0.95, p[3], 0.5);
  // soft light sweep, a slow diagonal band
  const s = ((t * 0.055 + 0.15) % 1.3) - 0.15, a = -1.05, dx = Math.cos(a), dy = Math.sin(a);
  const L = Math.hypot(W, H), x0 = W / 2 - dx * L / 2, y0 = H / 2 - dy * L / 2;
  const sw = c.createLinearGradient(x0, y0, x0 + dx * L, y0 + dy * L);
  const fl = Math.min(1.2, flare(t));
  const sa = 0.05 + 0.05 * fl;
  sw.addColorStop(cl(s - 0.12), 'rgba(255,236,205,0)'); sw.addColorStop(cl(s), `rgba(255,236,205,${sa})`); sw.addColorStop(cl(s + 0.12), 'rgba(255,236,205,0)');
  c.fillStyle = sw; c.fillRect(0, 0, W, H);
  if (fl > 0.01) { c.fillStyle = `rgba(255,214,160,${0.05 * fl})`; c.fillRect(0, 0, W, H); }
  c.globalCompositeOperation = 'source-over';
  // very faint huge type in the back layer (parallax against the camera)
  const i = beatAt(t);
  const fin = E.inOutSine(P(t, BS[i] - 0.05, 0.7)), fout = i < 6 ? 1 - P(t, BS[i + 1] - 0.3, 0.25) : 1 - P(t, BW[6]('night').t - 0.2, 0.5);
  const word = BACK[i]();
  c.setTransform(S, 0, 0, S, OX, OY);
  const drift = (t - BS[i]) * 18;
  GA = 1;
  const o = { f: 'B', size: 1100, color: C.cream, x: 560 - drift - cam.x * 0.18, y: 1700 - cam.y * 0.18, align: 'center', rot: -0.06, alpha: 0.04 * fin * fout };
  o.size = Math.min(1100, 1100 * 1500 / Math.max(1, mw(word, o)));
  dt(word, o);
  dt(word, { ...o, stroke: 2.4, alpha: 0.09 * fin * fout });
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

// ------------------------------------------------------------------ camera: push, slight rotation, whips on beat starts
const WHIPS = [null, [0, -1], null, [-1, 0], [0, -1], [0, 1], [-1, 0]]; // beat 2 continues the poster (no whip)
const WIN = 0.16, WOUT = 0.24, WD = 1000;
function whip(t) {
  for (let i = 1; i < BS.length; i++) {
    const d = WHIPS[i]; if (!d) continue;
    const u = t - BS[i];
    if (u >= -WIN && u < 0) { const p = E.inCubic((u + WIN) / WIN); return [d[0] * WD * p, d[1] * WD * p]; }
    if (u >= 0 && u < WOUT) { const p = E.outCubic(u / WOUT); return [-d[0] * WD * (1 - p), -d[1] * WD * (1 - p)]; }
  }
  return [0, 0];
}
let CAM_EXTRA = null; // set by beat functions: {px, py, sc, tx, ty, rot}
function cameraFor(t) {
  const i = beatAt(t), b0 = BS[i], b1 = i < 6 ? BS[i + 1] : DUR;
  const push = 1 + 0.035 * E.inOutSine(P(t, b0, b1 - b0));
  const [wx, wy] = whip(t), sh = shake(t);
  const drift = { x: 5 * noise1(t * 0.45, 3), y: 6 * noise1(t * 0.38, 7), r: 0.006 * noise1(t * 0.27, 11) };
  return { x: wx + sh.x + drift.x, y: wy + sh.y + drift.y, rot: drift.r + sh.r, sc: push, wx, wy };
}

// ------------------------------------------------------------------ beat 0: Instagram started as an app that did too much.
const HOOK = () => {
  const b = BW[0];
  return [
    { s: up(b('did').s), t: b('did').t, x: -36, y: 650, al: 'left', color: C.cream },
    { s: up(b('too').s), t: b('too').t, x: 236, y: 968, al: 'left', color: C.amber },
    { s: up(b('much').s), t: b('much').t, x: 1116, y: 1286, al: 'right', color: C.cream },
  ];
};
const GHOSTS = () => {
  const b = BW[1];
  return [
    { s: up(b('check-ins').s), x: 770, y: 470, size: 132, rot: 0.1, color: C.teal },
    { s: up(b('plans').s), x: 118, y: 820, size: 150, rot: -Math.PI / 2 + 0.05, color: C.amber },
    { s: up(b('photos').s), x: 968, y: 760, size: 150, rot: Math.PI / 2 - 0.04, color: C.teal },
    { s: up(b('points').s), x: 330, y: 1410, size: 160, rot: -0.05, color: C.amber },
  ];
};
function beat0(t) {
  const b = BW[0], tDid = b('did').t, tI = b('instagram').t;
  const rec = E.inOutCubic(P(t, 0.04, 0.7));
  const back = E.outCubic(P(t, tDid - ANT, 0.5));
  // ghost features: the crowd behind the crowd
  GHOSTS().forEach((g, i) => {
    const a = lerp(lerp(0.5, 0.08, rec), 0.42, back);
    const j = 3 + 5 * back;
    dt(g.s, { f: 'B', size: g.size, x: g.x + j * noise1(t * 8 + i * 3, i), y: g.y + j * noise1(t * 7 + i, i + 4), align: 'center', rot: g.rot, stroke: 3, color: g.color, alpha: a });
  });
  // DID TOO MUCH: the hook, then pushed back, then slammed home word by word
  HOOK().forEach((h, i) => {
    const o = { f: 'B', size: 520 };
    const w = mw(h.s, o), cx = h.al === 'left' ? h.x + w / 2 : h.x - w / 2;
    let sc, al;
    if (t < h.t - ANT) { sc = lerp(1, 1.1, rec); al = lerp(1, 0.12, rec); }
    else { const q = P(t, h.t - ANT, 0.24); sc = lerp(1.4, 1, E.outQuart(q)); al = lerp(0.12, 1, E.outCubic(cl(q * 1.6))); }
    const k = t < h.t - ANT ? 1 - rec : 1;
    const jx = (3 + 5 * k) * noise1(t * 9 + i * 7, i), jy = (3 + 5 * k) * noise1(t * 8.2 + i * 3, i + 2);
    dt(h.s, { ...o, ko: 16, x: cx + jx, y: h.y + jy, align: 'center', rot: -0.07 + 0.012 * noise1(t * 3 + i, i), sc, color: h.color, alpha: al });
  });
  // intro line: Instagram / started as an / APP that
  const g = E.inQuart(P(t, tDid - 0.16, 0.26));
  group(CX, 800, 1 - 0.12 * g, 0, -420 * g, 0, 1 - g, () => {
    const oI = { f: 'P', wt: 400, size: 200, color: C.cream };
    oI.size = fit(b('instagram').s, oI, 690);
    const pI = E.outExpo(P(t, tI - ANT, 0.5));
    dt(b('instagram').s, { ...oI, x: CX, y: 700, align: 'center', rv: pI, sc: lerp(1.06, 1, pI) });
    const sm = { f: 'P', size: 74, color: C.creamD };
    line([{ s: b('started').s, t: b('started').t, o: sm }, { s: b('as').s, t: b('as').t, o: sm }, { s: b('an').s, t: b('an').t, o: sm }], CX, 820, 'center', t);
    line([{ s: up(b('app').s), t: b('app').t, o: { f: 'B', size: 300, color: C.amber } }, { s: b('that').s, t: b('that').t, o: { ...sm, size: 80 } }], CX + 50, 1100, 'center', t, { gap: 0.3 });
  });
}

// ------------------------------------------------------------------ beat 1: Burbn, the crowded jumble
const CROWD = () => {
  const b = BW[1];
  return [
    { k: 'burbn', s: b('burbn').s, f: 'P', wt: 700, size: 240, color: C.cream, x: CX, y: 640, rot: -0.02 },
    { k: 'check-ins', s: up(b('check-ins').s), f: 'B', size: 200, color: C.cream, x: 450, y: 850, rot: -0.07 },
    { k: 'plans', s: up(b('plans').s), f: 'B', size: 250, color: C.amber, x: 600, y: 1010, rot: 0.06 },
    { k: 'points', s: up(b('points').s), f: 'B', size: 230, color: C.teal, stroke: 5, x: 330, y: 1120, rot: -0.05 },
    { k: 'and', s: b('and').s, f: 'P', size: 96, color: C.creamD, x: 730, y: 1135, rot: 0 },
    { k: 'photos', s: up(b('photos').s), f: 'B', size: 270, color: C.cream, x: 500, y: 1262, rot: 0.03 },
    { k: 'five', s: up(b('five').s), f: 'B', size: 210, color: C.amber, x: 270, y: 1110, rot: -0.08, money: 1 },
    { k: 'hundred', s: up(b('hundred').s), f: 'B', size: 196, color: C.teal, x: 610, y: 1128, rot: 0.06, money: 1 },
    { k: 'thousand', s: up(b('thousand').s), f: 'B', size: 214, color: C.amber, stroke: 5, x: 400, y: 1246, rot: -0.035, money: 1 },
    { k: 'dollars', s: b('dollars').s, f: 'P', size: 118, color: C.cream, x: 700, y: 1240, rot: -0.03, money: 1 },
  ].map((it) => ({ ...it, t0: b(it.k).t }));
};
let CROWD_CACHE = null;
function crowdState(t) {
  const items = CROWD_CACHE || (CROWD_CACHE = CROWD());
  const b = BW[1], tIt2 = b('it', 1).t;
  const gs = E.inOutCubic(P(t, tIt2 - 0.15, 0.55));
  const n = items.filter((it) => t >= it.t0 - ANT).length;
  return items.map((it, i) => {
    const q = P(t, it.t0 - ANT, 0.3);
    let x = it.x, y = it.y, sc = 1, rot = it.rot;
    // shoved by every word that landed after it
    for (let j = i + 1; j < items.length; j++) {
      const o = items[j], u = t - (o.t0 - ANT); if (u <= 0 || (o.money && !it.money && false)) continue;
      let dx = it.x - o.x, dy = it.y - o.y; const d = Math.hypot(dx, dy) || 1; dx /= d; dy /= d;
      const m = 64 * Math.exp(-d / 560);
      const k = E.outCubic(cl(u / 0.32)) + 0.7 * Math.exp(-u * 7) * Math.sin(u * 24);
      const damp = it.k === 'burbn' ? 0.3 : 1; x += dx * m * k * damp; y += dy * m * k * 0.8 * damp; sc *= 1 - 0.03 * E.outCubic(cl(u / 0.3));
      rot += 0.02 * Math.sign(dx || 1) * E.outCubic(cl(u / 0.3));
    }
    const amp = 1.5 + 1.4 * n;
    x += amp * noise1(t * 8 + i * 3.1, i); y += amp * noise1(t * 7.3 + i * 1.7, i + 5); rot += 0.0035 * n * noise1(t * 6 + i, i + 9);
    let size = it.size;
    if (!it.money) { x = CX + (x - CX) * lerp(1, 0.7, gs); y = 700 + (y - 700) * lerp(1, 0.7, gs) - 130 * gs; size *= lerp(1, 0.7, gs); }
    const ent = E.outBack(q, 2.2);
    sc *= lerp(1.5, 1, ent);
    rot += 0.18 * (1 - E.outCubic(q)) * (i % 2 ? 1 : -1);
    const newest = items.slice(i + 1).every((o) => t < o.t0 - ANT);
    const alpha = q <= 0 ? 0 : cl(q * 5) * (newest ? 1 : 0.86);
    return { ...it, x, y, sc, rot, size, alpha };
  });
}
function drawCrowd(st, mod = {}) {
  st.forEach((it) => {
    if (mod.skip && mod.skip(it)) return;
    // ko: a dark knockout edge so overlapping words read as layers sliding behind each other
    dt(it.s, { ko: it.size * 0.06, f: it.f, wt: it.wt, size: it.size, color: it.color, stroke: it.stroke, x: it.x, y: it.y, align: 'center', rot: it.rot, sc: it.sc, alpha: it.alpha * (mod.alpha ?? 1) });
  });
}
function beat1(t) {
  const b = BW[1], tIt2 = b('it', 1).t;
  const gs = E.inOutCubic(P(t, tIt2 - 0.15, 0.55));
  const lab = { f: 'I', wt: 600, size: 44, ls: 0.28, color: C.creamD };
  group(CX, 400, 1, 0, -200 * gs, 0, 1 - gs, () => riser(t, b('burbn').t, CX, 380, 1.35, 360, () => {
    line([{ s: up(b('it').s), t: b('it').t, o: lab }, { s: up(b('was').s), t: b('was').t, o: lab }, { s: up(b('called').s), t: b('called').t, o: lab }], CX, 380, 'center', t, { gap: 0.9 });
  }));
  drawCrowd(crowdState(t));
  line([{ s: up(b('it', 1).s), t: b('it', 1).t, o: lab }, { s: up(b('even').s), t: b('even').t, o: lab }, { s: up(b('raised').s), t: b('raised').t, o: lab }], CX, 330, 'center', t, { gap: 0.9 });
}

// ------------------------------------------------------------------ beat 2: the founders, the cut, the three words
function beat2(t) {
  const b = BW[2];
  const tIn = b('in').t, tFound = b('found').t, tClut = b('cluttered').t, tThey = b('they').t, tPh = b('photos').t;
  const tCut = b('cut').t, tAlm = b('almost').t, tEv = b('everything').t;
  const phaseB = t >= tIn - 0.14;
  if (!phaseB) {
    // the clutter stays in the room, pushed back; it surges forward on "cluttered"
    const rec = E.inOutCubic(P(t, BS[2], 0.55)), surge = E.outCubic(P(t, tClut - ANT, 0.25));
    const st = crowdState(t);
    group(CX, 800, lerp(1, 1.1, rec) - 0.04 * surge, 0, 0, 0, lerp(1, 0.18, rec) + 0.3 * surge, () => {
      const jit = surge * 10;
      st.forEach((it, i) => { it.x += jit * noise1(t * 11 + i * 2, i); it.y += jit * noise1(t * 10 + i, i + 3); });
      drawCrowd(st);
    });
    // credits: But / KEVIN / SYSTROM / and / MIKE / KRIEGER
    const r = E.inOutCubic(P(t, tFound - 0.16, 0.5));
    group(150, 330, lerp(1, 0.52, r), 0, 0, 0, 1, () => {
      const nm = { f: 'B', size: 200, color: C.cream };
      line([{ s: b('but').s, t: b('but').t, o: { f: 'P', size: 90, color: C.creamD } }], 150, 410, 'left', t);
      line([{ s: up(b('kevin').s), t: b('kevin').t, o: nm }], 146, 610, 'left', t);
      line([{ s: up(b('systrom').s), t: b('systrom').t, o: nm }], 146, 770, 'left', t);
      line([{ s: b('and').s, t: b('and').t, o: { f: 'P', size: 90, color: C.creamD } }], 156, 872, 'left', t);
      line([{ s: up(b('mike').s), t: b('mike').t, o: nm }], 146, 1025, 'left', t);
      line([{ s: up(b('krieger').s), t: b('krieger').t, o: { ...nm, color: C.amber } }], 146, 1185, 'left', t);
    });
    const sm = { f: 'P', size: 92, color: C.creamD };
    line([{ s: b('found').s, t: tFound, o: sm }, { s: b('it').s, t: b('it').t, o: sm }], 150, 900, 'left', t);
    if (t >= tClut - ANT) {
      const oC = { f: 'B', size: 230, color: C.amber }; oC.size = fit(up(b('cluttered').s), oC, 700);
      const q = P(t, tClut - ANT, 0.22);
      jostle(up(b('cluttered').s), { ...oC, ko: 12, x: 146, y: 1140, sc: 1, alpha: cl(q * 4) }, t, 4 + 10 * (1 - E.outCubic(q)) + 3, 21);
    }
    return;
  }
  // phase B: the clutter snaps into a list, the list is cut, three words remain
  const ex = E.inCubic(P(t, tIn - 0.14, 0.3));
  if (ex < 1) group(150, 600, 1, -700 * ex, 0, 0, 1 - ex, () => {
    group(150, 330, 0.52, 0, 0, 0, 1, () => {
      const nm = { f: 'B', size: 200, color: C.cream };
      dt(b('but').s, { f: 'P', size: 90, color: C.creamD, x: 150, y: 410 });
      dt(up(b('kevin').s), { ...nm, x: 146, y: 610 }); dt(up(b('systrom').s), { ...nm, x: 146, y: 770 });
      dt(b('and').s, { f: 'P', size: 90, color: C.creamD, x: 156, y: 872 });
      dt(up(b('mike').s), { ...nm, x: 146, y: 1025 }); dt(up(b('krieger').s), { ...nm, color: C.amber, x: 146, y: 1185 });
    });
    dt(b('found').s + ' ' + b('it').s, { f: 'P', size: 92, color: C.creamD, x: 150, y: 900 });
    const oC = { f: 'B', size: 230, color: C.amber }; oC.size = fit(up(b('cluttered').s), oC, 700);
    jostle(up(b('cluttered').s), { ...oC, x: 146, y: 1140 }, t, 7, 21);
  });
  // date, then the cut line in its place
  const dOut = E.inCubic(P(t, tThey - 0.16, 0.26));
  group(150, 380, 1, 0, -160 * dOut, 0, 1 - dOut, () => {
    const lab = { f: 'I', wt: 600, size: 46, ls: 0.3, color: C.creamD };
    line([{ s: up(b('in').s), t: tIn, o: lab }, { s: up(b('august').s), t: b('august').t, o: lab }], 152, 390, 'left', t, { gap: 0.9 });
    stagger(bare(b('2010').s) + ',', { f: 'B', size: 210, color: C.amber, x: 146, y: 580, align: 'left' }, b('2010').t, t, 0.32, 0.05);
  });
  const lOut = E.inCubic(P(t, tPh - 0.3, 0.3));
  group(150, 520, 1, 0, -140 * lOut, 0, 1 - lOut, () => {
    const it = { f: 'P', size: 84, color: C.creamD };
    const L1 = line([{ s: b('they').s, t: tThey, o: it }, { s: up(b('cut').s), t: tCut, o: { f: 'B', size: 210, color: C.amber } }], 150, 520, 'left', t, { gap: 0.3 });
    line([{ s: b('almost').s, t: tAlm, o: it }, { s: b('everything').s, t: tEv, o: it }], 152, 616, 'left', t);
    // the blade under CUT
    const bl = E.outQuart(P(t, tCut - 0.02, 0.2));
    if (bl > 0) { c.save(); c.globalAlpha = GA * (1 - P(t, tCut + 0.3, 0.3)); c.fillStyle = C.amber; c.fillRect(L1.pos[1][0] - 6, 540, (L1.pos[1][1] + 260) * bl, 6); c.restore(); }
  });
  // list
  const keys = ['check-ins', 'plans', 'points', 'photos'];
  const strikeT = [tCut, tAlm, tEv, null];
  const from = crowdState(tIn - 0.14);
  const slotY = [830, 968, 1106, 1244], LS = 150;
  from.forEach((it) => {
    const idx = keys.indexOf(it.k);
    if (idx < 0) { // Burbn, money, "and" leave
      const q = E.inCubic(P(t, tIn - 0.14, 0.45));
      dt(it.s, { f: it.f, wt: it.wt, size: it.size, color: it.color, stroke: it.stroke, x: it.x, y: it.y + 260 * q, align: 'center', rot: it.rot + 0.3 * q * (it.x > CX ? 1 : -1), sc: it.sc * lerp(1, 0.7, q), alpha: 0.18 * (1 - q) });
      return;
    }
    const p = E.inOutCubic(P(t, tIn - 0.1 + idx * 0.07, 0.6));
    const oT = { f: 'B', size: LS };
    const wT = mw(it.s, oT);
    let x = lerp(it.x, 150 + wT / 2, p), y = lerp(it.y, slotY[idx], p);
    let size = lerp(it.size * it.sc, LS, p), rot = lerp(it.rot, 0, p), alpha = lerp(0.18, 1, p);
    const color = it.k === 'photos' ? C.cream : C.cream;
    let fall = 0, frot = 0, fa = 1;
    const ts = strikeT[idx];
    if (ts != null) {
      const u = t - (ts + 0.32);
      if (u > 0) { fall = 0.5 * 3600 * u * u + 120 * u; frot = (idx % 2 ? 1 : -1) * (0.9 * u * u + 0.25 * u); fa = 1 - P(u, 0.35, 0.3); }
    }
    if (it.k === 'photos') {
      // PHOTOS. swaps into the italic "Photos," at the centre of a big empty page
      const m = E.inOutCubic(P(t, tPh - 0.42, 0.45));
      x = lerp(x, CX, m); y = lerp(y, 720, m);
      const sw = P(t, tPh - 0.12, 0.26);
      if (sw < 1) dt(it.s, { f: 'B', size, color, x, y, align: 'center', rot, alpha: alpha, stroke: p < 0.5 ? it.stroke : 0, rv: 1 - E.inOutCubic(sw), rvDir: -1 });
      if (sw > 0) dt(b('photos').s, { f: 'P', size: 124, color: C.cream, x: CX, y: 720, align: 'center', rv: E.outExpo(sw) });
      return;
    }
    group(x, y - size * 0.35, 1, 0, fall, frot, fa, () => {
      dt(it.s, { f: 'B', size, color, x, y, align: 'center', rot, alpha, stroke: p < 0.5 ? it.stroke : 0 });
      if (ts != null) {
        const sk = E.outQuart(P(t, ts - 0.04, 0.16));
        if (sk > 0) {
          c.save(); c.globalAlpha = GA; c.translate(x, y); c.rotate(rot); c.fillStyle = C.amber;
          const ww = mw(it.s, { f: 'B', size });
          c.fillRect(-ww / 2 - 16, -size * 0.38, (ww + 32) * sk, Math.max(8, size * 0.075));
          c.restore();
        }
      }
    });
  });
  // comments, likes. That's it.
  const it2 = { f: 'P', size: 124, color: C.cream };
  line([{ s: b('comments').s, t: b('comments').t, o: it2 }], CX, 860, 'center', t);
  line([{ s: b('likes').s, t: b('likes').t, o: it2 }], CX, 1000, 'center', t);
  const tT = b("that's").t, tI = b('it', 1).t;
  const oT = { f: 'B', size: 210, color: C.amber };
  const s1 = up(b("that's").s), s2 = up(b('it', 1).s);
  const w1 = mw(s1, oT), w2 = mw(s2, oT), gap = 44, x0 = CX - (w1 + gap + w2) / 2;
  [[s1, tT, x0 + w1 / 2], [s2, tI, x0 + w1 + gap + w2 / 2]].forEach(([s, tw, x]) => {
    const q = P(t, tw - 0.05, 0.12);
    if (q <= 0) return;
    dt(s, { ...oT, x, y: 1225, align: 'center', sc: lerp(1.8, 1, E.outQuart(q)), alpha: cl(q * 3) });
  });
}

// ------------------------------------------------------------------ beat 3: They launched on October sixth, 2010. iPhone only.
function beat3(t) {
  const b = BW[3];
  const sm = { f: 'P', size: 84, color: C.creamD };
  riser(t, b('october').t, CX, 420, 1.15, 330, () => line([{ s: b('they').s, t: b('they').t, o: sm }, { s: b('launched').s, t: b('launched').t, o: sm }, { s: b('on').s, t: b('on').t, o: sm }], CX, 420, 'center', t));
  const oO = { f: 'B', size: 270, color: C.cream }; oO.size = fit(up(b('october').s), oO, 700);
  stagger(up(b('october').s), { ...oO, x: CX, y: 700, align: 'center' }, b('october').t, t, 0.32, 0.03);
  stagger(up(b('sixth').s), { f: 'B', size: oO.size, color: C.amber, x: CX, y: 905, align: 'center' }, b('sixth').t, t, 0.32, 0.035);
  stagger(bare(b('2010').s) + '.', { f: 'B', size: oO.size, color: C.cream, x: CX, y: 1110, align: 'center' }, b('2010').t, t, 0.32, 0.06);
  // iPhone only. small, precise, bracketed
  const tP = b('iphone').t, tO = b('only').t;
  const o = { f: 'I', wt: 500, size: 40, ls: 0.16, color: C.cream };
  const sP = b('iphone').s, sO = b('only').s, full = sP + ' ' + sO;
  const wF = mw(full, o), x0 = CX - wF / 2, y = 1212;
  const nP = Math.round(sP.length * E.outQuad(P(t, tP - 0.05, 0.3)));
  const nO = Math.round(sO.length * E.outQuad(P(t, tO - 0.05, 0.25)));
  const shown = sP.slice(0, nP) + (nO > 0 ? ' ' + sO.slice(0, nO) : '');
  if (shown) dt(shown, { ...o, x: x0, y, align: 'left' });
  const br = E.outCubic(P(t, tP - 0.12, 0.45));
  if (br > 0) {
    c.save(); c.globalAlpha = GA * br; c.strokeStyle = C.amber; c.lineWidth = 2;
    const pad = 22, top = y - 44, bot = y + 18, L = x0 - pad, R = x0 + wF + pad, k = 12;
    c.beginPath();
    c.moveTo(L, top + k); c.lineTo(L, top); c.lineTo(L + k, top); c.moveTo(R - k, top); c.lineTo(R, top); c.lineTo(R, top + k);
    c.moveTo(L, bot - k); c.lineTo(L, bot); c.lineTo(L + k, bot); c.moveTo(R - k, bot); c.lineTo(R, bot); c.lineTo(R, bot - k);
    c.moveTo(L - 14, y - 13); c.lineTo(L - 14 - 150 * br, y - 13); c.moveTo(R + 14, y - 13); c.lineTo(R + 14 + 150 * br, y - 13);
    c.stroke(); c.restore();
  }
}

// ------------------------------------------------------------------ beat 4: the counters
function odometer(value, digits, o, x, y, t, vel) {
  // fixed-width rolling columns with grouping commas; leading zeros dimmed
  const dw = Math.max(...'0123456789'.split('').map((d) => mw(d, o))), cw = mw(',', o);
  const cols = []; for (let k = digits - 1; k >= 0; k--) { cols.push(k); if (k > 0 && k % 3 === 0) cols.push(','); }
  const total = cols.reduce((s, k) => s + (k === ',' ? cw : dw), 0);
  let xx = x - total / 2;
  const top = y - o.size * 0.8, h = o.size * 0.9;
  for (const k of cols) {
    if (k === ',') { dt(',', { ...o, x: xx, y, align: 'left', alpha: value >= 1000 ? 1 : 0.22 }); xx += cw; continue; }
    const pos = value / Math.pow(10, k), d = Math.floor(pos) % 10, fr = pos - Math.floor(pos);
    const lead = value < Math.pow(10, k);
    const spd = vel / Math.pow(10, k);
    const a = lead ? 0.22 : 1, blur = cl(spd / 2.5);
    c.save(); c.beginPath(); c.rect(xx - 4, top, dw + 8, h); c.clip();
    dt(String(d), { ...o, x: xx + dw / 2, y: y - fr * o.size * 0.86, align: 'center', alpha: a * (1 - 0.45 * blur) });
    dt(String((d + 1) % 10), { ...o, x: xx + dw / 2, y: y + (1 - fr) * o.size * 0.86, align: 'center', alpha: a * (1 - 0.45 * blur) });
    if (blur > 0.05) dt(String((d + 9) % 10), { ...o, x: xx + dw / 2, y: y - (1 + fr) * o.size * 0.86, align: 'center', alpha: a * 0.35 * blur });
    c.restore();
    xx += dw;
  }
}
function counterVal(t, t0, t1, target) { return target * E.outExpo(P(t, t0, t1 - t0)); }
function beat4(t) {
  const b = BW[4];
  const tTen = b('ten').t, tUs = b('users').t, tOne = b('one').t, tLate = b('late').t;
  const lab = { f: 'I', wt: 600, size: 46, ls: 0.3, color: C.amber };
  const r = E.inOutCubic(P(t, tOne - 0.18, 0.5));
  const a0 = tTen - 0.06, a1 = Math.max(tUs + 0.45, tTen + 1.1);
  group(CX, 330, lerp(1, 0.5, r), 0, -20 * r, 0, lerp(1, 0.75, r), () => {
    line([{ s: up(b('ten').s), t: tTen, o: lab }, { s: up(b('thousand').s), t: b('thousand').t, o: lab }], CX, 420, 'center', t, { gap: 0.9 });
    const oN = { f: 'B', size: 340, color: C.cream };
    const v = counterVal(t, a0, a1, 10000), vel = v - counterVal(t - 1 / FPS, a0, a1, 10000);
    const land = P(t, a1 - 0.25, 0.35);
    group(CX, 640, 1 + 0.05 * Math.sin(Math.PI * land), 0, 0, 0, cl(P(t, a0 - 0.05, 0.12) * 4), () => odometer(v, 5, oN, CX, 770, t, vel));
    line([{ s: b('users').s, t: tUs, o: { f: 'P', size: 130, color: C.cream } }], CX, 940, 'center', t);
    line([{ s: b('within').s, t: b('within').t, o: { f: 'I', wt: 500, size: 52, color: C.creamD } }, { s: up(b('hours').s), t: b('hours').t, o: { f: 'B', size: 150, color: C.amber } }], CX, 1080, 'center', t, { gap: 0.4 });
  });
  if (t < tOne - ANT) return;
  line([{ s: up(b('one').s), t: tOne, o: lab }, { s: up(b('million').s), t: b('million').t, o: lab }], CX, 800, 'center', t, { gap: 0.9 });
  const oM = { f: 'B', size: 260, color: C.cream }; oM.size = fit('0,000,000', oM, 712);
  const m0 = tOne - 0.06, m1 = Math.max(tLate + 0.3, tOne + 1.05);
  const v = counterVal(t, m0, m1, 1000000), vel = v - counterVal(t - 1 / FPS, m0, m1, 1000000);
  const land = E.outBack(P(t, m1 - 0.22, 0.4), 3);
  group(CX, 980, 1 + 0.08 * (land > 0 ? Math.sin(Math.PI * cl(P(t, m1 - 0.22, 0.4))) : 0), 0, 0, 0, cl(P(t, m0 - 0.05, 0.12) * 4), () => odometer(v, 7, oM, CX, 1060, t, vel));
  const sm = { f: 'P', size: 84, color: C.creamD };
  line([{ s: b('by').s, t: b('by').t, o: sm }, { s: b('late').s, t: tLate, o: sm }, { s: b('december').s, t: b('december').t, o: sm }], CX, 1205, 'center', t);
}

// ------------------------------------------------------------------ beat 5: The lesson: do one thing so well that people tell their friends.
function beat5(t) {
  const b = BW[5];
  const tSo = b('so').t, tFr = b('friends').t;
  const lab = { f: 'I', wt: 600, size: 42, ls: 0.36, color: C.amber };
  riser(t, b('do').t, CX, 390, 1.5, 340, () => {
    line([{ s: up(b('the').s), t: b('the').t, o: lab }, { s: up(b('lesson').s), t: b('lesson').t, o: lab }], CX, 390, 'center', t, { gap: 0.9 });
    const rl = E.outCubic(P(t, b('lesson').t, 0.6));
    if (rl > 0) { c.save(); c.globalAlpha = GA * 0.8; c.fillStyle = C.amber; c.fillRect(CX - 130 * rl, 418, 260 * rl, 2); c.restore(); }
  });
  const r = E.inOutCubic(P(t, tSo - 0.24, 0.38));
  group(CX, 440, lerp(1, 0.56, r), 0, 10 * r, 0, 1, () => {
    line([{ s: b('do').s, t: b('do').t, o: { f: 'P', size: 110, color: C.creamD } }], CX, 505, 'center', t);
    const oO = { f: 'B', size: 560, color: C.amber }; oO.size = fit(up(b('one').s), oO, 700);
    const q = P(t, b('one').t - ANT, 0.26);
    if (q > 0) dt(up(b('one').s), { ...oO, x: CX, y: 945, align: 'center', sc: lerp(1.35, 1, E.outQuart(q)), alpha: cl(q * 4) });
    stagger(up(b('thing').s), { f: 'B', size: 230, color: C.cream, x: CX, y: 1125, align: 'center' }, b('thing').t, t, 0.3, 0.03);
  });
  const sm = { f: 'P', size: 82, color: C.creamD };
  line([{ s: b('so').s, t: tSo, o: sm }, { s: b('well').s, t: b('well').t, o: sm }, { s: b('that').s, t: b('that').t, o: sm }], CX, 915, 'center', t);
  const mid = { f: 'I', wt: 500, size: 56, color: C.cream };
  line([{ s: b('people').s, t: b('people').t, o: mid }, { s: b('tell').s, t: b('tell').t, o: mid }, { s: b('their').s, t: b('their').t, o: mid }], CX, 1020, 'center', t);
  // FRIENDS. and the word spreading outward
  const oF = { f: 'B', size: 230, color: C.cream }; oF.size = fit(up(b('friends').s), oF, 690);
  for (let k = 5; k >= 1; k--) {
    const u = t - (tFr + 0.06 + k * 0.09); if (u <= 0) continue;
    const p = cl(u / 1.1);
    dt(up(b('friends').s), { ...oF, x: CX, y: 1215, align: 'center', sc: 1 + 0.22 * k * E.outCubic(p), stroke: 2, color: C.amber, alpha: 0.4 * (1 - p) });
  }
  const q = P(t, tFr - ANT, 0.24);
  if (q > 0) dt(up(b('friends').s), { ...oF, x: CX, y: 1215, align: 'center', rv: E.outExpo(q) });
}

// ------------------------------------------------------------------ beat 6: Busier
function awning(x, y, w, h, t, p) {
  // a generic shopfront drawn in code: striped scalloped awning, window, door
  c.save(); c.globalAlpha = GA * p;
  const n = 6, sw = w / n;
  for (let i = 0; i < n; i++) { c.fillStyle = i % 2 ? C.cream : C.amber; c.beginPath(); c.moveTo(x + i * sw, y); c.lineTo(x + (i + 1) * sw, y); c.lineTo(x + (i + 1) * sw, y + h * 0.26); c.arc(x + i * sw + sw / 2, y + h * 0.26, sw / 2, 0, Math.PI); c.closePath(); c.fill(); }
  c.strokeStyle = C.cream; c.lineWidth = 3;
  c.strokeRect(x + 6, y + h * 0.36, w - 12, h * 0.64);
  c.strokeRect(x + 18, y + h * 0.46, w * 0.46, h * 0.3);
  c.strokeRect(x + w * 0.62, y + h * 0.46, w * 0.28, h * 0.54);
  c.fillStyle = 'rgba(255,214,150,0.18)'; c.fillRect(x + 18, y + h * 0.46, w * 0.46, h * 0.3);
  c.restore();
}
function rrect(x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
function drawOn(x, y, w, h, r, p, col, lw) {
  if (p <= 0) return;
  c.save(); c.globalAlpha = GA; rrect(x, y, w, h, r); const per = 2 * (w + h);
  c.setLineDash([per * p, per]); c.lineWidth = lw; c.strokeStyle = col; c.stroke(); c.restore();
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
    // ring draws from the node point, clockwise round
    if (ringP > 0) {
      c.save(); c.globalAlpha = GA; c.lineCap = 'butt'; c.lineWidth = sw; c.strokeStyle = C.blue;
      const a0 = -Math.PI / 4; c.beginPath(); if (ringP > 0.999) c.arc(cx, cy, r, 0, Math.PI * 2); else c.arc(cx, cy, r, a0, a0 + Math.PI * 2 * ringP); c.stroke();
      // a slow sheen travelling the ring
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
    // wordmark sets in, letter by letter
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
// the feature section: one card per feature the narration names, its words under it
const BX = 140, BY = 520, BWD = 690, BH = 380;
// small italic verb line, then the feature word(s) big, each landing on its own spoken time
function featureWords(t, small, big) {
  const b = BW[6];
  const sm = { f: 'P', size: 76, color: C.creamD };
  line(small.map(([k, n]) => ({ s: b(k, n || 0).s, t: b(k, n || 0).t, o: sm })), CX, 1012, 'center', t);
  const items = big.map(([s, tt, col]) => ({ s, t: tt, o: col ? { f: 'B', size: 200, color: col } : { f: 'P', size: 76, color: C.creamD } }));
  const ws = items.reduce((a, it) => a + mw(it.s, it.o), 0) + (items.length - 1) * 0.3 * 76;
  const sc = Math.min(1, 700 / ws);
  // the newest big word punches in (scale settle), the line itself stays put
  group(CX, 1205, sc, 0, 0, 0, 1, () => line(items, CX, 1205, 'center', t, { gap: 0.3, dur: 0.3 }));
}
function panel(x, y, w, h, r, pf) {
  if (pf <= 0) return;
  c.save(); c.globalAlpha = GA * 0.92 * pf; rrect(x, y, w, h, r); c.fillStyle = 'rgba(8,16,34,0.8)'; c.fill(); c.restore();
  drawOn(x, y, w, h, r, pf, C.cream, 3);
}
const fillR = (x, y, w, h, r, col, a = 1) => { if (a <= 0) return; c.save(); c.globalAlpha = GA * a; rrect(x, y, w, h, r); c.fillStyle = col; c.fill(); c.restore(); };
// a block that grows down out of its top edge (the page "being built")
function build(x, y, w, h, r, p, col) {
  if (p <= 0) return;
  c.save(); c.globalAlpha = GA * cl(p * 2); rrect(x, y, w, h * E.outBack(p, 1.3), r); c.fillStyle = col; c.fill(); c.restore();
}
// builds your website: a browser frame draws on, the page builds itself block by block
function websiteCard(t, tB, tW) {
  const pf = E.inOutCubic(P(t, tB - 0.25, 0.4));
  panel(BX, BY, BWD, BH, 26, pf);
  if (pf <= 0) return;
  const bar = E.outCubic(P(t, tB - 0.1, 0.3));
  c.save(); c.globalAlpha = GA * bar;
  [C.amber, C.creamD, C.teal].forEach((col, i) => { c.fillStyle = col; c.beginPath(); c.arc(BX + 36 + i * 30, BY + 36, 9, 0, Math.PI * 2); c.fill(); });
  rrect(BX + 140, BY + 20, BWD - 170, 32, 16); c.fillStyle = 'rgba(243,235,219,0.09)'; c.fill(); c.lineWidth = 2; c.strokeStyle = 'rgba(243,235,219,0.45)'; c.stroke();
  c.fillStyle = 'rgba(243,235,219,0.5)'; rrect(BX + 162, BY + 32, 180 * E.outCubic(P(t, tB, 0.5)) + 1, 8, 4); c.fill();
  c.fillStyle = 'rgba(243,235,219,0.25)'; c.fillRect(BX + 3, BY + 70, BWD - 6, 2);
  c.restore();
  // the page builds: hero, its lines and button, then three tiles, each on a beat of the verb
  const st = (k) => P(t, tB + k * 0.12, 0.34);
  build(BX + 24, BY + 90, BWD - 48, 150, 18, st(0), 'rgba(255,176,58,0.16)');
  if (st(0) > 0.4) awning(BX + 50, BY + 116, 120, 100, t, cl((st(0) - 0.4) * 2));
  build(BX + 200, BY + 122, 300, 16, 8, st(1), C.cream);
  build(BX + 200, BY + 152, 380, 10, 5, st(1.5), 'rgba(243,235,219,0.5)');
  build(BX + 200, BY + 172, 330, 10, 5, st(2), 'rgba(243,235,219,0.5)');
  const bp = st(2.6);
  if (bp > 0) { const s = E.outBack(bp, 2); c.save(); c.globalAlpha = GA * cl(bp * 3); c.translate(BX + 270, BY + 210); c.scale(s, s); rrect(-70, -16, 140, 32, 16); c.fillStyle = C.amber; c.fill(); c.restore(); }
  for (let k = 0; k < 3; k++) {
    const p = P(t, tW - 0.16 + k * 0.08, 0.32), x = BX + 24 + k * 220;
    build(x, BY + 258, 202, 100, 14, p, 'rgba(243,235,219,0.08)');
    if (p > 0.5) { const a = cl((p - 0.5) * 2); fillR(x + 18, BY + 276, 60, 44, 8, [C.teal, C.amber, C.blueL][k], 0.55 * a); fillR(x + 92, BY + 284, 90, 9, 4.5, 'rgba(243,235,219,0.55)', a); fillR(x + 92, BY + 304, 70, 7, 3.5, 'rgba(243,235,219,0.3)', a); }
  }
  // a soft shine passes over the finished page on "website,"
  const sh = P(t, tW + 0.1, 0.7);
  if (sh > 0 && sh < 1) { c.save(); rrect(BX, BY, BWD, BH, 26); c.clip(); const x = lerp(BX - 200, BX + BWD + 200, E.inOutSine(sh)); const g = c.createLinearGradient(x - 120, 0, x + 120, 0); g.addColorStop(0, 'rgba(255,240,215,0)'); g.addColorStop(0.5, `rgba(255,240,215,${0.16 * GA})`); g.addColorStop(1, 'rgba(255,240,215,0)'); c.fillStyle = g; c.fillRect(BX, BY, BWD, BH); c.restore(); }
}
// small line icons for the profile rows
function icon(kind, x, y, a) {
  c.save(); c.globalAlpha = GA * a; c.strokeStyle = C.cream; c.fillStyle = C.cream; c.lineWidth = 3; c.lineCap = 'round';
  if (kind === 'clock') { c.beginPath(); c.arc(x, y, 12, 0, Math.PI * 2); c.stroke(); c.beginPath(); c.moveTo(x, y - 7); c.lineTo(x, y); c.lineTo(x + 6, y + 3); c.stroke(); }
  if (kind === 'pin') { c.beginPath(); c.arc(x, y - 4, 9, Math.PI * 0.8, Math.PI * 2.2); c.lineTo(x, y + 12); c.closePath(); c.stroke(); }
  if (kind === 'phone') handset(x, y, 0.75, C.cream);
  c.restore();
}
function handset(x, y, s, col) {
  c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-Math.PI / 4);
  c.strokeStyle = col; c.fillStyle = col; c.lineCap = 'round'; c.lineWidth = 8;
  c.beginPath(); c.arc(0, 0, 15, Math.PI * 0.62, Math.PI * 1.38, false); c.stroke();
  for (const a of [Math.PI * 0.62, Math.PI * 1.38]) { c.beginPath(); c.ellipse(15 * Math.cos(a), 15 * Math.sin(a), 6, 8, a, 0, Math.PI * 2); c.fill(); }
  c.restore();
}
// sets up your Google profile: a business profile card fills in row by row, a pin drops on the map
function profileCard(t, tS, tG, tP) {
  const pf = E.inOutCubic(P(t, tS - 0.25, 0.4));
  panel(BX, BY, BWD, BH, 26, pf);
  if (pf <= 0) return;
  // header: the plain words, set in our own type
  const hq = E.outExpo(P(t, tG - ANT, 0.4));
  dt(BW[6]('google').s + ' ' + bare(BW[6]('profile').s), { f: 'I', wt: 600, size: 34, ls: 0.02, color: C.cream, x: BX + 30, y: BY + 50, rv: hq, alpha: cl(hq * 3) });
  // the map strip with roads and a pin dropping onto the shop
  const mp = E.outCubic(P(t, tS - 0.05, 0.35));
  if (mp > 0) {
    c.save(); c.globalAlpha = GA * mp; rrect(BX + 24, BY + 74, BWD - 48, 104, 14); c.fillStyle = 'rgba(143,214,203,0.12)'; c.fill(); c.clip();
    c.strokeStyle = 'rgba(243,235,219,0.22)'; c.lineWidth = 6;
    c.beginPath(); c.moveTo(BX + 24, BY + 150); c.lineTo(BX + BWD, BY + 104); c.moveTo(BX + 260, BY + 74); c.lineTo(BX + 330, BY + 178); c.moveTo(BX + 470, BY + 74); c.lineTo(BX + 430, BY + 178); c.stroke();
    c.lineWidth = 2; c.beginPath(); c.moveTo(BX + 24, BY + 100); c.lineTo(BX + BWD, BY + 160); c.stroke();
    c.restore();
    const pp = P(t, tG - 0.05, 0.34);
    if (pp > 0) {
      const pxp = BX + 380, pyp = BY + 146, drop = (1 - E.outBack(pp, 2)) * -120, rip = P(t, tG + 0.2, 0.7);
      if (rip > 0 && rip < 1) { c.save(); c.globalAlpha = GA * 0.6 * (1 - rip); c.strokeStyle = C.amber; c.lineWidth = 3; c.beginPath(); c.ellipse(pxp, pyp + 3, 14 + 46 * rip, 5 + 12 * rip, 0, 0, Math.PI * 2); c.stroke(); c.restore(); }
      c.save(); c.globalAlpha = GA * cl(pp * 4); c.translate(pxp, pyp + drop);
      c.fillStyle = C.amber; c.beginPath(); c.arc(0, -36, 19, Math.PI * 0.82, Math.PI * 2.18); c.lineTo(0, 0); c.closePath(); c.fill();
      c.fillStyle = C.navy; c.beginPath(); c.arc(0, -36, 7, 0, Math.PI * 2); c.fill(); c.restore();
    }
  }
  // the business row: shopfront, name bars, then the info rows with line icons
  const r1 = E.outCubic(P(t, tG + 0.05, 0.32));
  if (r1 > 0) { awning(BX + 30, BY + 196, 70, 60, t, r1); fillR(BX + 122, BY + 208, 260 * r1, 16, 8, C.cream, r1); fillR(BX + 122, BY + 238, 180 * r1, 10, 5, 'rgba(243,235,219,0.5)', r1); }
  ['clock', 'phone', 'pin'].forEach((k, i) => {
    const a = E.outCubic(P(t, tP - 0.25 + i * 0.1, 0.3)); if (a <= 0) return;
    const y = BY + 290 + (i % 2) * 52, x = BX + 44 + Math.floor(i / 2) * 330;
    icon(k, x, y, a); fillR(x + 28, y - 5, (i === 1 ? 170 : 220) * a, 10, 5, 'rgba(243,235,219,0.5)', a);
  });
  // a tick draws on: set up
  const tk = E.inOutCubic(P(t, tP + 0.1, 0.35));
  if (tk > 0) {
    const x = BX + BWD - 70, y = BY + 222;
    c.save(); c.globalAlpha = GA; c.lineWidth = 5; c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = C.teal;
    c.beginPath(); c.arc(x, y, 30, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * tk); c.stroke();
    const k2 = cl((tk - 0.4) / 0.6);
    if (k2 > 0) { c.beginPath(); c.moveTo(x - 13, y + 1); const m = [x - 3, y + 11], e = [x + 15, y - 10]; if (k2 < 0.4) c.lineTo(lerp(x - 13, m[0], k2 / 0.4), lerp(y + 1, m[1], k2 / 0.4)); else { c.lineTo(m[0], m[1]); c.lineTo(lerp(m[0], e[0], (k2 - 0.4) / 0.6), lerp(m[1], e[1], (k2 - 0.4) / 0.6)); } c.stroke(); }
    c.restore();
  }
}
// answers your calls and chats: the phone rings and is answered; a chat panel slides in and the reply arrives
function callsAndChats(t, tA, tC, tCh) {
  const tPick = tC + 0.1, chIn = E.inOutCubic(P(t, tCh - 0.32, 0.36));
  const pw = 260, phh = 380, py = 522, px = lerp(CX - pw / 2, BX + 10, chIn);
  const ph = E.outCubic(P(t, tA - 0.3, 0.4));
  if (ph <= 0) return;
  const ringing = t >= tA - 0.1 && t < tPick;
  const wig = ringing ? 0.035 * Math.sin(t * 46) : 0;
  // ring waves around the phone while it rings
  for (let k = 0; k < 4; k++) {
    const u = P(t, tA - 0.15 + k * 0.16, 0.55); if (u <= 0 || u >= 1 || t > tPick + 0.3) continue;
    const g = 1 + 0.1 * E.outCubic(u);
    c.save(); c.globalAlpha = GA * 0.45 * (1 - u); c.translate(px + pw / 2, py + phh / 2); c.scale(g, g);
    rrect(-pw / 2, -phh / 2, pw, phh, 40); c.lineWidth = 3; c.strokeStyle = C.blueL; c.stroke(); c.restore();
  }
  c.save(); c.globalAlpha = GA * cl(ph * 2); c.translate(px + pw / 2, py + phh / 2); c.rotate(wig); c.translate(-(px + pw / 2), -(py + phh / 2));
  rrect(px, py, pw, phh, 40); c.fillStyle = '#0b1a38'; c.fill(); c.lineWidth = 4; c.strokeStyle = C.cream; c.stroke();
  rrect(px + pw / 2 - 36, py + 16, 72, 14, 7); c.fillStyle = 'rgba(243,235,219,0.35)'; c.fill();
  // caller: a generic silhouette in a circle
  const ax = px + pw / 2, ay = py + 125, ar = 46, picked = E.outCubic(P(t, tPick, 0.3));
  c.save(); c.beginPath(); c.arc(ax, ay, ar, 0, Math.PI * 2); c.fillStyle = 'rgba(243,235,219,0.12)'; c.fill(); c.clip();
  c.fillStyle = 'rgba(243,235,219,0.55)'; c.beginPath(); c.arc(ax, ay - 10, 18, 0, Math.PI * 2); c.fill();
  c.beginPath(); c.ellipse(ax, ay + 44, 34, 30, 0, Math.PI, Math.PI * 2); c.fill(); c.restore();
  if (picked > 0) { c.lineWidth = 4; c.strokeStyle = C.teal; c.globalAlpha = GA * picked; c.beginPath(); c.arc(ax, ay, ar + 8, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * picked); c.stroke(); c.globalAlpha = GA; }
  fillR(px + pw / 2 - 70, py + 196, 140, 12, 6, 'rgba(243,235,219,0.55)');
  // the answer button pulses while ringing, then the call is live: a voice waveform
  const bA = 1 - picked;
  if (bA > 0) {
    const pul = ringing ? 1 + 0.12 * Math.abs(Math.sin(t * 9)) : 1;
    c.save(); c.globalAlpha = GA * bA; c.translate(px + pw / 2, py + phh - 66); c.scale(pul + 0.6 * picked, pul + 0.6 * picked);
    c.fillStyle = '#3fbf7f'; c.beginPath(); c.arc(0, 0, 34, 0, Math.PI * 2); c.fill(); handset(0, 0, 0.9, '#fff'); c.restore();
  }
  if (picked > 0) {
    c.save(); c.globalAlpha = GA * picked; c.fillStyle = C.teal;
    for (let k = 0; k < 13; k++) { const hgt = 8 + 40 * Math.abs(noise1(t * 7 + k * 0.9, k)) * picked; rrect(px + 36 + k * 15, py + 268 - hgt / 2, 8, hgt, 4); c.fill(); }
    c.restore();
  }
  c.restore();
  // the chat panel, a speech bubble shape, slides in on "chats"
  if (chIn <= 0) return;
  const cx0 = BX + 300, cw = BWD - 300, cy0 = 540, ch = 380, off = (1 - chIn) * 420;
  c.save(); c.globalAlpha = GA * cl(chIn * 2); c.translate(off, 0);
  rrect(cx0, cy0, cw, ch, 30); c.fillStyle = 'rgba(8,16,34,0.85)'; c.fill(); c.lineWidth = 3; c.strokeStyle = C.cream; c.stroke();
  c.beginPath(); c.moveTo(cx0 + 50, cy0 + ch - 2); c.lineTo(cx0 + 26, cy0 + ch + 34); c.lineTo(cx0 + 96, cy0 + ch - 2); c.closePath(); c.fillStyle = 'rgba(8,16,34,0.85)'; c.fill();
  c.beginPath(); c.moveTo(cx0 + 50, cy0 + ch); c.lineTo(cx0 + 26, cy0 + ch + 34); c.lineTo(cx0 + 96, cy0 + ch); c.stroke();
  // header: a small chat bubble glyph
  c.fillStyle = C.blueL; rrect(cx0 + 24, cy0 + 22, 46, 32, 12); c.fill(); c.beginPath(); c.moveTo(cx0 + 32, cy0 + 50); c.lineTo(cx0 + 28, cy0 + 64); c.lineTo(cx0 + 46, cy0 + 52); c.fill();
  c.fillStyle = 'rgba(243,235,219,0.5)'; rrect(cx0 + 86, cy0 + 32, 140, 11, 5.5); c.fill();
  c.fillStyle = 'rgba(243,235,219,0.2)'; c.fillRect(cx0 + 3, cy0 + 76, cw - 6, 2);
  c.restore();
  // bubbles: a question arrives, typing dots, the reply lands; a second question, answered again
  const bub = (tm, rep, y, w) => {
    const q = E.outBack(P(t, tm, 0.24), 1.6); if (q <= 0) return;
    const x = rep ? cx0 + cw - 22 - w : cx0 + 22;
    c.save(); c.globalAlpha = GA * cl(q * 3); c.translate(off, 0); c.translate(rep ? x + w : x, y + 26); c.scale(q, q); c.translate(-(rep ? x + w : x), -(y + 26));
    rrect(x, y, w, 52, 24); c.fillStyle = rep ? C.blue : 'rgba(243,235,219,0.16)'; c.fill();
    c.fillStyle = rep ? 'rgba(255,255,255,0.85)' : 'rgba(243,235,219,0.55)';
    rrect(x + 18, y + 15, w - 46, 8, 4); c.fill(); rrect(x + 18, y + 30, w - 80, 7, 3.5); c.fill();
    c.restore();
  };
  bub(tCh - 0.22, 0, cy0 + 96, 230);
  const dots = P(t, tCh - 0.02, 0.01) * (1 - P(t, tCh + 0.26, 0.01));
  if (dots > 0) { c.save(); c.globalAlpha = GA; c.translate(off, 0); rrect(cx0 + cw - 112, cy0 + 166, 90, 46, 23); c.fillStyle = C.blue; c.fill(); c.fillStyle = '#fff'; for (let k = 0; k < 3; k++) { c.globalAlpha = GA * (0.4 + 0.6 * Math.abs(Math.sin(t * 9 - k * 0.8))); c.beginPath(); c.arc(cx0 + cw - 86 + k * 19, cy0 + 189, 5, 0, Math.PI * 2); c.fill(); } c.restore(); }
  bub(tCh + 0.26, 1, cy0 + 164, 250);
  bub(tCh + 0.5, 0, cy0 + 232, 200);
  bub(tCh + 0.72, 1, cy0 + 300, 220);
}
// and books the job: a calendar, a day and a time slot are picked, the Booked stamp lands on "job,"
function calendarCard(t, tBk, tJ) {
  const pf = E.inOutCubic(P(t, tBk - 0.3, 0.4));
  panel(BX, BY, BWD, BH, 26, pf);
  if (pf <= 0) return;
  // header: a calendar glyph with its rings, a month bar (no words)
  c.save(); c.globalAlpha = GA * pf;
  rrect(BX + 28, BY + 30, 44, 40, 7); c.lineWidth = 3; c.strokeStyle = C.cream; c.stroke(); c.fillStyle = C.amber; c.fillRect(BX + 29, BY + 31, 42, 11);
  c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); c.moveTo(BX + 40, BY + 24); c.lineTo(BX + 40, BY + 36); c.moveTo(BX + 60, BY + 24); c.lineTo(BX + 60, BY + 36); c.stroke();
  c.fillStyle = 'rgba(243,235,219,0.55)'; rrect(BX + 90, BY + 42, 160, 12, 6); c.fill();
  c.fillStyle = 'rgba(243,235,219,0.2)'; c.fillRect(BX + 3, BY + 88, BWD - 6, 2);
  c.restore();
  // the month grid; the chosen day pops amber on "books"
  const pick = E.outBack(P(t, tBk - 0.02, 0.28), 2);
  for (let r = 0; r < 4; r++) for (let k = 0; k < 7; k++) {
    const a = E.outCubic(P(t, tBk - 0.28 + (r * 7 + k) * 0.008, 0.25)); if (a <= 0) continue;
    const x = BX + 28 + k * 54, y = BY + 112 + r * 64, chosen = r === 2 && k === 4;
    fillR(x, y, 44, 50, 9, 'rgba(243,235,219,0.08)', a);
    if (chosen && pick > 0) { c.save(); c.globalAlpha = GA; c.translate(x + 22, y + 25); c.scale(pick, pick); rrect(-22, -25, 44, 50, 9); c.fillStyle = C.amber; c.fill(); c.restore(); }
  }
  // three time slots; the middle one fills on "books", then the stamp
  for (let i = 0; i < 3; i++) {
    const a = E.outCubic(P(t, tBk - 0.2 + i * 0.05, 0.3)); if (a <= 0) continue;
    const x = BX + 428, y = BY + 112 + i * 84, sel = i === 1;
    const f = sel ? E.outCubic(P(t, tBk + 0.12, 0.3)) : 0;
    c.save(); c.globalAlpha = GA * a; rrect(x, y, 236, 62, 14); c.lineWidth = 2.5; c.strokeStyle = sel && f > 0 ? C.amber : 'rgba(243,235,219,0.45)'; c.stroke();
    if (f > 0) { c.save(); c.clip(); c.fillStyle = 'rgba(255,176,58,0.3)'; c.fillRect(x, y, 236 * f, 62); c.restore(); }
    icon('clock', x + 32, y + 31, 1); c.fillStyle = 'rgba(243,235,219,0.5)'; rrect(x + 58, y + 26, 120, 10, 5); c.fill();
    c.restore();
  }
  const qs = P(t, tJ + 0.04, 0.2);
  if (qs > 0) {
    const sx = BX + 546, sy = BY + 238, s = lerp(1.9, 1, E.outQuart(qs));
    c.save(); c.globalAlpha = GA * cl(qs * 4); c.translate(sx, sy); c.rotate(-0.16); c.scale(s, s);
    rrect(-108, -42, 216, 84, 12); c.fillStyle = 'rgba(8,16,34,0.9)'; c.fill(); c.lineWidth = 5; c.strokeStyle = C.amber; c.stroke();
    rrect(-98, -32, 196, 64, 8); c.lineWidth = 2; c.stroke();
    c.font = '700 46px Inst'; c.letterSpacing = '2px'; c.fillStyle = C.amber; c.textAlign = 'center'; c.fillText('Booked', 0, 16);
    c.globalCompositeOperation = 'source-atop'; c.fillStyle = 'rgb(8,16,34)'; const r = rng(91);
    for (let i = 0; i < 140; i++) { c.globalAlpha = 0.5 * r(); c.fillRect(-110 + r() * 220, -44 + r() * 88, 1 + r() * 3, 1 + r() * 3); }
    c.restore();
  }
}
function beat6(t) {
  const b = BW[6];
  const tLet = b('let').t;
  const tNight = b('night').t, tB = b('busier.ca').t;
  const tClear = Math.min(tNight + 0.2, tB - 0.5);
  // Your one thing is the work.
  const wOut = E.inCubic(P(t, tLet - 0.12, 0.32));
  group(CX, 600, 1 - 0.1 * wOut, 0, -260 * wOut, 0, 1 - wOut, () => {
    const lab = { f: 'I', wt: 600, size: 50, ls: 0.3, color: C.creamD };
    line([{ s: up(b('your').s), t: b('your').t, o: lab }], CX, 520, 'center', t);
    line([{ s: up(b('one').s), t: b('one').t, o: { f: 'B', size: 210, color: C.cream } }, { s: up(b('thing').s), t: b('thing').t, o: { f: 'B', size: 210, color: C.cream } }], CX, 720, 'center', t, { gap: 0.36 });
    const sm = { f: 'P', size: 92, color: C.creamD };
    line([{ s: b('is').s, t: b('is').t, o: sm }, { s: b('the').s, t: b('the').t, o: sm }], CX, 845, 'center', t);
    const oW = { f: 'B', size: 440, color: C.cream }; const sW = bare(up(b('work').s)); oW.size = fit(sW + '.', oW, 712);
    const q = P(t, b('work').t - ANT, 0.26);
    if (q > 0) {
      const sc = lerp(1.3, 1, E.outQuart(q)), wW = mw(sW + '.', oW), wS = mw(sW, oW);
      dt(sW, { ...oW, x: CX - wW / 2, y: 1190, align: 'left', alpha: cl(q * 4), sc });
      dt('.', { ...oW, color: C.amber, x: CX - wW / 2 + wS * sc, y: 1190, align: 'left', alpha: cl(q * 4), sc });
    }
  });
  if (t < tLet - ANT) return;
  const tOne = b('one', 1).t, tSys = b('system').t, tBuilds = b('builds').t, tWeb = b('website').t;
  const tSets = b('sets').t, tGoo = b('google').t, tProf = b('profile').t;
  const tAns = b('answers').t, tCalls = b('calls').t, tChats = b('chats').t;
  const tBooks = b('books').t, tJob = b('job').t;
  // carousel cuts between the features: each lands just before its verb is spoken
  const T0 = tBuilds - 0.1, T1 = tSets - 0.12, T2 = tAns - 0.12, T3 = tBooks - 0.12;
  const slide = (tIn, tOut) => 760 * (1 - E.inOutCubic(P(t, tIn - 0.18, 0.36))) - (tOut ? 760 * E.inOutCubic(P(t, tOut - 0.18, 0.36)) : 0);
  const on = (tIn, tOut) => t >= tIn - 0.2 && (!tOut || t < tOut + 0.2);
  const clr = E.inCubic(P(t, tClear, 0.3));
  group(CX, 820, 1 - 0.14 * clr, 0, 40 * clr, 0, 1 - clr, () => {
    // header: Let Busier handle the rest: holds the middle, then gives way to ONE SYSTEM
    const hUp = E.inOutCubic(P(t, tOne - 0.5, 0.36));
    const hOut = E.inCubic(P(t, tOne - 0.14, 0.2));
    group(CX, 410, lerp(1.12, 1, hUp), 0, lerp(360, 0, hUp) - 120 * hOut, 0, 1 - hOut, () => {
      const h = { f: 'I', wt: 600, size: 50, color: C.cream };
      line(['let', 'busier', 'handle', 'the', 'rest'].map((k) => ({ s: b(k, k === 'the' ? 1 : 0).s, t: b(k, k === 'the' ? 1 : 0).t, o: k === 'busier' ? { ...h, color: C.blueL } : h })), CX, 410, 'center', t, { gap: 0.28 });
    });
    // ONE SYSTEM that: big in the middle, rises to head the page as the first feature arrives; DAY and NIGHT. takes its place
    const sUp = E.inOutCubic(P(t, T0 - 0.22, 0.36)), sOut = E.inCubic(P(t, b('day').t - 0.2, 0.26));
    group(CX, 440, lerp(1, 0.42, sUp), 0, lerp(300, 0, sUp) - 120 * sOut, 0, 1 - sOut, () => {
      const oS = { f: 'B', size: 250, color: C.cream };
      oS.size = fit(up(b('one', 1).s) + ' ' + up(b('system').s), oS, 690);
      line([{ s: up(b('one', 1).s), t: tOne, o: { ...oS, color: C.amber } }, { s: up(b('system').s), t: tSys, o: oS }], CX, 520, 'center', t, { gap: 0.32 });
    });
    if (t >= b('day').t - ANT) {
      line([{ s: up(b('day').s), t: b('day').t, o: { f: 'B', size: 150, color: C.amber } }, { s: b('and', 2).s, t: b('and', 2).t, o: { f: 'P', size: 76, color: C.creamD } }, { s: up(b('night').s), t: b('night').t, o: { f: 'B', size: 150, color: C.cream } }], CX, 445, 'center', t, { gap: 0.3 });
    }
    // 1. builds your WEBSITE,
    if (on(T0, T1)) group(CX, 800, 1, slide(T0, T1), 0, 0, 1, () => {
      featureWords(t, [['builds'], ['your', 1]], [[up(b('website').s), tWeb, C.amber]]);
      websiteCard(t, tBuilds, tWeb);
    });
    // 2. sets up your GOOGLE PROFILE,
    if (on(T1, T2)) group(CX, 800, 1, slide(T1, T2), 0, 0, 1, () => {
      featureWords(t, [['sets'], ['up'], ['your', 2]], [[up(b('google').s), tGoo, C.cream], [up(b('profile').s), tProf, C.amber]]);
      profileCard(t, tSets, tGoo, tProf);
    });
    // 3. answers your CALLS and CHATS,
    if (on(T2, T3)) group(CX, 800, 1, slide(T2, T3), 0, 0, 1, () => {
      featureWords(t, [['answers'], ['your', 3]], [[up(b('calls').s), tCalls, C.amber], [b('and').s, b('and').t, null], [up(b('chats').s), tChats, C.cream]]);
      callsAndChats(t, tAns, tCalls, tChats);
    });
    // 4. and BOOKS the job,
    if (on(T3)) group(CX, 800, 1, slide(T3), 0, 0, 1, () => {
      featureWords(t, [['and', 1]], [[up(b('books').s), tBooks, C.amber], [b('the', 2).s, b('the', 2).t, null], [up(b('job').s), tJob, C.cream]]);
      calendarCard(t, tBooks, tJob);
    });
  });
  // the lockup
  if (t >= tB - 0.5) lockup(t, tB);
}

// ------------------------------------------------------------------ hits
(() => {
  const b0 = BW[0], b1 = BW[1], b2 = BW[2], b4 = BW[4], b5 = BW[5], b6 = BW[6];
  hit(b0('did').t, 0.55); hit(b0('too').t, 0.45); hit(b0('much').t, 0.85);
  hit(b1('burbn').t, 0.4); ['check-ins', 'plans', 'points', 'photos'].forEach((k) => hit(b1(k).t, 0.3));
  ['five', 'hundred', 'thousand'].forEach((k) => hit(b1(k).t, 0.25));
  hit(b2('cluttered').t, 0.45); hit(b2('cut').t, 0.4);
  hit(b2("that's").t, 0.9); hit(b2('it', 1).t, 1.0);
  hit(Math.max(b4('users').t + 0.45, b4('ten').t + 1.1) - 0.2, 0.5);
  hit(Math.max(b4('late').t + 0.3, b4('one').t + 1.05) - 0.2, 0.9);
  hit(b5('one').t, 0.6); hit(b5('friends').t, 0.35);
  hit(b6('work').t, 0.6); hit(b6('website').t, 0.25); hit(b6('profile').t, 0.25); hit(b6('calls').t + 0.12, 0.3);
  hit(b6('chats').t, 0.2); hit(b6('job').t + 0.12, 0.55); hit(b6('busier.ca').t, 0.3);
})();

// ------------------------------------------------------------------ frame
const BEATS = [beat0, beat1, beat2, beat3, beat4, beat5, beat6];
function cameraExtra(t, i) {
  // beat-specific camera: the push in to "iPhone only.", the breath around the three words
  if (i === 3) { const b = BW[3], p = E.inOutCubic(P(t, b('iphone').t - 0.2, 1.1)); return { px: CX, py: 1205, sc: 1 + 0.3 * p, ty: -190 * p }; }
  if (i === 2) { const b = BW[2], p = E.inOutSine(P(t, b('photos').t - 0.3, 2.6)); return { px: CX, py: 900, sc: 1 - 0.07 * p, ty: 0 }; }
  if (i === 6) { const tB = BW[6]('busier.ca').t, p = E.inOutCubic(P(t, tB - 0.6, 1.0)); return { px: CX, py: 820, sc: 1 - 0.03 * p, ty: 0 }; }
  return null;
}
function render(frame) {
  const t = frame / FPS;
  const cam = cameraFor(t), i = beatAt(t);
  background(t, cam);
  c.setTransform(S, 0, 0, S, OX, OY);
  c.globalAlpha = 1; GA = 1;
  const ex = cameraExtra(t, i);
  const px = ex ? ex.px : CX, py = ex ? ex.py : 800;
  c.translate(px + cam.x + (ex ? ex.tx || 0 : 0), py + cam.y + (ex ? ex.ty || 0 : 0));
  c.rotate(cam.rot); c.scale(cam.sc * (ex ? ex.sc : 1), cam.sc * (ex ? ex.sc : 1)); c.translate(-px, -py);
  BEATS[i](t);
  // composite: whip frames get a directional smear
  octx.setTransform(1, 0, 0, 1, 0, 0); octx.globalCompositeOperation = 'source-over'; octx.globalAlpha = 1;
  const [wx, wy] = whip(t), [qx, qy] = whip(t - 1 / FPS);
  const vx = (wx - qx) * S, vy = (wy - qy) * S, sp = Math.hypot(vx, vy);
  if (sp > 6) {
    const n = 14, len = Math.min(sp * 0.9, 340 * S);
    octx.fillStyle = '#000'; octx.fillRect(0, 0, W, H);
    for (let k = 0; k < n; k++) { const f = (k / (n - 1) - 0.5) * len / sp; octx.globalAlpha = 1 / (k + 1); octx.drawImage(F, -vx * f, -vy * f); }
    octx.globalAlpha = 1;
  } else octx.drawImage(F, 0, 0);
  finish(t, frame);
}

window.KF = { width: W, height: H, fps: FPS, duration: DUR, canvas: out, render: async (i) => render(i) };
window.KF_READY = true;
