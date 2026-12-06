// main.js: "Out of the trunk" (Nike, Blue Ribbon Sports, 1964) as a pixel game. 180x320 indexed buffer, lit, scaled 6x.
// Engine and dialogue helpers copied from stories/shopify/video; the levels are new: title screen at the track, player select (1964),
// handshake in the Portland rain, name entry (Blue Ribbon Sports), the dock (Japan), pseudo-3D road to the track meets, selling from
// the trunk at a cross country race, the first-year tally ($8,000), the evolution into Nike, a top-down lesson map, the Busier phone.
// Every action is keyed to a word of ../timeline.json (looked up by text and beat), so a re-voice re-times the film.
import { W, H, R, S, main, lay, clamp, lerp, hash, hash2, bay, bay2, sm, ease, seg, kf, px, get, shade, rect, line, ell, shEll, box, fillPoly, limb,
  withEm, beginLayer, endLayer, sprite, resolve, initFont, text, textW, wrap, rgbOf, ui, uiBuf, resolveUI, zoom2 } from './engine.js';
import { person, KNIGHT, COACH, RUNNERS, TRADE, shoe, shoebox, carSide, carRear, van, miniRunner, fir, rain, rosette, coin, sparkle, sparkleRing, heart,
  uiBox, skyGrad, stars } from './sprites.js';

const q = new URLSearchParams(location.search);
const OW = +(q.get('w') || 1080), OH = +(q.get('h') || 1920);
const canvas = document.createElement('canvas'); canvas.width = OW; canvas.height = OH; document.body.appendChild(canvas);
const ctx = canvas.getContext('2d');
const sc = document.createElement('canvas'); sc.width = W; sc.height = H; const sctx = sc.getContext('2d');
const imgA = sctx.createImageData(W, H), imgB = sctx.createImageData(W, H);
const TAU = Math.PI * 2, ANT = 0.07; // typing and actions lead their word by about 2 frames

// ------------------------------------------------------------------ fonts and timeline
const NM = '/harness/node_modules/@fontsource/';
const FONTS = [
  ['PS2P', NM + 'press-start-2p/files/press-start-2p-latin-400-normal.woff2', {}],
  ['Inst', '/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2', { weight: '400 700' }],
];
await Promise.all(FONTS.map(async ([fam, url, d]) => { const f = new FontFace(fam, `url(${url})`, d); await f.load(); document.fonts.add(f); }));
initFont('PS2P');
const TL = await (await fetch(q.get('tl') || '../timeline.json')).json(); // ?tl= only for local tests
const DUR = TL.duration;

const norm = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');
function word(txt, beat, n = 0) {
  const m = TL.words.filter((w) => w.beat === beat && norm(w.w) === norm(txt));
  if (!m[n]) throw new Error(`word not found: ${txt} in beat ${beat}`);
  return m[n];
}
const K = { b: TL.beats.map((b) => b.start), be: TL.beats.map((b) => b.end) };
const keyList = {
  0: ['nike', 'man', 'selling', 'running', 'shoes', 'trunk', 'car'],
  1: ['1964', 'phil', 'knight', 'and', 'old', 'track', 'coach', 'bill', 'bowerman', 'shook', 'hands', 'partnership', 'portland', 'oregon'],
  2: ['they', 'called', 'blue', 'ribbon', 'sports', 'and', 'sold', 'running', 'shoes', 'made', 'japan'],
  3: ['knight', 'went', 'customers', 'he', 'drove', 'plymouth', 'valiant', 'track', 'meets', 'and', 'cross', 'country', 'races', 'sold', 'from', 'trunk'],
  4: ['first', 'year', 'brought', 'about', '8000', 'blue', 'ribbon', 'sports', 'later', 'became', 'nike'],
  5: ['lesson', 'wait', 'customers', 'find', 'you', 'go', 'where', 'already', 'looking'],
  6: ['today', 'track', 'meet', 'phone', 'search', 'busier', 'puts', 'there', 'fast', 'website', 'google', 'profile', 'completed', 'review', 'requests', 'then', 'answers', 'every', 'customer', 'books', 'job', 'day', 'night', 'busierca'],
};
// every key is a word of the narration: a missing word stops the page loudly (KF_READY never turns true)
try { for (const b in keyList) for (const k of keyList[b]) { const w = word(k, +b); K[k + b] = w.start; K[k + b + 'e'] = w.end; } K.and3b = word('and', 3, 1).start; K.and6b = word('and', 6, 1).start; }
catch (e) { console.error('[nike] TIMELINE KEY MISSING: ' + e.message); document.title = 'TIMELINE ERROR ' + e.message; throw e; }

// dialogue built from the narration's own words: each character types inside its word's time
function subwords(beat, a, b) {
  const ws = TL.words.filter((w) => w.beat === beat); let occ = 0; if (Array.isArray(a)) { occ = a[1]; a = a[0]; }
  let i0 = -1; for (let i = 0, c = 0; i < ws.length; i++) if (norm(ws[i].w) === norm(a)) { if (c === occ) { i0 = i; break; } c++; } const i1 = ws.findIndex((w, i) => i >= i0 && norm(w.w) === norm(b));
  if (i0 < 0 || i1 < 0) throw new Error(`dialog range ${a}..${b} not in beat ${beat}`);
  const out = [];
  for (const w of ws.slice(i0, i1 + 1)) { const parts = w.w.split(' '), n = parts.reduce((s, p) => s + p.length, 0), d = w.end - w.start; let acc = 0; for (const p of parts) { out.push({ s: p, t0: w.start + (d * acc) / n, t1: w.start + (d * (acc + p.length)) / n }); acc += p.length; } }
  return out;
}
function dialog(beat, a, b, width = 15, o = {}) {
  const sw = subwords(beat, a, b); if (o.upper) sw.forEach((w) => (w.s = w.s.toUpperCase())); if (o.strip) sw.forEach((w) => (w.s = w.s.replace(/[.,:]+$/, '')));
  const lines = wrap(sw.map((x) => x.s).join(' '), width); let k = 0;
  const times = lines.map((ln) => { const ts = []; const parts = ln.split(' ');
    parts.forEach((p, pi) => { const w = sw[k]; const pre = k < (o.pre || 0); const dur = Math.min(w.t1 - w.t0, 0.42) * 0.85; for (let c = 0; c < p.length; c++) ts.push(pre ? -9 : w.t0 - ANT + (dur * c) / p.length); k++; if (pi < parts.length - 1) ts.push(k < (o.pre || 0) ? -9 : sw[k].t0 - ANT); });
    return ts; });
  return { lines, times, t0: sw[0].t0 - ANT, t1: sw[sw.length - 1].t1 };
}
const shown = (d, t) => d.times.map((ts) => ts.filter((x) => x <= t).length);
function drawLines(d, x, y, t, o = {}) {
  const n = shown(d, t), lh = o.lh || 10;
  d.lines.forEach((ln, i) => { if (n[i] > 0) { const s = ln.slice(0, n[i]); const xx = o.center ? Math.round(o.center - textW(ln, o.sc || 1) / 2) : x; text(s, xx, y + i * lh, { r: (o.col && o.col(i)) ?? R.PAPER, l: o.lf ? o.lf(i) : (o.l ?? 4), sh: [R.INK, 0], sc: o.sc, sy: o.sy, grad: o.grad }); } });
  // caret while typing
  const tot = d.times.flat(), cnt = tot.filter((x) => x <= t).length;
  if (cnt > 0 && cnt < tot.length && Math.floor(t * 8) % 2 === 0) { let li = 0, acc = 0; while (li < d.lines.length - 1 && acc + d.lines[li].length < cnt) { acc += d.lines[li].length; li++; } const xx = (o.center ? Math.round(o.center - textW(d.lines[li]) / 2) : x) + (cnt - acc) * 8; withEm(() => rect(xx, y + li * lh + 6, 6, 1, R.AMB, 4)); }
  return cnt >= tot.length;
}
// a dialogue window that opens with a quick vertical grow and types its lines
function page(d, t, n) {
  // RPG paging: show n lines at a time, flip when the first character of the next page is due
  if (!n || d.lines.length <= n) return d;
  let p = 0; for (let k = n; k < d.lines.length; k += n) if (d.times[k][0] <= t) p = k / n;
  return { lines: d.lines.slice(p * n, p * n + n), times: d.times.slice(p * n, p * n + n), t0: d.t0, t1: d.t1, last: (p + 1) * n >= d.lines.length };
}
function dbox(d, t, y, o = {}) { ui(() => dbox_(d, t, y, o)); }
function dbox_(d, t, y, o = {}) {
  if (o.page) d = page(d, t, o.page);
  const open = seg(t, d.t0 - 0.12, d.t0 + 0.02, ease.o), lh = o.lh || 10, h = d.lines.length * lh + 9;
  const x = o.x ?? 14, w = o.w ?? 132; if (open <= 0) return;
  if (o.close !== undefined && t > o.close) { const c = 1 - seg(t, o.close, o.close + 0.1); if (c <= 0) return; uiBox(x, y + h / 2 - (h * c) / 2, w, Math.max(5, Math.round(h * c))); return; }
  const hh = Math.max(5, Math.round(h * open)); uiBox(x, y + Math.round(h / 2 - hh / 2), w, hh, { r: o.r });
  if (open >= 1) { const done = drawLines(d, (o.tx ?? 20), y + 5, t, o); if ((done || (d.last === false && done)) && o.prompt !== false && Math.floor(t * 3) % 2 === 0) withEm(() => { const ax = x + w - 10, ay = y + h - 7; for (let j = 0; j < 3; j++) for (let i = j; i < 5 - j; i++) px(ax + i, ay + j, R.AMB, 3); }); }
}


// ------------------------------------------------------------------ words on screen (all from the timeline, spelled as script.json shows them)
const D = {
  nike0: dialog(0, 'Nike', 'Nike', 15, { upper: true, pre: 1 }),
  title: dialog(0, 'out', 'trunk', 15, { upper: true, pre: 9 }),
  y1964: dialog(1, '1964,', '1964,', 15, { strip: true }),
  phil: dialog(1, 'Phil', 'Phil', 15, { upper: true }), knight: dialog(1, 'Knight', 'Knight', 15, { upper: true }),
  coach: dialog(1, 'coach,', 'coach,', 15, { upper: true, strip: true }),
  bill: dialog(1, 'Bill', 'Bill', 15, { upper: true }), bow: dialog(1, 'Bowerman,', 'Bowerman,', 15, { upper: true, strip: true }),
  part: dialog(1, 'partnership', 'partnership', 15, { upper: true }),
  port: dialog(1, 'Portland,', 'Oregon.', 9, { upper: true, strip: true }),
  brs: dialog(2, 'Blue', 'Sports,', 6, { upper: true, strip: true }),
  japan: dialog(2, 'Japan.', 'Japan.', 15, { upper: true, strip: true }),
  went: dialog(3, 'Knight', 'customers.', 15),
  plym: dialog(3, 'Plymouth', 'Valiant', 8, { upper: true }),
  meets: dialog(3, 'track', 'meets', 6, { upper: true }),
  cross: dialog(3, 'cross', 'country', 15, { upper: true }),
  year: dialog(4, 'first', 'year,', 15, { upper: true, strip: true }),
  about: dialog(4, 'about', 'about', 15, { upper: true }),
  money: dialog(4, '$8,000.', '$8,000.', 15, { strip: true }),
  brs4: dialog(4, 'Blue', 'Sports', 11, { upper: true }),
  nike4: dialog(4, 'Nike.', 'Nike.', 15, { upper: true, strip: true }),
  lessonH: dialog(5, 'The', 'lesson:', 15, { upper: true }),
  les1: dialog(5, 'do', 'you.', 15), les2: dialog(5, 'Go', 'looking.', 15),
};
const fullText = (d) => d.lines.join(' ');

// ------------------------------------------------------------------ scene plan: cuts on beat starts and on words
const CUT = {
  select: K.b[1], shake: K.shook1 - 0.1, name: K.b[2], ship: K.and2 - 0.04, road: K.b[3], meet: K.and3 - 0.08,
  tally: K.b[4], evolve: K.blue4 - 0.08, lesson: K.b[5], busier: K.b[6], lock: K.busierca6 - 0.1,
};
const PLAN = [['hook', 0], ['select', CUT.select], ['shake', CUT.shake], ['name', CUT.name], ['ship', CUT.ship], ['road', CUT.road], ['meet', CUT.meet], ['tally', CUT.tally], ['evolve', CUT.evolve], ['lesson', CUT.lesson], ['busier', CUT.busier]];
const TRANS = { select: 'pix', shake: 'shutter', name: 'pix', ship: 'stairs', road: 'shutter', meet: 'stairs', tally: 'pix', evolve: 'flash', lesson: 'pix', busier: 'stairs' };
const TW = 0.24;
function sceneAt(t) { let s = PLAN[0][0]; for (const [n, c] of PLAN) if (t >= c) s = n; return s; }
const step12 = (t) => Math.floor(t * 12) / 12; // characters animate on twos

