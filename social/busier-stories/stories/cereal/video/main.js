// main.js: "Saved by cereal" (Airbnb, 2008) as a pixel survival and shop-keeping game. 180x320 indexed buffer, lit,
// scaled 6x with nearest neighbour. Every action is keyed to a word of ../timeline.json (looked up by text and beat).
// Screens: hook (item get: two cereal boxes held high) > apartment (calendar 2008, names, website, air mattresses)
// > corridor of investor doors (slammed, cards maxed out) > TV (election) > crafting screen (the two boxes designed)
// > sales counter ($40, $30,000) > the one door that opens (Paul Graham, Y Combinator, chest of $20,000)
// > evolution (air mattress to house, Airbnb) > lesson (hourglass refilled by a sale) > bakery (Busier) > lockup.
import { W, H, R, S, main, lay, clamp, lerp, hash, hash2, bay, sm, ease, seg, kf, px, rect, line, ell, shEll, box, limb,
  withEm, sprite, resolve, initFont, text, textW, wrap, ui, uiBuf, resolveUI, zoom2 } from './engine.js';
import { person, KEEPERS, coin, sparkle, sparkleRing, heart, uiBox, banner, stars, shopFront, phoneNPC } from './sprites.js';
import { cerealBox, mattress, card, doorBack, doorSlab, xStamp, ballotBox, chest, hourglass, house, pencil, bulb } from './props.js';

const q = new URLSearchParams(location.search);
const OW = +(q.get('w') || 1080), OH = +(q.get('h') || 1920);
const canvas = document.createElement('canvas'); canvas.width = OW; canvas.height = OH; document.body.appendChild(canvas);
const ctx = canvas.getContext('2d');
const sc = document.createElement('canvas'); sc.width = W; sc.height = H; const sctx = sc.getContext('2d');
const imgA = sctx.createImageData(W, H), imgB = sctx.createImageData(W, H);
const TAU = Math.PI * 2, ANT = 0.07; // actions lead their word by about 2 frames

// ------------------------------------------------------------------ fonts and timeline
const NM = '/harness/node_modules/@fontsource/';
const FONTS = [
  ['PS2P', NM + 'press-start-2p/files/press-start-2p-latin-400-normal.woff2', {}],
  ['Inst', '/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2', { weight: '400 700' }],
];
await Promise.all(FONTS.map(async ([fam, url, d]) => { const f = new FontFace(fam, `url(${url})`, d); await f.load(); document.fonts.add(f); }));
initFont('PS2P');
const TL = await (await fetch('../timeline.json')).json();
const DUR = TL.duration;

const norm = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');
function word(txt, beat, n = 0) {
  const m = TL.words.filter((w) => w.beat === beat && norm(w.w) === norm(txt));
  if (!m[n]) { const msg = `cereal: word not found: "${txt}" (#${n}) in beat ${beat}`; console.error(msg); throw new Error(msg); }
  return m[n];
}
const K = { b: TL.beats.map((b) => b.start), be: TL.beats.map((b) => b.end) };
const keyList = {
  0: ['two', 'broke', 'founders', 'saved', 'company', 'breakfast', 'cereal'],
  1: ['in', '2008', 'brian', 'chesky', 'joe', 'gebbia', 'ran', 'website', 'renting', 'air', 'mattresses'],
  2: ['investors', 'kept', 'saying', 'no', 'their', 'credit', 'cards', 'maxed', 'out'],
  3: ['so', 'middle', 'presidential', 'election', 'they', 'designed', 'two', 'cereals', 'obamaos', 'and', 'capnmccains'],
  4: ['40', 'box'], 5: ['they', 'made', 'about', '30000'],
  6: ['but', 'money', 'wasnt', 'real', 'win', 'cereal', 'won', 'over', 'paul', 'graham', 'y', 'combinator'],
  7: ['y', 'combinator', 'put', '20000', 'that', 'company', 'became', 'airbnb'],
  8: ['when', 'plan', 'stalls', 'sell', 'something', 'cash', 'buys', 'time'],
  9: ['when', 'money', 'tight', 'every', 'customer', 'counts', 'busier', 'system', 'catches', 'form', 'chat', 'call', 'answered', 'saved', 'sent', 'phone', 'follow', 'up', 'busierca'],
};
for (const b in keyList) for (const k of keyList[b]) { const w = word(k, +b); K[k + b] = w.start; K[k + b + 'e'] = w.end; }
K.the6c = word('the', 6, 2).start;

// dialogue built from the narration's own words: each character types inside its word's time
function subwords(beat, a, b) {
  const ws = TL.words.filter((w) => w.beat === beat);
  const i0 = ws.findIndex((w) => norm(w.w) === norm(a)), i1 = ws.findIndex((w, i) => i >= i0 && norm(w.w) === norm(b));
  if (i0 < 0 || i1 < 0) { const msg = `cereal: dialog range ${a}..${b} not in beat ${beat}`; console.error(msg); throw new Error(msg); }
  const out = [];
  for (const w of ws.slice(i0, i1 + 1)) { const parts = w.w.split(' '), n = parts.reduce((s, p) => s + p.length, 0), d = w.end - w.start; let acc = 0; for (const p of parts) { out.push({ s: p, t0: w.start + (d * acc) / n, t1: w.start + (d * (acc + p.length)) / n }); acc += p.length; } }
  return out;
}
function dialog(beat, a, b, width = 15, o = {}) {
  const sw = subwords(beat, a, b); if (o.upper) sw.forEach((w) => (w.s = w.s.toUpperCase())); if (o.strip) sw.forEach((w) => (w.s = w.s.replace(/[,.]$/, '')));
  const lines = wrap(sw.map((x) => x.s).join(' '), width); let k = 0;
  const times = lines.map((ln) => { const ts = []; const parts = ln.split(' ');
    parts.forEach((p, pi) => { const w = sw[k]; const pre = k < (o.pre || 0); const dur = Math.min(w.t1 - w.t0, 0.42) * 0.85; for (let c = 0; c < p.length; c++) ts.push(pre ? -9 : w.t0 - ANT + (dur * c) / p.length); k++; if (pi < parts.length - 1) ts.push(k < (o.pre || 0) ? -9 : sw[k].t0 - ANT); });
    return ts; });
  return { lines, times, t0: sw[0].t0 - ANT, t1: sw[sw.length - 1].t1 };
}
const shown = (d, t) => d.times.map((ts) => ts.filter((x) => x <= t).length);
function drawLines(d, x, y, t, o = {}) {
  const n = shown(d, t), lh = o.lh || 10;
  d.lines.forEach((ln, i) => { if (n[i] > 0) { const xx = o.center ? Math.round(o.center - textW(ln, o.sc || 1) / 2) : x; text(ln.slice(0, n[i]), xx, y + i * lh, { r: (o.col && o.col(i)) ?? R.PAPER, l: o.l ?? 4, sh: [R.INK, 0], sc: o.sc, grad: o.grad }); } });
  const tot = d.times.flat(), cnt = tot.filter((x) => x <= t).length;
  if (o.caret !== false && cnt > 0 && cnt < tot.length && Math.floor(t * 8) % 2 === 0) { let li = 0, acc = 0; while (li < d.lines.length - 1 && acc + d.lines[li].length < cnt) { acc += d.lines[li].length; li++; } const xx = (o.center ? Math.round(o.center - textW(d.lines[li]) / 2) : x) + (cnt - acc) * 8; withEm(() => rect(xx, y + li * lh + 6, 6, 1, R.AMB, 4)); }
  return cnt >= tot.length;
}
function page(d, t, n) {
  if (!n || d.lines.length <= n) return d;
  let p = 0; for (let k = n; k < d.lines.length; k += n) if (d.times[k][0] <= t) p = k / n;
  return { lines: d.lines.slice(p * n, p * n + n), times: d.times.slice(p * n, p * n + n), t0: d.t0, t1: d.t1 };
}
function dbox(d, t, y, o = {}) { ui(() => dbox_(d, t, y, o)); }
function dbox_(d, t, y, o = {}) {
  if (o.page) d = page(d, t, o.page);
  const open = o.pre ? 1 : seg(t, d.t0 - 0.12, d.t0 + 0.02, ease.o), lh = o.lh || 10, h = (o.rows || d.lines.length) * lh + 9;
  const x = o.x ?? 14, w = o.w ?? 132; if (open <= 0) return;
  if (o.close !== undefined && t > o.close) { const c = 1 - seg(t, o.close, o.close + 0.12); if (c <= 0) return; uiBox(x, y + h / 2 - (h * c) / 2, w, Math.max(5, Math.round(h * c)), { r: o.r }); return; }
  const hh = Math.max(5, Math.round(h * open)); uiBox(x, y + Math.round(h / 2 - hh / 2), w, hh, { r: o.r });
  if (open >= 1) drawLines(d, o.tx ?? x + 6, y + 5, t, o);
}
// a word stamped on its beat inside a ribbon banner: s text, sc scale, k 0..1 bounce, out 0..1 lift away
function stamp(s, cx, y, scl, k, out = 0, col = R.RED, o = {}) {
  if (k <= 0 || out >= 1) return;
  const tw = textW(s, scl), yy = y + Math.round((1 - k) * -30) - Math.round(out * 50), bh = 8 * scl + 10;
  banner(cx, yy, tw + 18, bh, col);
  text(s, cx, yy + 6, { center: true, sc: scl, r: o.r ?? R.AMB, l: 3, grad: true, sh: [col, 0], ol: [R.INK, 0], shd: Math.max(1, scl - 1) });
}

