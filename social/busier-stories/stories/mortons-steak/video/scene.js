// "Steak at arrivals": the whole story is staged on one split-flap departures wall. Each beat is a stop down the wall:
// its header flips on the wall itself, paper pieces (boarding pass, map, phone, kitchen ticket, bag, luggage tags) are
// taped onto the flaps, and a paper plane carries the story from stop to stop. Every time is a word or beat lookup.
import { clamp, lerp, sstep, E, hash, noise1, TAU } from './lib.js';
import { C, CELL, loop, wobLine, arrow, drawMarker } from './paper.js';
import * as K from './props.js';

export const F = [480, 790]; // the screen point the camera looks through (centre of the app safe area)

export function buildScene(tl) {
  const T = (w, b, n = 0) => tl.t(w, b, n);
  const TE = (w, b, n = 0) => tl.e(w, b, n);
  const B = (i) => tl.beat(i).start;
  const L = 0.1; // pieces land three frames before their word

  const props = [], byId = {}, annos = [], bg = [];
  // stops down the wall (world point seen at the screen focus at zoom 1)
  const ST = { A: [540, 900], B: [600, 2900], C: [500, 5000], E: [560, 7900], G: [520, 9900], L: [560, 11800], Z: [540, 13700] };
  const W = (st, sx, sy) => [ST[st][0] + sx - F[0], ST[st][1] + sy - F[1]];

  let seedN = 1000;
  function P(id, S, pos, r = 0, o = {}) {
    const p = { id, S, x: pos[0], y: pos[1], r, s: o.s || 1, z: o.z ?? 5, parent: o.parent ? byId[o.parent] : null, seed: seedN += 7, mot: o.mot || [], draw: o.draw, live: o.live, alpha: o.alpha, rest: o.rest ?? 0.35, nocull: o.nocull };
    props.push(p); byId[id] = p; return p;
  }
  const IN = (t, from, dur = 0.42) => ({ k: 'in', t, dur, from });
  const OUT = (t, to, dur = 0.34) => ({ k: 'out', t, dur, to });
  const SHAKE = (t0, t1, amp) => ({ k: 'shake', t0, t1, amp });
  const MOVE = (t, to, dur = 0.4) => ({ k: 'move', t, dur, to });
  function A(o) { annos.push({ w: 9, col: C.hot, z: (o.anchor ? byId[o.anchor].z : 0) + 0.05, ...o }); }
  const BG = (S, pos, r, s = 1) => bg.push({ S, x: pos[0], y: pos[1], r, s });
  const AMB = C.amber; // marker on the dark wall

  // a row of flaps snapped to the wall grid; sx is the screen x of the row's left edge (rows of one stop share it)
  function ROW(id, st, sx, sy, cols, seq, o = {}) {
    const [wx, wy] = W(st, sx, sy - CELL.h / 2);
    const gx = Math.round(wx / CELL.w) * CELL.w, gy = Math.round(wy / CELL.h) * CELL.h;
    const fn = K.flapRow(cols, seq, seedN += 7, o);
    rows.push({ id, x: gx, y: gy, w: cols * CELL.w, fn });
  }
  const rows = [];
  // the flap rows are part of the wall: drawn before any paper, so pieces taped on the wall sit over them
  function wall(x, t, cam, CAM) {
    for (const r of rows) {
      if (Math.abs(r.x + r.w / 2 - cam.x) > 1400 || Math.abs(r.y - cam.y) > 1600) continue;
      x.setTransform(CAM.translate(r.x, r.y)); r.fn(x, t);
    }
  }

  // ---------------------------------------------------------------- shared wall decor
  const stubs = [K.stub(901), K.stub(902), K.stub(903), K.stub(904)];
  const stick = [K.sticker(911), K.sticker(912), K.sticker(913), K.sticker(914)];
  const tags = [K.blankTag(921), K.blankTag(922), K.blankTag(923)];
  const maps = [K.mapScrap(931), K.mapScrap(932, 380, 300)];
  const tapeA = K.tape(150, 46, 301), tapeB = K.tape(120, 40, 302), tapeC = K.tape(170, 50, 303);
  const deco = (st, list) => list.forEach(([S, sx, sy, r, s]) => BG(S, W(st, sx, sy), r, s));
  deco('A', [[stubs[0], 120, 170, -0.12], [stick[0], 930, 640, 0.3], [tags[0], 160, 1430, 0.4], [stubs[1], 820, 1440, 0.15], [stick[1], 30, 760, -0.4]]);
  deco('B', [[stick[2], 900, 190, 0.2], [stubs[0], 150, 180, -0.1], [stubs[2], 10, 1150, 0.3], [stick[3], 940, 1480, -0.2], [maps[1], 60, 2400, -0.15], [stubs[3], 930, 2350, 0.2], [tags[2], 990, 1000, 0.9]]);
  deco('C', [[stubs[1], 150, 175, 0.1], [stick[0], 950, 640, -0.2], [tags[0], 1000, 1150, -0.5], [stick[2], 20, 1100, 0.3], [stubs[0], 960, 1650, -0.1]]);
  deco('E', [[stick[1], 900, 190, 0.4], [stubs[2], 160, 175, -0.12], [tags[1], 1010, 900, 0.6], [stick[3], 60, 1440, -0.3]]);
  deco('G', [[stubs[3], 160, 175, 0.1], [stick[0], 920, 200, -0.3], [tags[2], 0, 1450, -0.4], [stubs[1], 900, 1440, 0.25]]);
  deco('L', [[stick[2], 900, 190, 0.2], [stubs[0], 10, 760, -0.2], [tags[0], 960, 1320, 0.5], [stick[1], 120, 1400, 0.3], [stubs[2], 980, 760, 0.15]]);
  deco('Z', [[stubs[3], 150, 175, -0.1], [stick[3], 920, 190, 0.3], [tags[1], 960, 1430, -0.4], [stubs[1], 120, 1430, 0.2]]);
  // between the stops (seen in the glides)
  for (let k = 0; k < 18; k++) {
    const y = 1900 + k * 690 + hash(k, 1) * 200, x = hash(k, 2) < 0.5 ? 30 + hash(k, 4) * 130 : 920 + hash(k, 4) * 130;
    const pick = [stubs, stick, tags][k % 3]; BG(pick[k % pick.length], [x, y], (hash(k, 3) - 0.5) * 1.2);
  }

  // ---------------------------------------------------------------- A: the hook (frame 0 is finished)
  ROW('rA1', 'A', 160, 330, 10, [[-10, 'STEAKHOUSE']]);
  ROW('rA2', 'A', 160, 426, 10, [[-10, 'AIRPORT']]);
  ROW('rA3', 'A', 160, 522, 10, [[T('dinner', 0) - 0.12, 'DINNER']]);
  P('tuxA', null, W('A', 420, 950), 0.0, { z: 5, s: 1.3 });
  P('bagA', K.bag(false, 741), W('A', 432, 1150), 0.03, { z: 6, s: 1.0 });
  P('handsA', K.hands(751), [0, -150], 0, { parent: 'bagA', z: 6.2, rest: 0 });
  P('phA', K.phone(682), W('A', 735, 990), 0.14, { z: 6.5, s: 0.42 });
  P('phAscr', K.phoneScreen(692), [0, (K.PHONE.sy + K.PHONE.sh / 2)], 0, { parent: 'phA', z: 6.55, rest: 0 });
  P('phAbub', K.bubble(693, 200, 120, 'card', false), [8, -60], 0, { parent: 'phA', z: 6.6, rest: 0 });
  A({ kind: 'mk', strokes: arrow(...W('A', 690, 860), ...W('A', 560, 900), 8, { bend: 0.35, head: 24 }), t0: T('met', 0) - 0.03, t1: TE('customer', 0), w: 8, col: AMB, z: 7 });
  A({ kind: 'txt', text: 'one joking tweet', x: W('A', 680, 1236)[0], y: W('A', 680, 1236)[1], size: 40, rot: -0.04, align: 'center', col: AMB, t0: T('one', 0) - 0.02, t1: TE('tweet.', 0) - 0.3, z: 7 });
  { // amber marker: underline STEAKHOUSE, ring round AIRPORT, steam over the bag on "dinner"
    const [x0, y0] = W('A', 160, 380), [x1] = W('A', 800, 380);
    A({ kind: 'mk', strokes: [wobLine(x0, y0, x1, y0 - 4, 5, 2)], t0: T('steakhouse', 0) - 0.05, t1: TE('steakhouse', 0), w: 9, col: AMB, z: 3 });
    const [cx, cy] = W('A', 390, 426);
    A({ kind: 'mk', strokes: loop(cx, cy, 270, 64, 6, { turns: 1.08 }), t0: T('airport', 0) - 0.06, t1: TE('airport', 0) + 0.1, w: 9, col: AMB, z: 3 });
    const [d0, d1] = W('A', 160, 572), [d2] = W('A', 560, 572);
    A({ kind: 'mk', strokes: [wobLine(d0, d1, d2, d1 + 3, 7, 2)], t0: T('dinner', 0) + 0.05, t1: TE('dinner', 0) + 0.25, w: 9, col: AMB, z: 3 });
  }

  // ---------------------------------------------------------------- B: August 2011, the pass, the map
  ROW('rB1', 'B', 128, 320, 11, [[T('August', 1) - 0.05, 'AUGUST'], [T('2011.', 1) - 0.05, 'AUGUST 2011']]);
  P('pass', K.boardingPass(), W('B', 476, 592), -0.035, { z: 5, mot: [IN(T('Peter', 1) - L, [-760, 120, -0.4], 0.46)] });
  P('passT', tapeB, [-300, -120], -0.7, { parent: 'pass', z: 5.2, mot: [IN(T('Peter', 1) + 0.3, [-120, -200, -0.6], 0.25)] });
  A({ anchor: 'pass', kind: 'hi', x0: -292, x1: 122, y: -50, h: 46, t0: T('Peter', 1), t1: TE('Shankman,', 1), seed: 11 });
  P('mcard', K.nameCard("Morton's steakhouse"), W('B', 500, 850), 0.03, { z: 5.5, mot: [IN(T("Morton's", 1) - L, [700, 60, 0.4])] });
  A({ kind: 'txt', text: 'a regular', x: W('B', 470, 978)[0], y: W('B', 470, 978)[1], size: 46, rot: -0.05, align: 'center', col: AMB, t0: T('regular', 1) - 0.04, t1: TE('regular', 1) + 0.25, z: 6 });
  A({ kind: 'mk', strokes: arrow(...W('B', 600, 960), ...W('B', 640, 905), 12, { bend: -0.4, head: 20 }), t0: TE('regular', 1), t1: TE('regular', 1) + 0.3, w: 7, col: AMB, z: 6 });
  // the map below; the camera tilts down to it on "flew"
  const mapPos = W('B', 480, 2100);
  P('map', K.mapSheet(), mapPos, 0.02, { z: 5 });
  P('mapT1', tapeA, [-250, -400], -0.5, { parent: 'map', z: 5.2 });
  P('mapT2', tapeC, [260, 400], 0.4, { parent: 'map', z: 5.2 });
  const [nx, ny] = K.MAP.newark, [tx, ty] = K.MAP.tampa;
  P('pinN', K.pin(641), [nx, ny - 40], 0, { parent: 'map', z: 5.6, mot: [IN(T('Newark', 1) - L, [0, -260, 0], 0.3)] });
  P('pinT', K.pin(642), [tx, ty - 40], 0, { parent: 'map', z: 5.6, mot: [IN(T('Tampa', 1) - L, [0, -260, 0], 0.3)] });
  P('chipN', K.labelChip('Newark', { w: 190, seed: 651 }), [nx - 150, ny - 50], -0.05, { parent: 'map', z: 5.5, mot: [IN(T('Newark', 1) - 0.02, [-300, 0, -0.3], 0.3)] });
  P('chipT', K.labelChip('Tampa', { w: 170, seed: 652 }), [tx - 150, ty + 10], 0.04, { parent: 'map', z: 5.5, mot: [IN(T('Tampa', 1) - 0.02, [-300, 0, 0.3], 0.3)] });
  const tOut0 = T('Newark', 1) + 0.05, tOut1 = TE('Tampa', 1) + 0.1;
  const tBk0 = Math.max(tOut1 + 0.05, T('and', 1)), tBk1 = TE('back', 1) + 0.55;
  const qb = (a, c, b, u) => [(1 - u) * (1 - u) * a[0] + 2 * (1 - u) * u * c[0] + u * u * b[0], (1 - u) * (1 - u) * a[1] + 2 * (1 - u) * u * c[1] + u * u * b[1]];
  const N = [nx, ny - 20], Tp = [tx, ty - 20], cOut = [330, -40], cBk = [-170, -10];
  const planeS = K.paperPlane(661);
  P('flight', planeS, [0, 0], 0, {
    parent: 'map', z: 5.8, rest: 0,
    draw: (x, t, tq, H) => {
      const uo = E.inOutCubic(clamp((t - tOut0) / (tOut1 - tOut0))), ub = E.inOutCubic(clamp((t - tBk0) / (tBk1 - tBk0)));
      if (t < tOut0 - 0.2) return;
      x.setTransform(H.M);
      const dash = (a, c, b, u, col) => {
        if (u <= 0) return;
        const pts = []; for (let i = 0; i <= 40; i++) pts.push(qb(a, c, b, u * i / 40));
        x.save(); x.setLineDash([16, 12]); x.strokeStyle = col; x.lineWidth = 6; x.lineCap = 'round';
        x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(...p) : x.moveTo(...p)); x.stroke(); x.restore();
      };
      dash(N, cOut, Tp, uo, C.hot); dash(Tp, cBk, N, ub, C.ink);
      let pos, d;
      if (t < tBk0) { const u = Math.max(uo, 0.001); pos = qb(N, cOut, Tp, u); d = qb(N, cOut, Tp, Math.min(1, u + 0.02)); if (u > 0.98) { const p0 = qb(N, cOut, Tp, 0.97); d = [pos[0] + (pos[0] - p0[0]), pos[1] + (pos[1] - p0[1])]; } }
      else { const u = Math.max(ub, 0.001); pos = qb(Tp, cBk, N, u); d = qb(Tp, cBk, N, Math.min(1, u + 0.02)); if (u > 0.98) { const p0 = qb(Tp, cBk, N, 0.97); d = [pos[0] + (pos[0] - p0[0]), pos[1] + (pos[1] - p0[1])]; } }
      const rot = Math.atan2(d[1] - pos[1], d[0] - pos[0]);
      const moving = (t > tOut0 && t < tOut1) || (t > tBk0 && t < tBk1);
      H.sprite(x, pos[0], pos[1], moving ? 0.8 : 0.3, rot, 0.62);
    },
  });
  P('clock', K.clockFace(671), [210, 230], 0.05, { parent: 'map', z: 5.9, s: 0.85, mot: [IN(T('back', 1) - L, [300, 200, 0.6], 0.36)] });
  P('hand', null, [210, 230], 0, {
    parent: 'map', z: 5.95, rest: 0,
    draw: (x, t) => {
      if (t < T('back', 1) - L) return;
      const u = E.inOutCubic(clamp((t - T('in', 1)) / (TE('day.', 1) - T('in', 1))));
      const a = -Math.PI / 2 + u * TAU;
      x.save(); x.scale(0.85, 0.85);
      x.strokeStyle = C.hot; x.lineCap = 'round'; x.lineWidth = 7; x.beginPath(); x.moveTo(0, 0); x.lineTo(Math.cos(a) * 78, Math.sin(a) * 78); x.stroke();
      x.strokeStyle = C.ink; x.lineWidth = 9; x.beginPath(); x.moveTo(0, 0); x.lineTo(0, -48); x.stroke();
      x.fillStyle = C.ink; x.beginPath(); x.arc(0, 0, 9, 0, TAU); x.fill();
      x.restore();
    },
  });
  A({ anchor: 'map', kind: 'txt', text: 'one day', x: 210, y: 112, size: 44, rot: -0.05, align: 'center', col: C.hot, t0: T('one', 1) - 0.02, t1: TE('day.', 1), z: 6 });

  // ---------------------------------------------------------------- C: the message goes out, then the kitchen reads it
  ROW('rC1', 'C', 128, 320, 11, [[T('flying', 2) - 0.05, 'FLYING HOME']]);
  P('ph', K.phone(681), W('C', 480, 812), -0.03, { z: 5, s: 0.92, mot: [IN(T('joked', 2) - L - 0.15, [0, 1100, 0.1], 0.5)] });
  P('phScr', K.phoneScreen(691), [0, (K.PHONE.sy + K.PHONE.sh / 2)], 0, { parent: 'ph', z: 5.05, rest: 0 });
  const tC0 = T('Could', 2), tChip = [T("Morton's", 2), T('Newark', 2), T('porterhouse?', 2)];
  const tSend = TE('porterhouse?', 2) - 0.25;
  P('msg', null, [0, 0], 0, {
    parent: 'ph', z: 5.1, rest: 0,
    draw: (x, t) => {
      const u = clamp((t - (tC0 - 0.05)) / (tChip[2] + 0.2 - tC0));
      const chips = [
        { text: "Morton's", pre: 34, post: 60, a: clamp((t - tChip[0] + 0.03) / 0.15) },
        { text: 'Newark', pre: 70, post: 40, a: clamp((t - tChip[1] + 0.03) / 0.15) },
        { text: 'porterhouse?', pre: 0, a: clamp((t - tChip[2] + 0.03) / 0.15) },
        { text: '', pre: 120, a: 0 },
      ];
      x.save(); x.scale(1, 1);
      K.drawMessage(x, u, chips, { w: 222, x0: -112, y0: -150 });
      x.restore();
    },
  });
  A({ kind: 'txt', text: 'joked on Twitter', x: W('C', 480, 1196)[0], y: W('C', 480, 1196)[1], size: 50, rot: -0.04, align: 'center', col: AMB, t0: T('joked', 2) - 0.02, t1: TE('Twitter.', 2) - 0.1, z: 6, off: T("Morton's", 3) - 0.3 });
  A({ anchor: 'ph', kind: 'mk', strokes: loop(-6, -100, 150, 150, 31, { turns: 1.06 }), t0: tChip[2] - 0.02, t1: TE('porterhouse?', 2) - 0.3, w: 8, col: AMB, z: 5.3 });
  // the kitchen, one wall height below
  const KY = 1150;
  ROW('rC2', 'C', 192, 320 + KY, 9, [[T("Morton's", 3) - 0.08, "MORTON'S"]]);
  P('tiles', K.tileWall(), W('C', 480, 840 + KY), 0.01, { z: 3 });
  P('rail', K.ticketRail(), W('C', 480, 560 + KY), 0, { z: 3.5, rest: 0.1 });
  P('chef', null, W('C', 250, 1012 + KY), 0.04, { z: 4.5, s: 0.9, mot: [IN(T("Morton's", 3) - L + 0.05, [-560, 200, -0.3], 0.4)] });
  P('kt', K.kitchenTicket(), W('C', 590, 800 + KY), 0.04, { z: 5, mot: [IN(T("Morton's", 3) - 0.04, [-40, -340, -0.4], 0.26)] });
  P('ktClip', K.railClip(), [0, -206], 0, { parent: 'kt', z: 5.1, rest: 0 });
  A({ anchor: 'kt', kind: 'mk', strokes: loop(-4, 0, 180, 250, 33, { turns: 1.08 }), t0: T('saw', 3) - 0.05, t1: TE('saw', 3) - 0.1, w: 9, col: C.hot, z: 5.3 });
  A({ kind: 'txt', text: 'saw it', x: W('C', 250, 690 + KY)[0], y: W('C', 250, 690 + KY)[1], size: 58, rot: -0.08, align: 'center', col: C.hot, t0: T('saw', 3), t1: TE('it.', 3) + 0.1, z: 6 });
  // the message flies out of the phone as a paper plane and drops onto the rail as the kitchen ticket
  const fly0 = tSend, fly1 = T("Morton's", 3) - 0.04;
  const pA = W('C', 470, 640), pB = W('C', 590, 600 + KY);
  P('send', planeS, [0, 0], 0, {
    z: 8, rest: 0, nocull: true,
    draw: (x, t, tq, H) => {
      if (t < fly0 || t > fly1) return;
      const u = E.inOutCubic(clamp((t - fly0) / (fly1 - fly0)));
      const c = [pA[0] + 360, (pA[1] + pB[1]) / 2];
      const pos = qb(pA, c, pB, u), d = qb(pA, c, pB, Math.min(1, u + 0.03));
      H.sprite(x, pos[0], pos[1], 0.9, Math.atan2(d[1] - pos[1], d[0] - pos[0]), 0.7);
    },
  });

  // ---------------------------------------------------------------- E: arrivals
  ROW('rE1', 'E', 192, 320, 7, [[T('When', 4) - 0.05, 'NEWARK']]);
  ROW('rE2', 'E', 192, 416, 7, [[T('landed,', 4) - 0.12, 'LANDED']]);
  P('runway', K.road(1200, 80, 732), W('E', 480, 590), -0.01, { z: 3 });
  const land0 = B(4) + 0.15, land1 = TE('landed,', 4) - 0.1;
  P('landing', planeS, [0, 0], 0, {
    z: 3.5, rest: 0, nocull: true,
    draw: (x, t, tq, H) => {
      const a = W('E', 980, 230), b = W('E', 560, 560), c = W('E', 330, 566);
      let pos, rot = 0.55, lift = 0.9;
      if (t < land1) { const u = E.outCubic(clamp((t - land0) / (land1 - land0))); pos = [lerp(a[0], b[0], u), lerp(a[1], b[1], u)]; rot = Math.PI + 0.62 * (1 - u) * -1; lift = 1 - u * 0.6; }
      else { const u = E.outCubic(clamp((t - land1) / 0.6)); pos = [lerp(b[0], c[0], u), b[1] + (c[1] - b[1]) * u]; rot = Math.PI; lift = 0.2; }
      H.sprite(x, pos[0], pos[1], lift, rot, 0.62);
    },
  });
  P('road', K.road(1200, 116, 731), W('E', 480, 1236), 0.005, { z: 3 });
  const drive0 = B(4), drive1 = T('man', 4) + 0.1;
  P('car', K.car(721), [0, 0], 0, {
    z: 3.6, rest: 0, nocull: true,
    draw: (x, t, tq, H) => {
      const a = W('E', -320, 1188), b = W('E', 690, 1188);
      const u = E.outCubic(clamp((t - drive0) / (drive1 - drive0)));
      const bob = u < 1 ? Math.sin(t * 40) * 1.5 : 0;
      const px = lerp(a[0], b[0], u), py = a[1] + bob;
      H.sprite(x, px, py, 0, u < 1 ? -0.006 : 0, 0.72);
      x.setTransform(H.M.translate(px, py).scale(0.72));
      for (const wx of [-130, 130]) K.wheelSpin(x, lerp(0, 9, u), wx);
    },
  });
  P('tuxE', null, W('E', 400, 880), 0.0, { z: 5, s: 1.04, mot: [IN(T('man', 4) - L, [0, 820, 0.04], 0.5)] });
  A({ anchor: 'tuxE', kind: 'mk', strokes: loop(0, -6, 66, 40, 41, { turns: 1.1 }), t0: T('tuxedo', 4) - 0.04, t1: TE('tuxedo', 4), w: 7, col: AMB, z: 5.1 });
  A({ kind: 'txt', text: 'tuxedo', x: W('E', 690, 820)[0], y: W('E', 690, 820)[1], size: 52, rot: -0.06, align: 'center', col: AMB, t0: T('tuxedo', 4) - 0.02, t1: TE('tuxedo', 4) + 0.15, z: 6 });
  A({ kind: 'mk', strokes: arrow(...W('E', 610, 840), ...W('E', 488, 900), 42, { bend: 0.3, head: 22 }), t0: TE('tuxedo', 4), t1: TE('tuxedo', 4) + 0.3, w: 7, col: AMB, z: 6 });
  P('bagE', K.bag(true, 742), W('E', 408, 1110), 0.03, { z: 6, s: 0.74, mot: [IN(T("Morton's", 4) - L, [60, 700, 0.2], 0.42)] });
  P('handsE', K.hands(752), [0, -150], 0, { parent: 'bagE', z: 6.2, rest: 0 });
  A({ anchor: 'bagE', kind: 'hi', x0: -118, x1: 118, y: 52, h: 60, t0: T('bag.', 4) - 0.05, t1: TE('bag.', 4), seed: 43 });

  // ---------------------------------------------------------------- G: inside the bag, item by item, each with its luggage tag
  ROW('rG1', 'G', 256, 320, 7, [[T('Inside:', 5) - 0.12, 'INSIDE:']]);
  P('bagG', K.bag(true, 743, true), W('G', 480, 600), 0.0, { z: 4, s: 0.68 });
  const mouth = W('G', 480, 480);
  const item = (id, S, sx, sy, r, s, t, tagLines, tsx, tsy, tr, tw = 230, th = 84) => {
    const pos = W('G', sx, sy);
    P(id, S, pos, r, { z: 5 + sx * 0.0001 + sy * 0.0001, s, mot: [IN(t - L, [mouth[0] - pos[0], mouth[1] - pos[1], -r * 2, -0.5], 0.46)] });
    P(id + 'Tag', K.luggageTag(tagLines, { w: tw, h: th, tile: 'amber', seed: 600 + sx }), W('G', tsx, tsy), tr, { z: 6, mot: [IN(t + 0.12, [-200, 120, -0.6], 0.3)] });
  };
  item('steak', K.steak(761), 300, 868, -0.08, 0.72, T('24 ounce', 5), ['24 ounce', 'porterhouse'], 330, 1010, -0.05, 260, 112);
  item('shrimp', K.shrimp(771), 666, 846, 0.1, 0.72, T('shrimp,', 5), 'shrimp', 690, 960, 0.06);
  item('pot', K.potatoes(781), 296, 1144, 0.05, 0.7, T('potatoes', 5), 'potatoes', 330, 1240, -0.04);
  item('bread', K.bread(791), 668, 1124, -0.06, 0.72, T('bread.', 5), 'bread', 690, 1226, 0.05);

  // ---------------------------------------------------------------- L: the lesson on the board
  ROW('rL1', 'L', 128, 320, 11, [[T('lesson:', 6) - 0.32, 'THE LESSON:']]);
  const s1 = K.textStrip('every message from a customer', 700, 1101, ['every message']);
  const s2 = K.textStrip('is a chance.', 420, 1102, ['a chance.']);
  P('ls1', s1, W('L', 480, 548), -0.012, { z: 5, mot: [IN(T('every', 6) - L, [-760, 40, -0.2])] });
  P('ls2', s2, W('L', 480, 660), 0.02, { z: 5, mot: [IN(T('is', 6) - L, [700, 40, 0.2])] });
  { const [a, b] = s1.meta.ranges['every message']; A({ anchor: 'ls1', kind: 'hi', x0: a - 6, x1: b + 6, y: 2, h: 50, t0: T('every', 6), t1: TE('message', 6), seed: 51 }); }
  { const [a, b] = s2.meta.ranges['a chance.']; A({ anchor: 'ls2', kind: 'mk', strokes: [wobLine(a - 4, 32, b + 4, 28, 52, 1.5)], t0: T('a', 6, 1) - 0.03, t1: TE('chance.', 6), w: 7 }); }
  ROW('rL2', 'L', 128, 864, 11, [[T('Answer', 6) - 0.08, 'ANSWER IT']]);
  ROW('rL3', 'L', 128, 960, 11, [[T('fast.', 6) - 0.1, 'FAST.']], { spares: 1, gap: 0.02, flip: 0.06 });
  const z0 = T('fast.', 6) - 0.05, z1 = z0 + 0.55;
  P('zip', planeS, [0, 0], 0, {
    z: 7, rest: 0, nocull: true,
    draw: (x, t, tq, H) => {
      if (t < z0) return;
      const u = E.inOutCubic(clamp((t - z0) / (z1 - z0)));
      const a = W('L', -200, 1180), b = W('L', 640, 1130);
      const pos = [lerp(a[0], b[0], u), lerp(a[1], b[1], u) - Math.sin(u * Math.PI) * 40];
      x.setTransform(H.M);
      const tail = clamp(u * 1.4);
      for (let k = 0; k < 3; k++) drawMarker(x, [[[lerp(a[0], pos[0], 0.35 * tail), pos[1] - 26 + k * 26], [pos[0] - 110, pos[1] - 26 + k * 26]]], 1, { w: 6, col: AMB });
      H.sprite(x, pos[0], pos[1], 0.6, -0.08, 0.7);
    },
  });

  // ---------------------------------------------------------------- Z: the Busier beat
  // "You do not need to deliver steak." the steak, crossed. "You do need to answer every message." messages pile in.
  // "Busier is one system that answers for you:" a clean sheet. Then one visual per feature, each with its luggage tag:
  // the chat on a website, the AI receptionist on a phone, every conversation sent to the owner's tray; the board flips
  // DAY then NIGHT; the lockup card (a boarding pass) lands on busier.ca and holds.
  const tSteak = T('deliver', 7), tNeed2 = T('You', 7, 1), tBus = T('Busier', 7), tLock = T('busier.ca', 7);
  P('steakZ', K.steak(762), W('Z', 480, 760), -0.06, { z: 5, s: 1.0, mot: [IN(tSteak - L, [0, -900, 0.3], 0.42), OUT(tNeed2 + 0.05, [900, 200, 0.6], 0.36)] });
  A({ anchor: 'steakZ', kind: 'mk', strokes: [wobLine(-170, -130, 170, 130, 61, 3), wobLine(170, -130, -170, 130, 62, 3)], t0: T('steak.', 7) - 0.04, t1: T('steak.', 7) + 0.3, w: 14, col: AMB, z: 5.2, off: tNeed2 });
  const bubs = [[250, 560, -0.08, 'white', true], [700, 620, 0.06, 'card', false], [300, 820, 0.05, 'amber', true], [660, 900, -0.07, 'white', false], [260, 1080, -0.04, 'card', true], [700, 1140, 0.08, 'white', false], [480, 700, 0.03, 'amber', false]];
  const tAns0 = T('answer', 7), tMsgE = TE('message.', 7);
  bubs.forEach(([sx, sy, r, tile, left], k) => {
    const tk = lerp(tAns0 - 0.05, tMsgE - 0.15, k / (bubs.length - 1));
    const tOut = T('a', 7, 0) - 0.45 + k * 0.04;
    P('bub' + k, K.bubble(1200 + k, 240 + (k % 3) * 30, 92 + (k % 2) * 30, tile, left), W('Z', sx, sy), r, { z: 5 + k * 0.01, mot: [IN(tk, [left ? -640 : 640, 120, left ? -0.5 : 0.5], 0.36), OUT(tOut, [left ? -900 : 900, -80, left ? -0.4 : 0.4], 0.3)] });
    // answered: a tick on each message as "answers for you" is said
    const ta = lerp(T('answers', 7) - 0.05, TE('you:', 7) - 0.1, k / (bubs.length - 1));
    A({ anchor: 'bub' + k, kind: 'mk', strokes: [[[90, -4], [104, 12], [130, -26]]], t0: ta, t1: ta + 0.15, w: 9, col: C.hot, off: tOut - 0.05 });
  });
  P('sysZ', K.systemSheet(), W('Z', 480, 846), 0.008, { z: 4.5, rest: 0.2, mot: [IN(tBus + 0.05, [-60, 1300, 0.06], 0.46)] });
  const sB = K.textStrip('Busier is one system', 600, 1301, ['one system']);
  P('lsB', sB, W('Z', 480, 486), -0.01, { z: 9, mot: [IN(tBus + 0.22, [-700, 40, -0.2])] });
  { const [a, b] = sB.meta.ranges['one system']; A({ anchor: 'lsB', kind: 'hi', x0: a - 6, x1: b + 6, y: 2, h: 50, t0: T('one', 7) - 0.02, t1: TE('system', 7), seed: 63 }); }
  const sA = K.textStrip('that answers for you:', 440, 1302, ['answers for you'], { size: 40, h: 76 });
  P('lsA', sA, W('Z', 500, 578), 0.015, { z: 9, mot: [IN(T('that', 7) - L, [700, 40, 0.2])] });
  { const [a, b] = sA.meta.ranges['answers for you']; A({ anchor: 'lsA', kind: 'mk', strokes: [wobLine(a - 4, 26, b + 4, 23, 64, 1.4)], t0: T('answers', 7) - 0.03, t1: TE('you:', 7), w: 6 }); }
  // feature 1: a chat on your website
  const tChat = T('chat', 7);
  P('site', K.siteCard(), W('Z', 300, 760), -0.03, { z: 9, s: 0.8, mot: [IN(T('a', 7, 0) - L, [-640, 80, -0.4], 0.4), OUT(tLock + 0.05, [-900, 60, -0.4], 0.32)] });
  P('chat', K.chatPanel(), [124, 40], 0.02, {
    parent: 'site', z: 9.2, rest: 0.15, mot: [IN(tChat - 0.04, [0, 120, 0, 0.5], 0.28)],
    live: (x, t) => { // the chat talking: bubbles take turns, then typing dots, live to the last frame
      const k = Math.floor((t - tChat) / 0.7);
      for (let i = 0; i < 3; i++) {
        const on = clamp((t - tChat - 0.15 - i * 0.25) / 0.15); if (on <= 0) continue;
        const left = (i + Math.max(0, k)) % 2 === 0, yy = -54 + i * 42;
        x.globalAlpha = on; x.fillStyle = left ? '#ffffff' : C.amber;
        x.beginPath(); x.roundRect(left ? -80 : -30, yy, 110, 30, 12); x.fill();
        x.fillStyle = 'rgba(29,29,33,0.45)'; x.fillRect((left ? -80 : -30) + 12, yy + 12, 70, 6);
      }
      const dots = Math.floor(t * 6) % 3;
      for (let d = 0; d < 3; d++) { x.globalAlpha = clamp((t - tChat - 0.9) / 0.2) * (d === dots ? 1 : 0.4); x.fillStyle = C.ink; x.beginPath(); x.arc(-50 + d * 18, 89, 4.5, 0, TAU); x.fill(); }
      x.globalAlpha = 1;
    },
  });
  P('tagSite', K.luggageTag(['a chat on', 'your website'], { w: 260, h: 104, tile: 'amber', seed: 1311 }), W('Z', 300, 952), -0.04, { z: 9.5, mot: [IN(tChat + 0.04, [-300, 160, -0.6], 0.32), OUT(tLock + 0.08, [-900, 100, -0.5], 0.32)] });
  // feature 2: an AI receptionist on your phone
  const tAn = T('an', 7), tAI = T('AI', 7), tRec = T('receptionist', 7);
  P('phZ', K.phone(683), W('Z', 690, 770), 0.06, { z: 9, s: 0.5, mot: [IN(tAn - L, [520, 120, 0.5], 0.36), SHAKE(tAn, tRec + 0.05, 4.5)] });
  P('phZscr', K.phoneScreen(694, 'card'), [0, (K.PHONE.sy + K.PHONE.sh / 2)], 0, {
    parent: 'phZ', z: 9.05, rest: 0,
    alpha: (t) => clamp((t - (tRec - 0.05)) / 0.2),
    live: (x, t) => { // answered: a live voice wave cut from paper strips
      const on = clamp((t - tRec) / 0.2); if (on <= 0) return;
      const k = Math.floor(t * 12);
      x.globalAlpha = on; x.fillStyle = C.ink;
      for (let i = 0; i < 9; i++) { const h = 20 + 120 * Math.abs(Math.sin(i * 1.7 + k * 0.9)) * (0.5 + 0.5 * hash(i, k)); x.fillRect(-100 + i * 24, -h / 2 + 30, 14, h); }
      x.fillStyle = '#2e9e57'; x.beginPath(); x.arc(0, 170, 26, 0, TAU); x.fill();
      x.strokeStyle = C.white; x.lineWidth = 5; x.lineCap = 'round'; x.beginPath(); x.arc(0, 170, 12, 2.4, 5.4); x.stroke();
      x.globalAlpha = 1;
    },
  });
  const ringArcs = () => { const s = []; for (let k = 0; k < 3; k++) { const pts = []; for (let i = 0; i <= 12; i++) { const a = -1.15 + i / 12 * 0.9; pts.push([110 + Math.cos(a) * (70 + k * 36), -240 + Math.sin(a) * (70 + k * 36)]); } s.push(pts); } return s; };
  A({ anchor: 'phZ', kind: 'mk', strokes: ringArcs(), t0: tAn + 0.05, t1: tAn + 0.35, w: 14, col: C.hot, off: tRec - 0.05 });
  P('tagPh', K.luggageTag('AI receptionist', { w: 280, h: 90, tile: 'amber', seed: 1312 }), W('Z', 680, 952), 0.05, { z: 9.5, mot: [IN(tAI - 0.06, [300, 160, 0.6], 0.32), OUT(tLock + 0.08, [900, 100, 0.5], 0.32)] });
  // feature 3: every conversation sent to you (cards fly from the chat and the phone into the owner's tray)
  const tConv = T('conversation', 7), tSent = T('sent', 7);
  P('tray', K.inboxTray(), W('Z', 420, 1150), -0.01, { z: 9, s: 0.62, mot: [IN(T('every', 7, 1) - L, [0, 500, 0.05], 0.36)] });
  const cards = [['c1', 1321, 'chat', W('Z', 300, 760), -52, tConv - 0.05], ['c2', 1322, 'call', W('Z', 690, 770), -6, tConv + 0.25], ['c3', 1323, 'chat', W('Z', 300, 760), 40, tSent - 0.05]];
  cards.forEach(([id, sd, kind, from, oy, t], k) => {
    const pos = W('Z', 420, 1150 + oy * 0.62 - 6);
    P(id, K.convoCard(sd, kind), pos, (hash(k, 7) - 0.5) * 0.06, { z: 9.3 + k * 0.01, s: 0.62, mot: [IN(t, [from[0] - pos[0], from[1] - pos[1], 0.3, -0.3], 0.42)] });
  });
  P('tagTray', K.luggageTag(['every conversation', 'sent to you'], { w: 270, h: 112, tile: 'amber', seed: 1313 }), W('Z', 700, 1160), 0.06, { z: 9.5, mot: [IN(tSent - 0.08, [300, 160, 0.6], 0.32)] });
  // day and night on the wall
  ROW('rZ1', 'Z', 320, 320, 5, [[T('day', 7) - 0.08, 'DAY'], [T('night.', 7) - 0.12, 'NIGHT']]);
  // the lockup
  P('lock', K.lockCard(), W('Z', 480, 800), -0.01, { z: 20, rest: 0, s: 0.92, mot: [IN(tLock - 0.06, [0, 1250, 0.1], 0.46)] });
  P('lockT1', tapeA, [-320, -206], -0.62, { parent: 'lock', z: 20.2, rest: 0, mot: [IN(tLock + 0.42, [-260, -300, -0.8], 0.3)] });
  P('lockT2', tapeA, [330, -206], 0.6, { parent: 'lock', z: 20.2, rest: 0, mot: [IN(tLock + 0.58, [260, -300, 0.8], 0.3)] });
  A({ anchor: 'lock', kind: 'lockup', t0: tLock - 1, tH: tLock, z: 20.1 });

  // ---------------------------------------------------------------- camera path (keys: world point at the focus)
  const keys = [];
  const K_ = (t, st, sx, sy, z, r = 0, o = {}) => { const [x, y] = W(st, sx, sy); keys.push({ t, x, y, z, r, ...o }); };
  const b1 = B(1), b2 = B(2), b3 = B(3), b4 = B(4), b5 = B(5), b6 = B(6), b7 = B(7);
  K_(0, 'A', 470, 760, 1.1, 0);
  K_(T('dinner', 0), 'A', 470, 770, 1.14, -0.004, { e: 'sine' });
  K_(b1 - 0.34, 'A', 480, 800, 1.17, -0.006, { e: 'sine' });
  K_(b1 + 0.55, 'B', 480, 790, 1.0, 0.006, { e: 'glide', dip: 0.14 });
  K_(T('flew', 1) - 0.2, 'B', 480, 770, 1.04, 0.0, { e: 'sine' });
  K_(T('Newark', 1) + 0.1, 'B', 480, 2080, 1.0, 0.0, { e: 'glide', dip: 0.05 });
  K_(b2 - 0.34, 'B', 470, 2100, 1.05, -0.004, { e: 'sine' });
  K_(b2 + 0.55, 'C', 480, 790, 1.0, 0.005, { e: 'glide', dip: 0.14 });
  K_(tChip[0], 'C', 480, 800, 1.04, 0.0, { e: 'sine' });
  K_(tSend, 'C', 480, 780, 1.08, -0.003, { e: 'sine' });
  K_(b3 + 0.4, 'C', 480, 800 + KY, 1.0, 0.0, { e: 'glide', dip: 0.06 });
  K_(b4 - 0.3, 'C', 470, 790 + KY, 1.04, 0.003, { e: 'sine' });
  K_(b4 + 0.55, 'E', 480, 790, 1.0, -0.005, { e: 'glide', dip: 0.14 });
  K_(T('tuxedo', 4), 'E', 470, 800, 1.03, 0.0, { e: 'sine' });
  K_(b5 - 0.34, 'E', 450, 900, 1.08, 0.0, { e: 'sine' });
  K_(b5 + 0.55, 'G', 480, 790, 1.0, 0.004, { e: 'glide', dip: 0.14 });
  K_(T('shrimp,', 5), 'G', 480, 820, 1.02, 0.0, { e: 'sine' });
  K_(b6 - 0.34, 'G', 480, 860, 1.04, -0.003, { e: 'sine' });
  K_(b6 + 0.55, 'L', 480, 790, 1.0, 0.0, { e: 'glide', dip: 0.14 });
  K_(T('Answer', 6), 'L', 480, 760, 1.04, 0.0, { e: 'sine' });
  K_(b7 - 0.34, 'L', 480, 820, 1.06, 0.003, { e: 'sine' });
  K_(b7 + 0.55, 'Z', 480, 790, 1.0, 0.0, { e: 'glide', dip: 0.14 });
  K_(tBus, 'Z', 480, 800, 1.04, 0.002, { e: 'sine' });
  K_(tBus + 0.6, 'Z', 480, 800, 1.0, 0.0, { e: 'cubic' });
  K_(TE('night.', 7), 'Z', 480, 780, 1.02, 0.0, { e: 'sine' });
  K_(tLock + 0.5, 'Z', 480, 790, 1.0, 0.0, { e: 'cubic' });
  K_(tl.duration + 0.1, 'Z', 480, 786, 1.035, 0.0, { e: 'sine' });
  for (let i = 1; i < keys.length; i++) if (keys[i].t <= keys[i - 1].t) keys[i].t = keys[i - 1].t + 0.02; // monotonic after a re-voice

  function camera(t) {
    let i = 0;
    while (i < keys.length - 2 && t >= keys[i + 1].t) i++;
    const a = keys[i], b = keys[i + 1];
    const u = clamp((t - a.t) / (b.t - a.t));
    const k = b.e === 'sine' ? E.inOutSine(u) : b.e === 'glide' ? E.inOutQuart(u) : E.inOutCubic(u);
    let z = lerp(a.z, b.z, k);
    if (b.dip) z *= 1 - b.dip * Math.sin(Math.PI * u);
    const drift = 1 - (b.e === 'glide' ? Math.sin(Math.PI * u) : 0);
    // a falling flap: glides roll a touch, like a board card dropping
    const roll = b.e === 'glide' ? 0.025 * Math.sin(Math.PI * u) * (i % 2 ? 1 : -1) : 0;
    return {
      x: lerp(a.x, b.x, k) + 5 * noise1(t * 0.45, 1) * drift,
      y: lerp(a.y, b.y, k) + 6 * noise1(t * 0.38, 4) * drift,
      z: z * (1 + 0.004 * noise1(t * 0.3, 7)),
      r: lerp(a.r, b.r, k) + roll + 0.0025 * noise1(t * 0.33, 9),
      glide: b.e === 'glide' && u > 0 && u < 1 ? Math.sin(Math.PI * u) : 0,
    };
  }

  // figures (bust sprites)
  const tux = K.bustPiece('tux', 851);
  byId.tuxA.S = tux; byId.tuxE.S = tux;
  byId.chef.S = K.bustPiece('chef', 852);

  props.sort((a, b) => a.z - b.z);
  return { props, byId, annos, bg, camera, F, wall };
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
    }
  }
  const step = Math.floor(t * 12 + 1e-4);
  const amp = (moving ? 2.2 : p.rest) + extra;
  dx += (hash(p.seed, step) - 0.5) * 2 * amp;
  dy += (hash(p.seed + 1, step) - 0.5) * 2 * amp;
  dr += (hash(p.seed + 2, step) - 0.5) * 2 * amp * (moving ? 0.003 : 0.0012) + (extra ? (hash(p.seed + 3, step) - 0.5) * 0.06 : 0);
  return { dx, dy, dr, ds, lift, vis, moving, tq };
}
