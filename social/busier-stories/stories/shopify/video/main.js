// main.js: "The snowboard shop" (Shopify) as a pixel game. 180x320 indexed buffer, lit, scaled 6x with nearest neighbour.
// Every action is keyed to a word of ../timeline.json (looked up by text and beat), so a re-voice re-times the film.
// Levels: hook (mountain jump) > map (LEVEL 2004, Ottawa) > street (Snowdevil) > boss battle (clunky software, forge)
// > queue of shopkeepers > inventory (side story) > level-up fanfare (2006, SHOPIFY) > town map > lesson > Busier street > lockup.
import { W, H, R, S, main, lay, clamp, lerp, hash, hash2, bay, bay2, sm, ease, seg, kf, px, get, shade, rect, line, ell, shEll, box, fillPoly, limb,
  withEm, beginLayer, endLayer, sprite, resolve, initFont, text, textW, wrap, rgbOf, ui, uiBuf, resolveUI, zoom2 } from './engine.js';
import { person, HERO, PARTNER, KEEPERS, BARBER, board, rider, toolItem, coin, sparkle, sparkleRing, heart, snowflakeIcon, boardIcon,
  uiBox, banner, skyGrad, pine, snowfall, stars, shopFront, bossMachine, phoneNPC } from './sprites.js';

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
  0: ['snowboards', 'online'], 1: ['2004', 'ottawa', 'tobilutke', 'partner', 'scottlake', 'opened', 'snowdevil', 'online', 'snowboard', 'shop'],
  2: ['store', 'software', 'clunky', 'expensive', 'so', 'tobi', 'built', 'his', 'own'], 3: ['then', 'other', 'saw', 'asked', 'use'],
  4: ['snowboards', 'became', 'side', 'story', 'in', '2006', 'launched', 'as', 'shopify'], 5: ['ten', 'years', 'later', 'about', 'four', 'hundred', 'thousand', 'merchants', 'using'],
  6: ['lesson', 'best', 'tools', 'owners', 'tired', 'clunky', 'way'],
  7: ['you', 'build', 'yours', 'busier', 'one', 'system', 'built', 'run', 'website', 'online', 'booking', 'quotes', 'invoices', 'ai', 'receptionist', 'answers', 'every', 'call', 'busierca'],
};
for (const b in keyList) for (const k of keyList[b]) { const w = word(k, +b); K0[k + b] = w.start; K0[k + b + 'e'] = w.end; }
{ const w = word('you', 7, 1); K0.you7b = w.start; const a = word('and', 7, 2); K0.andAI7 = a.start; } // "you:" and the "and" before "an AI"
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

// ------------------------------------------------------------------ dialogue pages (all from the timeline)
const D = {
  hook: dialog(0, 'He', 'online.', 15, { pre: 5 }),
  shop: dialog(1, 'an', 'shop.', 15),
  b2a: dialog(2, 'the', 'software', 15),
  b2b: dialog(2, 'clunky', 'expensive.', 15),
  b2c: dialog(2, 'So', 'own.', 15),
  b3: dialog(3, 'Then', 'it.', 15),
  b4: dialog(4, 'The', 'story.', 15),
  ten: dialog(5, 'Ten', 'later,', 15, { strip: true }),
  num: dialog(5, 'about', 'merchants', 15),
  lesson: dialog(6, ['the', 1], 'way.', 15),
  lessonH: dialog(6, 'The', 'lesson:', 15),
  you: dialog(7, 'You', 'yours.', 15),
  tobi: dialog(1, 'Tobi Lütke', 'Tobi Lütke', 15),
  scott: dialog(1, 'Scott Lake', 'Scott Lake', 15),
  y2004: dialog(1, '2004,', '2004,', 15, { strip: true }),
  ottawa: dialog(1, 'Ottawa,', 'Ottawa,', 15, { strip: true, upper: true }),
};

// ------------------------------------------------------------------ scene plan (cuts on beat starts and on words)
const CUT = {
  map: K.b[1], street: K.tobilutke1 - 0.12, arena: K.b[2], inv: K.b[4] - 0.04, fan: K.in4 - 0.06, town: K.b[5], lesson: K.b[6], busier: K.b[7], lock: K.busierca7 - 0.1,
};
const PLAN = [['hook', 0], ['map', CUT.map], ['street', CUT.street], ['arena', CUT.arena], ['inv', CUT.inv], ['fan', CUT.fan], ['town', CUT.town], ['lesson', CUT.lesson], ['busier', CUT.busier]];
const TRANS = { map: 'diamond', street: 'iris', arena: 'battle', inv: 'none', fan: 'flash', town: 'diamond', lesson: 'diamond', busier: 'diamond' };
const TW = 0.2; // transition length, centred on the cut
function sceneAt(t) { let s = PLAN[0][0]; for (const [n, c] of PLAN) if (t >= c) s = n; return s; }

// screen shake events [time, amplitude px, duration]
const SHAKES = [];
const step12 = (t) => Math.floor(t * 12) / 12; // animate characters on twos

// ------------------------------------------------------------------ shared scenery
function nightSky(t, top = R.SKY) {
  S.cx = 0; S.cy = 0; skyGrad(0, 200, R.SKY, 0, 3.6);
  stars(t, 46, 140, 7);
  shEll(146, 92, 7, 7, R.PAPER, 3, { lx: 0.6, ly: -0.5 }); withEm(() => { px(144, 90, R.PAPER, 4); px(147, 95, R.PAPER, 2); });
}
function skyline(camX, base, par = 0.25, t = 0) {
  S.cx = camX * par;
  for (let k = -2; k < 16; k++) {
    const bx = k * 17 + Math.floor(hash(k * 3) * 6), bw = 12 + Math.floor(hash(k * 5) * 7), bh = 24 + Math.floor(hash(k * 7) * 34);
    for (let j = 0; j < bh; j++) for (let i = 0; i < bw; i++) px(bx + i, base - j, R.WALL, i === 0 ? 2 : 1);
    withEm(() => { for (let j = 4; j < bh - 3; j += 5) for (let i = 2; i < bw - 2; i += 3) { const on = hash2(k * 31 + i, j + Math.floor(t * 0.4 + hash(k * 9 + i * 3 + j) * 9) * 0) > 0.55; if (on) px(bx + i, base - bh + j, R.AMB, hash2(i + k, j) > 0.5 ? 3 : 2); } });
    for (let i = 0; i < bw; i++) if (hash(i + k * 17) > 0.2) px(bx + i, base - bh - 1, R.SNOW, 2);
  }
  // a gothic tower with a lit clock (generic, no landmark detail)
  const tx = 132; for (let j = 0; j < 70; j++) { const hw = j > 62 ? Math.max(0, 70 - j) * 0.5 : j > 52 ? 3 : 4; for (let i = -hw; i <= hw; i++) px(tx + i, base - j, R.WALL, i < 0 ? 2 : 1); }
  withEm(() => { ell(tx, base - 46, 2, 2, R.AMB, 3); px(tx, base - 46, R.AMB, 4); });
  S.cx = 0;
}
function streetGround(camX, t, o = {}) {
  S.cx = camX;
  const x0 = Math.floor(camX) - 2;
  for (let x = x0; x < x0 + 184; x++) {
    for (let y = 206; y < 216; y++) { const fp = hash2(Math.floor(x / 3), y) > 0.93; px(x, y, R.SNOW, y === 206 ? 4 : fp ? 2 : (bay(x, y) < 0.25 ? 2 : 3)); }
    px(x, 216, R.STEEL, 3); px(x, 217, R.STEEL, 2); px(x, 218, R.STEEL, 1);
    for (let y = 219; y < 320; y++) { const tr = (Math.abs(((y - 219) % 40) - 14) < 2) || (Math.abs(((y - 219) % 40) - 30) < 2); const slush = hash2(Math.floor(x / 4) + y * 3, Math.floor(y / 3)) > 0.82; let l = 1 + (bay(x, y) < 0.18 ? 1 : 0); let r = R.FLOOR; if (slush) { r = R.SNOW; l = 1; } if (tr && hash2(x, y) > 0.3) { r = R.FLOOR; l = 0; } px(x, y, r, l); }
  }
  // snowbank at the curb and a near bank at the bottom
  for (let x = x0; x < x0 + 184; x++) { const hh = 2 + Math.round((Math.sin(x * 0.13) + 1) * 1.5 + hash(x) * 1.5); for (let j = 0; j < hh; j++) px(x, 219 + j, R.SNOW, j === 0 ? 4 : 3); }
  S.cx = camX * 1.25;
  const nx0 = Math.floor(camX * 1.25) - 2;
  for (let x = nx0; x < nx0 + 184; x++) { const top = 292 + Math.round(Math.sin(x * 0.05) * 5 + Math.sin(x * 0.17) * 2); for (let y = top; y < 320; y++) px(x, y, R.SNOW, y === top ? 4 : y < top + 3 ? 3 : (bay(x, y) < 0.3 ? 1 : 2)); }
  S.cx = 0;
}
function lamp(x, top, camX) { S.cx = camX; rect(x, top, 2, 206 - top, R.STEEL, 2); px(x, top, R.STEEL, 3); rect(x - 4, top - 2, 8, 2, R.STEEL, 1); withEm(() => { rect(x - 3, top, 6, 2, R.AMB, 4); px(x - 4, top + 1, R.AMB, 3); px(x + 3, top + 1, R.AMB, 3); }); S.cx = 0; }

// ------------------------------------------------------------------ HUD (only numbers the narration says)
function hud(t, sc) {
  S.cx = 0; S.cy = 0;
  if (t >= CUT.lock) return;
  // hearts
  const lives = 3; for (let i = 0; i < lives; i++) heart(113 + i * 9, 48, true);
  // level label: appears once 2004 is said, flips straight to 2006 on its word
  const show = (sc === 'street' || sc === 'arena' || sc === 'inv' || sc === 'fan' || (sc === 'map' && t > K['20041'] + 0.95));
  if (show) {
    const flip = seg(t, K['20064'] - ANT, K['20064'] + 0.1);
    text('LEVEL', 22, 49, { r: R.PAPER, l: 4, sh: [R.INK, 0], ol: [R.INK, 0] });
    const yr = flip < 0.5 ? '2004' : '2006';
    const squash = flip > 0 && flip < 1 ? Math.round(Math.sin(flip * Math.PI) * 3) : 0;
    text(yr.slice(0, 3), 70, 49, { r: R.AMB, l: 3, sh: [R.INK, 0], ol: [R.INK, 0] });
    text(yr.slice(3), 94, 49 + squash, { r: R.AMB, l: flip > 0 && flip < 1 ? 4 : 3, sh: [R.INK, 0], ol: [R.INK, 0] });
  }
  // item slot on the far left when there is no level label
  if (sc === 'hook') { uiBox(20, 44, 17, 15, { flat: true }); boardIcon(28, 51); }
}

