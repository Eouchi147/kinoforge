// main.js: "The lunch relay" (Mumbai's lunch carriers) as a pixel relay and sorting game.
// 180x320 indexed buffer, lit per pixel, scaled 6x nearest neighbour. Engine, figure, dialogue helpers and the lockup are
// copied from stories/shopify/video; the levels, sprites, palette and transitions are new for this story.
// Every action is keyed to a word of ../timeline.json (looked up by text and beat), so a re-voice re-times the film.
// Levels: title poster (the giant tiffin, the two numbers) > the doorway in 1890 > a triptych of the three ways it travels
// > the relay map (no one carries it the whole way) > the lid and its code > the station and the 40 second bar >
// the doorway again at dusk > the case study page > the sorting board (the lesson) > Busier night > lockup.
import { W, H, R, S, main, lay, clamp, lerp, hash, hash2, bay, bay2, sm, ease, seg, kf, px, get, shade, rect, line, ell, shEll, box, fillPoly, limb,
  withEm, beginLayer, endLayer, sprite, resolve, initFont, text, textW, wrap, rgbOf, ui, uiBuf, resolveUI, zoom2 } from './engine.js';
import { person, sparkle, sparkleRing, uiBox, banner, skyGrad, stars, tiffin, lidTop, bicycle, coach, crate, flats, palm, skyline, mini,
  phone, checkMark, handset, bubble, calendar, browser } from './sprites.js';

const q = new URLSearchParams(location.search);
const OW = +(q.get('w') || 1080), OH = +(q.get('h') || 1920);
const canvas = document.createElement('canvas'); canvas.width = OW; canvas.height = OH; document.body.appendChild(canvas);
const ctx = canvas.getContext('2d');
const sc = document.createElement('canvas'); sc.width = W; sc.height = H; const sctx = sc.getContext('2d');
const imgA = sctx.createImageData(W, H), imgB = sctx.createImageData(W, H);
const TAU = Math.PI * 2, ANT = 0.07; // actions lead their word by about 2 frames
const fail = (e) => { document.documentElement.dataset.error = String((e && e.message) || e); throw e; };

// ------------------------------------------------------------------ fonts and timeline
const NM = '/harness/node_modules/@fontsource/';
const FONTS = [
  ['PS2P', NM + 'press-start-2p/files/press-start-2p-latin-400-normal.woff2', {}],
  ['Inst', '/social/busier-stories/fonts/instrument-sans-latin-wght-normal.woff2', { weight: '400 700' }],
];
await Promise.all(FONTS.map(async ([fam, url, d]) => { const f = new FontFace(fam, `url(${url})`, d); await f.load(); document.fonts.add(f); })).catch(fail);
initFont('PS2P');
const TL = await (await fetch('../timeline.json')).json().catch(fail);
const DUR = TL.duration;

const norm = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');
function word(txt, beat, n = 0) {
  const m = TL.words.filter((w) => w.beat === beat && norm(w.w) === norm(txt));
  if (!m[n]) fail(new Error(`word not found: ${txt} in beat ${beat}`));
  return m[n];
}
const ks = (txt, beat, n = 0) => word(txt, beat, n).start, ke = (txt, beat, n = 0) => word(txt, beat, n).end;
const B = TL.beats.map((b) => b.start);
// every cue of the film, by word
const K = {
  in0: ks('In', 0), mumbai: ks('Mumbai', 0), n5000: ks('5,000', 0), lunch0: ks('lunch', 0), carriers0: ks('carriers', 0), n200000: ks('200,000', 0),
  home0: ks('home', 0), lunches0: ks('lunches', 0), day0e: ke('day', 0), and0: ks('and', 0), almost0: ks('almost', 0), lost0: ks('lost', 0), one0e: ke('one', 0),
  called1: ks('called', 1), dabba: ks('dabbawalas', 1), began1: ks('began', 1), y1890: ks('1890', 1), with1: ks('with', 1), one1: ks('one', 1), customer1: ks('customer', 1), customer1e: ke('customer', 1),
  leaves2: ks('leaves', 2), by2: ks('by', 2), bicycle2: ks('bicycle', 2), then2: ks('then', 2), train2: ks('train', 2), in2: ks('in', 2), crate2: ks('crate', 2), head2: ks('head', 2),
  no3: ks('No', 3), way3e: ke('way', 3), a3: ks('A', 3), code3: ks('code', 3), names3: ks('names', 3), station3: ks('station', 3), building3: ks('building', 3), floor3: ks('floor', 3),
  station4: ks('station', 4), station4e: ke('station', 4), crates4: ks('crates', 4), under4: ks('under', 4), n40: ks('40', 4), seconds4: ks('seconds', 4), seconds4e: ke('seconds', 4),
  by4: ks('By', 4), evening4: ks('evening', 4), empty4: ks('empty', 4), is4: ks('is', 4), back4: ks('back', 4), home4: ks('home', 4),
  harvard5: ks('Harvard', 5), studied5: ks('studied', 5), the5: ks('The', 5, 1), case5: ks('case', 5), on5: ks('On', 5), delivery5: ks('delivery', 5), every5: ks('every', 5), time5e: ke('time', 5, 1),
  lesson6: ks('lesson', 6), nothing6: ks('nothing', 6), system6e: ke('system', 6),
  how7: ks('How', 7), customers7: ks('customers', 7), lost7: ks('lost', 7), calendar7e: ke('calendar', 7), busier7: ks('Busier', 7), one7: ks('one', 7), system7: ks('system', 7),
  ai7: ks('AI', 7), answers7: ks('answers', 7), every7: ks('every', 7), call7: ks('call', 7), chat7: ks('chat', 7), on7: ks('on', 7), website7: ks('website', 7),
  booking7: ks('booking', 7), sent7: ks('sent', 7), phone7: ks('phone', 7, 1), calendar7b: ks('calendar', 7, 1), url: ks('busier.ca', 7),
};
for (const k in K) if (!(K[k] >= 0)) fail(new Error('timeline key missing: ' + k));

