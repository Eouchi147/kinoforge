// main.js: "Fifty million, no thanks" (Blockbuster and Netflix, 2000) as a pixel strategy game with a boss.
// 180x320 indexed buffer, lit per pixel, scaled 6x nearest neighbour. Engine, figure, dialogue helpers and the lockup are
// copied from stories/shopify/video; the levels, sprites, palette and transitions are new for this story.
// Every action is keyed to a word of ../timeline.json (looked up by text and beat), so a re-voice re-times the film.
// Levels: boss screen (the giant, the small item, $50 million) > strategy map (founders march to Dallas) > the map pulls
// back as the giant's territory floods the continent > the throne room (the offer, the NO, the laughter) > growth level
// (envelopes fly to homes, the aisles empty, the health bar drains to 2010) > pathfinding lesson > Busier night > lockup.
import { W, H, R, S, main, lay, clamp, lerp, hash, hash2, bay, bay2, sm, ease, seg, kf, px, get, shade, rect, line, ell, shEll, box, fillPoly, limb,
  withEm, beginLayer, endLayer, sprite, resolve, initFont, text, textW, wrap, rgbOf, ui, uiBuf, resolveUI } from './engine.js';
import { person, sparkle, sparkleRing, uiBox, banner, skyGrad, stars, REED, MARC, EXEC, CUST, tapeCase, tapeKing, mapStore, mapDepot,
  envelope, house, phone, checkMark, coin, selBox, hpBar, handCursor, shakeIcon, moon } from './sprites.js';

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
  if (!m[n]) throw new Error(`word not found: ${txt} in beat ${beat}`);
  return m[n];
}
const K0 = { b: TL.beats.map((b) => b.start), be: TL.beats.map((b) => b.end) };
const keyList = {
  0: ['2000', 'blockbuster', 'could', 'bought', 'netflix', '$50 million'],
  1: ['netflix', 'founders', 'reed', 'hastings', 'marc', 'randolph', 'went', 'dallas', 'meet', 'blockbuster'],
  2: ['blockbuster', 'had', 'almost', 'nine', 'thousand', 'stores', 'netflix', 'small', 'losing', 'money'],
  3: ['they', 'offered', 'sell', '$50 million', 'blockbusters', 'chief', 'executive', 'john', 'antioco', 'said', 'no'],
  4: ['netflix', 'later', 'nearly', 'laughed', 'out', 'room'],
  5: ['netflix', 'kept', 'growing', 'in', '2010', 'blockbuster', 'filed', 'bankruptcy'],
  6: ['lesson', 'customers', 'move', 'whatever', 'easiest'],
  7: ['can', 'customers', 'reach', 'book', 'phone', 'night', 'busier', 'one', 'system', 'makes', 'easy', 'fast', 'website', 'online', 'booking',
    'real', 'open', 'times', 'chat', 'answers', 'while', 'sleep', 'busierca'],
};
for (const b in keyList) for (const k of keyList[b]) { const w = word(k, +b); const id = norm(k) + b; K0[id] = w.start; K0[id + 'e'] = w.end; }
{ const a = word('a', 7, 0); K0.aWeb7 = a.start; const c = word('a', 7, 1); K0.aChat7 = c.start; const n = word('and', 7, 1); K0.andChat7 = n.start; }
// a key that was never looked up is a bug, never a silent NaN: throw loudly
const K = new Proxy(K0, { get(o, p) { if (typeof p === 'string' && !(p in o)) throw new Error(`timeline key missing: K.${p}`); return o[p]; } });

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
  const sw = subwords(beat, a, b); if (o.upper) sw.forEach((w) => (w.s = w.s.toUpperCase())); if (o.strip) sw.forEach((w) => (w.s = w.s.replace(/[,]$/, '')));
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
  const tot = d.times.flat(), cnt = tot.filter((x) => x <= t).length;
  if (cnt > 0 && cnt < tot.length && Math.floor(t * 8) % 2 === 0) { let li = 0, acc = 0; while (li < d.lines.length - 1 && acc + d.lines[li].length < cnt) { acc += d.lines[li].length; li++; } const xx = (o.center ? Math.round(o.center - textW(d.lines[li]) / 2) : x) + (cnt - acc) * 8; withEm(() => rect(xx, y + li * lh + 6, 6, 1, R.MINT, 4)); }
  return cnt >= tot.length;
}
// a dialogue window that opens with a quick vertical grow, types its lines, and closes on o.close
function dbox(d, t, y, o = {}) { ui(() => dbox_(d, t, y, o)); }
function dbox_(d, t, y, o = {}) {
  const open = seg(t, d.t0 - 0.12, d.t0 + 0.02, ease.o), lh = o.lh || 10, h = d.lines.length * lh + 9;
  const x = o.x ?? 14, w = o.w ?? 132; if (open <= 0) return;
  if (o.close !== undefined && t > o.close) { const c = 1 - seg(t, o.close, o.close + 0.1); if (c <= 0) return; uiBox(x, y + h / 2 - (h * c) / 2, w, Math.max(5, Math.round(h * c)), { r: o.r }); return; }
  const hh = Math.max(5, Math.round(h * open)); uiBox(x, y + Math.round(h / 2 - hh / 2), w, hh, { r: o.r });
  if (open >= 1) drawLines(d, (o.tx ?? x + 6), y + 5, t, o);
}

// ------------------------------------------------------------------ words on screen (all from the timeline)
const D = {
  stores: dialog(2, 'almost', 'stores.', 15, { upper: true, strip: true }),
  small: dialog(2, 'Netflix', 'money.', 15, { upper: true }),
  offer: dialog(3, 'They', '$50 million.', 15),
  title: dialog(3, 'chief', 'Antioco,', 15, { upper: true, strip: true }),
  laughed: dialog(4, 'nearly', 'room.', 15),
  ask: dialog(7, 'Can', 'night?', 15),
  lessonH: dialog(6, 'The', 'lesson:', 15, { upper: true }),
  lesson: dialog(6, 'customers', 'easiest.', 15),
  reed: dialog(1, 'Reed', 'Hastings', 15, { upper: true }),
  marc: dialog(1, 'Marc', 'Randolph', 15, { upper: true }),
};
// the single words used as labels, spelled from the timeline (strip trailing punctuation, keep the shown spelling)
const WD = (txt, beat, n = 0) => word(txt, beat, n).w.replace(/[.,:?]+$/, '');
const L = {
  y2000: WD('2000', 0), bb: WD('Blockbuster', 0).toUpperCase(), nf: WD('Netflix', 0).toUpperCase(), price: WD('$50 million', 0).toUpperCase(),
  dallas: WD('Dallas', 1).toUpperCase(), y2010: WD('2010', 5), bankrupt: WD('bankruptcy', 5).toUpperCase(), no: WD('no', 3).toUpperCase(),
  web: `${WD('fast', 7)} ${WD('website', 7)}`, book: `${WD('online', 7)} ${WD('booking', 7)}`, open: `${WD('open', 7)} ${WD('times', 7)}`,
  chat: WD('chat', 7), sleep: `${WD('while', 7)} ${WD('you', 7, 2)} ${WD('sleep', 7)}`,
};

// ------------------------------------------------------------------ scene plan (cuts on beat starts)
const CUT = { map: K.b[1], throne: K.b[3], growth: K.b[5], lesson: K.b[6], busier: K.b[7], lock: K.busierca7 - 0.1 };
const PLAN = [['hook', 0], ['map', CUT.map], ['throne', CUT.throne], ['growth', CUT.growth], ['lesson', CUT.lesson], ['busier', CUT.busier]];
const TRANS = { map: 'fog', throne: 'blinds', growth: 'fog', lesson: 'blinds', busier: 'fog' };
const TW = 0.24; // transition length, centred on the cut
function sceneAt(t) { let s = PLAN[0][0]; for (const [n, c] of PLAN) if (t >= c) s = n; return s; }
const step12 = (t) => Math.floor(t * 12) / 12; // characters animate on twos

// ------------------------------------------------------------------ shared: the giant's health bar with its name
function bossBar(t, v, ghost, y = 50, o = {}) {
  ui(() => {
    uiBox(16, y - 3, 128, 26, { flat: true, r: R.INK });
    // the giant's portrait: its store-front face; the eyes go out at zero
    const fx = 20, fy = y, dead = v <= 0.001;
    withEm(() => {
      rect(fx, fy + 2, 18, 17, R.WALL, 2); for (let i = 0; i < 18; i++) px(fx + i, fy + 4, Math.floor(i / 2) % 2 ? R.CREAM : R.VIO, 3);
      for (let i = 0; i < 18; i += 3) px(fx + i, fy + 1, R.VIO, 4);
      for (const ex of [fx + 3, fx + 11]) { if (dead) { px(ex, fy + 8, R.STEEL, 3); px(ex + 3, fy + 11, R.STEEL, 3); px(ex + 3, fy + 8, R.STEEL, 3); px(ex, fy + 11, R.STEEL, 3); px(ex + 1, fy + 9, R.STEEL, 3); px(ex + 2, fy + 10, R.STEEL, 3); px(ex + 2, fy + 9, R.STEEL, 3); px(ex + 1, fy + 10, R.STEEL, 3); }
        else { rect(ex, fy + 8, 4, 4, R.AMB, v < 0.25 && Math.floor(t * 8) % 2 ? 2 : 4); px(ex + (ex < fx + 8 ? 3 : 0), fy + 8, R.WALL, 2); } }
      rect(fx + 5, fy + 14, 8, dead ? 1 : 3, R.INK, 0);
    });
    const flash = o.flash && Math.floor(t * 10) % 2 === 0;
    text(L.bb, 44, y + 2, { r: flash ? R.PAPER : R.VIO, l: 4, sh: [R.INK, 0] });
    hpBar(44, y + 12, 94, v, ghost, t, R.VIO);
    // the year as a badge under the bar, stamped on its word
    if (o.year) { const [s, t0] = o.year, a = seg(t, t0 - ANT, t0 + 0.12, ease.back); if (a > 0) {
      const w = textW(s) + 10, bx = 144 - w, by = y + 25 - Math.round((1 - a) * 6); uiBox(bx, by, w, 15, { flat: true, r: R.RUST });
      text(s, bx + 5, by + 4, { r: R.AMB, l: 4, sh: [R.INK, 0] }); if (t < t0 + 0.45) sparkleRing(bx + w / 2, by + 7, t, w / 2 + 3, 1, 5); } }
  });
}
function stamp(s, cx, y, t, t0, o = {}) { // a word stamped in with a bounce and a sparkle ring
  const a = seg(t, t0 - ANT, t0 + 0.12, ease.back); if (a <= 0) return;
  const sc = o.sc || 1, k = 1 + (1 - a) * 0.8;
  text(s, cx, y - Math.round((1 - a) * 6), { center: true, sc, sy: Math.max(1, Math.round(sc * k)), r: o.r ?? R.AMB, l: 4, sh: [R.INK, 0], ol: [R.INK, 0] });
  if (t < t0 + 0.45) sparkleRing(cx, y + 4 * sc, t, 10 + textW(s, sc) / 2, 1, 5, o.spark ?? R.AMB);
}