// ------------------------------------------------------------------ scene 0: the hook, a jump over a snowy ridge at dusk
function groundHook(xw) { if (xw <= 55) return 198 - (xw / 55) * 8; if (xw <= 100) return 190 + (xw - 55) * 0.5; return 212.5 + (xw - 100) * 0.1; }
// flight: board centre x = 66 + 30t, y = 171 + 60t^2 (apex just past the lip at frame 0); land where it meets the drop
const fx = (t) => 66 + 30 * t, fy = (t) => 171 + 60 * t * t;
let LAND = 0; for (let t = 0; t < 2; t += 0.001) if (fy(t) >= groundHook(fx(t)) - 3) { LAND = t; break; }
function heroHookPos(t) {
  if (t < LAND) return { x: fx(t), y: fy(t), a: lerp(-0.22, 0.46, clamp((t + 0.3) / (LAND + 0.3))), air: true };
  const u = t - LAND, x = fx(LAND) + 40 * u + 6 * u * u;
  return { x, y: groundHook(x) - 3, a: lerp(0.46, Math.atan(0.1), seg(u, 0, 0.35)), air: false };
}
function sceneHook(t) {
  const hp = heroHookPos(t), camX = Math.max(0, hp.x - 80), camY = Math.max(0, hp.y - 200);
  // 2x shot: the crop follows the hero (board at about (80, 184) of the screen)
  const hbx = hp.x - camX, hby = hp.y - camY, ox = clamp(Math.round(hbx - 40), 0, 90), oy = clamp(Math.round(hby - 92), 0, 160);
  // sky: dusk ramp, stars, moon
  S.cx = 0; S.cy = 0; skyGrad(0, 200, R.DUSK, 0, 4.4);
  stars(t, 50, 150, 11);
  shEll(ox + 84, oy + 46, 5, 5, R.PAPER, 3, { lx: 0.7, ly: -0.4 }); withEm(() => { px(ox + 82, oy + 44, R.PAPER, 4); px(ox + 83, oy + 44, R.PAPER, 4); });
  // far mountains
  S.cx = camX * 0.12; S.cy = camY * 0.2;
  for (let x = -10; x < 220; x++) {
    const top = 158 + Math.round(Math.abs(Math.sin(x * 0.045 + 1.1)) * -26 + Math.sin(x * 0.13) * 3);
    for (let y = top; y < 215; y++) { const snowcap = y < top + 8 - Math.abs(Math.sin(x * 0.4)) * 3; const lit = Math.cos(x * 0.045 + 1.1) * Math.sign(Math.sin(x * 0.045 + 1.1)) > 0; px(x, y, snowcap ? R.SNOW : R.DUSK, snowcap ? (lit ? 3 : 2) : (lit ? 2 : 1)); }
  }
  // mid hills with pines
  S.cx = camX * 0.4; S.cy = camY * 0.5;
  for (let x = -10; x < 260; x++) { const top = 181 + Math.round(Math.sin(x * 0.045) * 4 + Math.sin(x * 0.13) * 2); for (let y = top; y < 236; y++) px(x, y, R.SNOW, y === top ? 3 : y < top + 3 ? 2 : (y > top + 9 && bay(x, y) < 0.25 ? 1 : 2)); }
  for (let k = 0; k < 22; k++) { const x = k * 12 + Math.floor(hash(k * 3 + 1) * 8), top = 181 + Math.round(Math.sin(x * 0.045) * 4 + Math.sin(x * 0.13) * 2); pine(x, top + 2, 10 + Math.floor(hash(k) * 9), 1, 1); }
  // the slope and the ridge lip (world space)
  S.cx = camX; S.cy = camY;
  const x0 = Math.floor(camX) - 2;
  for (let x = x0; x < x0 + 186; x++) {
    const g = Math.round(groundHook(x));
    for (let y = g; y < 330 + camY; y++) {
      const d = y - g; let l = d < 1 ? 4 : 3;
      const face = x > 55 && x < 100 ? 20 - (x - 55) * 0.25 : 0; if (d > 1 && d < face) l = 2; else if (d >= face && d < face + 2 && face > 0 && bay(x, y) < 0.5) l = 2; // drop face in shadow
      const rip = ((y + Math.sin(x * 0.06 + y * 0.02) * 5 + Math.sin(x * 0.17) * 1.5) % 10 + 10) % 10; if (d > face + 3 && rip < 1) l = 2;
      if (d > face + 3 && rip > 1 && rip < 2) l = 4;
      px(x, y, R.SNOW, l);
    }
    if (hash(x * 13) > 0.9) withEm(() => px(x, g + 3 + Math.floor(hash(x) * 40), R.PAPER, Math.floor(t * 6 + x) % 5 === 0 ? 4 : 3));
  }
  // tracks: up to the lip, and carved after the landing
  for (let x = x0; x < 55; x++) px(x, groundHook(x) + 1, R.SNOW, 2);
  if (!hp.air) for (let x = fx(LAND); x < hp.x - 6; x += 1) { const y = groundHook(x); px(x, y + 1, R.SNOW, 2); px(x, y + 2, R.SNOW, 2); }
  // rocks and pines on the slope
  for (const [xw, h] of [[24, 30], [118, 34], [150, 24], [200, 36], [246, 28]]) pine(xw, Math.round(groundHook(xw)) + 3, h, 1, 2);
  for (const xw of [42, 108, 176]) { const g = groundHook(xw); shEll(xw, g + 1, 4, 2, R.STEEL, 2); for (let i = -3; i <= 3; i++) px(xw + i, g - 1, R.SNOW, 4); }
  // trail marker poles along the run
  for (const xw of [34, 96, 140, 190, 240]) { const g = Math.round(groundHook(xw)); for (let j = 0; j < 14; j++) px(xw, g - j, Math.floor(j / 3) % 2 ? R.INK : R.SHIRT, Math.floor(j / 3) % 2 ? 1 : 3); px(xw + 1, g - 13, R.SHIRT, 2); px(xw, g + 1, R.SNOW, 2); px(xw - 1, g, R.SNOW, 4); px(xw + 1, g, R.SNOW, 4); }
  // snow spray trail (emitted along the past path) and the landing burst
  withEm(() => {
    for (let k = 1; k < 30; k++) { const te = t - k * 0.025; if (te < -0.55) break; const p = heroHookPos(te), age = t - te; if (age > 0.7) continue; for (let m = 0; m < 3; m++) { const sx = p.x - 7 - age * 18 + (hash(k * 7 + m * 3) - 0.5) * 22 * age, sy = p.y + 2 + age * 8 + 26 * age * age + (hash(k * 5 + m) - 0.5) * 10 * age; px(sx, sy, R.SNOW, age < 0.3 ? 4 : 3); if (age < 0.35) { px(sx + 1, sy, R.SNOW, 4); px(sx, sy + 1, R.SNOW, 3); } } }
    const la = t - LAND, lx0 = fx(LAND); if (la > 0 && la < 0.6) for (let k = 0; k < 20; k++) { const a = Math.PI + (k / 19) * Math.PI, sp = 20 + hash(k * 3) * 30; px(lx0 + Math.cos(a) * sp * la, groundHook(lx0) + Math.sin(a) * sp * la * 0.8 + 70 * la * la, R.SNOW, la < 0.25 ? 4 : 3); }
    if (!hp.air) for (let k = 0; k < 10; k++) { const age = ((t * 3 + k / 10) % 1) * 0.4; px(hp.x - 10 - age * 26, hp.y + 2 - age * 14 + 40 * age * age + hash(k) * 2, R.SNOW, 4); }
  });
  // the hero (on twos)
  const tq = step12(t), hq = heroHookPos(tq);
  const crouch = hq.air ? 0.3 + 0.2 * Math.sin(tq * 3) : 0.55 + 0.4 * Math.exp(-(tq - LAND) * 6);
  sprite(lay(0), () => rider(hq.x, hq.y, hq.a, { crouch, t: tq, armWave: Math.round(Math.sin(tq * 5) * 2), look: 'open', mouth: hq.air ? 'grin' : 'smile', brow: hq.air ? 1 : 0 }));
  if (t > K.snowboards0 - ANT && t < K.snowboards0 + 0.4) sparkle(hp.x + 8 - camX, hp.y + 1 - camY, (t - K.snowboards0 + ANT) / 0.47);
  // a near drift at the very bottom (depth), and falling snow
  S.cx = camX * 1.3; S.cy = camY;
  for (let x = Math.floor(camX * 1.3) - 2; x < camX * 1.3 + 184; x++) { const top = 236 + Math.round(Math.sin(x * 0.09) * 4); for (let y = top; y < 330 + camY; y++) px(x, y, R.SNOW, y === top ? 4 : (bay(x, y) < 0.35 ? 2 : 3)); }
  S.cx = 0; S.cy = 0;
  snowfall(t, 40, 26, 1, 3, -14, 4);
  dbox(D.hook, Math.max(t, D.hook.t0 + 0.2), 60, { page: 2 });
  return { amb: 0, cool: 0, lights: [], bg: [R.DUSK, 0], zoom: 2, crop: [ox, oy] };
}

