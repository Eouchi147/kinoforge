// scene.js: "Ten cents in a garage" as a 1930s rubber-hose short in black and white (9:16, 30 fps).
// Every time below is looked up from ../timeline.json by word text and beat (w('converted', 0)), never typed in, so a
// re-voiced narration re-times the film. A word that cannot be found is logged loudly by tl.js (TIMELINE: ...).
// Drawings on twos (restarted at every cut), camera and film damage on ones. Engine copied from stories/dollar-shave.
//
// SHOTS (irises on chapter changes; cuts inside a beat land 3 frames before their word)
//  0 garage    0 .. "Hamilton"        Frame 0: a giant honey dip doughnut riding a car lift in an old repair bay, the roll-up
//                                     door flying open, glaze flying. A tyre rolls in and, in a puff, is "converted" into a
//                                     doughnut. The mug and both doughnuts cheer on "garage".
//  1 street    "Hamilton" .. beat 1   Outside: the converted garage, the old gas pump, mills over the bay; "Hamilton," and
//                                     "Ontario." land on a hanging card.
//  2 date      beat 1 .. "named"      Intertitle: a tear-off calendar sheds pages; "May" "17," "1964" land.
//  3 rink      "named" .. beat 2      The star skates in, stops in a spray on "hockey", grins on "star"; the "Tim Horton"
//                                     banner unrolls; pages flutter by on "weeks"; the silver cup drops into his hands on
//                                     "Stanley Cup"; press flashes and confetti.
//  4 price     beat 2 .. beat 3       On the counter: the mug slides onto a balance; "10 cents" card; the dime rolls in; the
//                                     doughnut lands on the other pan on "doughnut" and the balance levels: same price.
//  5 plant     beat 3 .. "made"       Night: the steam whistle blows on "Shift"; the gate opens; workers pour out.
//  6 night     "made" .. beat 4       The shop at night, workers at the counter; mugs clink on "instant", the room jolts on "hit".
//  7 operators beat 4 .. "Then"       Daytime: operators come and go through the door, the clock races, the mug sweats.
//  8 officer   "Then" .. beat 5       The officer walks in, tips his cap; "Ron Joyce" card; hangs his cap and pours.
//  9 map       beat 5 .. beat 6       The two water a map: shops sprout store by store; a chain links them on "chain".
// 10 lesson    beat 6 .. beat 7       Intertitle, two pages, with clocks keeping their own hours and a lit shop at night.
// 11 call      beat 7 .. "For"        Split screen: a worker calls after his shift; the trade's owner sleeps, phone ringing.
// 12 trades    "For" .. "Busier"      Three oval portraits open on "plumber", "electrician", "landscaper".
// 13 desk      "Busier" .. busier.ca  The plumber's office at night: the telephone answers at any hour, takes the call (the
//                                     caller in its bubble), books the job (Booked), sends the summary (a paper plane at dawn).
// 14 lockup    busier.ca .. end       The Busier lockup on a silver intertitle, crisp, held to the last frame.
import { S, use, TAU, clamp, lerp, smooth, hash, rot, n1, INK, WHITE, P, seg, line, shape, ell, spline, poly, rrect, star, fill, qcurve } from './ink.js';
import { POSE0, STAR, OFFICER, drawActor, walker, face, peakCap, hardHat } from './cast.js';
import { local, clock, phone, ledger, stamp, sun, moon, cloud, spark, impact, puff, sweat, takeLines, sparkle, dizzy, speedLines } from './props.js';
import { steam, mug, doughnut, coffeePot, dime, lift, balance, priceCard, trophy, stick, puck, whistle, flame, pressCam, swingDoor, shop, wateringCan, wallPhone, streetLamp, van } from './props2.js';
import { GA, ST, RK, PL, SP, MP, CL, DK, makeGarage, makeStreet, makeRink, makePlant, makeShop, makeMap, makeCall, makeDesk, blit, rgba } from './sets.js';
import { CARD, makeCard, drawCard, landWord, fitFont, lockup } from './cards.js';
import { makeFilm } from './film.js';

const FPS = 30, PI = Math.PI;
const E = {
  hold: (u) => (u >= 1 ? 1 : 0), lin: (u) => u, io: (u) => u * u * (3 - 2 * u), in: (u) => u * u, out: (u) => 1 - (1 - u) * (1 - u) * (1 - u),
  back: (u) => { const c = 2.2; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); },
};
class Tracks { // keyframe tracks, one per channel, so parts overlap (copied from stories/dollar-shave/video/scene.js)
  constructor(def) { this.def = def; this.tr = {}; }
  arr(k) { return this.tr[k] || (this.tr[k] = [[-10, this.def[k], 'hold']]); }
  val(k, t) { const a = this.tr[k]; if (!a) return this.def[k]; let i = a.length - 1; while (i > 0 && a[i][0] > t) i--; const k0 = a[i], k1 = a[i + 1]; if (!k1 || typeof k0[1] !== 'number' || typeof k1[1] !== 'number') return k0[1]; return k0[1] + (k1[1] - k0[1]) * E[k1[2]](clamp((t - k0[0]) / (k1[0] - k0[0]))); }
  cut(k, t) { const v = this.val(k, t); const a = this.arr(k); while (a.length > 1 && a[a.length - 1][0] >= t) a.pop(); return v; }
  set(t, vals) { for (const k in vals) { this.cut(k, t); this.arr(k).push([t, vals[k], 'hold']); } return this; }
  to(t, dur, vals, ease = 'io') { for (const k in vals) { if (typeof vals[k] !== 'number') { this.set(t, { [k]: vals[k] }); continue; } const v0 = this.cut(k, t); const a = this.arr(k); a.push([t, v0, 'hold']); a.push([t + dur, vals[k], ease]); } return this; }
  at(t) { const p = {}; for (const k in this.def) p[k] = this.val(k, t); return p; }
}
const k01 = (t, a, d) => clamp((t - a) / d);
const bump = (d, len = 0.2) => (d < 0 || d > len ? 0 : Math.sin(d / len * PI) * Math.exp(-d * 6));
const wob = (d, a = 1, f = 22, k = 6) => (d < 0 ? 0 : a * Math.exp(-d * k) * Math.cos(d * f));
const popIn = (t, t0, d = 0.28) => (t < t0 ? 0 : E.back(k01(t, t0, d)));

