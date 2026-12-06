// The collage: stations of evidence on one fabric-covered table, props keyed to words, annotations, camera path.
// Every time below comes from a word or beat lookup in ../timeline.json; nothing is typed in seconds.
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
  const ST = {
    A: [600, 900], B: [1760, 1640], C: [820, 2620], D: [1820, 3420], E: [900, 4300], E2: [1900, 5050],
    F: [880, 5900], F2: [880, 6640], G: [1900, 7420], H: [960, 8300], H2: [2000, 9000], H3: [960, 9760],
  };
  const W = (st, sx, sy) => [ST[st][0] + sx - F[0], ST[st][1] + sy - F[1]];

  let seedN = 1000;
  function P(id, S, pos, r = 0, o = {}) {
    const p = { id, S, x: pos[0], y: pos[1], r, s: o.s || 1, z: o.z ?? 5, parent: o.parent ? byId[o.parent] : null, seed: seedN += 7, mot: o.mot || [], draw: o.draw, live: o.live, alpha: o.alpha, rest: o.rest ?? 0.35 };
    props.push(p); byId[id] = p; return p;
  }
  const IN = (t, from, dur = 0.42) => ({ k: 'in', t, dur, from });
  const OUT = (t, to, dur = 0.34) => ({ k: 'out', t, dur, to });
  const MOVE = (t, to, dur = 0.4) => ({ k: 'move', t, dur, to });
  const NUDGE = (t) => ({ k: 'nudge', t });
  function A(o) { annos.push({ w: 9, col: C.hot, z: (o.anchor ? byId[o.anchor].z : 0) + 0.05, ...o }); }
  const BG = (S, pos, r, s = 1) => bg.push({ S, x: pos[0], y: pos[1], r, s });

  // ---------------------------------------------------------------- the table: magazine pages, tissue, swatches, pins
  const bgS = [K.magPage(501), K.magPage(502, 560, 760, '#9e1530'), K.magPage(503, 700, 900), K.stripePaper(511), K.stripePaper(512, 560, 420),
    K.patternTissue(521), K.patternTissue(522, 600, 520), K.swatch('polka', 531), K.swatch('gingham', 532), K.swatch('pinstripe', 533, 280, 220),
    K.swatch('velvet', 534), K.swatch('silk', 535, 260, 200), K.blackScrap(541), K.measuringTape(551)];
  const r0 = rng(77), scat = [];
  for (let gy = -500; gy < 10500; gy += 520) for (let gx = -600; gx < 3100; gx += 560) {
    scat.push({ S: bgS[Math.floor(r0() * bgS.length)], x: gx + r0() * 320, y: gy + r0() * 280, r: (r0() - 0.5) * 0.7, s: 0.9 + r0() * 0.25 });
  }
  scat.sort((a, b) => b.S.w * b.S.h * b.s - a.S.w * a.S.h * a.s).forEach((b) => BG(b.S, [b.x, b.y], b.r, b.s));
  // a feature sheet under every station
  const base = { A: K.magPage(561, 820, 1000), B: K.stripePaper(562, 900, 760), C: K.patternTissue(563, 900, 800), D: K.patternTissue(564, 860, 1080),
    E: K.magPage(565, 860, 1000, '#7a2a3a'), E2: K.stripePaper(566, 900, 860), F: K.magPage(567, 860, 900), F2: K.patternTissue(568, 860, 900),
    G: K.stripePaper(569, 860, 1000), H: K.magPage(570, 880, 1000), H2: K.patternTissue(571, 900, 1040), H3: K.stripePaper(572, 900, 1000) };
  Object.keys(base).forEach((k, i) => BG(base[k], W(k, 480 + (hash(i, 1) - 0.5) * 80, 800 + (hash(i, 2) - 0.5) * 80), (hash(i, 3) - 0.5) * 0.12));
  const pins = [K.pin(581), K.pin(582, '#f2f0ea'), K.pin(583, '#1c1718'), K.pin(584, '#c9a04a')];
  const r1 = rng(91);
  for (let k = 0; k < 70; k++) BG(pins[k % 4], [-200 + r1() * 2900, -200 + r1() * 10600], r1() * TAU, 0.9 + r1() * 0.3);
  const tapes = [K.washi(160, 44, 301), K.washi(130, 40, 302, 'rgba(236,224,190,0.62)', false), K.washi(150, 44, 303, 'rgba(28,23,24,0.55)', false)];

  // ---------------------------------------------------------------- A: the hook (frame 0 is finished)
  const clip = K.clippingHook();
  P('clip', clip, W('A', 474, 448), -0.03, { z: 5 });
  P('clipT1', tapes[0], [-330, -150], -0.6, { parent: 'clip', z: 5.2 });
  P('clipT2', tapes[1], [334, -146], 0.55, { parent: 'clip', z: 5.2 });
  P('door', K.restroomDoor(), W('A', 628, 968), 0.03, { z: 6, s: 0.84 });
  const tagSale = K.priceTag('sale', { w: 150, h: 186, size: 76, vert: true, str: [0, -150], seed: 42 });
  P('tagSale', tagSale, [K.DOOR.knob[0], K.DOOR.knob[1] + 150], 0.12, { parent: 'door', z: 6.3, mot: [NUDGE(T('sale', 0))] });
  P('sara0', null, W('A', 252, 1000), -0.04, { z: 6.5, s: 0.66 });
  const wd = clip.meta.word, sl = clip.meta.sale;
  A({ anchor: 'clip', kind: 'mk', strokes: loop(wd.cx, wd.cy, wd.w / 2 + 28, wd.h / 2 + 30, 7, { turns: 1.1 }), t0: -2, t1: -1, w: 10 });
  A({ anchor: 'clip', kind: 'hi', x0: sl[0] - 6, x1: sl[1] + 6, y: sl[2] + 4, h: 44, t0: T('biggest', 0) - 0.04, t1: TE('sale', 0), seed: 3 });
  A({ kind: 'mk', strokes: arrow(...W('A', 690, 600), ...W('A', 640, 760), 11, { bend: -0.35, head: 30 }), t0: T('bathroom.', 0) - 0.04, t1: T('bathroom.', 0) + 0.32, w: 9, z: 7 });
  A({ anchor: 'door', kind: 'mk', strokes: loop(K.DOOR.sign[0], K.DOOR.sign[1], 74, 74, 13, { turns: 1.05 }), t0: T('bathroom.', 0) + 0.25, t1: T('bathroom.', 0) + 0.6, w: 11 });

  // ---------------------------------------------------------------- B: seven years of fax machines, door to door
  P('cName', K.wordClip('Sara Blakely', { font: 'italic 900 $px KPlay', size: 84, w: 480, h: 130, seed: 62 }), W('B', 330, 372), -0.04, { z: 7, mot: [IN(T('Blakely', 1) - L, [-560, -260, -0.4])] });
  P('sara1', null, W('B', 212, 900), 0.03, { z: 6.5, s: 0.62, mot: [IN(T('spent', 1) - L, [-520, 260, -0.3])] });
  P('fax', K.faxMachine(), W('B', 580, 880), -0.04, { z: 6, s: 0.86, mot: [IN(T('selling', 1) - L, [620, 120, 0.4])] });
  P('faxSheet', K.faxSheet(), [K.FAX.slot[0], K.FAX.slot[1] + 60], 0.02, { parent: 'fax', z: 5.9, rest: 0.25, mot: [IN(T('fax', 1) + 0.05, [0, 170, 0], 0.6)] });
  P('doors', K.doorsStrip(), W('B', 480, 1150), 0.015, { z: 5.5, s: 0.95, mot: [IN(T('door', 1, 0) - L - 0.08, [0, 700, 0.08])] });
  A({ kind: 'txt', text: 'seven years', x: W('B', 590, 520)[0], y: W('B', 590, 520)[1], size: 50, rot: -0.06, t0: T('seven', 1) - 0.03, t1: TE('years', 1), z: 7.2 });
  { // seven tally marks, the fifth slashing the first four
    const [tx, ty] = W('B', 600, 560), strokes = [];
    for (let k = 0; k < 4; k++) strokes.push(wobLine(tx + k * 22, ty, tx + k * 22 + 3, ty + 54, 40 + k, 1.2, 8));
    strokes.push(wobLine(tx - 10, ty + 40, tx + 80, ty + 12, 45, 1.2, 8));
    for (let k = 0; k < 2; k++) strokes.push(wobLine(tx + 110 + k * 22, ty, tx + 113 + k * 22, ty + 54, 46 + k, 1.2, 8));
    A({ kind: 'mk', strokes, t0: T('seven', 1) + 0.1, t1: TE('years', 1) + 0.25, w: 7, z: 7.2 });
  }
  { const xs = K.DOORS.xs; // marker hops from door to door
    A({ anchor: 'doors', kind: 'mk', strokes: arrow(xs[0] + 20, -120, xs[1] - 20, -120, 51, { bend: 0.5, head: 22 }), t0: T('to', 1, 0) - 0.08, t1: T('to', 1, 0) + 0.25, w: 7 });
    A({ anchor: 'doors', kind: 'mk', strokes: arrow(xs[1] + 20, -120, xs[2] - 20, -120, 52, { bend: 0.5, head: 22 }), t0: T('door', 1, 1) - 0.05, t1: T('door', 1, 1) + 0.28, w: 7 });
  }

  // ---------------------------------------------------------------- C: 1998, an idea and $5,000 in savings
  P('c1998', K.wordClip('1998', { size: 130, w: 340, h: 156, seed: 63 }), W('C', 300, 392), -0.06, { z: 7, mot: [IN(T('1998,', 2) - L, [-540, -320, -0.5])] });
  const tIdea = T('idea,', 2);
  P('bulb', K.bulb(), W('C', 668, 470), 0.12, { z: 6, s: 0.92, mot: [IN(T('had', 2) - L, [460, -420, 0.6])],
    live: (x, t) => { const k = Math.floor(t * 12); const on = sstep(tIdea - 0.06, tIdea + 0.12, t) * (t < tIdea + 0.35 ? (hash(k, 7) < 0.3 ? 0.55 : 1) : 1); K.drawGlow(x, on * (0.9 + 0.1 * Math.sin(t * 5))); } });
  { const strokes = []; for (let k = 0; k < 7; k++) { const a = -Math.PI * (0.05 + 0.9 * k / 6); strokes.push([[Math.cos(a) * 120, -64 + Math.sin(a) * 120], [Math.cos(a) * 160, -64 + Math.sin(a) * 160]]); }
    A({ anchor: 'bulb', kind: 'mk', strokes, t0: tIdea - 0.02, t1: tIdea + 0.3, w: 8, col: C.gold }); }
  P('env', K.envelope(), W('C', 400, 880), -0.05, { z: 6, mot: [IN(T('and', 2) - L, [-560, 300, -0.4])] });
  const tag5 = K.priceTag('$5,000', { w: 330, h: 150, size: 108, str: [-250, -110], seed: 44 });
  P('tag5', tag5, W('C', 640, 1000), -0.08, { z: 7, mot: [IN(T('$5,000', 2) - L, [520, 260, 0.5], 0.45)] });
  P('tag5pin', pins[0], [-250, -110], 0.5, { parent: 'tag5', z: 7.1, mot: [IN(T('$5,000', 2) + 0.2, [-120, -160, 0.4], 0.25)] });
  A({ kind: 'txt', text: 'savings', x: W('C', 170, 1150)[0], y: W('C', 170, 1150)[1], size: 56, rot: -0.05, t0: T('savings.', 2) - 0.03, t1: TE('savings.', 2), z: 7.2 });
  A({ kind: 'mk', strokes: [wobLine(...W('C', 166, 1170), ...W('C', 410, 1162), 61, 1.6)], t0: TE('savings.', 2) - 0.05, t1: TE('savings.', 2) + 0.22, w: 7, z: 7.2 });

  // ---------------------------------------------------------------- D: the prototype (scissors cut the feet off)
  const H0 = K.HOSE.cut, tCut = T('cut', 3), tFeet = T('feet', 3);
  P('hose', K.hosePiece('upper'), W('D', 470, 780), -0.03, { z: 5, s: 0.88 });
  P('footR', K.hosePiece('footR'), [0, 0], 0, { parent: 'hose', z: 5.1, rest: 0.2, mot: [MOVE(tFeet + 0.3, [70, 110, 0.32], 0.4)] });
  P('footL', K.hosePiece('footL'), [0, 0], 0, { parent: 'hose', z: 5.1, rest: 0.2, mot: [MOVE(T('off', 3) + 0.3, [-80, 120, -0.36], 0.4)] });
  const bladeA = K.blade(false), bladeB = K.blade(true);
  P('scis', null, [300, H0], Math.PI, { parent: 'hose', z: 6, rest: 0.6,
    mot: [IN(tCut - 0.05, [380, -160, 0.5], 0.4), MOVE(T('off', 3) + 0.2, [-250, 0, 0], T('off', 3) + 0.2 - tCut), OUT(T('control', 3), [520, 380, 0.6], 0.4)],
    draw: (x, t, tq, H) => {
      const run = tq >= tCut - 0.1 && tq < T('off', 3) + 0.25;
      const open = run ? 0.5 + 0.5 * Math.cos(TAU * (tq - tCut) * 3) : (tq < tCut ? 1 : 0.15);
      H.spriteOf(bladeB, 0, 0, open * 0.3, 0.3);
      H.spriteOf(bladeA, 0, 0, -open * 0.3, 0.3);
    } });
  { const s = []; for (let k = -170; k < 170; k += 26) s.push([[k, H0], [k + 14, H0 + 1]]); A({ anchor: 'hose', kind: 'mk', strokes: s, t0: tCut - 0.12, t1: tCut + 0.15, w: 6 }); }
  P('cHose', K.wordClip('pantyhose', { font: 'italic 900 $px KPlay', size: 80, w: 400, h: 116, seed: 64 }), W('D', 286, 336), -0.05, { z: 7, mot: [IN(T('pantyhose.', 3) - L, [-560, -200, -0.4])] });
  A({ kind: 'txt', text: 'control top', x: W('D', 616, 470)[0], y: W('D', 616, 470)[1], size: 42, rot: -0.05, t0: T('control', 3) - 0.03, t1: TE('top', 3), z: 7.2 });
  A({ kind: 'mk', strokes: arrow(...W('D', 650, 492), ...W('D', 596, 548), 71, { bend: -0.4, head: 22 }), t0: TE('top', 3) - 0.1, t1: TE('top', 3) + 0.18, w: 7, z: 7.2 });
  const tProto = T('prototype.', 3);
  P('tagProto', K.hangTag('prototype'), W('D', 676, 860), 0.1, { z: 7, s: 0.9, mot: [IN(tProto - L, [520, 120, 0.5])] });
  P('tagProtoPin', pins[3], [-200, -70], -0.6, { parent: 'tagProto', z: 7.1, mot: [IN(tProto + 0.18, [-140, -140, -0.4], 0.25)] });
  A({ anchor: 'tagProto', kind: 'mk', strokes: loop(0, 0, 180, 78, 73, { turns: 1.08 }), t0: tProto + 0.1, t1: tProto + 0.5, w: 7 });

  // ---------------------------------------------------------------- E: a meeting with a buyer
  P('store', K.storeFacade(), W('E', 480, 560), 0.01, { z: 5, s: 0.95, mot: [IN(T('landed', 4) - L, [0, -900, 0.06], 0.5)] });
  P('cNM', K.wordClip('Neiman Marcus', { font: 'italic 700 $px KPlay', size: 64, w: 470, h: 96, seed: 65 }), W('E', 480, 420), -0.02, { z: 6, mot: [IN(T('Neiman', 4) - L, [520, -300, 0.4])] });
  P('sara2', null, W('E', 220, 1020), 0.03, { z: 6.5, s: 0.58, mot: [IN(T('landed', 4) + 0.15, [-520, 200, -0.3])] });
  P('date', K.datebook(), W('E', 480, 1020), -0.05, { z: 6.2, s: 0.86, mot: [IN(T('meeting', 4) - L, [0, 700, 0.2])] });
  A({ anchor: 'date', kind: 'mk', strokes: loop(10, 5, 120, 26, 81, { turns: 1.08 }), t0: T('meeting', 4) + 0.15, t1: T('meeting', 4) + 0.5, w: 7 });
  P('buyer', null, W('E', 742, 1010), -0.03, { z: 6.5, s: 0.6, mot: [IN(T('buyer', 4) - L, [520, 200, 0.3])] });
  A({ kind: 'txt', text: 'buyer', x: W('E', 650, 860)[0], y: W('E', 650, 860)[1], size: 46, rot: -0.07, t0: T('buyer', 4) + 0.05, t1: TE('buyer', 4) + 0.1, z: 7.2 });

  // ---------------------------------------------------------------- E2: the restroom, before and after
  const tAnd4 = T('And', 4);
  P('door2', K.restroomDoor(37), W('E2', 480, 760), -0.02, { z: 5, s: 0.84, mot: [IN(T('her', 4) - L, [0, -900, 0.08], 0.5)] });
  A({ anchor: 'door2', kind: 'mk', strokes: loop(K.DOOR.sign[0], K.DOOR.sign[1], 76, 76, 91, { turns: 1.06 }), t0: T('restroom.', 4) - 0.04, t1: T('restroom.', 4) + 0.36, w: 11 });
  const tBef = T('Before.', 4), tAft = T('After.', 4);
  P('dressB', K.dressHanger(false, 271), W('E2', 222, 740), 0.04, { z: 6, s: 0.82, mot: [IN(tBef - L, [-520, -200, -0.4])] });
  P('dressA', K.dressHanger(true, 281), W('E2', 730, 740), -0.03, { z: 6, s: 0.82, mot: [IN(tAft - L, [520, -200, 0.4])] });
  A({ kind: 'txt', text: 'Before.', x: W('E2', 222, 1040)[0], y: W('E2', 222, 1040)[1], size: 50, rot: -0.05, align: 'center', t0: tBef + 0.02, t1: TE('Before.', 4), z: 7.2 });
  A({ kind: 'txt', text: 'After.', x: W('E2', 730, 1040)[0], y: W('E2', 730, 1040)[1], size: 50, rot: -0.05, align: 'center', t0: tAft + 0.02, t1: TE('After.', 4), z: 7.2 });
  { const s = []; for (const [cx, cy, rr] of [[60, -90, 22], [-40, 40, 16], [70, 120, 13]]) { s.push([[cx - rr, cy], [cx + rr, cy]]); s.push([[cx, cy - rr], [cx, cy + rr]]); }
    A({ anchor: 'dressA', kind: 'mk', strokes: s, t0: tAft + 0.2, t1: tAft + 0.55, w: 5, col: C.gold }); }
  A({ kind: 'txt', text: 'Right there.', x: W('E2', 480, 1190)[0], y: W('E2', 480, 1190)[1], size: 56, rot: -0.04, align: 'center', t0: T('Right', 4) - 0.03, t1: TE('there.', 4), z: 7.2 });
  A({ kind: 'mk', strokes: arrow(...W('E2', 560, 1130), ...W('E2', 520, 1060), 95, { bend: 0.3, head: 22 }), t0: TE('there.', 4) - 0.1, t1: TE('there.', 4) + 0.2, w: 8, z: 7.2 });

  // ---------------------------------------------------------------- F: into the store
  P('shelf', K.shelfUnit(), W('F', 480, 650), 0.01, { z: 5, s: 0.95 });
  P('cSpanx', K.wordClip('Spanx', { font: 'italic 900 $px KPlay', size: 96, w: 330, h: 126, seed: 66 }), W('F', 290, 352), -0.06, { z: 7, mot: [IN(T('Spanx', 5) - L, [-520, -260, -0.4])] });
  P('box1', K.productBox(291), [105, 140], 0, { parent: 'shelf', z: 5.3, mot: [IN(T('went', 5) - L, [-40, -620, -0.3])] });
  P('box2', K.productBox(292), [220, 140], 0, { parent: 'shelf', z: 5.3, mot: [IN(T('store.', 5) - L, [40, -620, 0.3])] });
  A({ kind: 'mk', strokes: arrow(...W('F', 420, 420), ...W('F', 600, 690), 101, { bend: -0.3, head: 28 }), t0: T('into', 5) - 0.05, t1: T('store.', 5) + 0.1, w: 9, z: 7.2 });

  // ---------------------------------------------------------------- F2: 2012, the magazine
  P('c2012', K.wordClip('2012', { size: 130, w: 330, h: 156, seed: 67 }), W('F2', 290, 410), -0.06, { z: 7, mot: [IN(T('2012,', 5) - L, [-540, -300, -0.5])] });
  const tForbes = T('Forbes', 5);
  P('cover', K.magCover(), W('F2', 576, 780), 0.04, { z: 6, s: 0.85, mot: [IN(tForbes - L, [560, -200, 0.4], 0.46)] });
  P('cForbes', K.wordClip('Forbes', { font: '600 $px KOswald', size: 76, w: 280, h: 104, seed: 68 }), W('F2', 250, 640), -0.08, { z: 7, mot: [IN(tForbes + 0.04, [-520, 80, -0.4])] });
  P('coverT', tapes[2], [-150, -300], -0.4, { parent: 'cover', z: 6.2, mot: [IN(tForbes + 0.3, [-200, -200, -0.4], 0.3)] });
  const bill = K.textStrip(["the world's youngest", 'self made billionaire'], 700, 613, { font: 'italic 700 $px KPlay', size: 62, lh: 72, subs: ['youngest', 'billionaire'] });
  P('bill', bill, W('F2', 480, 1150), -0.015, { z: 7.5, mot: [IN(T("world's", 5) - L, [0, 700, 0.1])] });
  { const [a, b, y] = bill.meta.ranges.youngest; A({ anchor: 'bill', kind: 'hi', x0: a - 6, x1: b + 6, y: y + 2, h: 54, t0: T('youngest', 5) - 0.03, t1: TE('youngest', 5), seed: 111 }); }
  { const [a, b, y] = bill.meta.ranges.billionaire; A({ anchor: 'bill', kind: 'mk', strokes: [wobLine(a - 4, y + 34, b + 4, y + 30, 112, 1.6)], t0: T('billionaire.', 5) - 0.03, t1: TE('billionaire.', 5), w: 7 }); }

  // ---------------------------------------------------------------- G: the lesson
  const s1 = K.textStrip(['No big budget.'], 520, 621, { subs: ['big budget.'] });
  const s2 = K.textStrip(['No permission.'], 520, 622, { subs: ['permission.'] });
  P('ls1', s1, W('G', 470, 392), -0.02, { z: 6, mot: [IN(T('No', 6, 0) - L, [-640, 40, -0.2])] });
  P('ls2', s2, W('G', 500, 520), 0.02, { z: 6, mot: [IN(T('No', 6, 1) - L, [640, 40, 0.2])] });
  { const [a, b, y] = s1.meta.ranges['big budget.']; A({ anchor: 'ls1', kind: 'mk', strokes: [wobLine(a - 8, y + 2, b + 8, y - 4, 121, 1.4)], t0: T('budget.', 6) - 0.04, t1: T('budget.', 6) + 0.25, w: 9 }); }
  { const [a, b, y] = s2.meta.ranges['permission.']; A({ anchor: 'ls2', kind: 'mk', strokes: [wobLine(a - 8, y + 2, b + 8, y - 4, 122, 1.4)], t0: T('permission.', 6) - 0.04, t1: T('permission.', 6) + 0.25, w: 9 }); }
  const s3 = K.textStrip(['Just one person', 'who saw it work.'], 660, 623, { font: 'italic 700 $px KPlay', size: 70, lh: 80, subs: ['one person', 'saw it work.'] });
  P('ls3', s3, W('G', 480, 1140), -0.01, { z: 7.5, mot: [IN(T('Just', 6) - L, [0, 700, 0.1])] });
  P('buyerG', null, W('G', 250, 860), 0.03, { z: 6.5, s: 0.6, mot: [IN(T('one', 6) - L, [-520, 120, -0.3])] });
  P('dressG', K.dressHanger(true, 283), W('G', 720, 820), -0.04, { z: 6.3, s: 0.68, mot: [IN(T('Just', 6) + 0.05, [520, -120, 0.4])] });
  { const [a, b, y] = s3.meta.ranges['one person']; A({ anchor: 'ls3', kind: 'hi', x0: a - 6, x1: b + 6, y: y + 2, h: 58, t0: T('one', 6) - 0.03, t1: TE('person', 6), seed: 131 }); }
  { const [a, b, y] = s3.meta.ranges['saw it work.']; A({ anchor: 'ls3', kind: 'mk', strokes: [wobLine(a - 4, y + 38, b + 4, y + 34, 132, 1.6)], t0: T('saw', 6) - 0.03, t1: TE('work.', 6), w: 7 }); }
  A({ kind: 'mk', strokes: arrow(...W('G', 330, 760), ...W('G', 620, 760), 133, { bend: -0.25, head: 26 }), t0: T('who', 6) - 0.03, t1: T('saw', 6) + 0.2, w: 8, z: 7.2 });
  A({ anchor: 'dressG', kind: 'mk', strokes: [[[60, 150], [90, 190], [160, 90]]], t0: T('work.', 6) - 0.02, t1: T('work.', 6) + 0.25, w: 10 });

  // ---------------------------------------------------------------- H: who needs to see yours? First, they have to find you.
  const who = K.textStrip(['Who needs', 'to see yours?'], 600, 631, { font: 'italic 900 $px KPlay', size: 88, lh: 96 });
  P('who', who, W('H', 470, 430), -0.03, { z: 7, mot: [IN(T('who', 7) - L, [-600, -200, -0.3])] });
  P('shop', K.shopFront(), W('H', 470, 930), 0.0, { z: 5, s: 0.92, mot: [IN(T('see', 7) - L, [0, 900, 0.05], 0.5)] });
  const tFind = T('find', 7);
  A({ kind: 'mk', strokes: loop(...W('H', 470, 930), 300, 290, 141, { turns: 1.06 }), t0: tFind - 0.03, t1: tFind + 0.4, w: 9, z: 7.2 });
  P('pinH', K.mapPin(), W('H', 690, 690), 0.12, { z: 7.1, mot: [IN(T('you.', 7, 0) - L, [80, -520, 0.5], 0.32)] });

  // ---------------------------------------------------------------- H2: a website with your photos and services, your Google profile completed
  const tWeb = T('work:', 7);
  P('web', K.webCard(), W('H2', 480, 560), -0.02, { z: 6, s: 0.98, mot: [IN(tWeb - L, [-600, -260, -0.3], 0.45)] });
  P('webT', tapes[0], [-300, -230], -0.5, { parent: 'web', z: 6.2, mot: [IN(tWeb + 0.3, [-200, -200, -0.4], 0.3)] });
  K.WEB.tiles.forEach(([tx, ty], k) => P('photo' + k, K.photoTile(k, 660 + k * 3), [tx, ty], (hash(k, 21) - 0.5) * 0.08, { parent: 'web', z: 6.1, mot: [IN(T('photos', 7) - L + k * 0.1, [(k - 1) * 90, -380, (k - 1) * 0.3], 0.34)] }));
  K.WEB.rows.forEach((ry, k) => P('svc' + k, K.serviceRow(670 + k), [0, ry], 0, { parent: 'web', z: 6.1, rest: 0.2, mot: [IN(T('services,', 7) - L + k * 0.09, [560, 0, 0.05], 0.3)] }));
  const tG = T('Google', 7), tDone = T('completed,', 7);
  P('prof', K.profileCard(), W('H2', 500, 1010), 0.025, { z: 6.4, mot: [IN(tG - L, [600, 300, 0.3], 0.45)],
    live: (x, t) => { // the profile completion bar fills on "completed"
      const [bx, by, bw] = K.PROF.bar, u = E.inOutCubic(clamp((t - (tDone - 0.25)) / 0.5));
      x.fillStyle = C.hot; x.beginPath(); x.roundRect(bx - 140, by - 14, Math.max(28, bw * (0.35 + 0.65 * u)), 28, 14); x.fill();
    } });
  A({ anchor: 'prof', kind: 'mk', strokes: [[[210, 120], [236, 150], [282, 92]]], t0: tDone + 0.2, t1: tDone + 0.45, w: 11 });
  A({ anchor: 'prof', kind: 'hi', x0: -274, x1: 30, y: -146, h: 46, t0: tG - 0.02, t1: TE('profile', 7), seed: 151 });

  // ---------------------------------------------------------------- H3: review requests, so happy customers say it for you
  const tRev = T('review', 7), tReq = T('requests,', 7);
  P('phone', K.phone(), W('H3', 480, 690), 0.05, { z: 7, s: 1.08, mot: [IN(tRev - L, [500, 400, 0.5], 0.45)] });
  P('pscreen', K.reviewScreen(), [0, K.PHONE.sy + K.PHONE.sh / 2], 0, { parent: 'phone', z: 7.05, rest: 0, alpha: (t, tq) => clamp((tq - (tRev + 0.1)) / 0.2) });
  P('cust1', null, W('H3', 210, 1050), 0.04, { z: 6.5, s: 0.5, mot: [IN(T('so', 7) - L, [-520, 100, -0.3])] });
  P('cust2', null, W('H3', 760, 1060), -0.04, { z: 6.5, s: 0.5, mot: [IN(T('happy', 7) - L, [520, 100, 0.3])] });
  const ph = W('H3', 480, 690);
  [[250, 860, 0], [720, 870, 1]].forEach(([sx, sy, k]) => { const p = W('H3', sx, sy);
    P('req' + k, K.requestCard(690 + k), p, (k ? 0.2 : -0.2), { z: 7.3, s: 0.8, mot: [IN(tReq + 0.1 + k * 0.15, [ph[0] - p[0], ph[1] - p[1], (k ? -0.6 : 0.6)], 0.5)] }); });
  P('bub1', K.bubble(701), W('H3', 280, 880), -0.05, { z: 7.4, s: 0.82, mot: [IN(T('customers', 7) - L, [0, 160, -0.2], 0.3)] });
  P('bub2', K.bubble(702), W('H3', 700, 880), 0.05, { z: 7.4, s: 0.82, mot: [IN(T('say', 7) - L, [0, 160, 0.2], 0.3)] });
  // the lockup
  const tLock = T('busier.ca', 7);
  P('lock', K.lockCard(), W('H3', 480, 770), -0.012, { z: 20, rest: 0, mot: [IN(tLock - 0.06, [0, 1250, 0.1], 0.46)] });
  P('lockT1', tapes[1], [-292, -186], -0.62, { parent: 'lock', z: 20.2, rest: 0, mot: [IN(tLock + 0.42, [-260, -300, -0.8], 0.3)] });
  P('lockT2', tapes[1], [292, -186], 0.6, { parent: 'lock', z: 20.2, rest: 0, mot: [IN(tLock + 0.58, [260, -300, 0.8], 0.3)] });
  A({ anchor: 'lock', kind: 'lockup', t0: tLock - 1, tH: tLock, z: 20.1 });

  // ---------------------------------------------------------------- camera path
  const keys = [];
  const K_ = (t, st, sx, sy, z, r = 0, o = {}) => { const [x, y] = W(st, sx, sy); const pv = keys[keys.length - 1]; if (pv && t < pv.t + 0.2) t = pv.t + 0.2; keys.push({ t, x, y, z, r, ...o }); };
  const glide = (t0, t1, from, to, o = {}) => { K_(t0, from[0], from[1], from[2], from[3], from[4] || 0, { e: 'sine' }); K_(t1, to[0], 480, 790, 1.0, to[1] || 0, { e: 'glide', dip: o.dip ?? 0.12 }); };
  K_(0, 'A', 480, 790, 1.0, 0);
  K_(T('bathroom.', 0) + 0.15, 'A', 500, 820, 1.06, -0.006, { e: 'sine' });
  glide(B(1) - 0.1, B(1) + 0.45, ['A', 504, 826, 1.07, -0.006], ['B', 0.004]);
  K_(T('door', 1, 0) - 0.1, 'B', 480, 830, 1.03, 0.004, { e: 'sine' });
  glide(B(2) - 0.1, B(2) + 0.45, ['B', 480, 860, 1.05, 0.002], ['C', 0]);
  K_(T('savings.', 2), 'C', 470, 840, 1.05, 0.004, { e: 'sine' });
  glide(B(3) - 0.1, B(3) + 0.45, ['C', 470, 850, 1.06, 0.004], ['D', -0.004]);
  K_(tFeet, 'D', 490, 900, 1.08, -0.004, { e: 'sine' });
  K_(T('off', 3) + 0.4, 'D', 490, 900, 1.1, -0.004, { e: 'sine' });
  K_(T('pantyhose.', 3) + 0.2, 'D', 480, 780, 1.0, 0.002, { e: 'cubic' });
  glide(B(4) - 0.1, B(4) + 0.45, ['D', 490, 790, 1.04, 0.002], ['E', 0.0]);
  K_(tAnd4 - 0.2, 'E', 490, 830, 1.04, 0.003, { e: 'sine' });
  K_(tAnd4 + 0.55, 'E2', 480, 790, 1.0, -0.003, { e: 'glide', dip: 0.08 });
  K_(tBef - 0.1, 'E2', 470, 800, 1.02, -0.003, { e: 'sine' });
  K_(B(5) - 0.1, 'E2', 480, 840, 1.05, 0.0, { e: 'sine' });
  K_(B(5) + 0.45, 'F', 480, 790, 1.0, 0.003, { e: 'glide', dip: 0.12 });
  K_(T('And', 5) - 0.2, 'F', 480, 760, 1.04, 0.003, { e: 'sine' });
  K_(T('And', 5) + 0.45, 'F2', 480, 790, 1.0, 0.0, { e: 'glide', dip: 0.04 });
  glide(B(6) - 0.1, B(6) + 0.45, ['F2', 480, 830, 1.05, 0.0], ['G', 0.0]);
  K_(T('Just', 6), 'G', 480, 800, 1.02, 0.0, { e: 'sine' });
  glide(B(7) - 0.1, B(7) + 0.45, ['G', 480, 830, 1.05, 0.0], ['H', 0.0]);
  K_(T('shows', 7) - 0.5, 'H', 480, 830, 1.04, 0.003, { e: 'sine' });
  K_(tWeb - 0.1, 'H2', 480, 790, 1.0, 0.0, { e: 'glide', dip: 0.1 });
  K_(T('review', 7) - 0.5, 'H2', 480, 820, 1.04, -0.003, { e: 'sine' });
  K_(T('review', 7) + 0.25, 'H3', 480, 790, 1.0, 0.0, { e: 'glide', dip: 0.1 });
  K_(tLock - 0.15, 'H3', 480, 800, 1.03, 0.0, { e: 'sine' });
  K_(tLock + 0.5, 'H3', 480, 772, 1.0, 0.0, { e: 'cubic' });
  K_(tl.duration + 0.1, 'H3', 480, 768, 1.035, 0.0, { e: 'sine' });

  function camera(t) {
    let i = 0;
    while (i < keys.length - 2 && t >= keys[i + 1].t) i++;
    const a = keys[i], b = keys[i + 1];
    const u = clamp((t - a.t) / Math.max(1e-3, b.t - a.t));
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

  // figures (generic paper women, no likeness)
  const seller = K.figurePiece('seller', 851), buyer = K.figurePiece('buyer', 852);
  for (const id of ['sara0', 'sara1', 'sara2']) byId[id].S = seller;
  for (const id of ['buyer', 'buyerG']) byId[id].S = buyer;
  byId.cust1.S = K.figurePiece('cover', 853); byId.cust2.S = K.figurePiece('buyer', 854);

  props.sort((a, b) => a.z - b.z);
  return { props, byId, annos, bg, camera, F };
}