// ------------------------------------------------------------------ scene 1a: the overworld map, LEVEL 2004, Ottawa
const PATH = [[34, 150], [44, 166], [62, 170], [70, 184], [86, 190], [104, 188]];
function pathAt(u) { const n = PATH.length - 1, f = clamp(u) * n, i = Math.min(n - 1, Math.floor(f)), r = f - i; return [lerp(PATH[i][0], PATH[i + 1][0], r), lerp(PATH[i][1], PATH[i + 1][1], r)]; }
function mapTerrain(t, cy) {
  S.cx = 0; S.cy = cy;
  for (let y = -10; y < 330; y++) for (let x = 0; x < 180; x++) {
    const n = 0.5 + 0.28 * Math.sin(x * 0.05 + y * 0.031) * Math.cos(y * 0.043 - x * 0.02) + 0.18 * Math.sin(x * 0.13 + y * 0.09) + (bay(x, y) - 0.5) * 0.18;
    const rx = 52 + Math.sin(y * 0.03) * 16 + Math.sin(y * 0.071) * 6; const d = Math.abs(x - rx);
    if (d < 5) px(x, y, R.TVC, d < 2 ? (bay(x, y + Math.floor(t * 4)) < 0.2 ? 4 : 3) : 2);
    else if (d < 6.5) px(x, y, R.SNOW, 4);
    else px(x, y, R.SNOW, n > 0.62 ? 4 : n < 0.25 ? 2 : 3);
  }
  // forests
  for (let k = 0; k < 120; k++) { const x = Math.floor(hash(k * 7 + 1) * 180), y = Math.floor(hash(k * 11 + 2) * 330) - 5; const rx = 52 + Math.sin(y * 0.03) * 16 + Math.sin(y * 0.071) * 6; if (Math.abs(x - rx) < 10) continue; if (Math.hypot(x - 104, y - 180) < 26 || Math.hypot(x - 34, y - 136) < 22) continue; let near = false; for (let u = 0; u <= 1; u += 0.05) { const p = pathAt(u); if (Math.hypot(p[0] - x, p[1] - y) < 7) near = true; } if (near) continue; for (let j = 0; j < 5; j++) for (let i = -Math.floor(j / 2); i <= Math.floor(j / 2); i++) px(x + i, y + j, j === 0 ? R.SNOW : R.PINE, j === 0 ? 4 : (i < 0 ? 3 : 2)); px(x, y + 5, R.WOOD, 1); px(x + 1, y + 5, R.SNOW, 2); }
  // mountains (where the hook was)
  for (const [mx, my, h] of [[24, 140, 22], [40, 136, 28], [54, 142, 18]]) for (let j = 0; j < h; j++) for (let i = -j * 0.8; i <= j * 0.8; i++) { const cap = j < h * 0.35; px(mx + i, my - h + j, cap ? R.SNOW : R.STEEL, cap ? (i < 0 ? 4 : 3) : (i < 0 ? 3 : 2)); }
  // the city
  for (let k = 0; k < 9; k++) { const bx = 92 + (k % 5) * 6 - Math.floor(k / 5) * 3, bh = 6 + Math.floor(hash(k * 5) * 7), by = 186 + Math.floor(k / 5) * 6; for (let j = 0; j < bh; j++) for (let i = 0; i < 5; i++) px(bx + i, by - j, R.WALL, i === 0 ? 3 : 2); for (let i = 0; i < 5; i++) px(bx + i, by - bh, R.SNOW, 4); withEm(() => { for (let j = 2; j < bh - 1; j += 2) if (hash2(k, j + Math.floor(t * 2)) > 0.35) px(bx + 2, by - j, R.AMB, 3); }); }
  for (let j = 0; j < 20; j++) { const hw = j > 15 ? (20 - j) * 0.4 : 2; for (let i = -hw; i <= hw; i++) px(110 + i, 184 - j, R.WALL, i < 0 ? 3 : 2); } withEm(() => px(110, 176, R.AMB, 4));
  S.cy = 0;
}
function sceneMap(t) {
  const cy = Math.round(kf(t, [[CUT.map, -4], [CUT.street, 3]]));
  mapTerrain(t, cy);
  S.cy = cy;
  // dotted path, revealed as the token walks; arrival on "Ottawa"
  const u = seg(t, CUT.map + 0.1, K.ottawa1 - 0.05, sm);
  withEm(() => { for (let k = 0; k <= 40; k++) { const uk = k / 40; if (uk > u + 0.02) break; const p = pathAt(uk); if (k % 2 === 0) { px(p[0], p[1], R.RED, 3); px(p[0] + 1, p[1], R.RED, 2); } } });
  // nodes
  withEm(() => { for (const p of [PATH[0], PATH[PATH.length - 1]]) { ell(p[0], p[1], 3, 2, R.INK, 1); ell(p[0], p[1] - 1, 2, 1, R.YEL, 3); } });
  // hero token
  const tq = step12(t), p = pathAt(seg(tq, CUT.map + 0.1, K.ottawa1 - 0.05, sm)), hop = Math.abs(Math.sin(tq * 9)) * (u < 1 ? 2 : 0);
  sprite(lay(0), () => {
    const x = Math.round(p[0]), y = Math.round(p[1] - 3 - hop);
    rect(x - 2, y - 2, 5, 4, R.HOOD, 3); rect(x - 2, y + 1, 5, 1, R.HOOD, 2); rect(x - 2, y + 2, 2, 2, R.INK, 1); rect(x + 1, y + 2, 2, 2, R.INK, 1);
    shEll(x, y - 6, 3, 3, R.SKA, 3); rect(x - 3, y - 10, 7, 3, R.RED, 3); px(x - 1, y - 11, R.PAPER, 4); px(x + 1, y - 6, R.INK, 0); px(x - 1, y - 6, R.INK, 0);
  });
  S.cy = cy;
  // city label on "Ottawa"
  const ol = seg(t, K.ottawa1 - ANT, K.ottawa1 + 0.15, ease.back);
  if (ol > 0) {
    S.cy = cy; withEm(() => { line(110, 172, 110, 162 + Math.round((1 - ol) * 6), R.STEEL, 3); for (let j = 0; j < 4; j++) for (let i = 0; i <= 4 - j; i++) px(111 + i, 162 + j + Math.round((1 - ol) * 6), R.RED, 3); });
    const y = 198 + Math.round((1 - ol) * 6); S.cy = cy; uiBox(76, y, 56, 15); drawLines(D.ottawa, 80, y + 4, t, { center: 104 });
    sparkleRing(110, 182, t, 16, 0.8, 4);
  }
  S.cy = 0;
  // LEVEL 2004 banner stamped on its word
  const st = seg(t, K['20041'] - 0.1, K['20041'] + 0.12, ease.bounce), out = seg(t, K['20041'] + 0.75, K['20041'] + 0.95, ease.i);
  if (st > 0 && out < 1) {
    const y = 60 + Math.round((1 - st) * -40) + Math.round(out * -40);
    banner(80, y, 108, 42, R.RED);
    text('LEVEL', 80, y + 5, { center: true, r: R.PAPER, l: 4, sh: [R.RED, 0] });
    text('2004', 80, y + 16, { center: true, sc: 3, r: R.AMB, l: 3, grad: true, sh: [R.RED, 0], ol: [R.INK, 0], shd: 2 });
    if (st > 0.9 && t < K['20041'] + 0.5) sparkleRing(80, y + 22, t, 52, 1, 6);
  }
  snowfall(t, 26, 18, 1, 9, -6, 4);
  return { amb: 0, cool: 0.1, lights: [{ x: 104, y: 182 - cy, r: 30, k: 0.6 * seg(t, K.ottawa1 - 0.1, K.ottawa1 + 0.3) }] };
}

// ------------------------------------------------------------------ scene 1b: the street, Tobi and Scott, Snowdevil opens
function snowdevilSign(x, y, w, lit, t, n) {
  // the shop name set in the pixel font, lit letter by letter
  const s = 'SNOWDEVIL'; const tx = Math.round(x + w / 2 - textW(s) / 2);
  for (let i = 0; i < s.length; i++) { const on = i < n; const fl = on && hash(i * 7 + Math.floor(t * 12)) > 0.93; text(s[i], tx + i * 8, y + 3, { r: on ? R.TVC : R.INK, l: on ? (fl ? 3 : 4) : 2, em: on, sh: on ? [R.BLUE, 1] : undefined }); }
}
function shopInterior(t, x, gy, w) {
  // back wall, board rack, counter, CRT with a small web store
  for (let y = gy - 84; y < gy; y++) for (let i = 0; i < w; i++) px(x + i, y, R.WOOD, (y - (gy - 84)) % 7 === 6 ? 2 : (i % 18 === 0 ? 2 : 3));
  rect(x, gy - 30, w, 2, R.WOOD, 1);
  const cols = [R.RED, R.BLUE, R.HOOD, R.YEL, R.ROSE, R.TVC];
  for (let k = 0; k < 6; k++) { const bx = x + 8 + k * 9, by = gy - 76; for (let j = 0; j < 30; j++) { const hw = j < 3 || j > 26 ? 1 : 2; for (let i = -hw; i <= hw; i++) px(bx + i, by + j, cols[k], i < 0 ? 4 : i > 0 ? 2 : 3); } px(bx, by + 8, R.PAPER, 4); px(bx, by + 20, R.PAPER, 4); if (Math.floor(t * 2 + k) % 6 === 0) sparkle(bx - 1, by + 4, (t * 2 + k) % 1); }
  rect(x + 4, gy - 44, w - 8, 2, R.WOOD, 1);
  // counter
  box(x + 28, gy - 26, 56, 26, R.WOOD, 2); rect(x + 28, gy - 26, 56, 2, R.WOOD, 4);
  // CRT
  const cx = x + 40; box(cx, gy - 48, 30, 22, R.PAPER, 2); rect(cx + 8, gy - 26, 14, 2, R.PAPER, 1);
  withEm(() => {
    rect(cx + 3, gy - 45, 24, 15, R.PAPER, 4); rect(cx + 3, gy - 45, 24, 3, R.BLUE, 3);
    for (let k = 0; k < 6; k++) { const tx = cx + 5 + (k % 3) * 7, ty = gy - 40 + Math.floor(k / 3) * 5; rect(tx, ty, 6, 4, R.PAPER, 3); line(tx + 1, ty + 3, tx + 4, ty, cols[k], 3); }
    const ph = (t * 0.7) % 1, ax = cx + 6 + Math.round(ph * 16), ay = gy - 38 + Math.round(Math.sin(ph * 6) * 2);
    px(ax, ay, R.INK, 0); px(ax, ay + 1, R.INK, 0); px(ax + 1, ay + 1, R.INK, 0); px(ax, ay + 2, R.INK, 0); px(ax + 2, ay + 2, R.INK, 0);
  });
}
function sceneStreet(t) {
  const camX = Math.round(kf(t, [[CUT.street, -18], [K.opened1, 0]]));
  nightSky(t); skyline(camX, 150, 0.3, t);
  lamp(8, 120, camX); lamp(176, 120, camX);
  streetGround(camX, t);
  const lit = seg(t, K.opened1 - ANT, K.opened1 + 0.3), cut = seg(t, K.online1 - 0.12, K.online1 + 0.35);
  S.cx = camX;
  shopInterior(t, 32, 206, 110);
  S.dis = cut;
  const nSign = Math.floor(clamp((t - K.snowdevil1 + ANT) / Math.max(0.2, K.snowdevil1e - K.snowdevil1)) * 9 + 0.001);
  shopFront(30, 206, 114, 'snow', lit, t, { h: 90, wall: R.WALL, awn: R.BLUE, sign: (x, y, w) => snowdevilSign(x, y, w, lit, t, nSign),
    display: (x, y, w, h) => { for (let k = 0; k < 4; k++) { const bx = x + 6 + k * 13; for (let j = 0; j < 24; j++) for (let i = -1; i <= 1; i++) px(bx + i, y + h - 26 + j, [R.RED, R.BLUE, R.HOOD, R.YEL][k], i < 0 ? 3 : 2); } } });
  // shutter rolls up on "opened"
  const sh = 1 - seg(t, K.opened1 - ANT, K.opened1 + 0.35, ease.o); if (sh > 0) for (let j = 0; j < Math.round(46 * sh); j++) for (let i = 0; i < 61; i++) px(33 + i, 147 + j, R.STEEL, j % 3 === 2 ? 1 : 2);
  S.dis = 0; S.cx = camX;
  if (cut > 0) { rect(29, 113, 116, 3, R.STEEL, 3); box(34, 121, 106, 13, R.INK, 2); snowdevilSign(34, 121, 106, lit, t, nSign); }
  if (lit > 0) withEm(() => { for (let y = 222; y < 292; y++) for (let x = 36; x < 140; x++) { const wv = Math.round(Math.sin(y * 0.7 + t * 4) * 2), xx = x + wv; const inWin = x < 92 || (x > 98 && x < 120); if (!inWin) continue; const fall = (y - 222) / 70; if (bay(x, y) < 0.32 * lit * (1 - fall) && (y % 3 !== 0)) px(xx, y, R.AMB, fall < 0.3 ? 2 : 1); } });
  // characters
  const tq = step12(t);
  const hx = kf(tq, [[CUT.street, -20], [CUT.street + 1.3, 54]]), walking = tq < CUT.street + 1.3;
  const turnToPartner = tq > K.partner1 && tq < K.opened1;
  const px2 = kf(tq, [[K.partner1 - 0.5, 200], [K.scottlake1e, 114]]), pw = tq > K.partner1 - 0.5 && tq < K.scottlake1e;
  const cheer = tq > K.snowdevil1 && tq < K.snowdevil1 + 0.5;
  sprite(lay(1), () => person(Object.assign({}, PARTNER, { x: px2, gy: 206, f: -1, walk: pw ? tq * 1.8 : null, look: Math.floor(tq * 12) % 40 === 5 ? 'blink' : 'open', mouth: cheer ? 'grin' : 'smile', bob: pw ? 0 : Math.round(Math.sin(tq * 2.4)) * 0, hands: cheer ? { fr: [px2 - 8, 160] } : undefined })));
  sprite(lay(0), () => person(Object.assign({}, HERO, { x: hx, gy: 206, f: turnToPartner ? 1 : 1, walk: walking ? tq * 1.8 : null, look: Math.floor(tq * 12) % 33 === 3 ? 'blink' : 'open', mouth: cheer ? 'grin' : 'smile', scarfT: tq * 0.3,
    hands: cheer ? { fr: [hx + 7, 158] } : undefined,
    holdB: (x, y) => { board(x - 2, y - 4, 1.35, 24, R.RED); } })));
  // name tags typed on the names
  S.cx = 0;
  const tagHide = K.opened1 - 0.05;
  if (t > D.tobi.t0 - 0.1 && t < tagHide) nameTag(D.tobi, clamp(hx - camX, 61, 99), 108, hx - camX, 152, t);
  if (t > D.scott.t0 - 0.1 && t < tagHide) nameTag(D.scott, clamp(px2 - camX, 61, 99), 126, px2 - camX, 152, t);
  snowfall(t, 34, 20, 1, 21, 5, 4); snowfall(t, 10, 36, 2, 23, 8, 4);
  if (t > D.shop.t0 - 0.15) dbox(D.shop, t, 60);
  return { amb: -0.55 + lit * 0.25 + cut * 0.15, cool: 0.5 - lit * 0.15, lights: [{ x: 8 - camX, y: 124, r: 34, k: 0.9 }, { x: 176 - camX, y: 124, r: 34, k: 0.9 }, { x: 70 - camX, y: 172, r: 60, k: lit * 1.1 }, { x: 84 - camX, y: 128, r: 40, k: nSign > 0 ? 0.5 : 0 }] };
}
function nameTag(d, cx, y, hx, hy, t) { ui(() => nameTag_(d, cx, y, hx, hy, t)); }
function nameTag_(d, cx, y, hx, hy, t) {
  const w = textW(d.lines[0]) + 10, x = Math.round(cx - w / 2);
  const op = seg(t, d.t0 - 0.1, d.t0 + 0.04, ease.o); if (op <= 0) return;
  withEm(() => { for (let yy = y + 15; yy < hy - 6; yy++) if (yy % 2 === 0) px(Math.round(lerp(cx, hx, (yy - y - 15) / Math.max(1, hy - 6 - y - 15))), yy, R.PAPER, 3); });
  uiBox(x, y, w, Math.max(5, Math.round(15 * op)));
  if (op >= 1) drawLines(d, x + 5, y + 4, t);
}

