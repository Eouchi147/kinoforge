// scene.js: "The undertaker and the operator" as a 1930s rubber-hose short printed on tinted nitrate stock (9:16, 30 fps).
// Format grammar (its own, not the other rubber-hose films): every shot is dyed in its own tint bath (amber parlour,
// green exchange, night blue, violet workshop, gold patent, rose town, cyan machine hall, sepia card); shots change by a
// WIRE WIPE (a hanging telephone cord sweeps across the frame with a spark running down it); words live on things in the
// world (a shop sign, a plate, a patent, a banner, a town board, a switchboard); calls are little balls of crackling light
// with faces that travel down the wires. On "Busier" the stock blooms into full colour: the present day.
// Every time below is looked up from timeline.json by word text and beat (ws('calls', 0)), never typed in, and a missing
// word throws. Drawings are on twos (restarted at every cut), camera and film damage on ones.
//
// SHOTS (wire wipes on beat starts, hard cuts inside a beat 3 frames before their word)
//  0 hook     0 .. beat 1       The parlour at dusk. Frame 0: the undertaker leaps, top hat in the air, the receiver at
//                               his ear, while through the window a call (wearing his top hat) swerves off the wire into
//                               the rival's lit window across the street. "invented": he hangs up (the arm stretches)
//                               and presents his machine; it wakes and clicks on "automatic" and "exchange". "because":
//                               push in to the window; "calls": another call swerves to the rival on "rival.", steam.
//  1 street   beat 1 .. beat 2  Kansas City, day: his dignified parlour; "Almon" "Strowger" land in gold on the sign,
//                               he steps out and tips his hat; "Kansas City." lands on the plate. Calls glide on the wires.
//  2 board    beat 2 .. beat 3  The exchange: lamps light on "every call", the operator plugs cords with stretching
//                               arms on "went through", turns to us on "operator.".
//  3 suspect  beat 3 .. callers The parlour: a cobweb on his silent telephone, his eyes narrow on "convinced", a thought
//                               cloud shows the grinning rival.
//  4 plug     callers .. put    Close on the board: calls in top hats queue on "callers", raise their hats on "asking";
//                               the plug goes toward his top hat jack on "business", then into the rival's bowler jack.
//  5 row      put .. beat 4     Night, the two parlours side by side, one pole: the calls run down the wire past his door
//                               into the rival's; the rival laughs on "competitors.", the undertaker fumes.
//  6 workshop beat 4 .. "In"    The attic at night: "set out" he claps to work; "remove" he tears the switchboard sketch
//                               off the wall; "operator." his stepping switch clicks awake on the bench.
//  7 patent   "In" .. beat 5    The desk: the patent drops in, "1891," lands, it unrolls on "granted", "patent." lands and
//                               the wax seal stamps.
//  8 laporte  beat 5 .. first   La Porte main street: "1892," on the banner, "La Porte," "Indiana," on the town board, the
//                               ribbon snaps on "opened", hats fly.
//  9 hall     first .. beat 6   The automatic exchange: racks of switches; three wake, climb, turn and pass the calls
//                               along on "automatic telephone", and bow on "exchange.". No operator.
// 10 lesson   beat 6 .. beat 7  The card: the lesson lands line by line; below, a call runs past your door into another
//                               on "somewhere else", a customer steps in there, and on "never meet." your door opens on
//                               no one.
// 11 turn     beat 7 .. Busier  Today: the owner up a ladder, hands full, his phone rings; the calls drift next door to
//                               the rival on "competitor?".
// 12 counter  Busier .. busier.ca  Full colour. The owner's shop: "Busier" lands on the board's crest; the phone with a
//                               headset answers on "answers", the shop's picture in its bubble on "business's name"; the
//                               window goes from sun to moon on "day and night,"; it books a slot and shows Booked on
//                               "books the work,"; it passes the urgent call to the owner on "through to you.". Each line
//                               lights on the board on its words and stays.
// 13 lockup   busier.ca .. end  The Busier lockup on the card (crisp, after the film pass), a call gliding on a wire below.
import { S, use, TAU, clamp, lerp, smooth, hash, n1, INK, WHITE, P, seg, line, shape, ell, poly, rrect, fill, qcurve, spline, star } from './ink.js';
import { POSE0, UNDERTAKER, OPERATOR, RIVAL, OWNER, drawActor, walker, tophat, bowler, face, glove } from './cast.js';
import { local, stubArm, mix, sun, moon, cloud, impact, puff, takeLines, sparkle, speedLines, wirePt, wire, pathPt, call, wallPhone, WP, receiver0, cobweb, stepper, stepperTip, patent, jack, cord, mobile, pocketPhone, thought, shopIcon, topHat0, bowler0 } from './props.js';
import { PA, KC, EX, jackAt, RW, WS, PD, LP, HL, MD, CT, makeParlour, makeKC, makeExchange, makeRow, makeWorkshop, makePDesk, makeLP, makeHall, makeModern, makeCounter, blit, rgba } from './sets.js';
import { CARD, makeCard, drawCard, landWord, fitFont, lockup } from './cards.js';
import { makeFilm } from './film.js';

const FPS = 30, PI = Math.PI;
const E = {
  hold: (u) => (u >= 1 ? 1 : 0), lin: (u) => u, io: (u) => u * u * (3 - 2 * u), in: (u) => u * u, out: (u) => 1 - (1 - u) * (1 - u) * (1 - u),
  back: (u) => { const c = 2.2; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); },
};
class Tracks { // keyframe tracks, one per channel, so parts overlap (from stories/dollar-shave/video/scene.js)
  constructor(def) { this.def = def; this.tr = {}; }
  arr(k) { return this.tr[k] || (this.tr[k] = [[-10, this.def[k], 'hold']]); }
  val(k, t) { const a = this.tr[k]; if (!a) return this.def[k]; let i = a.length - 1; while (i > 0 && a[i][0] > t) i--; const k0 = a[i], k1 = a[i + 1]; if (!k1 || typeof k0[1] !== 'number' || typeof k1[1] !== 'number') return k0[1]; return k0[1] + (k1[1] - k0[1]) * E[k1[2]](clamp((t - k0[0]) / (k1[0] - k0[0]))); }
  cut(k, t) { const v = this.val(k, t); const a = this.arr(k); while (a.length > 1 && a[a.length - 1][0] >= t) a.pop(); return v; }
  set(t, vals) { for (const k in vals) { this.cut(k, t); this.arr(k).push([t, vals[k], 'hold']); } return this; }
  to(t, dur, vals, ease = 'io') { for (const k in vals) { if (typeof vals[k] !== 'number') { this.set(t, { [k]: vals[k] }); continue; } const v0 = this.cut(k, t); const a = this.arr(k); a.push([t, v0, 'hold']); a.push([t + dur, vals[k], ease]); } return this; }
  blink(t) { const v = this.val('eo', t); this.to(t, 0.06, { eo: 0.02 }, 'in'); this.to(t + 0.1, 0.1, { eo: v }, 'out'); return this; }
  at(t) { const p = {}; for (const k in this.def) p[k] = this.val(k, t); return p; }
}
const bump = (d, len = 0.2) => (d < 0 || d > len ? 0 : Math.sin(d / len * PI) * Math.exp(-d * 6));
const hexRGB = (h) => { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; };
const mixHex = (a, b, k) => { const A = hexRGB(a), B = hexRGB(b); return `rgb(${lerp(A[0], B[0], k) | 0},${lerp(A[1], B[1], k) | 0},${lerp(A[2], B[2], k) | 0})`; };

// the dye baths: hi tints the whites, lo lifts the blacks
const TINT = {
  amber: { hi: '#f4c67e', lo: '#2e1508' }, rose: { hi: '#f3d3b4', lo: '#2b1610' }, green: { hi: '#c4e3a2', lo: '#0f2414' },
  night: { hi: '#a9bfee', lo: '#0a1030' }, violet: { hi: '#b9b2ea', lo: '#140c2e' }, gold: { hi: '#f6db8e', lo: '#2c1a06' },
  pink: { hi: '#f6c3b2', lo: '#2c0f0c' }, cyan: { hi: '#ade3d6', lo: '#082420' }, sepia: { hi: '#efdcb6', lo: '#24170c' }, red: { hi: '#f4b4a0', lo: '#2a0c0a' },
};
const SHOT_TINT = { hook: 'amber', street: 'rose', board: 'green', suspect: 'amber', plug: 'green', row: 'night', workshop: 'violet', patent: 'gold', laporte: 'pink', hall: 'cyan', lesson: 'sepia', turn: 'red', counter: null, lockup: null };