// ------------------------------------------------------------------ cast (generic figures, no likeness)
const FA = { skin: R.SKA, hairR: R.HAIRA, top: R.BLUE, pants: R.INK, hat: 'none' };
const FB = { skin: R.SKB, hairR: R.HAIRB, top: R.HOOD, pants: R.WOOD, hat: 'none' };
const MENTOR = { skin: R.SKA, hairR: R.PAPER, top: R.WALL, pants: R.INK, hat: 'none', zip: false };
const SUIT = { skin: R.SKB, hairR: R.HAIRA, top: R.STEEL, pants: R.STEEL, hat: 'none', zip: true };
const BUYERS = [
  { skin: R.SKB, hairR: R.HAIRA, top: R.ROSE, pants: R.INK, hat: 'bun', zip: false }, { skin: R.SKA, hairR: R.HAIRB, top: R.YEL, pants: R.BLUE, hat: 'cap', hatR: R.RED },
  { skin: R.SKA, hairR: R.HAIRA, top: R.SHIRT, pants: R.WOOD, hat: 'none', long: true, zip: false }, { skin: R.SKB, hairR: R.HAIRB, top: R.TVC, pants: R.INK, hat: 'beanie', hatR: R.HOOD },
];
const BAKER = Object.assign({}, KEEPERS[0]);
const step12 = (t) => Math.floor(t * 12) / 12; // characters animate on twos
const blink = (t, n) => (Math.floor(t * 12) % n === 3 ? 'blink' : 'open');

// ------------------------------------------------------------------ scene plan (cuts on beat starts and on words)
const CUT = { apt: K.b[1], hall: K.b[2], tv: K.b[3], craft: K.designed3 - 0.1, shop: K.b[4], door: K.the6c - 0.05, evolve: K.that7 - 0.05, lesson: K.b[8], busier: K.b[9], lock: K.busierca9 - 0.1 };
const PLAN = [['hook', 0], ['apt', CUT.apt], ['hall', CUT.hall], ['tv', CUT.tv], ['craft', CUT.craft], ['shop', CUT.shop], ['door', CUT.door], ['evolve', CUT.evolve], ['lesson', CUT.lesson], ['busier', CUT.busier]];
const TRANS = { apt: 'blinds', hall: 'diamond', tv: 'iris', craft: 'blinds', shop: 'diamond', door: 'wipe', evolve: 'flash', lesson: 'diamond', busier: 'blinds' };
const TW = 0.2;
function sceneAt(t) { let s = PLAN[0][0]; for (const [n, c] of PLAN) if (t >= c) s = n; return s; }

// sales at the counter: one every P seconds from just before "$40" until "But"
const SALE0 = K['404'] - 0.25, SALEP = 0.55, NSALE = Math.max(1, Math.floor((K.but6 - SALE0) / SALEP));
const saleT = (i) => SALE0 + i * SALEP;
const N30 = Math.max(1, (() => { let n = 0; for (let i = 0; i < NSALE; i++) if (saleT(i) + 0.55 < K['300005']) n++; return n; })());

// ------------------------------------------------------------------ HUD: cash meter (no number) and hearts
function cash(t) {
  if (t < CUT.shop) return kf(t, [[0, 0.14], [K.maxed2 - ANT, 0.14], [K.maxed2 + 0.2, 0, ease.o]]);
  if (t < K['300005'] - ANT) { let n = 0; for (let i = 0; i < NSALE; i++) n += seg(t, saleT(i) + 0.5, saleT(i) + 0.6); return 0.5 * Math.min(1, n / N30); }
  if (t < K['200007'] - ANT) return lerp(0.5, 0.62, seg(t, K['300005'] - ANT, K['300005'] + 0.2));
  if (t < CUT.busier) return lerp(0.62, 1, seg(t, K['200007'] - ANT, K['200007'] + 0.4, ease.o));
  return kf(t, [[CUT.busier, 0.1], [K.customer9 + 0.2, 0.1], [K.customer9 + 0.4, 0.2, ease.back], [K.up9e + 0.8, 0.2], [K.up9e + 1.0, 0.7, ease.back]]);
}
function hearts(t) { if (t < K.kept2) return 3; if (t < K.saying2) return 2; if (t < K.over6) return 1; if (t < K['200007']) return 2; return 3; }
function hud(t, scn) {
  S.cx = 0; S.cy = 0;
  if (t >= CUT.lock || scn === 'lesson' || scn === 'craft') return;
  const v = cash(t), low = v < 0.2, fl = low && Math.floor(t * 4) % 2 === 0;
  coin(26, 52, t, 3);
  withEm(() => { rect(34, 48, 66, 9, R.INK, 0); rect(35, 49, 64, 7, R.INK, 2); const w = Math.round(64 * v); if (w > 0) { rect(35, 49, w, 7, low ? R.RED : R.YEL, fl ? 4 : 3); rect(35, 49, w, 2, low ? R.RED : R.YEL, 4); } for (let i = 1; i < 8; i++) px(35 + i * 8, 55, R.INK, 1); });
  const n = hearts(t); for (let i = 0; i < 3; i++) { const full = i < n && !(n === 1 && i === 0 && Math.floor(t * 5) % 2 === 0 && t > K.no2 && t < K.over6); heart(113 + i * 9, 49, full); }
}

// ------------------------------------------------------------------ shared sets
function room(t, camX = 0, wallR = R.WALL) {
  S.cx = camX; S.cy = 0; const x0 = Math.floor(camX) - 2;
  for (let x = x0; x < x0 + 186; x++) {
    for (let y = 0; y < 193; y++) { const v = 0.9 + (y / 193) * 1.6 + (x % 14 === 0 ? -0.7 : 0) + (x % 14 === 7 && (y >> 2) % 2 === 0 ? 0.4 : 0), fl = Math.floor(v); px(x, y, wallR, clamp(fl + (bay(x, y) < v - fl ? 1 : 0), 0, 4)); }
    px(x, 193, R.WOOD, 3); px(x, 194, R.WOOD, 2); px(x, 195, R.WOOD, 1);
    for (let y = 196; y < 330; y++) { const row = Math.floor((y - 196) / 7), seam = (y - 196) % 7 === 6, joint = ((x + row * 17) % 31 + 31) % 31 === 0; px(x, y, R.WOOD, clamp((seam || joint ? 1 : hash2(Math.floor(x / 5) + row * 7, row) > 0.82 ? 3 : 2) - (y > 262 && bay(x, y) < 0.5 ? 1 : 0), 0, 4)); }
  }
  S.cx = 0;
}
function cityWindow(x, y, w, h, t) {
  box(x - 3, y - 3, w + 6, h + 6, R.WOOD, 2);
  withEm(() => {
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const v = 0.6 + (j / h) * 2.2, fl = Math.floor(v); px(x + i, y + j, R.SKY, clamp(fl + (bay(i, j) < v - fl ? 1 : 0), 0, 4)); }
    for (let k = 0; k < 7; k++) { if (hash(k * 5 + 1) > 0.2) px(x + 2 + Math.floor(hash(k * 9) * (w - 4)), y + 2 + Math.floor(hash(k * 3) * h * 0.4), R.SNOW, hash(k + Math.floor(t * 3)) > 0.3 ? 4 : 2); }
    for (let k = 0; k < 6; k++) { const bx = x + k * Math.round(w / 6), bw = Math.round(w / 6) + 1, bh = Math.round(h * (0.3 + hash(k * 7) * 0.4)); for (let j = 0; j < bh; j++) for (let i = 0; i < bw; i++) if (bx + i < x + w) px(bx + i, y + h - bh + j, R.WALL, i === 0 ? 1 : 0); for (let j = 3; j < bh - 2; j += 3) for (let i = 1; i < bw - 1; i += 2) if (bx + i < x + w && hash2(k * 13 + i, j) > 0.55) px(bx + i, y + h - bh + j, R.AMB, 3); }
  });
  rect(x + Math.floor(w / 2), y, 1, h, R.WOOD, 2); rect(x, y + Math.floor(h / 2), w, 1, R.WOOD, 2);
  rect(x - 5, y + h + 3, w + 10, 2, R.WOOD, 3);
}
function deskCRT(x, gy, t, on) {
  box(x, gy - 26, 48, 4, R.WOOD, 3); rect(x + 2, gy - 22, 3, 22, R.WOOD, 1); rect(x + 43, gy - 22, 3, 22, R.WOOD, 1);
  const cx = x + 9; box(cx, gy - 52, 30, 25, R.PAPER, 2, { right: 2 }); rect(cx + 9, gy - 27, 12, 1, R.PAPER, 1);
  withEm(() => {
    rect(cx + 3, gy - 49, 24, 18, R.TVC, on > 0.5 ? 3 : 0);
    if (on > 0.5) { rect(cx + 3, gy - 49, 24, 3, R.BLUE, 3); for (let k = 0; k < 3; k++) px(cx + 21 + k * 2, gy - 48, R.PAPER, 4);
      mattress(cx + 6, gy - 37, 14, 1, R.ROSE); for (let k = 0; k < 2; k++) rect(cx + 5, gy - 35 + k * 2, 18 - k * 6, 1, R.PAPER, 4);
      const ph = (t * 0.7) % 1, ax = cx + 6 + Math.round(ph * 14), ay = gy - 40 + Math.round(Math.sin(ph * 6)); px(ax, ay, R.INK, 0); px(ax, ay + 1, R.INK, 0); px(ax + 1, ay + 1, R.INK, 0); }
    else for (let j = 0; j < 18; j += 2) for (let i = 0; i < 24; i++) if (bay(i, j + Math.floor(t * 12)) < 0.06) px(cx + 3 + i, gy - 49 + j, R.TVC, 1);
  });
}
function calendar(x, y, t, flip) {
  // a wall calendar: its pages tear off on "In" and it settles on 2008 on its word
  rect(x + 13, y - 4, 2, 4, R.STEEL, 3);
  box(x - 4, y, 36, 30, R.PAPER, 3, { right: 2 }); withEm(() => rect(x - 3, y + 1, 34, 6, R.RED, 3));
  for (let k = 0; k < 5; k++) px(x + 1 + k * 6, y + 2, R.PAPER, 4);
  if (flip >= 1) text('2008', x + 14, y + 13, { center: true, r: R.INK, l: 1, em: false });
  else { for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) rect(x + 3 + c * 5, y + 11 + r * 5, 3, 3, R.PAPER, 2); }
  // torn pages flying away
  const ft = t - K.in1; if (ft > -0.05 && ft < 0.9) for (let k = 0; k < 4; k++) { const u = clamp((ft - k * 0.12) / 0.6); if (u <= 0 || u >= 1) continue; const px0 = x + 4 + u * (30 + k * 8), py0 = y + 8 - Math.sin(u * Math.PI) * 14 + u * 30; box(px0, py0, 12, 10, R.PAPER, 4); }
}