// ------------------------------------------------------------------ scene 2+3: the boss battle in the street, then the queue
const BOSS_X = 124;
function bossDefeat() { return K.own2 + 0.28; }
function sceneArena(t, dim = 0) {
  const camX = 0, tq = step12(t);
  nightSky(t); skyline(40, 150, 0.3, t);
  lamp(150, 118, 0);
  streetGround(40, t);
  // the shop behind the hero, sign lit
  S.cx = 0; shopFront(-46, 206, 100, 'snow', 1, t, { h: 90, wall: R.WALL, awn: R.BLUE, sign: (x, y, w) => {} });
  S.cx = 0;
  const enter = seg(t, K.b[2], K.store2 + 0.25, ease.o), bx = lerp(205, BOSS_X, enter);
  const steps = [K.b[2] + 0.08, K.b[2] + 0.3, K.store2 + 0.1, K.clunky2, K.clunky2 + 0.22];
  const def = bossDefeat(), dt = t - def;
  // boss and its fall
  const rage = t > K.clunky2 - ANT ? 1 : t > K.store2 ? 0.5 : 0.2;
  const coinsT = t - (K.expensive2 - ANT);
  if (dt < 0) {
    const stomp = steps.reduce((m, s) => Math.max(m, t > s && t < s + 0.12 ? 1 - (t - s) / 0.12 : 0), 0);
    beginLayer(lay(3)); const info = bossMachine(bx, 206 - Math.round(stomp * -1), tq, { rattle: t > K.clunky2 - ANT && t < K.clunky2e + 0.2 ? 2 : t > K.store2 ? 1 : 0, rage, glitch: t > K.software2 - ANT, slotGlow: coinsT > 0 && coinsT < 1.2 ? 1 : 0, armUp: t > K.so2 ? 0.5 : 0 }); endLayer(lay(3));
    // gears and bolts shaken off on "clunky"
    const ct = t - (K.clunky2 - ANT); if (ct > 0 && ct < 1.4) for (let k = 0; k < 7; k++) { const vx = (hash(k * 3) - 0.5) * 50, vy = -40 - hash(k * 5) * 40; let x = bx - 10 + hash(k) * 30 + vx * ct, y = 140 + vy * ct + 120 * ct * ct; if (y > 204) y = 204; shEll(x, y, 1.5, 1.5, R.STEEL, 3); px(x, y, R.INK, 1); }
  } else {
    // explosion: the machine breaks into 3x3 chunks that fly and settle as scrap
    beginLayer(lay(3)); bossMachine(BOSS_X, 206, def, { rage: 1 }); S.cur = main;
    const L = lay(3), fl = dt < 0.12;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const v = L[y * W + x]; if (!v) continue; const bxk = x >> 2, byk = y >> 2, h1 = hash2(bxk, byk), h2 = hash2(byk + 7, bxk + 3);
      const vx = (x - BOSS_X) * 2.2 + (h1 - 0.5) * 90, vy = -50 - h2 * 110, tt = Math.min(dt, 1.2); let X = x + vx * tt * (dt > 1.2 ? 1 : 1), Y = y + vy * tt + 190 * tt * tt; const restY = 204 - Math.floor(h1 * 8);
      if (Y > restY) Y = restY; if (h2 > 0.55 && dt > 0.25) continue; const idx = (v & 1023) - 1; px(X, Y, fl ? R.PAPER : idx >> 3, fl ? 4 : idx & 7); }
    // scrap pile and smoke
    for (let k = 0; k < 14; k++) { const sx = BOSS_X - 26 + hash(k * 9) * 52, sy = 204 - hash(k * 4) * 6; box(sx, sy - 3, 5 + Math.floor(hash(k) * 5), 4, R.STEEL, 1 + Math.floor(hash(k * 2) * 2)); }
    for (let k = 0; k < 6; k++) { const a = ((t - def) * 0.5 + k / 6) % 1; shEll(BOSS_X - 20 + k * 8 + Math.sin(a * 5 + k) * 3, 196 - a * 50, 2 + a * 5, 2 + a * 4, R.STEEL, a < 0.4 ? 2 : 1); }
    if (dt < 0.35) withEm(() => { const r = dt * 140; for (let k = 0; k < 40; k++) { const a = (k / 40) * TAU; px(BOSS_X + Math.cos(a) * r, 150 + Math.sin(a) * r * 0.8, R.AMB, 4); } });
  }
  // the hero: guard, flinch at coins, turn to the anvil, forge, lift the tool
  const anvilUp = seg(t, K.so2 - 0.1, K.so2 + 0.2, ease.back), ax = 70;
  if (anvilUp > 0) {
    const ay = 206 + Math.round((1 - anvilUp) * 14);
    S.clip = [0, 0, W, 207];
    box(ax - 9, ay - 12, 18, 5, R.STEEL, 2); rect(ax - 12, ay - 12, 4, 3, R.STEEL, 2); box(ax - 4, ay - 7, 8, 5, R.STEEL, 1); box(ax - 7, ay - 2, 14, 2, R.STEEL, 1);
    const hot = seg(t, K.tobi2, K.built2) * (1 - seg(t, K.own2, K.own2 + 0.2));
    if (hot > 0) withEm(() => { rect(ax - 6, ay - 14, 10, 2, R.AMB, hot > 0.6 ? 4 : 3); });
    S.clip = null;
  }
  const strikes = [K.built2, K.his2];
  const strikeK = strikes.reduce((m, s) => Math.max(m, tq >= s - 0.12 && tq < s + 0.15 ? 1 - Math.abs(tq - s) / 0.15 : 0), 0);
  const forging = tq > K.tobi2 - 0.1 && tq < K.own2;
  const holdTool = t > K.own2 + 0.1;
  const hero = Object.assign({}, HERO, { x: 46, gy: 206, f: 1, crouch: dt > 0 ? 0 : 0.2, look: 'open', mouth: 'flat', scarfT: tq * 0.4, bob: Math.round(Math.sin(tq * 3)) });
  if (coinsT > 0 && coinsT < 1) { hero.look = 'wide'; hero.mouth = 'o'; hero.lean = -2; }
  if (t > K.so2 - ANT && !holdTool) { hero.x = 52; hero.lean = 2; hero.look = 'open'; hero.angry = true; hero.mouth = strikeK > 0.5 ? 'open' : 'flat'; }
  if (forging) {
    const up = strikeK > 0.3 ? 0 : 1; const hand = up ? [58, 162] : [64, 188];
    hero.hands = { fr: hand, b: [50, 182] };
    hero.hold = (x, y) => { const a = up ? -2.75 : 0.35; const ex = x + Math.cos(a) * 11, ey = y + Math.sin(a) * 11; limb(x, y, ex, ey, R.WOOD, 3, 2); const hx2 = Math.round(ex), hy2 = Math.round(ey); box(hx2 - 4, hy2 - 3, 9, 6, R.STEEL, 3); rect(hx2 - 4, hy2 - 3, 9, 1, R.STEEL, 4); };
  }
  if (holdTool) {
    const lift = seg(t, K.own2 + 0.1, K.own2 + 0.3, ease.o);
    hero.hands = { fr: [lerp(60, 63, lift), lerp(186, 146, lift)], b: [lerp(44, 41, lift), lerp(186, 147, lift)] }; hero.look = dt > 0 && dt < 0.5 ? 'shut' : 'happy'; hero.mouth = 'grin'; hero.lean = 0; hero.x = 50;
    if (t > K.asked3) { hero.look = 'open'; hero.mouth = 'smile'; }
  }
  sprite(lay(0), () => person(hero));
  // quest marker over the hero on "So"
  const qm = seg(t, K.so2 - ANT, K.so2 + 0.1, ease.back) * (1 - seg(t, K.built2 - 0.1, K.built2));
  if (qm > 0) withEm(() => { const y = 156 - Math.round(qm * 4), qx = 72; for (let j = 0; j < 9; j++) for (let i = -4 + Math.abs(j - 4); i <= 4 - Math.abs(j - 4); i++) px(qx + i, y + j, R.YEL, 3 + (i < 0 ? 1 : 0)); rect(qx, y + 2, 1, 3, R.INK, 0); px(qx, y + 6, R.INK, 0); });
  // forge sparks on each strike
  for (const s of strikes) { const st = t - s; if (st > -0.02 && st < 0.4) withEm(() => { for (let k = 0; k < 12; k++) { const a = -Math.PI * (0.1 + 0.8 * hash(k * 3 + Math.floor(s * 10))), sp = 40 + hash(k * 7) * 50; px(ax + Math.cos(a) * sp * st, 192 + Math.sin(a) * sp * st + 120 * st * st, k % 3 ? R.AMB : R.PAPER, 4); } }); }
  // the tool rises out of the anvil on "own", then the hero holds it up
  if (t > K.own2 - ANT) {
    const rise = seg(t, K.own2 - ANT, K.own2 + 0.12, ease.o), lift = seg(t, K.own2 + 0.1, K.own2 + 0.3, ease.o);
    const tx = lerp(ax, 52, lift), ty = lerp(lerp(196, 170, rise), 137, lift) + (t > K.own2 + 0.3 ? Math.round(Math.sin(t * 3)) : 0);
    toolItem(tx, ty, t, 1);
    if (rise < 1 || t < K.own2 + 0.4) withEm(() => { for (let k = 0; k < 8; k++) { const a = (k / 8) * TAU + t * 2, r = 12 + (t - K.own2) * 30; px(tx + Math.cos(a) * r, ty + Math.sin(a) * r, R.AMB, 4); } });
    // the beam that ends the boss
    if (t > K.own2 + 0.14 && dt < 0.12) withEm(() => { for (let k = 0; k < 3; k++) line(tx + 9, ty - 1 + k, BOSS_X - 6, 128 + k * 3, k === 1 ? R.PAPER : R.TVC, 4); });
  }
  // coins drained into the slot on "expensive"
  if (coinsT > 0 && coinsT < 1.1) for (let k = 0; k < 6; k++) { const u = clamp((coinsT - k * 0.1) / 0.5); if (u <= 0 || u >= 1) continue; const x = lerp(52, BOSS_X, u), y = lerp(176, 175, u) - Math.sin(u * Math.PI) * 30; coin(x, y, t + k * 0.2); }
  // queue of shop owners (beat 3)
  if (t > K.b[3] - 0.2) {
    const slots = [80, 104, 128, 152];
    for (let i = 3; i >= 0; i--) {
      const t0 = K.b[3] - 0.2 + i * 0.16, x = kf(tq, [[t0, 200 + i * 20], [K.other3 + 0.8 + i * 0.16, slots[i]]]), walking = tq > t0 && tq < K.other3 + 0.8 + i * 0.16;
      const ask = tq > K.asked3 - ANT + i * 0.06;
      sprite(lay(4 + i), () => person(Object.assign({}, KEEPERS[i], { x, gy: 206, f: -1, walk: walking ? tq * 1.9 + i * 0.3 : null, look: tq > K.saw3 - ANT ? 'wide' : 'open', mouth: ask ? 'open' : tq > K.saw3 ? 'o' : 'smile', brow: tq > K.saw3 ? 1 : 0, bob: walking ? 0 : (Math.floor(tq * 2 + i) % 2 ? 0 : 0), hands: ask ? { fr: [x - 9, 150 + (Math.floor(tq * 6 + i) % 2)] } : undefined })));
      // "!" on "saw", a bubble with the tool and "?" on "asked"
      const ex = seg(t, K.saw3 - ANT + i * 0.06, K.saw3 + 0.06 + i * 0.06, ease.back), hy = 148;
      if (ex > 0 && !(t > K.asked3 - ANT + i * 0.06)) withEm(() => { const y = hy - Math.round(ex * 8); rect(x - 1, y, 3, 6, R.YEL, 4); rect(x - 1, y + 7, 3, 2, R.YEL, 4); rect(x + 2, y, 1, 6, R.YEL, 2); });
      const ak = seg(t, K.asked3 - ANT + i * 0.06, K.asked3 + 0.08 + i * 0.06, ease.back);
      if (ak > 0 && i < 3) { const bx2 = x - 9, by = 124 - Math.round(ak * 4); withEm(() => { box(bx2, by, 20, 14, R.PAPER, 3); px(bx2 + 12, by + 14, R.PAPER, 3); px(bx2 + 13, by + 15, R.PAPER, 3); }); withEm(() => { rect(bx2 + 3, by + 3, 8, 7, R.YEL, 3); for (let k = 0; k < 8; k++) px(bx2 + 3 + k, by + 4, k % 4 < 2 ? R.RED : R.PAPER, 4); rect(bx2 + 4, by + 6, 6, 3, R.TVC, 3); }); text('?', bx2 + 12, by + 4, { r: R.RED, l: 3 }); }
    }
  }
  S.cx = 0;
  snowfall(t, 30, 18, 1, 31, 4, 4); snowfall(t, 8, 34, 2, 33, 6, 4);
  // battle boxes and the boss bar (only before the defeat)
  if (dim === 0) ui(() => {
    const barIn = seg(t, K.b[2], K.b[2] + 0.3), barOut = seg(t, def, def + 0.3);
    if (barIn > 0 && barOut < 1) {
      const hpv = t < K.built2 ? 1 : t < K.his2 ? 0.7 : t < def ? 0.45 : Math.max(0, 0.45 - (t - def) * 4);
      const y = 62 - Math.round(barOut * 20); withEm(() => { skull(22, y); rect(32, y + 1, 106, 6, R.INK, 0); rect(33, y + 2, 104, 4, R.INK, 2); const w = Math.round(104 * hpv); rect(33, y + 2, w, 4, R.RED, 3); rect(33, y + 2, w, 1, R.RED, 4); });
    }
    if (t < K.clunky2 - 0.12) dbox(D.b2a, t, 74); else if (t < K.so2 - 0.12) dbox(D.b2b, t, 74); else if (t < K.b[3] - 0.1) dbox(D.b2c, t, 74);
    if (t > D.b3.t0 - 0.15) dbox(D.b3, t, 62, { page: 2 });
  });
  const forge = anvilUp * (1 - seg(t, K.own2 + 0.3, K.own2 + 0.8)) * 0.9;
  const flash = dt > 0 && dt < 0.1 ? 1.5 : 0;
  const punch = dim === 0 && t >= K.so2 - ANT && t < K.own2 + 0.12;
  return { zoom: punch ? 2 : 0, crop: [14, 100], amb: -0.55 + flash - dim, cool: 0.5, lights: [{ x: 150, y: 120, r: 34, k: 0.9 }, { x: 20, y: 170, r: 46, k: 0.7 }, { x: ax, y: 190, r: 34, k: forge }, { x: 54, y: 140, r: 32, k: t > K.own2 ? 0.9 : 0 }, { x: BOSS_X, y: 140, r: 40, k: rage > 0.9 && dt < 0 && Math.floor(tq * 12) % 4 === 0 ? 0.5 : 0 }] };
}
function skull(x, y) { const rows = ['01110', '11111', '10101', '11111', '01010']; rows.forEach((r, j) => { for (let i = 0; i < 5; i++) if (r[i] === '1') px(x + i + 2, y + j + 1, R.PAPER, 4); }); }