// ------------------------------------------------------------------ shared bits
function skyClouds(t, y0, y1, r, l, seed, sp = 2) { // long flat strata clouds drifting
  for (let k = 0; k < 7; k++) { const y = y0 + Math.floor(hash(k * 5 + seed) * (y1 - y0)), w = 30 + Math.floor(hash(k * 9 + seed) * 50), x = ((hash(k * 3 + seed) * 260 + t * sp * (0.6 + hash(k) * 0.6)) % 260) - 50;
    for (let i = 0; i < w; i++) { const e = Math.min(i, w - i); px(x + i, y, r, l); if (e > 6) px(x + i + 2, y - 1, r, l - (bay(i, y) < 0.5 ? 1 : 0)); if (e > 12 && bay(i, k) < 0.6) px(x + i + 4, y + 1, r, l - 1); } }
}
function grassField(y0, y1, lvl, seed, camX = 0) {
  for (let y = y0; y < y1; y++) for (let x = 0; x < W; x++) { const wx = x + Math.floor(camX), n = hash2(Math.floor(wx / 2) + seed, Math.floor(y / 2)); let l = lvl + (n > 0.86 ? 1 : n < 0.1 ? -1 : 0) + (bay(wx, y) < (y - y0) / (y1 - y0) * 0.4 ? -1 : 0); px(x, y, R.GRASS, clamp(l, 0, 4)); }
  for (let k = 0; k < 40; k++) { const x = ((hash(k * 11 + seed) * 200 - camX) % 200 + 200) % 200 - 10, y = y0 + 3 + hash(k * 7 + seed) * (y1 - y0 - 3); px(x, y, R.GRASS, 4); px(x + 1, y - 1, R.GRASS, 4); px(x - 1, y - 1, R.GRASS, 3); }
}
function miniShoe(x, y, l = 3) { withEm(() => { rect(x + 1, y, 3, 1, R.CREAM, l + 1); rect(x, y + 1, 6, 1, R.CREAM, l); rect(x, y + 2, 6, 1, R.RED, 3); }); }
function silhouette(L, r = R.INK, l = 1) { const v = (r * 8 + l + 1); for (let i = 0; i < W * H; i++) if (L[i]) L[i] = v; }
function floorGrid(t, y0, r, sp = 6, l0 = 1) { // arcade floor: a perspective grid scrolling toward the camera
  for (let y = y0; y < H; y++) { const d = y - y0 + 6, z = 260 / d, hl = Math.abs(((z + t * sp) % 8 + 8) % 8) < Math.min(0.9, 0.3 + d * 0.004);
    for (let x = 0; x < W; x++) { const vx = ((x - 80) * 30 / d % 10 + 10) % 10, vl = vx < 0.4 + d * 0.01; px(x, y, r, hl || vl ? clamp(l0 + 2, 0, 4) : clamp(l0 - (bay(x, y) < 0.3 ? 1 : 0) + (d > 70 && bay(x, y) < 0.4 ? 1 : 0), 0, 4)); } }
  for (let x = 0; x < W; x++) px(x, y0, r, 4);
}
function longShadow(x0, x1, y, len) { for (let j = 0; j < 4; j++) for (let x = x0; x < x1 + len - j * 6; x++) if (bay(x, y + j) < 0.75) shade(x, y + j, -1); }
const pop = (t, t0, d = 0.2) => ease.back(clamp((t - t0) / d));

// ------------------------------------------------------------------ HUD: 1P, 2P after the handshake, the shoe stock, a coin (no numbers)
const SALES = [K.sold3, K.from3, K.trunk3];
function hud(t, sc) {
  S.cx = 0; S.cy = 0;
  if (t >= CUT.lock || !['shake', 'ship', 'road', 'meet', 'busier'].includes(sc)) return;
  text('1P', 22, 40, { r: R.AMB, l: 3, sh: [R.INK, 0], ol: [R.INK, 0] });
  if (sc !== 'busier') {
    const p2 = sc === 'shake' ? pop(t, K.hands1, 0.25) : 1;
    if (p2 > 0) text('2P', 44, 40 - Math.round((1 - Math.min(1, p2)) * 6), { r: R.CAR, l: 4, sh: [R.INK, 0], ol: [R.INK, 0] });
    // the shoe stock: three pairs, one goes with every sale
    for (let i = 0; i < 3; i++) { const gone = t > SALES[i] + 0.05; if (gone) { const a = t - SALES[i] - 0.05; if (a < 0.3) sparkle(99 + i * 9, 42, a / 0.3, R.PAPER); continue; } miniShoe(96 + i * 9, 40); }
  }
  // the coin: flashes when a sale or a booking lands
  const ev = sc === 'busier' ? [K.books6 + 0.5, K.night6 + 0.6] : SALES.map((s) => s + 0.6);
  let fl = 0; for (const e of ev) if (t > e && t < e + 0.35) fl = 1;
  coin(131, 43, t, fl ? 4 : 3); if (fl) sparkleRing(131, 43, t, 7, 1, 4);
}

// ------------------------------------------------------------------ 0. HOOK: the title screen. A man sells running shoes out of the trunk of his car at a track
function sceneHook(t) {
  const camX = kf(t, [[0, 0], [CUT.select, 7]]);
  S.cx = 0; S.cy = 0;
  skyGrad(0, 168, R.SUN, 0.7, 4.5);
  skyClouds(t, 22, 120, R.SUN, 4, 3, 3);
  // low sun with a shimmering halo
  const sx = 36 - camX * 0.1, sy = 134;
  withEm(() => { for (let j = -20; j <= 20; j++) for (let i = -20; i <= 20; i++) { const d = Math.hypot(i, j); if (d < 10) px(sx + i, sy + j, R.AMB, d < 7 ? 4 : 3); else if (d < 20 && bay(i + Math.floor(t * 8), j) < (20 - d) / 22) px(sx + i, sy + j, R.SUN, 4); } });
  // far ridge and a fir line (parallax)
  S.cx = camX * 0.2;
  for (let x = -10; x < 200; x++) { const top = 146 + Math.round(Math.sin(x * 0.04 + 1) * 5 + Math.sin(x * 0.13) * 2); for (let y = top; y < 170; y++) px(x, y, R.SUN, y < top + 1 ? 2 : 1); }
  S.cx = camX * 0.4;
  for (let k = 0; k < 30; k++) fir(k * 7 + Math.floor(hash(k * 3) * 5) - 6, 164, 8 + Math.floor(hash(k * 7) * 9), 0, R.PINE);
  // bleachers with a bobbing crowd on the right
  S.cx = camX * 0.6;
  for (let r = 0; r < 4; r++) { const y = 150 + r * 5; box(96 + r * 0 - r * 3, y, 96, 3, R.WOOD, 2); for (let k = 0; k < 20; k++) { const x = 100 - r * 3 + k * 4 + Math.floor(hash(k * 7 + r) * 2), cr = [R.RED, R.BLUE, R.YEL, R.PAPER, R.CAR, R.ROSE][Math.floor(hash(k * 13 + r * 5) * 6)]; const bob = Math.floor(t * 4 + hash(k + r * 9) * 4) % 4 === 0 ? -1 : 0; rect(x, y - 3 + bob, 2, 2, cr, 2); px(x, y - 4 + bob, R.SKA, 2); } }
  for (let x = 92; x < 200; x += 12) rect(x, 170, 1, 2, R.STEEL, 1);
  // the cinder track with lanes and runners
  S.cx = camX * 0.75;
  for (let y = 170; y < 197; y++) for (let x = -10; x < 200; x++) { const lane = (y - 170) % 6 === 5; px(x, y, lane ? R.PAPER : R.TRK, lane ? 3 : (bay(x, y) < 0.18 ? 2 : 3) - (y < 172 ? 1 : 0)); }
  for (let k = 0; k < 5; k++) { const lane = k % 4, sp = 34 + hash(k * 3) * 14, x = ((hash(k * 5) * 260 + t * sp) % 260) - 40; miniRunner(x, 175 + lane * 6, t * 2.6 + hash(k), [R.RED, R.YEL, R.PAPER, R.CAR, R.BLUE][k], 1, k % 2 ? R.SKB : R.SKA); }
  for (let x = -10; x < 200; x++) { px(x, 197, R.PAPER, 4); px(x, 198, R.STEEL, 2); }
  // grass lot
  S.cx = 0; grassField(199, 320, 2, 5, camX);
  S.cx = camX;
  for (let x = 40; x < 160; x++) for (let j = 0; j < 6; j++) if (bay(x, j) < 0.5 - j * 0.07) px(x, 203 + j, R.CREAM, 1); // gravel under the car
  // the car, trunk open, boxes of shoes
  const lights = (t > K.car0 - 0.07 && t < K.car0 + 0.18) || (t > K.car0 + 0.32 && t < K.car0 + 0.5) ? 1 : 0;
  const tq = step12(t);
  const lidBump = t > K.trunk0 - 0.07 ? Math.sin(clamp((t - K.trunk0 + 0.07) / 0.35) * Math.PI) * 0.12 : 0;
  longShadow(52, 146, 207, 26);
  sprite(lay(1), () => carSide(76, 206, 1, { lid: 0.92 + lidBump, lights }));
  // the man holds a shoe up to the camera; it pumps on "selling" and "shoes"
  const lift = Math.max(Math.sin(clamp((t - K.selling0 + 0.07) / 0.3) * Math.PI), Math.sin(clamp((t - K.shoes0 + 0.07) / 0.3) * Math.PI)) * 4;
  const hand = [72, 160 - lift];
  sprite(lay(0), () => person(Object.assign({}, KNIGHT, { x: 60, gy: 207, f: 1, look: Math.floor(tq * 12) % 47 === 0 ? 'blink' : 'open', mouth: 'smile', headDy: Math.round(Math.sin(tq * 2) * 0.5), hands: { fr: hand, b: [54, 190] },
    hold: (hx, hy) => shoe(hx - 4, hy - 6, 1) })));
  S.cx = 0;
  if (t > K.shoes0 - 0.07 && t < K.shoes0 + 0.5) sparkle(hand[0] - camX + 4, hand[1] - 8, (t - K.shoes0 + 0.07) / 0.57);
  if (t > K.trunk0 - 0.07 && t < K.trunk0 + 0.6) sparkleRing(86 - camX, 184, t, 10, 1, 4);
  // near grass tufts (depth)
  S.cx = camX * 1.3;
  for (let x = Math.floor(camX * 1.3) - 2; x < camX * 1.3 + 184; x++) { const top = 290 + Math.round(Math.sin(x * 0.07) * 4 + Math.sin(x * 0.31) * 2); for (let y = top; y < 320; y++) px(x, y, R.GRASS, y < top + 2 ? 3 : bay(x, y) < 0.3 ? 0 : 1); }
  // near the camera: the stock, stacked boxes with shoes on top, and a chalk lane line
  for (let x = Math.floor(camX * 1.3) - 2; x < camX * 1.3 + 184; x++) { px(x, 258 + Math.round(x * 0.04), R.PAPER, 3); px(x, 259 + Math.round(x * 0.04), R.PAPER, 2); }
  for (const [bx, by, bw, bh, lv] of [[96, 284, 30, 14, 2], [128, 286, 28, 12, 1], [104, 270, 26, 14, 2], [140, 274, 24, 12, 2], [118, 258, 22, 12, 3]]) { box(bx, by, bw, bh, R.AMB, lv); rect(bx, by + 3, bw, 2, R.CREAM, lv); }
  shoe(121, 251, 1); shoe(131, 251, -1, R.CAR);
  S.cx = 0;
  // the title (from the narration's own words), every letter breathing
  ui(() => {
    const nk = 'NIKE', ny = 48; withEm(() => { for (let i = 0; i < 26; i++) { px(80 - 22 - i, ny + 3, R.AMB, i < 4 ? 4 : 2); px(80 + 22 + i, ny + 3, R.AMB, i < 4 ? 4 : 2); } });
    const nPop = t > K.nike0 - 0.07 && t < K.nike0 + 0.2 ? 1 : 0;
    text(nk, 80, ny - nPop, { center: true, r: R.PAPER, l: 4, sh: [R.TRK, 1], ol: [R.INK, 0] });
    const lines = ['OUT OF', 'THE', 'TRUNK'];
    lines.forEach((ln, li) => { const x0 = Math.round(80 - textW(ln, 2) / 2), y0 = 62 + li * 20; const hop = li === 2 && t > K.trunk0 - 0.07 && t < K.trunk0 + 0.25 ? -2 : 0;
      for (let i = 0; i < ln.length; i++) { const dy = Math.round(Math.sin(t * 3.2 - (li * 6 + i) * 0.55) * 1.2) + hop; text(ln[i], x0 + i * 16, y0 + dy, { sc: 2, r: li === 2 ? R.AMB : R.YEL, l: 4, grad: true, sh: [R.TRK, 1], shd: 2, ol: [R.INK, 0] }); } });
  });
  if (fullText(D.title) !== 'OUT OF THE TRUNK') throw new Error('title words changed: ' + fullText(D.title));
  return { amb: 0.15, lights: [{ x: sx, y: sy, r: 70, k: 0.7 }, { x: 60, y: 170, r: 50, k: 0.35 }], bg: [R.SUN, 2] };
}