// dialogue built from the narration's own words: each character types inside its word's time
function subwords(beat, a, b) {
  const ws = TL.words.filter((w) => w.beat === beat); let occ = 0; if (Array.isArray(a)) { occ = a[1]; a = a[0]; }
  let i0 = -1; for (let i = 0, c = 0; i < ws.length; i++) if (norm(ws[i].w) === norm(a)) { if (c === occ) { i0 = i; break; } c++; } const i1 = ws.findIndex((w, i) => i >= i0 && norm(w.w) === norm(b));
  if (i0 < 0 || i1 < 0) fail(new Error(`dialog range ${a}..${b} not in beat ${beat}`));
  const out = [];
  for (const w of ws.slice(i0, i1 + 1)) { const parts = w.w.split(' '), n = parts.reduce((s, p) => s + p.length, 0), d = w.end - w.start; let acc = 0; for (const p of parts) { out.push({ s: p, t0: w.start + (d * acc) / n, t1: w.start + (d * (acc + p.length)) / n }); acc += p.length; } }
  return out;
}
function dialog(beat, a, b, width = 15, o = {}) {
  const sw = subwords(beat, a, b); if (o.upper) sw.forEach((w) => (w.s = w.s.toUpperCase())); if (o.strip) sw.forEach((w) => (w.s = w.s.replace(/[,]$/, '')));
  const lines = wrap(sw.map((x) => x.s).join(' '), width); let k = 0;
  const times = lines.map((ln) => { const ts = []; const parts = ln.split(' ');
    parts.forEach((p, pi) => { const w = sw[k]; const dur = Math.min(w.t1 - w.t0, 0.42) * 0.85; for (let c = 0; c < p.length; c++) ts.push(w.t0 - ANT + (dur * c) / p.length); k++; if (pi < parts.length - 1) ts.push(sw[k].t0 - ANT); });
    return ts; });
  return { lines, times, t0: sw[0].t0 - ANT, t1: sw[sw.length - 1].t1 };
}
function drawLines(d, y, t, o = {}) {
  const lh = o.lh || 10;
  d.lines.forEach((ln, i) => { const n = d.times[i].filter((x) => x <= t).length; if (n > 0) { const xx = o.x ?? Math.round(80 - textW(ln) / 2); text(ln.slice(0, n), xx, y + i * lh, { r: o.r ?? R.PAPER, l: o.l ?? 4, sh: o.sh === null ? undefined : [R.INK, 0], ol: o.ol, em: o.em }); } });
  const tot = d.times.flat(), cnt = tot.filter((x) => x <= t).length;
  if (cnt > 0 && cnt < tot.length && Math.floor(t * 8) % 2 === 0) { let li = 0, acc = 0; while (li < d.lines.length - 1 && acc + d.lines[li].length < cnt) { acc += d.lines[li].length; li++; } const xx = (o.x ?? Math.round(80 - textW(d.lines[li]) / 2)) + (cnt - acc) * 8; withEm(() => rect(xx, y + li * lh + 6, 6, 1, o.cur ?? R.AMB, 4)); }
}
const WD = (txt, beat, n = 0) => word(txt, beat, n).w.replace(/[.,:?]+$/, '');
const UP = (...a) => WD(...a).toUpperCase();
const D = {
  noone: dialog(3, 'No', 'way.', 15),
  harv: dialog(5, 'Harvard', 'School', 15, { upper: true }),
  studied: dialog(5, 'studied', 'system.', 15),
  lesson: dialog(6, 'nothing', 'system.', 15),
  ask: dialog(7, 'How', 'calendar?', 15),
};
const L = {
  mumbai: UP('Mumbai', 0), n5000: WD('5,000', 0), carriers: `${UP('lunch', 0)} ${UP('carriers', 0)}`, n200000: WD('200,000', 0), aday: `${UP('lunches', 0)} ${UP('a', 0)} ${UP('day', 0)}`,
  almost: `${UP('almost', 0)} ${UP('never', 0)}`, lostone: `${UP('lost', 0)} ${UP('one', 0)}`,
  dabba: UP('dabbawalas', 1), y1890: WD('1890', 1), onecust: `${UP('one', 1)} ${UP('customer', 1)}`,
  bicycle: UP('bicycle', 2), train: UP('train', 2), crate: UP('crate', 2),
  shortcode: `${UP('A', 3)} ${UP('short', 3)} ${UP('code', 3)}`, station: UP('station', 3), building: UP('building', 3), floor: UP('floor', 3),
  under: UP('under', 4), n40: WD('40', 4), seconds: UP('seconds', 4), evening: `${UP('By', 4)} ${UP('evening', 4)}`, backhome: `${UP('back', 4)} ${UP('home', 4)}`,
  casestudy: `${UP('case', 5)} STUDY`, ontime: `${UP('On', 5)} ${UP('time', 5)}`, delivery: UP('delivery', 5) + ',', everytime: `${UP('every', 5)} ${UP('time', 5, 1)}.`,
  lesson: `${UP('The', 6)} ${UP('lesson', 6)}:`, onesys: `${UP('one', 7)} ${UP('system', 7)}`,
  ai: `${WD('AI', 7)} ${UP('receptionist', 7)}`, everycall: `${WD('every', 7)} ${WD('call', 7)}`, chat: UP('chat', 7), onyour: `${WD('on', 7)} ${WD('your', 7, 2)}`, website: WD('website', 7),
  booking: `${UP('every', 7, 1)} ${UP('booking', 7)}`,
};

// ------------------------------------------------------------------ scene plan
const CUT = { intro: B[1], modes: B[2], route: B[3], lid: K.a3 - 0.1, station: B[4], home: K.by4 - 0.12, harvard: B[5], lesson: B[6], busier: B[7], lock: K.url - 0.1 };
const PLAN = [['title', 0], ['intro', CUT.intro], ['modes', CUT.modes], ['route', CUT.route], ['lid', CUT.lid], ['station', CUT.station], ['home', CUT.home], ['harvard', CUT.harvard], ['lesson', CUT.lesson], ['busier', CUT.busier]];
const TRANS = { intro: 'push', modes: 'push', route: 'push', lid: 'iris', station: 'push', home: 'push', harvard: 'push', lesson: 'push', busier: 'drop' };
const TW = 0.26; // transition length, centred on the cut
function sceneAt(t) { let s = PLAN[0][0]; for (const [n, c] of PLAN) if (t >= c) s = n; return s; }

// ------------------------------------------------------------------ shared
const CARRIER = { skin: R.SKB, hairR: R.HAIRA, top: R.PAPER, pants: R.CREAM, hat: 'topi', zip: false, shoes: R.WOOD };
const CUSTOMER = { skin: R.SKB, hairR: R.HAIRA, top: R.MARI, pants: R.ROSE, hat: 'bun', long: true, zip: false };
const TAGS = [R.MARI, R.TEAL, R.ROSE];
function stamp(s, cx, y, t, t0, o = {}) { // a word stamped in with a bounce and a sparkle ring
  const a = seg(t, t0 - ANT, t0 + 0.12, ease.back); if (a <= 0) return false;
  const sc = o.sc || 1, sy = o.sy || sc, k = 1 + (1 - a) * 0.8, x = o.left ? cx : Math.round(cx - textW(s, sc) / 2);
  text(s, x, y - Math.round((1 - a) * 5), { sc, sy: Math.max(1, Math.round(sy * k)), r: o.r ?? R.AMB, l: o.l ?? 4, sh: o.plain ? undefined : [R.INK, 0], ol: o.plain ? undefined : [R.INK, 0], grad: o.grad });
  if (!o.quiet && t < t0 + 0.45) sparkleRing(x + textW(s, sc) / 2, y + 4 * sy, t, 10 + textW(s, sc) / 2, 1, 5, o.spark ?? R.AMB);
  return true;
}
function track(x0, y0, x1, y1, t, col = R.AMB) { // blinking corner brackets: the box we follow
  const g = Math.floor(t * 4) % 2; x0 -= g; y0 -= g; x1 += g; y1 += g;
  withEm(() => { for (const [x, y, dx, dy] of [[x0, y0, 1, 1], [x1, y0, -1, 1], [x0, y1, 1, -1], [x1, y1, -1, -1]]) { px(x, y, col, 4); px(x + dx, y, col, 4); px(x, y + dy, col, 4); } });
}
function dith(x0, y0, x1, y1, r, l0, l1) { for (let y = y0; y < y1; y++) { const v = lerp(l0, l1, (y - y0) / Math.max(1, y1 - y0 - 1)), fl = Math.floor(v), fr = v - fl; for (let x = x0; x < x1; x++) px(x, y, r, clamp(fl + (bay(x, y) < fr ? 1 : 0), 0, 4)); } }
function pathPt(P, u) { let tot = 0; const sl = []; for (let i = 0; i < P.length - 1; i++) { const d = Math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]); sl.push(d); tot += d; }
  let d = clamp(u) * tot; for (let i = 0; i < sl.length; i++) { if (d <= sl[i] || i === sl.length - 1) { const r = sl[i] ? d / sl[i] : 0; return [lerp(P[i][0], P[i + 1][0], r), lerp(P[i][1], P[i + 1][1], r)]; } d -= sl[i]; } return P[P.length - 1]; }