// ------------------------------------------------------------------ scene 4a: inventory, the snowboards become the side story
function sceneInv(t) {
  const cfg = sceneArena(t, 1.5);
  const open = seg(t, CUT.inv - 0.02, CUT.inv + 0.16, ease.o), cy = 136, h = 150, hh = Math.max(6, Math.round(h * open));
  uiBox(14, cy - hh / 2, 132, hh);
  if (open >= 0.9) {
    const y0 = cy - h / 2;
    // big slot and the small slots
    const glow = Math.floor(t * 6) % 2;
    const slot = (x, y, w, hl) => withEm(() => { rect(x, y, w, w, R.INK, 1); rect(x + 1, y + 1, w - 2, w - 2, R.BLUE, 0); if (hl) { for (let i = 0; i < w; i++) { px(x + i, y, R.AMB, 3 + glow); px(x + i, y + w - 1, R.AMB, 3 + glow); px(x, y + i, R.AMB, 3 + glow); px(x + w - 1, y + i, R.AMB, 3 + glow); } } });
    const toolIn = seg(t, K.story4 - ANT, K.story4 + 0.3, ease.back);
    slot(62, y0 + 10, 36, toolIn > 0.5);
    for (let i = 0; i < 5; i++) slot(26 + i * 22, y0 + 56, 16, false);
    // other things in the bag (small props, no claims): a coin, a mitten, a key, a cocoa mug
    coin(56, y0 + 64, t);
    withEm(() => { const mx = 74, my = y0 + 59; rect(mx + 1, my + 2, 6, 7, R.RED, 3); rect(mx + 7, my + 4, 2, 3, R.RED, 3); rect(mx + 1, my + 8, 6, 2, R.PAPER, 4); px(mx + 1, my + 2, R.RED, 4);
      const kx = 96, ky = y0 + 62; ell(kx + 2, ky + 2, 2, 2, R.YEL, 4); px(kx + 2, ky + 2, R.BLUE, 0); rect(kx + 4, ky + 2, 6, 1, R.YEL, 3); px(kx + 8, ky + 3, R.YEL, 3); px(kx + 6, ky + 3, R.YEL, 3);
      const gx = 118, gy2 = y0 + 61; rect(gx + 1, gy2 + 2, 6, 6, R.PAPER, 4); rect(gx + 2, gy2 + 3, 4, 1, R.WOOD, 2); rect(gx + 7, gy2 + 3, 2, 3, R.PAPER, 3); px(gx + 3, gy2, R.PAPER, 3); px(gx + 4, gy2 - 1, R.PAPER, 2); });
    // the snowboard: big in the main slot, shrinks into the first small slot on "became"
    const mv = seg(t, K.became4 - ANT, K.side4 + 0.1, ease.io), sx = lerp(80, 34, mv), sy = lerp(y0 + 28, y0 + 64, mv) - Math.sin(mv * Math.PI) * 14, len = lerp(30, 12, mv);
    withEm(() => board(sx, sy, -0.6, len, R.RED));
    if (t > K.snowboards4 - ANT && t < K.snowboards4 + 0.5) sparkleRing(80, y0 + 28, t, 16, 1, 4);
    if (mv >= 1 && t < K.side4 + 0.6) sparkle(34, y0 + 60, (t - K.side4 - 0.1) / 0.5);
    // the tool flies into the main slot on "story"
    if (toolIn > 0) { const tx = lerp(150, 80, seg(t, K.story4 - ANT, K.story4 + 0.2, ease.o)), ty = y0 + 28; toolItem(tx, ty, t, toolIn); }
    // label under the small slot, the narration's own words, then the line typed below
    drawLines(D.b4, 22, y0 + 84, t, { lh: 11 });
  }
  return cfg;
}

// ------------------------------------------------------------------ scene 4b: level-up fanfare, 2006, SHOPIFY
function sceneFan(t) {
  S.cx = 0; S.cy = 0;
  const cx = 80, cy = 120, rot = t * 0.35;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const a = Math.atan2(y - cy, x - cx) + rot, k = Math.floor(((a / TAU) * 18 + 18) % 18) % 2, d = Math.hypot(x - cx, (y - cy) * 0.8); const l = clamp(Math.round(3.2 - d / 70 + (bay(x, y) < 0.5 ? 0.4 : 0) - k * 1.1), 0, 4); px(x, y, R.DUSK, l); }
  // snowy hill
  for (let x = 0; x < W; x++) { const top = 200 + Math.round(((x - 80) / 90) ** 2 * 18); for (let y = top; y < H; y++) px(x, y, R.SNOW, y === top ? 4 : y < top + 2 ? 3 : (hash2(Math.floor(x / 5), Math.floor(y / 3)) > 0.85 ? 2 : (bay(x, y) < 0.15 ? 2 : 3))); }
  for (const [x, h] of [[8, 34], [168, 40], [150, 24], [22, 22]]) pine(x, 206 + Math.round(((x - 80) / 90) ** 2 * 18), h, 1, 2);
  const tq = step12(t);
  // the hero and the partner cheer; jump on "Shopify"
  const jmp = (s) => { const u = (tq - s) / 0.45; return u > 0 && u < 1 ? -Math.sin(u * Math.PI) * 10 : 0; };
  const launched = t > K.launched4 - ANT;
  sprite(lay(1), () => person(Object.assign({}, PARTNER, { x: 112, gy: 204 + jmp(K.shopify4 + 0.05), f: -1, look: tq > K.shopify4 ? 'happy' : 'open', mouth: 'grin', hands: { fr: [104, 158 + jmp(K.shopify4 + 0.05)], b: [122, 160 + jmp(K.shopify4 + 0.05)] } })));
  const hj = jmp(K.shopify4);
  sprite(lay(0), () => person(Object.assign({}, HERO, { x: 56, gy: 202 + hj, f: 1, look: tq > K.shopify4 ? 'happy' : 'open', mouth: 'grin', scarfT: tq * 0.5, hands: { fr: [64, 150 + hj], b: [46, 154 + hj] } })));
  // the tool: held up, then launched like a rocket on "launched"
  const lu = seg(t, K.launched4 - ANT, K.shopify4, ease.i), tx = lerp(62, 80, lu), ty = lerp(140, 112, lu) - (launched ? 0 : Math.round(Math.sin(t * 3)));
  if (t < K.shopify4) { toolItem(tx, ty, t, 1); if (launched) withEm(() => { for (let k = 0; k < 16; k++) { const u = clamp(lu - k * 0.04); const x = lerp(62, 80, u) + (hash(k) - 0.5) * 3, y = lerp(140, 112, u) + 8; px(x, y + k * 0.6, k < 5 ? R.PAPER : R.AMB, 4 - (k > 10 ? 1 : 0)); } }); }
  // LEVEL 2006 banner on its word, lifts away on "launched"
  const st = seg(t, K['20064'] - 0.1, K['20064'] + 0.12, ease.bounce), out = seg(t, K.launched4 - 0.1, K.launched4 + 0.2, ease.i);
  if (st > 0 && out < 1) {
    const y = 60 + Math.round((1 - st) * -40) - Math.round(out * 60);
    banner(80, y, 108, 42, R.RED);
    text('LEVEL', 80, y + 5, { center: true, r: R.PAPER, l: 4, sh: [R.RED, 0] });
    text('2006', 80, y + 16, { center: true, sc: 3, r: R.AMB, l: 3, grad: true, sh: [R.RED, 0], ol: [R.INK, 0], shd: 2 });
  }
  // SHOPIFY: the name as a level title, burst of sparkles and confetti
  const ti = seg(t, K.shopify4 - ANT, K.shopify4 + 0.1, ease.back);
  if (ti > 0) {
    const y = 104 - Math.round((1 - ti) * 10);
    banner(80, y - 6, 128, 30, R.BLUE);
    text('SHOPIFY', 80, y, { center: true, sc: 2, r: R.AMB, l: 3, grad: true, ol: [R.INK, 0], sh: [R.BLUE, 0], shd: 2 });
    const bt = t - K.shopify4;
    if (bt > 0 && bt < 0.4) withEm(() => { const r = 20 + bt * 160; for (let k = 0; k < 32; k++) { const a = (k / 32) * TAU; px(80 + Math.cos(a) * r, 112 + Math.sin(a) * r * 0.7, k % 2 ? R.AMB : R.PAPER, 4); } });
    sparkleRing(80, 112, t, 64, 0.9, 7);
    // confetti
    if (bt > 0) withEm(() => { for (let k = 0; k < 40; k++) { const vx = (hash(k * 3) - 0.5) * 120, vy = -60 - hash(k * 7) * 70, u = Math.min(bt, 3); const x = 80 + vx * u * 0.6, y = 112 + vy * u + 60 * u * u; if (y > 210) continue; const c = [R.RED, R.AMB, R.TVC, R.HOOD, R.ROSE][k % 5]; px(x, y, c, 4); if (Math.floor(t * 12 + k) % 2) px(x + 1, y, c, 3); else px(x, y + 1, c, 3); } });
  }
  snowfall(t, 24, 16, 1, 41, 3, 4);
  return { amb: 0, cool: 0.12, lights: [{ x: 80, y: 120, r: 70, k: 0.4 }] };
}