// ------------------------------------------------------------------ 1a. PLAYER SELECT: 1964, Phil Knight and his old track coach, Bill Bowerman
function card(y, lit, who, t, tag, lines, tagLine) {
  const on = lit > 0; uiBox(20, y, 120, 46, { r: on ? R.BLUE : R.INK, flat: !on });
  // portrait window: a lane on the cinder, the figure idles
  withEm(() => { for (let j = 0; j < 38; j++) for (let i = 0; i < 38; i++) { const lane = j > 30; px(24 + i, y + 4 + j, lane ? R.TRK : on ? R.DAY : R.WALL, lane ? ((i + j) % 9 === 0 ? 4 : 2) : on ? clamp(Math.round(1 + j / 14 + (bay(i, j) < 0.3 ? 0.5 : 0)), 0, 4) : 1); } });
  const tq = step12(t);
  beginLayer(lay(2)); person(Object.assign({}, who, { x: 43, gy: y + 41, f: 1, look: Math.floor(tq * 12 + y) % 41 === 0 ? 'blink' : on ? 'happy' : 'open', mouth: on ? 'smile' : 'flat', bob: Math.floor(tq * 2) % 2 ? -1 : 0, hands: who === COACH ? { fr: [52, y + 23] } : undefined,
    hold: who === COACH ? (hx, hy) => { withEm(() => { ell(hx + 2, hy - 1, 2, 2, R.PAPER, 4); px(hx + 2, hy - 1, R.INK, 1); px(hx + 2, hy - 4, R.STEEL, 3); }); } : undefined }));
  if (!on) silhouette(lay(2), R.INK, 2); else if (lit < 0.1) silhouette(lay(2), R.PAPER, 4);
  endLayer(lay(2));
  text(tag, 26, y + 5, { r: on ? R.AMB : R.WALL, l: on ? 4 : 2, sh: [R.INK, 0] });
  if (tagLine) drawLines(tagLine, 68, y + 6, t, { col: () => R.AMB });
  lines.forEach((d, i) => drawLines(d, 68, y + (tagLine ? 18 : 12) + i * (tagLine ? 11 : 12), t));
  if (on && Math.floor(t * 4) % 2 === 0 && lit < 1.5) withEm(() => { for (let i = 0; i < 120; i += 2) { px(20 + i, y - 1, R.AMB, 4); px(20 + i, y + 46, R.AMB, 4); } });
}
function sceneSelect(t) {
  S.cx = 0; S.cy = 0;
  // arcade backdrop: a slow diagonal check, scanlines
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const u = Math.floor((x + y + t * 12) / 10), v = Math.floor((x - y + 400) / 10); px(x, y, R.WALL, (u + v) % 2 ? 1 : 0); if (y % 3 === 0) shade(x, y, -1); }
  floorGrid(t, 200, R.TRK, 5, 1);
  // 1964 stamps down on its word
  const yt = K['19641'] - 0.07, st = clamp((t - yt) / 0.28);
  if (t > yt) { const y = Math.round(lerp(18, 54, ease.bounce(st))); text('1964', 80, y, { center: true, sc: 3, r: R.AMB, l: 4, grad: true, sh: [R.TRK, 1], shd: 3, ol: [R.INK, 0] }); if (t - yt < 0.5) for (let k = 0; k < 6; k++) sparkle(30 + k * 24, 80 + (k % 2) * 4, clamp((t - yt - 0.2 - k * 0.02) / 0.3)); }
  if (fullText(D.y1964) !== '1964') throw new Error('year changed');
  const l1 = t - (K.phil1 - 0.07), l2 = t - (K.old1 - 0.07);
  card(88, l1 > 0 ? (t > K.bill1 ? 2 : l1) : 0, KNIGHT, t, 'P1', [D.phil, D.knight]);
  card(142, l2 > 0 ? l2 : 0, COACH, t, 'P2', [D.bill, D.bow], D.coach);
  const ap = pop(t, K.and1 - 0.07); if (ap > 0) text('&', 76, 136 - Math.round((ap - 1) * 3), { r: R.PAPER, l: 4, sh: [R.INK, 0], ol: [R.INK, 0] });
  return { amb: 0, bg: [R.INK, 0] };
}

// ------------------------------------------------------------------ 1b. HANDSHAKE in the Portland rain, punch-in on the hands
function sceneShake(t) {
  S.cx = 0; S.cy = 0;
  skyGrad(0, 150, R.RAIN, 1, 3.6); skyClouds(t, 10, 110, R.RAIN, 4, 21, 4);
  // hills of firs across the river
  for (let x = 0; x < W; x++) { const top = 118 + Math.round(Math.sin(x * 0.035 + 2) * 7 + Math.sin(x * 0.11) * 3); for (let y = top; y < 152; y++) px(x, y, R.PINE, y < top + 2 ? 2 : 1); }
  for (let k = 0; k < 34; k++) { const x = k * 6 + Math.floor(hash(k * 5) * 4) - 4; fir(x, 136 + Math.floor(hash(k * 3) * 14), 7 + Math.floor(hash(k * 9) * 8), 1); }
  // river with drifting glints
  for (let y = 150; y < 178; y++) for (let x = 0; x < W; x++) { const w = Math.sin(x * 0.2 + y * 0.9 + t * 2.2) > 0.86; px(x, y, R.RAIN, w ? 4 : bay(x, y) < (y - 150) / 40 ? 1 : 2); }
  // a generic steel truss bridge across the river
  for (let x = 0; x < W; x++) { px(x, 148, R.STEEL, 2); px(x, 149, R.STEEL, 1); }
  for (let k = -1; k < 12; k++) { const x0 = k * 18 + 4; line(x0, 148, x0 + 9, 136, R.STEEL, 1); line(x0 + 9, 136, x0 + 18, 148, R.STEEL, 1); }
  for (let x = 0; x < W; x++) px(x, 136, R.STEEL, 2);
  for (let y = 149; y < 178; y++) for (const px0 of [40, 130]) { px(px0, y, R.STEEL, 1); px(px0 + 1, y, R.STEEL, 1); } // piers
  // railing and the wet riverside path with reflections
  for (let x = 0; x < W; x++) { px(x, 180, R.STEEL, 3); if (x % 8 === 0) for (let j = 0; j < 6; j++) px(x, 180 + j, R.STEEL, 2); }
  for (let y = 186; y < 210; y++) for (let x = 0; x < W; x++) { const pud = hash2(Math.floor(x / 14), Math.floor(y / 5)) > 0.75; px(x, y, R.RAIN, pud ? (bay(x, y) < 0.5 ? 3 : 2) : (y === 186 ? 3 : 1 + (bay(x, y) < 0.2 ? 1 : 0))); }
  grassField(210, 320, 1, 31);
  // the two figures and the handshake
  const tq = step12(t);
  const shaking = t > K.shook1 - 0.07 && t < K.partnership1 + 0.35;
  const dy = shaking ? Math.round(Math.sin((tq - K.shook1) * TAU * 3) * 2) : 0;
  const happy = t > K.partnership1 - 0.07;
  const hy = 187 + dy;
  sprite(lay(0), () => person(Object.assign({}, COACH, { x: 96, gy: 207, f: -1, look: happy ? 'happy' : 'open', mouth: happy ? 'grin' : 'smile', hands: { fr: [81, hy] } })));
  sprite(lay(1), () => person(Object.assign({}, KNIGHT, { x: 64, gy: 207, f: 1, look: happy ? 'happy' : 'open', mouth: happy ? 'grin' : 'smile', hands: { fr: [79, hy] } })));
  // reflections of the two in the wet path (dim, broken by ripples)
  for (let y = 207; y < 222; y++) for (let x = 50; x < 110; x++) { const src = get(x, 207 - (y - 207) * 1.6 - 1); if (src && (src & 2048) && bay(x, y) < 0.45 && Math.sin(y * 1.7 + t * 6) > -0.5) { const idx = (src & 1023) - 1; px(x, y, idx >> 3, Math.max(0, (idx & 7) - 2)); } }
  if (happy && t < K.partnership1 + 0.8) sparkleRing(80, 186, t, 12, 1, 6);
  rain(t, 70, 9, 3, 207);
  const zoom = t > K.shook1 - 0.1 && t < K.partnership1 - 0.07;
  // PARTNERSHIP pops above them, PORTLAND, OREGON is typed as the location tag
  ui(() => {
    const pp = pop(t, K.partnership1 - 0.07, 0.22);
    if (pp > 0) { const y = 112 - Math.round((pp - 1) * 4); uiBox(30, y - 5, 100, 18, { r: R.SIGN }); text(fullText(D.part), 80, y, { center: true, r: R.AMB, l: 4, sh: [R.INK, 0] }); }
    if (t > D.port.t0 - 0.1) { const o = seg(t, D.port.t0 - 0.12, D.port.t0); const h = Math.max(4, Math.round(29 * o)); uiBox(20, 54 + Math.round((29 - h) / 2), 88, h, { r: R.INK }); if (o >= 1) { withEm(() => { const x = 27, y = 60; ell(x + 2, y + 2, 2, 2, R.RED, 3); px(x + 2, y + 2, R.PAPER, 4); px(x + 2, y + 5, R.RED, 2); }); drawLines(D.port, 34, 59, t, { lh: 10 }); } }
  });
  return { amb: -0.05, cool: 0.3, lights: [{ x: 80, y: 180, r: 40, k: happy ? 0.45 : 0.2 }], bg: [R.RAIN, 1], zoom: zoom ? 2 : 0, crop: [35, 122] };
}