function pathLine(P, r, l, dot = 0) { for (let i = 0; i < P.length - 1; i++) line(P[i][0], P[i][1], P[i + 1][0], P[i + 1][1], r, l, (x, y) => { if (dot && ((x + y) >> 1) % 2) return; px(x, y, r, l); px(x + 1, y, r, l); px(x, y + 1, r, l); px(x + 1, y + 1, r, l); }); }
const ROWS = [0, 5, 12, 22, 36, 56, 84, 140];
function ground(y0, r, hi = 3) { // paving in rows that grow and darken toward the viewer
  for (let k = 0; k < ROWS.length - 1; k++) { const ya = y0 + ROWS[k], yb = Math.min(H, y0 + ROWS[k + 1]), tw = 14 + k * 7, off = (k % 2) * (tw >> 1);
    for (let y = ya; y < yb; y++) for (let x = 0; x < W; x++) { const d = (y - y0) / (H - y0), v = hi - d * 2.6; let l = Math.floor(v) + (bay(x, y) < v - Math.floor(v) ? 1 : 0); if (y === ya || (x + off) % tw === 0) l -= 1; px(x, y, r, clamp(l, 0, 4)); } }
}
function textK(s, x, y, o = {}) { // like text, but a comma takes about half a cell
  const sc = o.sc || 1, parts = s.split(','), w = parts.reduce((a, p) => a + p.length * 8 * sc, 0) + (parts.length - 1) * 4 * sc - sc; let cx = o.center ? Math.round(x - w / 2) : x;
  parts.forEach((p, i) => { text(p, cx, y, { ...o, center: false }); cx += p.length * 8 * sc; if (i < parts.length - 1) { text(',', cx - 2 * sc, y, { ...o, center: false }); cx += 4 * sc; } });
  return w;
}
function boardBg() { for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) px(x, y, R.TEAL, (x % 26 < 22 && (y + 8) % 26 < 22) ? (bay(x, y) < 0.35 ? 1 : 0) : 0); }
function homeIcon(x, y, col = R.SAND) { rect(x - 5, y - 6, 11, 7, col, 3); for (let j = 0; j < 5; j++) rect(x - 6 + j, y - 7 - j, 13 - j * 2, 1, R.BRICK, j ? 2 : 3); rect(x - 1, y - 4, 3, 5, R.WOOD, 1); }
function officeIcon(x, y, flag) { rect(x - 5, y - 17, 11, 18, R.STEEL, 3); rect(x - 5, y - 17, 2, 18, R.STEEL, 4); for (let j = 0; j < 4; j++) for (let i = 0; i < 3; i++) px(x - 3 + i * 3, y - 14 + j * 4, R.SKY, 3); rect(x, y - 23, 1, 6, R.INK, 2); if (flag !== undefined) withEm(() => rect(x + 1, y - 23, 5, 3, flag, 3)); }

// ------------------------------------------------------------------ scene 0: the title poster (frame 0 is the hook, lit)
const START = K.in0 - 0.06;
function titleLine(s, y, t, key, o = {}) {
  const pre = t < START, on = pre || t >= key - ANT, sc = o.sc || 1;
  if (!on) { textK(s, 80, y, { center: true, sc, r: R.INK, l: 3, em: false }); return; }
  const a = pre ? 1 : seg(t, key - ANT, key + 0.12, ease.back);
  textK(s, 80, y - Math.round((1 - a) * 3), { center: true, sc, sy: Math.max(1, Math.round(sc * (1 + (1 - a) * 0.6))), r: o.r ?? R.PAPER, l: 4, sh: [R.INK, 0], ol: [R.INK, 0], grad: true });
  if (!pre && o.spark && t < key + 0.4) sparkleRing(80, y + 4 * sc, t, 12 + textW(s, sc) / 2, 1, 6);
}
function sceneTitle(t) {
  skyGrad(0, 190, R.HAZE, 1.3, 4.3);
  withEm(() => { ell(128, 158, 16, 16, R.MARI, 4); ell(128, 158, 13, 13, R.AMB, 4); });
  skyline(186, t * 1.5, 5, R.HAZE, 1, 16, 56, 15, 0.1);
  skyline(190, 30 + t * 4, 11, R.BRICK, 1, 8, 24, 19, 0.16);
  ground(190, R.SAND, 3.6);
  const par = (k) => { for (let i = k; i < 14; i += 2) { const x = ((i * 16 + t * 13) % 224) - 22; mini(x, k ? 207 : 200, t * 3 + i * 0.37, { box: TAGS[i % 3], dark: k ? 0 : 1 }); } };
  par(0);
  const ok = t >= K.lost0 - ANT, hop = ok ? Math.round(Math.sin(clamp((t - K.lost0) / 0.3) * Math.PI) * 3) : 0;
  sprite(lay(0), () => { tiffin(80, 204 - hop, 52, 4, 13, { tag: ok ? R.MINT : R.MARI }); });
  // a slow gleam down the steel, and steam on "home cooked"
  { const gx = 54 + ((t * 26) % 90); if (gx < 106) for (let y = 152; y < 204; y++) { shade(gx, y - hop, 1); shade(gx + 1, y - hop, 1); } }
  const st = seg(t, K.home0 - 0.1, K.home0 + 0.3) * (1 - seg(t, K.and0, K.and0 + 0.3));
  if (st > 0) withEm(() => { for (let k = 0; k < 3; k++) for (let j = 0; j < 14; j++) { const yy = 130 - j - ((t * 9 + k * 5) % 6), xx = 70 + k * 10 + Math.round(Math.sin(j * 0.6 + t * 3 + k) * 2); if (bay(xx, yy) < st * (1 - j / 14)) px(xx, yy, R.PAPER, 4); } });
  par(1);
  const out = seg(t, K.and0 - 0.06, K.and0 + 0.16);
  if (out < 1) { S.dis = out;
    titleLine(L.mumbai, 52, t, K.mumbai);
    titleLine(L.n5000, 64, t, K.n5000, { sc: 2, r: R.AMB, spark: true });
    titleLine(L.carriers, 82, t, K.lunch0);
    titleLine(L.n200000, 96, t, K.n200000, { sc: 2, r: R.AMB, spark: true });
    titleLine(L.aday, 114, t, K.lunches0);
    S.dis = 0; }
  stamp(L.almost, 80, 64, t, K.almost0, { sy: 2, r: R.PAPER, grad: true });
  if (stamp(L.lostone, 80, 86, t, K.lost0, { sc: 2, r: R.MINT, spark: R.MINT })) { const c = seg(t, K.lost0 + 0.1, K.lost0 + 0.25, ease.back); if (c > 0) { checkMark(76, 166 - hop - Math.round((1 - c) * 4)); checkMark(76, 167 - hop - Math.round((1 - c) * 4)); } }
  return { amb: 0, lights: [{ x: 128, y: 158, r: 70, k: 0.5 }] };
}