// ------------------------------------------------------------------ scene 5: the town map fills with shop fronts
function sceneTown(t) {
  S.cx = 0; S.cy = 0;
  const cx = 80, cy = 186, t0 = K.ten5 - 0.1, t1 = K.merchants5e;
  // ground: snow with roads every block
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const road = (x % 20 === 18 || x % 20 === 19) || (y % 18 === 16 || y % 18 === 17); px(x, y, road ? R.SNOW : R.SNOW, road ? ((x + y) % 5 === 0 ? 1 : 2) : (bay(x, y) < 0.2 ? 3 : 4)); }
  for (let k = 0; k < 60; k++) { const x = Math.floor(hash(k * 3 + 5) * 178), y = Math.floor(hash(k * 5 + 9) * 318); if (x % 20 > 15 || y % 18 > 13) continue; for (let j = 0; j < 4; j++) for (let i = -Math.floor(j / 2); i <= Math.floor(j / 2); i++) px(x + i, y + j, j === 0 ? R.SNOW : R.PINE, j === 0 ? 4 : 2 + (i < 0 ? 1 : 0)); }
  // the wave of shops: radius grows slowly then fast
  const rad = 4 + 44 * seg(t, t0, K.four5 - ANT, ease.o) + 200 * seg(t, K.four5 - ANT, t1, (v) => v * (0.6 + 0.4 * v));
  const cols = [R.RED, R.BLUE, R.HOOD, R.YEL, R.ROSE, R.SHIRT, R.TVC];
  for (let by = 0; by < 18; by++) for (let bx = 0; bx < 9; bx++) for (let k = 0; k < 2; k++) for (let m = 0; m < 2; m++) {
    const x = bx * 20 + k * 9, y = by * 18 + m * 8 - 1; const d = Math.hypot(x + 4 - cx, (y + 4 - cy) * 0.9) + hash2(bx * 2 + k, by * 2 + m) * 10;
    if (d > rad) continue; const age = (rad - d) / 60; const drop = age < 0.08 ? Math.round((1 - age / 0.08) * -4) : 0;
    const c = cols[Math.floor(hash2(bx * 7 + k, by * 5 + m) * cols.length)];
    const yy = y + drop;
    for (let i = 0; i < 8; i++) { px(x + i, yy, c, 4); px(x + i, yy + 1, c, i % 2 ? 2 : 3); }
    rect(x, yy + 2, 8, 5, R.WOOD, 3); px(x, yy + 2, R.WOOD, 4);
    withEm(() => { const on = hash2(bx + k * 3 + Math.floor(t * 1.5 + hash(bx * 9 + by)), by + m) > 0.25; rect(x + 1, yy + 3, 3, 2, R.AMB, on ? 3 : 1); });
    rect(x + 5, yy + 3, 2, 4, R.WOOD, 1);
    if (age < 0.05 && hash2(bx + k, by + m) > 0.6) sparkle(x + 4, yy - 2, age / 0.05);
  }
  // the first shop, bigger, with the tool icon over it
  const hl = seg(t, t0, t0 + 0.2, ease.back);
  if (hl > 0) { box(cx - 8, cy - 6, 16, 12, R.WOOD, 3); for (let i = 0; i < 18; i++) px(cx - 9 + i, cy - 7, i % 4 < 2 ? R.RED : R.PAPER, 4); withEm(() => rect(cx - 5, cy - 3, 5, 4, R.AMB, 4)); rect(cx + 2, cy - 3, 4, 9, R.WOOD, 1); toolItem(cx, cy - 22 - Math.round(Math.sin(t * 3)), t, 0.6); }
  // title and the number in words
  dbox(D.ten, t, 60, { prompt: false });
  if (t > D.num.t0 - 0.15) dbox(D.num, t, 77, { lh: 11, col: (i) => (i < 3 ? R.AMB : R.PAPER), lf: (i) => (i < 3 ? 3 : 4), prompt: false });
  snowfall(t, 18, 14, 1, 51, 3, 4);
  return { amb: 0, cool: 0.18, zoom: t < K.four5 - ANT ? 2 : 0, crop: [35, 99] };
}

// ------------------------------------------------------------------ scene 6: the lesson
function sceneLesson(t) {
  S.cx = 0; S.cy = 0;
  skyGrad(0, 200, R.DUSK, 1.5, 4.6);
  // rising sun behind the summit
  const sy = kf(t, [[K.b[6], 196], [K.b[7], 180]]);
  withEm(() => { for (let j = -16; j <= 16; j++) for (let i = -16; i <= 16; i++) { const d = Math.hypot(i, j); if (d < 15) px(80 + i, sy + j, R.AMB, d < 11 ? 4 : 3); else if (d < 16.5 && bay(i, j) < 0.5) px(80 + i, sy + j, R.AMB, 2); } });
  // distant ranges
  for (let x = 0; x < W; x++) { const top = 180 + Math.round(Math.sin(x * 0.05 + 2) * 8 + Math.sin(x * 0.17) * 3); for (let y = top; y < 230; y++) px(x, y, R.DUSK, y < top + 2 ? 2 : 1); }
  // summit
  for (let x = 0; x < W; x++) { const top = 204 + Math.round(((x - 80) / 70) ** 2 * 16); for (let y = top; y < H; y++) px(x, y, R.SNOW, y === top ? 4 : (hash2(Math.floor(x / 6), Math.floor(y / 3)) > 0.86 ? 2 : (bay(x, y) < 0.12 ? 2 : 3))); }
  for (const [x, h] of [[10, 38], [166, 44], [148, 26]]) pine(x, 208 + Math.round(((x - 80) / 70) ** 2 * 16), h, 1, 1);
  // the clunky way, left behind: scrap of the machine half buried in snow
  const sx = 128;
  box(sx - 12, 196, 22, 14, R.STEEL, 2); withEm(() => { rect(sx - 9, 199, 16, 8, R.TVC, 0); line(sx - 8, 199, sx + 4, 206, R.STEEL, 3); });
  box(sx + 8, 204, 10, 6, R.STEEL, 1); box(sx - 20, 205, 8, 5, R.STEEL, 2);
  for (let i = -22; i < 20; i++) px(sx + i, 209 + Math.round(Math.sin(i) * 0.6), R.SNOW, 4);
  if (t > K.clunky6 - ANT && t < K.clunky6 + 0.3) withEm(() => { let x = sx - 2, y = 192; for (let s = 0; s < 4; s++) { line(x, y, x + (s % 2 ? 2 : -2), y - 3, R.YEL, 4); x += s % 2 ? 2 : -2; y -= 3; } });
  // hero holds the tool high: item-get pose
  const tq = step12(t);
  sprite(lay(0), () => person(Object.assign({}, HERO, { x: 78, gy: 205, f: 1, look: tq > K.best6 ? 'happy' : 'open', mouth: 'grin', scarfT: tq * 0.4, hands: { fr: [89, 146], b: [67, 146] } })));
  const ty = 137 + Math.round(Math.sin(t * 2.4));
  toolItem(78, ty, t, 1);
  withEm(() => { for (let k = 0; k < 12; k++) { const a = (k / 12) * TAU + t * 0.6, r0 = 14, r1 = 20 + (Math.floor(t * 6 + k) % 3); line(78 + Math.cos(a) * r0, ty + Math.sin(a) * r0, 78 + Math.cos(a) * r1, ty + Math.sin(a) * r1, R.AMB, k % 2 ? 3 : 4); } });
  // the lesson tablet
  const open = seg(t, K.b[6] - 0.05, K.b[6] + 0.12, ease.o);
  const h = 6 * 10 + 10, hh = Math.max(5, Math.round(h * open));
  if (open > 0) uiBox(14, 58 + Math.round(h / 2 - hh / 2), 132, hh, { r: R.WOOD });
  if (open >= 1) { drawLines(D.lessonH, 20, 64, t, { col: () => R.AMB }); drawLines(D.lesson, 20, 75, t); }
  snowfall(t, 14, 10, 1, 61, 2, 4);
  return { amb: 0.1, cool: 0.08, lights: [{ x: 80, y: sy, r: 70, k: 0.6 }, { x: 78, y: ty, r: 26, k: 0.6 }], bg: [R.DUSK, 1] };
}

// ------------------------------------------------------------------ scene 7: the barber gets the whole system, one item per feature word
function scissorsSign(x, y, w, lit, t) {
  withEm(() => {
    const cx = x + Math.round(w / 2), on = lit > 0.5 && hash(Math.floor(t * 12) * 3) > 0.05, c = on ? R.ROSE : R.INK, l = on ? 4 : 2;
    // scissors icon in neon
    ell(cx - 12, y + 9, 2, 2, c, l); ell(cx - 12, y + 4, 2, 2, c, l); px(cx - 12, y + 9, R.INK, 2); px(cx - 12, y + 4, R.INK, 2);
    line(cx - 10, y + 8, cx + 2, y + 4, c, l); line(cx - 10, y + 5, cx + 2, y + 9, c, l);
    // comb
    rect(cx + 6, y + 4, 14, 2, on ? R.TVC : R.INK, on ? 4 : 2); for (let i = 0; i < 14; i += 2) px(cx + 6 + i, y + 6, on ? R.TVC : R.INK, on ? 3 : 2);
  });
}
function barberPole(x, y, t, lit) { box(x - 3, y - 2, 7, 3, R.STEEL, 3); box(x - 3, y + 22, 7, 3, R.STEEL, 3); withEm(() => { for (let j = 0; j < 22; j++) for (let i = -2; i <= 2; i++) { const s = Math.floor((j + i + t * (lit ? 14 : 0)) / 3) % 3; px(x + i, y + 1 + j, s === 0 ? R.RED : s === 1 ? R.PAPER : R.BLUE, lit ? (i < 0 ? 4 : 3) : 1); } }); }