// ------------------------------------------------------------------ scene 0: the boss screen at dusk (frame 0 is the hook)
function parkingFloor(t, y0, hz = 196, tint = R.FLOOR) {
  // asphalt in perspective with painted bay lines receding to a vanishing point
  for (let y = y0; y < H; y++) { const d = (y - hz + 6) / (H - hz); for (let x = 0; x < W; x++) {
    const wx = (x - 90) / Math.max(0.05, d), wz = 1 / Math.max(0.05, d);
    const lineX = Math.abs(((wx % 36) + 36) % 36 - 18) < 0.9 / Math.max(0.2, d) && Math.floor(wz * 3) % 2 === 0;
    const crack = hash2(Math.floor(wx / 3), Math.floor(wz * 8)) > 0.97;
    let l = 1 + (bay(x, y) < d * 0.5 ? 1 : 0); if (crack) l = 0;
    px(x, y, lineX ? R.CREAM : tint, lineX ? clamp(Math.round(1 + d * 2), 0, 3) : l);
  } }
}
function duskSky(t, y1 = 200) {
  S.cx = 0; S.cy = 0; skyGrad(0, y1, R.DUSK, 0, 3.4);
  stars(t, 34, 110, 5);
  moon(150, 34, 5);
  // far skyline of store roofs with tiny lit windows
  for (let k = -1; k < 14; k++) { const bx = k * 14 + Math.floor(hash(k * 3 + 9) * 5), bw = 10 + Math.floor(hash(k * 5 + 2) * 6), bh = 14 + Math.floor(hash(k * 7 + 1) * 26);
    for (let j = 0; j < bh; j++) for (let i = 0; i < bw; i++) px(bx + i, y1 - j, R.VIO, i === 0 ? 2 : 1);
    withEm(() => { for (let j = 4; j < bh - 2; j += 4) for (let i = 2; i < bw - 1; i += 3) if (hash2(k * 17 + i, j) > 0.6) px(bx + i, y1 - bh + j, R.AMB, 2); }); }
}
function sceneHook(t) {
  const tq = step12(t);
  duskSky(t, 206);
  parkingFloor(t, 206, 200);
  // dust kicked up when the giant stomps on its name
  const stompT = K.blockbuster0;
  const stomp = t > stompT - ANT && t < stompT + 0.25 ? Math.sin(((t - stompT + ANT) / 0.32) * Math.PI) : 0;
  // the giant: reaches for the small item on "bought", stops short, pulls back
  const reach = kf(t, [[K.bought0 - 0.1, 0], [K.netflix0 + 0.1, 0.78, ease.o3], [K['50million0e'] + 0.15, 0.78], [K['50million0e'] + 0.55, 0.15]]);
  sprite(lay(0), () => tapeKing(98, 238 - Math.round(stomp * 3), tq, { reach, look: reach > 0.3 ? -2 : 0, eyes: 'angry', mouth: t > K['50million0'] && t < K['50million0e'] + 0.2 ? 0.4 : 0 }), R.INK, 0);
  // the dust ring on the stomp
  if (t > stompT && t < stompT + 0.6) { const u = (t - stompT) / 0.6; withEm(() => { for (let k = 0; k < 24; k++) { const a = Math.PI + (k / 23) * Math.PI; px(98 + Math.cos(a) * (20 + u * 60), 236 + Math.sin(a) * u * 10 - 20 * u + 30 * u * u, R.CREAM, u < 0.5 ? 3 : 2); } }); }
  // the small item: a mint pedestal with an envelope on it, its name above (already there on frame 0)
  const ix = 30, iy = 206, hov = Math.round(Math.sin(t * 3) * 1.5), glow = seg(t, K.netflix0 - ANT, K.netflix0 + 0.2);
  box(ix - 10, iy, 22, 8, R.MINT, 1); rect(ix - 10, iy, 22, 1, R.MINT, 3); box(ix - 8, iy + 8, 18, 18, R.MINT, 1); rect(ix - 8, iy + 25, 18, 1, R.INK, 0);
  envelope(ix - 5, iy - 12 + hov);
  sparkleRing(ix, iy - 10 + hov, t, 11, 0.7 + glow * 0.3, 4, R.MINT);
  const lights = [{ x: ix, y: iy - 8, r: 20, k: 0.5 + glow * 0.5 }, { x: 98, y: 130, r: 46, k: 0.5 }];
  ui(() => {
    // name tag over the item
    const nw = textW(L.nf) + 10; uiBox(ix - 10, iy - 58, nw, 15, { flat: true, r: R.INK }); text(L.nf, ix - 5, iy - 54, { r: R.MINT, l: 4, sh: [R.INK, 0] });
    withEm(() => { for (let y = iy - 43; y < iy - 16; y += 2) px(ix, y, R.MINT, 3); });
    // the price tag drops on "$50 million"
    const pa = seg(t, K['50million0'] - ANT, K['50million0'] + 0.18, ease.bounce);
    if (pa > 0) {
      const tw = textW(L.price) + 14, tx = 20, ty = iy - 40 - Math.round((1 - pa) * 24);
      uiBox(tx, ty, tw, 17, { flat: true, r: R.RUST }); withEm(() => { ell(tx + 6, ty + 8, 1, 1, R.INK, 0); });
      text(L.price, tx + 10, ty + 5, { r: R.PAPER, l: 4, sh: [R.INK, 0] });
      if (t < K['50million0'] + 0.6) sparkleRing(tx + tw / 2, ty + 8, t, tw / 2 + 4, 1, 6);
    }
  });
  bossBar(t, 1, 1, 52, { flash: t > stompT - ANT && t < stompT + 0.4, year: [L.y2000, K['20000']] });
  console_(t, 'hook', null);
  return { amb: -0.15, cool: 0.25, lights, bg: [R.DUSK, 0] };
}