// ------------------------------------------------------------------ 2a. NAME ENTRY: They called it Blue Ribbon Sports
const GRID = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
function sceneName(t) {
  S.cx = 0; S.cy = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const v = 0.6 + Math.sin(y * 0.05 + t * 0.8) * 0.3; px(x, y, R.BLUE, (y % 2 ? 0 : 1) * (bay(x, y) < v ? 1 : 0)); }
  stars(t, 30, 200, 5); floorGrid(t, 220, R.BLUE, 7, 1);
  // the rosette swings in on "Ribbon"
  const rp = pop(t, K.ribbon2 - 0.07, 0.3);
  if (rp > 0) { rosette(80, 64 - Math.round((1 - Math.min(1, rp)) * 30), t * 3, 1); if (t - K.ribbon2 < 0.5) sparkleRing(80, 64, t, 16, 1, 6); }
  // the entry field: three words, slots fill letter by letter
  const words = D.brs.lines, chars = []; let k = 0;
  D.brs.times.forEach((ts, li) => { let ci = 0; for (const tt of ts) { const ch = words[li][ci]; if (ch !== ' ') chars.push({ ch, t: tt, li, ci }); ci++; } });
  if (words.join(' ') !== 'BLUE RIBBON SPORTS') throw new Error('name words changed: ' + words.join(' '));
  const allIn = chars[chars.length - 1].t;
  uiBox(20, 84, 120, 64, { r: R.INK });
  words.forEach((w, li) => { const x0 = Math.round(80 - textW(w, 2) / 2), y0 = 90 + li * 19; for (let ci = 0; ci < w.length; ci++) withEm(() => rect(x0 + ci * 16, y0 + 16, 14, 1, R.WALL, 3)); });
  for (const c of chars) { if (t < c.t) continue; const w = words[c.li], x0 = Math.round(80 - textW(w, 2) / 2), y0 = 90 + c.li * 19; const fresh = t - c.t < 0.07; const fl = t > allIn + 0.05 && Math.floor((t - allIn) * 10) % 2 === 0 && t < allIn + 0.5;
    text(c.ch, x0 + c.ci * 16, y0 - (fresh ? 2 : 0), { sc: 2, r: fl ? R.PAPER : R.AMB, l: 4, grad: true, sh: [R.TRK, 1], shd: 2 }); }
  // letter grid with a cursor that jumps to each letter as it is typed
  uiBox(20, 154, 120, 58);
  let cur = null; for (const c of chars) if (t >= c.t - 0.05) cur = c;
  for (let i = 0; i < 26; i++) { const gx = 31 + (i % 7) * 15, gy = 161 + Math.floor(i / 7) * 12; const isCur = cur && GRID[i] === cur.ch; text(GRID[i], gx, gy, { r: isCur ? R.AMB : R.PAPER, l: isCur ? 4 : 2, sh: [R.INK, 0] }); }
  if (cur) { const i = GRID.indexOf(cur.ch), gx = 31 + (i % 7) * 15, gy = 161 + Math.floor(i / 7) * 12; withEm(() => { const on = Math.floor(t * 10) % 2 === 0; for (let a = -2; a < 10; a++) { px(gx + a, gy - 3, R.AMB, on ? 4 : 3); px(gx + a, gy + 9, R.AMB, on ? 4 : 3); } for (let b = -3; b <= 9; b++) { px(gx - 3, gy + b, R.AMB, on ? 4 : 3); px(gx + 10, gy + b, R.AMB, on ? 4 : 3); } }); }
  return { amb: 0, bg: [R.BLUE, 0] };
}

// ------------------------------------------------------------------ 2b. THE DOCK: running shoes made in Japan arrive in a crate
function sceneShip(t) {
  S.cx = 0; S.cy = 0;
  skyGrad(0, 142, R.DAY, 1.4, 4.3);
  for (let y = 120; y < 142; y++) for (let x = 0; x < W; x++) if (bay(x, y) < (y - 120) / 26) px(x, y, R.ROSE, 4);
  skyClouds(t, 30, 110, R.DAY, 4, 41, 5);
  withEm(() => { for (let j = -9; j <= 9; j++) for (let i = -9; i <= 9; i++) if (i * i + j * j < 70) px(122 + i, 128 + j, R.AMB, i * i + j * j < 36 ? 4 : 3); });
  // sea
  for (let y = 142; y < 204; y++) for (let x = 0; x < W; x++) { const g = Math.sin(x * 0.3 + y * 1.3 - t * 3) > 0.9 - (y - 142) * 0.002; px(x, y, R.BLUE, g ? 4 : (y < 146 ? 3 : bay(x, y) < 0.4 ? 2 : 1)); if (Math.abs(x - 122) < 10 - (y - 142) * 0.1 && (y + Math.floor(t * 6)) % 3 === 0) px(x, y, R.AMB, 3); }
  // the ship glides in from the left and settles against the dock
  const sxp = kf(t, [[CUT.ship, -40], [K.running2, 6, ease.o3]]) + Math.sin(t * 1.6) * 0.6;
  S.cx = -sxp;
  for (let i = 0; i < 96; i++) { const bot = 200 - (i < 8 ? (8 - i) * 0.8 : 0), top = 178; for (let y = top; y <= bot; y++) px(i - 10, y, y > 192 ? R.RED : R.INK, y > 192 ? 2 : y === top ? 3 : 1); }
  box(4, 162, 26, 16, R.CREAM, 3); for (let i = 0; i < 4; i++) withEm(() => rect(7 + i * 6, 166, 3, 3, R.TVC, 3)); box(14, 150, 6, 12, R.RED, 2); // bridge house and stack
  for (let k = 0; k < 4; k++) { const a = (t * 0.7 + k * 0.25) % 1; shEll(17 - a * 14, 146 - a * 22, 1.5 + a * 4, 1.2 + a * 3, R.PAPER, a < 0.5 ? 3 : 2); }
  for (const [cx, cl] of [[40, R.BLUE], [58, R.SHIRT], [76, R.CAR]]) box(cx - 8, 168, 17, 10, cl, 2); // deck cargo
  S.cx = 0;
  // the dock and the crane
  for (let y = 200; y < 214; y++) for (let x = 80; x < W; x++) px(x, y, R.WOOD, y === 200 ? 4 : (x % 9 === 0 ? 1 : 2 + (bay(x, y) < 0.2 ? 1 : 0)));
  for (let x = 84; x < W; x += 14) rect(x, 214, 3, 10, R.WOOD, 1);
  for (let y = 214; y < 320; y++) for (let x = 0; x < W; x++) { if (y < 230 && x > 80 && x % 14 > 3) continue; const g = Math.sin(x * 0.25 + y * 0.8 - t * 2) > 0.92; px(x, y, R.BLUE, g ? 3 : 1); }
  for (let y = 236; y < 320; y++) for (let x = 0; x < W; x++) { const plank = Math.floor((y - 236) / 9); px(x, y, R.WOOD, (y - 236) % 9 === 0 ? 1 : 2 + (hash2(Math.floor(x / 30) + plank * 7, plank) > 0.6 ? 1 : 0) - (bay(x, y) < 0.15 ? 1 : 0)); }
  box(126, 70, 8, 130, R.YEL, 3); for (let y = 74; y < 198; y += 8) { line(127, y, 133, y + 8, R.YEL, 1); }
  box(30, 64, 110, 6, R.YEL, 3); box(126, 58, 14, 12, R.YEL, 2); withEm(() => rect(129, 61, 6, 4, R.TVC, 3));
  // crate path: lifted from the deck, swung over the dock, dropped on "Japan"
  const cx = kf(t, [[K.running2, 54 + sxp - 6], [K.made2, 54 + sxp - 6], [K.japan2 - 0.18, 104]]);
  const cy = kf(t, [[K.running2 - 0.05, 176], [K.made2, 128], [K.japan2 - 0.18, 132], [K.japan2 - 0.02, 199, ease.i]]);
  withEm(() => rect(Math.round(cx) - 4, 66, 9, 3, R.STEEL, 2)); line(cx, 69, cx, cy - 26, R.STEEL, 1);
  const land = t > K.japan2 - 0.02, lid = seg(t, K.japan2 + 0.2, K.japan2 + 0.35, ease.back);
  S.cx = 0;
  const x0 = Math.round(cx) - 23, y0 = Math.round(cy) - 26;
  box(x0, y0, 46, 26, R.WOOD, 3); for (let j = 4; j < 26; j += 7) for (let i = 1; i < 45; i++) px(x0 + i, y0 + j, R.WOOD, 1); line(x0 + 1, y0 + 1, x0 + 44, y0 + 24, R.WOOD, 2);
  if (t > K.japan2 - 0.07) { const st = pop(t, K.japan2 - 0.07, 0.15); text(fullText(D.japan), x0 + 4, y0 + 10 - Math.round((1 - Math.min(1, st)) * 3), { r: R.RED, l: 3, sh: [R.WOOD, 1], em: true }); }
  if (lid < 1) box(x0 - 1, y0 - 3, 48, 3, R.WOOD, 4); else { const a = 0.6; line(x0, y0 - 2, x0 - 8, y0 - 18, R.WOOD, 4); line(x0 + 1, y0 - 2, x0 - 7, y0 - 18, R.WOOD, 3); }
  if (land && t - K.japan2 < 0.5) { const a = t - K.japan2; withEm(() => { for (let k = 0; k < 12; k++) { const d = a * 40; px(x0 + 23 + (k - 6) * 4 + Math.sign(k - 6) * d, 199 - Math.sin(k) * 2 - a * 8, R.CREAM, a < 0.25 ? 4 : 3); } }); }
  // shoes bounce out
  for (let k = 0; k < 3; k++) { const a = t - (K.japan2 + 0.3 + k * 0.08); if (a < 0) continue; const vx = [-22, 6, 30][k], u = Math.min(a, 0.7);
    const x = x0 + 22 + vx * u, y = y0 - 2 - (60 * u - 110 * u * u) - (a > 0.7 ? 0 : 0); const yy = Math.min(y, 196); shoe(x - 4, yy - 4, k % 2 ? -1 : 1); if (a < 0.6) sparkle(x, yy - 8, (a * 2) % 1); }
  return { amb: 0.1, lights: [{ x: 122, y: 128, r: 70, k: 0.5 }], bg: [R.DAY, 2] };
}