// feature items (UI layer, crisp). Each one opens as an RPG window on its word, then shrinks into an inventory slot.
const WX = 20, WY = 84, WW = 120, WH = 70;
const slotC = (i) => [40 + i * 27, 72];
function featT() { // [opens on, leaves at] for each feature, all from the timeline
  return [[K.website7, K.online7 - 0.04], [K.online7, K.quotes7 - 0.04], [K.quotes7, K.andAI7 - 0.02], [K.ai7, K.call7]];
}
function icoWeb(cx, cy) { const x = Math.round(cx) - 7, y = Math.round(cy) - 6;
  box(x, y, 14, 12, R.PAPER, 3); rect(x + 1, y + 1, 12, 2, R.STEEL, 3); px(x + 2, y + 1, R.RED, 4); px(x + 4, y + 1, R.YEL, 4);
  for (let i = 1; i < 13; i++) px(x + i, y + 3, i % 4 < 2 ? R.RED : R.PAPER, 4); rect(x + 2, y + 5, 5, 5, R.TVC, 3); rect(x + 8, y + 5, 4, 1, R.STEEL, 2); rect(x + 8, y + 7, 3, 1, R.STEEL, 2); rect(x + 8, y + 9, 4, 1, R.YEL, 4); }
function icoBook(cx, cy) { const x = Math.round(cx) - 6, y = Math.round(cy) - 6;
  box(x, y, 13, 12, R.PAPER, 4); rect(x, y, 13, 3, R.RED, 3); px(x + 3, y - 1, R.STEEL, 3); px(x + 9, y - 1, R.STEEL, 3);
  for (let r = 0; r < 2; r++) for (let c = 0; c < 3; c++) rect(x + 2 + c * 3, y + 5 + r * 3, 2, 2, r === 1 && c === 2 ? R.YEL : R.PAPER, r === 1 && c === 2 ? 4 : 2); }
function icoDoc(cx, cy) { const x = Math.round(cx) - 6, y = Math.round(cy) - 7;
  box(x, y, 9, 12, R.PAPER, 3); box(x + 4, y + 2, 9, 12, R.PAPER, 4); for (let k = 0; k < 4; k++) rect(x + 6, y + 5 + k * 2, k === 3 ? 3 : 5, 1, R.STEEL, 2); px(x + 11, y + 12, R.YEL, 4); }
function icoPhone(cx, cy, t, ring = 0) { const x = Math.round(cx) - 4, y = Math.round(cy) - 6;
  box(x, y, 9, 13, R.INK, 3); rect(x + 1, y + 2, 7, 8, R.TVC, 3); px(x + 3, y + 5, R.INK, 1); px(x + 5, y + 5, R.INK, 1); rect(x + 3, y + 7, 3, 1, R.INK, 1); px(x + 4, y + 11, R.STEEL, 4);
  if (ring) { const f = Math.floor(t * 12) % 2; for (const s of [-1, 1]) line(s < 0 ? x - 2 : x + 10, y + 2 + f, s < 0 ? x - 3 : x + 11, y + 6 + f, R.PAPER, 4); } }
const ICONS = [icoWeb, icoBook, icoDoc, icoPhone];
function checkMark(x, y, c = R.HOOD) { const pts = [[0, 3], [1, 4], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1], [7, 0]]; for (const [i, j] of pts) { px(x + i, y + j, c, 4); px(x + i, y + j + 1, c, 3); } }
// a window that grows open on t0 and shrinks shut by t1
function featWin(t, t0, t1, x, y, w, h, label, body) {
  const open = seg(t, t0 - 0.12, t0 + 0.02, ease.o), shut = seg(t, t1, t1 + 0.1, ease.i);
  if (open <= 0 || shut >= 1) return;
  const k = open * (1 - shut), hh = Math.max(5, Math.round(h * k));
  uiBox(x, y + Math.round(h / 2 - hh / 2), w, hh);
  if (open < 1 || shut > 0) return;
  if (label) text(label, x + Math.round((w - textW(label)) / 2), y + 6, { r: R.AMB, l: 4, sh: [R.INK, 0] });
  body();
}
function webBody(t, t0) { // the barber's own website: browser bar, awning header, picture, lines, a button (no words)
  const x = WX + 5, y = WY + 17, w = WW - 10, h = WH - 22, rev = seg(t, t0 - ANT, t0 + 0.25, ease.o);
  S.clip = [x, y, x + w, y + Math.max(1, Math.round(h * rev))];
  rect(x, y, w, h, R.PAPER, 4); rect(x, y, w, 6, R.STEEL, 3); for (let k = 0; k < 3; k++) rect(x + 2 + k * 4, y + 2, 2, 2, [R.RED, R.YEL, R.HOOD][k], 4); rect(x + 16, y + 1, 70, 4, R.PAPER, 4);
  for (let i = 0; i < w; i++) for (let j = 0; j < 4; j++) px(x + i, y + 6 + j, Math.floor((i + j) / 4) % 2 ? R.RED : R.PAPER, Math.floor((i + j) / 4) % 2 ? 3 : 4);
  rect(x + 4, y + 13, 48, 31, R.TVC, 2); for (let j = 0; j < 31; j++) for (let i = 0; i < 48; i++) if (bay(i, j) < j / 62) px(x + 4 + i, y + 13 + j, R.TVC, 1);
  rect(x + 10, y + 17, 12, 14, R.PAPER, 3); rect(x + 11, y + 18, 10, 12, R.TVC, 4); rect(x + 30, y + 30, 12, 6, R.RED, 3); rect(x + 30, y + 22, 3, 10, R.RED, 3); rect(x + 34, y + 36, 3, 8, R.STEEL, 3);
  for (let k = 0; k < 4; k++) rect(x + 58, y + 15 + k * 5, [44, 36, 40, 26][k], 2, R.STEEL, k === 0 ? 1 : 3);
  const pulse = Math.floor(t * 3) % 2; rect(x + 58, y + 36, 40, 8, R.YEL, 3 + pulse); rect(x + 58, y + 43, 40, 1, R.YEL, 1);
  S.clip = null;
}
function bookBody(t, t0) { // a booking page: a time picked, then "Booked"
  const x = WX + 5, y = WY + 17, w = WW - 10, h = WH - 22;
  rect(x, y, w, h, R.PAPER, 4); rect(x, y, w, 7, R.RED, 3); px(x + 20, y - 1, R.STEEL, 4); px(x + w - 20, y - 1, R.STEEL, 4);
  const pick = K.booking7, tc = [x + 4 + 3 * 21 + 9, y + 10 + 1 * 12 + 5];
  for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) {
    const cx = x + 4 + c * 21, cy = y + 10 + r * 12, on = r === 1 && c === 3 && t > pick - 0.02;
    rect(cx, cy, 18, 10, on ? R.YEL : R.PAPER, on ? (t < pick + 0.15 ? 4 : 3) : 3); rect(cx + 2, cy + 4, on ? 14 : 8, 2, on ? R.AMB : R.PAPER, on ? 2 : 2);
  }
  // the pointer glides in and taps on "booking"
  const mv = seg(t, t0 + 0.05, pick - ANT, ease.io), ptx = Math.round(lerp(x + w - 6, tc[0], mv)), pty = Math.round(lerp(y + h + 2, tc[1], mv)) + (t > pick - ANT && t < pick + 0.08 ? 1 : 0);
  const arrow = ['1', '11', '121', '1221', '12221', '122221', '1222111', '1121', '1 11', '  1'];
  arrow.forEach((row, j) => { for (let i = 0; i < row.length; i++) if (row[i] !== ' ') px(ptx + i, pty + j, row[i] === '1' ? R.INK : R.PAPER, row[i] === '1' ? 0 : 4); });
  if (t > pick - ANT && t < pick + 0.4) sparkleRing(tc[0], tc[1], t, 10, 1, 5);
  const bt = t - (pick + 0.12);
  if (bt > 0) { const pop = seg(bt, 0, 0.15, ease.back), by = WY + 46 - Math.round(pop * 4); uiBox(49, by, 62, 15, { r: R.HOOD }); text('Booked', 55, by + 4, { r: R.PAPER, l: 4, sh: [R.INK, 0] }); if (bt < 0.3) sparkleRing(80, by + 7, t, 20, 1, 6); }
}
function docBody(t) { // two items, one per word: quotes, then invoices
  const rows = [[K.quotes7, 'quotes', 0], [K.invoices7, 'invoices', 1]];
  for (const [t0, label, i] of rows) {
    const a = seg(t, t0 - ANT, t0 + 0.18, ease.back); if (a <= 0) continue;
    const y = WY + 19 + i * 25, x = Math.round(lerp(WX + WW, WX + 8, a));
    S.clip = [WX + 3, WY + 3, WX + WW - 3, WY + WH - 3];
    box(x, y, 16, 20, R.PAPER, 4); rect(x + 2, y + 2, 8, 2, i ? R.HOOD : R.BLUE, 3); for (let k = 0; k < 4; k++) rect(x + 2, y + 6 + k * 3, k === 3 ? 6 : 11, 1, R.STEEL, 2);
    if (i) checkMark(x + 7, y + 13); else rect(x + 9, y + 15, 5, 2, R.YEL, 4);
    text(label, x + 22, y + 7, { r: R.PAPER, l: 4, sh: [R.INK, 0] });
    S.clip = null;
    if (a >= 1 && t < t0 + 0.6) sparkle(x + 16, y + 2, (t - t0) / 0.6);
  }
  // the quote turns into the invoice: a little arrow between them
  const ar = seg(t, K.invoices7 - ANT, K.invoices7 + 0.2); if (ar > 0) for (let j = 0; j < Math.round(5 * ar); j++) px(WX + 16, WY + 40 + j, R.AMB, 4);
}
function aiBody(t) { // three calls ringing; each answered in turn on "answers", "every", "call"
  const x = 16, w = 128;
  const ans = [K.answers7, K.every7, K.call7];
  for (let i = 0; i < 3; i++) {
    const cx = x + 22 + i * 42, cy = WY + 25, a = seg(t, K.ai7 + i * 0.08 - ANT, K.ai7 + i * 0.08 + 0.12, ease.back); if (a <= 0) continue;
    const done = t > ans[i] - ANT, y0 = cy - Math.round(7 * a);
    uiBox(cx - 13, y0, 26, 15, { flat: true, r: done ? R.HOOD : R.BLUE });
    if (done) { checkMark(cx - 4, y0 + 4, R.PAPER); if (t < ans[i] + 0.35) sparkleRing(cx, y0 + 7, t, 12, 1, 4); }
    else { const sh = Math.floor(t * 16) % 2; icoPhone(cx + (sh ? 1 : -1), y0 + 7, t, 1); }
  }
}
function sceneBusier(t, forLock = 0) {
  S.cx = 0; S.cy = 0;
  const night = forLock ? 1 : 0.35 * seg(t, K.answers7, K.busierca7);
  // sky: day blue drifting toward dusk
  for (let y = 0; y < 206; y++) for (let x = 0; x < W; x++) { const g = y / 206; const v = lerp(1 + g * 3, g * 2.2, night); const fl = Math.floor(v), fr = v - fl; S.cur[y * W + x] = ((night > bay(x + 1, y) * 0.999 + 0.0005 ? R.SKY : R.DAY) * 8 + clamp(fl + (bay(x, y) < fr ? 1 : 0), 0, 4) + 1); }
  if (night > 0.3) stars(t, Math.round(night * 40), 140, 71);
  withEm(() => { for (let j = -7; j <= 7; j++) for (let i = -7; i <= 7; i++) if (i * i + j * j < 50) px(150 + i, 40 + j + night * 60, R.AMB, 4); });
  // clouds drifting
  for (let c = 0; c < 3; c++) { const cx = ((c * 71 + t * (3 + c)) % 240) - 30, cy = 30 + c * 9; for (let i = 0; i < 26; i++) for (let j = 0; j < 4; j++) if (Math.abs(i - 13) < 13 - j * 2) px(cx + i, cy - j, R.PAPER, night > 0.2 ? 2 : 4); }
  // houses behind
  for (let k = 0; k < 7; k++) { const hx0 = k * 28 - 10, hh = 40 + Math.floor(hash(k * 5) * 22), c = [R.BLUE, R.SHIRT, R.HOOD, R.WOOD][k % 4]; for (let j = 0; j < hh; j++) for (let i = 0; i < 24; i++) px(hx0 + i, 206 - j, c, i < 2 ? 2 : 1); for (let i = -2; i < 26; i++) for (let j = 0; j < 8; j++) if (Math.abs(i - 12) < 14 - j * 1.6) px(hx0 + i, 206 - hh - j, R.WALL, j === 0 ? 1 : 2); for (let i = 0; i < 26; i++) if (hash(i + k * 9) > 0.3) px(hx0 + i - 1, 206 - hh - 1, R.SNOW, 3); withEm(() => { for (let w = 0; w < 2; w++) rect(hx0 + 5 + w * 10, 206 - hh + 12, 4, 5, R.AMB, night > 0.2 && hash(k * 3 + w) > 0.3 ? 3 : 1); }); }
  streetGround(0, t);
  // the barber shop: lights on "system", fresh sparkle on "built", pole turns on "run"
  const lit = seg(t, K.system7 - ANT, K.system7 + 0.25);
  S.cx = 0;
  shopFront(26, 206, 100, 'barber', Math.max(lit, 0.15), t, { h: 84, wall: R.SHIRT, awn: R.BLUE, sign: (x, y, w) => scissorsSign(x, y, w, lit, t),
    display: (x, y, w, h) => { // a barber chair silhouette and a mirror
      rect(x + 4, y + 3, 12, 14, R.PAPER, lit > 0.5 ? 3 : 1); rect(x + 5, y + 4, 10, 12, R.TVC, lit > 0.5 ? 2 : 0);
      rect(x + 26, y + h - 14, 12, 6, R.RED, 2); rect(x + 26, y + h - 22, 3, 10, R.RED, 2); rect(x + 30, y + h - 8, 3, 8, R.STEEL, 2); } });
  barberPole(20, 160, t, t > K.run7 - ANT);
  if (t > K.built7 - ANT && t < K.built7 + 0.6) sparkleRing(76, 160, t, 34, 1, 9);
  // the barber: tired next to the anvil ("build"), relieved when it vanishes ("yours")
  const tq = step12(t);
  const anvilGone = seg(t, K.yours7 - ANT, K.yours7 + 0.2);
  const hop = t > K.you7b - ANT && t < K.you7b + 0.3 ? -Math.round(Math.sin(((t - K.you7b + ANT) / 0.37) * Math.PI) * 3) : 0;
  const pose = { x: 40, gy: 206 + hop, f: 1, look: t < K.yours7 ? 'open' : 'happy', mouth: t < K.yours7 ? 'frown' : 'smile', brow: t < K.yours7 ? -1 : 1 };
  if (t > K.busier7) { pose.look = 'happy'; pose.mouth = 'grin'; }
  if (t > K.booking7 && t < K.booking7 + 0.6) pose.hands = { fr: [48, 158] };
  sprite(lay(0), () => person(Object.assign({}, BARBER, pose)));
  if (anvilGone < 1) { S.dis = anvilGone; const ax = 62; box(ax - 9, 194, 18, 5, R.STEEL, 2); rect(ax - 12, 194, 4, 3, R.STEEL, 2); box(ax - 4, 199, 8, 5, R.STEEL, 1); box(ax - 7, 204, 14, 2, R.STEEL, 1); line(ax + 4, 192, ax + 12, 184, R.WOOD, 3); rect(ax + 10, 181, 6, 4, R.STEEL, 3); S.dis = 0;
    if (t > K.build7 - ANT && t < K.build7 + 0.4) sparkle(ax - 4, 192, (t - K.build7 + ANT) / 0.47, R.PAPER); }
  if (anvilGone > 0 && anvilGone < 1) for (let k = 0; k < 6; k++) shEll(62 + Math.cos(k) * anvilGone * 10, 196 - anvilGone * 8 + Math.sin(k * 2) * 4, 3 * (1 - anvilGone) + 1, 2.5 * (1 - anvilGone) + 1, R.PAPER, 3);
  // the AI receptionist: the phone NPC hops in behind a little desk on "and an", rings, answers on "AI"
  const ph = seg(t, K.andAI7 - 0.25, K.andAI7 + 0.12, ease.o), desk = seg(t, K.andAI7, K.ai7, ease.back);
  S.dis = forLock;
  if (ph > 0) {
    const nx = lerp(200, 112, ph), hp = ph < 1 ? -Math.abs(Math.sin(t * 12)) * 4 : 0;
    const ring = t > K.andAI7 + 0.1 && t < K.ai7 - ANT;
    const talk = t > K.ai7 - ANT && t < K.call7e + 0.2;
    sprite(lay(1), () => phoneNPC(nx, 206, t, { hop: hp, ring, talk, booked: true, happy: t > K.call7e, wave: Math.floor(tq * 4) % 2 && t > K.receptionist7 && t < K.answers7 ? 1 : 0 }));
    if (desk > 0) { const dy = 206 - Math.round(desk * 22); S.clip = [0, 0, W, 207]; box(94, dy, 38, 22, R.WOOD, 3, { top: 2 }); rect(94, dy + 6, 38, 1, R.WOOD, 1); withEm(() => { ell(124, dy - 2, 2, 1, R.YEL, 4); px(124, dy - 4, R.YEL, 3); }); S.clip = null; }
    if (talk) { const bx = 62, by = 150; withEm(() => { box(bx, by, 26, 12, R.PAPER, 4); px(bx + 26, by + 9, R.PAPER, 4); px(bx + 27, by + 10, R.PAPER, 4); for (let k = 0; k < 5; k++) { const hgt = 1 + Math.floor(Math.abs(Math.sin(t * 20 + k * 1.3)) * 4); rect(bx + 4 + k * 4, by + 6 - hgt / 2, 2, hgt, R.BLUE, 3); } }); }
  }
  S.cx = 0; S.dis = 0;
  snowfall(t, 22, 14, 1, 81, 3, 4);
  if (forLock < 1) {
    if (t < K.busier7 - 0.05) dbox(D.you, t, 60);
    // the inventory: four empty slots open on "one system", each fills when its feature lands
    const FT = featT(), fillT = FT.map((f) => f[1] + 0.32);
    ui(() => {
      for (let i = 0; i < 4; i++) {
        const [cx, cy] = slotC(i), a = seg(t, K.one7 + i * 0.07 - ANT, K.one7 + i * 0.07 + 0.15, ease.back); if (a <= 0) continue;
        const all = t > fillT[3] && t < fillT[3] + 0.5 && Math.floor(t * 10) % 2 === 0;
        const hh = Math.max(4, Math.round(20 * a)); uiBox(cx - 12, cy - hh / 2, 24, hh, { flat: true, r: all ? R.YEL : R.BLUE });
        if (a >= 1 && t > fillT[i]) { ICONS[i](cx, cy, t); if (t < fillT[i] + 0.35) sparkleRing(cx, cy, t, 12, 1, 5); }
      }
      if (t > fillT[3] && t < fillT[3] + 0.6) sparkleRing(80, 72, t, 60, 1, 8);
      // the feature windows
      featWin(t, FT[0][0], FT[0][1], WX, WY, WW, WH, 'website', () => webBody(t, FT[0][0]));
      featWin(t, FT[1][0], FT[1][1], WX, WY, WW, WH, 'online booking', () => bookBody(t, FT[1][0]));
      featWin(t, FT[2][0], FT[2][1], WX, WY, WW, WH, null, () => docBody(t));
      featWin(t, FT[3][0], 1e9, 16, WY, 128, 42, 'AI receptionist', () => aiBody(t));
      // each feature shrinks into its slot as the next word arrives
      for (let i = 0; i < 4; i++) {
        const u = clamp((t - (FT[i][1] + 0.02)) / 0.3); if (u <= 0 || u >= 1) continue;
        const [sx, sy] = slotC(i), from = i === 3 ? [16 + 22 + 2 * 42, WY + 18] : [80, WY + 35], e = ease.io(u);
        const x = lerp(from[0], sx, e), y = lerp(from[1], sy, e) - Math.sin(u * Math.PI) * 14;
        ICONS[i](x, y, t); sparkle(x + 6, y - 5, (u * 2) % 1);
        for (let k = 1; k < 5; k++) { const v = clamp(u - k * 0.05), ex = ease.io(v); px(lerp(from[0], sx, ex), lerp(from[1], sy, ex) - Math.sin(v * Math.PI) * 14, R.AMB, 4 - (k > 2 ? 1 : 0)); }
      }
    });
  }
  const lamps = [{ x: 76, y: 175, r: 56, k: lit * 1.1 }, { x: 76, y: 128, r: 30, k: lit * 0.6 }];
  return { amb: lerp(0.15, -0.5, night) - forLock * 0.6, cool: lerp(0.05, 0.45, night), lights: lamps };
}