// ------------------------------------------------------------------ scene 1+2: the strategy map (march to Dallas, then the pull-back)
const DALLAS = [290, 522], START = [160, 440];
const ROUTE = [[160, 440], [180, 452], [204, 468], [228, 476], [250, 498], [272, 514]];
function routeAt(u) { const n = ROUTE.length - 1, f = clamp(u) * n, i = Math.min(n - 1, Math.floor(f)), r = f - i; return [lerp(ROUTE[i][0], ROUTE[i + 1][0], r), lerp(ROUTE[i][1], ROUTE[i + 1][1], r)]; }
function landE(wx, wy) {
  const dx = (wx - 270) / 236, dy = (wy - 480) / 392, d = Math.sqrt(dx * dx + dy * dy);
  const n = Math.sin(wx * 0.021 + 1.3) * Math.sin(wy * 0.017 + 0.4) * 0.12 + Math.sin(wx * 0.052 + wy * 0.031) * 0.05 + Math.sin(wy * 0.011 - wx * 0.007) * 0.08;
  return 1 - d + n;
}
// stores of the giant: seeded land points, ranked by distance from Dallas (spawn order)
const STORES = [];
for (let i = 0; STORES.length < 720 && i < 6000; i++) { const wx = 30 + hash(i * 3 + 1) * 480, wy = 40 + hash(i * 7 + 2) * 880; if (landE(wx, wy) < 0.04) continue; if (Math.hypot(wx - START[0], wy - START[1]) < 26) continue; STORES.push({ wx, wy, d: Math.hypot(wx - DALLAS[0], wy - DALLAS[1]) + hash(i * 11) * 60 }); }
const DMAX = Math.max(...STORES.map((s) => s.d)); STORES.sort((a, b) => a.d - b.d);
function storeSpawn(i) { const r = STORES[i].d / DMAX; if (r < 0.09) return K.meet1; return lerp(K.had2, K.stores2e, clamp((r - 0.09) / 0.91)); }
function mapCam(t) {
  const z = seg(t, K.b[2] - 0.05, K.stores2e, ease.io);
  const push = seg(t, K.b[1] - 0.2, K.b[2], ease.o); // a slow push-in while they march
  const s = lerp(lerp(0.66, 0.72, push), 0.34, z);
  const cx = lerp(225 + Math.sin(t * 0.4) * 1.5, 270, z), cy = lerp(482, 476, z);
  return { s, cx, cy };
}
const MCY = 150; // screen y of the camera centre (the console takes the bottom)
const toS = (cam, wx, wy) => [(wx - cam.cx) * cam.s + 90, (wy - cam.cy) * cam.s + MCY];
function fogAt(wx, wy, t) {
  // fog of war: the route is explored as the founders walk; Dallas lifts on "meet"; all of it clears in the pull-back
  const clear = seg(t, K.b[2], K.thousand2, ease.io); if (clear >= 1) return 0;
  let f = 1;
  const u = seg(t, K.went1 - ANT, K.b[2] - 0.25, ease.io);
  for (let k = 0; k <= 6; k++) { const p = routeAt(Math.min(u, k / 6)); const d = Math.hypot(wx - p[0], wy - p[1]); f = Math.min(f, clamp((d - 40) / 22)); }
  const dl = 70 * seg(t, K.meet1 - ANT, K.meet1 + 0.6, ease.o); f = Math.min(f, clamp((Math.hypot(wx - DALLAS[0], wy - DALLAS[1]) - dl) / 16));
  return f * (1 - clear);
}
function territory(t) { return seg(t, K.had2 - ANT, K.stores2e, ease.io); }
function mapTerrain(t, cam) {
  const terr = territory(t), TR = terr * (DMAX * 0.95) + (t > K.meet1 ? 26 * seg(t, K.meet1, K.meet1 + 0.5) : 0);
  for (let y = 0; y < 252; y++) for (let x = 0; x < W; x++) {
    const wx = cam.cx + (x - 90) / cam.s, wy = cam.cy + (y - MCY) / cam.s;
    const e = landE(wx, wy); let r, l;
    if (e < 0) { // sea with drifting glints
      r = R.SEA; l = e < -0.08 ? 1 : 2; if (hash2(Math.floor(wx / 3 + t * 2), Math.floor(wy / 2)) > 0.985) l = 4; else if (bay(x, y) < 0.12 && e > -0.03) l = 3;
    } else if (e < 0.018) { r = R.CREAM; l = 3; }
    else {
      const hgt = e + Math.sin(wx * 0.09) * Math.cos(wy * 0.08) * 0.05 + Math.sin(wx * 0.23 + wy * 0.19) * 0.02;
      r = R.OCH; l = hgt > 0.42 ? 4 : hgt > 0.22 ? 3 : 2; if (bay(x, y) < 0.18) l = Math.max(1, l - 1);
      const riv = Math.abs(wx - (205 + Math.sin(wy * 0.02) * 38 + Math.sin(wy * 0.053) * 9)); if (riv < 2.2 && wy > 140 && wy < 860) { r = R.SEA; l = 3; }
      else if (hash2(Math.floor(wx / 4), Math.floor(wy / 4)) > 0.93 && hgt > 0.2) { r = R.PINE; l = 2; }
      // the giant's territory: violet land, bright border
      const dd = Math.hypot(wx - DALLAS[0], wy - DALLAS[1]) + Math.sin(wx * 0.07 + wy * 0.05) * 12;
      if (dd < TR) { if (dd > TR - 2.4 / cam.s) { r = R.VIO; l = 4; } else { r = R.VIO; l = clamp(l - 1, 1, 3); } }
    }
    // the fog of war
    const f = fogAt(wx, wy, t);
    if (f > 0 && bay(x, y) < f) { const cl = Math.sin(wx * 0.06 + t * 0.5) * Math.sin(wy * 0.05 - t * 0.3) + Math.sin(wx * 0.13 - wy * 0.09 + t) * 0.4; const base = e < 0 ? 0 : 1; r = R.INK; l = clamp(base + (cl > 0.6 ? 1 : 0) - (cl < -0.3 ? 1 : 0), 0, 2); }
    px(x, y, r, l);
  }
}
function miniUnit(x, y, o, ph, big = false) { // a small game unit: 7 x 10, or 10 x 15 when big; (x, y) top centre
  x = Math.round(x); y = Math.round(y); const st = ph === null || ph === undefined ? 0 : (Math.floor(ph * 4) % 2);
  if (!big) {
    ell(x, y + 8, 3, 1, R.INK, 0);
    px(x - 1, y + 6 + st, o.pants ?? R.INK, 2); px(x + 1, y + 7 - st, o.pants ?? R.INK, 2);
    rect(x - 2, y + 3, 5, 4, o.top, 3); rect(x + 1, y + 3, 1, 4, o.top, 2);
    rect(x - 1, y, 3, 3, o.skin, 3); rect(x - 1, y, 3, 1, o.hairR, 2); return;
  }
  ell(x, y + 14, 5, 1.5, R.INK, 0);
  rect(x - 3, y + 10 + st, 2, 4 - st, o.pants ?? R.INK, 2); rect(x + 1, y + 10 + (1 - st), 2, 3 + st, o.pants ?? R.INK, 2);
  rect(x - 4, y + 5, 8, 6, o.top, 3); rect(x + 2, y + 5, 2, 6, o.top, 2); rect(x - 4, y + 5, 8, 1, o.top, 4);
  rect(x - 5, y + 6 + st, 1, 4, o.top, 2); rect(x + 4, y + 7 - st, 1, 4, o.top, 2);
  rect(x - 2, y, 5, 5, o.skin, 3); rect(x - 2, y, 5, 2, o.hairR, 2); px(x + 2, y + 4, o.skin, 2);
  if (o.glasses) { px(x - 1, y + 2, R.INK, 0); px(x + 1, y + 2, R.INK, 0); }
}
function hqIcon(x, y, t, lit = 1) { // the giant's headquarters on the map: a fortress of a store with chasing bulbs
  x = Math.round(x); y = Math.round(y);
  for (const gx of [x - 7, x, x + 7]) for (let j = 0; j < 5; j++) for (let i = -(4 - j); i <= 4 - j; i++) px(gx + i, y - 14 + j + (gx === x ? -2 : 0), R.VIO, i < 0 ? 4 : 3);
  box(x - 11, y - 10, 23, 12, R.VIO, 2); rect(x - 11, y - 10, 23, 2, R.CREAM, 3);
  for (let i = 0; i < 23; i += 2) px(x - 11 + i, y - 9, R.VIO, 3);
  withEm(() => { for (let i = 0; i < 6; i++) px(x - 10 + i * 4, y - 11, (i + Math.floor(t * 8)) % 3 ? R.AMB : R.STEEL, 4); rect(x - 7, y - 6, 5, 4, R.AMB, Math.round(2 + lit)); rect(x + 3, y - 6, 5, 4, R.AMB, Math.round(2 + lit)); });
  rect(x - 2, y - 5, 5, 7, R.INK, 1);
}
function mapLabel(s, cx, y, t, t0, col = R.PAPER, back = R.INK) { // pops in on its word
  const a = seg(t, t0 - ANT, t0 + 0.14, ease.back); if (a <= 0) return;
  const w = textW(s) + 8, h = Math.max(4, Math.round(13 * a)), x = Math.round(clamp(cx - w / 2, 18, 142 - w));
  uiBox(x, y + Math.round((13 - h) / 2), w, h, { flat: true, r: back }); if (a > 0.9) text(s, x + 4, y + 3, { r: col, l: 4, sh: [R.INK, 0] });
}
function console_(t, sc, cam) {
  // the RTS command console along the bottom (no words in it): minimap, portrait, command buttons
  S.cx = 0; S.cy = 0;
  for (let y = 252; y < H; y++) for (let x = 0; x < W; x++) px(x, y, R.STEEL, y === 252 ? 4 : y === 253 ? 3 : ((x + y) % 23 === 0 ? 1 : 2));
  for (let x = 4; x < W; x += 20) { px(x, 257, R.STEEL, 4); px(x, 314, R.STEEL, 4); }
  // minimap (34 x 56): land, the giant's stores, the founders' camp, the camera's view
  const mx = 8, my = 258, mw = 34, mh = 56; box(mx - 2, my - 2, mw + 4, mh + 4, R.INK, 1);
  withEm(() => {
    for (let j = 0; j < mh; j++) for (let i = 0; i < mw; i++) { const wx = (i + 0.5) / mw * 540, wy = (j + 0.5) / mh * 960, e = landE(wx, wy); px(mx + i, my + j, e < 0 ? R.SEA : R.OCH, e < 0 ? 1 : (e > 0.3 ? 3 : 2)); }
    for (let i = 0; i < STORES.length; i++) if (t > storeSpawn(i) && (sc !== 'map' || t >= K.meet1)) px(mx + STORES[i].wx / 540 * mw, my + STORES[i].wy / 960 * mh, R.VIO, 4);
    px(mx + START[0] / 540 * mw, my + START[1] / 960 * mh, R.MINT, 4); px(mx + START[0] / 540 * mw + 1, my + START[1] / 960 * mh, R.MINT, 4);
    if (cam) { const vw = 180 / cam.s / 540 * mw, vh = 252 / cam.s / 960 * mh, vx = mx + (cam.cx - 90 / cam.s) / 540 * mw, vy = my + (cam.cy - MCY / cam.s) / 960 * mh;
      for (let i = 0; i <= vw; i++) { px(clamp(vx + i, mx, mx + mw - 1), clamp(vy, my, my + mh - 1), R.PAPER, 4); px(clamp(vx + i, mx, mx + mw - 1), clamp(vy + vh, my, my + mh - 1), R.PAPER, 4); }
      for (let j = 0; j <= vh; j++) { px(clamp(vx, mx, mx + mw - 1), clamp(vy + j, my, my + mh - 1), R.PAPER, 4); px(clamp(vx + vw, mx, mx + mw - 1), clamp(vy + j, my, my + mh - 1), R.PAPER, 4); } }
  });
  // portrait: the selected unit (the founders, later the giant's head when it is in view)
  const pxx = 50, pyy = 260; box(pxx - 2, pyy - 2, 40, 36, R.INK, 1); withEm(() => rect(pxx, pyy, 36, 32, R.SEA, 1));
  const giant = sc === 'hook' || (sc === 'map' && t > K.meet1 && t < K.netflix2);
  S.clip = [pxx, pyy, pxx + 36, pyy + 32];
  if (giant) { withEm(() => { rect(pxx + 4, pyy + 6, 28, 26, R.WALL, 2); for (let i = 0; i < 28; i++) px(pxx + 4 + i, pyy + 9, Math.floor(i / 3) % 2 ? R.CREAM : R.VIO, 3); rect(pxx + 8, pyy + 13, 7, 5, R.AMB, 4); rect(pxx + 21, pyy + 13, 7, 5, R.AMB, 4); rect(pxx + 11, pyy + 22, 14, 4, R.INK, 0); }); }
  else { const tq = step12(t); person(Object.assign({}, REED, { x: pxx + 11, gy: pyy + 50, f: 1, look: Math.floor(tq * 12) % 37 === 2 ? 'blink' : 'open', mouth: 'smile' })); person(Object.assign({}, MARC, { x: pxx + 27, gy: pyy + 52, f: -1, look: 'open', mouth: t > K.losing2 ? 'frown' : 'smile' })); }
  S.clip = null;
  // coins of the selected side: drain on "losing money"
  const lose = seg(t, K.losing2 - ANT, K.money2e + 0.3);
  for (let k = 0; k < 5; k++) { if (k >= Math.round(5 - lose * 4.4)) continue; coin(pxx + 4 + k * 7, 302, t + k * 0.1, 3); }
  // command buttons 3 x 2 (icons: move, guard, mail, coin, disc, eye); the live order lights up
  const live = sc === 'map' ? (t > K.went1 - ANT && t < K.b[2] - 0.2 ? 0 : t > K.losing2 - ANT ? 3 : t > K.had2 ? 5 : -1) : -1;
  for (let k = 0; k < 6; k++) {
    const bx = 96 + (k % 3) * 26, by = 262 + Math.floor(k / 3) * 25, on = k === live && Math.floor(t * 4) % 2 === 0;
    box(bx, by, 22, 21, on ? R.MINT : R.WALL, on ? 3 : 2);
    withEm(() => { const cx = bx + 11, cy = by + 10, c = on ? R.INK : R.PAPER, l = on ? 1 : 3;
      if (k === 0) { line(cx - 5, cy + 4, cx + 4, cy - 5, c, l); line(cx + 4, cy - 5, cx, cy - 5, c, l); line(cx + 4, cy - 5, cx + 4, cy - 1, c, l); }
      if (k === 1) { for (let j = -5; j <= 5; j++) for (let i = -4; i <= 4; i++) if (Math.abs(i) <= 4 - Math.max(0, j - 1) * 0.8) px(cx + i, cy + j, c, j < -3 || Math.abs(i) > 3 - Math.max(0, j - 1) * 0.8 ? l : l - 1); }
      if (k === 2) { rect(cx - 5, cy - 3, 11, 7, c, l); line(cx - 5, cy - 3, cx, cy + 1, c, l - 1); line(cx + 5, cy - 3, cx, cy + 1, c, l - 1); }
      if (k === 3) { ell(cx, cy, 4, 4, R.YEL, on ? 2 : 3); rect(cx - 1, cy - 2, 2, 5, R.YEL, on ? 1 : 2); }
      if (k === 4) { ell(cx, cy, 5, 5, R.DISC, 3); ell(cx, cy, 1, 1, R.INK, 1); px(cx - 2, cy - 3, R.PAPER, 4); }
      if (k === 5) { for (let i = -5; i <= 5; i++) { const hgt = Math.round(Math.sqrt(Math.max(0, 25 - i * i)) * 0.5); px(cx + i, cy - hgt, c, l); px(cx + i, cy + hgt, c, l); } ell(cx, cy, 2, 2, c, l); }
    });
  }
}
function sceneMap(t) {
  const cam = mapCam(t), tq = step12(t);
  S.cx = 0; S.cy = 0;
  mapTerrain(t, cam);
  // the founders' camp and the route (revealed as they walk)
  const u = seg(t, K.went1 - ANT, K.b[2] - 0.25, ease.io);
  const [csx, csy] = toS(cam, START[0], START[1]); mapDepot(csx - 2, csy - 2);
  if (t > K.went1 - ANT && t < K.b[2] + 0.4) withEm(() => { for (let k = 0; k <= 60; k++) { const uk = k / 60; const p = routeAt(uk), [sx, sy] = toS(cam, p[0], p[1]); const ahead = uk > u; if (k % 3 === 0) px(sx, sy, R.MINT, ahead ? 2 : 4); } });
  // the giant's stores spread out from Dallas
  for (let i = 0; i < STORES.length; i++) { const sp = storeSpawn(i); if (t < sp) continue; const st = STORES[i], [sx, sy] = toS(cam, st.wx, st.wy); if (sx < -4 || sy < -4 || sx > 184 || sy > 252) continue; if (fogAt(st.wx, st.wy, t) > 0.5) continue;
    const a = seg(t, sp, sp + 0.15, ease.back), pop = a < 1 ? Math.round((1 - a) * -3) : 0;
    if (cam.s > 0.55) mapStore(sx - 2, sy - 3 + pop, 1); else withEm(() => { px(sx, sy + pop, R.VIO, 4); px(sx + 1, sy + pop, R.AMB, a < 1 ? 4 : 2); if (cam.s > 0.45) px(sx, sy - 1 + pop, R.VIO, 3); }); }
  // Dallas: the giant's headquarters (under the fog until "meet")
  const [dx, dy] = toS(cam, DALLAS[0], DALLAS[1]);
  const hqA = seg(t, K.meet1 - ANT, K.meet1 + 0.3, ease.back);
  if (hqA > 0) { S.dis = 1 - clamp(hqA * 1.3); sprite(lay(2), () => hqIcon(dx, dy + Math.round((1 - hqA) * -6), t), R.INK, 0); S.dis = 0; }
  // the waypoint marker at Dallas, clicked on "went"
  const wpA = t > K.went1 - ANT && t < K.b[2] - 0.2;
  if (wpA) withEm(() => { const ph = ((t - K.went1) * 2) % 1; const r = 3 + ph * 7; for (let k = 0; k < 20; k++) { const a = (k / 20) * TAU; px(dx - 6 + Math.cos(a) * r, dy + 6 + Math.sin(a) * r * 0.55, R.MINT, ph < 0.6 ? 4 : 2); } px(dx - 6, dy + 6, R.MINT, 4); });
  // the founders (two units), walking on twos
  if (t < K.b[2] + 0.6) {
    const p = routeAt(seg(tq, K.went1 - ANT, K.b[2] - 0.25, ease.io)), [ux, uy] = toS(cam, p[0], p[1]), walking = tq > K.went1 && tq < K.b[2] - 0.25;
    const a = seg(t, K.b[1] - 0.05, K.b[1] + 0.2, ease.back);
    if (a > 0) {
      withEm(() => { for (const ox of [-7, 6]) for (let k = 0; k < 16; k++) { const an = (k / 16) * TAU; px(ux + ox + Math.cos(an) * 6, uy + 14 + Math.sin(an) * 2, R.MINT, 3); } });
      sprite(lay(0), () => { miniUnit(ux - 7, uy - Math.round((1 - a) * 6), REED, walking ? tq * 2 : null, true); miniUnit(ux + 6, uy + 1 - Math.round((1 - a) * 6), MARC, walking ? tq * 2 + 0.5 : null, true); });
      // selection bracket dragged around them on "founders"
      const sel = seg(t, K.founders1 - ANT, K.founders1 + 0.2, ease.o);
      if (sel > 0 && cam.s > 0.6) selBox(ux - 15, uy - 4, lerp(ux - 13, ux + 14, sel), lerp(uy - 2, uy + 18, sel), t);
    }
    // name tags typed on the names (hidden once they start to walk far)
    if (cam.s > 0.6) {
      ui(() => {
        const tagOut = K.dallas1 + 0.1;
        for (const [d, yy, hx] of [[D.reed, uy - 38, ux - 7], [D.marc, uy - 22, ux + 6]]) {
          if (t < d.t0 - 0.1 || t > tagOut + 0.1) continue;
          const op = seg(t, d.t0 - 0.1, d.t0 + 0.04, ease.o) * (1 - seg(t, tagOut, tagOut + 0.1));
          const w = textW(d.lines[0]) + 8, x = Math.round(clamp(ux - w / 2, 18, 142 - w));
          withEm(() => { for (let y = yy + 13; y < uy - 2; y += 2) px(hx, y, R.MINT, 3); });
          uiBox(x, yy, w, Math.max(4, Math.round(13 * op)), { flat: true, r: R.INK }); if (op >= 1) drawLines(d, x + 4, yy + 3, t, { col: () => R.MINT });
        }
        // team label on "Netflix" (beat start)
        if (t < K.reed1 - 0.1) mapLabel(L.nf, ux, uy - 22, t, K.netflix1, R.MINT);
      });
    }
  }
  ui(() => {
    // DALLAS pin and the giant's name on "meet Blockbuster"
    if (cam.s > 0.6) { mapLabel(L.dallas, dx, dy + 8, t, K.dallas1, R.PAPER); if (t < K.b[2] + 0.5) mapLabel(L.bb, dx, dy - 46, t, K.blockbuster1, R.VIO); }
    // the store count, typed from the narration
    if (t > D.stores.t0 - 0.15 && t < K.netflix2 - 0.05) dbox(D.stores, t, 52, { x: 14, w: 132 });
    if (t > D.small.t0 - 0.15) dbox(D.small, t, 52);
  });
  // "Netflix was small": a ping on the tiny camp, far away in the violet; coins fall out on "losing money"
  if (t > K.netflix2 - ANT) {
    const ph = ((t - K.netflix2) * 1.4) % 1;
    withEm(() => { for (const r0 of [ph, (ph + 0.5) % 1]) { const r = 3 + r0 * 16; for (let k = 0; k < 28; k++) { const a = (k / 28) * TAU; px(csx + Math.cos(a) * r, csy + Math.sin(a) * r, R.MINT, r0 < 0.5 ? 4 : 2); } } });
    selBox(csx - 8, csy - 8, csx + 8, csy + 8, t);
    const smA = seg(t, K.small2 - ANT, K.small2 + 0.2, ease.back);
    if (smA > 0) withEm(() => { const pulse = 1 + Math.round(Math.sin(t * 8)); ell(csx, csy, 1 + pulse * 0.5, 1 + pulse * 0.5, R.MINT, 4); });
    if (t > K.losing2 - ANT) for (let k = 0; k < 8; k++) { const ag = ((t - K.losing2) * 1.2 + k / 8) % 1, cxk = csx + (hash(k * 5) - 0.5) * 14 * ag, cyk = csy + 2 + ag * 26 + ag * ag * 20; if (t - K.losing2 + ANT < k * 0.06) continue; coin(Math.round(cxk), Math.round(cyk), t + k * 0.2, ag > 0.6 ? 2 : 3); }
  }
  console_(t, 'map', cam);
  const lights = [{ x: dx, y: dy - 6, r: 30, k: 0.6 * hqA * (1 - seg(t, K.b[2], K.stores2)) }];
  return { amb: 0, cool: 0.1 + seg(t, K.netflix2, K.netflix2 + 0.4) * 0.25, lights, bg: [R.SEA, 0] };
}