// ------------------------------------------------------------------ 3a. THE ROAD: pseudo-3D chase behind the car to the track meets
const HZ = 112;
const roadS = (t) => (t - CUT.road) * 40 + 9 * (t - CUT.road) * (t - CUT.road); // distance travelled, accelerating
const curvAt = (t) => Math.sin((t - CUT.road) * 0.9) * 0.9;
function roadX(y, t) { const d = y - HZ, u = 1 - d / 208; return 80 + curvAt(t) * u * u * 70; }
function sceneRoad(t) {
  S.cx = 0; S.cy = 0;
  const cv = curvAt(t), sPos = roadS(t);
  skyGrad(0, HZ + 2, R.DAY, 1.6, 4.4); skyClouds(t, 14, 90, R.DAY, 4, 51, 6 - cv * 8);
  // the mountain and the hills slide against the curve
  const par = -cv * 24;
  for (let x = 0; x < W; x++) { const mx = x - 104 - par * 0.4, top = 66 + Math.abs(mx) * 0.75 + Math.sin(x * 0.4) * 0.6; for (let y = Math.round(top); y < HZ; y++) { const cap = y < 78 + Math.sin(mx * 0.7) * 2; px(x, y, cap ? R.SNOW : R.RAIN, cap ? (mx < 0 ? 4 : 3) : (mx < 0 ? 3 : 2)); } }
  for (let x = 0; x < W; x++) { const top = HZ - 12 + Math.round(Math.sin((x - par) * 0.05) * 5 + Math.sin((x - par) * 0.17) * 2); for (let y = top; y <= HZ; y++) px(x, y, R.PINE, y < top + 2 ? 2 : 1); }
  for (let k = 0; k < 40; k++) { const x = ((k * 6 + hash(k * 3) * 4 - par * 1.4) % 240 + 240) % 240 - 30; fir(x, HZ + 1, 5 + Math.floor(hash(k * 7) * 7), 1); }
  // the road, rows from the horizon down
  for (let y = HZ + 1; y < H; y++) {
    const d = y - HZ, z = 400 / d, cx = roadX(y, t), hw = d * 0.95, seg8 = Math.floor((sPos + z) / 9) % 2, rum = hw * 0.12, dash = Math.floor((sPos + z) / 14) % 2;
    for (let x = 0; x < W; x++) {
      const dx = Math.abs(x - cx);
      if (dx < hw) { let l = seg8 ? 2 : 1; if (bay(x, y) < 0.15) l++; if (dx < Math.max(1, d * 0.025) && dash) { px(x, y, R.PAPER, 3); continue; } px(x, y, R.STEEL, l); }
      else if (dx < hw + rum) px(x, y, seg8 ? R.RED : R.PAPER, seg8 ? 3 : 4);
      else px(x, y, R.GRASS, (seg8 ? 3 : 2) - (bay(x, y) < 0.2 ? 1 : 0));
    }
  }
  // roadside firs and posts, scaled by distance (far to near)
  const objs = [];
  for (let k = Math.floor(sPos / 22) + 1; k < Math.floor(sPos / 22) + 18; k++) { const zz = k * 22 - sPos; if (zz < 2.2) continue; const d = 400 / zz; if (d > 230) continue; objs.push({ d, k }); }
  objs.sort((a, b) => a.d - b.d);
  for (const o of objs) { const y = HZ + o.d, cx = roadX(Math.min(y, 319), t), hw = o.d * 0.95; for (const s of [-1, 1]) { if (hash(o.k * 7 + s * 3) < 0.25) continue; const x = cx + s * (hw * 1.35 + 4 + hash(o.k * 3 + s) * o.d * 0.5); fir(x, y, Math.round(o.d * 0.5 + 3), 1); } }
  // the overhead sign for TRACK MEETS approaches, holds, then passes over
  const sg = kf(t, [[K.track3 - 0.75, 0.12], [K.track3 - 0.05, 1, ease.o3], [K.meets3e + 0.05, 1.06], [K.meets3e + 0.45, 3.2, ease.i]]);
  if (t > K.track3 - 0.75 && sg < 3.1) {
    const gyS = HZ + 40 * Math.min(sg, 1.2), cx = roadX(Math.min(gyS, 319), t), hw = (gyS - HZ) * 0.95 * 1.12, lift = sg > 1.06 ? (sg - 1.06) * 70 : 0;
    const bw = Math.round(66 * Math.min(sg, 2)), bh = Math.round(26 * Math.min(sg, 2)), bb = gyS - 44 * Math.min(sg, 1.2) - lift, bx = Math.round(cx - bw / 2), by = Math.round(bb - bh);
    for (const s of [-1, 1]) { const ppx = Math.round(cx + s * hw); rect(ppx - (sg > 0.6 ? 1 : 0), by, sg > 0.6 ? 2 : 1, Math.max(0, Math.round(gyS - by)), R.STEEL, 2); }
    rect(Math.round(cx - hw), by + Math.round(bh * 0.3), Math.round(hw * 2), Math.max(1, Math.round(sg)), R.STEEL, 1);
    withEm(() => { box(bx, by, bw, bh, R.SIGN, 2); for (let i = 1; i < bw - 1; i++) { px(bx + i, by + 1, R.PAPER, 4); px(bx + i, by + bh - 2, R.PAPER, 3); } for (let j = 1; j < bh - 1; j++) { px(bx + 1, by + j, R.PAPER, 4); px(bx + bw - 2, by + j, R.PAPER, 3); } });
    if (sg >= 0.95) { const tsc = sg >= 1.9 ? 2 : 1; D.meets.lines.forEach((ln, i) => text(ln, Math.round(cx), by + 4 * tsc + i * 10 * tsc - 1 * tsc, { center: true, sc: tsc, r: R.PAPER, l: 4, sh: [R.SIGN, 0] })); }
  }
  // the car, swaying against the curve, bumping on the seams
  const tq = step12(t), bump = hash(Math.floor((sPos) / 9)) > 0.7 ? -1 : 0, dx = -cv * 3;
  sprite(lay(0), () => carRear(80 + Math.round(-cv * 6), 206, { dx, bounce: bump }), R.INK, 0);
  withEm(() => { for (let k = 0; k < 6; k++) { const a = ((t * 2.2 + k / 6) % 1); const x = 80 - cv * 6 - 16 - a * 6 + Math.sin(k * 3 + a * 5) * 2, y = 199 + a * 26; const r = 1 + a * 3; shEll(x, y, r, r * 0.8, R.PAPER, a < 0.4 ? 3 : 2); } });
  // speed streaks at the edges
  withEm(() => { for (let k = 0; k < 10; k++) { const a = (t * 3 + hash(k * 9)) % 1, side = k % 2 ? 1 : -1, x = 80 + side * (60 + a * 50), y = 150 + hash(k * 5) * 140 + a * 40; line(x, y, x + side * (4 + a * 10), y + 3 + a * 6, R.PAPER, 4); } });
  // dialogue and the car's name
  dbox(D.went, t, 54, { close: K.he3 - 0.1 });
  ui(() => {
    const pt = D.plym.t0 - 0.12; if (t > pt && t < K.track3 + 0.1) { const o = seg(t, pt, pt + 0.12, ease.o), c = 1 - seg(t, K.track3 - 0.05, K.track3 + 0.1); const h = Math.max(4, Math.round(30 * o * c)); uiBox(44, 128 + Math.round((30 - h) / 2), 74, h, { r: R.INK });
      if (o >= 1 && c >= 1) { drawLines(D.plym, 81, 134, t, { center: 81 }); withEm(() => { for (let j = 0; j < 4; j++) for (let i = -3 + j; i <= 3 - j; i++) px(81 + i, 158 + j, R.PAPER, 4); }); } }
  });
  if (fullText(D.meets) !== 'TRACK MEETS') throw new Error('sign words changed');
  return { amb: 0.12, lights: [], bg: [R.DAY, 2] };
}

// ------------------------------------------------------------------ 3b. THE MEET: cross country races, and sold from the trunk
const CXP = (u) => [lerp(-10, 190, u), 132 + Math.sin(u * 7.2 + 1) * 9 + u * 6]; // the race course across the hills
function sceneMeet(t) {
  const camX = kf(t, [[CUT.meet, -6], [CUT.tally, 4]]);
  S.cx = 0; S.cy = 0;
  skyGrad(0, 130, R.DAY, 1.8, 4.4); skyClouds(t, 16, 100, R.DAY, 4, 61, 4);
  S.cx = camX * 0.3;
  for (let x = -10; x < 200; x++) { const top = 112 + Math.round(Math.sin(x * 0.03) * 8 + Math.sin(x * 0.09) * 3); for (let y = top; y < 150; y++) px(x, y, R.PINE, y < top + 1 ? 2 : 1); }
  for (let k = 0; k < 26; k++) fir(k * 8 + Math.floor(hash(k * 5) * 5) - 8, 116 + Math.floor(hash(k * 3) * 16), 9 + Math.floor(hash(k * 2) * 9), 1);
  S.cx = camX * 0.55;
  for (let x = -10; x < 200; x++) { const top = 126 + Math.round(Math.sin(x * 0.045 + 1) * 7); for (let y = top; y < 176; y++) px(x, y, R.GRASS, y < top + 1 ? 4 : bay(x, y) < 0.25 ? 2 : 3); }
  // course: a worn path with marker flags, a stream of runners on it
  for (let u = 0; u <= 1; u += 0.002) { const [x, y] = CXP(u); px(x, y + 1, R.CREAM, 2); px(x, y + 2, R.CREAM, 1); }
  for (let k = 0; k < 12; k++) { const [x, y] = CXP(k / 12 + 0.04); rect(x, y - 6, 1, 6, R.STEEL, 3); withEm(() => { const wv = Math.floor(t * 8 + k) % 2; rect(x + 1, y - 6, 3, 2 + wv, k % 2 ? R.RED : R.YEL, 3); }); }
  for (let k = 0; k < 14; k++) { const u = ((t - CUT.meet) * 0.07 + k * 0.045 + hash(k) * 0.02) % 1, [x, y] = CXP(u); miniRunner(x, y + 1, t * 2.8 + hash(k * 3), [R.RED, R.YEL, R.PAPER, R.CAR, R.BLUE, R.SHIRT][k % 6], 1, k % 3 ? R.SKA : R.SKB); }
  // CROSS COUNTRY banner unfurls on its word
  const un = seg(t, D.cross.t0 - 0.05, D.cross.t0 + 0.3, ease.o);
  S.cx = 0;
  for (const bx of [22, 138]) { rect(bx, 90, 2, 52, R.WOOD, 2); px(bx, 89, R.YEL, 4); }
  if (un > 0) { const hw = Math.round(58 * un); withEm(() => { for (let j = 0; j < 14; j++) for (let i = -hw; i < hw; i++) { const sag = Math.round(Math.sin((i + 58) / 116 * Math.PI) * 2 + Math.sin(t * 5 + i * 0.2) * 0.6); px(80 + i, 94 + j + sag, R.PAPER, j === 0 || j === 13 ? 2 : (j === 1 ? 4 : 3)); } });
    if (un > 0.9) drawLines(D.cross, 0, 97 + 1, t, { center: 80, col: () => R.RED, l: 3 }); }
  // foreground field with a rope line
  S.cx = 0; grassField(170, 320, 2, 71, camX);
  S.cx = camX;
  for (let x = -10; x < 200; x++) px(x, 178 + Math.round(Math.sin(x * 0.12) * 1), R.PAPER, 3);
  for (let x = 0; x < 200; x += 24) rect(x, 174, 1, 8, R.WOOD, 2);
  // the car with its trunk open, the salesman, the queue of runners
  longShadow(20, 146, 211, 18);
  for (let x = -10; x < 200; x++) { const top = 286 + Math.round(Math.sin(x * 0.06 + 2) * 5); for (let y = top; y < 320; y++) px(x, y, R.GRASS, y < top + 2 ? 3 : bay(x, y) < 0.3 ? 0 : 1); }
  for (const [bx, by, c] of [[18, 262, R.BLUE], [44, 268, R.RED], [128, 264, R.YEL]]) { shEll(bx + 12, by + 7, 13, 7, c, 2); rect(bx + 4, by + 2, 16, 1, c, 4); line(bx + 6, by, bx + 18, by, R.INK, 1); }
  box(88, 262, 26, 16, R.PAPER, 3); rect(88, 266, 26, 2, R.RED, 3);
  const lid = seg(t, K.sold3 - 0.35, K.sold3 - 0.05, ease.back);
  sprite(lay(2), () => carSide(76, 210, 1, { lid }));
  const tq = step12(t);
  // runners: slot positions shift after every sale; a served runner jogs off left with the box
  const slots = [50, 33, 16];
  for (let i = 2; i >= 0; i--) {
    const served = SALES.filter((s, k) => k < i && t > s + 0.1).length, slot = i - served;
    let x = slots[slot] ?? 22; const prev = slots[slot + 1] ?? 22, since = served > 0 ? t - (SALES[served - 1] + 0.1) : 9; if (since < 0.3) x = lerp(prev, x, ease.io(clamp(since / 0.3)));
    let walk = since < 0.3 ? tq * 3 : null, f = 1, look = 'open', mouth = 'smile', hold;
    if (t > SALES[i] + 0.1) { const a = t - SALES[i] - 0.1; x = slots[0] - a * 70; walk = tq * 3.4; f = -1; look = 'happy'; mouth = 'grin'; hold = (hx, hy) => shoebox(hx - 4, hy - 3, 8, 4, 3); }
    if (x < -20) continue;
    sprite(lay(3 + i), () => person(Object.assign({}, RUNNERS[i], { x, gy: 211, f, walk, stride: 3, look, mouth, hold, hands: t > SALES[i] + 0.1 ? { fr: [x - 7, 192] } : undefined })));
  }
  // the salesman turns from the trunk to the customer for each sale
  let reach = 0; for (const s of SALES) { const a = t - (s - 0.25); if (a > 0 && a < 0.4) reach = Math.sin((a / 0.4) * Math.PI); }
  sprite(lay(6), () => person(Object.assign({}, KNIGHT, { x: 68, gy: 211, f: -1, look: reach > 0 ? 'happy' : 'open', mouth: 'grin', hands: { fr: [lerp(66, 58, reach), lerp(196, 190, reach)], b: [76, 192] } })));
  // boxes arc from the trunk to the runner; coins jump up and fly to the HUD
  S.cx = 0;
  for (const s of SALES) {
    const a = (t - (s - 0.18)) / 0.22; if (a > 0 && a < 1) { const x = lerp(86, 60, a) - camX, y = lerp(188, 192, a) - Math.sin(a * Math.PI) * 14; shoebox(x - 4, y - 2, 8, 4, 3); }
    const c = (t - (s + 0.05)) / 0.55; if (c > 0 && c < 1) { const e = ease.io(c), x = lerp(56 - camX, 131, e), y = lerp(176, 43, e) - Math.sin(c * Math.PI) * 18; coin(x, y, t, 4); sparkle(x + 3, y - 3, (c * 3) % 1); }
  }
  return { amb: 0.15, lights: [{ x: 84, y: 190, r: 40, k: lid * 0.3 }], bg: [R.DAY, 2] };
}