// ------------------------------------------------------------------ scenes 1 and 6: the doorway (1890 in the morning; back home at dusk)
function passAt(t, t0, t1, from, to) { const u = seg(t, t0, t1, ease.io); return [lerp(from[0], to[0], u), lerp(from[1], to[1], u) - Math.sin(u * Math.PI) * 3, u]; }
function sceneDoor(t, dusk) {
  if (dusk) { skyGrad(0, 190, R.DUSK, 0.4, 3.7); stars(t, 30, 150, 4); } else skyGrad(0, 190, R.HAZE, 2, 4.3);
  skyline(190, dusk ? 60 : 20, 7, dusk ? R.DUSK : R.HAZE, dusk ? 0 : 2, 16, 62, 15, dusk ? 0.35 : 0.1);
  palm(60, 190, 72, t);
  const open = dusk ? 1 : seg(t, K.with1 - 0.3, K.with1 - 0.1);
  flats(92, 190, 96, 112, dusk ? R.BRICK : R.SAND, { doorX: 16, doorW: 22, doorH: 50, lit: dusk ? 0.75 : 0, doorLit: open > 0.5 });
  ground(190, dusk ? R.WALL : R.BRICK, dusk ? 3 : 2.8);
  const HIS = [96, 166], HERS = [104, 166];
  let cx, walking, P;
  if (dusk) { const w = seg(t, K.by4 - 0.3, K.empty4, ease.o); cx = lerp(40, 80, w); walking = w < 1; P = passAt(t, K.is4, K.back4 + 0.12, HIS, HERS); }
  else { const w = seg(t, B[1] - 0.3, K.dabba, ease.o); cx = lerp(40, 80, w); walking = w < 1; P = passAt(t, K.one1, K.customer1 + 0.1, HERS, HIS); }
  const u = P[2], hisBox = dusk ? u < 0.5 : u >= 0.5, carryPos = [cx + 16, 166];
  const boxAt = dusk ? (u <= 0 ? carryPos : [P[0], P[1]]) : [P[0], P[1]];
  if (!dusk) S.dis = 1 - seg(t, K.with1 - 0.2, K.with1 + 0.05);
  if (open > 0.5) sprite(lay(1), () => person({ ...CUSTOMER, x: 119, gy: 190, f: -1, look: dusk && u >= 1 ? 'happy' : 'open', mouth: 'smile', hands: (!hisBox || (u > 0 && u < 1)) ? { fr: [Math.max(boxAt[0], 103), boxAt[1]] } : undefined }));
  S.dis = 0;
  sprite(lay(0), () => person({ ...CARRIER, x: cx, gy: 190, walk: walking ? (t * 2.1) % 1 : null, look: !dusk && t > K.dabba && t < K.began1 ? 'happy' : 'open', mouth: 'smile',
    hands: (dusk ? (u < 1) : (u > 0)) ? { fr: [Math.min(boxAt[0], cx + 16), boxAt[1]] } : undefined }));
  S.dis = 0;
  if (dusk || open > 0.5) { if (!dusk) S.dis = 1 - seg(t, K.with1 - 0.2, K.with1 + 0.05); sprite(lay(2), () => tiffin(boxAt[0], boxAt[1] + 17, 9, 3, 4, { tag: R.MARI })); S.dis = 0; }
  if (dusk) {
    ui(() => { stamp(L.evening, 80, 52, t, K.evening4, { r: R.PAPER, quiet: true }); stamp(L.backhome, 80, 66, t, K.back4, { sy: 2, r: R.AMB }); });
    return { amb: -0.4, cool: 0.35, lights: [{ x: 119, y: 160, r: 48, k: 1.5 }], zoom: [52, 90] };
  }
  ui(() => {
    if (t >= K.dabba - ANT) { const a = seg(t, K.dabba - ANT, K.dabba + 0.12, ease.back); banner(80, 50 - Math.round((1 - a) * 6), 92, 13, R.BRICK); text(L.dabba, 80, 53 - Math.round((1 - a) * 6), { center: true, r: R.PAPER, l: 4, sh: [R.INK, 0] }); }
    stamp(L.y1890, 80, 72, t, K.y1890, { sc: 2, r: R.AMB, grad: true });
    stamp(L.onecust, 80, 94, t, K.one1, { r: R.PAPER }); });
  return { amb: 0, zoom: [52, 90] };
}