// ------------------------------------------------------------------ scene: hook, item get with the two boxes, broke apartment
function rays(cx, cy, t, k, R0 = 96) {
  withEm(() => { for (let y = 0; y < 200; y++) for (let x = 0; x < W; x++) { const a = Math.atan2(y - cy, x - cx) + t * 0.4, d = Math.hypot(x - cx, (y - cy) * 0.9); if (d > R0) continue; const on = ((a / TAU) * 16 % 1 + 1) % 1 < 0.45; if (!on) continue; const f = (1 - d / R0) * k; if (bay(x, y) < f * 1.1) px(x, y, R.AMB, f > 0.6 ? 3 : 2); } });
}
const D = {
  hook: dialog(0, 'Two', 'cereal.', 15, { pre: 3 }),
  brian: dialog(1, 'Brian', 'Chesky', 15), joe: dialog(1, 'Joe', 'Gebbia', 15),
  paul: dialog(6, 'Paul', 'Graham,', 15, { strip: true }),
  lesson: dialog(8, 'When', 'time.', 15),
  busier: dialog(9, 'When', 'counts.', 15),
};
function sceneHook(t) {
  room(t); cityWindow(20, 104, 26, 30, t);
  S.cx = 0;
  const tq = step12(t), flare = 0.75 + 0.25 * seg(t, K.saved0 - ANT, K.saved0 + 0.2) + 0.15 * Math.sin(t * 3);
  rays(80, 140, t, flare);
  // the room is bare: two flat air mattresses and a lamp
  mattress(16, 214, 46, 0.55, R.TVC); mattress(110, 216, 50, 0.45, R.ROSE);
  rect(156, 150, 2, 46, R.STEEL, 2); withEm(() => { rect(151, 146, 12, 5, R.AMB, 3); rect(152, 145, 10, 1, R.AMB, 4); });
  const bob = (ph) => Math.round(Math.sin(tq * 4 + ph));
  const pose = (P, x, kind, ph) => {
    const hy = 155 + bob(ph);
    sprite(lay(ph ? 1 : 0), () => person(Object.assign({}, P, { x, gy: 204, f: ph ? -1 : 1, look: tq > K.cereal0 ? 'happy' : 'open', mouth: 'grin', brow: 1, hands: { fr: [x + (ph ? -3 : 3), hy], b: [x + (ph ? 3 : -3), hy] } })));
    sprite(lay(ph ? 3 : 2), () => cerealBox(x - 8, hy - 24, 16, 22, kind, t));
  };
  pose(FA, 60, 'A', 0); pose(FB, 102, 'B', 2);
  if (t > K.cereal0 - ANT) { sparkleRing(68, 146, t, 16, 1, 4); sparkleRing(110, 146, t + 0.4, 16, 1, 4); }
  if (t > K.broke0 - ANT && t < K.broke0 + 0.5) ui(() => { for (let k = 0; k < 3; k++) { const u = clamp((t - K.broke0 + ANT - k * 0.08) / 0.4); if (u > 0 && u < 1) coin(40 + k * 12, 60 + u * 40, t + k * 0.3, 2); } });
  dbox(D.hook, Math.max(t, 0), 62, { page: 3, rows: 3, pre: true });
  return { amb: -0.35, cool: 0.35, zoom: 2, crop: [36, 72], lights: [{ x: 80, y: 140, r: 60, k: 0.9 * flare }, { x: 156, y: 150, r: 28, k: 0.6 }] };
}

// ------------------------------------------------------------------ scene: the apartment, 2008, the founders, the website, air mattresses
function sceneApt(t) {
  room(t); cityWindow(18, 100, 30, 32, t);
  S.cx = 0;
  const flip = seg(t, K['20081'] - ANT, K['20081']), cz = t < K.brian1 - 0.1;
  calendar(66, 70, t, flip);
  if (flip > 0 && t < K['20081'] + 0.5) sparkleRing(80, 85, t, 18, 1, 5);
  const on = seg(t, K.website1 - ANT, K.website1 + 0.1);
  deskCRT(116, 206, t, on);
  if (on > 0 && t < K.website1 + 0.5) sparkleRing(140, 166, t, 14, 1, 4);
  // air mattresses inflate on "air mattresses"
  const inf = seg(t, K.air1 - ANT, K.mattresses1e, ease.back);
  mattress(14, 206, 40, 0.15 + inf * 0.85, R.TVC); mattress(22, 213, 42, 0.1 + 0.9 * seg(t, K.air1 + 0.1, K.mattresses1e + 0.2, ease.back), R.ROSE);
  if (inf > 0 && inf < 1) withEm(() => { for (let k = 0; k < 4; k++) { const u = ((t * 3 + k / 4) % 1); px(58 + u * 6, 196 - u * 10, R.PAPER, 3); } });
  const tq = step12(t);
  const turn = tq > K.ran1 && tq < K.website1 + 0.3;
  sprite(lay(1), () => person(Object.assign({}, FB, { x: 82, gy: 206, f: 1, look: blink(tq, 37), mouth: tq > K.air1 ? 'grin' : 'smile', hands: tq > K.air1 - 0.1 ? { fr: [70, 186 + (Math.floor(tq * 8) % 2) * 3] } : undefined })));
  sprite(lay(0), () => person(Object.assign({}, FA, { x: 106, gy: 206, f: turn ? -1 : 1, look: blink(tq, 41), mouth: 'smile', hands: !turn ? { fr: [118, 182] } : undefined })));
  // name tags typed on the names
  if (!cz) { nameTag(D.joe, 70, 126, 82, 160, t); nameTag(D.brian, 98, 108, 106, 160, t); }
  return { amb: -0.25, cool: 0.3, zoom: cz ? 2 : 0, crop: [36, 20], lights: [{ x: 140, y: 168, r: 30, k: on * 0.9 }, { x: 80, y: 84, r: 30, k: 0.4 }] };
}
function nameTag(d, cx, y, hx, hy, t) { ui(() => {
  const w = textW(d.lines[0]) + 10; cx = clamp(cx, 20 + w / 2, 140 - w / 2); const x = Math.round(cx - w / 2);
  const op = seg(t, d.t0 - 0.1, d.t0 + 0.04, ease.o); if (op <= 0) return;
  withEm(() => { for (let yy = y + 15; yy < hy - 6; yy++) if (yy % 2 === 0) px(Math.round(lerp(cx, hx, (yy - y - 15) / Math.max(1, hy - 6 - y - 15))), yy, R.PAPER, 3); });
  uiBox(x, y, w, Math.max(5, Math.round(15 * op)));
  if (op >= 1) drawLines(d, x + 5, y + 4, t, { caret: false });
}); }

// ------------------------------------------------------------------ scene: the corridor of investor doors
const DOORS = [66, 96, 126], SLAMS = () => [K.kept2, K.saying2, K.no2];
function corridor(t, camX) {
  room(t, camX, R.WALL); S.cx = camX;
  const x0 = Math.floor(camX) - 2;
  for (let x = x0; x < x0 + 186; x++) for (let y = 150; y < 193; y++) px(x, y, R.WOOD, y === 150 ? 4 : y === 151 ? 2 : (x % 9 === 0 ? 1 : 2));
  // ceiling lights
  for (let k = 0; k < 6; k++) { const lx = 40 + k * 60; withEm(() => { rect(lx - 6, 30, 12, 2, R.AMB, 4); }); }
  S.cx = 0;
}
function sceneHall(t) {
  corridor(t, 0); S.cx = 0;
  const tq = step12(t), sl = SLAMS();
  DOORS.forEach((dx, i) => {
    const open = t < sl[i] - 0.1 ? seg(t, CUT.hall - 0.1 + i * 0.08, CUT.hall + 0.15 + i * 0.08, ease.o) : 1 - seg(t, sl[i] - 0.1, sl[i] - 0.02, ease.i);
    doorBack(dx, 196, 22, 44, { light: false });
    if (open > 0.2) sprite(lay(3 + i), () => person(Object.assign({}, SUIT, { x: dx + 11, gy: 196, f: -1, look: 'shut', mouth: 'frown', headDx: Math.round(Math.sin(tq * 14 + i) * 1.2), hands: { fr: [dx + 9, 168], b: [dx + 14, 168] } })));
    S.clip = null; doorSlab(dx, 196, 22, 44, open);
    const st = seg(t, sl[i] - 0.02, sl[i] + 0.12, ease.back);
    xStamp(dx + 11, 172, 7, st);
    if (t > sl[i] && t < sl[i] + 0.4) withEm(() => { for (let k = 0; k < 6; k++) { const u = (t - sl[i]) / 0.4; px(dx - 2 + k * 5 + (k - 3) * u * 8, 195 - u * 6 - (k % 2) * 2, R.PAPER, 3); } });
  });
  // the two founders, one holding a pitch sheet, flinching at each slam
  const fl = sl.some((s) => t > s && t < s + 0.2), slump = t > K.no2 + 0.1;
  sprite(lay(1), () => person(Object.assign({}, FB, { x: 26, gy: 206, f: 1, look: fl ? 'wide' : 'open', mouth: slump ? 'frown' : 'flat', lean: slump ? -1 : 0, brow: slump ? -1 : 0 })));
  sprite(lay(0), () => person(Object.assign({}, FA, { x: 44, gy: 206, f: 1, look: fl ? 'wide' : 'open', mouth: slump ? 'frown' : 'o', lean: slump ? -1 : 0,
    hands: { fr: [53, slump ? 186 : 172] }, hold: (x, y) => { box(x - 2, y - 11, 9, 12, R.PAPER, 3); rect(x, y - 8, 5, 1, R.STEEL, 2); rect(x, y - 5, 4, 1, R.STEEL, 2); } })));
  // the cards window: both cards max out on "maxed"
  if (t > K.their2 - 0.12) ui(() => {
    const op = seg(t, K.their2 - 0.12, K.their2 + 0.02, ease.o), h = 78, hh = Math.max(5, Math.round(h * op)), y = 66;
    uiBox(14, y + Math.round(h / 2 - hh / 2), 132, hh);
    if (op < 1) return;
    const fill = kf(t, [[K.credit2, 0.45], [K.cards2e, 0.75], [K.maxed2 - ANT, 0.85], [K.maxed2 + 0.05, 1, ease.back]]), mx = t > K.maxed2 - ANT;
    [[26, R.TVC], [82, R.ROSE]].forEach(([cx0, col], k) => {
      const jit = mx && t < K.maxed2 + 0.3 ? (Math.floor(t * 30 + k) % 2 ? 1 : -1) : 0, cin = seg(t, K.credit2 - ANT + k * 0.08, K.cards2 + k * 0.08, ease.back);
      if (cin <= 0) return;
      card(cx0 + jit, y + 10 + Math.round((1 - cin) * 8), 52, 32, col);
      withEm(() => { rect(cx0, y + 48, 52, 7, R.INK, 0); rect(cx0 + 1, y + 49, 50, 5, R.INK, 2); const w = Math.round(50 * fill); rect(cx0 + 1, y + 49, w, 5, mx ? R.RED : R.YEL, mx && Math.floor(t * 6) % 2 ? 4 : 3); });
    });
    if (mx) { const k = seg(t, K.maxed2 - ANT, K.maxed2 + 0.1, ease.back); const s = t > K.out2 - ANT ? 'MAXED OUT' : 'MAXED'; text(s, 80, y + 61 + Math.round((1 - k) * -6), { center: true, r: R.RED, l: 4, ol: [R.INK, 0], sh: [R.INK, 0] }); }
  });
  return { amb: -0.3, cool: 0.4, lights: [{ x: 40, y: 32, r: 40, k: 0.7 }, { x: 100, y: 32, r: 40, k: 0.7 }, { x: 160, y: 32, r: 40, k: 0.7 }] };
}