// ------------------------------------------------------------------ 4a. THE TALLY: in the first year, about $8,000
function sceneTally(t) {
  S.cx = 0; S.cy = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) px(x, y, R.WOOD, (bay(x, y) < 0.3 + y / 900 ? 1 : 0));
  for (let k = 0; k < 18; k++) { const x = hash(k * 7) * 180, y = ((hash(k * 3) * 340 + t * (10 + hash(k) * 10)) % 340) - 10; withEm(() => { rect(x, y, 3, 3, R.WOOD, 2); px(x, y, R.WOOD, 3); }); }
  floorGrid(t, 216, R.WOOD, 4, 1);
  uiBox(20, 52, 120, 158, { r: R.INK });
  drawLines(D.year, 0, 62, t, { center: 80, col: () => R.AMB });
  // the cash tin fills with coins
  const fill = seg(t, K.brought4 - 0.07, K['80004'] - 0.07, ease.io);
  const tx = 52, ty = 92;
  box(tx, ty + 10, 56, 30, R.STEEL, 2, { right: 2 }); rect(tx + 3, ty + 13, 50, 3, R.INK, 1);
  line(tx, ty + 10, tx - 4, ty - 6, R.STEEL, 3); line(tx + 1, ty + 10, tx - 3, ty - 6, R.STEEL, 2); line(tx - 4, ty - 6, tx + 52, ty - 6, R.STEEL, 3); line(tx + 52, ty - 6, tx + 56, ty + 10, R.STEEL, 2);
  withEm(() => { const hh = Math.round(fill * 14); for (let i = 0; i < 50; i++) { const top = ty + 26 - hh - Math.round(Math.sin(i / 50 * Math.PI) * hh * 0.4); for (let y = top; y < ty + 27; y++) if (y > ty + 12) px(tx + 3 + i, y, R.YEL, (i + y) % 4 === 0 ? 4 : (y === top ? 4 : 3)); } });
  rect(tx + 24, ty + 28, 8, 4, R.STEEL, 4);
  if (t > K.brought4 - 0.2 && t < K['80004'] + 0.2) for (let k = 0; k < 8; k++) { const a = ((t - K.brought4) * 2.2 + k / 8) % 1; const x = tx + 10 + hash(k * 3) * 36 + Math.sin(a * 4 + k) * 3, y = 60 + a * 50; if (y < ty + 20) coin(x, y, t + k * 0.1, 4); }
  // meter
  const mx = 32, my = 138; box(mx, my, 96, 8, R.INK, 1); withEm(() => { const n = Math.round(fill * 23); for (let i = 0; i < n; i++) rect(mx + 2 + i * 4, my + 2, 3, 4, i === n - 1 ? R.PAPER : R.AMB, i === n - 1 ? 4 : 3); });
  drawLines(D.about, 0, 154, t, { center: 80, col: () => R.PAPER, l: 3 });
  const mt = K['80004'] - 0.07;
  if (t > mt) { const st = clamp((t - mt) / 0.18), y = Math.round(lerp(150, 168, ease.bounce(st))); const fl = t - mt < 0.12;
    text(fullText(D.money), 80, y, { center: true, sc: 2, sy: 3, r: fl ? R.PAPER : R.AMB, l: 4, grad: true, sh: [R.TRK, 1], shd: 2, ol: [R.INK, 0] });
    if (t - mt < 0.9) sparkleRing(80, 180, t, 46, 1, 8); }
  if (fullText(D.money) !== '$8,000') throw new Error('money words changed: ' + fullText(D.money));
  return { amb: 0, bg: [R.WOOD, 0] };
}

// ------------------------------------------------------------------ 4b. EVOLUTION: Blue Ribbon Sports later became Nike
function sceneEvolve(t) {
  S.cx = 0; S.cy = 0;
  const u = clamp((t - K.later4) / (K.nike4 - K.later4)), done = t > K.nike4 - 0.07;
  const spin = t * 0.5 + u * u * 3;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const a = Math.atan2(y - 120, x - 80) + spin, w = Math.floor((a / TAU) * 16 + 32) % 2; px(x, y, done ? R.AMB : R.WALL, w ? (done ? 1 : 1) : 0); }
  // flicker between the two names, faster and faster (the classic evolution)
  const ph = (2 * u + 7 * u * u), showNike = done || (u > 0 && Math.sin(ph * TAU) > 0.2);
  if (!showNike) {
    beginLayer(lay(0)); rosette(80, 100, t * 3, 2); if (u > 0) silhouette(lay(0), R.PAPER, 4); endLayer(lay(0));
    if (u > 0) withEm(() => D.brs4.lines.forEach((ln, i) => text(ln, 80, 150 + i * 12, { center: true, r: R.PAPER, l: 4 }))); else drawLines(D.brs4, 0, 150, t, { center: 80, lh: 12 });
  } else {
    const fl = done ? 1 - clamp((t - K.nike4 + 0.07) / 0.2) : 1;
    const y = 104 - (done ? Math.round(pop(t, K.nike4 - 0.07, 0.25) * 2) - 2 : 0);
    text(fullText(D.nike4), 80, y, { center: true, sc: 3, sy: 4, r: fl > 0.5 ? R.PAPER : R.PAPER, l: 4, grad: !(fl > 0.5), sh: fl > 0.5 ? undefined : [R.TRK, 1], shd: 3, ol: [R.INK, 0] });
    if (done) { const a = t - K.nike4; if (a < 1.2) { for (let k = 0; k < 10; k++) { const ang = k / 10 * TAU + 0.3, r = 20 + a * 70; sparkle(80 + Math.cos(ang) * r, 118 + Math.sin(ang) * r * 0.8, clamp(a / 1.2)); } } sparkleRing(80, 118, t, 52, 0.8, 6, R.PAPER); }
  }
  if (fullText(D.nike4) !== 'NIKE') throw new Error('name changed');
  return { amb: 0, bg: [R.INK, 0] };
}

// ------------------------------------------------------------------ 5. THE LESSON: a top-down map. The shop waits; the car goes where the crowd already is
const LP = [[40, 200], [40, 182], [62, 176], [84, 168], [96, 156]];
function lpAt(u) { const n = LP.length - 1, f = clamp(u) * n, i = Math.min(n - 1, Math.floor(f)), r = f - i; return [lerp(LP[i][0], LP[i + 1][0], r), lerp(LP[i][1], LP[i + 1][1], r), Math.atan2(LP[i + 1][1] - LP[i][1], LP[i + 1][0] - LP[i][0])]; }
function sceneLesson(t) {
  S.cx = 0; S.cy = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const n = hash2(Math.floor(x / 3), Math.floor(y / 3)); px(x, y, R.GRASS, n > 0.9 ? 3 : n < 0.08 ? 1 : 2); }
  // fir clumps seen from above
  for (let k = 0; k < 26; k++) { const x = hash(k * 7 + 3) * 180, y = 100 + hash(k * 11 + 3) * 220; if (Math.hypot(x - 112, y - 140) < 40 || (x < 70 && y > 180 && y < 214)) continue; const r = 3 + hash(k) * 3; shEll(x, y, r, r, R.PINE, 2); px(x - 1, y - 1, R.PINE, 4); }
  // the road from the shop to the track
  for (let u = 0; u <= 1; u += 0.004) { const [x, y] = lpAt(u); for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) px(x + i, y + j, R.CREAM, Math.abs(i) + Math.abs(j) > 3 ? 1 : 2); }
  // the shop that waits
  box(26, 196, 28, 18, R.RED, 2); for (let i = 0; i < 28; i += 3) line(26 + i, 196, 26 + i, 213, R.RED, 3); rect(37, 213, 6, 2, R.WOOD, 3);
  const w = t > K.wait5 - 0.07; withEm(() => { px(40, 217, R.SKA, 3); px(40, 218, R.BLUE, 2); });
  if (w) { const fl = Math.floor((t - K.wait5) * 1.5) % 2; withEm(() => { const x = 50, y = 186; box(x, y, 9, 11, R.PAPER, 4); for (let j = 0; j < 4; j++) { for (let i = j; i < 7 - j; i++) { px(x + 1 + i, y + 1 + j, R.CREAM, fl ? 2 : 4); px(x + 1 + i, y + 9 - j, R.CREAM, fl ? 4 : 2); } } }); }
  if (t > K.find5 - 0.07 && t < K.go5) text('?', 26, 182, { r: R.PAPER, l: 4, sh: [R.INK, 0], ol: [R.INK, 0] });
  // the track and the crowd already there
  for (let j = -18; j <= 18; j++) for (let i = -26; i <= 26; i++) { const d = (i * i) / (26 * 26) + (j * j) / (18 * 18), d2 = (i * i) / (19 * 19) + (j * j) / (11 * 11); if (d <= 1 && d2 > 1) px(112 + i, 136 + j, R.TRK, (Math.round(Math.sqrt(d) * 10) % 2) ? 3 : 2); else if (d2 <= 1) px(112 + i, 136 + j, R.GRASS, 3); }
  for (let k = 0; k < 6; k++) { const a = t * 1.4 + k * 1.05, x = 112 + Math.cos(a) * 22.5, y = 136 + Math.sin(a) * 14.5; withEm(() => { px(x, y, [R.RED, R.YEL, R.PAPER][k % 3], 4); px(x + 1, y, R.SKA, 3); }); }
  const arrive = t > K.looking5 - 0.07;
  for (let k = 0; k < 26; k++) { const a = k / 26 * TAU, rr = 31 + hash(k) * 4, x = 112 + Math.cos(a) * rr, y = 136 + Math.sin(a) * rr * 0.72, col = [R.RED, R.BLUE, R.YEL, R.SHIRT, R.CAR, R.PAPER][k % 6]; const bob = Math.floor(t * 4 + k) % 3 === 0 ? -1 : 0;
    withEm(() => { px(x, y + bob, col, 3); px(x, y - 1 + bob, R.SKA, 3); }); if (arrive && k % 4 === 0 && t - K.looking5 < 0.9) text('!', x - 3, y - 11, { r: R.AMB, l: 4, sh: [R.INK, 0] }); }
  // the car drives out on "Go" and reaches the crowd on "looking"
  const cu = seg(t, K.go5 - 0.07, K.looking5 - 0.07, ease.io), [cx, cy, ang] = lpAt(cu), c = Math.cos(ang), s = Math.sin(ang);
  if (cu > 0 && cu < 1) withEm(() => { for (let k = 1; k < 8; k++) { const [dx, dy] = lpAt(cu - k * 0.03); px(dx + hash(k + Math.floor(t * 12)) * 2 - 1, dy, R.CREAM, 4 - Math.floor(k / 3)); } });
  const corner = (a, b) => [cx + c * a - s * b, cy + s * a + c * b];
  fillPoly([corner(-7, -4), corner(7, -4), corner(7, 4), corner(-7, 4)], R.CAR, 3); fillPoly([corner(-2, -3), corner(3, -3), corner(3, 3), corner(-2, 3)], R.TVC, 2);
  const [hx, hy] = corner(7, 0); withEm(() => { px(hx, hy - 2, R.CREAM, 4); px(hx, hy + 2, R.CREAM, 4); });
  if (arrive && t - K.looking5 < 0.8) sparkleRing(cx, cy, t, 12, 1, 5);
  // the lesson tablet
  ui(() => {
    const o = seg(t, K.b[5] - 0.05, K.b[5] + 0.1, ease.o), h = 49, hh = Math.max(4, Math.round(h * o));
    if (o > 0) uiBox(14, 50 + Math.round((h - hh) / 2), 132, hh, { r: R.WOOD });
    if (o >= 1) { drawLines(D.lessonH, 20, 55, t, { col: () => R.AMB }); drawLines(t < D.les2.t0 ? D.les1 : D.les2, 20, 66, t); }
  });
  return { amb: 0.05, lights: [{ x: 112, y: 136, r: 50, k: arrive ? 0.5 : 0.25 }], bg: [R.GRASS, 1] };
}