// ------------------------------------------------------------------ scene 2: three bands, one box (bicycle, train, a crate on a head)
function band(i, t, tin, draw) {
  const y0 = 34 + i * 60, a = tin === null ? 1 : seg(t, tin - 0.08, tin + 0.2, ease.o3); if (a <= 0) return;
  S.clip = [0, y0, W, y0 + 58]; S.cx = -Math.round((1 - a) * 184);
  draw(y0, y0 + 58);
  S.clip = null; rect(0, y0 - 1, 180, 1, R.CREAM, 3); rect(0, y0 + 58, 180, 1, R.CREAM, 1); S.cx = 0;
}
function sceneModes(t) {
  boardBg();
  for (let i = 1; i < 3; i++) { const y0 = 34 + i * 60; // the next two ways wait as dark slots
    for (let y = y0; y < y0 + 58; y++) for (let x = 0; x < W; x++) px(x, y, R.INK, bay(x, y) < 0.3 ? 2 : 1);
    rect(0, y0 - 1, 180, 1, R.CREAM, 1); rect(0, y0 + 58, 180, 1, R.CREAM, 0); tiffin(80, y0 + 44, 15, 3, 7, { r: R.INK, dark: -2 }); }
  band(0, t, null, (y0, y1) => {
    const gy = y1 - 2, go = Math.max(0, t - K.by2 + 0.1), s = 54 * (go - (1 - Math.exp(-go * 5)) / 5);
    dith(0, y0, 180, gy, R.HAZE, 2.2, 4.3);
    skyline(gy, s * 0.2 + 10, 5, R.HAZE, 2, 8, 28, 15); skyline(gy, s * 0.5 + 50, 12, R.BRICK, 2, 5, 15, 19, 0.2);
    const hx = Math.round(2 - s); if (hx > -60) { rect(hx, y0, 52, gy - y0, R.SAND, 2); rect(hx + 50, y0, 2, gy - y0, R.SAND, 1); rect(hx + 16, gy - 36, 18, 36, R.WOOD, 1); rect(hx + 17, gy - 35, 7, 35, R.WOOD, 2); rect(hx + 26, gy - 35, 7, 35, R.WOOD, 2); px(hx + 31, gy - 18, R.YEL, 3); box(hx + 38, y0 + 8, 10, 10, R.INK, 1); rect(hx + 39, y0 + 9, 8, 8, R.SKY, 3); }
    rect(0, gy, 180, 2, R.STEEL, 1); for (let x = -(Math.round(s) % 14); x < 180; x += 14) rect(x, gy, 6, 1, R.STEEL, 2);
    const bx = lerp(64, 112, seg(t, K.by2 - 0.1, K.bicycle2 + 0.3, ease.io)) + Math.sin(t * 2) * 1.2, sw = Math.round(Math.sin(t * 7) * 1);
    let tb;
    sprite(lay(1), () => { const Bk = bicycle(bx, gy, s / 7);
      tiffin(Bk.rack[0] - 3, Bk.rack[1], 5, 3, 3, { tag: R.TEAL }); tiffin(Bk.rack[0] + 3, Bk.rack[1], 5, 3, 3, { tag: R.ROSE });
      person({ ...CARRIER, x: Bk.seat[0] + 2, gy: Bk.seat[1] + 17, feet: Bk.ped, lean: 4, hands: { b: Bk.bar, fr: [Bk.bar[0] + 1, Bk.bar[1]] } });
      tb = [Bk.hang[0] + 3 + sw, Bk.hang[1] + 14]; line(Bk.hang[0], Bk.hang[1] - 1, tb[0], tb[1] - 12, R.TIN, 2); tiffin(tb[0], tb[1], 5, 3, 3, { tag: R.MARI }); });
    track(tb[0] - 4, tb[1] - 13, tb[0] + 4, tb[1] + 1, t);
    stamp(L.bicycle, 22, y0 + 16, t, K.bicycle2, { left: true, r: R.PAPER, quiet: true });
  });
  band(1, t, K.then2, (y0, y1) => {
    const gy = y1 - 3, s = t * 96;
    dith(0, y0, 180, gy, R.HAZE, 2.6, 4.4); skyline(gy, s * 0.15, 31, R.HAZE, 2, 6, 20, 15);
    rect(0, y0 + 7, 180, 1, R.INK, 2); for (let x = 180 - (Math.round(s) % 74); x > -12; x -= 74) { rect(x, y0 + 4, 2, gy - y0 - 4, R.STEEL, 1); rect(x - 6, y0 + 5, 14, 1, R.STEEL, 1); }
    rect(0, gy, 180, 1, R.STEEL, 3); for (let x = -(Math.round(s) % 6); x < 180; x += 6) rect(x, gy + 1, 3, 2, R.WOOD, 1);
    const tx = Math.round(lerp(-176, 14, seg(t, K.then2 - 0.05, K.train2 + 0.12, ease.o3)));
    sprite(lay(2), () => { for (let k = -1; k <= 1; k++) coach(tx + k * 154, gy, 152, { doorX: k === 0 ? 76 : undefined, door: 1 }); crate(tx + 76, gy - 14, 18, { tags: TAGS, seed: 1 }); crate(tx + 76, gy - 7, 18, { tags: TAGS }); });
    track(tx + 67, gy - 17, tx + 73, gy - 9, t);
    stamp(L.train, 22, y0 + 4, t, K.train2, { left: true, r: R.PAPER, quiet: true });
  });
  band(2, t, K.in2, (y0, y1) => {
    const gy = y1 + 16, s = t * 30;
    dith(0, y0, 180, y1, R.HAZE, 3, 4.4); skyline(y1, s * 0.6, 21, R.BRICK, 2, 30, 46, 27);
    for (let i = Math.floor((s * 0.6) / 27) - 1; i < Math.floor((s * 0.6) / 27) + 9; i++) { const x = Math.round(i * 27 - s * 0.6); rect(x, y1 - 22, 24, 3, TAGS[((i % 3) + 3) % 3], 3); rect(x, y1 - 19, 24, 1, TAGS[((i % 3) + 3) % 3], 1); rect(x + 4, y1 - 16, 14, 16, R.INK, 2); }
    let P;
    sprite(lay(3), () => { P = person({ ...CARRIER, x: 112, gy, walk: (t * 1.9) % 1, hands: { b: [102, gy - 50], fr: [124, gy - 50] } }); crate(P.hx, P.hy - 11, 40, { tags: TAGS }); });
    track(P.hx - 4, P.hy - 21, P.hx + 2, P.hy - 14, t);
    stamp(L.crate, 22, y0 + 4, t, K.crate2, { left: true, r: R.PAPER, quiet: true });
  });
  return { amb: 0 };
}

// ------------------------------------------------------------------ scene 3a: the relay map (no one carries it the whole way)
const ROUTE = [[58, 110], [120, 110], [120, 134], [58, 134], [58, 158], [112, 158]];
function sceneRoute(t) {
  boardBg();
  pathLine(ROUTE, R.CREAM, 1, 1);
  const v = seg(t, K.no3 - 0.05, K.way3e + 0.25, (x) => x), n = 4, cur = Math.min(n - 1, Math.floor(v * n)), ub = (cur + sm(clamp(v * n - cur))) / n;
  // the part already travelled glows
  withEm(() => { for (let k = 0; k <= Math.floor(ub * 120); k++) { const p = pathPt(ROUTE, k / 120); px(p[0], p[1], R.MARI, 3); px(p[0] + 1, p[1] + 1, R.MARI, 3); } });
  homeIcon(55, 105); officeIcon(122, 160, R.MARI);
  for (let i = 0; i < n; i++) { const carrying = i === cur, u = carrying ? ub : i < cur ? (i + 1) / n - 0.02 : i / n + 0.03, p = pathPt(ROUTE, u);
    sprite(lay(i), () => mini(p[0], p[1] + 3, carrying ? t * 4 : 0, { box: carrying ? R.MARI : undefined, dark: carrying ? 0 : 1, f: 1 }));
    if (carrying) track(p[0] - 4, p[1] - 21, p[0] + 4, p[1] - 9, t); }
  ui(() => drawLines(D.noone, 52, t));
  return { amb: 0, zoom: [45, 62] };
}
// ------------------------------------------------------------------ scene 3b: the lid and its code
const CODE = [['D', 40, 100, -1], ['4', 72, 100, 0], ['S', 104, 100, -1], ['8', 56, 124, -1], ['P', 72, 124, 1], ['2', 88, 124, 2]];
function sceneLid(t) {
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) px(x, y, R.WOOD, y % 26 === 0 ? 0 : (hash2(x >> 5, (y / 26) | 0) < 0.35 ? 2 : 1));
  for (const [x, y] of [[-38, 120], [198, 120], [20, 262], [140, 262], [20, -22], [140, -22]]) lidTop(x, y, 54);
  const pop = seg(t, CUT.lid, CUT.lid + 0.25, ease.back);
  for (let y = 60; y < 186; y++) for (let x = 20; x < 150; x++) if ((x - 86) * (x - 86) + (y - 126) * (y - 126) < 58 * 58 && bay(x, y) < 0.5) shade(x, y, -1);
  lidTop(80, 120, Math.round(50 + 6 * pop));
  const keys = [K.station3, K.building3, K.floor3], names = [L.station, L.building, L.floor];
  const painted = seg(t, K.a3 + 0.05, K.code3 + 0.25, (x) => x);
  for (const [ch, x, y, k] of CODE) { const on = k >= 0 && t >= keys[k] - ANT, hot = on && t < keys[k] + 0.5; if ((x - 40) / 80 > painted * 1.2 - (y > 110 ? 0.25 : 0)) continue;
    text(ch, x, y, { sc: 2, r: on ? R.AMB : R.RED, l: on ? 4 : 2, em: on, sh: on ? [R.INK, 0] : undefined });
    if (on) { const g = hot ? Math.floor(t * 8) % 2 : 0; withEm(() => { for (let i = -3 - g; i < 18 + g; i++) { px(x + i, y - 3 - g, R.AMB, 4); px(x + i, y + 16 + g, R.AMB, 4); } for (let j = -3 - g; j < 17 + g; j++) { px(x - 3 - g, y + j, R.AMB, 4); px(x + 17 + g, y + j, R.AMB, 4); } }); } }
  stamp(L.shortcode, 80, 50, t, K.a3 + 0.08, { r: R.PAPER, quiet: true });
  for (let k = 0; k < 3; k++) if (t >= keys[k] - ANT) { const y = 180 + k * 10, ch = CODE.find((c) => c[3] === k)[0]; text(ch, 36, y, { r: R.AMB, l: 4, sh: [R.INK, 0], ol: [R.INK, 0] }); stamp(names[k], 52, y, t, keys[k], { left: true, r: R.PAPER, quiet: true }); }
  return { amb: 0, lights: [{ x: 60, y: 96, r: 60, k: 0.6 }] };
}