// ------------------------------------------------------------------ scene: TV, the election, the idea
function sceneTV(t) {
  room(t, 0, R.WALL); S.cx = 0;
  const zoomed = t > K.presidential3 - ANT && t < K.they3 - 0.05;
  // TV set
  box(36, 90, 88, 72, R.WOOD, 2, { right: 3 }); box(40, 94, 80, 64, R.STEEL, 1);
  withEm(() => {
    for (let j = 0; j < 56; j++) for (let i = 0; i < 70; i++) { const v = 1.2 + (j / 56) * 1.4, fl = Math.floor(v); px(45 + i, 98 + j, R.BLUE, clamp(fl + (bay(i, j) < v - fl ? 1 : 0), 0, 4)); }
    // bunting of generic stars and a sweep of searchlights
    for (let k = 0; k < 7; k++) { const sx = 50 + k * 10, sy = 104 + (k % 2) * 3, on = Math.floor(t * 4 + k) % 3 !== 0; px(sx, sy, R.PAPER, on ? 4 : 2); px(sx - 1, sy, R.PAPER, 3); px(sx + 1, sy, R.PAPER, 3); px(sx, sy - 1, R.PAPER, 3); px(sx, sy + 1, R.PAPER, 3); }
    for (const s of [-1, 1]) { const a = Math.sin(t * 1.4 + s) * 0.5; for (let r = 0; r < 40; r++) { const x = 80 + s * 26 + Math.sin(a) * r * -s, y = 152 - Math.cos(a) * r; if (bay(Math.round(x), Math.round(y)) < 0.5) px(x, y, R.TVC, 3); } }
    for (let j = 98; j < 154; j += 2) for (let i = 45; i < 115; i++) if (bay(i, j) < 0.08) px(i, j, R.INK, 1);
  });
  S.clip = [45, 98, 115, 154]; withEm(() => ballotBox(80, 150, t)); S.clip = null;
  if (t > K.election3 - ANT && t < K.election3 + 0.6) sparkleRing(80, 132, t, 22, 1, 6);
  // antenna and stand
  line(70, 90, 60, 74, R.STEEL, 3); line(90, 90, 102, 72, R.STEEL, 3); rect(54, 162, 52, 3, R.WOOD, 3); rect(58, 165, 4, 31, R.WOOD, 1); rect(98, 165, 4, 31, R.WOOD, 1);
  // the founders seen from behind on the couch
  box(14, 198, 132, 14, R.SHIRT, 2, { top: 2 }); rect(10, 192, 8, 20, R.SHIRT, 3); rect(142, 192, 8, 20, R.SHIRT, 1);
  for (const [hx, hr, tp] of [[56, R.HAIRA, R.BLUE], [104, R.HAIRB, R.HOOD]]) sprite(lay(hx > 80 ? 1 : 0), () => { shEll(hx, 212, 13, 8, tp, 2); shEll(hx, 192 + (t > K.they3 && hx > 80 ? -1 : 0), 8, 9, hr, 1, { lx: 0.5, ly: -0.6 }); px(hx - 8, 194, R.SKA, 1); px(hx + 8, 194, R.SKA, 1); });
  const bk = seg(t, K.they3 - ANT, K.they3 + 0.15, ease.back);
  bulb(80, 178, bk, t);
  const tvL = 0.6 + 0.15 * Math.sin(t * 9);
  return { amb: -0.55, cool: 0.55, zoom: zoomed ? 2 : 0, crop: [35, 64], lights: [{ x: 80, y: 126, r: 56, k: tvL }, { x: 80, y: 178, r: 30, k: bk * 1.2 }] };
}

// ------------------------------------------------------------------ scene: the crafting screen, two cereals designed
function perimeter(x, y, w, h, u, fn) { const L = 2 * (w + h), n = Math.floor(L * u); for (let k = 0; k < n; k++) { let xx, yy; if (k < w) { xx = x + k; yy = y; } else if (k < w + h) { xx = x + w; yy = y + k - w; } else if (k < 2 * w + h) { xx = x + w - (k - w - h); yy = y + h; } else { xx = x; yy = y + h - (k - 2 * w - h); } fn(xx, yy, k); } const k = n; return k; }
function sceneCraft(t) {
  room(t); S.cx = 0;
  const op = seg(t, CUT.craft - 0.1, CUT.craft + 0.08, ease.o), wy = 60, wh = 160, hh = Math.max(6, Math.round(wh * op));
  uiBox(10, wy + Math.round(wh / 2 - hh / 2), 140, hh, { r: R.INK });
  if (op < 1) return { amb: -0.5, cool: 0.4 };
  // blueprint grid
  withEm(() => { for (let y = wy + 4; y < wy + wh - 4; y++) for (let x = 14; x < 146; x++) { const g = (x - 14) % 8 === 0 || (y - wy - 4) % 8 === 0; px(x, y, R.BLUE, g ? 1 : 0); } });
  // header: pencil and colour swatches (tools, no words)
  pencil(20, wy + 18); withEm(() => { [R.BLUE, R.AMB, R.YEL, R.HOOD, R.PAPER].forEach((c, k) => { rect(40 + k * 9, wy + 8, 7, 7, c, 3); px(40 + k * 9, wy + 8, c, 4); }); });
  const boxes = [{ x: 22, kind: 'A', d0: K.designed3 - ANT, d1: K.two3, rev: K.obamaos3, lab: ['Obama', 'Os'], cx: 46 }, { x: 84, kind: 'B', d0: K.two3, d1: K.cereals3e, rev: K.capnmccains3, lab: ["Cap'n", "McCain's"], cx: 108 }];
  const by = 96, bw = 44, bh0 = 62;
  let pen = null;
  for (const b of boxes) {
    const tr = seg(t, b.d0, b.d1, (v) => v), rv = seg(t, b.rev - ANT, b.rev + 0.22);
    withEm(() => { const n = perimeter(b.x, by, bw, bh0, tr, (x, y, k) => { if (k % 3 !== 2) px(x, y, R.TVC, 4); }); if (tr > 0 && tr < 1) { const L = 2 * (bw + bh0); let xx, yy; const k = n; if (k < bw) { xx = b.x + k; yy = by; } else if (k < bw + bh0) { xx = b.x + bw; yy = by + k - bw; } else if (k < 2 * bw + bh0) { xx = b.x + bw - (k - bw - bh0); yy = by + bh0; } else { xx = b.x; yy = by + bh0 - (k - 2 * bw - bh0); } pen = [xx, yy]; void L; } });
    if (tr >= 1 && rv < 1) withEm(() => { for (let k = 0; k < 4; k++) line(b.x + 6, by + 18 + k * 10, b.x + bw - 6 - (k % 2) * 8, by + 18 + k * 10, R.TVC, 2); });
    if (rv > 0) { S.dis = 1 - rv; cerealBox(b.x, by, bw, bh0, b.kind, t, { depth: 8, em: true }); S.dis = 0; }
    if (rv > 0 && t < b.rev + 0.6) sparkleRing(b.x + bw / 2, by + bh0 / 2, t, 34, 1, 6);
    // the name, as plain words under the box, stamped on its word
    if (rv > 0) { const k = seg(t, b.rev - ANT, b.rev + 0.12, ease.back); b.lab.forEach((s, i) => text(s, b.cx, by + bh0 + 8 + i * 11 - Math.round((1 - k) * 4), { center: true, r: b.kind === 'A' ? R.TVC : R.AMB, l: 4, ol: [R.INK, 0], sh: [R.INK, 0] })); }
  }
  if (pen) pencil(pen[0], pen[1]);
  return { amb: -0.5, cool: 0.4, lights: [] };
}

