// "Fifty names, no numbers": the phone book story as a paper collage. One page on a desk becomes a growing book;
// from then on the film turns its pages (flips) and dives through doorways and screens. Every time is a word lookup.
import { clamp, lerp, sstep, E, hash, noise1 } from './lib.js';
import { C, loop, wobLine, arrow } from './paper.js';
import * as K from './props.js';

export const F = [480, 790]; // the screen point the camera looks through (centre of the app safe area)

export function buildScene(tl) {
  const T = (w, b, n = 0) => tl.t(w, b, n);
  const TE = (w, b, n = 0) => tl.e(w, b, n);
  const B = (i) => tl.beat(i).start;
  const L = 0.1; // pieces land three frames before their word

  const props = [], byId = {}, annos = [], bg = [];
  const ST = { A: [600, 900], C: [4400, 900], D: [8200, 900], E: [600, 4600], F: [4400, 4600] };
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
  function A(o) { annos.push({ w: 8, col: C.pen, z: (o.anchor ? byId[o.anchor].z : 0) + 0.05, ...o }); }
  const BG = (S, pos, r, s = 1) => bg.push({ S, x: pos[0], y: pos[1], r, s });
  const tape = [K.tape(150, 46, 301), K.tape(120, 40, 302), K.tape(170, 50, 303)];
  // a full frame page of the book (no shadow: it is the paper under everything)
  const pageProp = (id, pg, st, z = 1, ext = 0) => P(id, null, W(st, -10 - ext + pg.w / 2, 790), 0, { z, rest: 0, draw: (x) => { x.drawImage(pg.img, -pg.w / 2, -pg.h / 2, pg.w, pg.h); } });

  // ================================================================ A: one page on the desk (beats 0 and 1)
  BG(K.oldScrap(401), W('A', 80, 300), -0.18); BG(K.oldScrap(402, 560, 700), W('A', 940, 1240), 0.14);
  BG(K.oldScrap(403, 500, 620), W('A', 900, 210), 0.22); BG(K.pen(), W('A', 840, 1500), -0.5); BG(tape[2], W('A', 60, 520), 1.2);
  BG(K.oldScrap(404, 600, 600), W('A', 120, 1560), 0.1);
  const page = K.oldPage();
  P('page', page, W('A', 480, 800), -0.012, { z: 5, mot: [NUDGE(T('printed', 1) + 0.25)] });
  P('pageT1', tape[0], [-300, -548], -0.5, { parent: 'page', z: 5.3 });
  P('pageT2', tape[1], [310, -545], 0.45, { parent: 'page', z: 5.3 });
  const b1 = B(1), b2 = B(2);
  P('hook', K.wordClip('The first phone book', { size: 84, w: 540, h: 124, seed: 61, tile: 'news' }), [0, -430], 0.02, { parent: 'page', z: 5.6, mot: [OUT(b1 + 0.05, [-200, -900, -0.5], 0.4)] });
  // a blue question mark in every empty number slot, from frame 0
  page.meta.lines.forEach(([x0, y], n) => A({ anchor: 'page', kind: 'txt', text: '?', x: x0 + 310, y: y + 11, size: 30, rot: (hash(n, 3) - 0.5) * 0.3, align: 'center', t0: -2, t1: -1, z: 5.15 }));
  // fifty names: the highlighter counts down every name
  { const t0 = T('fifty', 0) - 0.05, t1 = TE('names,', 0);
    const order = page.meta.lines.map((l, n) => ({ l, n, k: (n % 25) * 2 + Math.floor(n / 25) })).sort((a, b) => a.k - b.k);
    order.forEach(({ l: [x0, y] }, k) => { const ts = lerp(t0, t1, k / 50); A({ anchor: 'page', kind: 'hi', x0: x0 + 26, x1: x0 + 150, y: y + 1, h: 20, t0: ts, t1: ts + 0.12, seed: 100 + k, z: 5.12 }); }); }
  P('note', K.strip('fifty names', 300, 405, [], { font: '$px KMarker', size: 50, h: 92, tile: 'white', col: C.pen }), [-150, -232], -0.07, { parent: 'page', z: 5.7, mot: [IN(T('fifty', 0) - L, [-500, -160, -0.5]), OUT(b1 + 0.1, [-700, 200, -0.6], 0.4)] });
  const sNone = K.strip('not one phone number', 540, 406, ['not one'], { size: 54, h: 100 });
  P('none', sNone, [10, 120], -0.03, { parent: 'page', z: 5.7, mot: [IN(T('not', 0) - L, [700, 80, 0.3]), OUT(b1 + 0.15, [800, 300, 0.5], 0.4)] });
  { const [a, b] = sNone.meta.ranges['not one']; A({ anchor: 'none', kind: 'mk', strokes: [wobLine(a - 4, 34, b + 4, 30, 407, 1.5)], t0: T('not', 0), t1: TE('one', 0, 0), w: 7 }); }
  A({ anchor: 'page', kind: 'mk', strokes: loop(332, 85, 30, 420, 408, { turns: 1.04 }), t0: T('number.', 0) - 0.04, t1: T('number.', 0) + 0.45, w: 7, z: 5.2, off: b2 + 0.2 });

  // beat 1 props are placed in screen terms of the pulled back camera (z 0.92 on the page)
  const ZA = 0.95, SA = (sx, sy) => W('A', 480 + (sx - 480) / ZA, 800 + (sy - 790) / ZA);
  P('c1878', K.wordClip('1878', { font: '900 $px KCinzel', size: 130, w: 330, h: 150, seed: 62, tile: 'cream', aged: 0.25 }), SA(268, 352), -0.07, { z: 8, mot: [IN(T('1878', 1) - L, [-520, -340, -0.5]), OUT(b2 + 0.05, [-700, -200, -0.6], 0.36)] });
  P('wall', K.wallPhone(), SA(745, 700), 0.06, { z: 8, s: 0.78, mot: [IN(T('phone', 1) - L, [620, -60, 0.4]), SHAKE(T('company', 1), T('company', 1) + 0.3, 3), OUT(b2 + 0.1, [700, 100, 0.5], 0.36)] });
  const sNH = K.strip('New Haven, Connecticut', 600, 409, [], { size: 56, h: 100, tile: 'cream' });
  P('nh', sNH, SA(470, 1168), 0.02, { z: 8, mot: [IN(T('New', 1) - L, [-720, 40, -0.2]), OUT(b2 + 0.15, [-800, 300, -0.4], 0.36)] });
  // printed: an ink roller passes down the page
  { const t0 = T('printed', 1) - 0.12, t1 = TE('printed', 1) + 0.12;
    P('brayer', K.brayer(), [0, 0], Math.PI, { parent: 'page', z: 5.9, rest: 0, draw: (x, t, tq, H) => {
      const u = (t - t0) / (t1 - t0); if (u <= 0 || u >= 1) return;
      const k = E.inOutCubic(u), y = lerp(-760, 760, k);
      H.sprite(x, 0, -y, 0.35 + 0.4 * Math.sin(Math.PI * u)); // rotated by PI: local -y moves down the page
    } }); }
  // one page list: corner brackets round the whole page and the words in pen on the masthead
  { const c = [[-372, -532, 1, 1], [372, -532, -1, 1], [372, 532, -1, -1], [-372, 532, 1, -1]];
    A({ anchor: 'page', kind: 'mk', strokes: c.map(([x, y, sx, sy]) => [[x + sx * 70, y], [x, y], [x, y + sy * 70]]), t0: T('one', 1) - 0.06, t1: TE('page', 1), w: 9, z: 5.95, off: b2 + 0.1 });
    A({ anchor: 'page', kind: 'txt', text: 'one page list', x: 178, y: -420, size: 60, rot: -0.03, align: 'center', t0: T('one', 1), t1: TE('list', 1), z: 5.95, off: b2 + 0.1 }); }
  // fifty subscribers: a little generic cameo pops in beside every name
  { const t0 = T('fifty', 1) - 0.06, t1 = TE('subscribers.', 1) - 0.3;
    const heads = [K.headToken(431), K.headToken(432), K.headToken(433)];
    page.meta.lines.forEach(([x0, y], n) => { const k = (n % 25) * 2 + Math.floor(n / 25), ts = lerp(t0, t1, k / 50);
      P('hd' + n, heads[n % 3], [x0 + 14, y], (hash(n, 7) - 0.5) * 0.2, { parent: 'page', z: 5.4, rest: 0.1, mot: [IN(ts, [0, -14, 0.3, 0.9], 0.16)] }); }); }
  A({ anchor: 'page', kind: 'txt', text: 'fifty subscribers', x: 178, y: -364, size: 50, rot: -0.02, align: 'center', t0: T('fifty', 1), t1: TE('subscribers.', 1) - 0.2, z: 5.95, off: b2 + 0.1 });

  // ================================================================ A, beat 2: the book grows
  P('c1886', K.wordClip('1886', { font: '900 $px KCinzel', size: 130, w: 330, h: 150, seed: 63, tile: 'cream', aged: 0.25 }), SA(268, 352), 0.05, { z: 40, mot: [IN(T('1886', 2) - L, [-560, -300, 0.5]), OUT(T('Yellow', 2) - 0.05, [-700, -260, -0.5], 0.36)] });
  const base = W('A', 480, 800), DSTEP = [-1.1, -4.2], NS = 16;
  const tDrop0 = T('1886', 2) + 0.05, tDrop1 = T('Yellow', 2) - L;
  const tDrop = (k) => lerp(tDrop0, tDrop1, Math.pow(k / (NS - 1), 0.72));
  const sheets = [K.dirSheet(441), K.dirSheet(442), K.dirSheet(443)];
  const topAt = (k) => [DSTEP[0] * k, DSTEP[1] * k];
  P('stack', sheets[0], base, -0.012, { z: 20, rest: 0.15, draw: (x, t, tq, H) => {
    let n = 0; while (n < NS && tq >= tDrop(n)) n++; // sheets landed by now (the last one is the listing page prop)
    const w = K.DIR.w, h = K.DIR.h;
    if (n > 0) {
      const [tx, ty] = topAt(n);
      // shadow of the whole block on the desk
      x.fillStyle = 'rgba(8,10,20,0.16)'; for (let s = 0; s < 3; s++) { x.beginPath(); x.roundRect(-w / 2 + 6 + s * 5, -h / 2 + 10 + s * 7, w + 6, h + 6, 8); x.fill(); }
      // side faces: the stacked page edges along the bottom and the right
      const bl = [-w / 2, h / 2], br = [w / 2, h / 2], tr = [w / 2, -h / 2];
      x.fillStyle = H.pat('dirDeep');
      x.beginPath(); x.moveTo(bl[0], bl[1]); x.lineTo(br[0], br[1]); x.lineTo(tr[0], tr[1]); x.lineTo(tr[0] + tx, tr[1] + ty); x.lineTo(br[0] + tx, br[1] + ty); x.lineTo(bl[0] + tx, bl[1] + ty); x.closePath(); x.fill();
      x.lineWidth = 0.9;
      for (let k = 0; k <= n * 3; k++) { const f = k / (n * 3), ox = tx * f, oy = ty * f; x.strokeStyle = `rgba(110,70,5,${0.25 + 0.2 * hash(k, 11)})`; x.beginPath(); x.moveTo(bl[0] + ox, bl[1] + oy); x.lineTo(br[0] + ox, br[1] + oy); x.lineTo(tr[0] + ox, tr[1] + oy); x.stroke(); }
      x.strokeStyle = 'rgba(60,40,0,0.5)'; x.lineWidth = 1.6; x.beginPath(); x.moveTo(bl[0], bl[1]); x.lineTo(br[0], br[1]); x.lineTo(tr[0], tr[1]); x.stroke();
      if (n < NS) H.spr(sheets[(n - 1) % 3], new DOMMatrix().translate(tx, ty), 0, 1); // the top sheet at rest
    }
    for (let j = n + 1; j >= n; j--) { // up to two sheets in the air (the listing page falls as its own prop)
      if (j >= NS - 1) continue;
      const u = clamp((tq - (tDrop(j) - 0.28)) / 0.28);
      if (u <= 0) continue;
      const k = E.outCubic(u), [ax, ay] = topAt(j + 1), sg = j % 2 ? -1 : 1;
      H.spr(sheets[j % 3], new DOMMatrix().translate(ax - 70 * (1 - k) * sg, ay - 1050 * (1 - k)).rotate(10 * sg * (1 - k)).scale(1 + 0.08 * (1 - k)), 1 - 0.7 * u, 1);
    }
  } });
  const listPos = [base[0] + DSTEP[0] * NS, base[1] + DSTEP[1] * NS];
  const listS = K.listingPage();
  P('list', listS, listPos, -0.012, { z: 21, mot: [IN(T('Yellow', 2) - L, [-50, -1000, 0.16, 0.08], 0.3)] });
  P('gent', K.gentBust(), SA(222, 1010), 0.05, { z: 42, s: 0.6, mot: [IN(T('Reuben', 2) - L, [-560, 300, -0.4]), OUT(T('businesses', 2) - 0.1, [-700, 300, -0.4], 0.4)] });
  const sRD = K.strip('Reuben Donnelley', 470, 451, [], { size: 58, h: 100, tile: 'cream' });
  P('rd', sRD, SA(380, 1196), -0.02, { z: 43, mot: [IN(T('Donnelley', 2) - L, [-700, 60, -0.2]), OUT(T('businesses', 2), [-800, 200, -0.3], 0.4)] });
  A({ anchor: 'rd', kind: 'mk', strokes: [wobLine(-200, 40, 200, 36, 452, 1.6)], t0: T('credited', 2) - 0.03, t1: TE('credited', 2), w: 7 });
  const sYP = K.strip('the first Yellow Pages', 560, 453, [], { font: '700 $px KOswald', size: 60, h: 104, tile: 'black', col: C.yellow });
  P('yp', sYP, SA(612, 470), 0.035, { z: 44, mot: [IN(T('Pages:', 2) - L, [700, -120, 0.3])] });
  // listed by trade: the trade headings light up; with ads: three display ads stamp into their slots
  const heads = listS.meta.heads, tH = [T('listed', 2) - 0.05, T('trade,', 2) - 0.05, T('listed', 2) + 0.2, T('trade,', 2) + 0.2];
  ['Baker', 'Plumber', 'Tailor', 'Grocer'].forEach((nm, k) => { const [a, b, y] = heads[nm]; A({ anchor: 'list', kind: 'hi', x0: a - 8, x1: b + 8, y, h: 46, t0: tH[k], t1: tH[k] + 0.22, seed: 460 + k }); });
  const tAds = T('ads.', 2);
  [['loaf', 0], ['wrench', 1], ['scissors', 2]].forEach(([kind, k]) => P('ad' + k, K.adBox(kind, 470 + k * 5), K.LIST.ads[k], (hash(k, 4) - 0.5) * 0.05, { parent: 'list', z: 21.2, mot: [IN(tAds - L + k * 0.13, [0, -30, 0.06 * (k - 1), 0.55], 0.2)] }));

  // ================================================================ C: a century on every doorstep (a page of the book)
  pageProp('pgC', K.bookPage(501), 'C');
  P('cCent', K.wordClip('For a century,', { size: 80, w: 560, h: 124, seed: 64, tile: 'cream', aged: 0.18 }), W('C', 470, 342), -0.03, { z: 6, mot: [IN(T('century,', 3) - L, [-600, -200, -0.4])] });
  P('row', K.rowHouses(), W('C', 480, 650), 0.006, { z: 4 });
  P('rowT', tape[1], [-330, -210], -0.4, { parent: 'row', z: 4.2 });
  const sb = K.smallBook();
  const tB0 = T('century,', 3) + 0.1, tB1 = T('book', 3) + 0.12;
  K.ROW.doors.forEach((dx, k) => P('sb' + k, sb, [dx + (k % 2 ? 6 : -4), K.ROW.step - 17], (hash(k, 2) - 0.5) * 0.12, { parent: 'row', z: 4.3, rest: 0.1, mot: [IN(lerp(tB0, tB1, k / 3), [0, -260, 0.6 * (k % 2 ? 1 : -1)], 0.24)] }));
  P('shops', K.shopRow(false), W('C', 480, 1068), -0.008, { z: 5, mot: [IN(T('businesses', 3) - L, [0, 760, 0.04], 0.45)] });
  const tFound = T('found.', 3);
  P('shopsLit', K.shopRow(true), [0, 0], 0, { parent: 'shops', z: 5.05, rest: 0, alpha: (t) => sstep(tFound - 0.05, tFound + 0.25, t) });
  [[0, 0], [2, 1], [3, 2]].forEach(([b, s], k) => {
    const [bx, by] = W('C', 480 + K.ROW.doors[b], 650 + K.ROW.step + 10), [sx, sy] = W('C', 480 + K.SHOPS.xs[s] + (k - 1) * 20, 1068 - 170);
    A({ kind: 'mk', strokes: arrow(bx, by, sx, sy, 520 + k, { bend: 0.2 * (k - 1), head: 22 }), t0: tFound - 0.25 + k * 0.08, t1: tFound + 0.15 + k * 0.08, w: 7, z: 5.3 });
  });

  // ================================================================ D: the doorstep, the book left in its bag
  const porch = K.porch();
  P('porch', null, W('D', 480, 400), 0, { z: 1, rest: 0, draw: (x) => { x.drawImage(porch.img, -porch.w / 2, -porch.h / 2, porch.w, porch.h); } });
  const bookD = W('D', 470, 905);
  P('book', K.bigBook(), bookD, -0.04, { z: 4, s: 0.92, rest: 0.15 });
  P('cNet', K.wordClip('the internet', { font: '700 $px KOswald', size: 76, w: 440, h: 122, seed: 65, tile: 'white' }), W('D', 330, 352), -0.05, { z: 7, mot: [IN(T('internet', 4) - L, [-560, -200, -0.4])] });
  P('cMob', K.wordClip('mobile phones', { font: '700 $px KOswald', size: 76, w: 470, h: 122, seed: 66, tile: 'white' }), W('D', 590, 480), 0.04, { z: 7, mot: [IN(T('mobile', 4) - L, [600, -160, 0.4])] });
  const tPh = T('phones,', 4);
  P('handP', K.hand('phone'), W('D', 722, 690), -0.22, { z: 8, s: 0.78, mot: [IN(tPh - L, [520, 300, 0.5], 0.45)] });
  P('glowP', K.phoneGlow(), [0, -52], 0, { parent: 'handP', z: 8.05, rest: 0, alpha: (t) => sstep(tPh + 0.05, tPh + 0.3, t) * (0.9 + 0.1 * Math.sin(t * 9)) });
  const tPeo = T('people', 4), tStop = T('stopped', 4), tFor = T('for', 4);
  P('handR', K.hand('reach'), W('D', 320, 1110), 0.62, { z: 6, s: 0.8, mot: [IN(tPeo - L, [-420, 520, 0.3], 0.5), MOVE(tStop, [70, -80, 0], 0.5), MOVE(tFor + 0.35, [-150, 210, 0.1], 0.6)] });
  // the reach that stops: a dashed pen line toward the book, crossed out on "stopped"
  A({ kind: 'mk', strokes: [wobLine(...W('D', 330, 1010), ...W('D', 420, 920), 531, 1.2)], t0: tStop - 0.05, t1: tStop + 0.2, w: 7, z: 6.4, off: B(5) - 0.4 });
  A({ kind: 'mk', strokes: [wobLine(...W('D', 340, 920), ...W('D', 420, 1010), 532, 1.2)], t0: TE('stopped', 4), t1: TE('stopped', 4) + 0.2, w: 7, z: 6.4, off: B(5) - 0.4 });
  const tThe = T('the', 4, 1);
  [['#c4572a', 380, 820, 0.4], ['#d98a2a', 560, 960, -0.8], ['#9a3a1e', 640, 800, 1.6]].forEach(([col, sx, sy, r], k) => P('leaf' + k, K.leaf(541 + k, col), W('D', sx, sy), r, { z: 5, s: 1.1, rest: 0.6, mot: [IN(tThe + 0.1 + k * 0.28, [120 * (k % 2 ? 1 : -1), -700, r + 2.4], 0.6)] }));
  { const cx = W('D', 214, 760); const s = [];
    for (let k = 0; k < 4; k++) { const a = -0.1 + k * 0.5; s.push([[cx[0], cx[1]], [cx[0] + Math.cos(a) * 120, cx[1] + Math.sin(a) * 120]]); }
    for (const rr of [40, 75, 105]) { const pts = []; for (let i = 0; i <= 12; i++) { const a = -0.1 + i / 12 * 1.5; pts.push([cx[0] + Math.cos(a) * rr + (i % 3) * 2, cx[1] + Math.sin(a) * rr + 4 * Math.sin(i)]); } s.push(pts); }
    A({ kind: 'mk', strokes: s, t0: T('book.', 4) - 0.5, t1: T('book.', 4) + 0.05, w: 4, col: '#f7f2e5', z: 6.5, off: B(5) + 0.4 }); }

  // ================================================================ E: the lesson (a page of the book)
  pageProp('pgE', K.bookPage(502), 'E');
  P('cLes', K.wordClip('The lesson:', { font: 'italic 400 $px KFell', size: 92, w: 470, h: 130, seed: 67, tile: 'cream', aged: 0.15 }), W('E', 330, 345), -0.04, { z: 6, mot: [IN(T('lesson:', 5) - L, [-560, -240, -0.4])] });
  const sL1 = K.strip('customers look wherever', 640, 561, ['look wherever'], { size: 56, h: 100 });
  const sL2 = K.strip('it is easiest.', 440, 562, ['easiest.'], { size: 60, h: 104 });
  P('l1', sL1, W('E', 490, 480), 0.015, { z: 6, mot: [IN(T('customers', 5) - L, [-700, 40, -0.2])] });
  P('l2', sL2, W('E', 450, 584), -0.02, { z: 6, mot: [IN(T('it', 5) - L, [700, 60, 0.2])] });
  { const [a, b] = sL2.meta.ranges['easiest.']; A({ anchor: 'l2', kind: 'hi', x0: a - 6, x1: b + 6, y: 2, h: 56, t0: T('easiest.', 5), t1: TE('easiest.', 5) - 0.3, seed: 563 }); }
  { const [a, b] = sL1.meta.ranges['look wherever']; A({ anchor: 'l1', kind: 'mk', strokes: [wobLine(a - 4, 36, b + 4, 32, 564, 1.5)], t0: T('look', 5), t1: TE('wherever', 5), w: 6 }); }
  P('cust', K.plainBust(), W('E', 470, 1076), 0.02, { z: 7, s: 0.6, mot: [IN(T('customers', 5) + 0.12, [0, 700, 0.1])] });
  P('bookE', K.bigBook(571, false), W('E', 232, 820), -0.12, { z: 6.5, s: 0.42, mot: [IN(T('look', 5) - L, [-500, 120, -0.5]), OUT(T('Today,', 5) + 0.1, [-700, 80, -0.6], 0.4)] });
  const handE = W('E', 742, 860);
  P('handE', K.hand('phone'), handE, 0.12, { z: 6.5, s: 0.62, mot: [IN(T('wherever', 5) - L, [500, 160, 0.5])] });
  P('glowE', K.phoneGlow(), [0, -52], 0, { parent: 'handE', z: 6.55, rest: 0, alpha: (t) => sstep(T('Today,', 5) - 0.05, T('Today,', 5) + 0.2, t) });
  { // a long winding sightline to the book, a short straight one to the phone
    const [hx, hy] = W('E', 440, 930), [bx, by] = W('E', 270, 880), pts = [];
    for (let i = 0; i <= 60; i++) { const u = i / 60; pts.push([lerp(hx, bx, u) + Math.sin(u * 13) * 46 * Math.sin(Math.PI * u), lerp(hy, by, u) - Math.sin(u * 7.5) * 120 * Math.sin(Math.PI * u)]); }
    A({ kind: 'mk', strokes: [pts], t0: T('wherever', 5), t1: TE('wherever', 5) + 0.25, w: 6, z: 7.2, off: T('Today,', 5) });
    A({ kind: 'mk', strokes: arrow(...W('E', 540, 930), ...W('E', 660, 880), 566, { bend: 0.05, head: 24 }), t0: T('easiest.', 5) - 0.03, t1: T('easiest.', 5) + 0.25, w: 8, z: 7.2 });
  }
  P('cTod', K.wordClip('Today,', { size: 84, w: 300, h: 120, seed: 68, tile: 'white' }), W('E', 300, 760), -0.05, { z: 7.5, mot: [IN(T('Today,', 5) - L, [-560, 60, -0.4])] });
  A({ kind: 'mk', strokes: loop(...W('E', 744, 820), 92, 150, 567, { turns: 1.08 }), t0: T('their', 5), t1: TE('phone.', 5, 0) - 0.3, w: 8, z: 7.3 });

  // ================================================================ F: today's phone book (the Busier beat)
  pageProp('pgF', K.bookPage(503, { w: 2000 }), 'F', 1, 500);
  const tSea = T('searches', 6), tTon = T('tonight,', 6), tFind = T('find', 6), tYou = T('you?', 6), tBus = T('Busier', 6);
  P('night', K.nightSheet(), W('F', 480, 470), 0.02, { z: 2, mot: [IN(tTon - L, [0, -700, 0.05], 0.45), OUT(tBus + 0.05, [0, -900, 0.08], 0.4)] });
  P('moon1', K.moon(), [300, -130], 0, { parent: 'night', z: 2.1, s: 0.8 });
  const phPos = W('F', 480, 842);
  P('ph', K.bigPhone(), phPos, 0.0, { z: 5, s: 0.92, rest: 0.25, mot: [SHAKE(T('Then', 6) - 0.05, T('answers', 6) - 0.05, 3.5)] });
  const scrY = (y) => y; // screen local = phone local
  P('sbar', K.searchBar(), [0, scrY(-322)], 0, { parent: 'ph', z: 5.2, rest: 0, mot: [OUT(T("today's", 6) - 0.05, [-500, 0, -0.2], 0.3)] });
  P('typed', null, [0, scrY(-322)], 0, { parent: 'ph', z: 5.25, rest: 0, draw: (x, t) => { // the search typed in greeked strokes
    const u = clamp((t - tSea) / (T('tonight,', 6) - tSea + 0.3)); if (u <= 0 || t > T("today's", 6) - 0.05) return;
    x.fillStyle = 'rgba(29,26,23,0.75)'; let cx = -116; const end = lerp(-116, 140, u), r = [38, 22, 46, 30, 52];
    for (let k = 0; cx < end && k < 5; k++) { const w = Math.min(r[k], end - cx); x.fillRect(cx, -6, w, 12); cx += r[k] + 10; }
    if (Math.floor(t * 2.5) % 2 === 0 || u < 1) { x.fillStyle = C.pen; x.fillRect(Math.min(end, cx) + 4, -18, 4, 36); }
  } });
  [0, 1, 2].forEach((k) => P('res' + k, K.resultRow(581 + k), [0, scrY(-206 + k * 112)], 0, { parent: 'ph', z: 5.2, rest: 0.2, mot: [IN(tFind - L + k * 0.12, [0, 60, 0, 0.2], 0.25), OUT(tBus - 0.05 + k * 0.06, [-520, -40, -0.2], 0.3)] }));
  A({ kind: 'txt', text: '?', x: W('F', 776, 640)[0], y: W('F', 776, 640)[1], size: 210, rot: 0.12, align: 'center', t0: tYou - 0.04, t1: tYou + 0.3, z: 6, off: tBus });
  const sB1 = K.strip('Busier is one system', 600, 591, ['one system'], { font: '600 $px KOswald', size: 58, h: 96 });
  const sB2 = K.strip("for today's phone book:", 600, 592, ["today's phone book"], { font: '600 $px KOswald', size: 54, h: 92, tile: 'dir' });
  P('b1', sB1, W('F', 480, 316), -0.015, { z: 9, mot: [IN(tBus - L, [-700, -40, -0.2])] });
  P('b2', sB2, W('F', 488, 408), 0.012, { z: 9, mot: [IN(T('for', 6, 1) - L, [700, 40, 0.2])] });
  { const [a, b] = sB1.meta.ranges['one system']; A({ anchor: 'b1', kind: 'hi', x0: a - 6, x1: b + 6, y: 2, h: 52, t0: T('one', 6) - 0.02, t1: TE('system', 6), seed: 593 }); }
  { const [a, b] = sB2.meta.ranges["today's phone book"]; A({ anchor: 'b2', kind: 'mk', strokes: [wobLine(a - 4, 34, b + 4, 31, 594, 1.5)], t0: T("today's", 6), t1: TE('book:', 6), w: 6 }); }
  // the screen becomes a yellow page: a directory band drops in
  P('yband', K.strip('', 420, 595, [], { h: 90, tile: 'dir', torn: '' }), [0, scrY(-330)], 0, { parent: 'ph', z: 5.3, rest: 0, mot: [IN(T("today's", 6), [0, -80, 0, 0.1], 0.25)],
    live: (x) => { x.fillStyle = C.ink; x.fillRect(-190, -30, 380, 8); x.fillStyle = 'rgba(29,26,23,0.6)'; for (let k = 0; k < 3; k++) x.fillRect(-170 + k * 120, -6, 90, 10); x.fillRect(-170, 14, 300, 6); } });
  // the gap while "Busier is one system for today's phone book:" is said: the old book drops into the screen, "one system"
  // stamps under it, then the book shrinks into the yellow directory band on "today's phone book"
  const mini = K.bigBook(588, false), tTod = T("today's", 6), tBookE = TE('book:', 6);
  P('minibook', mini, [0, -40], 0, { parent: 'ph', z: 5.35, rest: 0.2, draw: (x, t, tq, H) => {
    const u = clamp((tq - (tBus - 0.05)) / 0.3); if (u <= 0) return;
    const v = clamp((tq - tTod) / (tBookE - tTod)), k = E.inOutCubic(v);
    if (v >= 1) return;
    const d = E.outBack(u, 0.9);
    const M = new DOMMatrix().translate(0, -700 * (1 - d) + lerp(0, -290, k)).rotate(lerp(-4, 0, k) + 12 * (1 - d)).scale(lerp(0.62, 0.12, k));
    H.spr(mini, M, Math.max(1 - u, 0.5 * Math.sin(Math.PI * v)), 1 - sstep(0.75, 1, v));
  } });
  P('onesys', K.strip('one system', 330, 596, [], { font: '700 $px KOswald', size: 60, h: 96, tile: 'dir', torn: '' }), [0, 170], -0.03, { parent: 'ph', z: 5.4, mot: [IN(T('one', 6) - L, [0, 260, 0.2, 0.4], 0.24), OUT(T('fast', 6) - 0.3, [520, 60, 0.4], 0.3)] });
  const feats = [
    ['web', 'a fast website', null, T('fast', 6), 'white'],
    ['profile', 'Google profile', null, T('Google', 6), 'white'],
    ['review', 'review requests', null, T('review', 6), 'white'],
    ['answer', 'answers', null, T('answers', 6), 'dir'],
  ];
  feats.forEach(([kind, l1, l2, t, tile], k) => P('f' + kind, K.featureCard(kind, l1, 600 + k * 7, { tile, label2: l2 }), [0, scrY(-196 + k * 150)], (k % 2 ? 0.012 : -0.012), { parent: 'ph', z: 5.5 + k * 0.01, rest: 0.2, mot: [IN(t - L, [k % 2 ? 520 : -520, 40, (k % 2 ? 0.3 : -0.3)], 0.36)] }));
  // completed: a pen tick and the word on the profile card
  const tComp = T('completed,', 6);
  A({ anchor: 'fprofile', kind: 'mk', strokes: [[[124, 40], [140, 58], [172, 22]]], t0: tComp - 0.04, t1: tComp + 0.18, w: 8, z: 5.6 });
  A({ anchor: 'fprofile', kind: 'txt', text: 'completed', x: -58, y: 46, size: 34, rot: -0.04, t0: tComp + 0.1, t1: TE('completed,', 6), z: 5.6 });
  // answers: a live voice wave on the card, to the last frame
  P('wave', null, [134, 0], 0, { parent: 'fanswer', z: 5.56, rest: 0, draw: (x, t) => {
    const on = clamp((t - T('answers', 6) + 0.05) / 0.2); if (on <= 0) return;
    const k = Math.floor(t * 12); x.fillStyle = C.ink; x.globalAlpha = on;
    for (let i = 0; i < 7; i++) { const h = 10 + 56 * Math.abs(Math.sin(i * 1.7 + k * 0.9)) * (0.5 + 0.5 * hash(i, k)); x.fillRect(-46 + i * 13, -h / 2, 8, h); }
    x.globalAlpha = 1;
  } });
  const ringArcs = (cx, cy, dir) => { const s = []; for (let k = 0; k < 3; k++) { const pts = []; for (let i = 0; i <= 12; i++) { const a = (dir > 0 ? -1.2 : Math.PI + 0.3) + i / 12 * 0.9; pts.push([cx + Math.cos(a) * (50 + k * 28), cy + Math.sin(a) * (50 + k * 28)]); } s.push(pts); } return s; };
  A({ anchor: 'ph', kind: 'mk', strokes: ringArcs(200, -400, 1), t0: T('Then', 6) - 0.02, t1: T('Then', 6) + 0.3, w: 8, z: 5.7, off: T('answers', 6) - 0.05 });
  A({ anchor: 'ph', kind: 'mk', strokes: ringArcs(-200, -400, -1), t0: T('Then', 6) + 0.06, t1: T('Then', 6) + 0.36, w: 8, z: 5.7, off: T('answers', 6) - 0.05 });
  P('booked', K.ticket(), W('F', 756, 1096), 0.1, { z: 8, s: 0.8, mot: [IN(T('books,', 6) - L, [500, 200, 0.6], 0.3)] });
  P('sun', K.sun(), W('F', 196, 600), 0, { z: 8, s: 0.62, mot: [IN(T('day', 6) - L, [-300, 260, -1.2], 0.34)] });
  P('moon2', K.moon(), W('F', 770, 600), 0, { z: 8, s: 0.72, mot: [IN(T('night.', 6) - L, [300, 260, 0.8], 0.34)] });
  const tLock = T('busier.ca', 6);
  P('lock', K.lockCard(), W('F', 480, 790), -0.012, { z: 50, rest: 0, mot: [IN(tLock - 0.06, [0, 1250, 0.1], 0.46)] });
  P('lockT1', tape[0], [-300, -190], -0.62, { parent: 'lock', z: 50.2, rest: 0, mot: [IN(tLock + 0.42, [-260, -300, -0.8], 0.3)] });
  P('lockT2', tape[0], [300, -190], 0.6, { parent: 'lock', z: 50.2, rest: 0, mot: [IN(tLock + 0.58, [260, -300, 0.8], 0.3)] });
  A({ anchor: 'lock', kind: 'lockup', t0: tLock - 1, tH: tLock, z: 50.1 });

  // ================================================================ camera path and transitions
  const keys = [];
  const K_ = (t, st, sx, sy, z, r = 0, o = {}) => { const [x, y] = W(st, sx, sy); keys.push({ t, x, y, z, r, ...o }); };
  const KW = (t, x, y, z, r = 0, o = {}) => keys.push({ t, x, y, z, r, ...o });
  const b3 = B(3), b4 = B(4), b5 = B(5), b6 = B(6);
  K_(0, 'A', 480, 700, 1.45, 0);
  K_(b1 - 0.02, 'A', 482, 690, 1.5, -0.004, { e: 'sine' });
  K_(T('1878', 1) + 0.35, 'A', 480, 800, ZA, 0.0, { e: 'cubic' });
  K_(T('printed', 1), 'A', 476, 806, 0.935, 0.003, { e: 'sine' });
  K_(b2, 'A', 486, 796, 0.94, 0.0, { e: 'sine' });
  K_(T('Yellow', 2) - 0.1, 'A', 480, 784, 0.87, -0.003, { e: 'sine' });
  KW(T('businesses', 2) + 0.35, listPos[0] - 34, listPos[1] - 40, 1.04, 0.0, { e: 'cubic' });
  KW(b3 - 0.32, listPos[0] - 38, listPos[1] - 26, 1.08, 0.004, { e: 'sine' });
  K_(b3 + 0.2, 'C', 480, 790, 1.0, 0, { e: 'cut' });
  K_(tFound, 'C', 480, 800, 1.04, 0.002, { e: 'sine' });
  K_(b4 - 0.28, 'C', 474, 800, 1.05, 0.0, { e: 'sine' });
  K_(b4 + 0.3, 'D', 480, 790, 1.0, 0, { e: 'cut' });
  K_(T('people', 4), 'D', 486, 800, 1.03, 0.003, { e: 'sine' });
  K_(b5 - 0.3, 'D', 476, 830, 1.08, -0.002, { e: 'sine' });
  K_(b5 + 0.22, 'E', 480, 790, 1.0, 0, { e: 'cut' });
  K_(T('Today,', 5), 'E', 490, 800, 1.03, 0.002, { e: 'sine' });
  K_(b6 - 0.28, 'E', 520, 806, 1.06, 0.0, { e: 'sine' });
  K_(b6 + 0.3, 'F', 480, 790, 1.0, 0, { e: 'cut' });
  K_(tBus, 'F', 480, 782, 1.02, 0.0, { e: 'sine' });
  K_(T('night.', 6), 'F', 482, 800, 1.03, 0.002, { e: 'sine' });
  K_(tLock + 0.45, 'F', 480, 798, 1.0, 0.0, { e: 'cubic' });
  K_(tl.duration + 0.1, 'F', 480, 794, 1.03, 0.0, { e: 'sine' });
  for (let i = 1; i < keys.length; i++) if (keys[i].t <= keys[i - 1].t) keys[i].t = keys[i - 1].t + 0.05; // a re-voice cannot fold the path

  function camera(t) {
    let i = 0;
    while (i < keys.length - 2 && t >= keys[i + 1].t) i++;
    const a = keys[i], b = keys[i + 1];
    const u = clamp((t - a.t) / (b.t - a.t));
    const k = b.e === 'cut' ? (u >= 1 ? 1 : 0) : b.e === 'sine' ? E.inOutSine(u) : E.inOutCubic(u);
    return {
      x: lerp(a.x, b.x, k) + 5 * noise1(t * 0.45, 1),
      y: lerp(a.y, b.y, k) + 6 * noise1(t * 0.38, 4),
      z: lerp(a.z, b.z, k) * (1 + 0.004 * noise1(t * 0.3, 7)),
      r: lerp(a.r, b.r, k) + 0.0025 * noise1(t * 0.33, 9),
      glide: 0,
    };
  }
  // transitions: page flips (the page turns over the spine at the left edge) and dives (zoom through a doorway or a screen)
  const ptE = [handE[0] + 6, handE[1] - 32];
  const trans = [
    { kind: 'flip', t0: b3 - 0.32, t1: b3 + 0.2 },
    { kind: 'dive', t0: b4 - 0.28, t1: b4 + 0.3, pa: W('C', 480 + K.ROW.doors[1], 650 + K.ROW.step - 17), pb: [bookD[0], bookD[1] - 20], m: 3.2 },
    { kind: 'flip', t0: b5 - 0.3, t1: b5 + 0.22 },
    { kind: 'dive', t0: b6 - 0.28, t1: b6 + 0.3, pa: ptE, pb: [phPos[0], phPos[1] - 11], m: 3.6 },
  ];
  // dusk falls on the doorstep while nobody reaches for the book
  const tint = (t) => 0.34 * sstep(tPeo, b5 - 0.4, t) * (1 - sstep(b5 - 0.3, b5 + 0.22, t));

  props.sort((a, b) => a.z - b.z);
  return { props, byId, annos, bg, camera, trans, tint, F };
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