// ------------------------------------------------------------------ scene 4: the station, and the bar that stops short of 40
function sceneStation(t) {
  skyGrad(0, 150, R.HAZE, 2.4, 4.3);
  const gy = 194, open = seg(t, B[4] + 0.05, K.station4e, ease.io), RUN = [K.crates4 - 0.3, K.crates4 + 0.2, K.crates4 + 0.7, K.crates4 + 1.2, K.crates4 + 1.7, K.crates4 + 2.2], DT = 0.62;
  const inside = RUN.filter((r) => t >= r + DT).length;
  sprite(lay(0), () => { for (let k = -1; k <= 1; k++) coach(-34 + k * 184, gy, 182, { h: 64, doorX: k === 0 ? 116 : undefined, door: open }); });
  if (open > 0.6) for (let j = 0; j < Math.min(inside, 6); j++) crate(82, gy - 6 - j * 9, 18, { tags: TAGS, seed: j });
  for (let y = gy; y < H; y++) for (let x = 0; x < W; x++) px(x, y, R.STEEL, y < gy + 2 ? 4 : (bay(x, y) < 0.3 ? 2 : 1));
  withEm(() => rect(0, gy + 2, 180, 1, R.YEL, 3));
  RUN.forEach((r, i) => { const u = (t - r) / DT; if (u <= 0 || u >= 1.15) return; const x = lerp(140, 90, clamp(u)); if (u > 1) S.dis = (u - 1) / 0.15;
    sprite(lay(1 + (i % 3)), () => { const P = person({ ...CARRIER, x, gy: gy + 3, f: -1, walk: (t * 3.1 + i * 0.3) % 1, lean: -2, hands: { b: [x + 9, gy - 48], fr: [x - 11, gy - 48] } }); crate(P.hx, P.hy - 13, 30, { tags: TAGS, seed: i }); }); S.dis = 0; });
  rect(42, 60, 6, gy - 60, R.STEEL, 2); rect(42, 60, 1, gy - 60, R.STEEL, 3); rect(40, gy - 3, 10, 3, R.STEEL, 1);
  // the bar: it fills while the crates go in, and stops before the mark
  const f = seg(t, K.crates4 - 0.3, K.seconds4e, (x) => x) * 0.88, bh = Math.round(lerp(17, 66, seg(t, K.under4 - 0.2, K.under4 - 0.05, ease.o)));
  ui(() => { uiBox(24, 44, 132, bh, { r: R.INK });
    withEm(() => { rect(38, 50, 104, 6, R.INK, 0); rect(39, 51, 102, 4, R.INK, 3); rect(39, 51, Math.round(102 * f), 4, R.MINT, 3); rect(39, 51, Math.round(102 * f), 1, R.MINT, 4); rect(139, 48, 2, 10, R.AMB, 4); });
    stamp(L.under, 80, 62, t, K.under4, { r: R.PAPER, quiet: true });
    stamp(L.n40, 80, 72, t, K.n40, { sc: 3, r: R.AMB, grad: true });
    stamp(L.seconds, 80, 97, t, K.seconds4, { r: R.PAPER, quiet: true }); });
  return { amb: 0, zoom: [36, 90] };
}

// ------------------------------------------------------------------ scene 5: the case study page
function sceneHarvard(t) {
  boardBg();
  ui(() => { uiBox(12, 46, 156, 54, { r: R.TEAL }); drawLines(D.harv, 54, t, { r: R.AMB }); drawLines(D.studied, 76, t); });
  const up = seg(t, K.the5 - 0.1, K.case5 + 0.1, ease.o3); if (up <= 0) return { amb: 0 };
  const py = Math.round(lerp(330, 106, up));
  withEm(() => { rect(18, py, 126, 104, R.PAPER, 4); rect(18, py, 126, 1, R.PAPER, 3); rect(144, py + 3, 2, 103, R.INK, 1); rect(21, py + 104, 125, 2, R.INK, 1); for (let i = 0; i < 8; i++) rect(136 + i, py, 8 - i, i + 1, R.TEAL, 0); for (let i = 0; i < 8; i++) px(136 + i, py + i, R.PAPER, 2); });
  if (t >= K.case5 - ANT) text(L.casestudy, 26, py + 6, { r: R.STEEL, l: 2 });
  withEm(() => rect(26, py + 16, 80, 1, R.STEEL, 3));
  const pl = { plain: true, quiet: true, l: 0 };
  stamp(L.ontime, 80, py + 22, t, K.on5, { ...pl, sc: 2, r: R.BRICK, l: 2 });
  stamp(L.delivery, 80, py + 42, t, K.delivery5, { ...pl, sy: 2, r: R.INK });
  stamp(L.everytime, 80, py + 62, t, K.every5, { ...pl, sy: 2, r: R.INK });
  for (let i = 0; i < 5; i++) { const x = 40 + i * 20, c = seg(t, K.every5 + 0.1 + i * 0.13, K.every5 + 0.22 + i * 0.13, ease.back); tiffin(x, py + 100, 7, 3, 3, { tag: TAGS[i % 3] }); if (c > 0) checkMark(x - 3, py + 80 - Math.round((1 - c) * 3), R.MINT); }
  return { amb: 0 };
}