// ------------------------------------------------------------------ scene: the sales counter
function shelfRow(y, t) { for (let k = 0; k < 9; k++) cerealBox(18 + k * 14, y - 13, 9, 13, k % 2 ? 'B' : 'A', t, { depth: 2 }); rect(14, y, 132, 3, R.WOOD, 3); rect(14, y + 3, 132, 1, R.WOOD, 1); }
function sceneShop(t) {
  room(t, 0, R.SHIRT); S.cx = 0;
  // market back wall: bunting, two shelves of boxes
  withEm(() => { for (let i = 0; i < 180; i++) { const y = 24 + Math.round(Math.sin(i / 180 * Math.PI) * 8); px(i, y, R.PAPER, 3); if (i % 12 < 6) { const c = [R.YEL, R.TVC, R.AMB][Math.floor(i / 12) % 3]; for (let j = 1; j <= 5 - Math.abs((i % 12) - 3); j++) px(i, y + j, c, 3); } } });
  shelfRow(118, t); shelfRow(146, t);
  const tq = step12(t), stop = t > K.but6 - ANT, grey = seg(t, K.wasnt6 - ANT, K.wasnt6 + 0.2);
  // founders behind the counter
  const sell = (i) => t > saleT(i) && t < saleT(i) + 0.3;
  let sn = -1; for (let i = 0; i < NSALE; i++) if (t >= saleT(i)) sn = i;
  const busy = sn >= 0 && !stop && t < saleT(sn) + 0.3;
  sprite(lay(1), () => person(Object.assign({}, FB, { x: 34, gy: 192, f: 1, look: blink(tq, 31), mouth: stop ? (grey > 0.5 ? 'flat' : 'smile') : 'grin', hands: { fr: [44, 168 - (busy ? 4 : 0)] } })));
  sprite(lay(0), () => person(Object.assign({}, FA, { x: 56, gy: 192, f: 1, look: t > K.real6 - ANT ? 'wide' : blink(tq, 29), mouth: stop ? 'o' : 'grin', hands: busy ? { fr: [70, 166] } : { fr: [64, 168] } })));
  // customers: a queue on the right, one buyer at the counter at a time
  for (let s = 3; s >= 0; s--) {
    const ci = Math.max(0, sn) + s + (sn >= 0 && t > saleT(sn) + 0.35 ? 1 : 0), P = BUYERS[ci % 4];
    if (stop && s > 1) continue;
    const slotX = 124 + s * 18, prevX = 124 + (s + 1) * 18, mv = sn >= 0 ? seg(t, saleT(sn) + 0.35, saleT(sn) + 0.55) : 1;
    const x = sn >= 0 && t > saleT(sn) + 0.35 ? lerp(prevX, slotX, mv) : slotX, walking = mv > 0 && mv < 1;
    sprite(lay(4 + s), () => person(Object.assign({}, P, { x, gy: 206, f: -1, walk: walking ? tq * 2 + s * 0.3 : null, look: blink(tq + s, 23 + s), mouth: s === 0 ? 'smile' : 'flat', hands: s === 0 && busy ? { fr: [x - 9, 172] } : undefined })));
  }
  // the buyer leaving with a box (in front, lower)
  if (sn >= 0 && !stop) { const lt = t - saleT(sn) - 0.3; if (lt > 0 && lt < 0.5) { const P = BUYERS[(sn) % 4], x = 124 + lt * 120; sprite(lay(8), () => person(Object.assign({}, P, { x, gy: 214, f: 1, walk: tq * 2.4, look: 'happy', mouth: 'grin', hands: { fr: [x + 6, 186] }, hold: (hx, hy) => cerealBox(hx - 2, hy - 12, 8, 12, sn % 2 ? 'B' : 'A', t, { depth: 2 }) }))); } }
  // counter
  box(8, 168, 110, 38, R.WOOD, 2, { top: 3 }); for (let j = 174; j < 206; j += 8) rect(9, j, 108, 1, R.WOOD, 1);
  box(88, 154, 20, 14, R.STEEL, 2); withEm(() => rect(91, 157, 14, 4, R.HOOD, t > saleT(Math.max(0, sn)) + 0.5 && t < saleT(Math.max(0, sn)) + 0.7 ? 4 : 2));
  // the box sliding across the counter for each sale
  if (sn >= 0 && !stop) { const u = seg(t, saleT(sn), saleT(sn) + 0.28, ease.o); if (u < 1) cerealBox(lerp(60, 112, u), 156, 9, 12, sn % 2 ? 'B' : 'A', t, { depth: 2 }); }
  // display stack on the counter with the price tag
  cerealBox(11, 147, 13, 20, 'A', t, { depth: 3 }); cerealBox(74, 147, 11, 18, 'B', t, { depth: 3 });
  // coins pile on the counter as sales go; greys out on "wasn't"
  const pile = Math.min(9, Math.floor((cash(Math.min(t, K.but6)) / 0.62) * 9));
  for (let k = 0; k < pile; k++) { const cx0 = 40 + (k % 5) * 4 - Math.floor(k / 5) * 2, cy0 = 165 - Math.floor(k / 5) * 2; if (grey > 0.5) { rect(cx0 - 2, cy0 - 1, 5, 3, R.STEEL, 2); px(cx0 - 2, cy0 - 1, R.STEEL, 3); } else coin(cx0, cy0, 0.1 + k * 0.05, 3); }
  // coins fly into the cash meter
  for (let i = Math.max(0, sn - 1); i <= sn; i++) { const u = seg(t, saleT(i) + 0.28, saleT(i) + 0.6, ease.io); if (u > 0 && u < 1 && saleT(i) < K.but6) ui(() => coin(lerp(118, 64, u), lerp(160, 52, u) - Math.sin(u * Math.PI) * 22, t + i, 4)); }
  // $40 stamped on its word, $30,000 on its word (greys on "wasn't")
  const k40 = seg(t, K['404'] - ANT, K['404'] + 0.12, ease.back), o40 = seg(t, K.they5 - 0.1, K.they5 + 0.12, ease.i);
  ui(() => stamp('$40', 80, 66, 3, k40, o40));
  const k3 = seg(t, K['300005'] - ANT, K['300005'] + 0.12, ease.back), o3 = seg(t, K.the6c - 0.3, K.the6c, ease.i);
  ui(() => stamp('$30,000', 80, 66, 2, k3, o3, grey > 0.5 ? R.STEEL : R.HOOD, { r: grey > 0.5 ? R.STEEL : R.AMB }));
  if (k3 > 0.9 && t < K['300005'] + 0.6) ui(() => sparkleRing(80, 78, t, 56, 1, 7));
  // quest marker on "real win": the next door is to the right
  const qm = seg(t, K.real6 - ANT, K.real6 + 0.12, ease.back);
  if (qm > 0) ui(() => withEm(() => { const x = 132 + Math.round(Math.sin(t * 10) * 2), y = 118; for (let j = 0; j < 11; j++) for (let i = 0; i <= 5 - Math.abs(j - 5); i++) px(x + i, y + j, R.YEL, i === 0 ? 4 : 3); rect(x - 8, y + 4, 8, 3, R.YEL, 3); }));
  return { amb: -0.15, cool: 0.15, lights: [{ x: 60, y: 110, r: 70, k: 0.5 }, { x: 98, y: 158, r: 20, k: 0.4 }] };
}

// ------------------------------------------------------------------ scene: the one door that opens
const GOLD_X = 176; // world x of the door
function sceneDoor(t) {
  const camX = Math.round(kf(t, [[CUT.door, 40], [K.won6, 100, ease.o]]));
  corridor(t, camX); S.cx = camX;
  // the three doors that said no, still marked
  DOORS.forEach((dx) => { doorBack(dx, 196, 22, 44); doorSlab(dx, 196, 22, 44, 0); xStamp(dx + 11, 172, 7, 1); });
  const open = seg(t, K.won6 - ANT, K.won6 + 0.25, ease.o);
  doorBack(GOLD_X, 196, 24, 46, { light: true, frame: R.YEL });
  // the plate over the door: Y Combinator lit letter by letter
  const s = 'Y Combinator', pw = textW(s) + 10, plx = GOLD_X + 12 - camX - pw / 2;
  const nL = t < K.y6 - ANT ? 0 : Math.floor(clamp((t - K.y6 + ANT) / Math.max(0.2, K.combinator6e - K.y6)) * s.length + 0.001);
  S.cx = 0; box(plx, 130, pw, 13, R.INK, 1); for (let i = 0; i < s.length; i++) { const on = i < nL; text(s[i], plx + 5 + i * 8, 133, { r: on ? R.AMB : R.STEEL, l: on ? 4 : 1, em: on, sh: on ? [R.WOOD, 1] : undefined }); }
  S.cx = camX;
  const tq = step12(t), mentorOut = seg(t, K.over6 - 0.15, K.over6 + 0.2, ease.o), put = seg(t, K.put7 - ANT, K.put7 + 0.25, ease.o);
  if (open > 0.3) sprite(lay(3), () => person(Object.assign({}, MENTOR, { x: lerp(GOLD_X + 12, GOLD_X + 2, mentorOut), gy: 196 + Math.round(mentorOut * 10), f: -1, look: tq > K.over6 ? 'happy' : 'open', mouth: 'smile',
    hands: put > 0 && put < 1 ? { fr: [GOLD_X - 10, 196] } : tq > K.over6 && tq < K.put7 ? { fr: [GOLD_X - 8, 172] } : undefined })));
  doorSlab(GOLD_X, 196, 24, 46, open, { slab: R.YEL });
  if (open > 0) withEm(() => { for (let y = 197; y < 230; y++) { const sp = (y - 196) * 0.6; for (let x = GOLD_X - sp; x < GOLD_X + 24 + sp; x++) if (bay(Math.round(x - camX), y) < 0.35 * open * (1 - (y - 196) / 34)) px(x, y, R.AMB, 3); } });
  // founders walk in; the cereal held up on "cereal"; they celebrate on the $20,000
  const walkEnd = K.cereal6 - 0.05, fx = kf(tq, [[CUT.door, 70], [walkEnd, 140, ease.o]]), walking = tq < walkEnd;
  const up = seg(t, K.cereal6 - ANT, K.cereal6 + 0.15, ease.back), cheer = t > K['200007'];
  const jmp = (o) => { const u = ((tq - K['200007'] - o) % 0.5) / 0.5; return cheer && tq < K['200007'] + 1.5 ? -Math.round(Math.sin(u * Math.PI) * 5) : 0; };
  sprite(lay(1), () => person(Object.assign({}, FB, { x: fx - 18, gy: 206 + jmp(0.12), f: 1, walk: walking ? tq * 1.9 + 0.4 : null, look: cheer ? 'happy' : 'open', mouth: cheer ? 'grin' : 'smile', hands: cheer ? { fr: [fx - 12, 160 + jmp(0.12)] } : undefined })));
  sprite(lay(0), () => person(Object.assign({}, FA, { x: fx, gy: 206 + jmp(0), f: 1, walk: walking ? tq * 1.9 : null, look: cheer || up > 0 ? 'happy' : 'open', mouth: 'grin',
    hands: up > 0 && t < K.put7 ? { fr: [fx + 4, lerp(180, 160, up)], b: [fx - 2, lerp(186, 160, up)] } : cheer ? { fr: [fx + 6, 158 + jmp(0)] } : { fr: [fx + 7, 180] } })));
  if (t < K.put7) { const hx = up > 0 ? fx + 1 : fx + 5, hy = up > 0 ? lerp(180, 160, up) : 180; cerealBox(hx - 5, hy - 15, 11, 15, 'A', t, { depth: 2 }); if (up > 0.5 && t < K.cereal6 + 0.6) sparkleRing(hx, hy - 8, t, 12, 1, 5); }
  else { const bx = lerp(GOLD_X - 8, GOLD_X - 2, put); cerealBox(bx - 5, 179, 11, 15, 'A', t, { depth: 2 }); }
  // heart over the mentor on "over"
  const hk = seg(t, K.over6 - ANT, K.over6 + 0.15, ease.back);
  if (hk > 0 && t < K.put7) heart(GOLD_X - 1, 150 - Math.round(hk * 6), true);
  // the chest of $20,000
  if (put > 0) { const op2 = seg(t, K['200007'] - ANT, K['200007'] + 0.2, ease.back); chest(lerp(GOLD_X + 4, GOLD_X - 26, put), 206, op2, t);
    const bt = t - K['200007'] + ANT; if (bt > 0 && bt < 1.2) for (let k = 0; k < 10; k++) { const vx = (hash(k * 3) - 0.5) * 70, vy = -50 - hash(k * 7) * 50, x = GOLD_X - 26 + vx * bt, y = 190 + vy * bt + 110 * bt * bt; if (y < 206) coin(x, y, t + k * 0.13, 4); } }
  S.cx = 0;
  if (t < K.put7) nameTag(D.paul, GOLD_X - camX - 6, 104, GOLD_X - camX + 2, 160, t);
  ui(() => stamp('$20,000', 80, 66, 2, seg(t, K['200007'] - ANT, K['200007'] + 0.12, ease.back), 0, R.HOOD));
  if (t > K['200007'] && t < K['200007'] + 0.7) ui(() => sparkleRing(80, 78, t, 56, 1, 7));
  return { amb: -0.2, cool: 0.35, lights: [{ x: GOLD_X + 12 - camX, y: 176, r: 44, k: 0.3 + open * 1.0 }, { x: 40, y: 32, r: 40, k: 0.6 }, { x: 100, y: 32, r: 40, k: 0.6 }] };
}

