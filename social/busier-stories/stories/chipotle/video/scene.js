// "A line out the door": eight paper stations, one per beat, joined by torn paper wipes on the beat starts.
// Every arrival, annotation and camera key is looked up by word text and beat in the timeline.
import { rng, clamp, lerp, E, hash, noise1, TAU } from './lib.js';
import { C, loop, wobLine, arrow } from './paper.js';
import * as K from './props.js';
import * as KB from './kit.js';

export const F = [480, 790]; // the screen point the camera looks through (centre of the app safe area)

export function buildScene(tl) {
  const T = (w, b, n = 0) => tl.t(w, b, n);
  const TE = (w, b, n = 0) => tl.e(w, b, n);
  const B = (i) => tl.beat(i).start;
  const L = 0.1; // pieces land three frames before their word

  const props = [], byId = {}, annos = [], bg = [];
  const ST = { A: [600, 1200], B: [3700, 1200], C: [600, 5200], D: [3700, 5200], E: [600, 9400], F: [3700, 9400], G: [600, 13600], H: [3700, 13600] };
  const W = (st, sx, sy) => [ST[st][0] + sx - F[0], ST[st][1] + sy - F[1]];

  let seedN = 1000;
  function P(id, S, pos, r = 0, o = {}) {
    const p = { id, S, x: pos[0], y: pos[1], r, s: o.s || 1, z: o.z ?? 5, parent: o.parent ? byId[o.parent] : null, seed: seedN += 7, mot: o.mot || [], draw: o.draw, live: o.live, alpha: o.alpha, rest: o.rest ?? 0.35 };
    props.push(p); byId[id] = p; return p;
  }
  const IN = (t, from, dur = 0.42) => ({ k: 'in', t, dur, from });
  const OUT = (t, to, dur = 0.34) => ({ k: 'out', t, dur, to });
  const SHAKE = (t0, t1, amp) => ({ k: 'shake', t0, t1, amp });
  const NUDGE = (t) => ({ k: 'nudge', t });
  const MOVE = (t, to, dur = 0.4) => ({ k: 'move', t, dur, to });
  function A(o) { annos.push({ w: 9, col: C.mk, z: (o.anchor ? byId[o.anchor].z : 0) + 0.05, ...o }); }
  const BG = (S, pos, r, s = 1) => bg.push({ S, x: pos[0], y: pos[1], r, s });

  // ---------------------------------------------------------------- table scraps
  const butA = K.butcherSheet(401, 700, 1900), butB = K.butcherSheet(402, 760, 900), news1 = KB.newsSheet(403), news2 = KB.newsSheet(404, 640, 820);
  const ging = K.gingham(411), ging2 = K.gingham(412, 420, 360), foil1 = K.foilScrap(421), foil2 = K.foilScrap(422, 300, 240), strip = K.tealStrip(431);
  const tapeA = KB.tape(150, 46, 301), tapeB = KB.tape(120, 40, 302), tapeC = KB.tape(170, 50, 303);
  // A
  BG(butA, W('A', 640, 640), 0.015); BG(ging, W('A', 80, 300), -0.18); BG(news1, W('A', 120, 1500), 0.08); BG(foil1, W('A', 1000, 1200), 0.3);
  BG(news2, W('A', 1050, 200), -0.1); BG(strip, W('A', 300, 1720), -0.06); BG(ging2, W('A', 960, 1650), 0.22); BG(foil2, W('A', -60, 900), 0.4); BG(tapeC, W('A', 380, 1640), 0.7);
  // B
  BG(news1, W('B', 300, 560), -0.06); BG(butB, W('B', 720, 1180), 0.05); BG(ging2, W('B', 840, 380), 0.25); BG(strip, W('B', 420, 1420), 0.04); BG(foil2, W('B', 60, 1200), -0.3); BG(news2, W('B', 960, 900), 0.12);
  // C
  BG(butB, W('C', 380, 620), -0.04); BG(news2, W('C', 820, 1150), 0.06); BG(ging, W('C', 100, 1250), 0.15); BG(foil1, W('C', 900, 360), -0.25); BG(strip, W('C', 520, 1460), -0.05); BG(tapeB, W('C', 160, 900), -0.6);
  // D
  BG(ging, W('D', 820, 330), 0.2); BG(butB, W('D', 220, 1250), -0.08); BG(news1, W('D', 900, 1180), -0.04); BG(foil2, W('D', 120, 520), 0.35); BG(strip, W('D', 500, 1480), 0.05);
  // lower table, under the caption band and the app chrome: never empty
  const butL = K.butcherSheet(405, 900, 620), newsL = KB.newsSheet(406, 820, 640);
  for (const st of ['A', 'B', 'C', 'D', 'F', 'G', 'H']) {
    const k = st.charCodeAt(0);
    BG(k % 2 ? butL : newsL, W(st, 300 + (k % 3) * 60, 1820), (hash(k, 1) - 0.5) * 0.12);
    BG(k % 2 ? newsL : butL, W(st, 860, 1900), (hash(k, 2) - 0.5) * 0.14);
    BG(k % 3 ? ging2 : foil1, W(st, 820 - (k % 2) * 640, 1640), (hash(k, 3) - 0.5) * 0.5);
  }
  // E (the block is built from facades)
  BG(strip, W('E', 480, 260), 0.02);
  // F
  BG(butB, W('F', 480, 600), 0.03); BG(ging2, W('F', 100, 380), -0.2); BG(foil1, W('F', 900, 520), 0.3); BG(news2, W('F', 880, 1300), 0.05); BG(strip, W('F', 400, 1470), -0.04); BG(ging, W('F', 60, 1150), 0.1);
  // G
  BG(news1, W('G', 520, 820), 0.03); BG(ging, W('G', 900, 1220), 0.15); BG(foil2, W('G', 80, 1100), -0.3); BG(strip, W('G', 480, 1460), 0.03); BG(butB, W('G', 950, 400), -0.1);
  // H
  BG(strip, W('H', 480, 1450), -0.03); BG(ging2, W('H', 90, 1350), 0.2); BG(news2, W('H', 920, 1250), -0.06);

  // ---------------------------------------------------------------- A: the hook, a spike of order tickets
  const TX = 640, TB = 1460, TS = 20, NT = 70, BE = 7; // ten times the break even height
  P('rod', K.spikeRod(1560), W('A', TX, TB + 30 - 780), 0, { z: 4.95, rest: 0 });
  P('base', K.spikeBase(), W('A', TX, TB + 34), 0, { z: 4.9, rest: 0.1 });
  const tks = [0, 1, 2, 3, 4, 5].map((k) => K.orderTicket(501 + k, 360, 132));
  for (let k = 0; k < NT; k++) P('tk' + k, tks[k % 6], W('A', TX + (hash(k, 1) - 0.5) * 44, TB - k * TS), (hash(k, 2) - 0.5) * 0.2, { z: 5 + k * 0.001, rest: 0.25 });
  const tNeed = T('needed', 0);
  P('cHook', K.clip('A burrito shop', { size: 170, w: 660, h: 190, seed: 61 }), W('A', 275, 300), -0.05, { z: 7, mot: [OUT(tNeed - 0.15, [-900, 120, -0.3], 0.4)] });
  P('cHookT', tapeA, [-260, -70], -0.6, { parent: 'cHook', z: 7.1, mot: [OUT(tNeed - 0.15, [-900, 120, -0.3], 0.4)] });
  P('bur', K.burrito(51), W('A', 330, 1540), -0.16, { z: 6, s: 1.5, mot: [NUDGE(T('selling', 0))] });
  const yBE = TB - BE * TS + 10;
  A({ kind: 'mk', strokes: [wobLine(...W('A', 120, yBE), ...W('A', 830, yBE - 4), 13, 2)], t0: T('break', 0) - 0.05, t1: TE('even', 0), w: 8, col: C.hot, z: 6.5 });
  P('lBE', K.labelStrip('break even', { w: 260, h: 70, seed: 151 }), W('A', 255, yBE + 62), -0.03, { z: 6.6, mot: [IN(T('break', 0) - L, [-500, 60, -0.3])] });
  A({ kind: 'txt', text: 'about a hundred', x: W('A', 100, 1190)[0], y: W('A', 100, 1190)[1], size: 50, rot: -0.04, t0: T('about', 0, 0) - 0.02, t1: TE('hundred', 0), z: 6.5 });
  A({ kind: 'txt', text: 'sales a day', x: W('A', 110, 1258)[0], y: W('A', 110, 1258)[1], size: 50, rot: -0.04, t0: T('sales', 0) - 0.02, t1: TE('day', 0), z: 6.5 });
  A({ kind: 'mk', strokes: [[...[0, 1, 2, 3, 4, 5, 6, 7, 8].map((i) => { const [x, y] = W('A', 480 + i * 2, 1222 + i * 9); return [x, y]; })]].map((s) => s).concat([[W('A', 470, 1286), W('A', 496, 1300), W('A', 512, 1278)]]), t0: TE('hundred', 0), t1: TE('hundred', 0) + 0.2, w: 7, z: 6.5 });
  const tTh = T('thousand.', 0);
  P('cTh', K.clip('about a thousand', { size: 130, w: 620, h: 170, seed: 62 }), W('A', 440, -40), 0.035, { z: 7, mot: [IN(tTh - L, [520, -360, 0.4], 0.45)] });
  P('cThT', tapeB, [280, -70], 0.6, { parent: 'cTh', z: 7.1, mot: [IN(tTh + 0.2, [200, -220, 0.6], 0.3)] });
  A({ anchor: 'cTh', kind: 'mk', strokes: loop(0, 4, 330, 100, 17, { turns: 1.1 }), t0: tTh + 0.05, t1: tTh + 0.45, w: 10, col: C.hot });

  // ---------------------------------------------------------------- B: the old ice cream shop becomes the first Chipotle
  P('shop', K.iceShop(), W('B', 520, 900), 0.0, { z: 5, rest: 0.2 });
  P('cone', K.coneSign(), W('B', 238, 540), 0.04, { z: 5.5, rest: 0.6 });
  P('sign', K.nameSign('Chipotle'), [0, -172], -0.01, { parent: 'shop', z: 5.7, mot: [IN(T('Chipotle', 1) - L, [-60, -620, -0.25, 0.18], 0.4)] });
  P('c1993', K.clip('1993', { size: 150, w: 330, h: 160, seed: 63 }), W('B', 650, 400), 0.06, { z: 7, mot: [IN(T('1993,', 1) - L, [560, -300, 0.5])] });
  P('chef', null, W('B', 250, 1080), 0.04, { z: 6, s: 0.6, mot: [IN(T('chef', 1) - L, [-560, 300, -0.4])] });
  P('lChef', K.labelStrip('chef Steve Ells', { w: 400, h: 74, seed: 152 }), W('B', 570, 1212), -0.02, { z: 6.5, mot: [IN(T('Steve', 1) - L, [620, 120, 0.3])] });
  A({ kind: 'txt', text: 'the first', x: W('B', 520, 616)[0], y: W('B', 520, 616)[1], size: 44, rot: -0.05, align: 'center', t0: T('the', 1) - 0.02, t1: TE('first', 1), z: 6.6, col: C.hot });
  const tDen = T('Denver,', 1);
  P('den', K.postmark('Denver'), W('B', 730, 945), -0.22, { z: 5.8, rest: 0.1, mot: [IN(tDen - 0.03, [0, 0, 0, 0.3], 0.12), SHAKE(tDen - 0.03, tDen + 0.1, 3)] });
  A({ kind: 'mk', strokes: loop(...W('B', 238, 548), 140, 196, 18, { turns: 1.08 }), t0: T('old', 1) - 0.05, t1: TE('shop.', 1), w: 9, col: C.hot, z: 6.6 });
  A({ kind: 'txt', text: 'old ice cream shop', x: W('B', 128, 326)[0], y: W('B', 128, 326)[1], size: 40, rot: -0.03, t0: T('old', 1), t1: TE('shop.', 1) + 0.05, z: 6.6 });

  // ---------------------------------------------------------------- C: the father pays, day one takes in a few hundred dollars
  P('father', null, W('C', 232, 610), 0.03, { z: 6, s: 0.66, mot: [IN(T('father', 2) - L, [-560, 200, -0.4])] });
  A({ kind: 'txt', text: 'His father', x: W('C', 118, 446)[0], y: W('C', 118, 446)[1], size: 46, rot: -0.05, t0: T('His', 2) - 0.02, t1: TE('father', 2), z: 6.6 });
  P('reg', K.register(), W('C', 640, 690), -0.02, { z: 5, rest: 0.2 });
  const tPay = T('pay', 2);
  P('bills', K.bills(), W('C', 430, 880), 0.12, { z: 6.4, mot: [IN(tPay - L, [-330, -120, -0.5], 0.45)] });
  A({ kind: 'mk', strokes: arrow(...W('C', 330, 780), ...W('C', 470, 820), 31, { bend: -0.3, head: 26 }), t0: tPay + 0.05, t1: TE('it.', 2), w: 8, z: 6.6 });
  const tTook = T('took', 2) - 0.05, tDol = TE('dollars.', 2);
  const tapeS = K.receiptTape();
  P('tape', tapeS, [120, 116], 0, {
    parent: 'reg', z: 4.98, rest: 0,
    draw: (x, t, tq, H) => {
      const u = clamp((tq - tTook) / (tDol - tTook));
      if (u <= 0) return;
      const len = 40 + (K.TAPE.len - 40) * E.outCubic(u);
      x.save(); x.beginPath(); x.rect(-80, 0, 160, 900); x.clip();
      H.sprite(x, 0, len - K.TAPE.len / 2, u < 1 ? 0.2 : 0);
      x.restore();
    },
  });
  P('page', K.tearPage(''), W('C', 300, 1080), -0.04, { z: 6.6, mot: [IN(T('On', 2) - L, [-200, 700, -0.3])] });
  A({ anchor: 'page', kind: 'txt', text: 'day one', x: 0, y: -10, size: 58, rot: -0.05, align: 'center', col: C.ink, t0: T('day', 2) - 0.02, t1: TE('one,', 2) });
  A({ anchor: 'page', kind: 'txt', text: 'a few hundred', x: 0, y: 56, size: 40, rot: -0.04, align: 'center', col: C.hot, t0: T('few', 2) - 0.04, t1: TE('hundred', 2) });
  A({ anchor: 'page', kind: 'txt', text: 'dollars', x: 0, y: 104, size: 40, rot: -0.04, align: 'center', col: C.hot, t0: T('dollars.', 2) - 0.03, t1: TE('dollars.', 2) });

  // ---------------------------------------------------------------- D: the newspaper grade
  P('cOct', K.clip('October', { size: 120, w: 400, h: 140, seed: 64 }), W('D', 300, 372), -0.06, { z: 7, mot: [IN(T('October,', 3) - L, [-560, -200, -0.4])] });
  const tRocky = T('Rocky', 3), tA = T('A.', 3);
  P('paper', K.newspaper('Rocky Mountain News'), W('D', 512, 836), -0.03, { z: 5, s: 0.94, mot: [IN(tRocky - L, [60, 1300, 0.12], 0.46), SHAKE(tA - 0.03, tA + 0.12, 5)] });
  A({ anchor: 'paper', kind: 'hi', x0: -300, x1: 300, y: -K.NEWS.h / 2 + 88, h: 70, t0: tRocky - 0.03, t1: TE('News', 3), seed: 33 });
  const [gx, gy] = K.NEWS.grade;
  P('ink', K.gradeInk('A'), [gx, gy], -0.12, { parent: 'paper', z: 5.1, rest: 0, alpha: (t) => (t >= tA - 0.03 ? 1 : 0) });
  P('stamp', K.rubberStamp(), [gx + 4, gy - 140], 0, { parent: 'paper', z: 7.5, rest: 0.2, mot: [IN(tA - 0.03, [150, -820, 0.35], 0.5), OUT(tA + 0.2, [900, -150, 0.7], 0.42)] });

  // ---------------------------------------------------------------- E: the line out the door and down the block
  const path = [[478, 650], [478, 1060], [560, 1220], [860, 1290], [960, 1440], [960, 1860], [880, 2010], [520, 2080], [400, 2190], [390, 2320]].map(([x, y]) => W('E', x, y));
  const sw = K.sidewalk(path, 311, 150);
  P('walk', sw, sw.center, 0, { z: 3, rest: 0 });
  const fac = [[W('E', 120, 980), 'kraft', 380, 520], [W('E', 90, 1520), 'butcher', 420, 540], [W('E', 120, 2080), 'hot', 360, 520], [W('E', 40, 2620), 'kraft', 400, 520],
    [W('E', 1290, 900), 'butcher', 380, 560], [W('E', 1320, 1460), 'kraft', 420, 520], [W('E', 1300, 2020), 'teal', 380, 560], [W('E', 1290, 2560), 'butcher', 400, 520]];
  fac.forEach(([pos, tile, w, h], k) => P('fac' + k, K.facade(600 + k, w, h, tile), pos, (hash(k, 7) - 0.5) * 0.04, { z: 2.5, rest: 0.15 }));
  P('shopE', K.iceShop(202), W('E', 380, 470), 0, { z: 4, s: 0.55, rest: 0.2 });
  P('signE', K.nameSign('Chipotle', 222), [0, -172], -0.01, { parent: 'shopE', z: 4.1, rest: 0 });
  // figures at even spacing along the path
  const seg = []; let tot = 0;
  for (let i = 1; i < path.length; i++) { const l = Math.hypot(path[i][0] - path[i - 1][0], path[i][1] - path[i - 1][1]); seg.push(l); tot += l; }
  const at = (d) => { let i = 0; while (i < seg.length - 1 && d > seg[i]) { d -= seg[i]; i++; } const u = clamp(d / seg[i]); return [lerp(path[i][0], path[i + 1][0], u), lerp(path[i][1], path[i + 1][1], u)]; };
  const NF = Math.floor((tot - 20) / 64);
  const tLine0 = T('long', 4) - 0.12, tLine1 = T('line', 4) + 0.2, tRan = T('ran', 4), tBlock = T('block.', 4);
  const figs = [];
  for (let k = 0; k < 40; k++) figs.push(K.figure(700 + k));
  let firstOut = 0;
  for (let k = 0; k < NF; k++) {
    const [fx, fy] = at(20 + k * 64);
    const vis0 = fy < W('E', 0, 1230)[1];
    if (vis0) firstOut = k + 1;
    const tin = vis0 ? lerp(tLine0, tLine1, k / 9) : lerp(tRan, tBlock - 0.1, (k - firstOut) / Math.max(1, NF - firstOut));
    P('fig' + k, figs[k % figs.length], [fx + (hash(k, 3) - 0.5) * 30, fy - 70], (hash(k, 4) - 0.5) * 0.08, { z: 4.5 + fy * 1e-5, s: 0.52, rest: 0.6, mot: [IN(tin, [0, -90, (hash(k, 5) - 0.5) * 0.4, 0.15], 0.25)] });
  }
  A({ kind: 'txt', text: 'out the door', x: W('E', 568, 566)[0], y: W('E', 568, 566)[1], size: 60, rot: -0.06, t0: T('out', 4) - 0.02, t1: TE('door', 4), z: 6, col: C.white });
  A({ kind: 'mk', strokes: arrow(...W('E', 620, 590), ...W('E', 500, 640), 41, { bend: 0.3, head: 22 }), t0: T('door', 4), t1: T('door', 4) + 0.2, w: 7, z: 6, col: C.white });
  P('cBlock', K.clip('down the block', { size: 150, w: 700, h: 190, seed: 68 }), W('E', 560, 1640), -0.05, { z: 6, mot: [IN(T('down', 4) - L, [-700, 200, -0.3], 0.4)] });
  A({ anchor: 'cBlock', kind: 'mk', strokes: [wobLine(-280, 66, 280, 60, 69, 2)], t0: T('block.', 4) - 0.04, t1: TE('block.', 4) + 0.1, w: 12, col: C.hot });

  // ---------------------------------------------------------------- F: a thousand burritos a day, then the food runs out
  P('cThB', K.clip('about a thousand burritos', { size: 110, w: 660, h: 140, seed: 65 }), W('F', 450, 378), -0.03, { z: 7, mot: [IN(T('about', 5) - L, [-600, -260, -0.4])] });
  P('counter', K.counterBody(), W('F', 480, 1000), 0, { z: 5, rest: 0.15 });
  const tSell = T('selling', 5), tRunF = T('ran', 5), tFood = T('food.', 5), tDay = T('day,', 5);
  const bS = K.burrito(52, 420, 168), bS2 = K.burrito(53, 420, 168);
  const rows = [4, 3, 2, 1]; let bk = 0; const NB = 10;
  rows.forEach((n, r) => { for (let i = 0; i < n; i++) {
    const tin = lerp(tSell - L, tDay + 0.1, bk / (NB - 1));
    P('b' + bk, bk % 2 ? bS2 : bS, W('F', 470 + (i - (n - 1) / 2) * 150 + (hash(bk, 1) - 0.5) * 16, 742 - r * 54), (hash(bk, 2) - 0.5) * 0.16 + (r % 2 ? 0.03 : -0.03), { z: 6 + bk * 0.01, s: 0.38, mot: [IN(tin, [(hash(bk, 3) - 0.5) * 400, -620, (hash(bk, 4) - 0.5) * 1.2, 0.1], 0.32)] });
    bk++;
  } });
  A({ kind: 'txt', text: 'a day', x: W('F', 640, 545)[0], y: W('F', 640, 545)[1], size: 56, rot: -0.1, t0: tDay - 0.04, t1: tDay + 0.3, z: 7.2 });
  const pans = [0, 1, 2, 3].map((k) => K.panSprites(k));
  const { n: NP, w: PW, h: PH, gap: PG, y: PY } = K.PANS, px0 = -(NP * PW + (NP - 1) * PG) / 2 + PW / 2;
  const blobs = pans.map((_, k) => { const r = rng(900 + k), pts = []; for (let i = 0; i < 24; i++) pts.push(0.85 + r() * 0.3); return pts; });
  P('pans', null, [0, PY], 0, {
    parent: 'counter', z: 5.05, rest: 0,
    draw: (x, t, tq) => {
      for (let k = 0; k < NP; k++) {
        const cx = px0 + k * (PW + PG), sp = pans[k];
        const ts = tSell + k * 0.35, te = tRunF + k * 0.1 + (k === 3 ? 0.3 : 0);
        let f = 1 - clamp((tq - ts) / (te - ts));
        f = Math.ceil(f * 6) / 6; // scoops come out in steps
        x.drawImage(sp.empty.img, cx - PW / 2 - sp.empty.pad, -PH / 2 - sp.empty.pad, PW + 2 * sp.empty.pad, PH + 2 * sp.empty.pad);
        if (f <= 0) continue;
        x.save();
        const ox = cx + PW / 2 - 10, oy = PH / 2 - 10, R = f * 280;
        x.beginPath(); blobs[k].forEach((m, i) => { const a = Math.PI + i / 23 * Math.PI / 2 - 0.1 + (i / 23) * 0.2; const rr = R * m; i ? x.lineTo(ox + Math.cos(a) * rr, oy + Math.sin(a) * rr) : x.moveTo(ox, oy); });
        x.lineTo(ox, oy); x.closePath(); x.clip();
        x.drawImage(sp.full.img, cx - PW / 2 - sp.full.pad, -PH / 2 - sp.full.pad, PW + 2 * sp.full.pad, PH + 2 * sp.full.pad);
        x.restore();
      }
    },
  });
  P('ladle', K.ladle(), W('F', 760, 930), 0.55, { z: 6.8, mot: [IN(tRunF - L, [260, -420, 0.6], 0.4), MOVE(tFood + 0.05, [-30, 26, -0.12], 0.25)] });
  A({ kind: 'txt', text: 'ran out of food', x: W('F', 150, 1240)[0], y: W('F', 150, 1240)[1], size: 54, rot: -0.04, t0: tRunF - 0.02, t1: TE('food.', 5), z: 7.2, col: C.hot });
  A({ kind: 'mk', strokes: loop(...W('F', 480, 1030), 372, 132, 19, { turns: 1.06 }), t0: tFood - 0.02, t1: tFood + 0.36, w: 9, col: C.hot, z: 7.1 });

  // ---------------------------------------------------------------- G: the lesson on the ticket rail
  P('cLes', K.clip('The lesson:', { size: 116, w: 440, h: 140, seed: 66 }), W('G', 300, 352), -0.04, { z: 7, mot: [IN(T('lesson:', 6) - L, [-560, -240, -0.4])] });
  P('rail', K.rail(800), W('G', 480, 476), 0, { z: 5.2, rest: 0.1 });
  const tk1 = K.lessonTicket(['customers can arrive', 'faster than you planned.'], { w: 640, size: 52, seed: 352, subs: ['faster than you planned.'] });
  const tk2 = K.lessonTicket(['Be ready for every one.'], { w: 600, size: 52, seed: 353, subs: ['every one.'] });
  const h1 = 90 + 2 * tk1.meta.lh, h2 = 90 + tk2.meta.lh;
  P('lt1', tk1, W('G', 480, 488 + h1 / 2), 0.012, { z: 5, mot: [IN(T('customers', 6) - L, [760, -20, 0.25], 0.45)] });
  P('lt1c', K.bulldog(), [0, -h1 / 2 + 10], 0, { parent: 'lt1', z: 5.3 });
  P('lt2', tk2, W('G', 500, 488 + h1 + 30 + h2 / 2), -0.02, { z: 5.4, mot: [IN(T('Be', 6) - L, [-760, 40, -0.25], 0.42)] });
  P('lt2t', tapeC, [0, -h2 / 2 - 2], 0.04, { parent: 'lt2', z: 5.5, mot: [IN(T('Be', 6) + 0.15, [0, -260, 0.3], 0.3)] });
  { const [a, b, y] = tk1.meta.ranges['faster than you planned.']; A({ anchor: 'lt1', kind: 'hi', x0: a - 6, x1: b + 6, y, h: 52, t0: T('faster', 6) - 0.03, t1: TE('planned.', 6), seed: 71 }); }
  { const [a, b, y] = tk2.meta.ranges['every one.']; A({ anchor: 'lt2', kind: 'mk', strokes: [wobLine(a - 4, y + 30, b + 4, y + 26, 72, 1.5)], t0: T('every', 6) - 0.03, t1: TE('one.', 6), w: 8, col: C.hot }); }
  const tArr = T('arrive', 6), tFast = TE('faster', 6), tEv = T('every', 6), tOne = TE('one.', 6);
  for (let k = 0; k < 7; k++) {
    const fx = 180 + k * 100;
    P('gf' + k, figs[(k * 5 + 3) % figs.length], W('G', fx, 1120), (hash(k, 9) - 0.5) * 0.06, { z: 6 + k * 0.01, s: 0.5, rest: 0.6, mot: [IN(lerp(tArr - 0.05, tFast, k / 6), [720 + (6 - k) * 60, 0, 0.15, 0.05], 0.28)] });
    const tc = lerp(tEv - 0.03, tOne - 0.1, k / 6);
    const [cx, cy] = W('G', fx, 1010);
    A({ kind: 'mk', strokes: [[[cx - 18, cy - 2], [cx - 4, cy + 14], [cx + 22, cy - 22]]], t0: tc, t1: tc + 0.12, w: 8, z: 6.5 });
  }

  // ---------------------------------------------------------------- H: the Busier beat, for a restaurant
  // "customers order ahead on your website, an AI receptionist answers every call, and every order reaches your phone"
  P('sky', K.skySheet(), W('H', 480, 600), -0.01, { z: 2, rest: 0.1 });
  P('cafe', K.cafe(), W('H', 330, 860), 0, { z: 5, s: 0.8, rest: 0.2 });
  const tRush = T('rush', 7);
  for (let k = 0; k < 5; k++) P('rf' + k, figs[(k * 7 + 11) % figs.length], W('H', 160 + k * 80, 1130 + (k % 2) * 12), (hash(k, 13) - 0.5) * 0.08, { z: 6 + k * 0.01, s: 0.55, rest: 0.6, mot: [IN(tRush - L + k * 0.06, [-500 - k * 40, 0, -0.2, 0.05], 0.3)] });
  const tAsk = T('answers', 7, 0), tAI = T('AI', 7), tRec = T('receptionist', 7), tAns = T('answers', 7, 1), tCall = TE('call,', 7);
  const tRest = T('restaurant,', 7), tCust = T('customers', 7), tAhead = T('ahead', 7), tSite = T('website,', 7);
  const tLock = T('busier.ca', 7);
  const tOrd2 = T('order', 7, 1), tReach = T('reaches', 7), tPh2 = T('phone.', 7), tEv2 = T('every', 7, 1);
  // the restaurant's line rings: nobody free to answer
  P('phone', KB.phone(), W('H', 700, 1050), 0.1, { z: 7, s: 0.8, mot: [IN(tAsk - L, [560, 260, 0.5]), SHAKE(tAsk + 0.05, tAns - 0.1, 4.5)] });
  A({ anchor: 'phone', kind: 'mk', strokes: (() => { const s = []; for (let k = 0; k < 3; k++) { const pts = []; for (let i = 0; i <= 12; i++) { const a = -1.15 + i / 12 * 0.9; pts.push([96 + Math.cos(a) * (60 + k * 30), -196 + Math.sin(a) * (60 + k * 30)]); } s.push(pts); } return s; })(), t0: tAsk + 0.05, t1: tAsk + 0.45, w: 8, off: tAns - 0.1, col: C.hot });
  A({ kind: 'txt', text: '?', x: W('H', 545, 960)[0], y: W('H', 545, 960)[1], size: 170, rot: 0.1, t0: T('phone?', 7) - 0.04, t1: T('phone?', 7) + 0.3, z: 7.5, off: tRest - 0.3, col: C.hot });
  P('cRest', K.clip('For a restaurant', { size: 110, w: 560, h: 140, seed: 67 }), W('H', 380, 352), -0.04, { z: 8.4, mot: [IN(T('For', 7) - L, [-600, -200, -0.4])] });
  // feature 1: customers order ahead on the website
  P('site', K.orderSite(), W('H', 490, 570), 0.03, { z: 8, s: 1.15, mot: [IN(tCust - L, [560, -420, 0.45], 0.42), OUT(tAI - 0.3, [-900, -250, -0.5], 0.38)] });
  P('siteT', tapeB, [-180, -168], -0.6, { parent: 'site', z: 8.2, mot: [IN(tCust + 0.15, [-200, -260, -0.6], 0.3)] });
  A({ anchor: 'site', kind: 'mk', strokes: loop(K.SITE.btn[0], K.SITE.btn[1], 118, 44, 83, { turns: 1.08 }), t0: tAhead - 0.04, t1: tAhead + 0.32, w: 8, col: C.mk, off: tEv2 - 0.25 });
  P('tap', K.cursorHand(), [K.SITE.btn[0] + 70, K.SITE.btn[1] + 60], -0.3, { parent: 'site', z: 8.4, mot: [IN(tSite - L, [220, 260, 0.3], 0.35), NUDGE(tSite + 0.1)] });
  // feature 2: an AI receptionist answers every call
  P('pscreen', KB.phoneScreen(), [0, (KB.PHONE.sy + KB.PHONE.sh / 2)], 0, {
    parent: 'phone', z: 7.05, rest: 0,
    alpha: (t, tq) => clamp((tq - (tAns - 0.12)) / 0.25),
    live: (x, t, tq) => { // the receptionist talking: a voice wave cut from paper strips
      const on = clamp((tq - (tAns - 0.05)) / 0.2);
      if (on <= 0) return;
      const k = Math.floor(t * 12), calm = 1 - 0.6 * clamp((tq - tCall - 0.6) / 0.6);
      x.fillStyle = C.ink; x.globalAlpha = on;
      for (let i = 0; i < 9; i++) { const h = 14 + 80 * calm * Math.abs(Math.sin(i * 1.7 + k * 0.9)) * (0.5 + 0.5 * hash(i, k)); x.fillRect(-84 + i * 20, -h / 2 + 40, 11, h); }
      x.globalAlpha = 1;
    },
  });
  P('lAI', K.labelStrip('AI receptionist', { w: 400, h: 84, seed: 153, tile: 'white', size: 54 }), W('H', 470, 790), -0.04, { z: 7.3, mot: [IN(tAI - L, [-620, -160, -0.4]), OUT(tLock - 0.45, [-700, 100, -0.3], 0.34)] });
  A({ anchor: 'phone', kind: 'mk', strokes: [[[-50, 120], [-14, 160], [56, 80]]], t0: tCall - 0.2, t1: tCall + 0.05, w: 12, z: 7.3, col: C.mk });
  // feature 3: every order reaches the owner's phone
  P('phone2', KB.phone(), W('H', 480, 640), -0.05, { z: 8.5, s: 1.1, mot: [IN(tEv2 - L, [520, -620, 0.4], 0.42), OUT(tLock - 0.4, [600, -900, 0.5], 0.36)] });
  P('p2screen', KB.phoneScreen(), [0, (KB.PHONE.sy + KB.PHONE.sh / 2)], 0, { parent: 'phone2', z: 8.55, rest: 0 });
  const oSlip = [K.orderSlip(901), K.orderSlip(902), K.orderSlip(903)];
  oSlip.forEach((S, k) => P('os' + k, S, [0, -110 + k * 96], (hash(k, 21) - 0.5) * 0.06, { parent: 'phone2', z: 8.6 + k * 0.01, rest: 0.2, mot: [IN(lerp(tOrd2, tPh2, k / 2) - 0.03, [0, -360, 0.2], 0.3)] }));
  A({ kind: 'mk', strokes: arrow(...W('H', 250, 700), ...W('H', 350, 560), 85, { bend: -0.3, head: 24 }), t0: tReach - 0.04, t1: tReach + 0.3, w: 8, z: 8.7, col: C.mk, off: tLock - 0.45 });
  P('lock', KB.lockCard(), W('H', 480, 770), -0.012, { z: 20, rest: 0, mot: [IN(tLock - 0.06, [0, 1250, 0.1], 0.46)] });
  P('lockT1', tapeA, [-292, -186], -0.62, { parent: 'lock', z: 20.2, rest: 0, mot: [IN(tLock + 0.42, [-260, -300, -0.8], 0.3)] });
  P('lockT2', tapeA, [292, -186], 0.6, { parent: 'lock', z: 20.2, rest: 0, mot: [IN(tLock + 0.58, [260, -300, 0.8], 0.3)] });
  A({ anchor: 'lock', kind: 'lockup', t0: tLock - 1, tH: tLock, z: 20.1 });
  // ---------------------------------------------------------------- camera: keys per beat, hard cuts hidden by the wipes
  const cuts = [0]; for (let b = 1; b < tl.beats.length; b++) cuts.push(B(b));
  const beatKeys = cuts.map(() => []);
  const K_ = (b, t, st, sx, sy, z, r = 0, e = 'sine') => { const [x, y] = W(st, sx, sy); beatKeys[b].push({ t, x, y, z, r, e }); };
  const end = (b) => (b + 1 < cuts.length ? cuts[b + 1] : tl.duration + 0.1);
  // A: the whole spike, push to the break even line, ride up to the top, pull back
  K_(0, 0, 'A', 480, 860, 0.66, 0.004);
  K_(0, tNeed - 0.2, 'A', 476, 872, 0.675, 0.004);
  K_(0, T('about', 0, 0) + 0.05, 'A', 420, 1290, 1.1, -0.004, 'cubic');
  K_(0, T('ended', 0) - 0.05, 'A', 430, 1300, 1.13, -0.004);
  K_(0, T('about', 0, 1) + 0.05, 'A', 480, 330, 1.0, 0.003, 'quart');
  K_(0, tTh + 0.35, 'A', 484, 326, 1.02, 0.003);
  K_(0, end(0), 'A', 480, 620, 0.68, 0.0, 'cubic');
  // B
  K_(1, cuts[1], 'B', 480, 800, 1.0, 0.0);
  K_(1, T('Chipotle', 1) - 0.1, 'B', 490, 780, 1.03, -0.003);
  K_(1, T('Chipotle', 1) + 0.1, 'B', 500, 760, 1.06, -0.003, 'cubic');
  K_(1, end(1), 'B', 470, 790, 1.04, 0.002);
  // C
  K_(2, cuts[2], 'C', 480, 780, 1.04, 0.003);
  K_(2, T('took', 2) - 0.2, 'C', 470, 800, 1.0, 0.0);
  K_(2, end(2), 'C', 470, 860, 1.05, -0.003);
  // D
  K_(3, cuts[3], 'D', 480, 800, 1.0, 0.0);
  K_(3, T('gave', 3) - 0.1, 'D', 470, 810, 1.02, -0.003);
  K_(3, tA - 0.05, 'D', 455, 880, 1.1, -0.006, 'cubic');
  K_(3, tA + 0.05, 'D', 455, 880, 1.13, -0.006, 'cubic');
  K_(3, end(3), 'D', 460, 870, 1.1, -0.004);
  // E: from the door, zoom out until the whole block shows
  K_(4, cuts[4], 'E', 480, 780, 1.0, 0.0);
  K_(4, tRan - 0.05, 'E', 480, 800, 1.02, 0.0);
  K_(4, tBlock + 0.15, 'E', 480, 1400, 0.5, 0.0, 'cubic');
  K_(4, end(4), 'E', 480, 1410, 0.49, 0.0);
  // F
  K_(5, cuts[5], 'F', 480, 780, 1.0, 0.0);
  K_(5, T('times', 5), 'F', 480, 800, 1.02, 0.002);
  K_(5, tRunF + 0.3, 'F', 480, 900, 1.07, 0.0, 'cubic');
  K_(5, end(5), 'F', 480, 905, 1.08, 0.0);
  // G
  K_(6, cuts[6], 'G', 480, 790, 1.0, 0.0);
  K_(6, tArr, 'G', 480, 800, 1.01, 0.0);
  K_(6, end(6), 'G', 480, 820, 1.05, 0.002);
  // H
  K_(7, cuts[7], 'H', 480, 800, 1.0, 0.0);
  K_(7, tAsk - 0.1, 'H', 490, 810, 1.01, 0.0);
  K_(7, T('phone?', 7) + 0.2, 'H', 560, 900, 1.06, -0.003);
  K_(7, tCust - 0.15, 'H', 480, 790, 1.0, 0.0, 'cubic');
  K_(7, tSite + 0.3, 'H', 490, 640, 1.05, 0.002);
  K_(7, tAI + 0.1, 'H', 560, 900, 1.06, -0.002, 'cubic');
  K_(7, tCall + 0.1, 'H', 560, 910, 1.07, -0.002);
  K_(7, tEv2 + 0.2, 'H', 480, 640, 1.05, 0.002, 'cubic');
  K_(7, tLock - 0.15, 'H', 480, 700, 1.04, 0.0);
  K_(7, tLock + 0.5, 'H', 480, 772, 1.0, 0.0, 'cubic');
  K_(7, tl.duration + 0.1, 'H', 480, 768, 1.035, 0.0);

  const beatAt = (t) => { let b = 0; while (b + 1 < cuts.length && t >= cuts[b + 1]) b++; return b; };
  function camRaw(t) {
    const b = beatAt(t), ks = beatKeys[b];
    let i = 0;
    while (i < ks.length - 2 && t >= ks[i + 1].t) i++;
    const a = ks[i], c = ks[Math.min(i + 1, ks.length - 1)];
    const u = c === a ? 1 : clamp((t - a.t) / (c.t - a.t));
    const k = c.e === 'sine' ? E.inOutSine(u) : c.e === 'quart' ? E.inOutQuart(u) : E.inOutCubic(u);
    return { b, x: lerp(a.x, c.x, k), y: lerp(a.y, c.y, k), z: lerp(a.z, c.z, k), r: lerp(a.r, c.r, k) };
  }
  function camera(t) {
    const c = camRaw(t);
    const n = camRaw(Math.min(t + 1 / 30, end(c.b) - 1e-4));
    const speed = Math.hypot(n.x - c.x, n.y - c.y) * c.z + Math.abs(n.z - c.z) * 900;
    return {
      b: c.b,
      x: c.x + 5 * noise1(t * 0.45, 1), y: c.y + 6 * noise1(t * 0.38, 4),
      z: c.z * (1 + 0.004 * noise1(t * 0.3, 7)), r: c.r + 0.0025 * noise1(t * 0.33, 9),
      glide: clamp((speed - 8) / 40),
      lo: cuts[c.b], hi: end(c.b),
    };
  }

  // figures built after fonts (sprites that need bust painting)
  byId.chef.S = K.bustPiece('chef', 851);
  byId.father.S = K.fatherPiece(852);

  props.sort((a, b) => a.z - b.z);
  return { props, byId, annos, bg, camera, cuts, F };
}