// ------------------------------------------------------------------ scene 6: the sorting board (the lesson)
const HX = [62, 90, 118], T0L = B[6] - 2.4;
function sceneLesson(t) {
  boardBg();
  const paths = (i, j) => [[HX[i], 112], [HX[i], 120], [90, 120], [90, 138], [HX[j], 138], [HX[j], 146]];
  for (let i = 0; i < 3; i++) pathLine(paths(i, i), R.CREAM, 1);
  for (let i = 0; i < 3; i++) { homeIcon(HX[i], 112); officeIcon(HX[i], 160, TAGS[i]); }
  mini(79, 135, 0, { f: 1 }); mini(101, 135, 0, { f: -1 });
  const m0 = Math.floor((t - T0L) / 0.42);
  for (let m = m0 - 6; m <= m0; m++) { if (m < 0) continue; const u = (t - (T0L + m * 0.42)) / 2.1; if (u <= 0) continue; const i = m % 3, j = Math.floor(hash(m * 7 + 3) * 3);
    if (u < 1) { const p = pathPt(paths(i, j), u); sprite(lay(m % 8), () => tiffin(p[0], p[1] + 3, 5, 2, 3, { tag: TAGS[j] })); }
    else if (u < 1.3) { const c = ease.back(clamp((u - 1) / 0.12)); checkMark(HX[j] + 7, 152 - Math.round(c * 2), R.MINT); } }
  ui(() => { stamp(L.lesson, 80, 50, t, K.lesson6 - 0.1, { r: R.AMB }); drawLines(D.lesson, 62, t); });
  return { amb: 0, zoom: [45, 50] };
}

// ------------------------------------------------------------------ scene 7: Busier at night (one line from the phone to the calendar)
function custDot(x, y, lv = 4) { withEm(() => { rect(x - 2, y - 7, 5, 5, R.PAPER, lv); rect(x - 3, y - 1, 7, 3, R.PAPER, lv - 1); }); }
function card(y, t, t0) { // a dark panel that opens on its word
  const a = seg(t, t0 - ANT - 0.06, t0 + 0.08, ease.o); if (a <= 0) return false; const h = Math.max(4, Math.round(34 * a));
  withEm(() => { rect(17, y, 130, h, R.BLUE, 0); for (let j = 1; j < h - 1; j++) for (let i = 1; i < 129; i++) if (bay(17 + i, y + j) < 0.2) px(17 + i, y + j, R.BLUE, 1); rect(17, y, 130, 1, R.BLUE, 2); rect(17, y + h - 1, 130, 1, R.BLUE, 1); rect(17, y, 1, h, R.BLUE, 2); rect(146, y, 1, h, R.BLUE, 1); });
  return a >= 1;
}
function sceneBusier(t) {
  skyGrad(0, H, R.SKY, 0.3, 1.7); stars(t, 18, 46, 9);
  const fx = seg(t, K.busier7 - 0.1, K.busier7 + 0.3, ease.io), ry = Math.round(lerp(144, 82, fx)), fixed = seg(t, K.system7 - 0.05, K.system7 + 0.2);
  if (fx < 1) { S.dis = fx; drawLines(D.ask, 52, t); S.dis = 0; }
  // the row: a phone, a line with a gap, a calendar
  const got = fixed >= 1 ? Math.min(11, Math.floor((t - K.system7 - 0.2) / 0.42) + 1) : -1;
  phone(24, ry - 16, 3, (x, y) => handset(x + 3, y + 12, R.PAPER, 4), 21, 33);
  if (Math.floor(t * 6) % 2 && t < K.system7) withEm(() => { for (const sx of [-1, 1]) { const bx = sx < 0 ? 21 : 47; px(bx, ry - 14, R.AMB, 4); px(bx + sx, ry - 16, R.AMB, 4); px(bx + sx * 2, ry - 18, R.AMB, 4); } });
  calendar(106, ry - 16, 34, 32, { mark: got >= 0 ? got % 12 : -1 });
  withEm(() => { for (let x = 47; x < 104; x++) { const gap = x > 66 && x < 86; if (gap && fixed <= 0) continue; if (gap) { if ((x - 67) / 19 > fixed) continue; rect(x, ry, 1, 2, R.BLUE, 4); } else rect(x, ry, 1, 2, fixed > 0 ? R.BLUE : R.STEEL, 3); }
    if (fixed <= 0) { px(67, ry + 2, R.STEEL, 2); px(68, ry + 3, R.STEEL, 2); px(85, ry + 2, R.STEEL, 2); px(84, ry + 3, R.STEEL, 2); } });
  const T0 = K.customers7 - 0.2;
  for (let m = 0; m < 30; m++) { const st = T0 + m * 0.42, a = t - st; if (a <= 0 || a > 1.6) continue; const lostOne = st + 0.33 < K.system7; let x = 48 + a * 56, y = ry - 2;
    if (lostOne && x > 68) { const d = a - 20 / 56; x = 68 + d * 20; y += d * d * 150; if (y > ry + 70) continue; S.dis = clamp(d * 1.3); custDot(Math.round(x), Math.round(y), 3); S.dis = 0; continue; }
    if (x < 104) custDot(Math.round(x), y, 4); }
  if (fx < 1) { S.dis = fx; for (let m = 0; m < 12; m++) { const st = T0 + m * 0.42; if (st + 0.33 >= K.system7 || t < st + 1.0) continue; custDot(64 + (m % 4) * 9, ry + 66 - Math.floor(m / 4) * 11, 2); } S.dis = 0; }
  if (fx <= 0) return { amb: 0 };
  // one system: the header, a blue rail, three cards
  stamp(L.onesys, 80, 50, t, K.one7, { r: R.BLUE, l: 4, spark: R.BLUE });
  const cy = [104, 139, 174], on = [K.ai7, K.chat7, K.booking7], rail = on.filter((k) => t >= k - ANT).length;
  if (rail) withEm(() => { const y1 = cy[rail - 1] + 18; rect(12, 99, 2, y1 - 99, R.BLUE, 3); for (let k = 0; k < rail; k++) { rect(12, cy[k] + 16, 6, 2, R.BLUE, 3); rect(11, cy[k] + 15, 4, 4, R.BLUE, 4); } });
  // card 1: the receptionist answers every call
  if (card(cy[0], t, K.ai7)) { const y = cy[0]; stamp(L.ai, 23, y + 4, t, K.ai7, { left: true, r: R.AMB, quiet: true });
    const ans = t >= K.answers7; phone(24, y + 13, 3, (x, y2) => { handset(x - 1, y2 + 5, ans ? R.MINT : R.PAPER, 4); }, 15, 19);
    if (!ans && Math.floor(t * 8) % 2) withEm(() => { px(22, y + 13, R.AMB, 4); px(40, y + 13, R.AMB, 4); px(21, y + 11, R.AMB, 4); px(41, y + 11, R.AMB, 4); });
    if (ans) withEm(() => { for (let i = 0; i < 6; i++) { const hgt = 1 + Math.round(Math.abs(Math.sin(t * 9 + i * 1.3)) * 4); rect(43 + i * 2, y + 22 - hgt, 1, hgt * 2, R.MINT, 3); } });
    stamp(L.everycall, 58, y + 19, t, K.every7, { left: true, r: R.PAPER, quiet: true }); }
  // card 2: a chat on your website
  if (card(cy[1], t, K.chat7)) { const y = cy[1]; stamp(L.chat, 23, y + 4, t, K.chat7, { left: true, r: R.AMB, quiet: true });
    const pg = browser(23, y + 13, 30, 19); if (t >= K.chat7 + 0.15) bubble(pg[0] + 1, pg[1] + 1, 14, 4, R.STEEL, 3, -1); if (t >= K.on7) bubble(pg[0] + 11, pg[1] + 6, 16, 4, R.BLUE, 3, 1);
    stamp(L.onyour, 58, y + 14, t, K.on7, { left: true, r: R.PAPER, quiet: true }); stamp(L.website, 58, y + 23, t, K.website7, { left: true, r: R.PAPER, quiet: true }); }
  // card 3: every booking sent to your phone and your calendar
  if (card(cy[2], t, K.booking7)) { const y = cy[2]; stamp(L.booking, 23, y + 4, t, K.booking7, { left: true, r: R.AMB, quiet: true });
    const sent = seg(t, K.sent7, K.phone7, (x) => x);
    calendar(23, y + 14, 24, 18, { mark: t >= K.calendar7b ? 5 : -1 });
    phone(54, y + 13, 3, (x, y2) => { if (t >= K.phone7) checkMark(x + 1, y2 + 4); }, 13, 19);
    if (sent > 0 && sent < 1) withEm(() => rect(Math.round(lerp(48, 52, sent)), y + 21, 2, 2, R.PAPER, 4));
    if (t >= K.calendar7b) stamp('Booked', 72, y + 19, t, K.calendar7b + 0.1, { left: true, r: R.MINT, spark: R.MINT }); }
  return { amb: 0 };
}