// ------------------------------------------------------------------ scene 3+4: the throne room (the offer, the NO, the laughter)
function throneRoom(t, shake) {
  S.cx = 0; S.cy = 0;
  // back wall: tall shelves of tapes in violet light, a marquee frieze of bulbs
  for (let y = 0; y < 150; y++) for (let x = 0; x < W; x++) px(x, y, R.VIO, y < 20 ? 1 : (x % 30 < 2 ? 1 : 2));
  for (let col = 0; col < 6; col++) { const x0 = col * 30 + 3; for (let sh = 0; sh < 6; sh++) { const y0 = 24 + sh * 21; rect(x0, y0 + 17, 25, 2, R.WOOD, 2); for (let k = 0; k < 8; k++) { const h = 12 + Math.floor(hash2(col * 13 + k, sh) * 4); tapeCase(x0 + k * 3, y0 + 17 - h, 3, h, [R.VIO, R.RUST, R.SEA, R.OCH, R.ROSE][Math.floor(hash2(col + k * 7, sh * 3) * 5)], 2, 1); } } }
  withEm(() => { for (let i = 0; i < 45; i++) { const on = (i + Math.floor(t * 6)) % 4 !== 0; px(2 + i * 4, 12, on ? R.AMB : R.STEEL, on ? 4 : 1); } });
  for (let x = 0; x < W; x++) { px(x, 10, R.VIO, 4); px(x, 14, R.VIO, 3); }
  // floor: checkered tiles in perspective, a carpet runner up the middle
  for (let y = 150; y < H; y++) { const d = (y - 144) / (H - 144); for (let x = 0; x < W; x++) {
    const wx = (x - 90) / d, wz = 1 / d; const chk = (Math.floor(wx / 22) + Math.floor(wz * 4)) % 2 === 0; const carpet = Math.abs(wx) < 26;
    let r = chk ? R.WALL : R.INK, l = chk ? 2 : 1; if (carpet) { r = R.RUST; l = Math.abs(wx) > 22 ? 3 : 1 + (bay(x, y) < 0.3 ? 1 : 0); }
    if (y > 151 && !carpet && hash2(x, Math.floor(wz * 40)) > 0.995) l = 3;
    px(x, y, r, l);
  } }
  for (let x = 0; x < W; x++) px(x, 150, R.VIO, 3);
}
function sceneThrone(t) {
  const tq = step12(t);
  const laughing = seg(t, K.laughed4 - ANT, K.laughed4 + 0.15) * (1 - seg(t, K.b[5] - 0.1, K.b[5]));
  const smug = t > K.no3 && t < K.laughed4;
  const shakeX = laughing > 0 ? Math.round(Math.sin(t * 40) * laughing) : 0;
  throneRoom(t, shakeX);
  // the giant at the back, looking down at the offer, then laughing
  sprite(lay(0), () => tapeKing(98, 214, tq, { laugh: laughing > 0 ? laughing : (smug ? 0.12 : 0), eyes: smug && !laughing ? 'smug' : 'angry', look: t < K.blockbusters3 ? -3 : 2, shake: shakeX }), R.INK, 0);
  // the executive in front of it, at the right
  const exLaugh = laughing > 0;
  const shakeHead = t > K.said3 - ANT && t < K.no3e + 0.2 ? Math.round(Math.sin(t * 30) * 1.5) : 0;
  sprite(lay(1), () => person(Object.assign({}, EXEC, { x: 128, gy: 220 + (exLaugh ? -Math.round(Math.abs(Math.sin(t * 15)) * 2) : 0), f: -1, headDx: shakeHead,
    look: exLaugh ? 'happy' : (smug ? 'open' : 'open'), mouth: exLaugh ? 'open' : (t > K.no3 - ANT ? 'flat' : 'flat'), brow: t > K.said3 && !exLaugh ? -1 : 0, angry: t > K.said3 - ANT && t < K.no3e + 0.4,
    hands: exLaugh ? { fr: [121, 196], b: [134, 198] } : (t > K.no3 - ANT && t < K.no3e + 0.5 ? { fr: [114, 178] } : undefined) })), R.INK, 0);
  // the founders at the left; Marc holds out the offer on "offered"; they are laughed out of the room
  const push = seg(t, K.out4 - ANT, K.room4e + 0.15, ease.i), pushX = -push * 90, tumble = push > 0 ? Math.round(Math.sin(t * 25) * 2) : 0;
  const offer = t > K.offered3 - ANT && t < K.blockbusters3 + 0.3, oA = seg(t, K.offered3 - ANT, K.offered3 + 0.25, ease.back);
  const worried = t > K.no3 - ANT;
  sprite(lay(2), () => {
    person(Object.assign({}, REED, { x: 30 + pushX, gy: 222 + tumble, f: 1, look: worried ? 'wide' : 'open', mouth: worried ? 'o' : 'smile', crouch: push * 0.5, lean: push > 0 ? -3 : 0 }));
    person(Object.assign({}, MARC, { x: 52 + pushX, gy: 222 - tumble, f: 1, look: worried ? 'wide' : 'open', mouth: worried ? 'o' : 'smile', crouch: push * 0.5, lean: push > 0 ? -3 : 0,
      hands: offer ? { fr: [64 + pushX, 192 - Math.round(oA * 4)] } : undefined, hold: offer ? (x, y) => envelope(x - 3, y - 9) : undefined }));
  }, R.INK, 0);
  if (offer && oA > 0.5) sparkleRing(66, 182, t, 9, 1, 4, R.MINT);
  // laughter shock rings from the giant's mouth, pushing them out
  if (laughing > 0) withEm(() => { for (let k = 0; k < 3; k++) { const ph = (t * 2.2 + k / 3) % 1; const r = 8 + ph * 70; for (let i = 0; i < 26; i++) { const a = Math.PI * 0.55 + (i / 25) * Math.PI * 0.9; const x = 98 + Math.cos(a) * r, y = 128 + Math.sin(a) * r * 0.8; if (y > 130) px(x, y, R.CREAM, ph < 0.5 ? 4 : 2); } } });
  // dust as they tumble out
  if (push > 0) withEm(() => { for (let k = 0; k < 10; k++) { const ag = ((t * 3 + k / 10) % 1); px(40 + pushX + 20 - ag * 20 + hash(k) * 10, 220 - ag * 8, R.CREAM, ag < 0.5 ? 3 : 2); } });
  // words: the offer, the title and name, the quote
  dbox(D.offer, t, 50, { close: K.blockbusters3 - 0.05 });
  if (t > D.title.t0 - 0.15) {
    dbox(D.title, t, 50, { close: D.laughed.t0 - 0.2 });
    if (t > D.title.t0 + 0.2 && t < D.laughed.t0 - 0.2) ui(() => withEm(() => { for (let y = 80; y < 170; y += 3) px(lerp(118, 128, (y - 80) / 90), y, R.PAPER, 3); }));
  }
  if (t > D.laughed.t0 - 0.15) dbox(D.laughed, t, 50);
  // the choice: the deal (a handshake) or NO; the cursor drops to NO on "said", confirms on "no"
  const cOpen = seg(t, K.antioco3 + 0.2, K.antioco3 + 0.35, ease.o), cClose = seg(t, K.no3e + 0.45, K.no3e + 0.6);
  if (cOpen > 0 && cClose < 1) ui(() => {
    const x = 86, y = 132, w = 54, h = 42, k = cOpen * (1 - cClose), hh = Math.max(5, Math.round(h * k));
    uiBox(x, y + Math.round((h - hh) / 2), w, hh, { r: R.INK });
    if (k < 1) return;
    shakeIcon(x + 18, y + 7, 3);
    const conf = t > K.no3 - ANT, fl = conf && t < K.no3 + 0.35 && Math.floor(t * 14) % 2 === 0;
    text(L.no, x + 20, y + 26, { r: conf ? (fl ? R.PAPER : R.RED) : R.PAPER, l: 4, sh: [R.INK, 0], sy: conf ? 1 : 1 });
    const cy = lerp(y + 8, y + 25, seg(t, K.said3 - ANT, K.said3 + 0.12, ease.o)) + (conf && t < K.no3 + 0.1 ? 1 : 0);
    handCursor(x + 5 + (Math.floor(t * 3) % 2), Math.round(cy));
    if (conf && t < K.no3 + 0.5) sparkleRing(x + 28, y + 30, t, 14, 1, 6, R.RED);
  });
  // the big red NO stamp over the deal on confirm
  const stA = seg(t, K.no3 - ANT, K.no3 + 0.1, ease.back), stOut = seg(t, K.no3e + 0.4, K.no3e + 0.6);
  if (stA > 0 && stOut < 1) ui(() => { S.dis = stOut; text(L.no, 60, 92 - Math.round((1 - stA) * 10), { center: true, sc: 3, r: R.RED, l: 3, grad: true, sh: [R.INK, 0], ol: [R.INK, 0], shd: 2 }); S.dis = 0; });
  // a door at the left edge: it slams on "room"
  const door = seg(t, K.room4 - ANT, K.room4 + 0.12, ease.o);
  S.cx = 0; if (door > 0) { const w = Math.round(30 * door); box(0, 120, w, 102, R.WOOD, 2); for (let j = 124; j < 220; j += 12) rect(2, j, Math.max(0, w - 4), 1, R.WOOD, 1); withEm(() => px(w - 4, 172, R.YEL, 4)); }
  const lights = [{ x: 98, y: 120, r: 60, k: 0.8 }, { x: 98, y: 40, r: 50, k: 0.5 }, { x: 128, y: 190, r: 24, k: t > K.no3 - ANT && t < K.no3 + 0.4 ? 0.9 : 0.3 }];
  return { amb: -0.2, cool: 0.18, lights, bg: [R.VIO, 0] };
}