// ---------------------------------------------------------------- pose of a prop at time t (pieces step at 12 fps)
export function pose(p, t) {
  const tq = Math.floor(t * 12 + 1e-4) / 12;
  let dx = 0, dy = 0, dr = 0, ds = 0, lift = 0, vis = true, moving = false;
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
    } else if (m.k === 'move') {
      const t0 = m.t - m.dur;
      if (tq >= t0) {
        const u = clamp((tq - t0) / m.dur), k = E.inOutCubic(u);
        dx += m.to[0] * k; dy += m.to[1] * k; dr += m.to[2] * k;
        if (u < 1) { lift = Math.max(lift, Math.sin(Math.PI * u)); moving = true; }
      }
    } else if (m.k === 'nudge') {
      const u = (tq - m.t + 0.05) / 0.4;
      if (u > 0 && u < 1) { lift = Math.max(lift, 0.6 * Math.sin(Math.PI * u)); moving = true; dr += 0.08 * Math.sin(TAU * u); }
    }
  }
  const step = Math.floor(t * 12 + 1e-4);
  const amp = moving ? 2.2 : p.rest;
  dx += (hash(p.seed, step) - 0.5) * 2 * amp;
  dy += (hash(p.seed + 1, step) - 0.5) * 2 * amp;
  dr += (hash(p.seed + 2, step) - 0.5) * 2 * amp * (moving ? 0.003 : 0.0012);
  return { dx, dy, dr, ds, lift, vis, moving, tq };
}