// ------------------------------------------------------------------ scene: evolution, the air mattress becomes a house (Airbnb)
function sceneEvolve(t) {
  S.cx = 0; S.cy = 0;
  const t0 = K.that7, t1 = K.airbnb7 - ANT, done = t >= t1, cx = 80, cy = 150;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const d = Math.hypot(x - cx, (y - cy) * 0.85), ring = Math.floor((d - t * (done ? 40 : 24)) / 10) % 2 === 0; const l = clamp(Math.round(2.8 - d / 80 + (ring ? 0.5 : -0.3) + (bay(x, y) < 0.5 ? 0.3 : 0)), 0, 4); px(x, y, done ? R.DUSK : R.SKY, l); }
  // floor of light
  withEm(() => { for (let y = 196; y < 240; y++) for (let x = 0; x < W; x++) if (bay(x, y) < 0.5 - (y - 196) / 90) px(x, y, R.AMB, 1); });
  const u = clamp((t - t0) / Math.max(0.3, t1 - t0)), ph = Math.floor(Math.pow(u, 1.8) * 14) % 2;
  if (!done) { if (ph === 0) withEm(() => { const s = (fn) => fn(); s(() => { for (let j = 0; j < 12; j++) for (let i = 0; i < 64; i++) if (!((i === 0 || i === 63) && (j === 0 || j === 11))) px(cx - 32 + i, 182 - 12 + j, R.PAPER, j === 0 ? 4 : i % 10 === 5 ? 3 : 4); }); });
    else house(cx, 190, 1.4, 0, t, { sil: true });
    withEm(() => { for (let k = 0; k < 10; k++) { const a = (k / 10) * TAU + t * 3, r = 50 - u * 30; px(cx + Math.cos(a) * r, 168 + Math.sin(a) * r * 0.7, R.PAPER, 4); } }); }
  else { house(cx, 190, 1.4, 1, t); mattress(cx - 40, 192, 18, 1, R.TVC); mattress(cx + 22, 193, 18, 1, R.ROSE); }
  const fb = t - t1;
  if (done && fb < 0.6) sparkleRing(cx, 160, t, 46, 1, 8);
  // the founders cheer at the sides
  const tq = step12(t), j = (o) => (done && tq < t1 + 1.6 ? -Math.round(Math.abs(Math.sin((tq - t1 + o) * 7)) * 5) : 0);
  sprite(lay(0), () => person(Object.assign({}, FA, { x: 30, gy: 206 + j(0), f: 1, look: done ? 'happy' : 'wide', mouth: done ? 'grin' : 'o', hands: done ? { fr: [38, 160 + j(0)], b: [22, 162 + j(0)] } : undefined })));
  sprite(lay(1), () => person(Object.assign({}, FB, { x: 130, gy: 206 + j(0.2), f: -1, look: done ? 'happy' : 'wide', mouth: done ? 'grin' : 'o', hands: done ? { fr: [122, 160 + j(0.2)], b: [138, 162 + j(0.2)] } : undefined })));
  ui(() => stamp('Airbnb', 80, 68, 2, seg(t, K.airbnb7 - ANT, K.airbnb7 + 0.12, ease.back), 0, R.ROSE, { r: R.PAPER }));
  if (done && fb < 0.12) return { amb: 2, cool: 0 };
  return { amb: done ? 0 : -0.1, cool: done ? 0.05 : 0.3, lights: [{ x: cx, y: 165, r: 60, k: done ? 0.8 : 0.4 + 0.3 * ph }] };
}

// ------------------------------------------------------------------ scene: the lesson, a sale refills the hourglass
function sceneLesson(t) {
  S.cx = 0; S.cy = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const v = 0.4 + (y / H) * 1.6 + (Math.hypot(x - 80, y - 160) < 70 ? 0.6 : 0), fl = Math.floor(v); px(x, y, R.INK, clamp(fl + (bay(x, y) < v - fl ? 1 : 0), 0, 4)); }
  stars(t, 30, 110, 91);
  // plinth
  box(36, 196, 88, 8, R.WOOD, 3); rect(30, 204, 100, 3, R.WOOD, 1);
  const stall = t > K.stalls8 - ANT && t < K.cash8 + 0.1, refill = seg(t, K.cash8 + 0.05, K.time8e, ease.o);
  const top = lerp(kf(t, [[K.b[8], 0.22], [K.stalls8 - ANT, 0.08]]), 0.95, refill), bot = lerp(0.85, 0.2, refill);
  hourglass(80, 158, top, bot, !stall && top > 0.02, t);
  if (stall && Math.floor(t * 6) % 2 === 0) withEm(() => { rect(112, 128, 3, 8, R.RED, 4); rect(112, 138, 3, 2, R.RED, 4); });
  // "sell something": a box goes over a small counter and turns into a coin; "cash": the coin drops into the glass
  const sk = seg(t, K.sell8 - ANT, K.sell8 + 0.15, ease.back), turn = seg(t, K.something8, K.something8e), drop = seg(t, K.cash8 - ANT, K.cash8 + 0.15, ease.i);
  box(126, 184, 30, 12, R.WOOD, 2, { top: 2 });
  if (sk > 0 && turn < 1) { S.dis = turn; cerealBox(134, 184 - Math.round(16 * sk), 11, 16, 'B', t, { depth: 2 }); S.dis = 0; }
  if (turn > 0 && drop < 1) { const x = lerp(140, 80, drop), y = lerp(170, 124, drop) - Math.sin(drop * Math.PI) * 30; coin(x, y, t, 4); if (turn < 1) sparkle(140, 172, turn); }
  if (drop >= 1 && t < K.cash8 + 0.6) sparkleRing(80, 130, t, 18, 1, 6);
  if (refill > 0) withEm(() => { for (let k = 0; k < 12; k++) { const a = (k / 12) * TAU + t, r0 = 34, r1 = 38 + (Math.floor(t * 6 + k) % 3); line(80 + Math.cos(a) * r0, 158 + Math.sin(a) * r0 * 1.1, 80 + Math.cos(a) * r1, 158 + Math.sin(a) * r1 * 1.1, R.AMB, k % 2 ? 2 : 3); } });
  // the lesson, typed on a wood tablet
  dbox(D.lesson, t, 58, { r: R.WOOD, col: (i) => (i >= 2 ? R.AMB : R.PAPER) });
  return { amb: 0, cool: 0.2, lights: [{ x: 80, y: 158, r: 40, k: 0.5 + refill * 0.6 }] };
}