// ------------------------------------------------------------------ scene 5: the growth level (envelopes to homes, the aisles empty)
const HOUSES = [[8, 22, 24, R.SEA], [40, 20, 20, R.ROSE], [68, 24, 26, R.OCH], [100, 20, 22, R.SEA], [128, 22, 24, R.WOOD], [156, 20, 20, R.ROSE]];
function sceneGrowth(t) {
  const tq = step12(t);
  S.cx = 0; S.cy = 0;
  // night sky over the street, growing lighter as the mail spreads
  skyGrad(0, 132, R.SKY, 0, 3);
  stars(t, 20, 70, 13);
  // the depot at the left: a mint shed sending out envelopes
  const grow = seg(t, K.b[5] - 0.1, K.bankruptcy5, ease.io);
  // street of houses (upper half); each lights a blue screen once its envelope lands
  const sendT = (i, n) => lerp(K.b[5] + 0.05, K.bankruptcy5 - 0.2, (n * 6 + i) / 17); // three waves of envelopes
  for (let i = 0; i < HOUSES.length; i++) {
    const [hx, w, h, c] = HOUSES[i]; const got = t > sendT(i, 0) + 0.5 ? 1 : seg(t, sendT(i, 0) + 0.4, sendT(i, 0) + 0.5);
    house(hx, 132, w, h, c, got, t, { roof: i % 2 ? R.RUST : R.WALL });
  }
  for (let x = 0; x < W; x++) { for (let y = 132; y < 140; y++) px(x, y, R.STEEL, y === 132 ? 3 : (bay(x, y) < 0.3 ? 1 : 2)); }
  // envelopes with discs arcing from the top-left (the mail) to each mailbox, in waves
  for (let n = 0; n < 3; n++) for (let i = 0; i < HOUSES.length; i++) {
    const t0 = sendT(i, n), u = (t - t0) / 0.5; if (u < 0 || u > 1) continue;
    const [hx, w] = HOUSES[i], tx = hx + w + 4, ty = 120, sx = -6, sy = 84;
    const e = ease.io(u), x = lerp(sx, tx, e), y = lerp(sy, ty, e) - Math.sin(u * Math.PI) * 26;
    sprite(lay(3), () => envelope(x - 5, y - 3), R.INK, 0);
    for (let k = 1; k < 5; k++) { const v = clamp(u - k * 0.05), ev = ease.io(v); withEm(() => px(lerp(sx, tx, ev), lerp(sy, ty, ev) - Math.sin(v * Math.PI) * 26, R.MINT, 4 - (k > 2 ? 1 : 0))); }
    if (u > 0.85) sparkle(tx, ty - 2, (u - 0.85) / 0.15, R.MINT);
  }
  // the store below: aisles seen from above, the tapes vanish, the floor lights die row by row
  const empty = seg(t, K.kept5 - ANT, K.bankruptcy5, ease.io), dead = seg(t, K.bankruptcy5 - ANT, K.bankruptcy5 + 0.3);
  for (let y = 140; y < H; y++) for (let x = 0; x < W; x++) { const tile = (Math.floor(x / 10) + Math.floor((y - 140) / 10)) % 2; px(x, y, R.FLOOR, tile ? 2 : 1 + (bay(x, y) < 0.2 ? 1 : 0)); }
  for (let x = 0; x < W; x++) { px(x, 140, R.VIO, 3); px(x, 141, R.VIO, 2); }
  for (let a = 0; a < 5; a++) { // five aisles, each a shelf unit with tapes on both faces
    const ay = 152 + a * 34;
    box(10, ay, 160, 12, R.WOOD, 2);
    for (let k = 0; k < 52; k++) for (const side of [0, 1]) {
      const gone = hash2(k * 3 + side, a * 7) < empty * 1.08 - (a * 0.04);
      if (gone) continue;
      rect(12 + k * 3, ay + 1 + side * 6, 2, 4, [R.VIO, R.RUST, R.SEA, R.OCH, R.ROSE][Math.floor(hash2(k, a * 3 + side) * 5)], 3);
    }
    // ceiling lights over each aisle: they flicker and die as it empties
    const die = clamp(empty * 1.3 - a * 0.12) * 0.8 + dead * 0.2;
    withEm(() => { for (let k = 0; k < 4; k++) { const lx = 24 + k * 42, on = hash(a * 9 + k + Math.floor(t * 10)) > die * 1.1; rect(lx, ay - 6, 16, 2, on ? R.PAPER : R.STEEL, on ? 4 : 1); } });
  }
  // the last customers walk out toward the street (up)
  for (let k = 0; k < 3; k++) {
    const t0 = K.kept5 + k * 0.9, u = clamp((tq - t0) / 1.6); if (u <= 0 || u >= 1) continue;
    const x = 34 + k * 52, y = lerp(250, 150, ease.io(u));
    sprite(lay(4), () => miniUnit(x, y, CUST[k], tq * 2), R.INK, 0);
  }
  // HUD: the giant's health drains to bankruptcy; 2010 stamps on its word; BANKRUPTCY drops in
  const v = 1 - seg(t, K.kept5 - ANT, K.bankruptcy5, (u) => u * u * (3 - 2 * u)), ghost = 1 - seg(t, K.kept5 + 0.3, K.bankruptcy5 + 0.25);
  bossBar(t, v, ghost, 52, { flash: v < 0.25 && v > 0, year: [L.y2010, K['20105']] });
  // the filing: a document drops on "filed"
  const fa = seg(t, K.filed5 - ANT, K.filed5 + 0.2, ease.bounce);
  if (fa > 0) ui(() => { const y = 90 + Math.round(fa * 10); withEm(() => { box(122, y, 14, 18, R.CREAM, 4); for (let k = 0; k < 4; k++) rect(124, y + 4 + k * 3, k === 3 ? 6 : 10, 1, R.STEEL, 2); rect(128, y + 15, 6, 2, R.RED, 3); }); });
  const ba = seg(t, K.bankruptcy5 - ANT, K.bankruptcy5 + 0.16, ease.bounce);
  if (ba > 0) ui(() => { const y = 92 + Math.round((1 - ba) * -24); banner(80, y, 116, 22, R.RED); text(L.bankrupt, 80, y + 7, { center: true, r: R.PAPER, l: 4, sh: [R.INK, 0] }); if (t < K.bankruptcy5 + 0.5) sparkleRing(80, y + 11, t, 60, 1, 7, R.PAPER); });
  return { amb: -0.1 - dead * 0.4, cool: 0.2 + dead * 0.3, lights: [{ x: 90, y: 200, r: 70, k: 0.5 * (1 - empty) }], bg: [R.SKY, 0] };
}