// ------------------------------------------------------------------ the Busier lockup (copied)
function lockup(t) {
  const k = OW / 1080, lt = t - (K.url - 0.1);
  if (lt < 0) return;
  const a = sm(clamp(lt / 0.35));
  const g = ctx.createRadialGradient(480 * k, 760 * k, 60 * k, 480 * k, 760 * k, 900 * k);
  g.addColorStop(0, `rgba(8,10,26,${0.9 * a})`); g.addColorStop(1, `rgba(8,10,26,${0.7 * a})`);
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
const SCENES = { title: sceneTitle, intro: (t) => sceneDoor(t, false), modes: sceneModes, route: sceneRoute, lid: sceneLid, station: sceneStation,
  home: (t) => sceneDoor(t, true), harvard: sceneHarvard, lesson: sceneLesson, busier: sceneBusier };
function renderScene(name, t, img) {
  main.fill(0); S.cur = main; S.cx = 0; S.cy = 0; S.em = 0; S.dis = 0; S.clip = null;
  uiBuf.fill(0);
  const cfg = SCENES[name](t);
  S.cx = 0; S.cy = 0; S.dis = 0; S.clip = null;
  resolve(img.data, cfg);
  if (cfg.zoom) zoom2(img.data, cfg.zoom[0], cfg.zoom[1]);
  resolveUI(img.data);
}
const SHAKES = [[K.n5000, 1, 0.12], [K.n200000, 1, 0.12], [K.lost0, 2, 0.2], [K.y1890, 1, 0.12], [K.n40, 2, 0.18], [K.on5, 1, 0.12], [K.back4, 1, 0.12], [K.system7, 1, 0.12]];
function shakeAt(t) {
  let a = 0; for (const [s, amp, d] of SHAKES) if (t >= s && t < s + d) a = Math.max(a, amp * (1 - (t - s) / d));
  if (a <= 0) return [0, 0];
  const f = Math.floor(t * 30); return [Math.round((hash(f * 3) - 0.5) * 2 * a), Math.round((hash(f * 7 + 1) - 0.5) * 2 * a)];
}
function frame(i, t) {
  t = Math.min(t, DUR - 1e-4);
  const name = sceneAt(t);
  let trans = null;
  for (const [n, c] of PLAN) { if (c > 0 && t >= c - TW / 2 && t < c + TW / 2) { const idx = PLAN.findIndex((p) => p[0] === n); trans = { from: PLAN[idx - 1][0], to: n, p: (t - (c - TW / 2)) / TW, type: TRANS[n] }; } }
  const s = OW / W, [dx, dy] = shakeAt(t);
  ctx.imageSmoothingEnabled = false; ctx.fillStyle = '#0b0a16'; ctx.fillRect(0, 0, OW, OH);
  if (trans) {
    renderScene(trans.from, t, imgA); renderScene(trans.to, t, imgB);
    const p = sm(clamp(trans.p));
    if (trans.type === 'iris') { // the lid opens out of the box on the map
      const A = imgA.data, Bd = imgB.data, cx = lerp(128, 80, p), cy = lerp(180, 112, p), r = p * 240;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if ((x - cx) * (x - cx) + (y - cy) * (y - cy) < r * r) { const o = (y * W + x) * 4; A[o] = Bd[o]; A[o + 1] = Bd[o + 1]; A[o + 2] = Bd[o + 2]; }
      sctx.putImageData(imgA, 0, 0); ctx.drawImage(sc, 0, 0, W, H, Math.round(dx * s), Math.round(dy * s), OW, OH);
    } else { // push: the next level comes in from the right (or from above for the last one), like a hand-off
      const off = Math.round(p * (trans.type === 'drop' ? H : W));
      sctx.putImageData(imgA, 0, 0); if (trans.type === 'drop') ctx.drawImage(sc, 0, 0, W, H, 0, off * s, OW, OH); else ctx.drawImage(sc, 0, 0, W, H, -off * s, 0, OW, OH);
      sctx.putImageData(imgB, 0, 0); if (trans.type === 'drop') ctx.drawImage(sc, 0, 0, W, H, 0, (off - H) * s, OW, OH); else ctx.drawImage(sc, 0, 0, W, H, (W - off) * s, 0, OW, OH);
    }
  } else { renderScene(name, t, imgA); sctx.putImageData(imgA, 0, 0); ctx.drawImage(sc, 0, 0, W, H, Math.round(dx * s), Math.round(dy * s), OW, OH); }
  // the start flash: the poster goes dark and the level begins
  if (t >= START && t < START + 0.1) { ctx.fillStyle = `rgba(255,244,224,${0.45 * (1 - (t - START) / 0.1)})`; ctx.fillRect(0, 0, OW, OH); }
  lockup(t);
}

window.KF = { width: OW, height: OH, fps: 30, duration: DUR, canvas, marks: TL.beats.map((b, i) => ({ name: 'b' + i, t: b.start + 0.5 })), render: (i, t) => frame(i, t) };
window.KF_READY = true;