export function create(cv, W, H, q, tl) {
  const out = cv.getContext('2d'); const u = W / 1080; const raw = !!(q && q.get('raw'));
  const mk = () => { const c = new OffscreenCanvas(W, H); return [c, c.getContext('2d')]; };
  const [sceneCv, sc] = mk(), [celCv, cc] = mk();
  const kS = Math.min(1.45, 1.38 * u + 0.08);
  const L = { ga: makeGarage(kS), st: makeStreet(kS), rk: makeRink(kS), pl: makePlant(kS), day: makeShop(kS, false), night: makeShop(kS, true), map: makeMap(kS), call: makeCall(kS), desk: makeDesk(kS),
    card: makeCard(Math.min(1, u * 1.05 + 0.05)), silver: makeCard(Math.min(1, u * 1.05 + 0.05), 'silver') };
  const film = makeFilm(W, H);
  const w = tl.s, B = (i) => tl.B(i).start, DUR = tl.duration;
  const A3 = 0.1;

  // ---------------------------------------------------------------- the shot table
  const SHOTS = [
    ['garage', 0], ['street', w('hamilton', 0) - A3], ['date', B(1)], ['rink', w('named', 1) - A3], ['price', B(2)], ['plant', B(3)],
    ['night', w('made', 3) - A3], ['operators', B(4)], ['officer', w('then', 4) - A3], ['map', B(5)], ['lesson', B(6)], ['call', B(7)],
    ['trades', w('for', 7) - A3], ['desk', w('busier', 7) - A3], ['lockup', w('busier.ca', 7) - 0.08],
  ].map(([id, t0], n) => ({ id, n, t0, f0: Math.round(t0 * FPS) }));
  SHOTS.forEach((s, n) => { s.t1 = n + 1 < SHOTS.length ? SHOTS[n + 1].t0 : DUR + 1; });
  const SH = Object.fromEntries(SHOTS.map((s) => [s.id, s]));
  const IRIS_OUT = new Set(['street', 'rink', 'officer', 'map', 'lesson']);
  const IRIS_IN = new Set(['date', 'price', 'map', 'lesson', 'call', 'lockup']);
  const shotAt = (i) => { let s = SHOTS[0]; for (const x of SHOTS) if (i >= x.f0) s = x; return s; };

  // ---------------------------------------------------------------- shared helpers
  const pulse = (ph) => Math.pow(Math.max(0, Math.cos(TAU * ph)), 4);
  const F = (o = {}) => new Tracks({ ...POSE0, ...o });
  function shadowAt(c, x, y, wd, a = 0.3) { c.fillStyle = `rgba(10,10,10,${a})`; c.beginPath(); c.ellipse(x, y, wd, wd * 0.16, 0, 0, TAU); c.fill(); }
  function walkPose(p, ph, amt = 1, stride = 60) {
    const s = Math.sin(ph * TAU), cs = Math.cos(ph * TAU);
    p.flx = -70 + s * stride * amt; p.frx = 70 - s * stride * amt; p.fly = -Math.max(0, cs) * 40 * amt; p.fry = -Math.max(0, -cs) * 40 * amt; p.fla = -Math.max(0, cs) * 0.35 * amt; p.fra = Math.max(0, -cs) * 0.35 * amt;
    p.hy += -Math.abs(cs) * 10 * amt; p.lean += 0.06 * amt;
  }
  function multiples(c, n, fn) { for (let k = n; k >= 1; k--) { c.save(); c.globalAlpha = 0.16 + 0.12 * (n - k); fn(k / n); c.restore(); } fn(0); }
  function glowPool(c, x, y, r, a) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(255,253,244,${a})`); g.addColorStop(1, 'rgba(255,253,244,0)'); c.fillStyle = g; c.fillRect(x - r, y - r, 2 * r, 2 * r); c.restore(); }
  function beam(c, x0, x1, y0, dx, y1, a) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, `rgba(255,253,240,${a})`); g.addColorStop(1, 'rgba(255,253,240,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y0); c.lineTo(x1 + dx, y1); c.lineTo(x0 + dx, y1); c.closePath(); c.fill(); c.restore(); }
  function fgBand(c, Lr, y0) { c.save(); c.beginPath(); c.rect(-600, y0, 2400, 2400); c.clip(); blit(c, Lr); c.restore(); }
  function hangLamp(c, x, y, a, on = 1) { // a pendant lamp on its cord from the top, swinging by a
    const [lx, ly] = [x + Math.sin(a) * (y + 200), y]; line(seg(x, -200, lx, ly), S.ink * 0.8);
    if (on) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createLinearGradient(0, ly, 0, ly + 900); g.addColorStop(0, `rgba(255,253,240,${0.34 * on})`); g.addColorStop(1, 'rgba(255,253,240,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(lx - 50, ly + 40); c.lineTo(lx + 50, ly + 40); c.lineTo(lx + 330, ly + 900); c.lineTo(lx - 330, ly + 900); c.closePath(); c.fill(); c.restore(); }
    shape(poly([[lx - 20, ly - 20], [lx + 20, ly - 20], [lx + 74, ly + 40], [lx - 74, ly + 40]], true, 0.4), INK); shape(ell(lx, ly + 44, 30, 14), on ? P.glow : P.grey);
  }
  function confetti(c, t, t0, n, seed, x0 = -40, x1 = 1120) {
    if (t < t0) return; for (let k = 0; k < n; k++) { const d = t - t0 - hash(seed + k) * 0.8; if (d < 0) continue; const x = lerp(x0, x1, hash(seed * 3 + k)) + Math.sin(d * 3 + k) * 40, y = -40 + d * (260 + 160 * hash(k * 7)); if (y > 2000) continue;
      c.save(); c.translate(x, y); c.rotate(d * 5 + k); c.scale(1, Math.cos(d * 9 + k)); c.fillStyle = k % 3 ? WHITE : P.grey; c.fillRect(-9, -6, 18, 12); c.strokeStyle = INK; c.lineWidth = 2; c.strokeRect(-9, -6, 18, 12); c.restore(); }
  }
  function ribbon(c, x, y, wd, open) { // a hanging white title card on two cords, swinging in
    const k = E.back(clamp(open)); if (k <= 0) return; const sw = wob(open * 0.5, 0.06, 14, 4);
    c.save(); c.translate(x, y - (1 - k) * 260); c.rotate(sw);
    line(seg(-wd * 0.36, -400, -wd * 0.36, 0), S.ink * 0.8); line(seg(wd * 0.36, -400, wd * 0.36, 0), S.ink * 0.8);
    shape(rrect(-wd / 2, 0, wd, 140, 10), WHITE); line(rrect(-wd / 2 + 12, 12, wd - 24, 116, 6), S.ink * 0.5); c.restore();
  }
  // words set on a ribbon or card, landing on their word
  const fontP = (px, it = true) => `900 ${it ? 'italic ' : ''}${px}px "Playfair Display"`;

  const DRAW = {};
  // ================================================================ 0 garage (hook)
  {
    const tBeg = w('began', 0), tConv = w('converted', 0), tCar = w('car', 0), tRep = w('repair', 0), tGar = w('garage', 0), tHor = w('hortons', 0);
    const D = GA.door, LF = GA.lift; const T0 = -0.22; // frame 0 is just after the lift's jolt
    DRAW.garage = (X) => {
      const { tc, t, ph, pz } = X; const s1 = SH.street.t0;
      const op = Math.min(1, 0.58 + 0.42 * E.out(k01(tc, 0, 0.3))) - wob(tc - 0.3, 0.05, 26, 8);
      const dj = tc - T0; const h = 380 + 60 * Math.exp(-dj * 5) * Math.cos(dj * 16) + 10 * pz;
      const tyX = lerp(-260, 560, E.io(k01(tc, tBeg - 0.1, tConv - tBeg + 0.05)));
      return {
        cam: () => ({ cx: 540 + n1(t * 0.4, 2) * 4, cy: 960 + (tc > tGar ? 30 * smooth(k01(tc, tGar, 0.6)) : 0), z: (1.06 + 0.04 * smooth(tc / 2.5)) * (tc > tGar ? 1 - 0.06 * smooth(k01(tc, tGar - 0.05, 0.6)) : 1) + (tc < 0.25 ? 0.02 * Math.sin(tc * 60) * (1 - tc / 0.25) : 0) }),
        bg: (c) => {
          blit(c, L.ga);
          // the roll-up door: slats flying up into the housing (multiples while moving)
          const doorDraw = (bk) => { const bot = D.y + D.h * (1 - op) + bk * 160; if (bot <= D.y + 4) return; c.save(); c.beginPath(); c.rect(D.x, D.y, D.w, bot - D.y); c.clip(); c.fillStyle = P.steel; c.fillRect(D.x, D.y, D.w, bot - D.y); for (let y = bot; y > D.y; y -= 46) { c.fillStyle = 'rgba(255,255,255,0.12)'; c.fillRect(D.x, y - 44, D.w, 10); c.fillStyle = 'rgba(0,0,0,0.25)'; c.fillRect(D.x, y - 6, D.w, 6); } c.restore(); line(seg(D.x, bot, D.x + D.w, bot), S.ink * 1.6); };
          if (tc < 0.32) multiples(c, 2, (bk) => doorDraw(bk)); else doorDraw(0);
          beam(c, D.x, D.x + D.w, D.y + D.h, -380, 2100, 0.2 + 0.06 * op);
          shadowAt(c, LF.x, LF.y + 6, 230, 0.4); shadowAt(c, 780, 1300, 120, 0.3);
        },
        cel: (c) => {
          hangLamp(c, LF.x, 230, 0.06 * Math.sin(t * 2.2) + wob(dj, 0.12, 9, 2.5));
          lift(c, LF.x, LF.y, h);
          // the giant doughnut on the lift: jolted, glaze flying, a showman's grin
          const dTop = LF.y - h - 34; const sq = 0.12 * Math.exp(-dj * 7) * Math.cos(dj * 22) + 0.03 * pz;
          const spin = tc > tRep ? (tc - tRep) * 7 : tc * 0.6;
          doughnut(c, LF.x, dTop, 1.3, { sq, spin, drip: 1, t: tc, f: { eo: 1, pop: tc < 0.4 ? 1.25 : 1, sm: 1, mo: tc < 0.5 ? 0.6 : tc > tGar ? 0.7 : 0.25, teeth: 1, lk: [tc < tConv ? 0.6 : 0, 0], brL: 6, brR: 6 } });
          for (let k = 0; k < 9; k++) { const d = dj + 0.12 - hash(k) * 0.1; if (d < 0 || d > 0.9) continue; const a = -PI / 2 + (hash(k * 3) - 0.5) * 2.6, sp = 700 + 400 * hash(k * 5); const x = LF.x + Math.cos(a) * sp * d, y = dTop - 120 + Math.sin(a) * sp * d + 1400 * d * d; shape(spline([[x, y - 18], [x + 10, y + 4], [x, y + 14], [x - 10, y + 4]], true, 0.5), WHITE); }
          if (dj < 0.3) { impact(c, LF.x - 190, dTop + 10, dj / 0.3, 1.3); impact(c, LF.x + 190, dTop + 10, dj / 0.3, 1.3); }
          // the tyre rolls in and is converted in a puff
          if (tc < tConv + 0.06 && tc > tBeg - 0.1) { const rotA = tyX / 110; local(c, tyX, 1330, rotA, 1, () => { shape(ell(0, -110, 112, 112), INK); shape(ell(0, -110, 56, 56), P.grey); for (let k = 0; k < 5; k++) { const a = k / 5 * TAU; line(seg(Math.cos(a) * 20, -110 + Math.sin(a) * 20, Math.cos(a) * 52, -110 + Math.sin(a) * 52), S.ink * 1.2); } for (let k = 0; k < 16; k++) { const a = k / 16 * TAU; line(seg(Math.cos(a) * 92, -110 + Math.sin(a) * 92, Math.cos(a) * 108, -110 + Math.sin(a) * 108), S.ink * 1.1, P.greyD); } }); speedLines(c, tyX - 420, 1220, tyX - 130, 1220, 5, 160, 3); }
          const dc = tc - tConv;
          if (dc > -0.04 && dc < 0.7) for (let k = 0; k < 7; k++) { const a = k / 7 * TAU; cloud(c, 560 + Math.cos(a) * 90 * (0.6 + dc), 1220 + Math.sin(a) * 60 * (0.6 + dc), 80 * (1 - dc / 0.7) + 20, 11 + k, WHITE, 8); }
          if (dc > 0.12) { // the small doughnut it became hops over beside the mug
            const k = E.io(k01(tc, tConv + 0.12, Math.max(0.3, tRep - tConv))); const x = lerp(560, 600, k), y = 1330 - Math.sin(k * PI) * 160; const land = tc - (tConv + 0.12 + Math.max(0.3, tRep - tConv));
            doughnut(c, x, y, 0.5, { sq: bump(land, 0.25) * 0.2 - (k < 1 ? 0.08 * Math.sin(k * PI) : 0), spin: tc * 3, t: tc, f: { eo: 1, sm: 1, mo: tc > tGar ? 0.7 : 0.2, teeth: 1, lk: [0.4, -0.3], pop: dc < 0.4 ? 1.3 : 1 } });
          }
          // the mug: startled at frame 0, then delighted, arms up on "garage"
          const cheer = k01(tc, tGar - 0.1, 0.2);
          const arms = tc < 0.5 ? [[-150, -330, 'open'], [150, -330, 'open']] : cheer > 0 ? [[lerp(-120, -140, cheer), lerp(-60, -330, cheer), 'open'], [lerp(120, 150, cheer), lerp(-60, -330, cheer), 'open']] : [[-120, -60, 'open'], [130, -90 - 30 * Math.sin(tc * 8), 'point']];
          mug(c, 800, 1310 - (tc < 0.3 ? 60 * Math.sin((tc / 0.3) * PI) : bump(tc - tGar, 0.3) * 60), 0.88, { steam: 1, t: tc, sq: 0.04 * pz, arms, f: { eo: 1, pop: tc < 0.4 ? 1.5 : 1, pup: tc < 0.4 ? 0.6 : 1, mo: tc < 0.4 ? 0.9 : cheer > 0 ? 0.6 : 0.2, sm: tc < 0.4 ? 0 : 1, teeth: tc < 0.4 ? 0 : 1, lk: [-0.7, -0.6], brL: tc < 0.4 ? 14 : 4, brR: tc < 0.4 ? 14 : 4 } });
          if (tc > tCar && tc < tGar + 0.6) for (let k = 0; k < 3; k++) sparkle(c, [260, 470, 360][k], [520, 560, 400][k], 34, (tc - tCar - k * 0.15) / 0.5);
        },
        fg: (c) => { // foreground, out of focus a little: the garage's own oil can and toolbox, left from the repair days
          c.save(); c.filter = `blur(${(2.5 * u).toFixed(1)}px)`;
          local(c, 110, 1930, -0.08, 1.05, () => { shape(poly([[-80, 0], [80, 0], [60, -170], [-60, -170]], true, 0.6), P.greyD); shape(poly([[-20, -170], [20, -170], [10, -230], [-10, -230]], true, 0.4), P.steel); shape(poly([[40, -120], [210, -250], [220, -236], [56, -96]], true, 0.4), P.steel); line(qcurve(-60, -140, -130, -80, -60, -30), S.ink * 3); });
          local(c, 980, 1940, 0.04, 1.0, () => { shape(rrect(-170, -150, 340, 150, 10), P.wood); shape(rrect(-180, -190, 360, 50, 10), P.woodD); line(qcurve(-60, -190, 0, -260, 60, -190), S.ink * 3); fill(rrect(-30, -130, 60, 24, 4), P.steel); });
          c.restore();
        },
        irisAt: () => [LF.x, 700],
      };
    };
  }
  // ================================================================ 1 street: Hamilton, Ontario.
  {
    const tHam = w('hamilton', 0), tOnt = w('ontario', 0); const S0 = ST.shop;
    DRAW.street = (X) => {
      const { tc, t, ph, pz } = X; const t0 = SH.street.t0;
      return {
        cam: () => ({ cx: 540, cy: 900 - 30 * smooth(k01(tc, t0, 2)), z: 1.0 + 0.05 * smooth(k01(tc, t0, 2)) }),
        bg: (c) => {
          blit(c, L.st);
          for (let k = 0; k < 6; k++) { const x0 = [-60, 60, 700, 820, 960, 1120][k], top = 700 - [420, 330, 460, 380, 300, 360][k]; for (let j = 0; j < 4; j++) { const a = (tc * 0.25 + j / 4 + k * 0.13) % 1; c.save(); c.globalAlpha = 0.55 * (1 - a); cloud(c, x0 + a * 260, top - 40 - a * 200, 30 + a * 70, k * 10 + j, P.tan, 8); c.restore(); } }
          // the bay window, lit: the counter inside, the mug and the doughnut waving
          const bx = S0.x + 60, by = S0.y + 230; c.save(); c.beginPath(); c.rect(bx, by, 420, 460); c.clip();
          c.fillStyle = P.paper; c.fillRect(bx, by, 420, 460); glowPool(c, bx + 210, by + 160, 300, 0.5); c.fillStyle = P.wood; c.fillRect(bx, by + 330, 420, 130); line(seg(bx, by + 330, bx + 420, by + 330), S.ink);
          mug(c, bx + 130, by + 330, 0.5, { t: tc, steam: 0.8, sq: 0.05 * pz, arms: [[-120, -60], [140, -300 - 30 * Math.sin(tc * 9), 'open']], f: { eo: 1, sm: 1, mo: 0.3, teeth: 1 } });
          doughnut(c, bx + 300, by + 330, 0.42, { spin: tc * 2, t: tc, sq: 0.06 * pulse(ph + 0.5), f: { eo: 1, sm: 1, mo: 0.3, teeth: 1 } });
          c.restore(); for (let k = 1; k < 3; k++) line(seg(bx + k * 140, by, bx + k * 140, by + 460), S.ink * 1.1); line(rrect(bx, by, 420, 460, 2), S.ink * 1.4);
          // the doughnut painted on the sign board, its glaze glinting
          doughnut(c, S0.x + 330, S0.y + 168, 0.3, { spin: tc * 1.5, t: tc });
        },
        cel: (c) => {
          // a rounded sedan parked at the curb, idling (its exhaust puffs on the pulse)
          local(c, 640, 1600, 0, 1.25, () => { const b = 3 * pz; c.translate(0, -b); shape(spline([[-260, -40], [-250, -120], [-150, -150], [-90, -240], [90, -240], [160, -150], [260, -120], [270, -40]]), P.greyD); for (const wx of [-60, 60]) fill(rrect(wx - 50, -224, 100, 70, 14), P.night); line(seg(-250, -96, 262, -96), S.ink * 0.8, P.paper); shape(rrect(-280, -52, 70, 26, 10), P.paper); shape(rrect(212, -52, 70, 26, 10), P.paper); c.translate(0, b); for (const wx of [-160, 160]) { shape(ell(wx, -30, 56, 56), INK); shape(ell(wx, -30, 26, 26), P.paper); } });
          for (let k = 0; k < 3; k++) { const a = ((tc * 1.6 + k / 3) % 1); c.save(); c.globalAlpha = 0.6 * (1 - a); cloud(c, 980 + a * 120, 1560 - a * 80, 16 + a * 40, k + 7, P.paper, 7); c.restore(); }
          for (let k = 0; k < 3; k++) { const x = ((tc - t0) * 140 * (k % 2 ? -1 : 1) + [100, 900, 500][k] + 1400) % 1400 - 160; walker(c, x, 1330, 0.78, k + 2, (tc - t0) * 9 + k, { dir: k % 2 ? -1 : 1, joy: 0.7 }); }
        },
        cel2: (c) => {
          ribbon(c, CARD.cx, 360, 640, k01(tc, tHam - 0.2, 0.35));
          const f1 = fitFont(c, 'Hamilton, Ontario.', '900 italic', 'Playfair Display', 74, 560); c.font = f1;
          const wH = c.measureText('Hamilton, ').width, wO = c.measureText('Ontario.').width; const x0 = CARD.cx - (wH + wO) / 2;
          const sw = wob(k01(tc, tHam - 0.2, 0.35) * 0.5, 0.06, 14, 4);
          c.save(); c.translate(CARD.cx, 360); c.rotate(sw); c.translate(-CARD.cx, -360);
          landWord(c, 'Hamilton,', x0, 456, f1, INK, tc - tHam, { align: 'left', shadow: false }); landWord(c, 'Ontario.', x0 + wH, 456, f1, INK, tc - tOnt, { align: 'left', shadow: false });
          c.restore();
        },
        irisAt: () => [S0.x + 270, S0.y + 400],
      };
    };
  }
  // ================================================================ 2 date card: May 17, 1964
  {
    const tMay = w('may', 1), t17 = w('17', 1), t64 = w('1964', 1); const PX = CARD.cx, PY = 520, PW = 420, PHt = 450;
    const page = (c, x, y, a, sy) => { c.save(); c.translate(x, y); c.rotate(a); c.scale(1, sy); shape(rrect(-PW / 2, 0, PW, PHt, 10), WHITE); fill(rrect(-PW / 2, 0, PW, 110, 10), P.greyD); fill(rrect(-PW / 2, 60, PW, 50, 0), P.greyD); line(seg(-PW / 2, 110, PW / 2, 110), S.ink); c.restore(); };
    DRAW.date = (X) => {
      const { tc, t } = X; const t0 = SH.date.t0;
      return {
        cam: () => ({ cx: 540 + n1(t * 0.5, 1) * 3, cy: 960 + n1(t * 0.4, 5) * 3, z: 1 + 0.03 * smooth(k01(tc, t0, 3)) }),
        bg: (c) => { drawCard(c, L.card); },
        cel: (c) => {
          // the pad: a stack under the top page, two rings
          for (let k = 3; k >= 1; k--) { c.save(); c.translate(k * 4, k * 5); shape(rrect(PX - PW / 2, PY, PW, PHt, 10), P.paper); c.restore(); }
          page(c, PX, PY, 0, 1);
          // pages ripping off and flying away until "May"
          const n = 6, span = Math.max(0.6, tMay - t0 - 0.1);
          for (let k = 0; k < n; k++) { const tr = t0 + k * span / n; const d = tc - tr; if (d < 0) { if (k === 0 || tc >= t0) {} continue; } if (d > 1.2) continue; c.save(); c.globalAlpha = clamp(1.4 - d); page(c, PX + d * 900 * (k % 2 ? 1 : 0.7), PY - d * 1000 + d * d * 600, d * (k % 2 ? 2.5 : 3.2), Math.cos(d * 4)); c.restore(); }
          for (const dx of [-110, 110]) { shape(ell(PX + dx, PY - 6, 22, 22), P.grey); line(qcurve(PX + dx - 14, PY + 10, PX + dx, PY - 40, PX + dx + 14, PY + 10), S.ink * 1.6); }
          landWord(c, 'May', PX, PY + 92, fontP(78), WHITE, tc - tMay, { shadow: false });
          landWord(c, '17,', PX + 10, PY + 360, fontP(240, false), INK, tc - t17, { shadow: true });
          landWord(c, '1964', PX, 1160, fontP(140), WHITE, tc - t64, { shadow: false }); line(seg(PX - 150, 1196, PX + 150, 1196), S.ink * 0.5, WHITE);
        },
        irisAt: () => [PX, PY + 240],
      };
    };
  }
  // ================================================================ 3 rink: the star and the cup
  {
    const tNam = w('named', 1), tHoc = w('hockey', 1), tSta = w('star', 1), tTim = w('tim', 1), tWee = w('weeks', 1), tWon = w('won', 1), tStan = w('stanley', 1), tCup = w('cup', 1), tTor = w('toronto', 1), tMap = w('maple', 1), tLea = w('leafs', 1);
    const SX = 470, SY = 1320, SS = 0.78;
    const FS = F({ lean: 0.3, rx: 190, ry: -470, lx: 70, ly: -520, rp: 'grip', lp: 'grip', cam: 0, lookX: 700, lookY: -760, flx: -120, frx: 100, sm: 0.6, bob: 0.6 });
    FS.to(tHoc - 0.06, 0.1, { lean: -0.22, flx: -170, frx: 150, pop: 1.2 }, 'out').to(tHoc + 0.12, 0.3, { lean: 0.02, flx: -90, frx: 90, pop: 1, rx: 260, ry: -560 });
    FS.to(tSta - 0.08, 0.16, { cam: 1, sm: 1, teeth: 1, mo: 0.5, brL: 10, brR: 4, baL: 0.4 }, 'back').set(tSta + 0.1, { wink: 1 }).set(tSta + 0.45, { wink: 0 });
    FS.to(tWee - 0.05, 0.2, { cam: 0, lookX: 1100, lookY: -800, mo: 0.2, sm: 0.4 });
    FS.to(tWon - 0.1, 0.18, { lx: -190, ly: -930, rx: 190, ry: -930, lp: 'open', rp: 'open', cam: 0, lookX: 0, lookY: -2400, pop: 1.3, mo: 0.8, sm: 0.3, teeth: 0 }, 'back');
    FS.to(tStan + 0.06, 0.16, { lx: 150, ly: -700, rx: 360, ry: -700, lp: 'grip', rp: 'grip', cam: 1, pop: 1.1, mo: 0.9, sm: 1, teeth: 1, ts: 0.9, lean: -0.08 }, 'out').to(tStan + 0.24, 0.2, { ts: 1 });
    FS.to(tTor - 0.06, 0.22, { ly: -800, ry: -820, lean: -0.14, mo: 0.6 }, 'back');
    const flashes = [tCup, tTor, tMap, tLea];
    DRAW.rink = (X) => {
      const { tc, t, ph, pz } = X; const t0 = SH.rink.t0;
      const glide = E.out(k01(tc, tNam - 0.15, Math.max(0.3, tHoc - tNam + 0.1))); const x = lerp(-320, SX, glide);
      const cupK = k01(tc, tStan - 0.35, 0.42);
      return {
        cam: () => ({ cx: 540 + (x - SX) * 0.15, cy: 940 - 30 * smooth(k01(tc, tWon, 1)), z: 1.02 + 0.05 * smooth(k01(tc, tWon, 1.2)) + (tc > tStan && tc < tStan + 0.25 ? 0.02 * Math.sin((tc - tStan) * 60) : 0) }),
        bg: (c) => {
          blit(c, L.rk);
          for (let k = 0; k < 4; k++) { const lx = 120 + k * 280; glowPool(c, lx, 160, 260, 0.25); shape(ell(lx, 150, 50, 18), P.glow); }
          // hats tossed up from the stands after "won"
          if (tc > tWon) for (let k = 0; k < 14; k++) { const d = tc - tWon - hash(k) * 0.6; if (d < 0 || d > 1.4) continue; const hx = 60 + hash(k * 3) * 960, hy = 900 - (900 * d - 700 * d * d); local(c, hx, hy, d * 6 + k, 0.5, () => shape(spline([[-60, 0], [-40, -50], [40, -50], [60, 0], [90, 6], [-90, 6]]), k % 2 ? P.greyD : P.tan)); }
          shadowAt(c, x, SY + 6, 180, 0.28);
        },
        cel: (c) => {
          const p = FS.at(tc);
          if (glide < 1) { walkPose(p, (tc - t0) * 1.3, 0.8, 70); }
          const st = drawActor(c, STAR, p, ph, x, SY, SS, [Math.sin(tc * 9) * 6, 0]);
          // the stick until he drops it, then it lies on the ice
          if (tc < tWon - 0.1) stick(c, st.wr[0], st.wr[1], 1.15, 0.8);
          else { const d = tc - tWon + 0.1; const k = clamp(d / 0.3); stick(c, lerp(st.wr[0], SX + 120, k), lerp(st.wr[1], SY - 20, k) - Math.sin(k * PI) * 80, lerp(1.15, 0.05, k) + wob(d - 0.3, 0.1, 30), 0.8); }
          // the snap shot on "hockey": the puck flies out of frame
          const dp = tc - tHoc; if (dp < 0) puck(c, x + 300, SY - 6, 0.8); else if (dp < 0.5) { puck(c, x + 300 + dp * 2200, SY - 6 - dp * 900, 0.8); speedLines(c, x + 260, SY + 40, x + 300 + dp * 2200, SY - dp * 900, 4, 40, 7); }
          // ice spray on the stop
          if (dp > 0 && dp < 0.6) for (let k = 0; k < 14; k++) { const a = -PI + 0.2 + hash(k) * 1.2; const sp = 300 + 500 * hash(k * 3); const px = x - 80 + Math.cos(a) * sp * dp, py = SY - 10 + Math.sin(a) * sp * dp + 900 * dp * dp; shape(star(px, py, 14 * (1 - dp), 5, 4), WHITE); }
          if (dp > 0 && dp < 0.5) puff(c, x - 140, SY - 30, dp / 0.5, 2);
          // the star's glint on "star"
          const ds = tc - tSta; if (ds > -0.05 && ds < 0.6) { const k = Math.sin(clamp((ds + 0.05) / 0.65) * PI); shape(star(st.head[0] + 120, st.head[1] - 90, 70 * k + 4, 24 * k + 2, 5, ds * 3), WHITE); }
          // the cup drops in and is caught, then held high and shining
          if (cupK > 0) { const hx = (st.wr[0] + st.wl[0]) / 2 + 20, hy = Math.max(st.wr[1], st.wl[1]) + 70; const fall = E.in(cupK); const cy = lerp(-300, hy, fall); const land = tc - (tStan + 0.07);
            trophy(c, hx, cupK < 1 ? cy : hy, 0.56, { a: cupK < 1 ? (1 - cupK) * 0.8 : wob(land, 0.12, 20), f: { eo: 1, sm: 1, mo: land > 0 ? 0.5 : 0, teeth: 1, pop: land > 0 && land < 0.3 ? 1.3 : 1 }, shine: tc > tTor, t: tc });
            if (land > 0 && land < 0.3) impact(c, hx, hy - 180, land / 0.3, 1.6); }
          // pages fluttering past on "weeks"
          if (tc > tWee - 0.05 && tc < tWon + 0.4) for (let k = 0; k < 6; k++) { const d = tc - tWee - k * 0.08; if (d < 0) continue; const px = 1150 - d * 1500, py = 560 + k * 60 + Math.sin(d * 8 + k) * 30; if (px < -150) continue; local(c, px, py, Math.sin(d * 6 + k) * 0.6, 0.35, () => { shape(rrect(-100, 0, 200, 230, 8), WHITE); fill(rrect(-100, 0, 200, 50, 8), INK); }); }
        },
        cel2: (c) => {
          // the name banner unrolls from the rafters
          const bk = E.back(k01(tc, tTim - 0.2, 0.32)); if (bk > 0) { const bw = 620, bh = 150 * bk; line(seg(CARD.cx - 250, 0, CARD.cx - 250, 330), S.ink); line(seg(CARD.cx + 250, 0, CARD.cx + 250, 330), S.ink); shape(rrect(CARD.cx - bw / 2 - 20, 316, bw + 40, 26, 10), P.greyD); if (bh > 4) { shape(rrect(CARD.cx - bw / 2, 330, bw, bh, 6), WHITE); line(rrect(CARD.cx - bw / 2 + 12, 342, bw - 24, Math.max(1, bh - 24), 4), S.ink * 0.5); shape(rrect(CARD.cx - bw / 2 - 20, 330 + bh - 10, bw + 40, 24, 10), P.greyD); }
            if (bk > 0.7) landWord(c, 'Tim Horton', CARD.cx, 432, fitFont(c, 'Tim Horton', '900 italic', 'Playfair Display', 92, 540), INK, tc - tTim, { shadow: false }); }
          // press photographers in the foreground corners, flash pans firing
          const fl = (k) => { let f = 0; for (const tf of flashes) { const d = tc - tf - k * 0.06; if (d > 0 && d < 0.35) f = Math.max(f, 1 - d / 0.35); } return f; };
          if (tc > tWon) { pressCam(c, 70, 1760, 0.95, fl(0)); local(c, 1010, 1760, 0, -1, () => {}); c.save(); c.translate(1010, 0); c.scale(-1, 1); pressCam(c, 0, 1760, 0.95, fl(1)); c.restore(); }
          confetti(c, tc, tTor - 0.1, 40, 21);
        },
        post: (c) => { let f = 0; for (const tf of flashes) { const d = tc - tf; if (d > 0 && d < 0.12) f = Math.max(f, 1 - d / 0.12); } if (f > 0) { c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = `rgba(255,255,255,${0.35 * f})`; c.fillRect(0, 0, W, H); c.restore(); } },
        irisAt: () => [SX, 760],
      };
    };
  }
  // ================================================================ 4 price: the balance on the counter
  {
    const tCof = w('coffee', 2), tCost = w('cost', 2), tTen = w('10 cents', 2), tSo = w('so', 2), tHon = w('honey', 2), tDo = w('doughnut', 2);
    const BX = 480, BY = SP.counter, BS = 0.72;
    DRAW.price = (X) => {
      const { tc, t, ph, pz } = X; const t0 = SH.price.t0;
      const mugLand = tCost; const dLand = tDo - 0.02;
      let tilt = 0; if (tc > mugLand) tilt = -0.2 + wob(tc - mugLand, 0.08, 16, 4); if (tc > dLand) tilt = -0.2 * (1 - E.back(k01(tc, dLand, 0.35))) + wob(tc - dLand - 0.35, 0.04, 16, 4);
      return {
        cam: () => ({ cx: 500, cy: 900, z: 1.3 + 0.04 * smooth(k01(tc, t0, 3.5)) }),
        bg: (c) => { blit(c, L.day); beam(c, SP.win.x, SP.win.x + SP.win.w, SP.win.y + SP.win.h, -500, 1900, 0.16); shadowAt(c, BX, BY + 2, 120, 0.35); },
        cel: (c) => {
          const pans = balance(c, BX, BY, BS, tilt);
          // the mug slides down the counter (diner style), hops onto the left pan on "cost"
          const sk = E.out(k01(tc, tCof - 0.3, Math.max(0.3, tCost - tCof))); let mx, my;
          if (tc < tCost - 0.2) { mx = lerp(1100, pans[0][0] + 260, sk); my = BY; } else { const k = k01(tc, tCost - 0.2, 0.2); mx = lerp(pans[0][0] + 260, pans[0][0], E.io(k)); my = lerp(BY, pans[0][1], E.in(k)) - Math.sin(k * PI) * 120; }
          if (tc >= tCost) { mx = pans[0][0]; my = pans[0][1]; }
          if (tc > tCof - 0.3 && tc < tCost - 0.2) speedLines(c, mx + 60, my - 50, mx + 360, my - 50, 4, 90, 5);
          mug(c, mx, my, 0.42, { t: tc, steam: 1, sq: bump(tc - tCost, 0.25) * 0.25, tilt: tc < tCost - 0.2 ? -0.15 * (1 - sk) : 0, f: { eo: 1, sm: 0.8, mo: 0.2, lk: [tilt < -0.1 ? -0.4 : 0.6, 0.3], teeth: 1, brL: tc > tTen ? 8 : 0 } });
          // the dime rolls in along the counter and spins down on "10 cents"
          const dk = k01(tc, tTen - 0.45, 0.42); if (dk > 0) { const dx = lerp(-60, BX - 150, E.out(dk)); const sp = tc < tTen ? 0 : (tc - tTen) * (14 - Math.min(12, (tc - tTen) * 9)); const settle = clamp((tc - tTen) / 1.2); dime(c, dx, BY - 56 + settle * 40, 0.36, { spin: sp + settle * PI / 2 * (1 - settle), a: tc < tTen ? dx / 40 : 0, f: { eo: 1, sm: 1, mo: 0.2 } }); }
          // the honey dip doughnut bounces in and lands on the right pan on "doughnut"
          if (tc > tHon - 0.3) { const k = k01(tc, tHon - 0.3, dLand - tHon + 0.3); let x = lerp(1050, pans[1][0], E.io(k)), y = lerp(BY, pans[1][1], k) - Math.abs(Math.sin(k * PI * 2.5)) * 160 * (1 - k * 0.5); if (tc >= dLand) { x = pans[1][0]; y = pans[1][1]; }
            doughnut(c, x, y, 0.4, { spin: tc * 4, t: tc, drip: 1, sq: bump(tc - dLand, 0.25) * 0.25, f: { eo: 1, sm: 1, mo: tc > dLand ? 0.5 : 0.2, teeth: 1, lk: [-0.5, 0] } }); }
          // the two price cards drop in on their words
          const card = (x, t1) => { const k = E.back(k01(tc, t1 - 0.12, 0.3)); if (k <= 0) return; priceCard(c, x, lerp(160, 440, k), 0.78, '10 cents', { a: wob(tc - t1, 0.08, 12, 3) }); };
          card(pans[0][0] - 20, tTen); card(pans[1][0] + 20, tDo);
          if (tc > dLand && tc < dLand + 0.6) for (let k = 0; k < 3; k++) sparkle(c, BX + (k - 1) * 160, BY - 470 * BS - 60 - (k % 2) * 40, 30, (tc - dLand - k * 0.1) / 0.5);
        },
        irisAt: () => [BX, 900],
      };
    };
  }
  // ================================================================ 5 plant: the shift lets out
  {
    const tShi = w('shift', 3), tWor = w('workers', 3), tSte = w('steel', 3), tPla = w('plants', 3);
    const G = PL.gate; const WK = Array.from({ length: 11 }, (_, k) => ({ x0: G.x + 50 + hash(k * 7 + 1) * (G.w - 100), x1: 60 + hash(k * 11 + 3) * 960, t: tWor - 0.25 + k * 0.16 + hash(k) * 0.1, n: k + 3 }));
    DRAW.plant = (X) => {
      const { tc, t, ph, pz } = X; const t0 = SH.plant.t0;
      const blow = tc > tShi - 0.08 ? 1 - smooth(k01(tc, tWor + 0.6, 0.4)) : 0; const gate = E.out(k01(tc, tWor - 0.4, 0.4));
      return {
        cam: () => ({ cx: 540, cy: 980 - 70 * smooth(k01(tc, tSte - 0.2, 0.8)), z: 1.0 + 0.04 * smooth(k01(tc, t0, 4)) + (blow > 0.5 && tc < tShi + 0.3 ? 0.015 * Math.sin(tc * 70) : 0) }),
        bg: (c) => {
          blit(c, L.pl);
          const fl = 1 + 0.6 * smooth(k01(tc, tSte - 0.1, 0.3)) * (1 - 0.4 * smooth(k01(tc, tPla + 0.4, 0.6)));
          for (const [k, [x, wd, h]] of PL.stacks.entries()) { const top = PL.ground - 240 - h; glowPool(c, x, top, 200 * fl, 0.35); flame(c, x, top - 6, wd * 1.1, (150 + 40 * Math.sin(tc * 5 + k)) * fl, tc, k * 3); for (let j = 0; j < 3; j++) { const a = (tc * 0.3 + j / 3 + k * 0.2) % 1; c.save(); c.globalAlpha = 0.5 * (1 - a); cloud(c, x + a * 200, top - 120 - a * 300, 40 + a * 90, k * 9 + j, P.greyD, 8); c.restore(); } }
          if (tc > tSte) for (let k = 0; k < 12; k++) { const x = PL.stacks[k % 4][0], top = PL.ground - 240 - PL.stacks[k % 4][2]; const d = (tc - tSte - hash(k) * 0.5); spark(c, x, top - 40, -PI / 2 + (hash(k * 3) - 0.5) * 1.6, 300 * Math.sqrt(clamp(d / 0.6)), d / 0.6); }
          whistle(c, 250, 820, 0.9, blow, tc);
          // the gate leaves swing open
          for (const sd of [-1, 1]) { const hx = sd < 0 ? G.x : G.x + G.w, wd = G.w / 2 * (1 - gate * 0.85); c.save(); c.translate(hx, PL.ground); c.scale(sd < 0 ? 1 : -1, 1); c.fillStyle = 'rgba(0,0,0,0)'; for (let x = 0; x < wd; x += 30) line(seg(x, 0, x, -440), S.ink * 1.1, P.grey); line(seg(0, -440, wd, -440), S.ink * 2, P.grey); line(seg(0, -220, wd, -220), S.ink * 1.6, P.grey); line(seg(0, 0, wd, -440), S.ink * 1.2, P.grey); c.restore(); }
        },
        cel: (c) => {
          const list = WK.map((m) => { const k = k01(tc, m.t, 2.4); return { m, k }; }).filter((o) => o.k > 0).sort((a, b) => a.k - b.k);
          for (const { m, k } of list) { const e = E.in(k) * 0.5 + k * 0.5; const y = lerp(PL.ground + 10, 1900, e), s = lerp(0.36, 1.25, e), x = lerp(m.x0, m.x1, e); walker(c, x, y, s, m.n, (tc - m.t) * 10, { kind: 'worker', joy: 0.8, look: [0, 0.2] }); }
        },
        irisAt: () => [540, 900],
      };
    };
  }
  // ================================================================ 6 night: an instant hit
  {
    const tMade = w('made', 3), tIns = w('instant', 3), tHit = w('hit', 3);
    const XS = [210, 400, 590, 780];
    DRAW.night = (X) => {
      const { tc, t, ph, pz } = X; const dh = tc - tHit;
      const shake = dh > 0 && dh < 0.4 ? Math.sin(dh * 70) * 12 * (1 - dh / 0.4) : 0;
      return {
        cam: () => ({ cx: 540 + shake, cy: 980 + shake * 0.5, z: 1.04 - (dh > 0 ? 0.03 * smooth(dh / 0.5) : 0) }),
        bg: (c) => {
          blit(c, L.night);
          c.save(); c.beginPath(); c.rect(SP.win.x, SP.win.y, SP.win.w, SP.win.h); c.clip(); for (let k = 0; k < 5; k++) { const x = SP.win.x - 80 + ((tc * 110 + k * 120) % 560); walker(c, x, SP.win.y + SP.win.h - 30, 0.32, k + 1, tc * 9 + k, { kind: 'worker', joy: 0.8 }); } c.fillStyle = 'rgba(10,10,10,0.45)'; c.fillRect(SP.win.x, SP.win.y, SP.win.w, SP.win.h); c.restore();
          for (let k = 0; k < 5; k++) { const jump = dh > 0 ? bump(dh - k * 0.03, 0.3) * 40 : 0; local(c, 312 + k * 58, 700 - jump, 0, 1, () => {}); }
        },
        cel: (c) => {
          hangLamp(c, 300, 230, 0.04 * Math.sin(t * 1.7), 1); hangLamp(c, 760, 230, 0.04 * Math.sin(t * 1.7 + 1), 1);
          XS.forEach((x, k) => { const up = k01(tc, tIns - 0.1 + k * 0.02, 0.18); const cheer = tc > tIns - 0.1; const jump = dh > 0 ? bump(dh - k * 0.04, 0.35) * 50 : 0;
            walker(c, x, 1350 - jump, 1.5, [3, 6, 4, 9][k], tc * 2 + k, { kind: 'worker', pail: false, sit: 0, joy: cheer ? 1 : 0.6, mo: cheer ? 0.6 : 0.1 * (1 + Math.sin(tc * 6 + k)), teeth: cheer ? 1 : 0, look: cheer ? [0, -0.5] : [(k < 2 ? 0.6 : -0.6), 0.4], arms: [lerp(0.4, -2.5, up) + 0.1 * Math.sin(tc * 7 + k), lerp(0.4, -2.3 + (k % 2) * 0.2, up)] }); });
        },
        fg: (c) => { fgBand(c, L.night, SP.counter - 12); },
        cel2: (c) => {
          // mugs: on the counter, then all raised together and clinked on "instant"
          XS.forEach((x, k) => { const up = E.back(k01(tc, tIns - 0.1 + k * 0.02, 0.22)); const cx = lerp(x + 40, 400 + k * 60, up), cy = lerp(SP.counter, 760 - Math.abs(k - 1.5) * 20, up); mug(c, cx, cy, 0.36, { t: tc + k, steam: up < 0.3 ? 0.8 : 0, tilt: up * (k < 2 ? 0.25 : -0.25), f: { eo: 1, sm: 1, mo: up > 0.5 ? 0.4 : 0, teeth: up > 0.5 ? 1 : 0 } }); });
          const di = tc - tIns - 0.12; if (di > 0 && di < 0.3) impact(c, 490, 700, di / 0.3, 1.4);
          if (dh > 0 && dh < 0.32) { impact(c, 490, 760, dh / 0.32, 3.0); takeLines(c, 490, 860, 300, dh / 0.4, 15); }
          for (let k = 0; k < 6; k++) { const d = dh - k * 0.04; if (d < 0 || d > 1.2) continue; const a = -PI / 2 + (k - 2.5) * 0.4; doughnut(c, 490 + Math.cos(a) * 700 * d, 760 + Math.sin(a) * 700 * d + 900 * d * d, 0.22, { spin: d * 10, t: tc, rock: d * 4 }); }
        },
        irisAt: () => [490, 860],
      };
    };
  }
  // ================================================================ 7 operators: came and went;  8 officer: Ron Joyce took it on
  const DOOR = SP.door;
  const doorLeaf = (c, a) => swingDoor(c, DOOR.x, DOOR.y, DOOR.w, DOOR.h, a);
  function counterPals(c, tc, o) { // the mug and a doughnut on the counter, watching
    mug(c, 680, SP.counter, 0.62, { t: tc, steam: 0.7, sq: o.sq || 0, f: { eo: 1, sm: o.sm, mo: o.mo || 0, lk: o.lk, teeth: o.sm > 0.6 ? 1 : 0, baL: o.ba || 0, baR: o.ba || 0, brL: 6, brR: 6 }, arms: o.arms });
    doughnut(c, 860, SP.counter + 6, 0.5, { t: tc, spin: tc, sq: o.sq || 0, f: { eo: 1, sm: o.sm, mo: o.mo || 0, lk: o.lk, teeth: o.sm > 0.6 ? 1 : 0 } });
  }
  {
    const tSti = w('still', 4), tOps = w('operators', 4), tCame = w('came', 4), tWent = w('went', 4);
    const OP = [tOps - 0.25, (tOps + tCame) / 2 - 0.1, tCame - 0.15, tWent - 0.25].map((t0, k) => ({ t0, life: 0.85, n: k * 3 + 1 }));
    const opPos = (o, tc) => { const d = (tc - o.t0) / o.life; if (d < 0 || d > 1) return null; const inn = E.io(clamp(d / 0.35)), outt = E.io(clamp((d - 0.65) / 0.35)); const k = inn - outt; return { x: lerp(DOOR.x + 100, 420, k), y: lerp(SP.counter + 10, 1350, k), s: lerp(0.95, 1.5, k), w: d * 14, moving: d < 0.35 || d > 0.65, dir: d > 0.5 ? -1 : 1 }; };
    DRAW.operators = (X) => {
      const { tc, t, ph, pz } = X;
      let leaf = 0; for (const o of OP) { const d = tc - o.t0; leaf = Math.max(leaf, Math.max(0, wob(d, 1, 10, 3)), Math.max(0, wob(d - o.life * 0.85, 1, 10, 3))); }
      const lookX = (() => { let lx = 0; for (const o of OP) { const p = opPos(o, tc); if (p) lx = (p.x - 700) / 400; } return clamp(lx, -1, 1); })();
      return {
        cam: () => ({ cx: 540 + n1(t * 0.4, 3) * 4, cy: 960, z: 1.0 }),
        bg: (c) => { blit(c, L.day); beam(c, SP.win.x, SP.win.x + SP.win.w, SP.win.y + SP.win.h, -500, 1900, 0.14); const race = k01(tc, tSti, Math.max(0.5, tWent - tSti + 0.3)); clock(c, SP.clock[0], SP.clock[1], { wall: 1, r: 62, mh: race * TAU * 6, hh: race * TAU / 2 + 1, race: race > 0 && race < 1 ? 1 : 0, t: tc, f: { eo: 1, lk: [lookX * 0.5, 0] } }); doorLeaf(c, leaf); },
        cel: (c) => { for (const o of OP) { const p = opPos(o, tc); if (!p) continue; const dr = (bk) => walker(c, p.x - bk * 120 * p.dir, p.y, p.s, o.n, p.w, { kind: 'operator', dir: p.dir, joy: 0.3, look: [p.dir * 0.4, 0] }); if (p.moving) multiples(c, 2, dr); else dr(0); } },
        fg: (c) => { fgBand(c, L.day, SP.counter - 12); },
        cel2: (c) => { const worry = tc > tCame; counterPals(c, tc, { sm: worry ? -0.4 : 0.3, ba: worry ? 0.8 : 0.2, lk: [lookX, 0], sq: 0.03 * pz }); if (tc > tWent) for (let k = 0; k < 4; k++) sweat(c, 660 + (k % 2 ? 50 : -50), SP.counter - 120, k % 2 ? -0.4 : PI + 0.4, (tc - tWent - k * 0.15) / 0.4, 1); },
        irisAt: () => [540, 900],
      };
    };
  }
  {
    const tThen = w('then', 4), tPol = w('police', 4), tOff = w('officer', 4), tRon = w('ron', 4), tJoy = w('joyce', 4), tTook = w('took', 4), tOn = w('on', 4);
    const OX = 470, OS = 0.6;
    const FO = F({ cam: 0, lookX: 600, lookY: -700, sm: 0.5, rx: 150, ry: -300, lx: -150, ly: -310, bob: 0.5 });
    FO.to(tOff - 0.12, 0.16, { rHead: 1, rox: 30, roy: -120, rp: 'flat', cam: 1, sm: 0.9, teeth: 1, mo: 0.2 }, 'back').to(tOff + 0.4, 0.2, { rHead: 0, rp: 'open', rx: 160, ry: -320 });
    FO.to(tRon - 0.1, 0.2, { lx: -120, ly: -460, lp: 'thumb', cam: 1, sm: 1, mo: 0.3, teeth: 1, brL: 8, brR: 8 });
    FO.to(tTook - 0.15, 0.14, { rHead: 1, rox: 0, roy: -150, rp: 'grip', lp: 'open', lx: -150, ly: -330 }).set(tTook + 0.02, { hat: 0 }).to(tTook + 0.02, 0.18, { rHead: 0, rx: -260, ry: -760, rp: 'open' }, 'out');
    FO.to(tOn - 0.12, 0.2, { rx: -20, ry: -600, rp: 'grip', lookX: 820, lookY: -300, cam: 0, sm: 1, mo: 0.2 });
    let POT = null;
    DRAW.officer = (X) => {
      const { tc, t, ph, pz } = X;
      const wk = E.io(k01(tc, tPol - 0.35, Math.max(0.4, tOff - tPol + 0.25))); const ox = lerp(DOOR.x + 100, OX, wk), oy = lerp(SP.counter + 10, 1480, wk), os = lerp(0.38, OS, wk);
      const leaf = Math.max(0, wob(tc - tPol + 0.35, 1, 10, 3));
      const capK = k01(tc, tTook + 0.02, 0.4);
      const pour = tc > tOn + 0.05 ? 1 : 0;
      return {
        cam: () => ({ cx: 540, cy: 940, z: 1.1 + 0.03 * smooth(k01(tc, tThen, 4)) }),
        bg: (c) => { blit(c, L.day); beam(c, SP.win.x, SP.win.x + SP.win.w, SP.win.y + SP.win.h, -500, 1900, 0.14); clock(c, SP.clock[0], SP.clock[1], { wall: 1, r: 62, mh: tc * 0.5, hh: 1.2, t: tc, f: { eo: 1, lk: [-0.3, 0.3] } }); doorLeaf(c, leaf);
          if (capK >= 1) peakCap(c, SP.peg[0] - 22, SP.peg[1] + 10, -0.25, 0.42); },
        cel: (c) => {
          const p = FO.at(tc); if (wk < 1 && wk > 0) walkPose(p, (tc - tPol) * 1.8, 1, 50);
          const o = drawActor(c, OFFICER, p, ph, ox, oy, os, [Math.sin(tc * 8) * 4, 0]);
          if (capK > 0 && capK < 1) { const sx = o.head[0], sy = o.head[1] - 70; peakCap(c, lerp(sx, SP.peg[0] - 22, E.io(capK)), lerp(sy, SP.peg[1] + 10, capK) - Math.sin(capK * PI) * 160, capK * TAU - 0.25, lerp(0.55, 0.42, capK)); }
          POT = null; if (tc > tOn - 0.1) { const tilt = pour ? -0.7 - 0.05 * Math.sin(tc * 6) : 0; POT = { x: 510, y: 1050, tilt }; }
        },
        fg: (c) => { fgBand(c, L.day, SP.counter - 12); },
        cel2: (c) => {
          if (POT) { c.save(); c.translate(POT.x, POT.y); c.scale(-1, 1); coffeePot(c, 0, 0, 0.5, { tilt: POT.tilt, steam: 1, t: tc, f: { eo: 1, sm: 1, mo: 0.2 } }); c.restore(); }
          counterPals(c, tc, { sm: tc > tOn ? 1 : tc > tOff ? 0.6 : 0, mo: tc > tOn ? 0.6 : 0, lk: [-0.6, -0.3], sq: 0.04 * pz, arms: tc > tOn ? [[-120, -330], [120, -330]] : null });
          if (pour && POT) { const [ox2, oy2] = rot(-165 * 0.5, -232 * 0.5, POT.tilt); const sx = POT.x - ox2, sy = POT.y + oy2; c.save(); line(qcurve(sx, sy, sx + 30, sy + 10, 680, SP.counter - 140), S.ink * 4.2, INK); line(qcurve(sx, sy, sx + 30, sy + 10, 680, SP.counter - 140), S.ink * 2, P.woodD); c.restore(); }
          // the name card swings down on "Ron"
          ribbon(c, CARD.cx, 340, 520, k01(tc, tRon - 0.2, 0.35)); c.save(); c.translate(CARD.cx, 340); c.rotate(wob(k01(tc, tRon - 0.2, 0.35) * 0.5, 0.06, 14, 4)); c.translate(-CARD.cx, -340);
          landWord(c, 'Ron Joyce', CARD.cx, 436, fontP(84), INK, tc - tRon, { shadow: false }); c.restore();
        },
        irisAt: () => [OX, 820],
      };
    };
  }
  // ================================================================ 9 map: store by store
  {
    const tHor = w('horton', 5), tJoy = w('joyce', 5), tGrew = w('grew', 5), tS1 = w('store', 5, 0), tS2 = w('store', 5, 1), tNat = w('national', 5), tCha = w('chain', 5);
    const rr = (k) => hash(k * 97 + 13); const PTS = [];
    for (let k = 0; PTS.length < 34 && k < 900; k++) { const x = 150 + rr(k) * 780, y = 360 + rr(k + 500) * 840; if (PTS.some((p) => Math.hypot(p[0] - x, p[1] - y) < 120)) continue; PTS.push([x, y]); }
    PTS.push(MP.ham.slice()); PTS.sort((a, b) => Math.hypot(a[0] - MP.ham[0], a[1] - MP.ham[1]) - Math.hypot(b[0] - MP.ham[0], b[1] - MP.ham[1]));
    const TG = PTS.map((_, k) => k === 0 ? tGrew : k === 1 ? tS1 : k === 2 ? tS2 : tS2 + 0.25 + Math.pow((k - 3) / (PTS.length - 3), 0.7) * Math.max(0.5, tCha - tS2 - 0.3));
    // the chain: nearest-neighbour path through the shops in growth order
    const path = [PTS[0]]; { const left = PTS.slice(1); while (left.length) { const l = path[path.length - 1]; let bi = 0, bd = 1e9; left.forEach((p, i) => { const d = Math.hypot(p[0] - l[0], p[1] - l[1]); if (d < bd) { bd = d; bi = i; } }); path.push(left.splice(bi, 1)[0]); } }
    DRAW.map = (X) => {
      const { tc, t, ph, pz } = X; const t0 = SH.map.t0;
      const zk = smooth(k01(tc, tS2 - 0.1, Math.max(0.6, tNat - tS2 + 0.3)));
      return {
        cam: () => ({ cx: lerp(MP.ham[0], 540, zk), cy: lerp(MP.ham[1], 860, zk), z: lerp(1.9, 1.0, zk) + 0.04 * smooth(k01(tc, t0, 1)) }),
        bg: (c) => { blit(c, L.map); fill(ell(MP.ham[0], MP.ham[1] + 4, 14, 8), INK); c.save(); c.globalAlpha = 1 - zk * 0.6; c.font = '400 italic 44px "IM Fell English"'; c.fillStyle = INK; c.textAlign = 'right'; c.fillText('Hamilton', MP.ham[0] - 30, MP.ham[1] - 40); c.restore(); },
        cel: (c) => {
          const ck = k01(tc, tCha - 0.1, 0.6); if (ck > 0) { const n = path.length - 1; const upto = ck * n; for (let i = 0; i < Math.floor(upto) + 1 && i < n; i++) { const [a, b] = [path[i], path[i + 1]]; const f = Math.min(1, upto - i); const L2 = Math.hypot(b[0] - a[0], b[1] - a[1]); const steps = Math.floor(L2 / 34 * f); for (let s = 0; s < steps; s++) { const v = (s + 0.5) * 34 / L2; local(c, lerp(a[0], b[0], v), lerp(a[1], b[1], v) - 20, Math.atan2(b[1] - a[1], b[0] - a[0]), 0.5, () => { if (s % 2) shape(rrect(-30, -8, 60, 16, 8), P.steel); else { line(ell(0, 0, 32, 16), S.ink * 3.2, INK); line(ell(0, 0, 32, 16), S.ink * 1.4, P.steel); } }); } } }
          PTS.forEach((p, k) => { const g = k01(tc, TG[k], 0.45); if (g <= 0) return; shop(c, p[0], p[1], k === 0 ? 0.62 : 0.42, g < 1 ? g : 1, { sq: bump(tc - TG[k] - 0.45, 0.25) * 0.2 + 0.03 * pulse(ph + k * 0.1), f: { eo: 1, lk: [0, 0] } }); if (g > 0.4 && g < 0.9) for (let j = 0; j < 2; j++) sparkle(c, p[0] + (j ? 60 : -60), p[1] - 120, 18, (tc - TG[k] - 0.2) / 0.4); });
        },
        cel2: (c) => { // the two giants in front of the map (screen space: they do not zoom)
          c.setTransform(u, 0, 0, u, 0, 0);
          const ent = (t1) => popIn(tc, t1 - 0.15, 0.3); const water = tc > tGrew - 0.1;
          for (const [C, x, t1, dir] of [[STAR, 170, tHor, 1], [OFFICER, 810, tJoy, -1]]) { const k = ent(t1); if (k <= 0) continue; const p = { ...POSE0, cam: water ? 0 : 1, lookX: dir * 600, lookY: -900, sm: 1, mo: 0.2, teeth: 1, hat: 1, rx: dir > 0 ? 220 : 120, ry: -560, rp: 'grip', lx: dir > 0 ? -120 : -220, ly: -560, lp: 'grip', lean: 0.1 * dir };
            c.save(); c.translate(x, 1300); c.scale(dir * k, k); const a = drawActor(c, C, p, ph, 0, 0, 0.32, [0, 0]); c.restore();
            const hx = x + dir * 60 * k, hy = 1300 - 0.32 * 560 * k; wateringCan(c, hx + dir * 16, hy + 30, 0.55 * k * dir, water ? 0.5 : 0.1, water ? 1 : 0, tc); }
        },
        irisAt: () => [540, 900],
      };
    };
  }
  // ================================================================ 10 lesson
  {
    const tLes = w('lesson', 6), tCus = w('customers', 6), tKee = w('keep', 6), tOwn = w('own', 6), tBe = w('be', 6), tWhe = w('when', 6), tNee = w('need', 6);
    DRAW.lesson = (X) => {
      const { tc, t, ph, pz } = X; const pg2 = tc >= tBe - A3;
      return {
        cam: () => ({ cx: 540 + n1(t * 0.5, 1) * 3, cy: 960 + n1(t * 0.4, 5) * 3, z: 1 + (pg2 ? 0.02 * smooth(k01(tc, tBe, 2)) : 0.02 * smooth(k01(tc, tLes, 2))) }),
        bg: (c) => { drawCard(c, L.card); },
        cel: (c) => {
          if (!pg2) {
            landWord(c, 'The lesson:', CARD.cx, 520, fontP(96), WHITE, tc - tLes, { shadow: false });
            line(seg(CARD.cx - 160, 566, CARD.cx + 160, 566), S.ink * 0.5, WHITE);
            landWord(c, 'your customers', CARD.cx, 700, fitFont(c, 'your customers', '700 italic', 'Playfair Display', 84, 600), WHITE, tc - tCus, { shadow: false });
            landWord(c, 'keep their', CARD.cx, 806, fontP(84), WHITE, tc - tKee, { shadow: false });
            landWord(c, 'own hours.', CARD.cx, 912, fontP(84), WHITE, tc - tOwn, { shadow: false });
            // three clocks, each keeping its own hours (hard hat, cap, cloche), hopping on their own off-beats
            for (let k = 0; k < 3; k++) { const kk = popIn(tc, tCus + k * 0.12); if (kk <= 0) continue; const x = 260 + k * 220, sp = [0.3, 2.1, 5.0][k]; local(c, x, 1180 - bump(((tc * 1.6 + k * 0.33) % 1) * 0.6, 0.3) * 30, 0, 0.62 * kk, () => { clock(c, 0, 0, { r: 92, mh: tc * sp * 3 + k * 2, hh: tc * sp * 0.25 + k * 1.3, t: tc, f: { eo: 1, lk: [Math.sin(tc + k) * 0.5, 0] } }); if (k === 0) hardHat(c, 0, -240, 0.1, 0.9); }); }
          } else {
            landWord(c, 'Be there', CARD.cx, 540, fontP(110), WHITE, tc - tBe, { shadow: false });
            landWord(c, 'when they', CARD.cx, 680, fontP(88), WHITE, tc - tWhe, { shadow: false });
            landWord(c, 'need you.', CARD.cx, 800, fontP(88), WHITE, tc - tNee, { shadow: false });
            const on = smooth(k01(tc, tNee - 0.05, 0.25));
            moon(c, 720, 960, 60, { f: { eo: 0.06, sm: 0.6 } });
            streetLamp(c, 250, 1200, 280, 0.4 + 0.6 * on);
            glowPool(c, 500, 1100, 240 * (0.5 + on), 0.35 * on);
            shop(c, 500, 1200, 0.95, 1, { sq: 0.03 * pz, f: on > 0.5 ? { eo: 1, lk: [0, 0] } : { eo: 0.05 } });
            if (on > 0) c.save(), c.globalCompositeOperation = 'screen', c.fillStyle = `rgba(255,253,240,${0.85 * on})`, c.fillRect(500 - 0.95 * 70, 1200 - 0.95 * 120, 0.95 * 80, 0.95 * 70), c.restore();
          }
        },
        irisAt: () => [CARD.cx, 860],
      };
    };
  }
  // ================================================================ 11 call (split screen)
  {
    const tCall = w('call', 7, 0), tShift = w('shift', 7), tNot = w('not', 7), tDur = w('during', 7);
    DRAW.call = (X) => {
      const { tc, t, ph, pz } = X; const t0 = SH.call.t0;
      const wk = E.out(k01(tc, t0 - 0.2, Math.max(0.4, tCall - t0 - 0.1))); const wx = lerp(-140, 330, wk);
      const lift = smooth(k01(tc, tCall - 0.05, 0.2)); const ringing = tc > tCall + 0.25;
      return {
        cam: () => ({ cx: 540, cy: 960, z: 1.0 }),
        bg: (c) => {
          blit(c, L.call);
          // top: the mill whistle across town on "shift"
          if (tc > tShift - 0.1) for (let k = 0; k < 5; k++) { const a = clamp((tc - tShift - k * 0.1) / 1.4); if (a <= 0 || a >= 1) continue; c.save(); c.globalAlpha = 0.7 * (1 - a); cloud(c, 760 + a * 60, 40 - a * 200, 40 + a * 80, k + 3, P.paper, 8); c.restore(); }
          streetLamp(c, 120, 780, 460, 1);
          moon(c, 900, 960 + 60, 50, { f: { eo: 0.04, sm: 0.4 } });
          clock(c, 150, 940, { wall: 1, r: 52, mh: -0.4 + tc * 0.4, hh: 2.6, t: tc, f: { eo: 1, lk: [0.6, 0.4] } });
        },
        cel: (c) => {
          // top panel: the worker at the street telephone after his shift
          c.save(); c.beginPath(); c.rect(-200, -200, 1500, CL.mid + 200); c.clip();
          const wp = walker(c, wx, 780, 1.02, 4, wk < 1 ? (tc - t0) * 9 : 0, { kind: 'worker', joy: 0.7, mo: tc > tCall + 0.15 ? 0.3 + 0.3 * Math.sin(tc * 18) : 0, look: [0.6, -0.2], arms: tc > tCall - 0.05 ? [-0.2, -2.6 + 0.2 * lift] : null });
          wallPhone(c, 560, 500, 0.62, { lift, ear: [wp.head[0] + 70, wp.head[1]], t: tc, f: { eo: 1, lk: [-0.6, 0.2], mo: tc > tCall + 0.15 ? 0.3 : 0 } });
          c.restore();
          // bottom panel: the trade's owner asleep at the counter, the phone ringing on
          c.save(); c.beginPath(); c.rect(-200, CL.mid + 20, 1500, 2000); c.clip();
          walker(c, 400, 1300, 1.05, 2, 0, { kind: 'owner', eo: 0, joy: 0.2, mo: 0.15 + 0.1 * Math.sin(tc * 2.2), arms: [0.9, -0.9] });
          // snore bubble: swells and pops
          const sb = (tc * 0.7) % 1; shape(ell(470 + sb * 30, 900 - sb * 30, 16 + sb * 46, 14 + sb * 40), 'rgba(244,242,236,0.75)');
          wallPhone(c, 760, 960, 0.52, { ring: ringing ? 1 : 0, t: tc, f: { eo: 1, pop: ringing ? 1.25 : 1, lk: [-0.7, 0.3], baL: tc > tNot ? 0.8 : 0, baR: tc > tNot ? 0.8 : 0 } });
          c.restore();
        },
        fg: (c) => { c.save(); c.beginPath(); c.rect(-200, CL.mid + 20, 1500, 2000); c.clip(); fgBand(c, L.call, 1186); c.restore(); },
        irisAt: () => [540, CL.mid],
      };
    };
  }
  // ================================================================ 12 trades: three oval portraits
  {
    const tPl = w('plumber', 7), tEl = w('electrician', 7), tLa = w('landscaper', 7);
    const OV = [[tPl, 540, 'plumber'], [tEl, 800, 'electrician'], [tLa, 1060, 'landscaper']];
    DRAW.trades = (X) => {
      const { tc, t, ph, pz } = X;
      return {
        cam: () => ({ cx: 540 + n1(t * 0.5, 1) * 3, cy: 960, z: 1.0 }),
        bg: (c) => { drawCard(c, L.card); },
        cel: (c) => {
          OV.forEach(([t1, cy, word], k) => {
            const op = E.back(k01(tc, t1 - 0.14, 0.3)); if (op <= 0) return; const rx = 330 * op, ry = 118 * op; const cx = CARD.cx;
            c.save(); c.beginPath(); c.ellipse(cx, cy, Math.max(1, rx), Math.max(1, ry), 0, 0, TAU); c.clip();
            const g = c.createRadialGradient(cx - 100, cy, 10, cx, cy, 340); g.addColorStop(0, P.glow); g.addColorStop(1, P.tan); c.fillStyle = g; c.fillRect(cx - 340, cy - 130, 680, 260);
            const d = tc - t1; const fx = cx - 170, fy = cy + 150;
            walker(c, fx, fy, 0.62, [5, 2, 7][k], 0, { kind: 'owner', joy: 1, mo: 0.2 + 0.2 * Math.sin(tc * 6), teeth: 1, look: [0.6, 0], arms: [0.5, -1.4 + 0.2 * Math.sin(tc * 10)] });
            if (k === 0) { // the plumber tightens a dripping pipe with a wrench
              line(seg(cx - 90, cy - 30, cx + 10, cy - 30), 26, INK); line(seg(cx - 90, cy - 30, cx + 10, cy - 30), 16, P.steel); line(seg(cx + 10, cy - 30, cx + 10, cy + 60), 26, INK); line(seg(cx + 10, cy - 30, cx + 10, cy + 60), 16, P.steel);
              local(c, cx - 40, cy - 30, -0.6 + 0.5 * Math.sin(d * 9), 0.5, () => { shape(rrect(-12, 0, 24, 160, 8), P.greyD); shape(rrect(-30, -24, 60, 30, 6), P.greyD); });
              const dr = (d * 1.4) % 1; if (d < 0.9) shape(spline([[cx + 10, cy + 70 + dr * 40], [cx + 18, cy + 84 + dr * 40], [cx + 10, cy + 92 + dr * 40], [cx + 2, cy + 84 + dr * 40]]), WHITE);
            } else if (k === 1) { // the electrician screws in a bulb and it lights
              const on = smooth(k01(d, 0.2, 0.2)); glowPool(c, cx - 20, cy - 30, 200, 0.6 * on); c.save(); c.translate(-40, 0);
              if (on > 0) for (let j = 0; j < 8; j++) { const a = j / 8 * TAU + tc; line(seg(cx + 20 + Math.cos(a) * 60, cy - 30 + Math.sin(a) * 60, cx + 20 + Math.cos(a) * (80 + 20 * on), cy - 30 + Math.sin(a) * (80 + 20 * on)), S.ink * 1.1); }
              shape(ell(cx + 20, cy - 30, 40, 44), on > 0.5 ? P.glow : P.paper); shape(rrect(cx + 4, cy + 8, 32, 30, 4), P.steel); line(qcurve(cx + 6, cy - 30, cx + 20, cy - 60, cx + 34, cy - 30), S.ink * 0.8); c.restore();
            } else { // the landscaper trims a hedge, leaves flying
              cloud(c, cx + 20, cy + 40, 90, 41, P.greyD, 10);
              const sn = Math.abs(Math.sin(d * 12)); local(c, cx - 90, cy - 10, 0, 0.7, () => { line(seg(0, 0, 120, -20 - sn * 30), S.ink * 5); line(seg(0, 0, 120, 20 + sn * 30), S.ink * 5); shape(ell(0, 0, 14, 14), P.steel); });
              for (let j = 0; j < 6; j++) { const a = (d * 1.5 + j / 6) % 1; local(c, cx + 20 + a * 160, cy - 40 - a * 120 + a * a * 200, a * 8 + j, 0.5, () => shape(spline([[0, -20], [12, 0], [0, 20], [-12, 0]]), P.grey)); }
            }
            c.restore();
            line(ell(cx, cy, rx, ry), S.ink * 1.3, WHITE); line(ell(cx, cy, rx + 12, ry + 12), S.ink * 0.5, WHITE);
            landWord(c, word, cx + 190, cy + 16, fitFont(c, word, '900 italic', 'Playfair Display', 50, 190), INK, tc - t1, { shadow: false, align: 'center' });
          });
        },
        irisAt: () => [CARD.cx, 800],
      };
    };
  }
  // ================================================================ 13 desk: what Busier does for the plumber
  {
    const tBus = w('busier', 7), tAns = w('answers', 7), tAny = w('any', 7), tHour = w('hour', 7), tTak = w('takes', 7), tCall2 = w('call', 7, 1), tBoo = w('books', 7), tJob = w('job', 7), tSen = w('sends', 7), tSum = w('summary', 7);
    const PHX = 300, PHS = 0.72, LX = 560, LY = DK.desk + 40, OWX = 800;
    DRAW.desk = (X) => {
      const { tc, t, ph, pz } = X;
      const lift = smooth(k01(tc, tAns - 0.08, 0.2)); const ring = tc < tAns - 0.05 ? 1 : 0;
      const talk = tc > tTak - 0.1 && tc < tBoo - 0.15;
      const dawn = smooth(k01(tc, tSum - 0.1, 0.7));
      const sB = tBoo - 0.18; const sk = k01(tc, sB, 0.18), sBack = k01(tc, tBoo + 0.12, 0.25);
      const lp = [(LX - PHX) / PHS + 40, (LY - DK.desk) / PHS - 40]; const rest = [130, -120];
      const reach = sk * (1 - sBack); const hand = [lerp(rest[0], lp[0], E.io(reach)), lerp(rest[1], lp[1] - 60, E.io(reach)) + (sk >= 1 && sBack <= 0 ? 60 : 0)];
      const awake = tc > tSum + 0.04;
      return {
        cam: () => ({ cx: 540 + n1(t * 0.4, 3) * 4, cy: 930, z: 1.02 + 0.04 * smooth(k01(tc, tBus, 6)) }),
        bg: (c) => {
          blit(c, L.desk);
          // the window: night sky, moon; the sun comes up on "summary"; the van parked outside
          const Wn = DK.win; c.save(); c.beginPath(); c.rect(Wn.x, Wn.y, Wn.w, Wn.h); c.clip();
          const g = c.createLinearGradient(0, Wn.y, 0, Wn.y + Wn.h); g.addColorStop(0, `rgb(${lerp(22, 236, dawn)},${lerp(22, 234, dawn)},${lerp(24, 226, dawn)})`); g.addColorStop(1, `rgb(${lerp(50, 200, dawn)},${lerp(50, 198, dawn)},${lerp(52, 190, dawn)})`); c.fillStyle = g; c.fillRect(Wn.x, Wn.y, Wn.w, Wn.h);
          if (dawn < 1) moon(c, Wn.x + 300, Wn.y + 110 + dawn * 300, 50, { f: { eo: 0.05, sm: 0.5 } });
          if (dawn > 0) sun(c, Wn.x + 120, Wn.y + Wn.h + 40 - dawn * 260, 54, { t: tc, f: { sm: 1, eo: 1 } });
          c.fillStyle = dawn > 0.5 ? P.grey : P.tealK; c.fillRect(Wn.x, Wn.y + Wn.h - 80, Wn.w, 80);
          van(c, Wn.x + 230, Wn.y + Wn.h - 20, 0.62, { f: { eo: dawn > 0.5 ? 1 : 0.05 } });
          c.restore(); for (let k = 1; k < 2; k++) line(seg(Wn.x + Wn.w / 2, Wn.y, Wn.x + Wn.w / 2, Wn.y + Wn.h), S.ink * 1.6); line(seg(Wn.x, Wn.y + Wn.h / 2, Wn.x + Wn.w, Wn.y + Wn.h / 2), S.ink * 1.6);
          // the wall clock: the small hours, racing round on "any hour"
          const race = k01(tc, tAny - 0.05, Math.max(0.3, tHour - tAny + 0.35)); clock(c, 330, 330, { wall: 1, r: 60, mh: race * TAU * 2 + 0.2, hh: 2.2 + race * PI / 3, race: race > 0 && race < 1 ? 1 : 0, t: tc, f: { eo: 1, lk: [0.4, 0.5] } });
          if (dawn < 1) { c.save(); c.fillStyle = `rgba(0,0,0,${0.22 * (1 - dawn)})`; c.fillRect(-200, -200, 1500, 2400); c.restore(); }
          glowPool(c, PHX + 160, DK.desk - 200, 420, 0.25 * (1 - dawn) + 0.1);
        },
        cel: (c) => {
          // the plumber, dozing at the far end of his desk; wakes at dawn with the summary
          walker(c, OWX, 1300, 1.1, 5, 0, { kind: 'owner', eo: awake ? 1 : 0, joy: awake ? 1 : 0.2, mo: awake ? 0.5 : 0.12 + 0.1 * Math.sin(tc * 2), teeth: awake ? 1 : 0, look: awake ? [-0.4, 0.4] : [0, 0], arms: awake ? [-0.6, -0.7] : [0.9, -0.9], pop: awake && tc < tSum + 0.6 ? 1.3 : 1 });
          if (!awake) { const sb = (tc * 0.7) % 1; shape(ell(OWX + 70 + sb * 30, 920 - sb * 30, 14 + sb * 40, 12 + sb * 34), 'rgba(244,242,236,0.75)'); }
        },
        fg: (c) => { fgBand(c, L.desk, DK.desk - 2); },
        cel2: (c) => {
          ledger(c, LX, LY, 0.55, [{ row: 2, k: k01(tc, tBoo, 0.12), a: -0.1 }]);
          phone(c, PHX, DK.desk + 10, PHS, { ring, lift, t: tc, sq: ring ? 0 : 0.03 * pz + (talk ? 0.03 * Math.sin(tc * 20) : 0), arm: [hand[0], hand[1], 'grip'], armL: talk ? [-170, -330 - 20 * Math.sin(tc * 9), 'open'] : null,
            f: { eo: tc < tAns - 0.3 ? 0.06 : 1, pop: tc > tAns - 0.3 && tc < tAns + 0.2 ? 1.3 : 1, sm: tc > tAns ? 1 : 0, mo: talk ? 0.25 + 0.3 * Math.abs(Math.sin(tc * 14)) : tc > tAns ? 0.2 : 0, teeth: tc > tAns ? 1 : 0, lk: tc > tBoo - 0.3 && tc < tSen ? [0.8, 0.6] : tc > tSen ? [1, 0] : [0, 0] } });
          // the stamp in its hand
          const hw = [PHX + hand[0] * PHS, DK.desk + 10 + hand[1] * PHS]; stamp(c, hw[0] + 6, hw[1] + 40, 0.55, 0.0);
          if (tc > tBoo && tc < tBoo + 0.25) impact(c, LX + 50, LY - 6, (tc - tBoo) / 0.25, 1.0);
          // its speech bubble while it takes the call: the caller, a steel worker in his hard hat (no words)
          const bk = E.back(k01(tc, tTak - 0.12, 0.25)) * (1 - k01(tc, tBoo - 0.2, 0.15)); if (bk > 0) { const bx = 300, by = 560; c.save(); c.translate(bx, by); c.scale(bk, bk);
            shape(spline([[-150, -90], [0, -120], [150, -90], [170, 20], [80, 90], [20, 96], [40, 170], [-20, 100], [-140, 80], [-180, 0]]), WHITE);
            shape(ell(-30, 0, 64, 60), WHITE); face(c, -30, -6, 0.6, { eo: 1, sm: 1, mo: 0.3 + 0.3 * Math.abs(Math.sin(tc * 12)), lk: [0.5, 0] }, WHITE, 0, { noBrows: true, mY: 58, mWidth: 50 }); hardHat(c, -30, -36, 0.05, 0.62);
            for (let j = 0; j < 3; j++) { const q = new Path2D(); q.arc(60, 0, 40 + j * 22, -0.6, 0.6); line(q, S.ink * 0.9); }
            c.restore(); }
          // the summary: a slip off the ledger, folded into a paper plane, flown to the plumber
          if (tc > tSen - 0.15) { const k = k01(tc, tSen - 0.15, Math.max(0.35, tSum - tSen + 0.19)); const e = E.io(k); const x = lerp(LX + 40, OWX - 60, e), y = lerp(LY - 60, 960, e) - Math.sin(e * PI) * 340;
            if (k < 0.2 || awake) { const fold = awake ? 0 : clamp(k / 0.2); local(c, awake ? OWX - 70 : x, awake ? 960 : y, awake ? -0.1 : 0, awake ? 0.62 : 0.5, () => { c.save(); c.scale(1 - fold * 0.6, 1); shape(rrect(-90, -120, 180, 240, 6), WHITE); for (let j = 0; j < 5; j++) line(seg(-60, -80 + j * 34, 40 + 20 * hash(j), -80 + j * 34), S.ink * 0.8, P.grey); c.save(); c.translate(0, 96); c.rotate(-0.1); c.strokeStyle = INK; c.lineWidth = 4; c.strokeRect(-70, -22, 140, 40); c.fillStyle = INK; c.font = '900 30px "Playfair Display"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('Booked', 0, 0); c.restore(); c.restore(); }); }
            else { const a = Math.atan2(Math.cos(e * PI) * -340 * PI + (960 - LY + 60), (OWX - 60 - LX - 40)); local(c, x, y, a, 0.6, () => { shape(poly([[90, 0], [-70, -50], [-40, 0], [-70, 50]], true, 0.5), WHITE); line(seg(90, 0, -40, 0), S.ink * 0.8); }); speedLines(c, x - Math.cos(a) * 200, y - Math.sin(a) * 200, x - Math.cos(a) * 40, y - Math.sin(a) * 40, 3, 40, 9); }
            if (awake && tc < tSum + 0.9) for (let j = 0; j < 4; j++) sparkle(c, OWX - 70 + (j - 1.5) * 70, 800 - (j % 2) * 40, 26, (tc - tSum - 0.25 - j * 0.1) / 0.5); }
        },
        irisAt: () => [540, 900],
      };
    };
  }
  // ================================================================ 14 lockup
  {
    const s14 = SH.lockup; const LK = { x: CARD.cx, y: 740 };
    DRAW.lockup = (X) => {
      const { tc, t } = X; const life = t - s14.t0;
      return {
        cam: () => ({ cx: 540, cy: 960, z: 1 }),
        bg: (c) => { drawCard(c, L.silver); },
        cel: (c) => { for (let k = 0; k < 6; k++) { const per = 1.3, ph0 = life - 0.3 - k * 0.22; const kk = ph0 - Math.floor(ph0 / per) * per; if (ph0 > 0) sparkle(c, [200, 760, 210, 750, 480, 480][k], [470, 500, 1130, 1110, 400, 1150][k], 24, kk / 0.6); } },
        postFilm: (o, uu) => { const k = clamp(life / 0.32); const s = lerp(0.82, 1, E.back(k)) * (1 + 0.006 * Math.sin(life * 2.4)); o.save(); o.setTransform(uu, 0, 0, uu, 0, 0); o.globalAlpha = clamp(k * 2); lockup(o, LK.x, LK.y, s * 1.04, life); o.restore(); },
        irisAt: () => [LK.x, LK.y + 20],
        dirt: 0.3,
      };
    };
  }

  // ================================================================ render one frame
  function setCam(c, cam) { c.setTransform(cam.z * u, 0, 0, cam.z * u, (540 - cam.cx * cam.z) * u, (960 - cam.cy * cam.z) * u); }
  function toScreen(cam, x, y) { return [((x - cam.cx) * cam.z + 540) * u, ((y - cam.cy) * cam.z + 960) * u]; }
  function comp(cel, k, fi) { const m = [(hash(fi * 3 + k) - 0.5) * 2 * u, (hash(fi * 5 + k) - 0.5) * 2 * u]; sc.save(); sc.setTransform(1, 0, 0, 1, 0, 0); sc.shadowColor = 'rgba(5,5,5,0.34)'; sc.shadowBlur = 10 * u; sc.shadowOffsetX = 5 * u; sc.shadowOffsetY = 8 * u; sc.drawImage(cel, m[0], m[1]); sc.restore(); }

  function render(i, t) {
    const shot = shotAt(i); const fi = shot.f0 + Math.floor((i - shot.f0) / 2) * 2; const tc = fi / FPS;
    const ph = tl.ph(tc); const X = { i, fi, t, tc, ph, pz: pulse(ph), shot };
    const D = DRAW[shot.id](X); const cam = D.cam();
    sc.setTransform(1, 0, 0, 1, 0, 0); sc.globalAlpha = 1; sc.globalCompositeOperation = 'source-over'; sc.fillStyle = '#000'; sc.fillRect(0, 0, W, H);
    setCam(sc, cam); sc.imageSmoothingQuality = 'high'; use(sc); S.ink = 6.2 / cam.z; S.seed = fi; S.n = 0; S.boil = 0.8 / cam.z;
    D.bg(sc);
    const cel = (fn, k) => { cc.setTransform(1, 0, 0, 1, 0, 0); cc.clearRect(0, 0, W, H); setCam(cc, cam); use(cc); S.n = 1000 * k; fn(cc); use(sc); comp(celCv, k, fi); setCam(sc, cam); };
    if (D.cel) cel(D.cel, 1);
    if (D.fg) { setCam(sc, cam); D.fg(sc); }
    if (D.cel2) cel(D.cel2, 2);
    if (D.post) { setCam(sc, cam); D.post(sc); }
    let ir = null; const ia = D.irisAt ? D.irisAt() : [540, 960]; const p0 = toScreen(cam, ia[0], ia[1]); const R = Math.hypot(W, H);
    if (IRIS_IN.has(shot.id)) { const k = (t - shot.t0) / 0.36; if (k < 1) ir = [p0[0], p0[1], R * E.in(clamp(k)) * 1.05 + 2 * u]; }
    if (IRIS_OUT.has(shot.id)) { const k = (shot.t1 - t) / 0.34; if (k < 1) { const r = R * E.in(clamp(k)) * 1.05; ir = ir ? [ir[0], ir[1], Math.min(ir[2], r)] : [p0[0], p0[1], r]; } }
    if (ir) { sc.setTransform(1, 0, 0, 1, 0, 0); sc.fillStyle = '#000'; sc.beginPath(); sc.rect(0, 0, W, H); sc.arc(ir[0], ir[1], Math.max(0.5, ir[2]), 0, TAU, true); sc.fill('evenodd'); sc.strokeStyle = 'rgba(0,0,0,0.5)'; sc.lineWidth = 12 * u; sc.beginPath(); sc.arc(ir[0], ir[1], Math.max(0.5, ir[2]), 0, TAU); sc.stroke(); }
    if (raw) { out.setTransform(1, 0, 0, 1, 0, 0); out.drawImage(sceneCv, 0, 0); } else film(out, sceneCv, i, { dirt: D.dirt == null ? 1 : D.dirt });
    if (D.postFilm) { out.save(); if (ir) { out.beginPath(); out.arc(ir[0], ir[1], Math.max(0.5, ir[2]), 0, TAU); out.clip(); } D.postFilm(out, u); out.restore(); }
  }
  return { render, SHOTS };
}