// ------------------------------------------------------------------ scene 6: the lesson as pathfinding
// a customer at the bottom; the far store (top left) is a long walk around two walls; home (right) is a few steps
const LONG = [[80, 204], [80, 184], [30, 184], [30, 158], [150, 158], [150, 134], [38, 134]];
const SHORT = [[80, 204], [104, 204], [118, 204]];
function pathPt(P, u) { let tot = 0; const seglen = []; for (let i = 0; i < P.length - 1; i++) { const d = Math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]); seglen.push(d); tot += d; }
  let d = clamp(u) * tot; for (let i = 0; i < seglen.length; i++) { if (d <= seglen[i]) { const r = d / seglen[i]; return [lerp(P[i][0], P[i + 1][0], r), lerp(P[i][1], P[i + 1][1], r)]; } d -= seglen[i]; } return P[P.length - 1]; }
function sceneLesson(t) {
  const tq = step12(t);
  S.cx = 0; S.cy = 0;
  // a dark grass tile map at first light, a faint grid like a tactics board
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const gx = Math.floor(x / 10), gy = Math.floor(y / 10), edge = x % 10 === 0 || y % 10 === 0; const n = hash2(gx, gy);
    let l = n > 0.85 ? 2 : 1; if (edge) l = 0; if (!edge && hash2(x * 3, y * 5) > 0.97) l = 3; px(x, y, R.PINE, l); }
  // two stone walls the long route must go around
  const WALLS = [[44, 170, 136, 7], [0, 145, 136, 7]];
  for (const [x, y, w, h] of WALLS) { box(x, y, w, h, R.STEEL, 2); for (let i = x + 3; i < x + w; i += 7) { px(i, y + 3, R.STEEL, 1); px(i + 3, y + 1, R.STEEL, 1); } rect(x, y + h, w, 2, R.INK, 0); }
  // the far store, top left, closed and waiting
  const fx = 20, fy = 108; box(fx, fy, 34, 24, R.VIO, 1); for (let i = -2; i < 36; i++) px(fx + i, fy, R.VIO, 3); for (let i = -2; i < 36; i++) px(fx + i, fy + 1, R.VIO, 2);
  withEm(() => { rect(fx + 4, fy + 6, 8, 6, R.AMB, 1); rect(fx + 22, fy + 6, 8, 6, R.AMB, 1); }); rect(fx + 14, fy + 12, 7, 12, R.INK, 1);
  // home: right, the envelope waiting at the door
  house(118, 214, 30, 26, R.SEA, 1, t, { roof: R.RUST });
  // the two routes, previewed on "move": the long one in red, the short one in mint; the long one greys out on "whatever"
  const prev = seg(t, K.move6 - ANT, K.move6 + 0.4, ease.o), pick = seg(t, K.whatever6 - ANT, K.whatever6 + 0.2);
  withEm(() => {
    for (let k = 0; k <= 160; k++) { const u = k / 160; if (u > prev) break; const [x, y] = pathPt(LONG, u); if (k % 4 < 2) { const c = pick > 0.5 ? R.STEEL : R.RED, l = pick > 0.5 ? 2 : 4; px(x, y, c, l); px(x + 1, y, c, l - 1); px(x, y + 1, c, l - 1); } }
    for (let k = 0; k <= 40; k++) { const u = k / 40; if (u > prev) break; const [x, y] = pathPt(SHORT, u); if (k % 3 < 2) { rect(x, y, 2, 2, R.MINT, 4); } }
    if (prev >= 1) { const [ax, ay] = SHORT[2]; for (let j = -3; j <= 3; j++) for (let i = 0; i <= 3 - Math.abs(j); i++) px(ax + 2 + i, ay + j, R.MINT, 4); }
  });
  // an hourglass over the far store while the long route is shown; a red cross on it once the easy way is picked
  if (prev > 0.9) withEm(() => { const x = fx + 17, y = fy - 13;
    if (pick < 0.5) { rect(x - 3, y, 7, 1, R.CREAM, 4); rect(x - 3, y + 9, 7, 1, R.CREAM, 4); for (let j = 1; j < 9; j++) { const w = Math.abs(4.5 - j) * 0.7; for (let i = -Math.floor(w); i <= Math.floor(w); i++) px(x + i, y + j, j < 5 ? (j > 3 - (t % 1) * 2 ? R.AMB : R.SKY) : (j > 8 - (t % 1) * 3 ? R.AMB : R.SKY), 4); } }
    else { line(x - 4, y, x + 4, y + 8, R.RED, 4); line(x + 4, y, x - 4, y + 8, R.RED, 4); line(x - 3, y, x + 5, y + 8, R.RED, 3); line(x + 5, y, x - 3, y + 8, R.RED, 3); } });
  // the customer: selected on "customers", walks the easy route on "whatever", arrives on "easiest"
  const walkU = seg(tq, K.whatever6 - ANT, K.easiest6, ease.io), [ux] = pathPt(SHORT, walkU), walking = walkU > 0 && walkU < 1;
  const arrived = t > K.easiest6 - ANT;
  sprite(lay(0), () => person(Object.assign({}, CUST[0], { x: ux - 2, gy: 212, f: 1, walk: walking ? tq * 1.8 : null, look: arrived ? 'happy' : 'open', mouth: arrived ? 'grin' : 'flat',
    hands: arrived ? { fr: [ux + 6, 188] } : undefined, hold: arrived ? (x, y) => envelope(x - 4, y - 8) : undefined })), R.INK, 0);
  const sel = seg(t, K.customers6 - ANT, K.customers6 + 0.2, ease.o); if (sel > 0) selBox(ux - 13, 172, ux - 13 + 24 * sel + 2, 172 + 44 * sel, t);
  if (!arrived) envelope(124, 200 + Math.round(Math.sin(t * 4)));
  if (arrived && t < K.easiest6 + 0.8) sparkleRing(ux + 4, 182, t, 14, 1, 6, R.MINT);
  // the lesson, typed on a stone tablet
  ui(() => {
    const op = seg(t, D.lessonH.t0 - 0.12, D.lessonH.t0 + 0.02, ease.o); if (op <= 0) return;
    const h = 50, hh = Math.max(5, Math.round(h * op)); uiBox(14, 48 + Math.round((h - hh) / 2), 132, hh, { r: R.WALL });
    if (op < 1) return;
    drawLines(D.lessonH, 20, 53, t, { col: () => R.AMB });
    drawLines(D.lesson, 20, 66, t);
  });
  return { amb: 0.05, cool: 0.15, lights: [{ x: 120, y: 196, r: 34, k: 0.5 + 0.4 * pick }, { x: 80, y: 120, r: 60, k: 0.3 }] };
}