export function create(cv, W, H, q, tl) {
  const out = cv.getContext('2d'); const u = W / 1080; const raw = !!(q && q.get('raw'));
  const mk = () => { const c = new OffscreenCanvas(W, H); return [c, c.getContext('2d')]; };
  const [sceneCv, sc] = mk(), [celCv, cc] = mk(), [tintCv, tc2] = mk(), [prevCv, pc] = mk();
  const kS = Math.min(1.25, 1.12 * u + 0.1);
  const L = { pa: makeParlour(kS), kc: makeKC(kS), ex: makeExchange(kS), rw: makeRow(kS), ws: makeWorkshop(kS), pd: makePDesk(kS), lp: makeLP(kS), hl: makeHall(kS), md: makeModern(kS), ct: makeCounter(kS), card: makeCard(Math.min(1, u * 1.05 + 0.05)), card2: makeCard(Math.min(1, u * 1.05 + 0.05), '#1d3c38', false) };
  const film = makeFilm(W, H);
  const ws = tl.s, we = tl.e, B = (i) => tl.B(i).start, DUR = tl.duration;
  const A3 = 0.1; // cuts inside a beat land 3 frames before their word
  const WIPE = 0.3;

  // ---------------------------------------------------------------- the shot table
  const SHOTS = [
    ['hook', 0], ['street', B(1)], ['board', B(2)], ['suspect', B(3)], ['plug', ws('callers', 3) - A3], ['row', ws('put', 3) - A3],
    ['workshop', B(4)], ['patent', ws('in', 4) - A3], ['laporte', B(5)], ['hall', ws('first', 5) - A3], ['lesson', B(6)], ['turn', B(7)],
    ['counter', ws('busier', 7) - A3], ['lockup', ws('busier.ca', 7) - 0.1],
  ].map(([id, t0], n) => ({ id, n, t0, f0: Math.round(t0 * FPS) }));
  SHOTS.forEach((s, n) => { s.t1 = n + 1 < SHOTS.length ? SHOTS[n + 1].t0 : DUR + 1; });
  const WIPES = new Set(['street', 'board', 'workshop', 'laporte', 'lesson', 'turn', 'lockup']);
  const shotOf = (id) => SHOTS.find((x) => x.id === id);
  const shotAt = (i) => { let s = SHOTS[0]; for (const x of SHOTS) if (i >= x.f0) s = x; return s; };

  // ---------------------------------------------------------------- shared helpers
  const pulse = (ph) => Math.pow(Math.max(0, Math.cos(TAU * ph)), 4);
  const loc = (wx, wy, x, y, s) => [(wx - x) / s, (wy - y) / s]; // world point to an actor's local space
  function shadowAt(c, x, y, w, a = 0.3) { c.fillStyle = `rgba(27,19,15,${a})`; c.beginPath(); c.ellipse(x, y, w, w * 0.16, 0, 0, TAU); c.fill(); }
  function glow(c, x, y, r, col, a) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(x, y, 2, x, y, r); g.addColorStop(0, rgba(col, a)); g.addColorStop(1, rgba(col, 0)); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); c.restore(); }
  // a call travelling a path of wire segments from t0 for dur seconds, with a fading trail; returns its point (or null)
  function travel(c, segs, t0, dur, tc, s, o = {}) {
    const k = (tc - t0) / dur; if (k <= 0 || k >= 1 + (o.stay || 0)) return null;
    const e = E.io(clamp(k)); const p = pathPt(segs, e);
    if (k < 1) for (let j = 4; j >= 1; j--) { const q2 = pathPt(segs, E.io(clamp(k - j * 0.035))); c.save(); c.globalAlpha = 0.14 * (5 - j); shape(ell(q2[0], q2[1], 40 * s * (1 - j * 0.15), 38 * s * (1 - j * 0.15)), o.urgent ? P.coralL : '#fff3cf'); c.restore(); }
    call(c, p[0], p[1] + Math.sin(tc * 14) * 3, s, { t: tc, hat: o.hat, urgent: o.urgent, f: o.f });
    return p;
  }
  function steam(c, x, y, d, s = 1) { for (let j = 0; j < 6; j++) { const a = d - j * 0.09; if (a <= 0 || a > 0.9) continue; cloud(c, x + Math.sin(a * 9 + j) * 14 * s, y - a * 170 * s, (12 + a * 40) * s, 60 + j, WHITE, 7); } }

  // ================================================================ choreography (all keyed to words)
  const F = (o = {}) => new Tracks({ ...POSE0, ...o });

  // ---- shot 0: hook
  const tInv0 = ws('invented', 0), tAuto0 = ws('automatic', 0), tExch0 = ws('exchange', 0), tBec0 = ws('because', 0), tBel0 = ws('believed', 0), tCalls0 = ws('calls', 0), tRival0 = ws('rival', 0);
  const UX0 = 520, UY0 = 1300, US0 = 0.6, PH0 = PA.phone, PS0 = 0.72;
  const HOOK = [PH0[0] + WP.hook[0] * PS0, PH0[1] + WP.hook[1] * PS0], CORD0 = [PH0[0] + WP.cord[0] * PS0, PH0[1] + WP.cord[1] * PS0];
  const T0 = { hatLand: Math.min(0.62, tInv0 - 0.3), hang: tInv0 - 0.24 };
  const U0 = F({ y: -600, hat: 0, held: 1 });
  {
    const f = U0; const [hx, hy] = loc(HOOK[0] + 20, HOOK[1] + 60, UX0, UY0, US0);
    f.set(-1, { ts: 1.12, neck: 1.45, pop: 1.55, pup: 0.6, mo: 1, sm: 0.2, brL: 16, brR: 16, lean: -0.1, cam: 1, lHead: 1, lox: -92, loy: 14, lp: 'grip', rx: 250, ry: -1150, rp: 'open', flx: -130, frx: 60, fry: -50, fra: 0.4 });
    f.to(0.0, 0.3, { lean: -0.16, ry: -1180 });
    f.to(0.3, 0.2, { ts: 0.9, neck: 1, pop: 1.2, mo: 0.4, rx: 170, ry: -560, flx: -80, frx: 80, fry: 0, fra: 0, lean: 0 }, 'in');
    f.set(T0.hatLand, { hat: 1 }).to(T0.hatLand, 0.06, { hs: 0.84, ts: 0.92, eo: 0.1 }, 'out').to(T0.hatLand + 0.06, 0.16, { hs: 1, ts: 1, eo: 1, pop: 1, mo: 0.15, sm: -0.4, brL: 4, brR: 4, baL: 0.6, baR: 0.6 });
    // hangs up: the arm stretches to the hook
    f.to(T0.hang - 0.16, 0.16, { lHead: 0, lx: hx, ly: hy, al: 1.9, cam: 0, lookX: HOOK[0], lookY: HOOK[1] }, 'out').set(T0.hang, { held: 0 }).to(T0.hang + 0.06, 0.2, { lx: -150, ly: -460, al: 1, lp: 'open' }, 'back');
    // "invented": presents the machine on the table, proud
    f.to(tInv0 - 0.06, 0.2, { cam: 1, sm: 0.9, teeth: 1, mo: 0.3, brL: 10, brR: 6, baL: 0, baR: 0, rx: 420, ry: -760, rp: 'open', lean: 0.04 }, 'back');
    f.to(tExch0 - 0.1, 0.2, { lHead: 1, lox: -60, loy: 210, lp: 'thumb', rx: 210, ry: -640, rp: 'thumb', ts: 1.06, lean: -0.04, sm: 1, mo: 0.45 }, 'back');
    // "because he believed": eyes to the window, suspicious
    f.to(tBec0 - 0.1, 0.24, { lHead: 0, lx: -150, ly: -470, lp: 'open', rx: 150, ry: -470, rp: 'open', cam: 0, lookX: 700, lookY: 300, sm: -0.3, mo: 0, teeth: 0, brL: -2, brR: -2, baL: -0.8, baR: -0.8, ts: 1, lean: 0.03 });
    f.to(tCalls0, 0.2, { lookX: 600, lookY: 260, pop: 1.15 });
    // "rival.": fists, steam
    f.to(tRival0 - 0.08, 0.1, { lookX: 700, lookY: 420, pop: 1.3, pup: 0.7, mo: 0.6, sm: -0.7, brL: -6, brR: -6, baL: -1, baR: -1, lp: 'fist', rp: 'fist', lx: -190, ly: -620, rx: 190, ry: -620, ts: 1.08 }, 'out');
  }
  const MC0 = new Tracks({ level: 0, pos: 0, eo: 0.05, pop: 1, sm: 0.4, mo: 0 });
  {
    const m = MC0; m.set(-1, { level: 3, pos: 4, eo: 1, pop: 1.3, sm: 0.6, mo: 0.4 }); m.to(0.4, 0.3, { level: 0, pos: 0, eo: 0.05, pop: 1, mo: 0, sm: 0.4 });
    m.to(tInv0 - 0.02, 0.08, { eo: 1, pop: 1.4, sm: 0.8, mo: 0.4 }, 'out').to(tInv0 + 0.1, 0.2, { pop: 1 });
    m.to(tAuto0 - 0.04, 0.42, { level: 6 }, 'lin'); m.to(tExch0 - 0.04, 0.36, { pos: 7 }, 'lin'); m.to(tExch0 + 0.36, 0.2, { sm: 1, mo: 0.5 });
  }
  const STEP = (v) => Math.round(v); // the switch moves in clicks, never smoothly

  // ---- shot 1: street (Kansas City)
  const s1 = shotOf('street'), tAlm = ws('almon', 1), tStr = ws('strowger', 1), tFun = ws('funeral', 1), tBus1 = ws('business', 1), tKan = ws('kansas', 1), tCity = ws('city', 1);
  const U1 = F({ y: -600 });
  {
    const f = U1; f.set(-1, { cam: 1, sm: 0.4, mo: 0, lx: -140, ly: -460, rx: 140, ry: -460, eo: 1, hat: 1, hatHand: 0 });
    f.to(tStr - 0.16, 0.14, { rHead: 1, rox: 30, roy: -150, rp: 'grip', sm: 0.7 }, 'out').set(tStr - 0.02, { hatHand: 1 }).to(tStr + 0.02, 0.2, { rHead: 0, rx: 250, ry: -1090, lean: 0.06 }, 'back');
    f.to(tStr + 0.6, 0.18, { rHead: 1, rox: 30, roy: -150 }).set(tStr + 0.78, { hatHand: 0 }).to(tStr + 0.78, 0.2, { rHead: 0, rx: 140, ry: -460, lean: 0 });
    f.to(tFun - 0.1, 0.24, { lx: -20, ly: -760, lp: 'flat', lean: 0.14, eo: 0.4, sm: 0.5 }).to(tBus1 + 0.2, 0.24, { lean: 0, eo: 1, lx: -140, ly: -460, lp: 'open' });
    f.to(tKan - 0.12, 0.22, { rx: 320, ry: -760, rp: 'open', cam: 0, lookX: 900, lookY: 700, sm: 0.8 }, 'back').blink(tCity + 0.4);
  }

  // ---- shot 2: board
  const s2 = shotOf('board'), tBack = ws('back', 2), tEv2 = ws('every', 2), tCall2 = ws('call', 2), tWent = ws('went', 2), tThr2 = ws('through', 2), tOp2 = ws('operator', 2);
  const OX2 = 230, OY2 = 1440, OS2 = 0.9;
  const PLUG2 = [{ col: 2, row: 1, t: tWent - 0.04, hand: 'r' }, { col: 5, row: 3, t: tThr2 - 0.02, hand: 'r' }, { col: 1, row: 4, t: tThr2 + 0.16, hand: 'l' }, { col: 4, row: 0, t: tOp2 + 0.42, hand: 'r' }];
  const O2 = F({ y: -560 });
  {
    const f = O2; f.set(-1, { cam: 0, lookX: 640, lookY: 600, sm: 0.6, mo: 0, lx: -150, ly: -560, rx: 160, ry: -620, al: 1 });
    f.to(tEv2 - 0.1, 0.12, { pop: 1.25, lookX: 620, lookY: 420 }, 'out');
    for (const pl of PLUG2) { const jp = jackAt(pl.col, pl.row); const [lx, ly] = loc(jp[0], jp[1] + 30, OX2, OY2, OS2); const k = pl.hand === 'r' ? { rx: lx, ry: ly, rp: 'grip', al: 2.4 } : { lx, ly, lp: 'grip', al: 2.4 }; f.to(pl.t - 0.16, 0.16, k, 'out'); f.to(pl.t + 0.05, 0.14, pl.hand === 'r' ? { rx: 160, ry: -620, rp: 'open', al: 1 } : { lx: -150, ly: -560, lp: 'open', al: 1 }); }
    f.to(tOp2 - 0.08, 0.2, { cam: 1, sm: 1, teeth: 1, mo: 0.4, pop: 1, lean: -0.04, lHead: 1, lox: -84, loy: 0, lp: 'open' }, 'back').to(tOp2 + 0.9, 0.2, { lHead: 0, lx: -150, ly: -560, mo: 0.1 }).blink(tOp2 + 0.6);
  }

  // ---- shot 3: suspect
  const s3 = shotOf('suspect'), tBec3 = ws('became', 3), tConv = ws('convinced', 3);
  const U3 = F({ y: -600 });
  {
    const f = U3; const ph = [PH0[0] + 10, PH0[1] + 200]; const [rx3, ry3] = loc(ph[0] + 60, ph[1] - 4, UX0, UY0, US0);
    f.set(-1, { cam: 0, lookX: PH0[0], lookY: PH0[1] + 100, sm: -0.4, mo: 0, eo: 0.8, brL: 4, brR: 4, baL: 0.6, baR: 0.6, lx: -150, ly: -460, rx: rx3, ry: ry3, rp: 'flat', al: 1.5, lean: -0.05 });
    f.to(tBec3, 0.2, { lookX: 600, lookY: 1100, eo: 0.6 });
    f.to(tConv - 0.08, 0.16, { eo: 0.42, brL: -4, brR: -4, baL: -1, baR: -1, sm: -0.6, lookX: 900, lookY: 400, lx: -40, ly: -720, lp: 'fist' }, 'out');
  }

  // ---- shot 4: plug (close on the board)
  const s4 = shotOf('plug'), tCallers = ws('callers', 3), tAsk = ws('asking', 3), tBus3 = ws('business', 3), tWere = ws('were', 3);
  const JTOP = jackAt(2, 3), JBOW = jackAt(4, 3);

  // ---- shot 5: row
  const s5 = shotOf('row'), tPut = ws('put', 3), tComp = ws('competitors', 3);
  const SEG_R = [[RW.from, [RW.pole[0] - 20, RW.pole[1] - 8], 40], [[RW.pole[0] + 50, RW.pole[1] - 8], RW.right, 50]];

  // ---- shot 6: workshop
  const s6 = shotOf('workshop'), tSo = ws('so', 4), tSet = ws('set', 4), tRem = ws('remove', 4), tOp4 = ws('operator', 4);
  const UX6 = 690, UY6 = 1480, US6 = 0.62; const SK = WS.sketch;
  const U6 = F({ y: -600, hat: 0 });
  {
    const f = U6; const [kx, ky] = loc(SK.x + SK.w * 0.5, SK.y + 40, UX6, UY6, US6);
    f.set(-1, { cam: 0, lookX: 330, lookY: 900, sm: 0.3, mo: 0, lx: -170, ly: -560, rx: 170, ry: -560, brL: 4, brR: 4 });
    f.to(tSet - 0.12, 0.12, { cam: 1, lx: -30, ly: -700, rx: 30, ry: -700, lp: 'flat', rp: 'flat', sm: 0.9, teeth: 1, mo: 0.2, brL: -4, brR: -4, baL: -0.6, baR: -0.6 }, 'in').to(tSet + 0.02, 0.06, { ts: 1.06 }, 'out');
    f.to(tSet + 0.3, 0.16, { ts: 1, lx: -170, ly: -560, rx: 170, ry: -560, lp: 'open', rp: 'open' });
    f.to(tRem - 0.2, 0.16, { lx: kx, ly: ky, lp: 'grip', al: 1.6, cam: 0, lookX: SK.x, lookY: SK.y + 100, sm: -0.2 }, 'out');
    f.to(tRem + 0.02, 0.14, { lx: -380, ly: -900, al: 1.2, lean: -0.1, sm: 0.8, teeth: 1 }, 'back');
    f.to(tOp4 - 0.1, 0.2, { lx: -170, ly: -560, lp: 'open', al: 1, lean: 0, cam: 0, lookX: 330, lookY: 800, pop: 1.2, mo: 0.4, sm: 1 });
  }
  const MC6 = new Tracks({ level: 0, pos: 0, eo: 0.05, pop: 1, sm: 0.4, mo: 0 });
  { const m = MC6; m.to(tOp4 - 0.04, 0.08, { eo: 1, pop: 1.5, mo: 0.6, sm: 0.9 }, 'out').to(tOp4 + 0.1, 0.36, { level: 5, pop: 1 }, 'lin').to(tOp4 + 0.46, 0.3, { pos: 6 }, 'lin'); }

  // ---- shot 7: patent
  const s7 = shotOf('patent'), tIn4 = ws('in', 4), t1891 = ws('1891', 4), tGr = ws('granted', 4), tPat = ws('patent', 4);

  // ---- shot 8: La Porte
  const s8 = shotOf('laporte'), t1892 = ws('1892', 5), tLa = ws('la', 5), tPorte = ws('porte', 5), tInd = ws('indiana', 5), tOpen = ws('opened', 5);

  // ---- shot 9: hall
  const s9 = shotOf('hall'), tFirst = ws('first', 5), tAuto5 = ws('automatic', 5), tTel = ws('telephone', 5), tExch5 = ws('exchange', 5);

  // ---- shot 10: lesson
  const s10 = shotOf('lesson'), tLes = ws('lesson', 6), tEv6 = ws('every', 6), tCall6 = ws('call', 6), tThat6 = ws('that', 6), tGoes = ws('goes', 6), tSome = ws('somewhere', 6), tElse = ws('else', 6), tIs6 = ws('is', 6), tA6 = ws('a', 6), tCust = ws('customer', 6), tYou6 = ws('you', 6), tNev = ws('never', 6), tMeet = ws('meet', 6);

  // ---- shot 11: turn
  const s11 = shotOf('turn'), tHow = ws('how', 7), tCalls7 = ws('calls', 7), tEnd = ws('end', 7), tCompQ = ws('competitor', 7);

  // ---- shot 12: counter
  const s12 = shotOf('counter'), tBu = ws('busier', 7), tOne7 = ws('one', 7), tSys = ws('system', 7), tAns = ws('answers', 7), tEv7 = ws('every', 7), tCall7 = ws('call', 7), tIn7 = ws('in', 7), tYour7 = ws('your', 7, 1), tBizN = ws("business's", 7), tName = ws('name', 7);
  const tDay = ws('day', 7), tAnd7 = ws('and', 7), tNight = ws('night', 7), tBooks = ws('books', 7), tThe7 = ws('the', 7, 0), tWork = ws('work', 7), tAnd72 = ws('and', 7, 1), tPuts = ws('puts', 7), tThe72 = ws('the', 7, 1), tUrg = ws('urgent', 7), tOnes = ws('ones', 7), tThr7 = ws('through', 7), tTo7 = ws('to', 7), tYou7 = ws('you', 7);
  const OWX = 720, OWY = 960, OWS = 0.56; // the owner in the shop (his legs hidden by the board)
  const OW12 = F({ y: -560 });
  {
    const f = OW12; f.set(-1, { cam: 0, lookX: 300, lookY: 500, sm: 0.6, mo: 0, lx: -150, ly: -480, rx: 150, ry: -480 });
    f.to(tThr7 - 0.3, 0.16, { rx: 120, ry: -800, rp: 'grip', pop: 1.2, lookX: 330, lookY: 300 }, 'out');
    f.to(tYou7 - 0.1, 0.18, { rHead: 1, rox: 96, roy: 10, cam: 1, sm: 1, teeth: 1, mo: 0.3, pop: 1, brL: 8, brR: 8 }, 'back');
  }

  // ================================================================ the shots
  const DRAW = {};
  const CLOCK0 = shotOf('hook');

  // -------------------------------------------------------------- the parlour (hook and suspect share it)
  function parlourBg(c, X, o = {}) {
    const { t, tc } = X;
    blit(c, L.pa);
    const fl = 0.75 + 0.15 * Math.sin(t * 11) * Math.sin(t * 3.7);
    glow(c, 397, 545, 220, '#ffd890', 0.4 * fl); shape(ell(397, 560 + Math.sin(t * 13) * 2, 8, 14), '#fff2c8');
    // the rival behind his lit window across the street
    const R0 = PA.rw; c.save(); c.beginPath(); c.rect(R0.x, R0.y, R0.w, R0.h); c.clip();
    const rp = { ...POSE0, y: -440, cam: 1, eo: o.rivalEo == null ? 0.7 : o.rivalEo, lid: 1, sm: o.rivalSm == null ? 0.8 : o.rivalSm, mo: o.rivalMo || 0, twirl: Math.sin(tc * 5), lx: -120, ly: -500, rx: o.catchR ? 200 : 120, ry: o.catchR ? -760 : -480, rp: o.catchR ? 'grip' : 'open' };
    drawActor(c, RIVAL, rp, X.ph, R0.x + R0.w / 2, R0.y + R0.h + 150, 0.24);
    c.restore();
  }

  // -------------------------------------------------------------- 0 hook
  const SEG0 = [[[880, 280], [570, 292], 20], [[536, 292], [PA.rw.x + 30, PA.rw.y - 10], 30]];
  DRAW.hook = (X) => {
    const { tc, t, ph, pz } = X;
    const push = E.io(clamp((t - tBec0 + 0.1) / (tCalls0 - tBec0 + 0.1)));
    const dR = tc - (tRival0 - 0.05);
    return {
      cam: () => ({ cx: lerp(520, 630, push) + n1(t * 0.4, 2) * 4, cy: lerp(820, 600, push), z: lerp(1.16, 1.5, push) + (t < 0.3 ? 0.02 * Math.sin(t * 60) * (1 - t / 0.3) : 0) }),
      bg: (c) => {
        parlourBg(c, X, { catchR: dR > -0.1 || tc < 0.3, rivalSm: dR > 0 || tc < 0.5 ? 1 : 0.7, rivalMo: dR > 0 && dR < 0.8 ? 0.6 : 0, rivalEo: dR > 0 || tc < 0.5 ? 1 : 0.7 });
        // the calls: one already swerving at frame 0, another on "calls"
        const p0 = travel(c, SEG0, -0.85, 1.2, tc, 0.44, { hat: 'top' }); if (p0 == null && tc < 0.6) { /* arrived */ }
        travel(c, SEG0, tCalls0 - 0.06, tRival0 - tCalls0 + 0.06, tc, 0.44, { hat: 'top' });
        for (const ta of [0.35, tRival0]) { const d = tc - ta; if (d > 0 && d < 0.3) impact(c, PA.rw.x + 40, PA.rw.y + 10, d / 0.3, 0.5); }
        shadowAt(c, UX0, UY0 + 4, 150, 0.34); shadowAt(c, PA.table.x, 1302, 120, 0.3);
      },
      cel: (c) => {
        // the telephone on the wall, eyes on the calls that pass it by
        const ring = 0; const look = tc < tBec0 ? [0.4, -0.6] : [0.9, -0.8];
        wallPhone(c, PH0[0], PH0[1], PS0, { ring, t: tc, held: U0.val('held', tc) > 0.5, f: { eo: 1, pop: tc < 0.6 ? 1.3 : 1, sm: tc > tRival0 ? -0.6 : -0.2, mo: tc < 0.5 ? 0.4 : 0, brL: 6, brR: 6, baL: 0.8, baR: 0.8, lk: look } });
        // the undertaker
        const f = U0.at(tc); let jump = 0; if (tc < 0.5) jump = 80 * (1 - E.in(clamp(tc / 0.5))) + 0;
        const r = drawActor(c, UNDERTAKER, f, ph, UX0, UY0 - jump, US0, [Math.sin(tc * 9) * 5, -jump * 0.2]);
        // the receiver in his hand and its cord to the box (until he hangs up)
        if (U0.val('held', tc) > 0.5) { const hp = r.wrL; wire(c, CORD0, [hp[0] + 6, hp[1] + 40], 160, 4.2); local(c, hp[0] + 4, hp[1] - 40, -0.2, US0 * 1.1, () => receiver0()); }
        // the hat: flying at frame 0, then on his head; steam lifts it on "rival."
        if (tc < T0.hatLand) { const hl = r.hatAt; const k = tc / T0.hatLand; const y = hl[1] - 260 * (1 - E.in(k)) + Math.sin(k * PI) * -40; tophat(c, hl[0] - 30 * (1 - k), y, (1 - k) * 2.2 - 0.04, US0 * 0.86); }
        if (dR > 0) { steam(c, r.head[0] - 50, r.head[1] - 10, dR, 0.9); steam(c, r.head[0] + 50, r.head[1] - 10, dR - 0.05, 0.9); }
        // the side table and the machine
        shape(ell(PA.table.x, PA.table.y, 130, 26), P.woodD); shape(rrect(PA.table.x - 14, PA.table.y, 28, 150, 6), P.woodD); shape(ell(PA.table.x, 1300, 70, 14), P.woodD);
        const m = MC0.at(tc); const mo = { level: STEP(m.level), pos: STEP(m.pos), t: tc, sq: 0.03 * pz, f: { eo: m.eo, pop: m.pop, sm: m.sm, mo: m.mo, teeth: m.sm > 0.7 ? 1 : 0, lk: tc < tBec0 ? [-0.6, 0.2] : [0.3, -0.6] } };
        const lastStep = Math.max(STEP(m.level) !== STEP(MC0.val('level', tc - 0.034)) ? 1 : 0, STEP(m.pos) !== STEP(MC0.val('pos', tc - 0.034)) ? 1 : 0);
        mo.click = lastStep ? 0.3 : (tc < 0.2 ? 0.5 : 0);
        stepper(c, PA.table.x, PA.table.y, 0.5, mo);
        if (tc < 0.3) impact(c, PA.table.x - 40, PA.table.y - 250, 0.3 + tc, 1);
        if (tc > tAuto0 && tc < tExch0 + 0.6) for (let k = 0; k < 3; k++) sparkle(c, PA.table.x - 80 + k * 80, PA.table.y - 330 - (k % 2) * 40, 22, (tc - tExch0 - 0.1 - k * 0.1) / 0.45);
      },
      irisAt: () => [640, 500],
    };
  };

  // -------------------------------------------------------------- 1 street, Kansas City
  DRAW.street = (X) => {
    const { tc, t, ph, pz } = X; const UX = KC.door.x + KC.door.w / 2, UY = KC.walk;
    const step = E.out(clamp((tc - s1.t0 + 0.1) / 0.5));
    return {
      cam: () => ({ cx: 520 + n1(t * 0.4, 3) * 4, cy: 860 - 30 * smooth((t - s1.t0) / 3), z: 1.0 + 0.03 * smooth((t - s1.t0) / 3) }),
      bg: (c) => {
        blit(c, L.kc);
        // little calls gliding along the wires overhead (the city talks all day)
        for (let k = 0; k < 4; k++) { const a = ((tc * 0.35 + k * 0.27) % 1); const y0 = 32 + (k % 4) * 70; const p = wirePt([-80, y0 - 30 + k * 6], [960 - 136 + k * 40, y0], 30 + k * 4, a); call(c, p[0], p[1], 0.22, { t: tc + k }); }
        // the sign and the plate: the words land on theirs
        for (const w of KCW) landWord(c, w.text, w.x, w.y, w.font, w.col, tc - w.t, w.o);
        const PL = KC.plate;
        for (const [tw, x] of [[tStr, KC.sign.x + 520], [tCity, PL.x + PL.w - 20]]) for (let k = 0; k < 2; k++) sparkle(c, x - k * 380, (tw === tStr ? KC.sign.y + 10 : PL.y) + k * 20, 22, (tc - tw - 0.15 - k * 0.12) / 0.5);
        shadowAt(c, UX, UY + 4, 120, 0.3);
      },
      cel: (c) => {
        const f = U1.at(tc); const hatHand = f.hatHand > 0.5; if (hatHand) f.hat = 0;
        const r = drawActor(c, UNDERTAKER, f, ph, UX - 20 * (1 - step), UY + 30 * (1 - step), 0.56 - 0.04 * (1 - step));
        if (hatHand) tophat(c, r.wrR[0] + 10, r.wrR[1] - 40, 0.3, 0.5);
        // passers-by on the sidewalk below, one tips his hat in return
        for (let j = 0; j < 2; j++) { const x = lerp(-150 - j * 220, 1250, ((tc - s1.t0) * 0.12 + j * 0.08)); walker(c, x, 1420 + j * 30, 0.62, j + 5, tc * 10 + j, { joy: 0.6, dir: 1, wave: j === 0 && tc > tStr + 0.2 && tc < tStr + 0.9 }); }
      },
      irisAt: () => [UX, 800],
    };
  };

  // -------------------------------------------------------------- 2 board
  function boardLamps(c, tc, lit) { const J = EX.jacks; for (let row = 0; row < J.rows; row++) for (let col = 0; col < J.cols; col++) { const [x, y] = jackAt(col, row); jack(c, x, y, 0.9, lit(col, row)); } }
  DRAW.board = (X) => {
    const { tc, t, ph, pz } = X;
    return {
      cam: () => ({ cx: 560 + n1(t * 0.4, 5) * 4, cy: 860, z: 1.1 + 0.04 * smooth((t - s2.t0) / 2.6) }),
      bg: (c) => {
        blit(c, L.ex);
        for (const x of [520, 860]) { line(seg(x, -80, x, 140), 3); shape(poly([[x - 60, 200], [x + 60, 200], [x + 24, 140], [x - 24, 140]], true, 0.4), P.tealD); glow(c, x, 230, 200, '#ffe6b0', 0.35); }
        shadowAt(c, OX2, OY2 + 4, 150, 0.3);
      },
      cel: (c) => {
        // lamps: a few glow at first, a burst on "every call", each goes out when its cord goes in
        const lit = (col, row) => { const pl = PLUG2.find((p) => p.col === col && p.row === row); const h = hash(col * 7 + row * 13);
          let on = (tc > tEv2 - 0.05 + h * 0.4 ? 1 : 0) * (h > 0.45 ? 1 : 0); if (h > 0.85 && tc < tEv2) on = 0.6 + 0.4 * Math.sin(tc * 9 + h * 10);
          if (pl) on = tc > tEv2 - 0.05 && tc < pl.t ? 1 : 0; return on; };
        boardLamps(c, tc, lit);
        // a call drops in from the wire above on "call" and dives into its lamp
        const j0 = jackAt(2, 1); travel(c, [[[700, -60], [j0[0], j0[1] - 40], -40]], tCall2 - 0.3, 0.3 + (tWent - tCall2), tc, 0.6, {});
        // cords: seated in the shelf, one per plugged jack
        PLUG2.forEach((pl, n) => { if (tc < pl.t) return; const a = [EX.board.x0 + 40 + (2 + n) * 76, EX.shelf - 64]; cord(c, a, jackAt(pl.col, pl.row), 120, [P.brickD, P.tealD, P.woodD, P.brickD][n]); });
        // the operator
        const f = O2.at(tC2(tc)); const r = drawActor(c, OPERATOR, f, ph, OX2, OY2, OS2);
        // the plug in her hand while it travels to the jack
        for (const [n, pl] of PLUG2.entries()) { const d = tc - (pl.t - 0.16); if (d < 0 || tc >= pl.t) continue; const hp = pl.hand === 'r' ? r.wrR : r.wrL; const a = [EX.board.x0 + 40 + (2 + n) * 76, EX.shelf - 64]; cord(c, a, [hp[0], hp[1] - 30], 80, [P.brickD, P.tealD, P.woodD, P.brickD][n]); }
        for (const pl of PLUG2) { const d = tc - pl.t; if (d > 0 && d < 0.25) { const jp = jackAt(pl.col, pl.row); impact(c, jp[0], jp[1], d / 0.25, 0.6); } }
      },
      irisAt: () => [600, 700],
    };
  };
  const tC2 = (tc) => tc;

  // -------------------------------------------------------------- 3 suspect: the cobweb, the narrowed eyes, the thought cloud
  DRAW.suspect = (X) => {
    const { tc, t, ph, pz } = X;
    const th = clamp((tc - tConv + 0.04) / 0.3);
    return {
      cam: () => ({ cx: 400 + n1(t * 0.4, 1) * 4, cy: 790, z: 1.3 + 0.05 * smooth((t - s3.t0) / 1.4) }),
      bg: (c) => { parlourBg(c, X, { rivalEo: 0.7 }); shadowAt(c, UX0, UY0 + 4, 150, 0.34); },
      cel: (c) => {
        wallPhone(c, PH0[0], PH0[1], PS0, { t: tc, web: 1, f: { eo: 0.35, sm: -0.5, mo: 0, brL: 0, brR: 0, baL: 1, baR: 1, lk: [0.4, 0.5] } });
        // a spider lowers itself from the web, slowly
        { const sy = PH0[1] + 30 + 60 * smooth((tc - s3.t0) / 1.2); line(seg(PH0[0] + 70, PH0[1] - 16, PH0[0] + 70, sy), 1.4, 'rgba(245,236,215,0.8)'); shape(ell(PH0[0] + 70, sy + 8, 9, 8), INK); for (let k = 0; k < 4; k++) for (const sd of [-1, 1]) line(seg(PH0[0] + 70, sy + 8, PH0[0] + 70 + sd * 14, sy + 2 + k * 5), 1.6); }
        const f = U3.at(tc); const drum = Math.abs(Math.sin(tc * 18)) * 14; if (tc < tConv) f.ry -= drum;
        const r = drawActor(c, UNDERTAKER, f, ph, UX0, UY0, US0);
        thought(c, 760, 470, 280, 220, th, [r.head[0] + 60, r.head[1] - 80], (cx) => {
          cx.fillStyle = '#f6efe0'; cx.fillRect(600, 340, 340, 260);
          drawActor(cx, RIVAL, { ...POSE0, y: -440, cam: 1, eo: 0.7, lid: 1, sm: 1, mo: 0.3, teeth: 1, twirl: Math.sin(tc * 6), lx: -120, ly: -480, rx: 150, ry: -700, rp: 'thumb' }, ph, 760, 700, 0.3);
        });
      },
      irisAt: () => [400, 700],
    };
  };

  // -------------------------------------------------------------- 4 plug: close on the board
  DRAW.plug = (X) => {
    const { tc, t, ph, pz } = X;
    const hatsUp = (j) => E.back(clamp((tc - tAsk - j * 0.08) / 0.2)) * (1 - E.io(clamp((tc - tBus3 - 0.2) / 0.3)));
    // the hand: from off the left edge toward the top hat jack on "business", then swerving into the bowler jack on "were"
    const toTop = E.io(clamp((tc - tBus3 + 0.2) / 0.3)), toBow = E.back(clamp((tc - tWere + 0.18) / 0.2));
    const plugged = tc > tWere;
    const hx = lerp(lerp(440, JTOP[0] - 10, toTop), JBOW[0], toBow), hy = lerp(lerp(1000, JTOP[1] + 50, toTop), JBOW[1] + 30, toBow) - (toBow > 0 && toBow < 1 ? 60 * Math.sin(toBow * PI) : 0);
    return {
      cam: () => ({ cx: 700 + n1(t * 0.5, 4) * 3, cy: 700, z: 1.7 + 0.04 * smooth((t - s4.t0) / 1.8) }),
      bg: (c) => { blit(c, L.ex); },
      cel: (c) => {
        const J = EX.jacks; for (let row = 0; row < J.rows; row++) for (let col = 0; col < J.cols; col++) { const [x, y] = jackAt(col, row); const ic = (col === 2 && row === 3) ? 'top' : (col === 4 && row === 3) ? 'bowler' : null; const on = (col === 2 && row === 3) ? (tc > tCallers - 0.05 && !plugged ? 1 : 0.15) : (col === 4 && row === 3) ? (plugged ? 1 : 0) : (hash(col * 3 + row * 11) > 0.7 ? 0.5 : 0); jack(c, x, y, 0.9, on, ic); }
        // the callers: three calls in top hats queue above the board and raise their hats on "asking"
        for (let j = 0; j < 3; j++) {
          const ta = tCallers - 0.05 + j * 0.1; const k = E.out(clamp((tc - ta) / 0.3)); if (k <= 0) continue;
          let x = lerp(1100, 540 + j * 150, k), y = 500 + Math.sin(tc * 6 + j) * 6;
          if (j === 0 && plugged) { const d = clamp((tc - tWere) / 0.18); x = lerp(x, JBOW[0], E.in(d)); y = lerp(y, JBOW[1], E.in(d)); if (d >= 1) continue; }
          const up = hatsUp(j);
          call(c, x, y, 0.62, { t: tc + j, f: { eo: 1, sm: 0.9, mo: 0.2 + 0.2 * up, lk: [-0.6, 0.4] } });
          local(c, x, y - 24 - up * 50, -0.12 + up * 0.3, 0.62 * 0.36, () => topHat0());
          if (j === 0) { const sb = clamp((tc - tBus3) / 0.12); if (sb > 0 && !plugged) { local(c, x + 70, y - 70, 0, sb * 0.42, () => { shape(ell(0, 0, 70, 54), WHITE); shape(poly([[-30, 40], [-10, 44], [-50, 80]], true, 0.4), WHITE); local(c, 0, 26, 0, 0.3, () => topHat0()); }); } }
        }
        // the cord from below, the plug, the arm and glove
        const shelf = [JTOP[0] - 80, 1120]; cord(c, shelf, [hx, hy - 30], 100, P.brickD);
        c.save(); c.lineCap = 'round'; const ap = new Path2D(); ap.moveTo(200, 1300); ap.quadraticCurveTo(lerp(260, hx - 120, 0.5), hy + 160, hx - 26, hy + 34); c.strokeStyle = INK; c.lineWidth = 36; c.stroke(ap); c.strokeStyle = P.cream; c.lineWidth = 24; c.stroke(ap); c.restore();
        glove(hx - 24, hy + 30, -0.9, 'grip', 1, 0.9);
        if (plugged) { const d = tc - tWere; if (d < 0.3) { impact(c, JBOW[0], JBOW[1], d / 0.3, 0.7); takeLines(c, JBOW[0], JBOW[1] - 20, 50, d / 0.3, 7); } }
      },
      irisAt: () => [JBOW[0], JBOW[1]],
    };
  };

  // -------------------------------------------------------------- 5 row: the calls go next door
  DRAW.row = (X) => {
    const { tc, t, ph, pz } = X; const dC = tc - tComp;
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 8) * 4, cy: 880, z: 1.0 + 0.04 * smooth((t - s5.t0) / 1.7) }),
      bg: (c) => {
        blit(c, L.rw);
        for (let k = 0; k < 3; k++) { const p = travel(c, SEG_R, tPut - 0.25 + k * 0.28, 0.75, tc, 0.5, { hat: 'top' }); const d = tc - (tPut + 0.5 + k * 0.28); if (d > 0 && d < 0.25) impact(c, RW.right[0], RW.right[1], d / 0.25, 0.6); }
        glow(c, RW.rwin.x + RW.rwin.w / 2, RW.rwin.y + RW.rwin.h / 2, 260, '#ffd890', 0.25 + 0.1 * Math.sin(tc * 20) * (dC > -0.6 ? 1 : 0));
        shadowAt(c, 250, RW.walk + 4, 90, 0.3); shadowAt(c, 810, RW.walk + 4, 110, 0.3);
      },
      cel: (c) => {
        // the undertaker in his dark doorway, the rival in his bright one
        const uf = { ...POSE0, y: -600, cam: 0, lookX: 700, lookY: 500, sm: -0.6, eo: 0.8, brL: -4, brR: -4, baL: -1, baR: -1, lx: -150, ly: -460, rx: 150, ry: -460, lp: 'fist', rp: 'fist' };
        if (dC > 0) { uf.ry = -700 - Math.abs(Math.sin(tc * 16)) * 80; uf.pop = 1.3; uf.mo = 0.5; }
        const ur = drawActor(c, UNDERTAKER, uf, ph, 250, RW.walk, 0.44);
        if (dC > 0) { steam(c, ur.head[0] - 36, ur.head[1] - 10, dC, 0.7); steam(c, ur.head[0] + 36, ur.head[1] - 10, dC - 0.06, 0.7); }
        const laugh = dC > 0 ? Math.abs(Math.sin(tc * 14)) : 0;
        const rf = { ...POSE0, y: -440, cam: dC > -0.2 ? 1 : 0, lookX: 600, lookY: 300, eo: dC > 0 ? 0.08 : 0.8, lid: 1, sm: 1, mo: dC > 0 ? 0.6 + 0.3 * laugh : 0.1, teeth: 1, twirl: Math.sin(tc * 5), hy: -laugh * 10, lx: -200, ly: -640 - laugh * 40, rx: 200, ry: -640 - laugh * 40, lp: 'open', rp: 'open', ts: 1 + laugh * 0.05 };
        drawActor(c, RIVAL, rf, ph, 810, RW.walk, 0.5);
      },
      irisAt: () => [540, 700],
    };
  };

  // -------------------------------------------------------------- 6 workshop
  const UND_SHIRT = { ...UNDERTAKER, top: P.cream, topSh: P.tan, shirt: 1 };
  DRAW.workshop = (X) => {
    const { tc, t, ph, pz } = X;
    const rip = tc - tRem;
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 6) * 4, cy: 790, z: 1.24 + 0.04 * smooth((t - s6.t0) / 1.9) }),
      bg: (c) => {
        blit(c, L.ws);
        const fl = 0.8 + 0.1 * Math.sin(t * 9) * Math.sin(t * 2.3); glow(c, WS.lamp[0], WS.lamp[1] - 40, 520, '#ffd28a', 0.42 * fl); shape(ell(WS.lamp[0], WS.lamp[1] - 40 + Math.sin(t * 12), 9, 16), '#fff2c8');
        tophat(c, WS.peg[0], WS.peg[1] + 4, 0.12, 0.5);
        // the pinned sketch of a switchboard (lines only, no words) until he tears it down
        const drawSketch = (cx) => { shape(rrect(0, 0, SK.w, SK.h, 4), P.paper); cx.strokeStyle = 'rgba(40,24,14,0.7)'; cx.lineWidth = 3; cx.strokeRect(30, 40, 150, 170); for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) { cx.beginPath(); cx.arc(56 + i * 34, 70 + j * 36, 6, 0, TAU); cx.stroke(); } cx.beginPath(); cx.arc(196, 150, 18, 0, TAU); cx.moveTo(196, 168); cx.lineTo(196, 236); cx.moveTo(196, 190); cx.lineTo(160, 170); cx.stroke(); shape(ell(SK.w / 2, 12, 8, 8), P.brick); };
        if (rip < 0) local(c, SK.x, SK.y, Math.sin(t * 1.3) * 0.01, 1, () => drawSketch(c));
        shadowAt(c, 330, WS.bench + 6, 120, 0.3);
      },
      cel: (c) => {
        const m = MC6.at(tc); const lastStep = STEP(m.level) !== STEP(MC6.val('level', tc - 0.034)) || STEP(m.pos) !== STEP(MC6.val('pos', tc - 0.034));
        stepper(c, 330, WS.bench, 0.6, { level: STEP(m.level), pos: STEP(m.pos), t: tc, sq: 0.03 * pz + (tc > tOp4 && tc < tOp4 + 0.15 ? -0.1 : 0), click: lastStep ? 0.3 : 0, f: { eo: m.eo, pop: m.pop, sm: m.sm, mo: m.mo, teeth: m.eo > 0.5 ? 1 : 0, lk: [0.6, -0.3] }, arms: m.eo > 0.5 ? [-260, -560 - Math.sin(tc * 14) * 60, 260, -560 + Math.sin(tc * 14) * 60] : null });
        if (tc > tOp4) { impact(c, 330, WS.bench - 400, (tc - tOp4) / 0.25, 1); for (let k = 0; k < 3; k++) sparkle(c, 220 + k * 110, WS.bench - 460 - (k % 2) * 40, 24, (tc - tOp4 - 0.15 - k * 0.1) / 0.45); }
        const f = U6.at(tc); const r = drawActor(c, UND_SHIRT, f, ph, UX6, UY6, US6);
        // the torn sketch: in his hand, then crumpled and tossed over his shoulder
        if (rip >= 0) { const k = clamp(rip / 0.6); const hx = r.wrL[0], hy = r.wrL[1]; const x = lerp(hx, 1000, E.in(k)), y = lerp(hy, 1300, E.in(k)) - Math.sin(k * PI) * 260; local(c, x, y, rip * 9, 1 - 0.5 * k, () => { const pts = []; for (let j = 0; j < 9; j++) { const a = j / 9 * TAU; pts.push([Math.cos(a) * (60 + hash(j * 3) * 30), Math.sin(a) * (70 + hash(j * 5) * 30)]); } shape(spline(pts), P.paper); line(seg(-30, -20, 20, 30), 2.4, 'rgba(40,24,14,0.5)'); }); if (rip < 0.2) takeLines(c, SK.x + SK.w / 2, SK.y + SK.h / 2, 80, rip / 0.2, 9); }
      },
      fg: (c) => { c.save(); c.beginPath(); c.rect(-200, WS.bench, 1500, 1200); c.clip(); blit(c, L.ws); c.restore(); },
      irisAt: () => [540, 800],
    };
  };

  // -------------------------------------------------------------- 7 patent
  DRAW.patent = (X) => {
    const { tc, t, ph, pz } = X;
    const drop = E.back(clamp((tc - tIn4 + 0.12) / 0.3)); const open = lerp(0.3, 1, E.out(clamp((tc - tGr + 0.06) / 0.4))) * clamp(drop * 3);
    const seal = clamp((tc - tPat + 0.2) / 0.5);
    const PX = 480, PY = 300 + (1 - drop) * -500, PS = 0.98;
    return {
      cam: () => ({ cx: 480 + n1(t * 0.4, 9) * 3, cy: 820, z: 1.0 + 0.03 * smooth((t - s7.t0) / 3) + (tc > tPat + 0.1 && tc < tPat + 0.35 ? 0.012 * Math.sin((tc - tPat) * 70) : 0) }),
      bg: (c) => { blit(c, L.pd); glow(c, 170, 1270, 360, '#ffd890', 0.35 + 0.05 * Math.sin(t * 10)); shape(ell(170, 1278 + Math.sin(t * 13), 8, 16), '#fff2c8'); c.save(); c.fillStyle = 'rgba(0,0,0,0.3)'; c.fillRect(PX - 270, PY + 26, 560, 760 * open * PS); c.restore(); },
      cel: (c) => {
        patent(c, PX, PY, PS, { open, seal, t: tc });
        const sheetY = (yy) => PY + yy * PS; const vis = (yy) => 760 * open > yy + 40;
        if (vis(120)) landWord(c, '1891,', PX, sheetY(196), '600 150px "Oswald"', P.ink, tc - t1891 + 0.03, { shadow: false });
        if (vis(330)) landWord(c, 'patent.', PX, sheetY(400), 'italic 700 112px "Cormorant Garamond"', P.brickD, tc - tPat + 0.03, { shadow: false });
        if (tc > t1891) for (let k = 0; k < 2; k++) sparkle(c, PX - 200 + k * 400, sheetY(120), 24, (tc - t1891 - 0.12 - k * 0.12) / 0.5);
        const sd = tc - (tPat + 0.12); if (sd > 0 && sd < 0.3) impact(c, PX + 170 * PS, sheetY(610), sd / 0.3, 1.2);
        if (tc > tPat + 0.2) for (let k = 0; k < 3; k++) sparkle(c, PX + 100 + k * 70, sheetY(520) - (k % 2) * 40, 22, (tc - tPat - 0.3 - k * 0.1) / 0.45);
      },
      irisAt: () => [480, 700],
    };
  };

  // -------------------------------------------------------------- 8 La Porte, opening day
  DRAW.laporte = (X) => {
    const { tc, t, ph, pz } = X; const Bn = LP.banner, D = LP.door, Sg = LP.sign;
    const snap = tc - tOpen; const doors = E.back(clamp((snap - 0.05) / 0.3));
    return {
      cam: () => ({ cx: 520 + n1(t * 0.4, 7) * 4, cy: 820 + 20 * smooth((t - s8.t0) / 3.4), z: 1.0 + 0.04 * smooth((t - s8.t0) / 3.4) }),
      bg: (c) => {
        blit(c, L.lp);
        // bunting along the cornice, fluttering
        for (let k = 0; k < 18; k++) { const x0 = 160 + k * 42, y0 = 470 + Math.sin(k / 17 * PI) * 30; const fl = Math.sin(tc * 6 + k) * 6; shape(poly([[x0, y0], [x0 + 38, y0 + 2], [x0 + 19 + fl, y0 + 46]], true, 0.4), [P.coral, P.cream, P.teal][k % 3]); }
        // the doors open on "opened" (warm light inside)
        if (doors > 0) { c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = `rgba(255,220,160,${0.35 * clamp(doors)})`; c.fillRect(D.x + 14, D.y + 30, D.w - 28, D.h - 30); c.restore(); }
        for (const sd of [0, 1]) { const w = (D.w / 2 - 14) * (1 - 0.8 * clamp(doors)); const x = sd ? D.x + D.w - 14 - w : D.x + 14; shape(rrect(x, D.y + 120, w, D.h - 130, 6), P.woodD); }
        // the banner across the street: "1892,"
        const sway = Math.sin(tc * 2.2) * 6; const bp = new Path2D(); bp.moveTo(Bn.x0, Bn.y); bp.quadraticCurveTo((Bn.x0 + Bn.x1) / 2, Bn.y + 30 + sway, Bn.x1, Bn.y); bp.lineTo(Bn.x1, Bn.y + Bn.h); bp.quadraticCurveTo((Bn.x0 + Bn.x1) / 2, Bn.y + Bn.h + 30 + sway, Bn.x0, Bn.y + Bn.h); bp.closePath(); shape(bp, P.cream);
        c.save(); c.clip(bp); for (const yy of [Bn.y + 12, Bn.y + Bn.h - 18]) { c.fillStyle = P.coral; c.fillRect(Bn.x0, yy + 14 + sway * 0.5, Bn.x1 - Bn.x0, 8); } c.restore();
        landWord(c, '1892,', (Bn.x0 + Bn.x1) / 2, Bn.y + Bn.h - 10 + 16 + sway * 0.8, '600 104px "Oswald"', P.brickD, tc - t1892 + 0.03, { shadow: false });
        for (const x of [Bn.x0 - 30, Bn.x1 + 30]) line(seg(x, Bn.y - 20, x + (x < 540 ? 30 : -30), Bn.y + 6), 3);
        // the town board on its posts: "La Porte," / "Indiana,"
        for (const x of [Sg.x + 40, Sg.x + Sg.w - 40]) shape(rrect(x - 9, Sg.y + Sg.h - 10, 18, 230, 4), P.woodD);
        shape(rrect(Sg.x, Sg.y, Sg.w, Sg.h, 10), P.cream); line(rrect(Sg.x + 10, Sg.y + 10, Sg.w - 20, Sg.h - 20, 6), 2, P.woodD);
        for (const w of LPW) landWord(c, w.text, w.x, w.y, w.font, w.col, tc - w.t, w.o);
        shadowAt(c, D.x + D.w / 2 + 120, LP.walk + 4, 100, 0.3);
      },
      cel: (c) => {
        // the ribbon across the door snaps on "opened"
        const ry = D.y + 230;
        if (snap < 0) { const p = new Path2D(); p.moveTo(D.x - 20, ry); p.quadraticCurveTo(D.x + D.w / 2, ry + 20, D.x + D.w + 20, ry); line(p, 22, INK); line(p, 14, P.coral); shape(ell(D.x + D.w / 2, ry + 10, 26, 18), P.coral); }
        else { for (const sd of [-1, 1]) { const k = E.out(clamp(snap / 0.4)); const p = new Path2D(); const ax = sd < 0 ? D.x - 20 : D.x + D.w + 20; p.moveTo(ax, ry); p.quadraticCurveTo(ax + sd * -40, ry + 60 * k, ax + sd * -(D.w / 2) * (1 - k * 0.6), ry + 160 * k); line(p, 22, INK); line(p, 14, P.coral); } impact(c, D.x + D.w / 2, ry, snap / 0.3, 1.4); }
        // a townsman with the big scissors
        const sx = D.x + D.w / 2 + 120, sy = LP.walk; const cut = snap > -0.15 && snap < 0.1 ? 1 : 0;
        walker(c, sx, sy, 0.86, 3, PI / 2 + Math.sin(tc * 2) * 0.1, { joy: snap > 0 ? 1 : 0.7, mo: snap > 0 ? 0.5 : 0.1, dir: -1, jump: snap > 0 ? Math.abs(Math.sin(snap * 8)) * 30 * Math.exp(-snap) : 0 });
        local(c, sx - 100, sy - 300, -0.4 + cut * 0.3, 0.8, () => { for (const sd of [-1, 1]) { local(c, 0, 0, sd * (0.18 - cut * 0.16), 1, () => { shape(poly([[0, -6], [-150, -10 * sd], [-150, 0], [0, 6]], true, 0.4), P.grey); shape(ell(30, sd * 18, 22, 16), P.coral); }); } });
        // the crowd along the boardwalk, hats in the air on "opened"
        for (let j = 0; j < 6; j++) { const x = 90 + j * 170 + (j % 2) * 30, y = LP.walk + 150 + (j % 2) * 40; const hop = snap > 0 ? Math.abs(Math.sin(snap * 9 + j)) * 34 * Math.exp(-snap * 0.8) : 4 * pulse(ph + j * 0.1); walker(c, x, y, 0.72, j + 10, PI / 2 + Math.sin(tc * 2.4 + j) * 0.1, { joy: snap > 0 ? 1 : 0.6, mo: snap > 0 ? 0.5 : 0, dir: x < 540 ? 1 : -1, wave: snap > 0 && j % 2 === 0, jump: hop });
          if (snap > 0 && snap < 1.4 && j % 2 === 1) { const k = snap / 1.4; bowler(c, x + Math.sin(j) * 40, y - 330 - (900 * k - 760 * k * k), snap * 8 + j, 0.5); } }
        if (snap > 0) for (let k = 0; k < 16; k++) { const a = (snap * 0.6 + hash(k)) % 1; const x = 100 + hash(k * 3) * 880 + Math.sin(snap * 4 + k) * 30, y = 400 + a * 900; shape(rrect(x, y, 12, 18, 2), [P.coral, P.ochreL, P.tealL][k % 3]); }
      },
      irisAt: () => [540, 800],
    };
  };

  // -------------------------------------------------------------- 9 hall: the automatic exchange
  DRAW.hall = (X) => {
    const { tc, t, ph, pz } = X; const XS = [250, 530, 810];
    const bow = E.io(clamp((tc - tExch5 + 0.06) / 0.25)) * (1 - E.io(clamp((tc - tExch5 - 0.5) / 0.3)));
    return {
      cam: () => ({ cx: 530 + n1(t * 0.4, 2) * 4, cy: 880, z: lerp(1.12, 0.98, E.io(clamp((t - s9.t0) / 2.2))) }),
      bg: (c) => {
        blit(c, L.hl);
        for (let k = 0; k < 24; k++) { const on = hash(k * 7 + Math.floor(tc * 6)) > 0.6; if (!on) continue; const sd = k % 2 ? 1 : -1; const z = 1 / (1 + (k % 6) * 0.55); const x = HL.vx + sd * 520 * z, y = HL.vy - 300 * z + (k % 5) * 120 * z; glow(c, x, y, 30 * z + 8, '#ffe6a0', 0.6); }
        // the cable over the three switches, the calls passing along it
        const A = [-80, 760], Bp = [1160, 760]; wire(c, A, Bp, 60, 6);
        for (let k = 0; k < 3; k++) travel(c, [[A, Bp, 60]], tTel - 0.3 + k * 0.22, 1.0, tc, 0.42, {});
        shadowAt(c, 530, HL.shelf + 4, 400, 0.2);
      },
      cel: (c) => {
        XS.forEach((x, j) => {
          const w0 = tFirst + j * 0.08, a0 = tAuto5 - 0.04 + j * 0.06, r0 = tTel - 0.04 + j * 0.06;
          const awake = tc > w0; const lv = STEP(6 * clamp((tc - a0) / 0.4)) , ps = STEP(4 + 3 * clamp((tc - r0) / 0.35));
          const prevLv = STEP(6 * clamp((tc - 0.034 - a0) / 0.4)), prevPs = STEP(4 + 3 * clamp((tc - 0.034 - r0) / 0.35));
          const wk = tc - w0;
          local(c, x, HL.shelf, -bow * 0.22 * (j === 1 ? 1 : 0.9), 1, () => stepper(c, 0, 0, 0.6, { level: lv, pos: ps, t: tc, sq: 0.04 * pulse(ph + j * 0.2) + (wk > 0 && wk < 0.15 ? -0.12 : 0), click: lv !== prevLv || ps !== prevPs ? 0.3 : 0, f: awake ? { eo: 1, pop: wk < 0.3 ? 1.4 : 1, sm: 0.8 + 0.2 * bow, mo: bow > 0.3 ? 0.5 : 0.2, teeth: 1, lk: [(j - 1) * -0.5, -0.3] } : { eo: 0.05, sm: 0.4 }, arms: bow > 0.05 ? [-240 - bow * 60, -420 + bow * 120, 240 + bow * 60, -420 + bow * 120] : awake ? [-200, -330, 200, -330] : null }));
          if (wk > 0) impact(c, x, HL.shelf - 360, wk / 0.22, 0.8);
        });
        if (tc > tExch5) for (let k = 0; k < 5; k++) sparkle(c, 180 + k * 180, 700 - (k % 2) * 60, 26, (tc - tExch5 - 0.1 - k * 0.08) / 0.5);
      },
      irisAt: () => [530, 800],
    };
  };

  // -------------------------------------------------------------- 10 lesson: the card
  const LW = []; // [{ text, t, font, col, x, y, o }]
  function layoutLine(c, items, y, cx = CARD.cx, gap = 18, maxW = 600) {
    let tw = 0; for (const it of items) { c.font = it.font; it.w = c.measureText(it.text).width; tw += it.w; } tw += gap * (items.length - 1);
    if (tw > maxW) { const k = maxW / tw; tw = 0; for (const it of items) { it.font = it.font.replace(/(\d+)px/, (m, n) => `${Math.floor(n * k)}px`); c.font = it.font; it.w = c.measureText(it.text).width; tw += it.w; } tw += gap * (items.length - 1); }
    let x = cx - tw / 2; for (const it of items) { it.x = x + it.w / 2; it.y = y; x += it.w + gap; } return items;
  }
  const CG = (sz, it = false) => `${it ? 'italic ' : ''}700 ${sz}px "Cormorant Garamond"`;
  function buildLesson(c) {
    LW.push({ text: 'The lesson:', t: tLes - 0.03, font: CG(80, true), col: P.brickD, x: CARD.cx, y: 392 });
    LW.push(...layoutLine(c, [{ text: 'every', t: tEv6 - 0.03, font: CG(92), col: INK }, { text: 'call', t: tCall6 - 0.03, font: CG(92), col: INK }], 520));
    LW.push(...layoutLine(c, [{ text: 'that', t: tThat6 - 0.03, font: CG(92), col: INK }, { text: 'goes', t: tGoes - 0.03, font: CG(92), col: INK }], 610));
    LW.push(...layoutLine(c, [{ text: 'somewhere', t: tSome - 0.03, font: CG(96, true), col: P.brickD }, { text: 'else', t: tElse - 0.03, font: CG(96, true), col: P.brickD }], 704));
    LW.push(...layoutLine(c, [{ text: 'is', t: tIs6 - 0.03, font: CG(84), col: INK }, { text: 'a', t: tA6 - 0.03, font: CG(84), col: INK }, { text: 'customer', t: tCust - 0.03, font: CG(84), col: INK }], 800));
    LW.push(...layoutLine(c, [{ text: 'you', t: tYou6 - 0.03, font: CG(100, true), col: P.brickD }, { text: 'never', t: tNev - 0.03, font: CG(100, true), col: P.brickD }, { text: 'meet.', t: tMeet - 0.03, font: CG(100, true), col: P.brickD }], 900));
  }
  DRAW.lesson = (X) => {
    const { tc, t, ph, pz } = X;
    const DL = { x: 300, y: 1190 }, DR = { x: 680, y: 1190 }; const WY = 990;
    const youOpen = E.back(clamp((tc - tNev + 0.05) / 0.3));
    return {
      cam: () => ({ cx: 480 + n1(t * 0.5, 1) * 3, cy: 900 + n1(t * 0.4, 5) * 3, z: 1 }),
      bg: (c) => { drawCard(c, L.card); },
      cel: (c) => {
        for (const w of LW) landWord(c, w.text, w.x, w.y, w.font, w.col, tc - w.t, w.o || {});
        // the little stage at the foot of the card: a wire, your door (left) and another (right)
        const A = [150, WY - 20], Bp = [810, WY - 20]; wire(c, A, Bp, 30, 3);
        for (const [Dd, mine] of [[DL, 1], [DR, 0]]) {
          shape(rrect(Dd.x - 70, Dd.y - 180, 140, 180, 6), mine ? P.cream : P.tan); shape(rrect(Dd.x - 90, Dd.y - 200, 180, 22, 4), P.woodD);
          if (mine) local(c, Dd.x, Dd.y - 208, 0, 0.22, () => topHat0()); else local(c, Dd.x, Dd.y - 208, 0, 0.2, () => bowler0());
        }
        // the call runs along the wire past your door and drops into the other on "somewhere else"
        const k1 = clamp((tc - tCall6 + 0.05) / (tElse - tCall6 + 0.3)); let cp = null;
        if (k1 > 0 && tc < tCust) { const p = wirePt(A, Bp, 30, lerp(0.05, 0.8, E.io(clamp(k1 * 1.25)))); const drop = clamp((k1 - 0.8) / 0.2); cp = [p[0], lerp(p[1], DR.y - 90, E.in(drop))]; call(c, cp[0], cp[1], 0.46, { t: tc, f: { eo: 1, sm: 0.8, lk: [0.6, 0] } }); }
        // the other door: it opens for the customer (a little walker steps in) and shuts on "never"
        const inK = clamp((tc - tCust + 0.05) / 0.5); const otherOpen = tc < tCust - 0.1 ? 0 : tc < tNev ? 1 : 1 - clamp((tc - tNev) / 0.15);
        if (otherOpen > 0) { c.save(); c.fillStyle = `rgba(255,220,160,${0.8 * otherOpen})`; c.fillRect(DR.x - 62, DR.y - 172, 124, 172); c.restore(); shape(poly([[DR.x + 62, DR.y - 176], [DR.x + 62 + 40 * otherOpen, DR.y - 166], [DR.x + 62 + 40 * otherOpen, DR.y - 4], [DR.x + 62, DR.y]], true, 0.3), P.woodD); }
        else shape(rrect(DR.x - 62, DR.y - 172, 124, 172, 4), P.woodD);
        if (inK > 0 && inK < 1) walker(c, lerp(DR.x + 10, DR.x, inK), DR.y, 0.42 * (1 - 0.3 * inK), 6, tc * 12, { joy: 0.9, dir: 1 });
        if (tc > tNev && tc < tNev + 0.3) impact(c, DR.x, DR.y - 90, (tc - tNev) / 0.3, 0.6);
        // your door opens on "never meet.": the undertaker leans out, top hat first, and finds no one
        if (youOpen > 0) {
          c.save(); c.fillStyle = 'rgba(40,24,14,0.85)'; c.fillRect(DL.x - 62, DL.y - 172, 124, 172); c.restore();
          drawActor(c, UNDERTAKER, { ...POSE0, y: -600, lean: 0.25 * youOpen, cam: 0, lookX: 900, lookY: DL.y - 300, eo: 1, pop: 1.2, sm: -0.4, brL: 8, brR: 8, baL: 1, baR: 1, lx: -150, ly: -460, rx: 260, ry: -700, rp: 'flat' }, ph, DL.x - 10, DL.y, 0.24);
          shape(poly([[DL.x - 62, DL.y - 176], [DL.x - 62 - 50 * clamp(youOpen), DL.y - 166], [DL.x - 62 - 50 * clamp(youOpen), DL.y - 4], [DL.x - 62, DL.y]], true, 0.3), P.cream);
          if (tc > tMeet) { const a = (tc - tMeet) / 1.2; if (a < 1) local(c, lerp(380, 640, a), DL.y - 30 - Math.abs(Math.sin(a * 8)) * 30, a * 12, 0.8, () => { shape(spline([[0, -20], [16, 0], [0, 22], [-16, 0]]), P.kraft); }); }
        } else shape(rrect(DL.x - 62, DL.y - 172, 124, 172, 4), P.woodD);
      },
      irisAt: () => [480, 800],
    };
  };

  // -------------------------------------------------------------- 11 turn: today, the calls drift next door
  DRAW.turn = (X) => {
    const { tc, t, ph, pz } = X; const LX = 330, LY0 = 1260, LTop = 640;
    const ring = tc > tCalls7 - 0.1 && tc < tCompQ + 0.6 ? 1 : 0; const dQ = tc - tCompQ;
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 3) * 4, cy: 880, z: 1.0 + 0.03 * smooth((t - s11.t0) / 2) }),
      bg: (c) => {
        blit(c, L.md);
        for (let k = 0; k < 3; k++) { const a = (tc * 0.05 + k * 0.33) % 1; cloud(c, -200 + a * 1500, 160 + k * 60, 50, 80 + k, WHITE, 8); }
        shadowAt(c, LX + 60, LY0 + 4, 120, 0.25); shadowAt(c, MD.doorR.x + MD.doorR.w / 2, MD.walk + 4, 110, 0.3);
      },
      cel: (c) => {
        // the ladder against his shop, the owner on it with a hammer and a board in his hands
        const lad = (x0, y0, x1, y1) => { for (const o of [-40, 40]) line(seg(x0 + o, y0, x1 + o, y1), 22, INK), line(seg(x0 + o, y0, x1 + o, y1), 12, P.ochre); for (let k = 1; k < 9; k++) { const v = k / 9; line(seg(lerp(x0, x1, v) - 40, lerp(y0, y1, v), lerp(x0, x1, v) + 40, lerp(y0, y1, v)), 10, P.ochre); } };
        lad(LX - 40, LY0, LX + 40, LTop);
        const hammer = Math.sin(tc * 16) > 0 ? 1 : 0;
        const of = { ...POSE0, y: -560, cam: dQ > 0 ? 1 : 0, lookX: 300, lookY: 300, sm: ring ? -0.2 : 0.6, mo: ring ? 0.3 : 0, pop: ring ? 1.25 : 1, brL: ring ? 10 : 0, brR: ring ? 10 : 0, baL: ring ? 0.8 : 0, baR: ring ? 0.8 : 0, lx: -230, ly: -900, lp: 'grip', rx: 220, ry: -960 + hammer * 60, rp: 'fist', flx: -50, frx: 60, fry: -60 };
        const r = drawActor(c, OWNER, of, ph, LX + 20, 1000, 0.48);
        // the board he holds up and the hammer
        local(c, r.wrL[0] + 60, r.wrL[1] - 10, -0.05, 1, () => shape(rrect(-120, -24, 240, 40, 6), P.kraft));
        local(c, r.wrR[0], r.wrR[1], -0.6 + hammer * 0.5, 0.9, () => { shape(rrect(-6, -10, 12, 90, 4), P.woodD); shape(rrect(-30, -30, 60, 24, 6), P.greyD); });
        pocketPhone(c, LX + 60, 930, 0.3, 0.7, ring, tc);
        if (ring) { for (let k = 0; k < 2; k++) { const q = new Path2D(); q.arc(LX + 60, 930, 50 + k * 22 + (tc * 200 % 22), -0.8, 0.8); line(q, 4); } }
        // the calls: they come in toward his shop, find no answer, sag and drift to the competitor's door
        for (let k = 0; k < 3; k++) {
          const ta = tCalls7 - 0.4 + k * 0.25; const a = (tc - ta) / 0.6; if (a <= 0) continue;
          const arrive = [LX + 120 + k * 30, 840 + k * 30]; const door = [MD.doorR.x + MD.doorR.w / 2, MD.doorR.y + 120];
          let p; if (a < 1) p = [lerp(-80, arrive[0], E.out(a)), lerp(200 + k * 80, arrive[1], E.out(a))];
          else { const b = clamp((tc - (tEnd - 0.1 + k * 0.12)) / 0.55); p = [lerp(arrive[0], door[0], E.io(b)), lerp(arrive[1], door[1], E.io(b)) - Math.sin(b * PI) * 120]; if (b >= 1) continue; }
          const sad = a > 1; call(c, p[0], p[1], 0.5, { t: tc + k, f: sad ? { eo: 0.7, sm: -0.6, mo: 0, lk: [0.6, 0.3], baL: 1, baR: 1 } : { eo: 1, sm: 0.8, mo: 0.2 } });
        }
        // the competitor in his doorway
        const laugh = dQ > 0 ? Math.abs(Math.sin(tc * 12)) : 0;
        drawActor(c, RIVAL, { ...POSE0, y: -440, cam: dQ > -0.1 ? 1 : 0, lookX: 400, lookY: 800, eo: dQ > 0 ? 0.7 : 1, lid: 1, sm: 1, mo: 0.1 + laugh * 0.4, teeth: 1, twirl: Math.sin(tc * 5), wink: dQ > 0.1 && dQ < 0.6 ? 1 : 0, lx: -160, ly: -560, rx: 210, ry: -720, rp: dQ > 0 ? 'thumb' : 'open', hy: -laugh * 8 }, ph, MD.doorR.x + MD.doorR.w / 2, MD.walk, 0.5);
      },
      irisAt: () => [540, 800],
    };
  };

  // -------------------------------------------------------------- 12 counter: full colour, the four lines
  const ROWS = []; // [{ lines: [[items]], t (lamp on) }]
  function buildRows(c) {
    const Bd = CT.board; const lx = Bd.x0 + 128; const w = (text, t, font, col) => ({ text, t: t - 0.03, font, col });
    const leftLine = (items, y, maxW = 560) => { let tw = 0; const gap = 14; for (const it of items) { c.font = it.font; it.w = c.measureText(it.text).width; tw += it.w; } tw += gap * (items.length - 1); if (tw > maxW) { const k = maxW / tw; for (const it of items) { it.font = it.font.replace(/(\d+)px/, (m, n) => `${Math.floor(n * k)}px`); c.font = it.font; it.w = c.measureText(it.text).width; } } let x = lx; for (const it of items) { it.x = x + it.w / 2; it.y = y; x += it.w + gap; } return items; };
    const F1 = CG(54), F1i = CG(54, true), F2 = CG(44, true);
    const [r0, r1, r2, r3] = CT.rows;
    ROWS.push({ t: tAns, lines: [leftLine([w('answers', tAns, F1i, P.brick), w('every', tEv7, F1, INK), w('call', tCall7, F1, INK)], r0[0] + 64), leftLine([w('in', tIn7, F2, INK), w('your', tYour7, F2, INK), w("business's", tBizN, F2, INK), w('name,', tName, F2, INK)], r0[0] + 122)] });
    ROWS.push({ t: tDay, lines: [leftLine([w('day', tDay, F1i, P.brick), w('and', tAnd7, F1, INK), w('night,', tNight, F1i, P.teal)], (r1[0] + r1[1]) / 2 + 18)] });
    ROWS.push({ t: tBooks, lines: [leftLine([w('books', tBooks, F1i, P.brick), w('the', tThe7, F1, INK), w('work,', tWork, F1, INK)], (r2[0] + r2[1]) / 2 + 18)] });
    ROWS.push({ t: tPuts, lines: [leftLine([w('puts', tPuts, F1i, P.brick), w('the', tThe72, F1, INK), w('urgent', tUrg, F1i, P.brick), w('ones', tOnes, F1, INK)], r3[0] + 52), leftLine([w('through', tThr7, F1, INK), w('to', tTo7, F1, INK), w('you.', tYou7, F1i, P.brick)], r3[0] + 104)] });
  }
  const MX = 320, MY = CT.counter - 44, MS = 0.7;
  DRAW.counter = (X) => {
    const { tc, t, ph, pz } = X; const Wn = CT.win, Bd = CT.board;
    const nk = E.io(clamp((tc - tNight + 0.12) / 0.32)); const dayB = tc > tDay - 0.05 && tc < tNight + 0.2 ? Math.sin(clamp((tc - tDay + 0.05) / 0.4) * PI) : 0;
    const ring = (tc > tOne7 - 0.05 && tc < tAns - 0.02) || (tc > tNight - 0.25 && tc < tNight + 0.02) ? 1 : 0;
    const book = tc > tBooks - 0.08 && tc < tThr7 + 0.1; const pick = clamp((tc - tBooks - 0.1) / 0.15), booked = clamp((tc - tWork + 0.03) / 0.2);
    const urgIn = clamp((tc - (tPuts - 0.35)) / 0.35), toss = clamp((tc - tThr7 + 0.04) / (tYou7 - tThr7 + 0.06));
    return {
      cam: () => ({ cx: 480 + n1(t * 0.4, 4) * 3, cy: 900, z: 1.0 + 0.02 * smooth((t - s12.t0) / 8) }),
      bg: (c) => {
        // the sky in the window: day, then night on "night,"
        c.save(); c.beginPath(); c.rect(Wn.x, Wn.y, Wn.w, Wn.h); c.clip();
        const g = c.createLinearGradient(0, Wn.y, 0, Wn.y + Wn.h); g.addColorStop(0, mixHex('#8fc4e8', '#142040', nk)); g.addColorStop(1, mixHex('#e6f2f0', '#2b3a5c', nk)); c.fillStyle = g; c.fillRect(Wn.x, Wn.y, Wn.w, Wn.h);
        if (nk > 0) for (let k = 0; k < 14; k++) { c.fillStyle = `rgba(255,246,220,${nk * (0.5 + 0.5 * Math.sin(tc * 5 + k))})`; c.beginPath(); c.arc(Wn.x + hash(k) * Wn.w, Wn.y + hash(k * 3) * Wn.h * 0.6, 2.5, 0, TAU); c.fill(); }
        for (const [bx, bw, bh] of [[Wn.x - 10, 90, 120], [Wn.x + 80, 70, 170], [Wn.x + 160, 120, 110]]) { c.fillStyle = mixHex('#c9b48e', '#1d2a40', nk); c.fillRect(bx, Wn.y + Wn.h - bh, bw, bh); for (let yy = Wn.y + Wn.h - bh + 16; yy < Wn.y + Wn.h - 16; yy += 34) for (let xx = bx + 12; xx < bx + bw - 14; xx += 26) { c.fillStyle = nk > 0.5 ? 'rgba(255,214,120,0.9)' : 'rgba(80,90,100,0.35)'; c.fillRect(xx, yy, 10, 16); } }
        if (nk < 1) sun(c, Wn.x + 80, Wn.y + 90 + nk * 260 - dayB * 20, 46 * (1 + dayB * 0.25), { t: tc * (1 + dayB * 3), f: { eo: 1, sm: 1, mo: dayB * 0.6, pop: 1 + dayB * 0.3, teeth: dayB > 0.3 ? 1 : 0 } });
        if (nk > 0) moon(c, Wn.x + 190, Wn.y + 330 - nk * 230, 50, { f: { eo: 0.9, sm: 0.8 } });
        c.restore();
        blit(c, L.ct);
        // the owner walks in behind the board on "puts" (only his top half shows)
      },
      cel: (c) => {
        // the owner (behind the counter), entering on "puts"
        const oin = E.out(clamp((tc - tPuts + 0.1) / 0.45));
        if (oin > 0) { const f = OW12.at(tc); const r = drawActor(c, OWNER, f, ph, lerp(1250, OWX, oin), OWY, OWS); pocketPhone(c, r.wrR[0] + 6, r.wrR[1] - 30, f.rHead > 0.5 ? -0.3 : 0.2, 0.62, tc > tThr7 && tc < tYou7 ? 1 : 0, tc); if (tc > tYou7 + 0.05) for (let k = 0; k < 3; k++) sparkle(c, r.head[0] - 90 + k * 90, r.head[1] - 120 - (k % 2) * 30, 22, (tc - tYou7 - 0.1 - k * 0.1) / 0.5); }
        // the AI receptionist: rings, answers, keeps going through the night, books, passes the urgent one
        const answering = tc > tAns - 0.02; const talk = answering && !book && tc < tPuts - 0.4 ? 0.2 + 0.4 * Math.abs(Math.sin(tc * 15)) : 0.2;
        const arms = toss > 0 && toss < 1 ? [-170, -420, 120 + toss * 200, -560 - Math.sin(toss * PI) * 200] : urgIn >= 1 ? [-170, -420, 170, -500] : [-170, -400 + Math.sin(tc * 3) * 16, 170, -400 - Math.sin(tc * 3) * 16];
        mobile(c, MX, MY, MS, { ring, t: tc, screen: book ? 'book' : 'face', pick, booked, arms: [...arms, 'open', toss > 0 && toss < 0.6 ? 'grip' : 'open'], sq: 0.03 * pz + (tc > tAns - 0.02 && tc < tAns + 0.12 ? -0.08 : 0), f: { eo: 1, pop: ring ? 1.3 : 1, sm: ring ? 0.3 : 1, mo: ring ? 0.5 : talk, teeth: 1, lk: urgIn > 0 && urgIn < 1 ? [-0.6, -0.6] : toss > 0 ? [0.8, -0.3] : [0.3, 0] } });
        // its speech bubble with the owner's shop in it, on "business's name,"
        const bb = E.back(clamp((tc - tBizN + 0.04) / 0.2)) * (1 - clamp((tc - tDay + 0.1) / 0.15));
        if (bb > 0) local(c, 540, 420, 0, bb, () => { shape(ell(0, 0, 110, 84), WHITE); shape(poly([[-70, 46], [-40, 60], [-120, 110]], true, 0.4), WHITE); shopIcon(c, 0, -6, 0.9); });
        // the urgent call: a red one flies in on "puts", is tossed along a cord to the owner on "through", lands on "you."
        if (urgIn > 0 && toss < 1) {
          let p; if (toss <= 0) p = [lerp(-60, MX - 120, E.out(urgIn)), lerp(260, MY - 330, E.out(urgIn))];
          else { const a = [MX + 120, MY - 360], b = [OWX + 50, OWY - 520]; p = wirePt(a, b, -160, E.io(toss)); wire(c, a, [p[0], p[1]], -100 * toss, 4, P.coral); }
          call(c, p[0], p[1], 0.52, { t: tc, urgent: true, f: { eo: 1, pop: 1.2, sm: 0.2, mo: 0.4 } });
        }
      },
      fg: (c) => { c.save(); c.beginPath(); c.rect(-300, CT.counter - 30, 1700, 1600); c.clip(); blit(c, L.ct); c.restore(); },
      post: (c) => {
        // night dims the room a touch, the board and the phone's screen keep glowing
        if (nk > 0) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = `rgba(150,170,210,${0.35 * nk})`; c.fillRect(-200, -200, 1500, 2400); c.restore(); }
        // the crest: "Busier" lands on its word
        landWord(c, 'Busier', CARD.cx, CT.crest.y0 + 62, '600 54px "Instrument Sans"', '#16120f', tc - tBu + 0.03, { shadow: false });
        // the four lines: the lamp lights and a plug seats in its jack as each line lands; the words stay
        ROWS.forEach((rw, n) => {
          const [y0, y1] = CT.rows[n]; const ly = (y0 + y1) / 2; const on = clamp((tc - rw.t + 0.06) / 0.12);
          if (on > 0) { glow(c, Bd.x0 + 70, ly, 120, '#ffe08a', 0.7 * on); shape(ell(Bd.x0 + 70, ly, 22, 22), mix('#f6e2a0', '#fff6d0', on)); const pk = E.back(on); shape(rrect(Bd.x0 + 62, ly - 10 + (1 - pk) * 40, 16, 34, 4), P.gold); shape(rrect(Bd.x0 + 58, ly + 20 + (1 - pk) * 40, 24, 20, 6), INK); }
          for (const ln of rw.lines) for (const w of ln) landWord(c, w.text, w.x, w.y, w.font, w.col, tc - w.t, { shadow: false });
          const d = tc - rw.t; if (d > 0 && d < 0.5) for (let k = 0; k < 2; k++) sparkle(c, Bd.x1 - 40 - k * 50, y0 + 20 + k * 20, 18, (d - k * 0.1) / 0.45);
        });
      },
      irisAt: () => [480, 900],
    };
  };

  // -------------------------------------------------------------- 13 lockup
  const s13 = shotOf('lockup'); const LK = { x: CARD.cx, y: 720 };
  DRAW.lockup = (X) => {
    const { tc, t } = X; const life = t - s13.t0;
    return {
      cam: () => ({ cx: 540, cy: 960, z: 1 }),
      bg: (c) => { drawCard(c, L.card2); },
      cel: (c) => {
        const A = [170, 1070], Bp = [790, 1070]; wire(c, A, Bp, 26, 3);
        for (const x of [170, 790]) shape(ell(x, 1070, 9, 9), P.cream);
        const a = ((life * 0.32) % 1); const p = wirePt(A, Bp, 26, E.io(a)); call(c, p[0], p[1], 0.34, { t: tc, f: { eo: 1, sm: 1, mo: 0.2 } });
        for (let k = 0; k < 6; k++) { const per = 1.3, ph0 = (life - 0.3 - k * 0.22); const kk = ph0 - Math.floor(ph0 / per) * per; if (ph0 > 0) sparkle(c, [200, 760, 210, 750, 480, 480][k], [520, 540, 940, 930, 340, 1170][k], 22, kk / 0.6); }
      },
      postFilm: (o, uu) => {
        const k = clamp(life / 0.32); const s = lerp(0.84, 1, E.back(k)) * (1 + 0.006 * Math.sin(life * 2.4));
        o.save(); o.setTransform(uu, 0, 0, uu, 0, 0); o.globalAlpha = clamp(k * 2); lockup(o, LK.x, LK.y, s, life); o.restore();
      },
      dirt: 0.3,
    };
  };

  const KCW = [], LPW = [];
  {
    const o = { shadow: false }, og = { stroke: P.gold, sw: 2, shadow: false };
    KCW.push(...layoutLine(cc, [{ text: 'Almon', t: tAlm - 0.03, font: '700 86px "Cormorant Garamond"', col: P.ochreL, o: og }, { text: 'Strowger', t: tStr - 0.03, font: '700 86px "Cormorant Garamond"', col: P.ochreL, o: og }], KC.sign.y + 94, KC.sign.x + KC.sign.w / 2, 24, KC.sign.w - 80));
    KCW.push(...layoutLine(cc, [{ text: 'Kansas', t: tKan - 0.03, font: '600 50px "Oswald"', col: P.woodD, o }, { text: 'City.', t: tCity - 0.03, font: '600 50px "Oswald"', col: P.woodD, o }], KC.plate.y + 62, KC.plate.x + KC.plate.w / 2, 18, KC.plate.w - 50));
    const Sg = LP.sign;
    LPW.push(...layoutLine(cc, [{ text: 'La', t: tLa - 0.03, font: '600 58px "Oswald"', col: P.ink, o }, { text: 'Porte,', t: tPorte - 0.03, font: '600 58px "Oswald"', col: P.ink, o }], Sg.y + 68, Sg.x + Sg.w / 2, 16, Sg.w - 40));
    LPW.push(...layoutLine(cc, [{ text: 'Indiana,', t: tInd - 0.03, font: '600 58px "Oswald"', col: P.brickD, o }], Sg.y + 132, Sg.x + Sg.w / 2, 16, Sg.w - 40));
  }
  buildLesson(cc); buildRows(cc);

  // ================================================================ render one frame
  function setCam(c, cam) { c.setTransform(cam.z * u, 0, 0, cam.z * u, (540 - cam.cx * cam.z) * u, (960 - cam.cy * cam.z) * u); }
  function comp(cel, k, fi) { const m = [(hash(fi * 3 + k) - 0.5) * 2 * u, (hash(fi * 5 + k) - 0.5) * 2 * u]; sc.save(); sc.setTransform(1, 0, 0, 1, 0, 0); sc.shadowColor = 'rgba(20,10,5,0.32)'; sc.shadowBlur = 10 * u; sc.shadowOffsetX = 5 * u; sc.shadowOffsetY = 8 * u; sc.drawImage(cel, m[0], m[1]); sc.restore(); }
  // the dye bath: grey the picture by amt, multiply the tint into the whites, lift the blacks to the tone
  function dye(dst, src, T, amt) {
    dst.setTransform(1, 0, 0, 1, 0, 0); dst.globalCompositeOperation = 'source-over'; dst.globalAlpha = 1;
    if (!T || amt <= 0.001) { dst.filter = 'none'; dst.drawImage(src, 0, 0); return; }
    dst.filter = `grayscale(${amt.toFixed(3)}) contrast(${(1 + 0.12 * amt).toFixed(3)})`; dst.drawImage(src, 0, 0); dst.filter = 'none';
    dst.globalCompositeOperation = 'multiply'; dst.fillStyle = mixHex('#ffffff', T.hi, amt); dst.fillRect(0, 0, W, H);
    dst.globalCompositeOperation = 'screen'; dst.fillStyle = rgba(T.lo, 0.95 * amt); dst.fillRect(0, 0, W, H);
    dst.globalCompositeOperation = 'source-over';
  }
  // draw one shot at time t into dst (dyed); returns its draw object
  function drawShot(shot, i, t, dst) {
    const fi = shot.f0 + Math.floor(Math.max(0, i - shot.f0) / 2) * 2; const tc = fi / FPS;
    const ph = tl.ph(tc); const X = { i, fi, t, tc, ph, pz: pulse(ph), shot };
    const D = DRAW[shot.id](X); const cam = D.cam();
    sc.setTransform(1, 0, 0, 1, 0, 0); sc.globalAlpha = 1; sc.globalCompositeOperation = 'source-over'; sc.fillStyle = '#000'; sc.fillRect(0, 0, W, H);
    setCam(sc, cam); sc.imageSmoothingQuality = 'high'; use(sc); S.ink = 6.2 / cam.z; S.seed = fi; S.n = 0; S.boil = 0.8 / cam.z;
    D.bg(sc);
    const cel = (fn, k) => { cc.setTransform(1, 0, 0, 1, 0, 0); cc.clearRect(0, 0, W, H); setCam(cc, cam); use(cc); S.n = 1000 * k; fn(cc); use(sc); comp(celCv, k, fi); setCam(sc, cam); };
    if (D.cel) cel(D.cel, 1);
    if (D.fg) { setCam(sc, cam); D.fg(sc); }
    if (D.post) { setCam(sc, cam); D.post(sc); }
    // the dye: the counter blooms from the turn's red into full colour on "Busier"
    let T = SHOT_TINT[shot.id] ? TINT[SHOT_TINT[shot.id]] : null, amt = T ? 1 : 0;
    if (shot.id === 'counter') { T = TINT.red; amt = 1 - E.io(clamp((t - shot.t0 - 0.06) / 0.5)); }
    dye(dst, sceneCv, T, amt);
    return D;
  }

  function render(i, t) {
    const shot = shotAt(i);
    const D = drawShot(shot, i, t, tc2);
    let src = tintCv;
    // the wire wipe: the previous shot keeps playing to the right of a swinging cord, a spark running down it
    const wk = (t - shot.t0) / WIPE;
    if (WIPES.has(shot.id) && wk < 1 && shot.n > 0) {
      const prev = SHOTS[shot.n - 1]; drawShot(prev, i, t, pc);
      const e = E.io(clamp(wk)); const xf = lerp(-0.12, 1.12, e) * W, bow = (1 - e) * 0.08 * W;
      const front = new Path2D(); front.moveTo(xf - bow, 0); front.quadraticCurveTo(xf + bow, H / 2, xf - bow, H);
      pc.save(); pc.setTransform(1, 0, 0, 1, 0, 0); pc.beginPath(); pc.moveTo(-10, -10); pc.lineTo(xf - bow, -10); pc.quadraticCurveTo(xf + bow, H / 2, xf - bow, H + 10); pc.lineTo(-10, H + 10); pc.closePath(); pc.clip(); pc.drawImage(tintCv, 0, 0); pc.restore();
      pc.save(); pc.setTransform(1, 0, 0, 1, 0, 0); pc.lineCap = 'round'; pc.strokeStyle = '#120c08'; pc.lineWidth = 16 * u; pc.stroke(front); pc.strokeStyle = '#6e2a20'; pc.lineWidth = 8 * u; pc.stroke(front);
      const sy = clamp(e * 1.15) * H; const sx = (() => { const v = sy / H; return (1 - v) * (1 - v) * (xf - bow) + 2 * v * (1 - v) * (xf + bow) + v * v * (xf - bow); })();
      pc.globalCompositeOperation = 'screen'; const g = pc.createRadialGradient(sx, sy, 2, sx, sy, 90 * u); g.addColorStop(0, 'rgba(255,244,200,0.95)'); g.addColorStop(1, 'rgba(255,220,150,0)'); pc.fillStyle = g; pc.beginPath(); pc.arc(sx, sy, 90 * u, 0, TAU); pc.fill();
      pc.globalCompositeOperation = 'source-over'; pc.fillStyle = '#fff6d8'; pc.beginPath(); for (let k = 0; k < 10; k++) { const a = k / 10 * TAU + t * 20, rr = (k % 2 ? 10 : 26) * u; pc.lineTo(sx + Math.cos(a) * rr, sy + Math.sin(a) * rr); } pc.closePath(); pc.fill();
      pc.restore();
      src = prevCv;
    }
    if (raw) { out.setTransform(1, 0, 0, 1, 0, 0); out.drawImage(src, 0, 0); } else film(out, src, i, { dirt: D.dirt == null ? 1 : D.dirt });
    if (D.postFilm) { out.save(); if (WIPES.has(shot.id) && wk < 1) { const e = E.io(clamp(wk)); out.beginPath(); out.rect(0, 0, lerp(-0.12, 1.12, e) * W, H); out.clip(); } D.postFilm(out, u); out.restore(); }
  }
  return { render, SHOTS };
}