// ------------------------------------------------------------------ scene: a bakery gets found, answers every customer and books the job
function breadSign(x, y, w, lit, t) {
  withEm(() => { const cx = x + Math.round(w / 2), on = lit > 0.5 && hash(Math.floor(t * 12) * 3) > 0.05, c = on ? R.AMB : R.INK, l = on ? 4 : 2;
    for (let i = -12; i <= 4; i++) { const hgt = Math.round(Math.sqrt(Math.max(0, 1 - ((i + 4) / 8.5) ** 2)) * 4); px(cx + i - 4, y + 8 - hgt, c, l); px(cx + i - 4, y + 9, c, l - 1); }
    for (let k = 0; k < 3; k++) line(cx - 12 + k * 5, y + 7, cx - 10 + k * 5, y + 4, c, l - 1);
    ell(cx + 12, y + 7, 3, 3, on ? R.PAPER : R.INK, l); rect(cx + 16, y + 6, 2, 2, on ? R.PAPER : R.INK, l); });
}
function streetFloor(t) {
  for (let x = 0; x < W; x++) { for (let y = 206; y < 216; y++) px(x, y, R.STEEL, y === 206 ? 4 : (bay(x, y) < 0.25 ? 2 : 3) - ((x + (y > 210 ? 6 : 0)) % 12 === 0 ? 1 : 0)); px(x, 216, R.STEEL, 1); for (let y = 217; y < 330; y++) px(x, y, R.FLOOR, (bay(x, y) < 0.2 ? 2 : 1) + (hash2(x >> 2, y >> 2) > 0.92 ? 1 : 0)); }
}
// small interface icons (no words): a web form, a chat bubble, a ringing call
const sq = (x0, y0, k) => (x, y, w, h, r, l) => rect(x0 + x * k, y0 + y * k, w * k, h * k, r, l);
function formIcon(x, y, k = 1) { const P = sq(x, y, k); P(0, 0, 14, 12, R.PAPER, 4); P(13, 1, 1, 11, R.PAPER, 2); P(2, 2, 10, 2, R.STEEL, 3); P(2, 5, 10, 2, R.STEEL, 3); P(7, 8, 5, 2, R.HOOD, 3); }
function chatIcon(x, y, t, k = 1) { const P = sq(x, y, k); P(1, 0, 12, 9, R.TVC, 3); P(0, 1, 14, 7, R.TVC, 3); P(1, 0, 12, 1, R.TVC, 4); P(2, 9, 2, 1, R.TVC, 3); P(1, 10, 1, 1, R.TVC, 3); for (let i = 0; i < 3; i++) P(3 + i * 3, 4, 2, 1, R.PAPER, Math.floor(t * 6) % 3 === i ? 4 : 2); }
function callIcon(x, y, t, ringing, k = 1) { const jx = ringing ? (Math.floor(t * 24) % 2 ? 1 : -1) : 0, P = sq(x + jx, y, k); P(1, 3, 4, 4, R.HOOD, 4); P(9, 3, 4, 4, R.HOOD, 4); P(3, 1, 8, 3, R.HOOD, 3); P(3, 1, 8, 1, R.HOOD, 4);
  if (ringing) for (const s2 of [-1, 1]) for (let q = 0; q < 2; q++) { const lx = s2 < 0 ? x - 2 - q * 3 : x + 14 * k + 1 + q * 3; line(lx, y + 2 + (Math.floor(t * 12) % 2), lx + s2, y + 9, R.PAPER, 4 - q); } }
function checkMark(x, y, k) { if (k <= 0) return; const n = Math.round(k * 6); for (let i = 0; i < n; i++) { const xx = i < 2 ? x + i : x + i, yy = i < 2 ? y + i : y + 2 - (i - 2); px(xx, yy, R.HOOD, 4); px(xx, yy + 1, R.HOOD, 3); } }
function sceneBusier(t, forLock = 0) {
  S.cx = 0; S.cy = 0;
  const night = forLock ? 1 : seg(t, K.phone9, K.busierca9 + 0.5) * 0.85;
  for (let y = 0; y < 206; y++) for (let x = 0; x < W; x++) { const g = y / 206, v = lerp(1 + g * 3, g * 2.2, night), fl = Math.floor(v), fr = v - fl; S.cur[y * W + x] = ((night > bay(x + 1, y) * 0.999 + 0.0005 ? R.SKY : R.DAY) * 8 + clamp(fl + (bay(x, y) < fr ? 1 : 0), 0, 4) + 1); }
  if (night > 0.3) stars(t, Math.round(night * 40), 140, 71);
  if (night > 0.2) shEll(140, lerp(150, 88, night), 6, 6, R.PAPER, 3, { lx: 0.6, ly: -0.5 });
  else withEm(() => { for (let j = -7; j <= 7; j++) for (let i = -7; i <= 7; i++) if (i * i + j * j < 50) px(150 + i, 40 + j + night * 120, R.AMB, 4); });
  for (let k = 0; k < 7; k++) { const hx0 = k * 28 - 10, hh = 40 + Math.floor(hash(k * 5) * 22), c = [R.BLUE, R.HOOD, R.WALL, R.WOOD][k % 4]; for (let j = 0; j < hh; j++) for (let i = 0; i < 24; i++) px(hx0 + i, 206 - j, c, i < 2 ? 2 : 1); for (let i = -2; i < 26; i++) for (let j = 0; j < 8; j++) if (Math.abs(i - 12) < 14 - j * 1.6) px(hx0 + i, 206 - hh - j, R.WALL, j === 0 ? 1 : 2); withEm(() => { for (let w = 0; w < 2; w++) rect(hx0 + 5 + w * 10, 206 - hh + 12, 4, 5, R.AMB, night > 0.4 && hash(k * 3 + w) > 0.3 ? 3 : 1); }); }
  streetFloor(t);
  const lit = seg(t, K.system9 - ANT, K.system9 + 0.25);
  shopFront(14, 206, 96, 'bakery', Math.max(lit, 0.2), t, { h: 84, wall: R.WOOD, awn: R.HOOD, sign: (x, y, w) => breadSign(x, y, w, lit, t),
    display: (x, y, w, h) => { for (let k = 0; k < 4; k++) { const bx = x + 4 + k * 12; ell(bx + 4, y + h - 6, 4, 2, R.WOOD, 4); px(bx + 3, y + h - 7, R.YEL, 4); } rect(x + 2, y + h - 3, w - 4, 1, R.PAPER, 3); } });
  // the owner: worried while money is tight, then the phone in hand once leads are sent to it
  const tq = step12(t), tight = t < K.busier9, hasPhone = t > K.sent9 - 0.1, tap = t > K.follow9 - ANT && t < K.follow9 + 0.3;
  const OX = 70;
  sprite(lay(0), () => person(Object.assign({}, BAKER, { x: OX, gy: 206, f: 1, look: tight ? (t > K.customer9 ? 'wide' : 'open') : hasPhone ? 'open' : 'happy', mouth: tight ? (t > K.customer9 ? 'o' : 'frown') : 'smile', brow: tight ? -1 : 1,
    hands: hasPhone ? { fr: [OX + 8, 170 + (tap ? 2 : 0)], b: [OX + 5, 174] } : undefined,
    hold: hasPhone ? (x, y) => { box(x - 1, y - 9, 6, 10, R.INK, 2); withEm(() => rect(x, y - 8, 4, 7, R.TVC, Math.floor(t * 8) % 2 && t < K.follow9 ? 4 : 3)); } : undefined })));
  // "every customer counts": one walk-in, a coin pops over them
  if (t > K.every9 - 0.4 && t < K.busier9 + 0.3) { const ux = kf(tq, [[K.every9 - 0.4, 170], [K.counts9, 104]]), w = tq < K.counts9; S.dis = seg(t, K.busier9, K.busier9 + 0.3);
    sprite(lay(2), () => person(Object.assign({}, BUYERS[1], { x: ux, gy: 210, f: -1, walk: w ? tq * 2 : null, look: 'open', mouth: 'smile' }))); S.dis = 0;
    const ck = seg(t, K.customer9 - ANT, K.customer9 + 0.15, ease.back); if (ck > 0 && t < K.busier9) coin(ux, 152 - Math.round(ck * 6), t, 4); }
  if (!forLock && t < K.busier9 - 0.05) dbox(D.busier, t, 62, { close: K.busier9 - 0.17 });
  S.dis = forLock;
  // "catches each one": an inbox window opens; form, chat and call land in it on their words
  const win = seg(t, K.catches9 - ANT, K.catches9 + 0.12, ease.back) * (1 - seg(t, K.sent9 + 0.35, K.sent9 + 0.55));
  const items = [['form', K.form9], ['chat', K.chat9], ['call', K.call9]];
  const ans = (i) => seg(t, K.answered9 - ANT + i * 0.1, K.answered9 + 0.12 + i * 0.1, ease.back), sav = seg(t, K.saved9 - ANT, K.saved9 + 0.3);
  const fly = (i) => seg(t, K.sent9 - ANT + i * 0.08, K.phone9 + i * 0.08, ease.io);
  const WX = 22, WY = 62, rowY = (i) => WY + 13 + i * 26;
  if (win > 0) {
    const hh = Math.max(6, Math.round(92 * Math.min(1, win)));
    uiBox(WX, WY + Math.round(46 - hh / 2), 116, hh, { r: R.BLUE });
    if (win > 0.9) withEm(() => { // net: a ring that catches (drawn as an open ring icon in the header)
      ell(WX + 10, WY + 7, 3, 3, R.AMB, 4); ell(WX + 10, WY + 7, 1, 1, R.BLUE, 1);
      if (t < K.catches9 + 0.5) sparkleRing(WX + 58, WY + 46, t, 44, 1, 5);
    });
  }
  items.forEach(([kind, w], i) => {
    const inn = seg(t, w - ANT, w + 0.15, ease.back); if (inn <= 0 || win < 0.9 && fly(i) <= 0) return;
    const f = fly(i); if (f >= 1) return;
    const x0 = WX + 8 + Math.round((1 - inn) * 60), y0 = rowY(i);
    const x = lerp(x0, 104, ease.i(f)), y = lerp(y0, 120 + i * 15, f) - Math.sin(f * Math.PI) * 10, kk = f > 0.5 ? 1 : 2;
    withEm(() => {
      if (f === 0) { rect(WX + 5, y0 - 2, 106, 24, R.BLUE, 2); if (sav > 0) rect(WX + 5, y0 - 2, 2, 24, R.YEL, 4); }
      if (kind === 'form') formIcon(x, y, kk); else if (kind === 'chat') chatIcon(x, y, t, kk); else callIcon(x, y + 2, t, ans(i) <= 0 && f === 0, kk);
      if (f === 0) {
        // answered: a reply line and a check; saved: the row is filed (a folder tab and a sweep)
        const a = ans(i); if (a > 0) { rect(WX + 40, y0 + 6, Math.round(34 * Math.min(1, a)), 2, R.PAPER, 4); rect(WX + 40, y0 + 11, Math.round(22 * Math.min(1, a)), 2, R.PAPER, 3); checkMark(WX + 98, y0 + 7, a); checkMark(WX + 99, y0 + 7, a); }
        if (sav > 0) { const sy = WY + 8 + sav * 80; if (Math.abs(sy - y0 - 10) < 12) rect(WX + 5, Math.round(sy), 106, 1, R.YEL, 4); rect(WX + 80, y0 + 5, 11, 9, R.YEL, sav > 0.3 ? 3 : 1); rect(WX + 80, y0 + 3, 5, 2, R.YEL, sav > 0.3 ? 4 : 1); }
      }
    });
  });
  // "sent to your phone": a phone screen pops beside the owner with the three leads; "follow up": a reply goes out, then Booked
  const ph = seg(t, K.sent9 + 0.1, K.phone9 + 0.15, ease.back);
  if (ph > 0) {
    const pw = 44, phh = 76, px0 = 96, py0 = 108 + Math.round((1 - Math.min(1, ph)) * 10);
    withEm(() => {
      box(px0, py0, pw, phh, R.INK, 2, { right: 2 }); rect(px0 + 16, py0 + 2, 12, 1, R.INK, 0);
      for (let j = 0; j < phh - 10; j++) for (let i = 0; i < pw - 6; i++) px(px0 + 3 + i, py0 + 5 + j, R.TVC, clamp(Math.round(1 + (bay(i, j) < 0.2 ? 1 : 0) - j * 0.01), 0, 4));
      items.forEach(([kind], i) => { const a = seg(t, K.phone9 - 0.1 + i * 0.08, K.phone9 + 0.1 + i * 0.08, ease.back); if (a <= 0) return; const ry = py0 + 9 + i * 15, rx = px0 + 5 + Math.round((1 - a) * 20);
        rect(rx, ry, pw - 10, 12, R.PAPER, 4); if (kind === 'form') formIcon(rx + 1, ry); else if (kind === 'chat') chatIcon(rx + 1, ry + 1, t); else callIcon(rx + 1, ry + 2, t, false);
        rect(rx + 18, ry + 3, 14, 1, R.STEEL, 2); rect(rx + 18, ry + 6, 10, 1, R.STEEL, 2); });
      const fu = seg(t, K.follow9 - ANT, K.up9e + 0.1, ease.o);
      if (fu > 0) { const by = py0 + 55; rect(px0 + 12, by, 26, 9, R.HOOD, 3); px(px0 + 36, by + 9, R.HOOD, 3); for (let k = 0; k < 3; k++) px(px0 + 18 + k * 5, by + 4, R.PAPER, 4);
        const ax = lerp(px0 + 38, 176, fu); for (let k = 0; k < 6; k++) px(ax - k, by - 6 - Math.round(Math.sin(fu * Math.PI) * 6), R.AMB, 4 - (k >> 1)); }
    });
    const bt = t - (K.up9e + 0.15);
    if (bt > 0) { const pop = seg(bt, 0, 0.15, ease.back), y = 92 - Math.round(pop * 4); uiBox(98, y, 62, 15, { r: R.HOOD }); text('Booked', 104, y + 4, { r: R.PAPER, l: 4, sh: [R.INK, 0] }); if (bt < 0.4) sparkleRing(129, y + 7, t, 18, 1, 6);
      if (bt < 0.8) ui(() => { const cu = clamp(bt / 0.7); coin(lerp(128, 64, ease.io(cu)), lerp(y - 4, 52, ease.io(cu)) - Math.sin(cu * Math.PI) * 20, t, 4); }); }
    if (t > K.phone9 - 0.05 && t < K.phone9 + 0.5) sparkleRing(118, 146, t, 30, 1, 6);
  }
  S.cx = 0; S.dis = 0;
  return { amb: lerp(0.15, -0.5, night) - forLock * 0.6, cool: lerp(0.05, 0.45, night), lights: [{ x: 62, y: 175, r: 56, k: lit * 1.1 }, { x: 118, y: 146, r: 30, k: ph > 0 ? 0.7 : 0 }] };
}