// ------------------------------------------------------------------ 6. BUSIER: the track meet is a phone search. A small running shop gets put there, then answers and books
function runShop(x0, gy, t, night) {
  const w = 86, h = 70, top = gy - h;
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const brick = j % 5 === 4 || (i + (Math.floor(j / 5) % 2) * 4) % 8 === 7; px(x0 + i, top + j, R.CREAM, brick ? 1 : i < 2 ? 3 : 2); }
  rect(x0 - 1, top - 3, w + 2, 3, R.STEEL, 3);
  box(x0 + 6, top + 4, w - 12, 12, R.INK, 2); withEm(() => shoe(x0 + w / 2 - 4, top + 7, 1, night > 0.5 ? R.AMB : R.CREAM));
  for (let j = 0; j < 6; j++) for (let i = -2; i < w + 2; i++) px(x0 + i, top + 20 + j, Math.floor((i + 2) / 5) % 2 ? R.PAPER : R.TRK, j < 1 ? 4 : j > 4 ? 2 : 3);
  const wy = top + 30; box(x0 + 4, wy, 46, gy - wy - 4, R.WOOD, 1);
  withEm(() => { for (let j = 0; j < gy - wy - 8; j++) for (let i = 0; i < 42; i++) px(x0 + 6 + i, wy + 2 + j, R.AMB, clamp(Math.round(1 + night * 2 - j * 0.04 + (bay(i, j) < 0.3 ? 0.4 : 0)), 0, 4)); });
  for (let k = 0; k < 3; k++) { rect(x0 + 9 + k * 13, wy + 22, 11, 2, R.WOOD, 3); shoe(x0 + 10 + k * 13, wy + 17, k % 2 ? -1 : 1, [R.CREAM, R.CAR, R.RED][k]); }
  box(x0 + 56, wy - 2, 24, gy - wy + 2, R.WOOD, 2); withEm(() => rect(x0 + 59, wy + 2, 18, 10, R.AMB, clamp(Math.round(1 + night * 2), 0, 4))); px(x0 + 59, wy + 20, R.YEL, 4);
}
const TAGS = { site: dialog(6, 'website,', 'website,', 15, { upper: true, strip: true }), prof: dialog(6, 'Google', 'profile', 8, { upper: true }), rev: dialog(6, 'review', 'requests.', 8, { upper: true, strip: true }) };
function sceneBusier(t, forLock = 0) {
  S.cx = 0; S.cy = 0;
  const night = forLock ? 1 : seg(t, K.day6 - 0.05, K.night6 + 0.25);
  for (let y = 0; y < 200; y++) for (let x = 0; x < W; x++) { const g = y / 200, v = lerp(1.4 + g * 3, g * 2.2, night), fl = Math.floor(v), fr = v - fl; S.cur[y * W + x] = ((night > bay(x + 1, y) * 0.999 + 0.0005 ? R.SKY : R.DAY) * 8 + clamp(fl + (bay(x, y) < fr ? 1 : 0), 0, 4) + 1); }
  if (night > 0.3) stars(t, Math.round(night * 40), 120, 77); else skyClouds(t, 20, 100, R.DAY, 4, 81, 3);
  for (let k = 0; k < 7; k++) { const x0 = k * 27 - 8, hh = 80 + Math.floor(hash(k * 5) * 30), c = [R.WALL, R.SIGN, R.TRK, R.RAIN][k % 4];
    for (let j = 0; j < hh; j++) for (let i = 0; i < 25; i++) px(x0 + i, 200 - j, c, j === hh - 1 ? 3 : i < 2 ? 2 : 1);
    withEm(() => { for (let r = 0; r < 5; r++) for (let wv = 0; wv < 3; wv++) { const on = night > 0.4 && hash(k * 9 + r * 3 + wv) > 0.4; rect(x0 + 4 + wv * 7, 200 - hh + 8 + r * 12, 4, 5, on ? R.AMB : R.TVC, on ? 3 : 1); } }); }
  runShop(14, 202, t, night);
  for (let y = 202; y < 214; y++) for (let x = 0; x < W; x++) px(x, y, R.STEEL, y === 202 ? 4 : (x + (y > 207 ? 6 : 0)) % 12 === 0 ? 1 : 3 - (bay(x, y) < 0.2 ? 1 : 0));
  for (let y = 214; y < H; y++) for (let x = 0; x < W; x++) { const dash = y > 262 && y < 266 && Math.floor(x / 16) % 2 === 0; px(x, y, dash ? R.CREAM : R.FLOOR, dash ? 3 : 1 + (bay(x, y) < 0.18 ? 1 : 0)); }
  rect(150, 120, 2, 82, R.STEEL, 2); rect(142, 118, 12, 2, R.STEEL, 2); withEm(() => rect(142, 120, 5, 2, R.AMB, night > 0.5 ? 4 : 1));
  // the old sea-foam car parked at the curb (a callback, below the caption band), its reflection on the wet road
  sprite(lay(2), () => carSide(56, 280, -1, { lights: night > 0.6 ? 1 : 0 }));
  for (let y = 281; y < 300; y++) for (let x = 50; x < 130; x++) { const src = get(x, 280 - (y - 281) * 1.4); if (src && (src & 2048) && bay(x, y) < 0.35) { const idx = (src & 1023) - 1; px(x, y, idx >> 3, Math.max(0, (idx & 7) - 2)); } }
  // the owner outside the shop, phone in hand
  const booked = t > K.books6 - 0.07, cheer = (t > K.books6 && t < K.books6 + 0.5) || (t > K.night6 + 0.1 && t < K.night6 + 0.6);
  sprite(lay(0), () => person(Object.assign({}, KNIGHT, { top: R.SHIRT, pants: R.INK, x: 116, gy: 212, f: -1, look: booked ? 'happy' : 'open', mouth: booked || t > K.there6 ? 'grin' : 'flat', headDy: 1, bob: cheer ? -2 : 0,
    hands: { fr: [107, 190 - (cheer ? 4 : 0)] }, hold: (hx, hy) => { withEm(() => { box(hx - 2, hy - 4, 4, 6, R.INK, 2); rect(hx - 1, hy - 3, 2, 4, R.TVC, 3); }); } })));
  const bub = seg(t, K.track6 - 0.12, K.track6 + 0.05, ease.back), win = seg(t, K.phone6 - 0.1, K.phone6 + 0.12, ease.o);
  ui(() => {
    if (bub > 0 && win < 1) { const x = 112, y = 150; withEm(() => { shEll(x - 6, y + 8, 2, 2, R.PAPER, 4); shEll(x - 2, y, 13 * bub, 9 * bub, R.PAPER, 4); for (let j = -5; j <= 5; j++) for (let i = -8; i <= 8; i++) { const d = (i * i) / 64 + (j * j) / 25, d2 = (i * i) / 25 + (j * j) / 9; if (d <= bub && d2 > bub) px(x - 2 + i, y + j, R.TRK, 3); } }); }
    if (win <= 0 || forLock) return;
    const ph = Math.round(110 * win), px0 = 36, py0 = 50 + Math.round((110 - ph) / 2);
    withEm(() => { box(px0, py0, 88, ph, R.INK, 2, { right: 2 }); if (ph > 20) { rect(px0 + 4, py0 + 8, 80, ph - 16, R.PAPER, 4); rect(px0 + 38, py0 + 3, 12, 2, R.INK, 0); } });
    if (win < 1) return;
    const sx = px0 + 4, sy = py0 + 8, SW = 80;
    const tag = (d, t0) => { const p = pop(t, t0 - 0.07, 0.18); if (p <= 0) return; withEm(() => rect(sx, sy, SW, d.lines.length * 10 + 3, R.BLUE, 3)); d.lines.forEach((ln, i) => text(ln, sx + SW / 2, sy + 2 + i * 10 - Math.round((1 - Math.min(1, p)) * 3), { center: true, r: R.PAPER, l: 4 })); };
    const tick = (x, y, on) => withEm(() => { if (!on) { rect(x, y, 5, 5, R.STEEL, 3); return; } rect(x, y, 5, 5, R.HOOD, 3); px(x + 1, y + 2, R.PAPER, 4); px(x + 2, y + 3, R.PAPER, 4); px(x + 3, y + 2, R.PAPER, 4); px(x + 4, y + 1, R.PAPER, 4); });
    withEm(() => {
      if (t < K.fast6 - 0.07) {
        // the search: the running shop climbs to the top result on "there"
        const sb = seg(t, K.search6 - 0.12, K.search6 + 0.05, ease.back);
        box(sx + 3, sy + 3 - Math.round((1 - sb) * 4), SW - 6, 10, R.PAPER, 3); ell(sx + 9, sy + 8, 2, 2, R.STEEL, 1); px(sx + 9, sy + 8, R.PAPER, 4); line(sx + 11, sy + 10, sx + 13, sy + 12, R.STEEL, 1);
        if (Math.floor(t * 3) % 2 === 0) rect(sx + 17, sy + 5, 1, 6, R.INK, 1);
        const rise = seg(t, K.there6 - 0.25, K.there6 + 0.1, ease.io), rowY = (r) => sy + 18 + r * 14, res = seg(t, K.search6, K.search6 + 0.3);
        if (res > 0) {
          [[R.SIGN, 0.8], [R.ROSE, 0.6], [R.STEEL, 0.9]].forEach(([c, l], k) => { if (res * 3 < k) return; const y = Math.round(lerp(rowY(k), rowY(k + 1), rise)); rect(sx + 3, y, SW - 6, 12, R.PAPER, 3); rect(sx + 5, y + 2, 8, 8, c, 2); rect(sx + 16, y + 3, Math.round(50 * l), 2, R.STEEL, 3); rect(sx + 16, y + 7, Math.round(34 * l), 1, R.STEEL, 3); });
          const by = Math.round(lerp(rowY(3), rowY(0), rise)), hl = rise >= 1;
          if (by < sy + 82) { rect(sx + 3, by, SW - 6, 12, hl ? R.YEL : R.PAPER, hl ? 4 : 3); box(sx + 5, by + 2, 8, 8, R.PAPER, 4); shoe(sx + 5, by + 4, 1); rect(sx + 16, by + 3, 40, 2, R.TRK, 2); rect(sx + 16, by + 7, 28, 1, R.STEEL, 2);
            if (hl) for (let i = 0; i < SW - 6; i++) { px(sx + 3 + i, by - 1, R.AMB, 4); px(sx + 3 + i, by + 12, R.AMB, 4); } }
        }
      } else if (t < K.google6 - 0.07) {
        // a fast website: the page snaps in top to bottom, a bolt for speed
        const ld = seg(t, K.fast6 - 0.07, K.fast6 + 0.25, ease.o3), y1 = sy + 13 + Math.round(ld * 80);
        S.clip = [0, 0, W, y1];
        for (let i = 0; i < SW; i++) for (let j = 0; j < 6; j++) px(sx + i, sy + 13 + j, Math.floor(i / 5) % 2 ? R.PAPER : R.TRK, j === 5 ? 2 : 3);
        rect(sx + 4, sy + 22, SW - 8, 30, R.DAY, 3); for (let j = 0; j < 8; j++) rect(sx + 4, sy + 44 + j, SW - 8, 1, R.GRASS, 3 - (j > 4 ? 1 : 0)); shoe(sx + 30, sy + 34, 1); shoe(sx + 42, sy + 34, -1, R.CAR);
        rect(sx + 6, sy + 57, 52, 2, R.INK, 2); rect(sx + 6, sy + 62, 40, 1, R.STEEL, 3); rect(sx + 6, sy + 65, 46, 1, R.STEEL, 3);
        box(sx + 20, sy + 71, 40, 9, R.AMB, 3);
        S.clip = null;
        const bt = t - K.fast6; if (bt > -0.07 && bt < 0.7) { const bx = sx + SW - 12, byy = sy + 22; for (const [a, b] of [[4, 0], [3, 1], [2, 2], [1, 3], [3, 3], [4, 3], [5, 3], [3, 4], [2, 5], [1, 6]]) px(bx + a, byy + b, R.YEL, 4); }
        tag(TAGS.site, K.website6);
      } else if (t < K.review6 - 0.07) {
        // the Google profile, completed: a card whose rows tick one by one
        tag(TAGS.prof, K.google6);
        const cy = sy + 24; rect(sx + 3, cy, SW - 6, 18, R.GRASS, 3); for (let i = 0; i < SW - 6; i += 9) rect(sx + 3 + i, cy + 7, 5, 1, R.PAPER, 4); rect(sx + 3, cy + 12, SW - 6, 2, R.CREAM, 4);
        ell(sx + 40, cy + 6, 3, 3, R.RED, 3); px(sx + 40, cy + 6, R.PAPER, 4); px(sx + 40, cy + 10, R.RED, 3);
        rect(sx + 5, cy + 22, 44, 3, R.INK, 2);
        const t0 = K.profile6, t1 = K.completed6;
        for (let r = 0; r < 4; r++) { const y = cy + 30 + r * 9, on = t > lerp(t0, t1, r / 3) - 0.07; tick(sx + 5, y, on); rect(sx + 14, y + 2, [40, 30, 46, 26][r], 2, on ? R.STEEL : R.PAPER, on ? 2 : 3); }
        const cp = pop(t, K.completed6 - 0.07, 0.2); if (cp > 0) { const r = 6 * Math.min(1.15, cp); ell(sx + SW - 12, cy + 30, r, r, R.HOOD, 3); for (const [a, b] of [[-3, 0], [-2, 1], [-1, 2], [0, 1], [1, 0], [2, -1], [3, -2]]) px(sx + SW - 12 + a, cy + 30 + b, R.PAPER, 4); }
      } else if (t < K.answers6 - 0.07) {
        // review requests: a message with a star goes out to each customer
        tag(TAGS.rev, K.review6);
        for (let k = 0; k < 3; k++) { const st = K.review6 + k * 0.28, a = t - st; if (a < -0.07) continue; const y = sy + 28 + k * 18;
          box(sx + 4, y, 46, 14, R.BLUE, 3); for (let i = 0; i < 46; i++) px(sx + 4 + i, y + Math.min(i, 45 - i) * 0.25, R.BLUE, 2);
          const s5 = [[2, 0], [1, 1], [2, 1], [3, 1], [0, 2], [1, 2], [2, 2], [3, 2], [4, 2], [1, 3], [2, 3], [3, 3], [1, 4], [3, 4]]; for (const [p, q] of s5) px(sx + 25 + p, y + 6 + q, R.AMB, 4);
          const fly = clamp(a / 0.5); if (a > 0.15) { const fx = sx + 54 + fly * 30, fy = y + 6 - fly * 10; if (fx < sx + SW + 2) { line(fx, fy, fx + 5, fy - 2, R.PAPER, 4); line(fx, fy, fx + 5, fy + 1, R.PAPER, 3); line(fx + 5, fy - 2, fx + 5, fy + 1, R.PAPER, 4); } }
          tick(sx + 60, y + 4, a > 0.45); }
      } else {
        // it answers every customer: a ringing call, then chat bubbles, then a time picked on the booking page
        const ring = t < K.every6 - 0.07;
        if (ring) { const f2 = Math.floor(t * 12) % 2; shEll(sx + 40, sy + 40, 9, 9, R.HOOD, 3); for (let k = 0; k < 3; k++) { const r = 12 + k * 4 + f2; for (let a = -0.8; a <= 0.8; a += 0.08) px(sx + 40 + Math.cos(a - Math.PI / 2) * r, sy + 40 + Math.sin(a - Math.PI / 2) * r, R.HOOD, 4 - k); } rect(sx + 35, sy + 38, 10, 4, R.PAPER, 4); }
        else if (!booked) {
          [[K.every6, 0], [K.customer6, 1], [K.customer6 + 0.3, 0], [K.and6b, 1]].forEach(([bt, side], k) => { if (t < bt - 0.07) return; const y = sy + 8 + k * 15, x = side ? sx + 34 : sx + 4; box(x, y, 42, 11, side ? R.BLUE : R.STEEL, side ? 3 : 4); for (let d = 0; d < 3; d++) rect(x + 14 + d * 6, y + 4 - (Math.floor(t * 6 + d) % 3 === 0 && t < bt + 0.5 ? 1 : 0), 2, 2, side ? R.PAPER : R.INK, side ? 4 : 1); });
        } else {
          for (let c = 0; c < 7; c++) rect(sx + 4 + c * 10, sy + 6, 8, 3, R.STEEL, 3);
          for (let r = 0; r < 3; r++) for (let c = 0; c < 7; c++) { const on = (r === 1 && c === 3) || (night > 0.9 && r === 2 && c === 5); rect(sx + 4 + c * 10, sy + 12 + r * 9, 8, 7, on ? R.YEL : R.TVC, on ? 4 : 2); }
          for (let k = 0; k < 4; k++) { const on = k === 1 || (night > 0.9 && k === 3); box(sx + 4 + (k % 2) * 37, sy + 44 + Math.floor(k / 2) * 13, 35, 10, on ? R.HOOD : R.PAPER, 3); rect(sx + 10 + (k % 2) * 37, sy + 48 + Math.floor(k / 2) * 13, 18, 2, on ? R.PAPER : R.STEEL, on ? 4 : 2); }
        }
      }
    });
    for (const [b, k] of [[K.books6, 0], [K.night6 + 0.1, 1]]) { const bt = t - (b - 0.07); if (bt < 0) continue; if (k === 0 && t > K.night6 + 0.03) continue;
      const p = pop(t, b - 0.07, 0.18), y = 138 - Math.round(Math.min(1, p) * 4); uiBox(49, y, 62, 15, { r: R.HOOD }); text('Booked', 56, y + 4, { r: R.PAPER, l: 4, sh: [R.INK, 0] });
      if (bt < 0.3) sparkleRing(80, y + 7, t, 20, 1, 6);
      if (bt < 0.8) { const cu = clamp(bt / 0.7), cxp = lerp(80, 131, ease.io(cu)), cyp = lerp(y, 43, ease.io(cu)) - Math.sin(cu * Math.PI) * 16; coin(cxp, cyp, t, 4); } }
  });
  const lamp = night > 0.5 ? 1 : 0;
  return { amb: lerp(0.15, -0.45, night) - forLock * 0.6, cool: lerp(0, 0.4, night), lights: [{ x: 144, y: 130, r: 60, k: lamp }, { x: 40, y: 180, r: 40, k: night * 0.6 }], bg: [R.DAY, 2] };
}

