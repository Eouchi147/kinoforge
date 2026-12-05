// The collage: stations of evidence on one paper table, props keyed to words, annotations, camera path.
import { rng, clamp, lerp, sstep, E, hash, noise1, TAU } from './lib.js';
import { C, loop, wobLine, arrow } from './paper.js';
import * as K from './props.js';

export const F = [480, 790]; // the screen point the camera looks through (centre of the app safe area)

export function buildScene(tl) {
  const T = (w, b, n = 0) => tl.t(w, b, n);
  const TE = (w, b, n = 0) => tl.e(w, b, n);
  const B = (i) => tl.beat(i).start;
  const L = 0.1; // pieces land three frames before their word

  const props = [], byId = {}, annos = [], bg = [];
  // station centres (where the camera looks at zoom 1)
  const ST = { A: [600, 900], B: [1760, 1640], C: [820, 2620], D: [1820, 3420], E: [900, 4380], F: [1980, 5200], G: [960, 6150] };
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
  function A(o) { annos.push({ w: 9, col: C.hot, z: (o.anchor ? byId[o.anchor].z : 0) + 0.05, ...o }); }
  const BG = (S, pos, r, s = 1) => bg.push({ S, x: pos[0], y: pos[1], r, s });

  // ---------------------------------------------------------------- shared background sprites
  const news1 = K.newsSheet(401), news2 = K.newsSheet(402, 640, 820), news3 = K.newsSheet(403, 700, 900);
  const graphS = K.graphScrap(411), strip1 = K.kraftStrip(421), strip2 = K.kraftStrip(422, 760, 150), corr = K.corrugated(431), blackS = K.blackScrap(441);
  const tapeA = K.tape(150, 46, 301), tapeB = K.tape(120, 40, 302), tapeC = K.tape(170, 50, 303);

  // A: the hook
  BG(news1, W('A', 420, 560), -0.09); BG(corr, W('A', 860, 1290), 0.32); BG(strip1, W('A', 380, 1560), -0.1); BG(graphS, W('A', 120, 260), 0.2);
  BG(news2, W('A', 980, 900), 0.12); BG(news3, W('A', 120, 1520), 0.14); BG(tapeC, W('A', 140, 1250), 0.9);
  // between and around the others
  BG(news3, W('B', 600, 840), 0.05); BG(graphS, W('B', 150, 1380), -0.15); BG(strip2, W('B', 760, 1500), 0.08); BG(corr, W('B', 980, 300), -0.3);
  BG(strip1, W('C', 500, 280), 0.04); BG(news2, W('C', 720, 1160), -0.05); BG(graphS, W('C', 60, 700), 0.1); BG(news1, W('C', -500, 300), 0.2);
  BG(news1, W('D', 480, 720), 0.05); BG(strip2, W('D', 480, 1280), -0.06); BG(corr, W('D', 1000, 700), 0.4); BG(blackS, W('D', -200, 1700), 0.2);
  BG(news3, W('E', 640, 620), -0.05); BG(corr, W('E', 140, 1320), 0.2); BG(strip1, W('E', 900, 260), -0.35); BG(news2, W('E', -300, 1000), -0.1);
  BG(news2, W('F', 420, 760), 0.06); BG(strip2, W('F', 520, 300), 0.04); BG(graphS, W('F', 900, 1250), 0.25); BG(news1, W('F', -260, 1500), 0.1);
  BG(news1, W('G', 500, 1050), -0.04); BG(strip1, W('G', 420, 1470), 0.05); BG(graphS, W('G', 960, 1200), -0.2); BG(corr, W('G', 60, 1350), -0.25);

  const film = K.filmStrip(), tapeD = K.tape(130, 44, 304);
  BG(news2, W('B', 300, 1760), -0.08); BG(corr, W('B', 900, 1820), 0.2); BG(tapeD, W('B', 560, 1600), -0.4);
  BG(news3, W('C', 250, 1660), 0.07); BG(strip2, W('C', 800, 1560), -0.05);
  BG(film, W('D', 480, 1500), -0.12); BG(news3, W('D', 850, 1760), 0.06); BG(tapeD, W('D', 140, 1430), 0.7);
  BG(news1, W('E', 300, 1720), 0.05); BG(strip2, W('E', 820, 1600), 0.1);
  BG(news3, W('F', 700, 1660), -0.04); BG(corr, W('F', 150, 1520), 0.3); BG(film, W('F', 380, 1880), 0.08);
  BG(news2, W('G', 820, 1760), 0.05);

  // ---------------------------------------------------------------- A: hook (frame 0 is finished)
  const clipHook = K.clippingHook();
  P('clip', clipHook, W('A', 480, 452), -0.035, { z: 5 });
  P('clipT1', tapeA, [-300, -150], -0.6, { parent: 'clip', z: 5.2 });
  P('clipT2', tapeB, [306, -146], 0.55, { parent: 'clip', z: 5.2 });
  P('tv1', K.tvStill('chef', 41), W('A', 292, 1176), 0.09, { z: 6.5, mot: [IN(T('TV', 0) - L, [-760, 60, -0.4])] });
  P('slice', K.slice(true), W('A', 512, 948), -0.8, { z: 6, s: 1.18, mot: [NUDGE(T('admitted', 0))] });
  const wd = clipHook.meta.word;
  A({ anchor: 'clip', kind: 'mk', strokes: loop(wd.cx, wd.cy, wd.w / 2 + 26, wd.h / 2 + 30, 7, { turns: 1.1 }), t0: -2, t1: -1, w: 10 });
  A({ anchor: 'clip', kind: 'hi', x0: -238, x1: 238, y: -64, h: 46, t0: T('tasted', 0) - 0.05, t1: TE('like', 0), seed: 3 });
  A({ anchor: 'clip', kind: 'mk', strokes: loop(wd.cx + 4, wd.cy + 3, wd.w / 2 + 34, wd.h / 2 + 38, 9, { turns: 0.95, start: 0.4 }), t0: T('cardboard', 0) - 0.06, t1: T('cardboard', 0) + 0.3, w: 8 });
  A({ kind: 'mk', strokes: arrow(...W('A', 800, 590), ...W('A', 662, 778), 11, { bend: 0.32, head: 32 }), t0: T('cardboard', 0) + 0.25, t1: T('cardboard', 0) + 0.7, w: 9, z: 7 });

  // ---------------------------------------------------------------- B: the brand study
  const b1 = B(1);
  P('doc', K.studyDoc(), W('B', 495, 932), 0.02, { z: 5, mot: [IN(T('brand', 1) - L, [80, 1100, 0.12], 0.5)] });
  P('docT', tapeC, [0, -410], 0.02, { parent: 'doc', z: 5.3, mot: [IN(T('brand', 1) + 0.25, [0, -300, 0.3], 0.3)] });
  P('c2009', K.wordClip('2009', { size: 128, w: 340, h: 150, seed: 61 }), W('B', 300, 404), -0.07, { z: 7, mot: [IN(T('2009', 1) - L, [-520, -340, -0.5])] });
  P('cDom', K.wordClip("Domino's", { size: 78, w: 380, h: 128, seed: 62 }), W('B', 664, 432), 0.05, { z: 7, mot: [IN(T("Domino's", 1) - L, [640, -140, 0.4])] });
  const { cols, slots } = K.STUDY;
  P('tokP', K.pizzaToken(71), [cols[0], slots[0]], 0, { parent: 'doc', z: 5.5, mot: [IN(T('first', 1) - L, [-470, 330, -2.2], 0.46)] });
  P('tokC', K.pizzaToken(72), [cols[1], slots[0]], 0.3, { parent: 'doc', z: 5.5, mot: [IN(T('convenience', 1) - L, [-120, 620, -2.0], 0.46)] });
  P('tokT', K.pizzaToken(73), [cols[2] + 34, slots[3]], -0.2, { parent: 'doc', z: 5.5, mot: [IN(T('tied', 1) - L, [420, -380, 2.4], 0.5)] });
  A({ anchor: 'doc', kind: 'txt', text: 'first', x: -356, y: -104, size: 40, rot: -0.14, t0: T('first', 1), t1: T('first', 1) + 0.38 });
  A({ anchor: 'doc', kind: 'mk', strokes: loop(cols[0], slots[0], 46, 42, 21), t0: T('price', 1) - 0.05, t1: T('price', 1) + 0.3, w: 7 });
  A({ anchor: 'doc', kind: 'mk', strokes: loop(cols[1], slots[0], 46, 42, 22), t0: T('convenience', 1) + 0.05, t1: T('convenience', 1) + 0.4, w: 7 });
  A({ anchor: 'doc', kind: 'mk', strokes: loop(cols[2], slots[3], 92, 46, 23, { turns: 1.08 }), t0: T('for', 1) - 0.04, t1: T('last', 1) + 0.22, w: 7 });
  A({ anchor: 'doc', kind: 'txt', text: 'tied for last', x: cols[2], y: 214, size: 38, rot: -0.04, align: 'center', t0: T('tied', 1), t1: TE('last', 1) });
  A({ anchor: 'doc', kind: 'hi', x0: cols[2] - 58, x1: cols[2] + 58, y: -209, h: 44, t0: T('taste', 1, 0) - 0.04, t1: T('taste', 1, 0) + 0.32, seed: 24 });

  // ---------------------------------------------------------------- C: the recipe
  P('card', K.recipeCard(), W('C', 502, 712), -0.03, { z: 5 });
  P('cardT', tapeA, [-250, -214], -0.35, { parent: 'card', z: 5.3 });
  P('chef', null, W('C', 250, 1112), 0.05, { z: 6, s: 0.85, mot: [IN(T('company', 2) - L, [-560, 360, -0.4])] });
  P('cal', K.calendarBack(), W('C', 690, 1150), 0.06, { z: 6, mot: [IN(T('spent', 2) - L, [560, 160, 0.5])] });
  const tTwo = T('two', 2), tReb = T('rebuilding', 2);
  const page = K.calendarPage();
  for (let k = 0; k < 7; k++) {
    const leave = k >= 1 ? lerp(tTwo - 0.04, tReb - 0.02, (6 - k) / 5) : 1e9;
    P('pg' + k, page, [k * 0.25, 20 - k * 0.6], (hash(k, 5) - 0.5) * 0.03, { parent: 'cal', z: 6.05 + k * 0.001, rest: 0.15, mot: [OUT(leave, [150 + hash(k, 1) * 120, -460 - hash(k, 2) * 120, 0.8 + hash(k, 3) * 0.6], 0.3)] });
  }
  A({ anchor: 'cal', kind: 'txt', text: 'two years', x: 0, y: -186, size: 46, rot: -0.07, align: 'center', t0: tTwo - 0.02, t1: TE('years', 2), z: 6.2 });
  const ingr = [['tomato', 196, -58], ['cheese', 236, 58], ['dough', 130, 128]];
  ingr.forEach(([kind, ix, iy], k) => {
    P('old' + kind, K.ingredient(kind, false, 90 + k), [ix, iy], (hash(k, 9) - 0.5) * 0.6, { parent: 'card', z: 5.4, mot: [OUT(tReb + k * 0.09, [560, -60 + k * 90, 0.9], 0.3)] });
    P('new' + kind, K.ingredient(kind, true, 95 + k), [ix, iy], (hash(k, 8) - 0.5) * 0.5, { parent: 'card', z: 5.45, mot: [IN(tReb + 0.18 + k * 0.1, [120, -620, -0.6], 0.38)] });
  });
  [-98, -58, -18].forEach((y, k) => A({ anchor: 'card', kind: 'mk', strokes: [wobLine(-300, y, -300 + 360 + hash(k, 4) * 60, y - 2, 30 + k, 1.6)], t0: tReb + k * 0.15, t1: tReb + k * 0.15 + 0.16, w: 7 }));
  A({ anchor: 'card', kind: 'hi', x0: -298, x1: -58, y: -166, h: 46, t0: T('recipe', 2) - 0.08, t1: T('recipe', 2) + 0.3, seed: 31 });

  // ---------------------------------------------------------------- D: the ads
  P('still1', K.tvStill('complaint', 43), W('D', 300, 470), -0.06, { z: 5, mot: [IN(T('ads', 3) - L, [-640, -120, -0.4])] });
  P('slipA', K.complaintSlip(501, null), W('D', 690, 520), 0.09, { z: 5, mot: [IN(T('complaints', 3) - L - 0.12, [620, -60, 0.5])] });
  P('slipB', K.complaintSlip(502, 'cardboard'), W('D', 668, 470), -0.05, { z: 5.2, mot: [IN(T('complaints', 3) - L, [640, 80, 0.6])] });
  P('slipClip', K.paperClip(), [-140, -100], 0.15, { parent: 'slipB', z: 5.3 });
  A({ anchor: 'slipB', kind: 'mk', strokes: [wobLine(-100, 36, 132, 30, 41, 1.6)], t0: T('word', 3, 0) - 0.04, t1: T('word', 3, 0) + 0.24, w: 7 });
  A({ anchor: 'slipB', kind: 'mk', strokes: [wobLine(-92, 50, 126, 46, 42, 1.4)], t0: T('word', 3, 1) - 0.04, t1: T('word', 3, 1) + 0.24, w: 6 });
  P('still2', K.tvStill('staff', 44), W('D', 318, 862), 0.05, { z: 5, mot: [IN(T('own', 3) - L, [-620, 200, -0.3])] });
  P('still3', K.tvStill('boss', 45), W('D', 656, 884), -0.05, { z: 5.5, mot: [IN(T('boss', 3) - L, [620, 120, 0.4])] });
  A({ anchor: 'still3', kind: 'mk', strokes: loop(-25, -4, 92, 98, 51, { turns: 1.08 }), t0: T('boss', 3) + 0.02, t1: T('boss', 3) + 0.4, w: 7, z: 6.4 });
  P('camera', K.filmCamera(), W('D', 520, 1150), 0.08, { z: 6, s: 0.76, mot: [IN(T('owning', 3) - L, [-200, 700, 0.4])] });
  { // viewfinder corners around the boss still on "camera"
    const c = [[-196, -164, 1, 1], [196, -164, -1, 1], [196, 164, -1, -1], [-196, 164, 1, -1]];
    const strokes = c.map(([x, y, sx, sy]) => [[x + sx * 52, y], [x, y], [x, y + sy * 52]]);
    A({ anchor: 'still3', kind: 'mk', strokes, t0: T('camera', 3) - 0.08, t1: T('camera', 3) + 0.32, w: 8, z: 6.4 });
  }

  // ---------------------------------------------------------------- E: the chart
  P('graph', K.graphSheet(), W('E', 480, 792), 0.015, { z: 5 });
  P('graphT', tapeB, [-280, -420], -0.5, { parent: 'graph', z: 5.3 });
  P('c2010', K.wordClip('early 2010', { size: 74, w: 400, h: 122, seed: 63 }), W('E', 330, 392), -0.06, { z: 7, mot: [IN(T('early', 4) - L, [-560, -300, -0.5])] });
  P('lSales', K.labelStrip('sales', { w: 190, h: 74 }), [170, -372], 0.05, { parent: 'graph', z: 6, mot: [IN(T('sales', 4) - L, [520, -80, 0.5])] });
  P('stores', K.storesStrip(), W('E', 470, 1196), -0.02, { z: 6, mot: [IN(T('stores', 4) - L, [-60, 700, 0.1])] });
  const t14a = T('more', 4) - 0.06, t14b = T('percent', 4) + 0.05;
  P('bar', K.chartBar(), [K.CHART.barX, K.CHART.base], 0, {
    parent: 'graph', z: 5.2, rest: 0.25,
    draw: (x, t, tq, H) => {
      const u = clamp((tq - t14a) / (t14b - t14a));
      if (u <= 0) return;
      const h = 430 * E.outBack(u, 1.2);
      x.save();
      x.beginPath(); x.rect(-260, -800, 520, 800 - 2); x.clip();
      H.sprite(x, 0, -h + K.CHART.barH / 2, u < 1 ? 0.5 : 0);
      x.restore();
    },
  });
  A({ anchor: 'graph', kind: 'txt', text: 'more than', x: -238, y: -86, size: 34, rot: -0.05, z: 5.3, t0: T('more', 4) - 0.02, t1: TE('than', 4) });
  A({ anchor: 'graph', kind: 'txt', text: '14%', x: -240, y: 20, size: 98, rot: -0.05, z: 5.3, t0: T('fourteen', 4) - 0.04, t1: TE('percent', 4) });
  A({ anchor: 'graph', kind: 'mk', strokes: arrow(196, 250, 196, -110, 61, { bend: 0.04, head: 36 }), t0: t14a, t1: t14b + 0.12, w: 10, z: 5.3 });

  // ---------------------------------------------------------------- F: the lesson
  P('cLesson', K.wordClip('The lesson:', { font: 'italic 900 $px KPlay', size: 80, w: 480, h: 132, seed: 64 }), W('F', 392, 398), -0.04, { z: 6, mot: [IN(T('lesson:', 5) - L, [-560, -240, -0.4])] });
  const s1 = K.lessonStrip('fix the product first.', 650, 611, ['fix the product', 'first.']);
  const s2 = K.lessonStrip('Then tell the truth about it.', 720, 612, ['tell the truth']);
  P('ls1', s1, W('F', 490, 584), 0.015, { z: 6, mot: [IN(T('fix', 5) - L, [-700, 40, -0.2])] });
  P('fresh', K.slice(false, 33), W('F', 300, 860), -0.26, { z: 6, s: 0.55, mot: [IN(T('product', 5) - L, [-420, 520, -0.6])] });
  P('tv2', K.tvStill('boss', 46), W('F', 664, 858), 0.06, { z: 6, s: 0.88, mot: [IN(T('tell', 5) - L, [600, 120, 0.4])] });
  P('ls2', s2, W('F', 490, 1112), -0.015, { z: 6, mot: [IN(T('Then', 5) - L, [700, 60, 0.2])] });
  { const [a, b] = s1.meta.ranges['fix the product']; A({ anchor: 'ls1', kind: 'hi', x0: a - 6, x1: b + 6, y: 2, h: 50, t0: T('fix', 5) + 0.02, t1: TE('product', 5), seed: 71 }); }
  { const [a, b] = s1.meta.ranges['first.']; A({ anchor: 'ls1', kind: 'mk', strokes: [wobLine(a - 4, 34, b + 4, 30, 72, 1.5)], t0: T('first.', 5) - 0.03, t1: T('first.', 5) + 0.25, w: 7 }); }
  A({ kind: 'mk', strokes: arrow(...W('F', 432, 790), ...W('F', 520, 800), 73, { bend: -0.35, head: 24 }), t0: T('Then', 5) - 0.02, t1: T('Then', 5) + 0.3, w: 8, z: 6.6 });
  { const [a, b] = s2.meta.ranges['tell the truth']; A({ anchor: 'ls2', kind: 'hi', x0: a - 6, x1: b + 6, y: 2, h: 50, t0: T('tell', 5) + 0.02, t1: TE('truth', 5), seed: 74 }); }

  // ---------------------------------------------------------------- G: the Busier beat
  P('night', K.nightSheet(), W('G', 480, 640), -0.02, { z: 3 });
  P('moon', K.moon(), W('G', 770, 372), 0, { z: 3.5, mot: [NUDGE(T('night.', 6))] });
  [[180, 360], [300, 520], [560, 340], [860, 560], [420, 430], [640, 600]].forEach(([sx, sy], k) => P('star' + k, K.star(800 + k), W('G', sx, sy), hash(k, 3), { z: 3.4, s: 0.6 + hash(k, 4) * 0.6, rest: 1.2 }));
  P('shop', K.shopFront(), W('G', 432, 836), 0.0, { z: 5, s: 0.95, mot: [IN(T('ask', 6) - L, [0, 1000, 0.05], 0.5)] });
  P('cust', null, W('G', 232, 1124), 0.04, { z: 6, s: 0.7, mot: [IN(T('customer', 6) - L, [-560, 80, -0.3])] });
  const tCalls = T('calls', 6), tAI = T('answers', 6, 1), tAns = T('every', 6), tBooks = T('books', 6), tFound = T('found,', 6);
  P('phone', K.phone(), W('G', 652, 1062), 0.1, { z: 7, s: 0.8, mot: [IN(tCalls - L, [560, 260, 0.5]), SHAKE(tCalls, tAI - 0.1, 4.5)] });
  P('pscreen', K.phoneScreen(), [0, (K.PHONE.sy + K.PHONE.sh / 2)], 0, {
    parent: 'phone', z: 7.05, rest: 0,
    alpha: (t, tq) => clamp((tq - (tAI - 0.12)) / 0.25),
    live: (x, t, tq) => { // the front desk answering: a voice wave cut from paper strips
      const on = clamp((tq - (tAns - 0.1)) / 0.2) * (1 - clamp((tq - (tBooks - 0.3)) / 0.2));
      if (on <= 0) return;
      const k = Math.floor(t * 12);
      x.fillStyle = C.ink; x.globalAlpha = on;
      for (let i = 0; i < 9; i++) { const h = 14 + 80 * Math.abs(Math.sin(i * 1.7 + k * 0.9)) * (0.5 + 0.5 * hash(i, k)); x.fillRect(-84 + i * 20, -h / 2 + 70, 11, h); }
      x.globalAlpha = 1;
    },
  });
  P('ticket', K.ticket(), [0, -30], -0.04, { parent: 'phone', z: 7.1, s: 0.86, mot: [IN(tBooks - L, [0, 520, 0.3], 0.4)] });
  A({ anchor: 'phone', kind: 'mk', strokes: (() => { const s = []; for (let k = 0; k < 3; k++) { const pts = []; for (let i = 0; i <= 12; i++) { const a = -1.15 + i / 12 * 0.9; pts.push([96 + Math.cos(a) * (60 + k * 30), -196 + Math.sin(a) * (60 + k * 30)]); } s.push(pts); } return s; })(), t0: tCalls + 0.05, t1: tCalls + 0.45, w: 8, off: tAI - 0.1 });
  A({ kind: 'txt', text: '?', x: W('G', 528, 520)[0], y: W('G', 528, 520)[1], size: 170, rot: 0.1, t0: T('hours?', 6) - 0.04, t1: T('hours?', 6) + 0.3, z: 4.5, off: tFound - 0.45 });
  A({ anchor: 'phone', kind: 'mk', strokes: loop(0, -30, 116, 62, 81, { turns: 1.08 }), t0: T('job,', 6) - 0.05, t1: T('job,', 6) + 0.32, w: 8, z: 7.3 });
  // "gets you found": a search card lands, the shop's result rises to the top on "found", a map pin drops on it
  const tGets = T('gets', 6);
  P('web', K.searchCard(), W('G', 640, 618), 0.05, { z: 8, mot: [IN(tGets - L, [520, -460, 0.45], 0.42)] });
  P('webT', tapeB, [-170, -168], -0.6, { parent: 'web', z: 8.2, mot: [IN(tGets + 0.15, [-200, -260, -0.6], 0.3)] });
  const rows = [[K.resultRow(491), -46, 76], [K.resultRow(492), 30, 76], [K.resultRow(493, true), 106, -152]];
  rows.forEach(([S, y, dy], k) => P('row' + k, S, [0, y], (hash(k, 11) - 0.5) * 0.02, { parent: 'web', z: k === 2 ? 8.12 : 8.1, rest: 0.2,
    mot: [IN(tGets + 0.05 + k * 0.06, [0, 40, 0], 0.25), { k: 'move', t: tFound - L, dur: k === 2 ? 0.42 : 0.34, to: [k === 2 ? 14 : 0, dy, 0] }] }));
  P('pin', K.mapPin(), [168, -82], 0.12, { parent: 'web', z: 8.3, mot: [IN(tFound + 0.2, [60, -420, 0.5], 0.3)] });
  P('sun', K.sun(), W('G', 250, 400), 0, { z: 3.6, mot: [IN(T('day', 6) - L, [-380, -560, -1.2])] });
  const tLock = T('busier.ca', 6);
  P('lock', K.lockCard(), W('G', 480, 770), -0.012, { z: 20, rest: 0, mot: [IN(tLock - 0.06, [0, 1250, 0.1], 0.46)] });
  P('lockT1', tapeA, [-292, -186], -0.62, { parent: 'lock', z: 20.2, rest: 0, mot: [IN(tLock + 0.42, [-260, -300, -0.8], 0.3)] });
  P('lockT2', tapeA, [292, -186], 0.6, { parent: 'lock', z: 20.2, rest: 0, mot: [IN(tLock + 0.58, [260, -300, 0.8], 0.3)] });
  A({ anchor: 'lock', kind: 'lockup', t0: tLock - 1, tH: tLock, z: 20.1 });

  // ---------------------------------------------------------------- camera path
  const keys = [];
  const K_ = (t, st, sx, sy, z, r = 0, o = {}) => { const [x, y] = W(st, sx, sy); keys.push({ t, x: x - F[0] + F[0], y, z, r, ...o }); };
  // keys are camera centres in world; sx,sy = screen point (at zoom 1) to look through
  K_(0, 'A', 480, 790, 1.0, 0);
  K_(T('cardboard', 0) + 0.2, 'A', 500, 830, 1.07, -0.006, { e: 'sine' });
  K_(b1 - 0.34, 'A', 504, 836, 1.08, -0.006, { e: 'sine' });
  K_(b1 + 0.55, 'B', 480, 790, 1.0, 0.004, { e: 'glide', dip: 0.12 });
  K_(T('first', 1) - 0.3, 'B', 480, 800, 1.01, 0.004, { e: 'sine' });
  K_(T('convenience', 1) + 0.4, 'B', 450, 820, 1.05, 0.0, { e: 'sine' });
  K_(B(2) - 0.34, 'B', 540, 860, 1.06, -0.004, { e: 'sine' });
  K_(B(2) + 0.55, 'C', 480, 790, 1.0, 0.0, { e: 'glide', dip: 0.12 });
  K_(tTwo - 0.1, 'C', 500, 850, 1.03, 0.004, { e: 'sine' });
  K_(B(3) - 0.34, 'C', 470, 800, 1.06, 0.002, { e: 'sine' });
  K_(B(3) + 0.55, 'D', 480, 690, 1.07, -0.004, { e: 'glide', dip: 0.12 });
  K_(T('own', 3) - 0.5, 'D', 490, 700, 1.08, -0.004, { e: 'sine' });
  K_(T('own', 3) + 0.25, 'D', 480, 840, 1.0, 0.003, { e: 'cubic' });
  K_(B(4) - 0.34, 'D', 500, 860, 1.03, 0.003, { e: 'sine' });
  K_(B(4) + 0.55, 'E', 480, 790, 1.0, 0.0, { e: 'glide', dip: 0.12 });
  K_(T('rose', 4), 'E', 480, 800, 1.02, 0.0, { e: 'sine' });
  K_(B(5) - 0.34, 'E', 470, 760, 1.07, -0.004, { e: 'cubic' });
  K_(B(5) + 0.55, 'F', 480, 790, 1.0, 0.003, { e: 'glide', dip: 0.12 });
  K_(B(6) - 0.34, 'F', 480, 830, 1.05, 0.0, { e: 'sine' });
  K_(B(6) + 0.55, 'G', 480, 800, 1.0, 0.0, { e: 'glide', dip: 0.12 });
  K_(T('Busier', 6) - 0.2, 'G', 470, 820, 1.02, 0.003, { e: 'sine' });
  K_(tLock - 0.15, 'G', 490, 780, 1.03, 0.0, { e: 'sine' });
  K_(tLock + 0.5, 'G', 480, 772, 1.0, 0.0, { e: 'cubic' });
  K_(tl.duration + 0.1, 'G', 480, 768, 1.035, 0.0, { e: 'sine' });

  function camera(t) {
    let i = 0;
    while (i < keys.length - 2 && t >= keys[i + 1].t) i++;
    const a = keys[i], b = keys[i + 1];
    const u = clamp((t - a.t) / (b.t - a.t));
    const k = b.e === 'sine' ? E.inOutSine(u) : b.e === 'glide' ? E.inOutQuart(u) : E.inOutCubic(u);
    let z = lerp(a.z, b.z, k);
    if (b.dip) z *= 1 - b.dip * Math.sin(Math.PI * u);
    const drift = 1 - (b.e === 'glide' ? Math.sin(Math.PI * u) : 0);
    return {
      x: lerp(a.x, b.x, k) + 5 * noise1(t * 0.45, 1) * drift,
      y: lerp(a.y, b.y, k) + 6 * noise1(t * 0.38, 4) * drift,
      z: z * (1 + 0.004 * noise1(t * 0.3, 7)),
      r: lerp(a.r, b.r, k) + 0.0025 * noise1(t * 0.33, 9),
      glide: b.e === 'glide' && u > 0 && u < 1 ? Math.sin(Math.PI * u) : 0,
    };
  }

  // figures built after fonts (sprites that need bust painting)
  byId.chef.S = K.bustPiece('chef', 851);
  byId.cust.S = K.bustPiece('phone', 852);

  props.sort((a, b) => a.z - b.z);
  return { props, byId, annos, bg, camera, F };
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
        lift = Math.max(lift, 1 - sstep(0.62, 1, u)); moving = true;
      }
    } else if (m.k === 'out') {
      if (tq >= m.t + m.dur) { vis = false; break; }
      if (tq >= m.t) {
        const u = (tq - m.t) / m.dur, k = E.inCubic(u) * 0.6 + u * 0.4;
        dx += m.to[0] * k; dy += m.to[1] * k; dr += m.to[2] * k; ds += 0.05 * u;
        lift = Math.max(lift, sstep(0, 0.35, u)); moving = true;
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