// ------------------------------------------------------------------ the Busier lockup, crisp at full resolution
function lockup(t) {
  const k = OW / 1080, lt = t - CUT.lock;
  if (lt < 0) return;
  const a = sm(clamp(lt / 0.35));
  const g = ctx.createRadialGradient(480 * k, 760 * k, 60 * k, 480 * k, 760 * k, 900 * k);
  g.addColorStop(0, `rgba(8,10,26,${0.86 * a})`); g.addColorStop(1, `rgba(8,10,26,${0.62 * a})`);
  ctx.fillStyle = g; ctx.fillRect(0, 0, OW, OH);
  ctx.save(); ctx.scale(k, k);
  const cx = 480, cy = 720, D0 = 150, ringIn = ease.o3(clamp((lt - 0.05) / 0.5));
  ctx.font = '600 150px Inst'; const tw = ctx.measureText('Busier').width;
  const gap = 38, total = D0 + gap + tw, x0 = cx - total / 2, rcx = x0 + D0 / 2, sw = D0 * 0.18, rr = D0 / 2 - sw / 2;
  const breathe = 1 + 0.02 * Math.sin(lt * 2.2);
  ctx.lineWidth = sw; ctx.strokeStyle = '#2f7df6'; ctx.lineCap = 'butt';
  ctx.beginPath(); ctx.arc(rcx, cy, rr * breathe, -Math.PI / 2, -Math.PI / 2 + TAU * ringIn); ctx.stroke();
  const nIn = ease.back(clamp((lt - 0.45) / 0.3)), pulse = 1 + 0.08 * Math.sin(lt * 3.2);
  if (nIn > 0) { const nx = rcx + Math.cos(-Math.PI / 4) * rr * breathe, ny = cy + Math.sin(-Math.PI / 4) * rr * breathe;
    ctx.fillStyle = 'rgba(121,180,255,0.22)'; ctx.beginPath(); ctx.arc(nx, ny, sw * 1.15 * nIn * pulse, 0, TAU); ctx.fill();
    ctx.fillStyle = '#79b4ff'; ctx.beginPath(); ctx.arc(nx, ny, sw * 0.72 * nIn, 0, TAU); ctx.fill(); }
  const wIn = ease.o3(clamp((lt - 0.15) / 0.45));
  ctx.globalAlpha = wIn; ctx.fillStyle = '#ffffff'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
  ctx.fillText('Busier', x0 + D0 + gap, cy + 6 + (1 - wIn) * 24);
  const t2 = ease.o3(clamp((lt - 0.4) / 0.45)), t3 = ease.o3(clamp((lt - 0.6) / 0.45));
  ctx.textAlign = 'center';
  ctx.globalAlpha = t2; ctx.font = '500 58px Inst'; ctx.fillStyle = '#e8eefc'; ctx.fillText('More booked customers.', cx, cy + 150 + (1 - t2) * 18);
  ctx.globalAlpha = t3; ctx.font = '600 52px Inst'; ctx.fillStyle = '#79b4ff'; ctx.fillText('busier.ca', cx, cy + 232 + (1 - t3) * 18);
  ctx.restore(); ctx.globalAlpha = 1;
}

// ------------------------------------------------------------------ frame
const SCENES = { hook: sceneHook, apt: sceneApt, hall: sceneHall, tv: sceneTV, craft: sceneCraft, shop: sceneShop, door: sceneDoor, evolve: sceneEvolve, lesson: sceneLesson,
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
  const ev = [[K.kept2, 2, 0.15], [K.saying2, 2, 0.15], [K.no2, 3, 0.2], [K.maxed2, 2, 0.25], [K['404'], 1, 0.12], [K['300005'], 1, 0.15], [K['200007'], 2, 0.25], [K.airbnb7 - ANT, 2, 0.3], [K['20081'], 1, 0.12]];
  for (const [s, amp, d] of ev) if (t >= s && t < s + d) a = Math.max(a, amp * (1 - (t - s) / d));
  if (a <= 0) return [0, 0];
  const f = Math.floor(t * 30); return [Math.round((hash(f * 3) - 0.5) * 2 * a), Math.round((hash(f * 7 + 1) - 0.5) * 2 * a)];
}
function mask(type, x, y, p) {
  if (type === 'diamond') { const cxl = (x % 12) - 6, cyl = (y % 12) - 6; const d = (Math.abs(cxl) + Math.abs(cyl)) / 12; const wave = (x / 180) * 0.5 + (y / 320) * 0.5; return d < p * 2 - wave; }
  if (type === 'iris') { return Math.hypot(x - 80, (y - 150) * 0.9) / 200 < p; }
  if (type === 'blinds') { return ((y % 16) / 16) < p * 1.4 - (x / 180) * 0.4; }
  if (type === 'wipe') { return x / 180 + (bay(x, y) - 0.5) * 0.15 < p * 1.3 - 0.15; }
  return p >= 0.5;
}
function frame(i, t) {
  t = Math.min(t, DUR - 1e-4);
  const name = sceneAt(t);
  let trans = null;
  for (const [n, c] of PLAN) { if (c > 0 && t >= c - TW / 2 && t < c + TW / 2 && TRANS[n] !== 'none') { const idx = PLAN.findIndex((p) => p[0] === n); trans = { from: PLAN[idx - 1][0], to: n, p: (t - (c - TW / 2)) / TW, type: TRANS[n] }; } }
  if (trans && trans.type !== 'flash') {
    renderScene(trans.from, t, imgA); renderScene(trans.to, t, imgB);
    const A = imgA.data, B = imgB.data;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (mask(trans.type, x, y, trans.p)) { const o = (y * W + x) * 4; A[o] = B[o]; A[o + 1] = B[o + 1]; A[o + 2] = B[o + 2]; }
  } else {
    renderScene(name, t, imgA);
    if (trans && trans.type === 'flash') { const fl = 1 - Math.abs(trans.p - 0.5) * 2; const A = imgA.data; for (let o = 0; o < A.length; o += 4) { A[o] = lerp(A[o], 255, fl * 0.85); A[o + 1] = lerp(A[o + 1], 244, fl * 0.85); A[o + 2] = lerp(A[o + 2], 224, fl * 0.85); } }
  }
  sctx.putImageData(imgA, 0, 0);
  const [dx, dy] = shakeAt(t), s = OW / W;
  ctx.imageSmoothingEnabled = false; ctx.fillStyle = '#0b0a16'; ctx.fillRect(0, 0, OW, OH);
  ctx.drawImage(sc, 0, 0, W, H, Math.round(dx * s), Math.round(dy * s), OW, OH);
  lockup(t);
}

window.KF = { width: OW, height: OH, fps: 30, duration: DUR, canvas, render: (i, t) => frame(i, t) };
window.KF_READY = true;