// ------------------------------------------------------------------ the Busier lockup, crisp at full resolution
function lockup(t) {
  const k = OW / 1080, lt = t - (K.busierca7 - 0.1);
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
const SCENES = { hook: sceneHook, map: sceneMap, street: sceneStreet, arena: (t) => sceneArena(t, 0), inv: sceneInv, fan: sceneFan, town: sceneTown, lesson: sceneLesson, busier: (t) => sceneBusier(t, t >= CUT.lock ? Math.max(0.001, seg(t, CUT.lock, CUT.lock + 0.35)) : 0) };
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
  const ev = [[LAND, 1, 0.15], [K.b[2] + 0.08, 1, 0.12], [K.b[2] + 0.3, 1, 0.12], [K.store2 + 0.1, 1, 0.12], [K.clunky2, 2, 0.3], [K.built2, 1, 0.1], [K.his2, 1, 0.1], [bossDefeat(), 3, 0.45], [K.shopify4, 1, 0.15], [K['20041'] + 0.02, 1, 0.12], [K['20064'] + 0.02, 1, 0.12]];
  for (const [s, amp, d] of ev) if (t >= s && t < s + d) a = Math.max(a, amp * (1 - (t - s) / d));
  if (a <= 0) return [0, 0];
  const f = Math.floor(t * 30); return [Math.round((hash(f * 3) - 0.5) * 2 * a), Math.round((hash(f * 7 + 1) - 0.5) * 2 * a)];
}
function mask(type, x, y, p) {
  if (type === 'diamond') { const cxl = (x % 12) - 6, cyl = (y % 12) - 6; const d = (Math.abs(cxl) + Math.abs(cyl)) / 12; const wave = (x / 180) * 0.5 + (y / 320) * 0.5; return d < (p * 2 - wave) * 1.0; }
  if (type === 'iris') { const d = Math.hypot(x - 54, (y - 170) * 0.9) / 200; return d < p; }
  if (type === 'battle') { const band = Math.floor(y / 8); const o = band % 2 ? x / 180 : 1 - x / 180; return o < p * 2 - 0.5; }
  return p >= 0.5;
}
function frame(i, t) {
  t = Math.min(t, DUR - 1e-4);
  const name = sceneAt(t);
  // transition around each cut
  let trans = null;
  for (const [n, c] of PLAN) { if (c > 0 && t >= c - TW / 2 && t < c + TW / 2 && TRANS[n] !== 'none') { const idx = PLAN.findIndex((p) => p[0] === n); trans = { from: PLAN[idx - 1][0], to: n, p: (t - (c - TW / 2)) / TW, type: TRANS[n] }; } }
  if (trans && trans.type !== 'flash') {
    renderScene(trans.from, t, imgA); renderScene(trans.to, t, imgB);
    const A = imgA.data, B = imgB.data;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (mask(trans.type, x, y, trans.p)) { const o = (y * W + x) * 4; A[o] = B[o]; A[o + 1] = B[o + 1]; A[o + 2] = B[o + 2]; }
    if (trans.type === 'battle' && trans.p < 0.35) for (let o = 0; o < A.length; o += 4) { A[o] = 255 - A[o] * 0.2; A[o + 1] = 255 - A[o + 1] * 0.2; A[o + 2] = 255 - A[o + 2] * 0.2; }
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