// ------------------------------------------------------------------ scene 7: Busier. Night; the owner's shop gets one system, three features
const PX = 20, PW = 120, PH = 48, PY = [50, 100, 150];
function panel(t, i, t0, label) { // a feature window that grows open on its word and stays
  const open = seg(t, t0 - 0.12, t0 + 0.04, ease.o); if (open <= 0) return false;
  const y = PY[i], hh = Math.max(5, Math.round(PH * open)); uiBox(PX, y + Math.round((PH - hh) / 2), PW, hh, { r: R.BLUE });
  if (open < 1) return false;
  text(label, PX + 6, y + 5, { r: R.AMB, l: 4, sh: [R.INK, 0] });
  if (t < t0 + 0.5) sparkleRing(PX + PW - 12, y + 9, t, 7, 1, 4, R.AMB);
  return true;
}
function webBody(t) { // a website that loads at once: browser bar, a load bar that fills in a blink with speed streaks, the page
  const x = PX + 6, y = PY[0] + 15, w = PW - 12, h = PH - 20, t0 = K.fast7;
  withEm(() => {
    rect(x, y, w, h, R.PAPER, 4); rect(x, y, w, 5, R.STEEL, 3); for (let k = 0; k < 3; k++) rect(x + 2 + k * 3, y + 2, 2, 1, [R.RED, R.YEL, R.MINT][k], 4); rect(x + 13, y + 1, 60, 3, R.PAPER, 4);
    const ld = seg(t, t0 - ANT, t0 + 0.18, ease.o); rect(x, y + 5, Math.round(w * ld), 1, R.MINT, 4);
    if (ld < 1 || t < t0 + 0.4) for (let k = 0; k < 4; k++) { const sx = x + Math.round(w * ld) - 6 - k * 9; rect(sx, y + 8 + k * 5, 6 - k, 1, R.BLUE, 3); }
    const rev = seg(t, t0 + 0.05, t0 + 0.3, ease.o);
    S.clip = [x, y + 6, x + w, y + 6 + Math.round((h - 6) * rev)];
    rect(x, y + 6, w, 4, R.BLUE, 3); rect(x + 3, y + 12, 30, 12, R.TVC, 2); rect(x + 8, y + 15, 8, 6, R.PAPER, 3); rect(x + 20, y + 18, 9, 6, R.SEA, 3);
    for (let k = 0; k < 3; k++) rect(x + 38, y + 12 + k * 3, [50, 40, 46][k], 1, R.STEEL, 2);
    const pulse = Math.floor(t * 3) % 2; rect(x + 38, y + 21, 30, 4, R.BLUE, 3 + pulse);
    S.clip = null;
  });
}
function bookBody(t) { // a week grid: the real open times glow, a time is picked, Booked
  const x = PX + 6, y = PY[1] + 15, pick = K.booking7, glow = seg(t, K.open7 - ANT, K.open7 + 0.2);
  withEm(() => {
    for (let c = 0; c < 7; c++) for (let r = 0; r < 3; r++) {
      const cx = x + c * 15, cy = y + r * 6, open = hash2(c * 3 + 1, r * 5 + 2) > 0.38 && c < 6, picked = c === 3 && r === 1 && t > pick - 0.02;
      if (picked) { rect(cx, cy, 13, 5, R.YEL, t < pick + 0.15 ? 4 : 3); continue; }
      if (open) rect(cx, cy, 13, 5, R.MINT, glow > 0 && Math.floor(t * 6 + c + r) % 3 === 0 ? 4 : 2 + Math.round(glow));
      else { rect(cx, cy, 13, 5, R.STEEL, 1); for (let i = 0; i < 13; i += 3) px(cx + i, cy + 2, R.STEEL, 2); }
    }
  });
  const tc = [x + 3 * 15 + 6, y + 6 + 2];
  const mv = seg(t, K.online7 + 0.05, pick - ANT, ease.io), ptx = Math.round(lerp(x + 100, tc[0], mv)), pty = Math.round(lerp(y + 26, tc[1], mv)) + (t > pick - ANT && t < pick + 0.08 ? 1 : 0);
  if (t < K.real7) { const arrow = ['1', '11', '121', '1221', '12221', '122221', '1222111', '1121', '1 11']; withEm(() => arrow.forEach((row, j) => { for (let i = 0; i < row.length; i++) if (row[i] !== ' ') px(ptx + i, pty + j, row[i] === '1' ? R.INK : R.PAPER, row[i] === '1' ? 0 : 4); })); }
  const bt = t - (pick + 0.1);
  if (bt > 0) { const pop = seg(bt, 0, 0.15, ease.back), by = y + 4 - Math.round(pop * 3); uiBox(x + 26, by, 58, 15, { r: R.MINT }); text('Booked', x + 31, by + 4, { r: R.PAPER, l: 4, sh: [R.INK, 0] }); if (bt < 0.3) sparkleRing(x + 55, by + 7, t, 18, 1, 6); }
  if (t > K.open7 - ANT) { const a = seg(t, K.open7 - ANT, K.open7 + 0.15, ease.o); text(L.open.slice(0, Math.round(L.open.length * seg(t, K.open7 - ANT, K.times7e))), x, y + 21 + Math.round((1 - a) * 2), { r: R.MINT, l: 4, sh: [R.INK, 0] }); }
}
function chatBody(t) { // a chat on a phone screen at night: the customer asks, the chat answers; the owner sleeps
  const x = PX + 6, y = PY[2] + 15;
  withEm(() => {
    rect(x, y, 70, 26, R.SKY, 1);
    const q1 = seg(t, K.chat7 - ANT, K.chat7 + 0.15, ease.back);
    if (q1 > 0) { rect(x + 2, y + 2, Math.round(34 * q1), 7, R.PAPER, 3); for (let k = 0; k < 3; k++) if (q1 >= 1) rect(x + 4 + k * 9, y + 5, 7, 1, R.STEEL, 1); }
    const typing = t > K.chat7 + 0.2 && t < K.answers7 - ANT;
    if (typing) for (let k = 0; k < 3; k++) rect(x + 52 + k * 4, y + 13 - (Math.floor(t * 8 + k) % 3 === 0 ? 1 : 0), 2, 2, R.TVC, 4);
    const a1 = seg(t, K.answers7 - ANT, K.answers7 + 0.15, ease.back);
    if (a1 > 0) { const w = Math.round(46 * a1); rect(x + 68 - w, y + 11, w, 13, R.BLUE, 3); if (a1 >= 1) { rect(x + 26, y + 14, 38, 1, R.PAPER, 4); rect(x + 26, y + 17, 30, 1, R.PAPER, 4); rect(x + 26, y + 20, 34, 1, R.PAPER, 4); } }
  });
  if (t > K.answers7 - ANT && t < K.answers7 + 0.5) sparkleRing(x + 46, y + 17, t, 12, 1, 5, R.TVC);
  // the owner, asleep: a pillow, a closed-eyed face, a moon
  const sx = x + 78, sy = y + 4, sa = seg(t, K.sleep7 - ANT, K.sleep7 + 0.2, ease.back);
  withEm(() => {
    rect(sx, sy + 12, 28, 6, R.CREAM, 3); rect(sx, sy + 17, 28, 3, R.SEA, 2); shEll(sx + 8, sy + 10, 5, 5, R.SKA, 3);
    px(sx + 6, sy + 10, R.INK, 1); px(sx + 7, sy + 11, R.INK, 1); px(sx + 8, sy + 11, R.INK, 1); px(sx + 9, sy + 10, R.INK, 1);
    rect(sx + 3, sy + 4, 10, 3, R.HAIRA, 2); rect(sx + 12, sy + 13, 14, 4, R.BLUE, 3);
  });
  if (sa > 0) { moon(sx + 22, sy + 2 - Math.round((1 - sa) * 4), 3); if (t > K.sleep7 + 0.05) { const z = (t * 0.9) % 1; withEm(() => { px(sx + 14 + z * 6, sy + 4 - z * 6, R.PAPER, z < 0.6 ? 4 : 2); px(sx + 18 + ((z + 0.5) % 1) * 6, sy + 2 - ((z + 0.5) % 1) * 6, R.PAPER, 3); }); } }
}
function sceneBusier(t, forLock = 0) {
  const tq = step12(t);
  S.cx = 0; S.cy = 0;
  // night sky, stars, the moon rising on "night"
  skyGrad(0, 206, R.SKY, 0, 2.6); stars(t, 46, 160, 29);
  const mr = seg(t, K.night7 - ANT, K.night7 + 0.6, ease.o); moon(146, 70 - Math.round(mr * 12), 6);
  // the street: the customer's house at the left, the owner's shop at the right
  for (let k = 0; k < 8; k++) { const bx = k * 24 - 6, bh = 50 + Math.floor(hash(k * 13 + 3) * 40); for (let j = 0; j < bh; j++) for (let i = 0; i < 20; i++) px(bx + i, 206 - j, R.WALL, i === 0 ? 2 : 1); withEm(() => { for (let j = 6; j < bh - 4; j += 7) for (let i = 3; i < 18; i += 6) if (hash2(k * 7 + i, j) > 0.7) px(bx + i, 206 - bh + j, R.AMB, 1); }); }
  house(6, 206, 40, 34, R.SEA, 0.3, t, { roof: R.RUST });
  // the shop: dark until "system" (Busier is one system: it lights, open)
  const lit = seg(t, K.system7 - ANT, K.system7 + 0.3), build = seg(t, K.busier7 - ANT, K.system7 - ANT);
  const sx = 92, sw = 78, top = 136;
  for (let j = top; j < 206; j++) for (let i = 0; i < sw; i++) { const brick = j % 5 === 4 || (i + (Math.floor(j / 5) % 2) * 4) % 8 === 7; px(sx + i, j, R.WOOD, brick ? 1 : (i < 2 ? 3 : 2)); }
  rect(sx - 2, top - 3, sw + 4, 3, R.STEEL, 3);
  for (let j = 0; j < 6; j++) for (let i = -2; i < sw + 2; i++) px(sx + i, top + 14 + j, Math.floor((i + 2) / 4) % 2 ? R.PAPER : R.BLUE, j < 1 ? 4 : j > 4 ? 2 : 3);
  box(sx + 6, top + 3, sw - 12, 9, R.INK, 1);
  withEm(() => { const wy = top + 25; for (let j = 0; j < 32; j++) for (let i = 0; i < 38; i++) px(sx + 5 + i, wy + j, R.AMB, clamp(Math.round(lit * 3 + 0.3 - j * 0.03 + (bay(i, j) < 0.25 ? 0.4 : 0)), 0, 4)); rect(sx + 52, wy, 18, 45, R.AMB, clamp(Math.round(lit * 3), 0, 4)); });
  box(sx + 3, top + 23, 42, 36, R.WOOD, 1, { right: 0 }); withEm(() => { for (let j = 0; j < 32; j++) for (let i = 0; i < 38; i++) px(sx + 5 + i, top + 25 + j, R.AMB, clamp(Math.round(lit * 3 + 0.3 - j * 0.03 + (bay(i, j) < 0.25 ? 0.4 : 0)), 0, 4)); });
  withEm(() => { if (lit > 0.4) for (let i = 0; i < 3; i++) rect(sx + 12 + i * 20, top + 6, 12, 3, R.BLUE, 4); });
  // construction on "Busier": a build bar fills over the shop (RTS grammar), completing on "system"
  if (build > 0 && lit < 1) ui(() => { const bx = sx + 4, by = top - 12; withEm(() => { rect(bx - 1, by - 1, sw - 6, 6, R.INK, 0); rect(bx, by, Math.round((sw - 8) * build), 4, R.BLUE, 4); }); });
  if (build > 0 && lit < 0.9) withEm(() => { for (let k = 0; k < 6; k++) { const ag = (t * 2 + k / 6) % 1; px(sx + 10 + k * 11, top + 60 - ag * 50, R.BLUE, ag < 0.5 ? 4 : 3); } });
  if (t > K.system7 - ANT && t < K.system7 + 0.6) sparkleRing(sx + sw / 2, top + 30, t, 40, 1, 9, R.BLUE);
  // the pavement
  for (let y = 206; y < H; y++) for (let x = 0; x < W; x++) { const kerb = y === 206 || y === 207; px(x, y, kerb ? R.STEEL : R.FLOOR, kerb ? 3 : (Math.floor(x / 16) + Math.floor((y - 206) / 12)) % 2 ? 1 : (bay(x, y) < 0.2 ? 2 : 1)); }
  for (let x = 0; x < W; x += 12) { withEm(() => rect(x + 2, 262, 6, 1, R.CREAM, 1)); }
  // the customer on the porch at night with a phone; selected on "customers"; the phone glows on "phone"
  const pg = seg(t, K.phone7 - ANT, K.phone7 + 0.2);
  sprite(lay(0), () => person(Object.assign({}, CUST[2], { x: 56, gy: 210, f: 1, look: t > K.system7 ? 'happy' : 'open', mouth: t > K.system7 ? 'smile' : 'flat', hands: { fr: [63, 186] } })), R.INK, 0);
  phone(61, 176, 2 + pg * 2, (x, y) => { if (lit > 0.5) { withEm(() => { rect(x + 1, y + 2, 5, 3, R.BLUE, 4); rect(x + 1, y + 7, 5, 1, R.PAPER, 4); }); } });
  const sel = seg(t, K.customers7 - ANT, K.customers7 + 0.2, ease.o); if (sel > 0 && t < K.makes7) selBox(44, 168, 44 + 24 * sel + 2, 168 + 44 * sel, t);
  // the signal: from the phone toward the shop; it stops at the dark door until the system is built
  if (t > K.reach7 - ANT && t < K.makes7 + 0.3) withEm(() => { const reachU = seg(t, K.reach7 - ANT, K.reach7 + 0.5); const end = lit > 0.5 ? 1 : 0.62;
    for (let k = 0; k < 16; k++) { const u = (k / 16 + t * 0.8) % 1; if (u > reachU * end) continue; const x = lerp(70, sx + 30, u), y = lerp(178, top + 30, u) - Math.sin(u * Math.PI) * 18; px(x, y, lit > 0.5 ? R.BLUE : R.PAPER, 4); }
    if (lit <= 0.5 && reachU >= 1) { const bx = lerp(70, sx + 30, 0.62), by = lerp(178, top + 30, 0.62) - Math.sin(0.62 * Math.PI) * 18; line(bx - 2, by - 2, bx + 2, by + 2, R.RED, 4); line(bx + 2, by - 2, bx - 2, by + 2, R.RED, 4); } });
  if (forLock < 1) {
    if (t < K.makes7) dbox(D.ask, t, 50, { close: K.makes7 - 0.12 });
    ui(() => {
      if (panel(t, 0, K.aWeb7, L.web)) webBody(t);
      if (panel(t, 1, K.online7, L.book)) bookBody(t);
      if (panel(t, 2, K.aChat7, L.chat)) chatBody(t);
    });
  }
  const lights = [{ x: sx + 30, y: top + 40, r: 50, k: lit * 1.1 }, { x: 64, y: 180, r: 16, k: 0.4 + pg * 0.6 }];
  return { amb: -0.35 - forLock * 0.4, cool: 0.45, lights, bg: [R.SKY, 0] };
}