// ---------------------------------------------------------------- pose of a prop at time t (pieces step at 12 fps)
export function pose(p, t) {
  const tq = Math.floor(t * 12 + 1e-4) / 12;
  let dx = 0, dy = 0, dr = 0, ds = 0, lift = 0, vis = true, moving = false, extra = 0;
  for (const m of p.mot) {
    if (m.k === 'in') {
      const t0 = m.t - m.dur;
      if (tq < t0) { vis = false; break; }
      if (tq < m.t) {
        const u = (tq - t0) / m.dur, k = E.outBack(u, 0.9);
        dx += m.from[0] * (1 - k); dy += m.from[1] * (1 - k); dr += m.from[2] * (1 - k); ds += (m.from[3] || 0.04) * (1 - u);
        lift = Math.max(lift, 1 - clamp((u - 0.62) / 0.38)); moving = true;
      }
    } else if (m.k === 'out') {
      if (tq >= m.t + m.dur) { vis = false; break; }
      if (tq >= m.t) {
        const u = (tq - m.t) / m.dur, k = E.inCubic(u) * 0.6 + u * 0.4;
        dx += m.to[0] * k; dy += m.to[1] * k; dr += m.to[2] * k; ds += 0.05 * u;
        lift = Math.max(lift, clamp(u / 0.35)); moving = true;
      }
    } else if (m.k === 'shake') {
      if (t >= m.t0 && t < m.t1) extra = Math.max(extra, m.amp);
    } else if (m.k === 'move') {
      const t0 = m.t - m.dur;
      if (tq >= t0) {
        const u = clamp((tq - t0) / m.dur), k = E.inOutCubic(u);
        dx += m.to[0] * k; dy += m.to[1] * k; dr += m.to[2] * k;
        if (u < 1) { lift = Math.max(lift, Math.sin(Math.PI * u)); moving = true; }
      }
    } else if (m.k === 'nudge') {
      const u = (tq - m.t + 0.05) / 0.4;
      if (u > 0 && u < 1) { lift = Math.max(lift, 0.6 * Math.sin(Math.PI * u)); moving = true; }
    }
  }
  const step = Math.floor(t * 12 + 1e-4);
  const amp = (moving ? 2.2 : p.rest) + extra;
  dx += (hash(p.seed, step) - 0.5) * 2 * amp;
  dy += (hash(p.seed + 1, step) - 0.5) * 2 * amp;
  dr += (hash(p.seed + 2, step) - 0.5) * 2 * amp * (moving ? 0.003 : 0.0012) + (extra ? (hash(p.seed + 3, step) - 0.5) * 0.06 : 0);
  return { dx, dy, dr, ds, lift, vis, moving, tq };
}