// ------------------------------------------------------------------ the Busier lockup, crisp at full resolution
function lockup(t) {
  const k = OW / 1080, lt = t - (K.busierca6 - 0.1);
  if (lt < 0) return;
  const a = sm(clamp(lt / 0.35));
  // a dark veil over the pixel world so the mark reads
  const g = ctx.createRadialGradient(480 * k, 760 * k, 60 * k, 480 * k, 760 * k, 900 * k);
  g.addColorStop(0, `rgba(8,10,26,${0.86 * a})`); g.addColorStop(1, `rgba(8,10,26,${0.62 * a})`);
  ctx.fillStyle = g; ctx.fillRect(0, 0, OW, OH);
  ctx.save(); ctx.scale(k, k);
  const cx = 480, cy = 720, D0 = 150, ringIn = ease.o3(clamp((lt - 0.05) / 0.5));
  ctx.font = '600 150px Inst'; const tw = ctx.measureText('Busier').width;
  const gap = 38, total = D0 + gap + tw, x0 = cx - total / 2, rcx = x0 + D0 / 2, sw = D0 * 0.18, rr = D0 / 2 - sw / 2;
  const breathe = 1 + 0.02 * Math.sin(lt * 2.2);
  // ring
  ctx.lineWidth = sw; ctx.strokeStyle = '#2f7df6'; ctx.lineCap = 'butt';
  ctx.beginPath(); ctx.arc(rcx, cy, rr * breathe, -Math.PI / 2, -Math.PI / 2 + TAU * ringIn); ctx.stroke();
  // node on the ring at the upper right (45 degrees)
  const nIn = ease.back(clamp((lt - 0.45) / 0.3)), pulse = 1 + 0.08 * Math.sin(lt * 3.2);
  if (nIn > 0) { const nx = rcx + Math.cos(-Math.PI / 4) * rr * breathe, ny = cy + Math.sin(-Math.PI / 4) * rr * breathe;
    ctx.fillStyle = 'rgba(121,180,255,0.22)'; ctx.beginPath(); ctx.arc(nx, ny, sw * 1.15 * nIn * pulse, 0, TAU); ctx.fill();
    ctx.fillStyle = '#79b4ff'; ctx.beginPath(); ctx.arc(nx, ny, sw * 0.72 * nIn, 0, TAU); ctx.fill(); }
  // wordmark
  const wIn = ease.o3(clamp((lt - 0.15) / 0.45));
  ctx.globalAlpha = wIn; ctx.fillStyle = '#ffffff'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
  ctx.fillText('Busier', x0 + D0 + gap, cy + 6 + (1 - wIn) * 24);
  // tagline and url
  const t2 = ease.o3(clamp((lt - 0.4) / 0.45)), t3 = ease.o3(clamp((lt - 0.6) / 0.45));
  ctx.textAlign = 'center';
  ctx.globalAlpha = t2; ctx.font = '500 58px Inst'; ctx.fillStyle = '#e8eefc'; ctx.fillText('More booked customers.', cx, cy + 150 + (1 - t2) * 18);
  ctx.globalAlpha = t3; ctx.font = '600 52px Inst'; ctx.fillStyle = '#79b4ff'; ctx.fillText('busier.ca', cx, cy + 232 + (1 - t3) * 18);
  ctx.restore(); ctx.globalAlpha = 1;
}

// ------------------------------------------------------------------ frame
const SCENES = { hook: sceneHook, select: sceneSelect, shake: sceneShake, name: sceneName, ship: sceneShip, road: sceneRoad, meet: sceneMeet, tally: sceneTally, evolve: sceneEvolve, lesson: sceneLesson,
  busier: (t) => sceneBusier(t, t >= CUT.lock ? Math.max(0.001, seg(t, CUT.lock, CUT.lock + 0.35)) : 0) };
function renderScene(name, t, img) {
  main.fill(0); S.cur = main; S.cx = 0; S.cy = 0; S.em = 0; S.dis = 0; S.clip = null;
  uiBuf.fill(0);
  const cfg = SCENES[name](t);
  S.cx = 0; S.cy = 0; S.dis = 0; S.clip = null;
  ui(() => hud(t, name));
  resolve(img.data, cfg);
  if (cfg.zoom === 2) zoom2(img.data, cfg.crop[0], cfg.crop[1]);
  resolveUI(img.data);
}
function shakeAt(t) {
  let a = 0;
  const ev = [[K['19641'] + 0.2, 2, 0.2], [K.japan2 - 0.02, 2, 0.22], [K['80004'] + 0.05, 2, 0.25], [K.nike4, 2, 0.3], [K.hands1, 1, 0.12]];
  for (const [s, amp, d] of ev) if (t >= s && t < s + d) a = Math.max(a, amp * (1 - (t - s) / d));
  if (a <= 0) return [0, 0];
  const f = Math.floor(t * 30); return [Math.round((hash(f * 3) - 0.5) * 2 * a), Math.round((hash(f * 7 + 1) - 0.5) * 2 * a)];
}
// transitions in the game's own grammar: mosaic, venetian shutter, staircase wipe, white flash
function mask(type, x, y, p) {
  if (type === 'shutter') return (x % 15) / 15 < p * 1.25 - (y / 320) * 0.25;
  if (type === 'stairs') { const bx = Math.floor(x / 15), by = Math.floor(y / 16); return (bx + by) / 31 < p * 1.3 - 0.15; }
  return p >= 0.5;
}
function mosaic(A, b) {
  if (b <= 1) return;
  for (let y = 0; y < H; y += b) for (let x = 0; x < W; x += b) { const s = (Math.min(H - 1, y + (b >> 1)) * W + Math.min(W - 1, x + (b >> 1))) * 4; for (let j = y; j < Math.min(H, y + b); j++) for (let i = x; i < Math.min(W, x + b); i++) { const o = (j * W + i) * 4; A[o] = A[s]; A[o + 1] = A[s + 1]; A[o + 2] = A[s + 2]; } }
}
function frame(i, t) {
  t = Math.min(t, DUR - 1e-4);
  const name = sceneAt(t);
  let trans = null;
  for (const [n, c] of PLAN) if (c > 0 && t >= c - TW / 2 && t < c + TW / 2) { const idx = PLAN.findIndex((p) => p[0] === n); trans = { from: PLAN[idx - 1][0], to: n, p: (t - (c - TW / 2)) / TW, type: TRANS[n] }; }
  if (trans && trans.type === 'pix') {
    renderScene(trans.p < 0.5 ? trans.from : trans.to, t, imgA); mosaic(imgA.data, 1 + Math.round(Math.sin(trans.p * Math.PI) * 11));
  } else if (trans && trans.type !== 'flash') {
    renderScene(trans.from, t, imgA); renderScene(trans.to, t, imgB);
    const A = imgA.data, B = imgB.data;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (mask(trans.type, x, y, trans.p)) { const o = (y * W + x) * 4; A[o] = B[o]; A[o + 1] = B[o + 1]; A[o + 2] = B[o + 2]; }
  } else {
    renderScene(name, t, imgA);
    if (trans) { const fl = 1 - Math.abs(trans.p - 0.5) * 2; const A = imgA.data; for (let o = 0; o < A.length; o += 4) { A[o] = lerp(A[o], 255, fl * 0.85); A[o + 1] = lerp(A[o + 1], 244, fl * 0.85); A[o + 2] = lerp(A[o + 2], 224, fl * 0.85); } }
  }
  sctx.putImageData(imgA, 0, 0);
  const [dx, dy] = shakeAt(t), s = OW / W;
  ctx.imageSmoothingEnabled = false; ctx.fillStyle = '#0b0a16'; ctx.fillRect(0, 0, OW, OH);
  ctx.drawImage(sc, 0, 0, W, H, Math.round(dx * s), Math.round(dy * s), OW, OH);
  lockup(t);
}

window.KF = { width: OW, height: OH, fps: 30, duration: DUR, canvas, render: (i, t) => frame(i, t) };
window.KF_READY = true;