// ------------------------------------------------------------------ the Busier lockup, crisp at full resolution (copied from shopify)
function lockup(t) {
  const k = OW / 1080, lt = t - (K.busierca7 - 0.1);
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
const SCENES = { hook: sceneHook, map: sceneMap, throne: sceneThrone, growth: sceneGrowth, lesson: sceneLesson,
  busier: (t) => sceneBusier(t, t >= CUT.lock ? Math.max(0.001, seg(t, CUT.lock, CUT.lock + 0.35)) : 0) };
function renderScene(name, t, img) {
  main.fill(0); S.cur = main; S.cx = 0; S.cy = 0; S.em = 0; S.dis = 0; S.clip = null;
  uiBuf.fill(0);
  const cfg = SCENES[name](t);
  S.cx = 0; S.cy = 0; S.dis = 0; S.clip = null;
  resolve(img.data, cfg);
  resolveUI(img.data);
}
function shakeAt(t) {
  let a = 0;
  const ev = [[K.blockbuster0, 2, 0.3], [K['20000'] + 0.02, 1, 0.1], [K['50million0'] + 0.12, 1, 0.12], [K.meet1 + 0.1, 1, 0.12], [K.no3, 2, 0.3], [K.room4 + 0.08, 2, 0.25], [K['20105'] + 0.02, 1, 0.12], [K.bankruptcy5 + 0.05, 3, 0.45], [K.system7, 1, 0.12]];
  for (const [s, amp, d] of ev) if (t >= s && t < s + d) a = Math.max(a, amp * (1 - (t - s) / d));
  const lg = seg(t, K.laughed4, K.laughed4 + 0.1) * (1 - seg(t, K.room4, K.room4 + 0.1)); a = Math.max(a, lg * (Math.floor(t * 15) % 2 ? 1 : 0.4));
  if (a <= 0) return [0, 0];
  const f = Math.floor(t * 30); return [Math.round((hash(f * 3) - 0.5) * 2 * a), Math.round((hash(f * 7 + 1) - 0.5) * 2 * a)];
}
function mask(type, x, y, p) {
  if (type === 'fog') { const cx = Math.floor(x / 10), cy = Math.floor(y / 10); const d = Math.hypot(cx - 9, cy - 13) / 18 + hash2(cx, cy) * 0.35; return d < p * 1.4; }
  if (type === 'blinds') { const band = y % 16; return band < p * 18 - (y / H) * 2 + 1 && p > 0.02; }
  return p >= 0.5;
}
function frame(i, t) {
  t = Math.min(t, DUR - 1e-4);
  const name = sceneAt(t);
  let trans = null;
  for (const [n, c] of PLAN) { if (c > 0 && t >= c - TW / 2 && t < c + TW / 2) { const idx = PLAN.findIndex((p) => p[0] === n); trans = { from: PLAN[idx - 1][0], to: n, p: (t - (c - TW / 2)) / TW, type: TRANS[n] }; } }
  if (trans) {
    renderScene(trans.from, t, imgA); renderScene(trans.to, t, imgB);
    const A = imgA.data, B = imgB.data;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (mask(trans.type, x, y, trans.p)) { const o = (y * W + x) * 4; A[o] = B[o]; A[o + 1] = B[o + 1]; A[o + 2] = B[o + 2]; }
  } else renderScene(name, t, imgA);
  sctx.putImageData(imgA, 0, 0);
  const [dx, dy] = shakeAt(t), s = OW / W;
  ctx.imageSmoothingEnabled = false; ctx.fillStyle = '#0b0a16'; ctx.fillRect(0, 0, OW, OH);
  ctx.drawImage(sc, 0, 0, W, H, Math.round(dx * s), Math.round(dy * s), OW, OH);
  lockup(t);
}

window.KF = { width: OW, height: OH, fps: 30, duration: DUR, canvas, render: (i, t) => frame(i, t) };
window.KF_READY = true;
