// scene.js: "Saved by cereal", one 13.9 s scene as a lost 1930s rubber-hose reel (black and white, 9:16, 30 fps).
//
// PLAN (word times from scenes/cereal-scene/timeline.json; cuts on frames 45 and 285)
//   SHOT 1  0.00 to 1.50  TV INSERT. Iris-in on the television on top of the fridge: an empty podium, flags,
//           bunting (no person). The mix has a boom at 0.25: the iris springs open on it. The year card "2008" stamps
//           onto the screen at 0.47 ("2008."), the set hops, the antenna twangs. Job: when and what world.
//   SHOT 2  1.50 to 9.50  MASTER, cut on "Two" (1.51). Locked wide two-shot until 5.0, then one motivated push-in
//           (5.0 to 6.5, on "So,") toward SLIM, the TV and the cereal box, because the story turns inward to an idea.
//           1.51 "Two founders"   SLIM peers into his wallet; BUD has his head in his hands.
//           2.47 "out"            SLIM turns the wallet upside down, shakes it at 2.57 / 2.72 / 2.90.
//           2.71 "money."         nothing falls out but a moth; both pairs of eyes follow it up to the lamp.
//           3.29 "Every"          the first letters marked NO flap in like birds (whoosh in the mix at 3.14).
//           3.71 3.95 4.20 4.44   four NO land on the table (on "investor", between, "says", "no."), each on a stamp
//                                 sound of the mix; every landing sinks both founders a notch. 4.44 is the big one.
//           4.68 4.92             two more land on their heads. Defeat held through 5.2.
//           5.28 "So,"            the TV flares; SLIM's eyes go to it, then his head (5.5), dotted look-line (5.75).
//           6.43 "presidential"   finger on chin, studying the election.
//           7.07 "election,"      eyes snap to the plain cereal box (look-line re-aims), head follows, the box hops.
//           7.60 "they"           the take: squash at 7.45, stretch at 7.60, eyes pop, hair on end, the lamp flares.
//           7.79 "design"         pencil from behind his ear hits the pad; he sketches fast to 8.55.
//           8.19 "a breakfast"    BUD leans in, doubtful (one brow up, mouth askew, fist on chin).
//           8.67 "cereal."        SLIM has flipped the pad to him (8.62); BUD gets it: his own take, then claps.
//           9.26                  both crouch (anticipation, whoosh in the mix).
//   SHOT 3  9.50 to 13.90 HERO, cut on "$40" (9.51). Wider and re-staged as a poster: SLIM thrusts the finished box
//           OBAMA O's overhead like a trophy (already at the top on the first frame, then settles), CAP'N McCAIN'S
//           stands on the table beside him, the $40 tag swings in on its string from the right (in frame by 9.6).
//           10.37 "box."          the second box takes a bow. Then the hold, alive to the last frame: both bounce
//           on the 100 bpm pulse (0.6 s), blinks, glances, a wink, tag still swinging, TV flicker, kettle steam, the
//           moth round the lamp, sparkles; a partial iris starts closing at 13.25 (the loop reopens with shot 1).
// Characters and props are drawn on twos, the camera and the film damage (film.js) on ones.
import { S, use, TAU, clamp, lerp, smooth, hash, rot, n1, INK, WHITE, grey, seg, line, shape, ell, spline, star } from './ink.js';
import { POSE0, SLIM, BUD, solve, drawBack, drawArm, drawArms, glove, eyePos } from './cast.js';
import { TV, LAMP, WORLD, makeRoom, makeTable, blit, drawTV, tvGlow, lampPos, drawLamp, drawLampLight, drawClockPendulum, drawSteam, drawCityLights } from './set.js';
import { initProps, drawBox, drawLetter, drawWallet, drawMoth, drawCards, drawBowl, drawPad, drawPencil, drawTag, impact, puff, sweat, takeLines, dashes, sparkle, sunburst, speedArcs, BOX } from './props.js';
import { makeFilm } from './film.js';

const FPS = 30, BEAT = 0.6, PI = Math.PI;
const SX = 330, BX = 700, HX = 474;                 // seats: SLIM (master), BUD, SLIM (hero)
const TVC = [TV.sx + TV.sw / 2, TV.sy + TV.sh / 2];
const PBOX = { x: 540, y: 1066, s: 0.62 };          // the plain cereal box on the table
const MBOX = { x: 252, y: 1070, s: 1.08 };          // CAP'N McCAIN'S in the hero shot
const OBOX = { s: 1.2 };
const TAGP = { x: 778, y: -420, L: 850 };
const LT = [3.71, 3.95, 4.20, 4.44, 4.68, 4.92];    // NO landings (the stamp sounds in the mix)
const LAND = [[262, 1108, -0.16, 1], [704, 1106, 0.2, 1], [452, 1084, 0.1, 0.95], [508, 1126, -0.05, 1.3]];
const FROM = [[1180, 330], [-110, 380], [1190, 560], [560, -160], [1190, 300], [-120, 250]];
const frac = (x) => x - Math.floor(x);

// ---------------------------------------------------------------- keyframe tracks (one per channel, so parts overlap)
const E = {
  hold: (u) => (u >= 1 ? 1 : 0), lin: (u) => u, io: (u) => u * u * (3 - 2 * u), in: (u) => u * u, out: (u) => 1 - (1 - u) * (1 - u) * (1 - u),
  back: (u) => { const c = 2.2; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); },
};
class Tracks {
  constructor(def) { this.def = def; this.tr = {}; }
  arr(k) { return this.tr[k] || (this.tr[k] = [[-10, this.def[k], 'hold']]); }
  val(k, t) { const a = this.tr[k]; if (!a) return this.def[k]; let i = a.length - 1; while (i > 0 && a[i][0] > t) i--; const k0 = a[i], k1 = a[i + 1]; if (!k1 || typeof k0[1] !== 'number' || typeof k1[1] !== 'number') return k0[1]; return k0[1] + (k1[1] - k0[1]) * E[k1[2]](clamp((t - k0[0]) / (k1[0] - k0[0]))); }
  cut(k, t) { const v = this.val(k, t); const a = this.arr(k); while (a.length > 1 && a[a.length - 1][0] >= t) a.pop(); return v; }
  set(t, vals) { for (const k in vals) { this.cut(k, t); this.arr(k).push([t, vals[k], 'hold']); } return this; }
  to(t, dur, vals, ease = 'io') { for (const k in vals) { if (typeof vals[k] !== 'number') { this.set(t, { [k]: vals[k] }); continue; } const v0 = this.cut(k, t); const a = this.arr(k); a.push([t, v0, 'hold']); a.push([t + dur, vals[k], ease]); } return this; }
  blink(t) { const v = this.val('eo', t); this.to(t, 0.06, { eo: 0.02 }, 'in'); this.to(t + 0.1, 0.1, { eo: v }, 'out'); return this; }
  at(t) { const p = {}; for (const k in this.def) p[k] = this.val(k, t); return p; }
}

// ---------------------------------------------------------------- the acting
const SL = new Tracks({ ...POSE0, x: SX, lx: SX - 128, ly: 1090, rx: SX + 128, ry: 1092, lm: 0, scrib: 0 });
const BD = new Tracks({ ...POSE0, x: BX, lx: BX - 130, ly: 1092, rx: BX + 120, ry: 1094, lm: 0 });
const PR = new Tracks({ wx: SX + 10, wy: 930, wr: 0.06, wflex: 0, wheld: 1, wsy: 1, padheld: 0, padx: SX, pady: 1040, padr: 0, pads: 1, padface: 1, padprog: 0, pen: 0, boxy: 470, bsq: 0, bdy: 0, bbend: 0, msq: 0, mbend: 0, mdy: 0, flare: 0, tvk: 0 });

{ // SLIM, master shot
  const s = SL;
  s.set(1.5, { ts: 1.0, hy: 4, ht: 0.05, cam: 0, lookX: SX + 10, lookY: 940, eo: 0.9, baL: 0.5, baR: 0.5, brL: 4, brR: 4, sm: -0.35, mw: 0.75, lp: 'grip', rp: 'grip', bob: 0.7, earPencil: 1, lf: 1, la: 0, rf: 1, ra: PI });
  s.to(1.55, 0.45, { hy: 14, ht: 0.1, eo: 0.78 }).blink(2.04);
  s.to(2.2, 0.16, { ts: 0.93, hy: 20 });                                                        // anticipation
  s.to(2.38, 0.1, { ts: 1.06, hy: -4, ht: 0, brL: 11, brR: 11, eo: 1, lookY: 1010 }, 'out');   // wallet over
  s.to(2.5, 0.2, { ts: 1.0, hy: 6 });
  s.to(2.72, 0.14, { baL: 1, baR: 1, brL: 13, brR: 13, sm: -0.7, mw: 0.9, mo: 0.28 });
  s.to(2.78, 0.08, { lm: 1 }).to(3.22, 0.14, { lm: 0, lookX: SX + 10, lookY: 1040 });
  s.to(3.02, 0.3, { ts: 0.92, hy: 18, eo: 0.6, lid: 1, sm: -0.9, mo: 0, brL: 4, brR: 4 });
  s.to(3.34, 0.2, { lx: SX - 128, ly: 1090, rx: SX + 128, ry: 1092, lf: 0, rf: 0 }).set(3.42, { lp: 'flat', rp: 'flat' });
  s.to(3.46, 0.12, { lookX: 1050, lookY: 380, eo: 0.95, lid: 0.3, brL: 9, brR: 9, ht: 0.08 });
  s.to(3.63, 0.06, { lookX: LAND[0][0], lookY: LAND[0][1] });
  s.to(LT[0], 0.05, { hs: 0.9, pop: 1.25, ts: 0.85 }, 'out').to(LT[0] + 0.07, 0.14, { hs: 1, pop: 1, ts: 0.9, eo: 0.6, lid: 1, sm: -1, hy: 28, ht: 0 });
  s.to(LT[1] - 0.06, 0.05, { lookX: LAND[1][0], lookY: LAND[1][1] }).to(LT[1], 0.05, { ts: 0.79, hs: 0.93 }, 'out').to(LT[1] + 0.07, 0.12, { ts: 0.83, hs: 1, hy: 36 });
  s.to(LT[2] - 0.06, 0.05, { lookX: LAND[2][0], lookY: LAND[2][1] }).to(LT[2], 0.05, { ts: 0.69, hs: 0.92 }, 'out').to(LT[2] + 0.07, 0.1, { ts: 0.73, hs: 1, hy: 46 });
  s.to(LT[3] - 0.06, 0.05, { lookX: LAND[3][0], lookY: LAND[3][1] }).to(LT[3], 0.06, { ts: 0.46, hs: 0.86, hy: 76, neck: 0.4, eo: 0.2 }, 'out');
  s.to(LT[3] + 0.08, 0.14, { ts: 0.5, hs: 1, hy: 70, eo: 0.4, lid: 1, brL: 0, brR: 0, baL: 1, baR: 1, sm: -1, mw: 0.85, bob: 0.35, lookX: SX + 70, lookY: 1320 });
  s.to(LT[3], 0.16, { lx: SX - 150, ly: 1090, rx: SX + 96, ry: 1082 });
  s.to(LT[5], 0.05, { hs: 0.84, eo: 0.04 }, 'out').to(LT[5] + 0.06, 0.14, { hs: 1, eo: 0.34 });
  // the turn
  s.to(5.26, 0.07, { lookX: TVC[0], lookY: TVC[1], eo: 0.62, lid: 0.3, brL: 7 });
  s.to(5.5, 0.42, { ts: 0.82, hy: 6, neck: 1.15, ht: -0.2, eo: 0.96, lid: 0, brL: 10, brR: 8, baL: 0.3, baR: 0.3, sm: -0.25, mw: 0.6, bob: 0.6 }, 'back');
  s.to(6.0, 0.2, { mw: 0.42, mo: 0.24, sm: 0 });
  s.to(6.13, 0.28, { rHead: 1, rox: 16, roy: 152, rf: 1, ra: -1.72 }, 'back').set(6.13, { rp: 'point' });
  s.to(6.48, 0.3, { ht: -0.25, hy: 2 }).blink(6.72).to(6.86, 0.18, { ht: -0.19 });
  s.to(7.04, 0.04, { lookX: PBOX.x, lookY: 990 }, 'out').to(7.07, 0.08, { brL: 14, brR: 14 });
  s.to(7.13, 0.2, { ht: 0.13, hx: 10, mo: 0.36, mw: 0.4 });
  s.to(7.43, 0.14, { ts: 0.62, hs: 0.9, hy: 28, eo: 0.1, ht: 0.05, hx: 0, rHead: 0, rx: SX + 54, ry: 990, lx: SX - 54, ly: 994, mo: 0, mw: 0.7, neck: 0.8, rf: 0 }).set(7.45, { lp: 'fist', rp: 'fist' });
  s.to(7.58, 0.07, { ts: 1.22, neck: 2.0, hs: 1.16, hy: -10, pop: 1.7, pup: 0.6, eo: 1, mo: 1, mw: 1, sm: 0.7, spike: 1, brL: 16, brR: 16, baL: 0, baR: 0, cam: 1, lx: SX - 178, ly: 700, rx: SX + 186, ry: 680, bob: 1 }, 'out').set(7.59, { lp: 'open', rp: 'open' });
  s.to(7.72, 0.1, { ts: 0.98, neck: 1.05, hs: 1, hy: 4, pop: 1, pup: 1, mo: 0.5, sm: 1, teeth: 1, spike: 0.35, brL: 8, brR: 8 });
  s.to(7.67, 0.07, { rHead: 1, rox: 80, roy: -30 }).set(7.74, { earPencil: 0, rp: 'fist' });
  s.to(7.66, 0.07, { lx: SX - 46, ly: 1064 }).set(7.72, { lp: 'grip' });
  s.to(7.75, 0.05, { rHead: 0, scrib: 1 });
  s.to(7.8, 0.1, { cam: 0, lookX: SX + 66, lookY: 940, ht: 0.12, hy: 16, tongue: 1, mo: 0, sm: 0.5, teeth: 0, baL: -0.6, baR: -0.6, brL: 2, brR: 2, eo: 0.86, lean: -0.04, bob: 1.3, spike: 0.15 });
  s.to(8.0, 0.03, { lookX: PBOX.x, lookY: 990 }).to(8.12, 0.03, { lookX: SX + 66, lookY: 940 }).to(8.32, 0.03, { lookX: PBOX.x, lookY: 990 }).to(8.44, 0.03, { lookX: SX + 66, lookY: 940 });
  s.to(8.52, 0.06, { scrib: 0, rx: SX + 150, ry: 800, rf: 1, ra: -1.2 }, 'out');                 // the last flourish
  s.to(8.56, 0.14, { lean: 0.03, ht: 0.08, hy: 0, lookX: BX - 60, lookY: 760, tongue: 0, sm: 1, mo: 0.55, teeth: 1, baL: 0, baR: 0, brL: 10, brR: 10, eo: 1 });
  s.to(8.62, 0.1, { rHead: 1, rox: 80, roy: -30 }).set(8.72, { earPencil: 1 });                    // pencil back behind the ear
  s.to(8.76, 0.14, { rHead: 0, rx: SX + 66, ry: 1000, ra: -0.75 }, 'back').set(8.78, { rp: 'point' });
  s.to(8.8, 0.1, { hy: 12 }).to(8.9, 0.1, { hy: 0 }).to(9.0, 0.1, { hy: 12 }).to(9.1, 0.1, { hy: 0 });
  s.to(9.26, 0.2, { ts: 0.66, hs: 0.9, hy: 24, eo: 0.05, lean: 0 });
  // hero
  s.set(9.5, { x: HX, ts: 1.24, neck: 1.3, hs: 1.08, hx: 0, hy: -6, ht: 0, lean: 0, cam: 0, lookX: HX, lookY: 200, eo: 1, pop: 1.15, pup: 1, lid: 0, sm: 1, mo: 0.8, mw: 1, teeth: 1, msk: 0, tongue: 0, brL: 12, brR: 12, baL: 0, baR: 0, spike: 0.5, lHead: 0, rHead: 0, rf: 1, ra: -PI / 2, lf: 1, la: -PI / 2, lp: 'grip', rp: 'grip', bob: 1.5, tap: 1, scrib: 0, earPencil: 1, lm: 0, al: 1.5 });
  s.to(9.5, 0.1, { ts: 0.96, neck: 0.95, hs: 0.95 }).to(9.6, 0.12, { ts: 1.08, neck: 1.1, hs: 1.03 }).to(9.72, 0.14, { ts: 1.03, neck: 1, hs: 1, pop: 1, spike: 0.1 });
  s.to(9.94, 0.05, { cam: 1, mo: 0.62 }).blink(10.76);
  s.to(11.02, 0.05, { cam: 0, lookX: BX, lookY: 760 }).to(11.5, 0.05, { cam: 1 }).blink(11.74);
  s.to(12.0, 0.06, { cam: 0, lookX: HX, lookY: 200, brL: 15, brR: 15 }).to(12.55, 0.05, { cam: 1, brL: 10, brR: 10 });
  s.set(12.94, { wink: 1 }).set(13.14, { wink: 0 });
}
{ // BUD
  const b = BD;
  b.set(1.5, { ts: 0.9, hy: 20, ht: -0.05, hs: 0.95, cam: 0, lookX: BX - 30, lookY: 1250, eo: 0.5, lid: 1, baL: 1, baR: 1, sm: -0.9, mw: 0.8, lHead: 1, lox: -98, loy: 46, rHead: 1, rox: 98, roy: 46, lp: 'flat', rp: 'flat', lf: 1, la: -1.2, rf: 1, ra: -1.94, bob: 0.5, tap: 0.25 });
  b.to(1.6, 0.5, { ht: 0.05 }).to(2.2, 0.5, { ht: -0.04 }).blink(2.3);
  b.to(2.82, 0.08, { lm: 1, eo: 0.9, lid: 0.3, brL: 7, brR: 7 }).to(2.9, 0.3, { hy: 6, ht: 0.08 }).to(3.3, 0.15, { lm: 0, lookX: BX, lookY: 1250, eo: 0.5, lid: 1, hy: 20, brL: 0, brR: 0 });
  b.to(LT[0], 0.05, { pop: 1.3, eo: 1, lid: 0, lookX: LAND[0][0], lookY: LAND[0][1], hs: 1.05, hy: 4, brL: 12, brR: 12 }, 'out');
  b.to(LT[0] + 0.03, 0.16, { lHead: 0, rHead: 0, lx: BX - 136, ly: 1094, rx: BX + 122, ry: 1096, lf: 0, rf: 0 }).to(LT[0] + 0.09, 0.12, { pop: 1, hs: 1, ts: 0.88, baL: 1, baR: 1 });
  b.to(LT[1] - 0.06, 0.05, { lookX: LAND[1][0], lookY: LAND[1][1] }).to(LT[1], 0.05, { pop: 1.35, lean: 0.07, hy: -6, hs: 1.06 }, 'out').to(LT[1] + 0.07, 0.12, { pop: 1, lean: 0, hy: 22, ts: 0.8, hs: 1, eo: 0.55, lid: 1, sm: -1, brL: 2, brR: 2 });
  b.to(LT[2], 0.05, { ts: 0.7, hs: 0.93, lookX: LAND[2][0], lookY: LAND[2][1] }, 'out').to(LT[2] + 0.07, 0.1, { ts: 0.72, hs: 1, hy: 30 });
  b.to(LT[3], 0.06, { ts: 0.52, hs: 0.88, hy: 52, eo: 0.2 }, 'out').to(LT[3] + 0.08, 0.12, { ts: 0.55, hs: 1, hy: 48, eo: 0.4, bob: 0.35, lookX: BX - 70, lookY: 1320 });
  b.to(LT[3], 0.16, { lx: BX - 96, ly: 1084, rx: BX + 142, ry: 1094 });
  b.to(LT[4], 0.05, { hs: 0.82, eo: 0.03 }, 'out').to(LT[4] + 0.07, 0.14, { hs: 1, eo: 0.3 });
  b.to(5.9, 0.06, { lookX: SX, lookY: 690, eo: 0.52, brL: 8 }).to(6.74, 0.08, { lookX: BX - 70, lookY: 1320, eo: 0.35, brL: 0 });
  b.to(7.62, 0.06, { pop: 1.3, eo: 1, lid: 0, lookX: SX, lookY: 620, hy: 30, ts: 0.64, brL: 12, brR: 12 }, 'out').to(7.76, 0.14, { pop: 1, eo: 0.82, hy: 36, baL: 0, baR: 0, sm: -0.3, mw: 0.6 });
  b.to(7.94, 0.25, { ts: 1.1, lean: -0.2, hx: -6, hy: 0, ht: -0.04, lookX: SX + 66, lookY: 935, eo: 0.72, brL: 14, brR: -5, baL: 0, baR: -0.8, sm: -0.35, msk: 0.8, mw: 0.55, bob: 0.8 }, 'back');
  b.to(8.0, 0.2, { lHead: 1, lox: -20, loy: 128, lf: 1, la: -1.45 }).set(8.0, { lp: 'fist' }).to(7.94, 0.22, { rx: BX + 76, ry: 1056 });
  b.to(8.3, 0.1, { ht: 0.06, brL: 17 }).to(8.45, 0.1, { ht: -0.03 });
  b.to(8.57, 0.08, { ts: 0.96, hs: 0.9, eo: 0.45, lookX: SX + 152, lookY: 872 });
  b.to(8.65, 0.06, { ts: 1.22, lean: 0.03, hx: 6, hs: 1.2, pop: 1.6, pup: 0.62, eo: 1, mo: 0.8, sm: 0.7, msk: 0, mw: 0.9, brL: 15, brR: 15, baR: 0, spike: 1, lHead: 0, lx: BX - 158, ly: 706, rx: BX + 150, ry: 700, lf: 0 }, 'out').set(8.66, { lp: 'open', rp: 'open' });
  b.to(8.8, 0.12, { ts: 1.06, lean: -0.06, hx: 0, hs: 1, pop: 1, pup: 1, mo: 0.6, sm: 1, mw: 1, teeth: 1, spike: 0.2, brL: 9, brR: 9, lookX: SX, lookY: 690 });
  b.to(8.84, 0.08, { lx: BX - 46, ly: 936, rx: BX + 30, ry: 936, lf: 1, la: -0.9, rf: 1, ra: -2.2 }).to(8.95, 0.07, { lx: BX - 112, ly: 906, rx: BX + 96, ry: 906 }).to(9.03, 0.06, { lx: BX - 46, ly: 936, rx: BX + 30, ry: 936 }).to(9.12, 0.07, { lx: BX - 112, ly: 906, rx: BX + 96, ry: 906 });
  b.to(9.26, 0.2, { ts: 0.7, hs: 0.9, hy: 20, eo: 0.05, lean: -0.1 });
  b.set(9.5, { x: BX + 22, ts: 1.12, lean: 0, hx: -10, hy: -6, ht: 0.04, hs: 1.08, cam: 0, lm: 2, eo: 1, pop: 1.2, pup: 1, lid: 0, sm: 1, mo: 0.85, teeth: 1, msk: 0, mw: 1, brL: 13, brR: 13, baL: 0, baR: 0, spike: 0.5, lHead: 0, rHead: 0, lx: BX - 118, ly: 962, lp: 'open', la: -2.5, lf: 1, rx: BX + 114, ry: 640, rp: 'point', ra: -1.4, rf: 1, bob: 1.5, tap: 1 });
  b.to(9.5, 0.1, { ts: 0.95, hs: 0.95 }).to(9.6, 0.12, { ts: 1.06, hs: 1.03 }).to(9.72, 0.14, { ts: 1.0, hs: 1, pop: 1, spike: 0.1 });
  b.to(10.25, 0.05, { cam: 1, lm: 0, mo: 0.65 }).to(10.29, 0.07, { ry: 604 }, 'out').to(10.38, 0.12, { ry: 640 });
  b.blink(11.2).to(11.62, 0.05, { cam: 0, lookX: HX, lookY: 330 }).to(12.14, 0.05, { cam: 1 }).blink(12.46).blink(13.3);
}
{ // props
  const p = PR;
  p.to(1.6, 0.4, { wr: -0.06 }).to(2.2, 0.16, { wy: 948, wr: 0.2 });
  p.to(2.38, 0.1, { wy: 880, wr: PI }, 'out');
  p.to(2.5, 0.07, { wy: 944, wflex: 1 }, 'in').to(2.57, 0.07, { wy: 884, wflex: -0.6 }, 'out').to(2.66, 0.06, { wy: 948, wflex: 1 }, 'in').to(2.74, 0.07, { wy: 886, wflex: -0.6 }, 'out').to(2.84, 0.06, { wy: 944, wflex: 1 }, 'in').to(2.92, 0.08, { wy: 896, wflex: -0.3 }, 'out').to(3.02, 0.1, { wy: 916, wflex: 0 });
  p.to(3.14, 0.2, { wy: 1010, wx: SX - 4, wr: PI + 0.2 }, 'in').to(3.34, 0.07, { wheld: 0, wy: 1078, wr: PI + 0.34, wsy: 0.55 }, 'in');
  // the plain box: hops when the letters hit, starts when it is looked at, jumps at the idea
  for (const T of LT.slice(0, 4)) p.to(T, 0.05, { bdy: -15, bsq: -0.06 }, 'out').to(T + 0.05, 0.07, { bdy: 0, bsq: 0.1 }, 'in').to(T + 0.12, 0.08, { bsq: 0 });
  p.to(7.2, 0.08, { bsq: 0.16 }).to(7.28, 0.07, { bsq: -0.16, bdy: -26, bbend: 0.16 }, 'out').to(7.36, 0.08, { bsq: 0.13, bdy: 0 }, 'in').to(7.44, 0.1, { bsq: 0, bbend: 0.06 });
  p.to(7.58, 0.06, { bsq: -0.12, bdy: -16, bbend: 0.2 }, 'out').to(7.66, 0.08, { bsq: 0.08, bdy: 0 }, 'in').to(7.74, 0.12, { bsq: 0, bbend: 0 });
  p.to(7.58, 0.08, { flare: 1 }, 'out').to(7.7, 0.5, { flare: 0.3 }).to(8.3, 1.0, { flare: 0.22 });
  p.to(5.14, 0.1, { tvk: 1 }, 'out').to(5.3, 0.5, { tvk: 0.25 }).to(7.1, 0.3, { tvk: 0 });
  // pad and pencil
  p.set(7.72, { padheld: 1, padx: SX + 10, pady: 1050, padr: -0.4, pads: 0.8, pen: 1 }).to(7.72, 0.08, { padx: SX + 66, pady: 928, padr: -0.08, pads: 1.12 }, 'back');
  p.to(7.8, 0.74, { padprog: 1 }, 'lin');
  p.to(8.55, 0.06, { padface: 0.12, padx: SX + 110, pady: 900 }).to(8.61, 0.07, { padface: 1, padx: SX + 152, pady: 872, padr: 0.07, pads: 1.3 }, 'back');
  p.set(8.72, { pen: 0 }).to(9.26, 0.2, { pady: 1010 });
  // hero: the trophy box arrives on the cut, overshoots, settles; the second box bows on "box."
  p.set(9.5, { padheld: 0, pen: 0, wheld: 0, flare: 0.25, boxy: 440, msq: -0.12, bsq: 0, bdy: 0, bbend: 0 });
  p.to(9.5, 0.1, { boxy: 494, msq: 0.12 }).to(9.6, 0.12, { boxy: 460, msq: -0.04 }).to(9.72, 0.14, { boxy: 470, msq: 0 });
  p.to(10.28, 0.08, { msq: 0.1 }).to(10.36, 0.16, { mbend: -0.55, msq: 0 }, 'out').to(10.62, 0.2, { mbend: 0.1 }).to(10.82, 0.16, { mbend: 0 });
}

// ---------------------------------------------------------------- time, beat, camera
function beatPh(t) { // 100 bpm; the pulse of the mix restarts at 5.086 and 9.511
  if (t < 4.592) return frac((t - 3.392) / BEAT);
  if (t < 5.086) return (t - 4.592) / 0.494;
  if (t < 9.5) return frac((t - 5.086) / BEAT);
  return frac((t - 9.511) / BEAT);
}
const SHOT = (i) => (i < 45 ? 0 : i < 285 ? 1 : 2);
const F0 = [0, 45, 285];
function camAt(t, i) {
  const sh = SHOT(i);
  if (sh === 0) return { cx: 272, cy: 450, z: 2.56 + 0.14 * (t / 1.5) };
  if (sh === 1) { const u = E.io(clamp((t - 5.0) / 1.5)); return { cx: lerp(540, 500, u), cy: lerp(960, 852, u), z: lerp(1, 1.17, u) + 0.02 * clamp((t - 6.5) / 3) }; }
  const u = clamp((t - 9.5) / 4.4); return { cx: 550, cy: 792 - 6 * u, z: 1.03 + 0.045 * E.out(u) };
}

// ---------------------------------------------------------------- moth, tag, letters
function mothAt(t) {
  if (t < 2.7) return null;
  const tau = t - 2.7; const [lx, ly] = lampPos(t); const orb = [lx + Math.cos(t * 4.1) * 62, ly + 34 + Math.sin(t * 5.3) * 26 + Math.sin(t * 9) * 6];
  if (tau > 2.4) return { x: orb[0], y: orb[1], s: 0.85 };
  const w0 = [SX + 10, 990]; const u = clamp(tau / 2.4), e = u * u * (3 - 2 * u);
  const fx = w0[0] + Math.sin(tau * 7) * 40 * (1 - u) + tau * 120, fy = w0[1] - tau * 150 + Math.cos(tau * 11) * 22 + 20;
  return { x: lerp(fx, orb[0], e * e), y: lerp(fy, orb[1], e), s: lerp(1.5, 0.85, u), front: tau < 1.3 };
}
function tagAngle(t) { const tau = t - 9.5; if (tau < 0) return 1; return 0.62 * Math.exp(-2.0 * tau) * Math.cos(TAU * tau / 1.12) + 0.035 * Math.sin(TAU * tau / 2.4 + 1); }
function tagPos(t) { const a = tagAngle(t); return [TAGP.x + Math.sin(a) * TAGP.L, TAGP.y + Math.cos(a) * TAGP.L + 60]; }
function landSq(d) { return d < 0 ? 0 : d < 0.07 ? 0.42 * (1 - d / 0.07) + 0 : d < 0.14 ? -0.1 * Math.sin((d - 0.07) / 0.07 * PI) : 0; }
function bez(a, c, b, u) { const v = 1 - u; return [v * v * a[0] + 2 * v * u * c[0] + u * u * b[0], v * v * a[1] + 2 * v * u * c[1] + u * u * b[1]]; }
// i: 0..3 land on the table, 4 on BUD's head, 5 on SLIM's head. hs / hb: head-top anchors
function letterAt(i, t, ks, kb) {
  const T = LT[i], t0 = T - 0.58; if (t < t0) return null;
  let end, er, es = 1, tent = 0;
  if (i < 4) { end = [LAND[i][0], LAND[i][1]]; er = LAND[i][2]; es = LAND[i][3]; }
  else { const k = i === 4 ? kb : ks; end = k.hl(0, i === 4 ? -112 : -132); er = k.hr; tent = 1; }
  if (t < T) {
    const u = (t - t0) / 0.58, e = u * (0.6 + 0.4 * u); const st = FROM[i]; const c = [lerp(st[0], end[0], 0.55), Math.min(st[1], end[1]) - 190];
    const q = bez(st, c, end, e), q2 = bez(st, c, end, Math.min(1, e + 0.05)); const k = smooth((u - 0.72) / 0.28);
    return { x: q[0], y: q[1], rot: lerp(Math.atan2(q2[1] - q[1], q2[0] - q[0]) * 0.25 + (st[0] > 540 ? -0.2 : 0.2), er, k), flap: lerp(Math.sin(t * TAU * 6.2 + i) * 1.05, tent ? -0.6 : 0, k), sy: lerp(1, tent ? 0.9 : 0.56, k), s: lerp(0.5, 1, u) * es, sq: 0, air: 1 };
  }
  const d = t - T;
  if (i === 5 && t > 5.56) { // slides off SLIM's head as he looks up
    const u = clamp((t - 5.56) / 0.5), e = u * u; const a = ks.hl(-10, -132), b = [SX - 176, 1104]; const q = bez(a, [SX - 190, a[1] - 40], b, e);
    return { x: q[0], y: q[1], rot: lerp(ks.hr, -0.42, u) + Math.sin(u * PI) * -0.5, flap: lerp(-0.6, 0, e), sy: lerp(0.9, 0.56, e), s: 1, sq: landSq(t - 6.06) };
  }
  if (i === 4 && t > 7.96) {
    const u = clamp((t - 7.96) / 0.5), e = u * u; const a = kb.hl(10, -112), b = [BX + 150, 1108]; const q = bez(a, [BX + 190, a[1] - 60], b, e);
    return { x: q[0], y: q[1], rot: lerp(kb.hr, 0.4, u) + Math.sin(u * PI) * 0.5, flap: lerp(-0.6, 0, e), sy: lerp(0.9, 0.56, e), s: 1, sq: landSq(t - 8.46) };
  }
  return { x: end[0], y: end[1], rot: er, flap: tent ? -0.6 : 0, sy: tent ? 0.9 : 0.56, s: es, sq: landSq(d), d };
}
const jolt = (t) => { let j = 0; for (let i = 0; i < 4; i++) { const d = t - LT[i]; if (d >= 0 && d < 0.2) j = Math.max(j, (i === 3 ? 9 : 6) * Math.exp(-d / 0.05)); } return j; };

// ---------------------------------------------------------------- the film
export function create(cv, W, H, q) {
  const out = cv.getContext('2d'); const u = W / 1080; const raw = !!(q && q.get('raw'));
  const mk = () => { const c = new OffscreenCanvas(W, H); return [c, c.getContext('2d')]; };
  const [sceneCv, sc] = mk(), [celA, ca] = mk(), [celB, cb] = mk();
  initProps();
  const kWide = Math.min(1.32, 1.32 * u + 0.2), kTv = 2.75 * u;
  const roomWide = makeRoom(kWide), tableWide = makeTable(kWide);
  const roomTv = makeRoom(kTv, { x0: -20, y0: -20, x1: 580, y1: 960 });
  const film = makeFilm(W, H);
  const setCam = (c, cam) => c.setTransform(cam.z * u, 0, 0, cam.z * u, (540 - cam.cx * cam.z) * u, (960 - cam.cy * cam.z) * u);
  const toScreen = (cam, x, y) => [((x - cam.cx) * cam.z + 540) * u, ((y - cam.cy) * cam.z + 960) * u];

  function poseOf(tr, C, t, moth, tag) {
    const p = tr.at(t);
    if (p.lm > 0.01) { const tg = p.lm > 1.5 ? tag : moth; if (tg) { const k = Math.min(1, p.lm); p.lookX = lerp(p.lookX, tg[0], k); p.lookY = lerp(p.lookY, tg[1], k); p.cam *= 1 - k; } }
    return p;
  }

  function render(i, t) {
    const sh = SHOT(i); const f0 = F0[sh]; const fi = f0 + Math.floor((i - f0) / 2) * 2; const tc = fi / FPS; // drawings on twos
    const cam = camAt(t, i); const ph = beatPh(tc); const pr = PR.at(tc);
    const mo = mothAt(tc); const tg = tagPos(tc);
    const pen = 6.2 / cam.z; // even line weight on screen
    // ---- poses
    const ps = poseOf(SL, SLIM, tc, mo && [mo.x, mo.y], tg), pb = poseOf(BD, BUD, tc, mo && [mo.x, mo.y], tg);
    // wallet in SLIM's hands
    if (sh === 1 && pr.wheld > 0.01) { const a = rot(-96, 0, pr.wr), b = rot(96, 0, pr.wr); const L = a[0] < b[0] ? a : b, R = a[0] < b[0] ? b : a; ps.lx = lerp(ps.lx, pr.wx + L[0], pr.wheld); ps.ly = lerp(ps.ly, pr.wy + L[1], pr.wheld); ps.rx = lerp(ps.rx, pr.wx + R[0], pr.wheld); ps.ry = lerp(ps.ry, pr.wy + R[1], pr.wheld); }
    // pad in the left hand, pencil in the right
    let penTip = null;
    if (sh === 1 && pr.padheld > 0.5) {
      const h = rot(-58 * pr.pads * Math.max(0.3, pr.padface), 44 * pr.pads, pr.padr); ps.lx = pr.padx + h[0]; ps.ly = pr.pady + h[1]; ps.lf = 1; ps.la = -0.5;
      if (ps.scrib > 0.01) { const n = Math.round(tc * 15); const sx = (hash(n * 3 + 1) - 0.5) * 70, sy = (hash(n * 5 + 2) - 0.5) * 86; penTip = [pr.padx + sx * 0.9, pr.pady + 10 + sy]; const hx = penTip[0] + 34, hy = penTip[1] - 40; ps.rx = lerp(ps.rx, hx, ps.scrib); ps.ry = lerp(ps.ry, hy, ps.scrib); ps.rf = 1; ps.ra = 2.3; }
    }
    // trophy box in both hands
    const bobBox = sh === 2 ? 5 * Math.cos(TAU * (ph - 0.1)) * 1.2 : 0;
    if (sh === 2) { const by = pr.boxy + bobBox; ps.lx = HX - 92; ps.ly = by + 6; ps.rx = HX + 92; ps.ry = by + 6; }
    const ks = solve(SLIM, ps, ph), kb = solve(BUD, pb, sh === 2 ? ph + 0.5 : ph);
    // follow-through for hair, strings and curls: where the head was a moment ago
    const lagOf = (tr, C, k, phs) => { const t1 = Math.max(F0[sh] / FPS, tc - 0.1); const p1 = poseOf(tr, C, t1, null, null); if (sh === 2 && C === SLIM) { p1.lx = k.p.lx; p1.ly = k.p.ly; p1.rx = k.p.rx; p1.ry = k.p.ry; } const k1 = solve(C, p1, phs - 0.1 / BEAT); const dx = clamp(k1.H[0] - k.H[0], -34, 34), dy = clamp(k1.H[1] - k.H[1], -34, 34); return [dx * 0.8, dy * 0.8]; };
    ks.lag = lagOf(SL, SLIM, ks, ph); kb.lag = lagOf(BD, BUD, kb, sh === 2 ? ph + 0.5 : ph);

    // ---- background painting
    sc.setTransform(1, 0, 0, 1, 0, 0); sc.globalAlpha = 1; sc.globalCompositeOperation = 'source-over'; sc.fillStyle = '#000'; sc.fillRect(0, 0, W, H);
    setCam(sc, cam); sc.imageSmoothingQuality = 'high'; blit(sc, sh === 0 ? roomTv : roomWide);
    use(sc); S.ink = pen; S.seed = fi; S.n = 0; S.boil = 0.8 / cam.z;
    // moving parts of the world
    const flick = 0.5 + 0.5 * n1(i * 1.9, 3) * 0.9 + (hash(i * 17) - 0.5) * 0.3;
    const tvFl = clamp(flick + pr.tvk * 0.6);
    if (sh === 2) sunburst(sc, HX, pr.boxy - 150, tc * 0.16, 0.13 * smooth((t - 9.5) / 0.35));
    drawLampLight(sc, t, pr.flare); tvGlow(sc, tvFl + pr.tvk);
    drawCityLights(sc, tc); drawSteam(sc, tc); drawClockPendulum(sc, tc);
    // television: bounces with the beat, hops on the year card and on the flare that catches SLIM's eye
    const beatSq = 0.02 * Math.pow(Math.max(0, Math.cos(TAU * ph)), 3);
    let tvsq = beatSq, ant = 0.05 * Math.sin(TAU * (ph + 0.2)), card = 0;
    const imp = (t0, a) => { const d = tc - t0; if (d < 0) return; ant += a * Math.exp(-d * 4.5) * Math.sin(d * 24); if (d < 0.08) tvsq += a * 0.5 * (1 - d / 0.08); else if (d < 0.2) tvsq -= a * 0.28 * Math.sin((d - 0.08) / 0.12 * PI); };
    if (sh === 0) { imp(0.47, 0.34); const d = tc - 0.47; card = d < 0 ? 0 : d < 0.07 ? 1.4 : d < 0.14 ? 0.9 : d < 0.2 ? 1.06 : 1; }
    if (sh === 1) imp(5.14, 0.24);
    drawTV(sc, { t: tc, tf: i, flick: tvFl, card, sq: tvsq, ant });
    drawLamp(sc, t, pr.flare);
    if (mo && !mo.front) drawMoth(sc, mo.x, mo.y, fi % 4 < 2, Math.sin(tc * 6) * 0.4, mo.s);

    // ---- cel A: chairs, legs, bodies, heads
    const cels = sh !== 0;
    if (cels) {
      ca.setTransform(1, 0, 0, 1, 0, 0); ca.clearRect(0, 0, W, H); setCam(ca, cam); use(ca); S.n = 1000;
      if (sh === 2) { for (const [x, y, r] of [[236, 1634, 0.3], [868, 1652, -0.2], [590, 1694, 0.1]]) drawLetter(ca, x, y, { rot: r, sy: 0.42, s: 1 }); }
      drawBack(ks, ph); drawBack(kb, sh === 2 ? ph + 0.5 : ph);
      // ---- composite cel A, then the table painting
      const mis = (k) => [(hash(fi * 3 + k) - 0.5) * 2.2 * u, (hash(fi * 5 + k) - 0.5) * 2.2 * u];
      const comp = (cel, k) => { const m = mis(k); sc.save(); sc.setTransform(1, 0, 0, 1, 0, 0); sc.shadowColor = 'rgba(0,0,0,0.3)'; sc.shadowBlur = 9 * u; sc.shadowOffsetX = 4 * u; sc.shadowOffsetY = 7 * u; sc.drawImage(cel, m[0], m[1]); sc.restore(); };
      comp(celA, 1);
      const jl = jolt(tc); setCam(sc, cam); blit(sc, tableWide, jl);

      // ---- cel B: table things, held things, arms, effects
      cb.setTransform(1, 0, 0, 1, 0, 0); cb.clearRect(0, 0, W, H); setCam(cb, cam); use(cb); S.n = 5000;
      const c = cb;
      if (sh === 1) {
        drawCards(c, 176, 1066 + jl);
        drawBowl(c, 646, 1084 + jl, 0, Math.sin(tc * 40) * Math.min(1, jl / 4));
        drawBox(c, 'plain', PBOX.x, PBOX.y + jl + pr.bdy, { s: PBOX.s, sq: pr.bsq + 0.012 * Math.cos(TAU * ph), bend: pr.bbend });
        if (pr.wheld <= 0.01) { c.save(); c.translate(pr.wx, pr.wy + jl); c.scale(1.25, 1.25 * pr.wsy); drawWallet(c, 0, 0, pr.wr, 0); c.restore(); }
        // letters
        const Ls = []; for (let n = 0; n < 6; n++) { const L = letterAt(n, tc, ks, kb); if (L) Ls.push([n, L]); }
        for (const [n, L] of Ls) if (!L.air && n < 3) drawLetter(c, L.x, L.y + jl * 0.6, L);
        for (const [n, L] of Ls) if (!L.air && n >= 4) drawLetter(c, L.x, L.y, L);
        if (pr.wheld > 0.01) { c.save(); c.translate(pr.wx, pr.wy); c.scale(1.25, 1.25); drawWallet(c, 0, 0, pr.wr, pr.wflex); c.restore(); }
        if (pr.padheld > 0.5) drawPad(c, pr.padx, pr.pady, pr.padr, pr.padprog, pr.padface, pr.pads);
        if (pr.pen > 0.5) { if (penTip) drawPencil(c, penTip[0], penTip[1], -0.87); else { const a = ks.p.ra + 0.5; drawPencil(c, ks.HR[0] - Math.cos(a) * 34, ks.HR[1] - Math.sin(a) * 34, a); } }
        drawArms(ks); drawArms(kb);
        for (const [n, L] of Ls) if (L.air || n === 3) drawLetter(c, L.x, L.y + (L.air ? 0 : jl * 0.6), L);
        // hits
        for (let n = 0; n < 6; n++) { const d = (tc - LT[n]) / 0.22; if (d < 0 || d >= 1) continue; const L = n < 4 ? LAND[n] : null; const q = L ? [L[0], L[1]] : (n === 4 ? kb : ks).hl(0, n === 4 ? -112 : -132); impact(c, q[0] + (n < 4 ? 84 * (n % 2 ? -1 : 1) : 0), q[1] - 26, d, n === 3 ? 1.35 : 0.9); puff(c, q[0] - (n < 4 ? 60 * (n % 2 ? -1 : 1) : 0), q[1] + 6, d, 1); }
        // the shake: sweat, then the moth
        for (const [t0, sd] of [[2.5, -1], [2.66, 1], [2.84, -1]]) { const d = (tc - t0) / 0.34; sweat(c, ks.H[0] + sd * 96, ks.H[1] - 70, sd < 0 ? PI + 0.5 : -0.5, d); }
        for (const t0 of [2.5, 2.66, 2.84]) { const d = (tc - t0) / 0.14; if (d >= 0 && d < 1) { line(seg(pr.wx - 30, pr.wy + 60, pr.wx - 34, pr.wy + 92), pen * 0.7); line(seg(pr.wx, pr.wy + 66, pr.wx, pr.wy + 104), pen * 0.7); line(seg(pr.wx + 30, pr.wy + 60, pr.wx + 34, pr.wy + 92), pen * 0.7); } }
        if (mo && mo.front) { drawMoth(c, mo.x, mo.y, fi % 4 < 2, Math.sin(tc * 6) * 0.4, mo.s); const d = (tc - 2.7) / 0.2; puff(c, SX + 10, 990, d, 0.8); }
        // look-lines: eyes to the TV, then eyes to the cereal box
        const e0 = eyePos(ks, 0);
        if (tc >= 5.74 && tc < 7.04) { const tv = [TV.sx + TV.sw - 6, TV.sy + TV.sh - 4]; dashes(c, e0[0] - 26, e0[1] - 30, tv[0], tv[1], clamp((tc - 5.74) / 0.2), (fi * 4) % 30); }
        if (tc >= 7.06 && tc < 7.46) dashes(c, e0[0] + 50, e0[1] + 30, PBOX.x - 30, PBOX.y - 150 + pr.bdy, clamp((tc - 7.04) / 0.1), (fi * 4) % 30);
        takeLines(c, PBOX.x, PBOX.y - 100, 66, (tc - 7.28) / 0.22, 7);
        takeLines(c, ks.H[0], ks.H[1] - 30, 190, (tc - 7.58) / 0.3);
        takeLines(c, kb.H[0], kb.H[1] - 10, 172, (tc - 8.65) / 0.3);
        if (penTip) { speedArcs(c, penTip[0] + 4, penTip[1], 46, hash(fi) * 6, 0); for (let n = 0; n < 3; n++) { const a = hash(fi * 7 + n) * TAU, r = 50 + hash(fi * 11 + n) * 40; line(seg(penTip[0] + Math.cos(a) * r, penTip[1] + Math.sin(a) * r * 0.7, penTip[0] + Math.cos(a) * (r + 12), penTip[1] + Math.sin(a) * (r + 12) * 0.7), pen * 0.6); } }
        for (const t0 of [8.92, 9.09]) impact(c, BX - 8, 930, (tc - t0) / 0.14, 0.5);
      } else {
        drawBowl(c, 668, 1086, 0, 0); drawCards(c, 880, 1080);
        drawBox(c, 'mccain', MBOX.x, MBOX.y + pr.mdy, { s: MBOX.s, sq: pr.msq + 0.02 * Math.cos(TAU * ph), bend: pr.mbend });
        const by = pr.boxy + bobBox;
        for (let n = 0; n < 3; n++) { const d = (tc - 9.5) / 0.2; if (d < 1) line(seg(HX - 70 + n * 70, by + 40 + d * 60, HX - 70 + n * 70, by + 150 + d * 90), pen * 0.8); }
        drawBox(c, 'obama', HX - 15 * OBOX.s, by, { s: OBOX.s, sq: 0.03 * Math.cos(TAU * (ph - 0.1)) + (tc < 9.6 ? -0.08 * (1 - (tc - 9.5) / 0.1) : 0), rot: 0.02 * Math.sin(TAU * (ph * 0.5 + 0.1)) });
        drawArms(ks); drawArms(kb);
        const ta = tagAngle(tc); drawTag(c, TAGP.x, TAGP.y, TAGP.L, ta);
        // sparkles: a run on the ticking of the mix, then one on every beat
        const cx0 = HX, cy0 = by - 156 * OBOX.s; const spots = [[-150, -150], [150, -120], [-166, 10], [160, 40], [-120, 150], [0, -206], [136, -196], [-60, -214]];
        for (let n = 0; n < 8; n++) { const t0 = 9.58 + n * 0.14; sparkle(c, cx0 + spots[n][0], cy0 + spots[n][1], 30 + (n % 3) * 9, (tc - t0) / 0.34); }
        for (let n = 2; n < 8; n++) { const t0 = 9.511 + n * BEAT + 0.3; const s = spots[(n * 3) % 8]; sparkle(c, cx0 + s[0], cy0 + s[1], 30, (tc - t0) / 0.4); sparkle(c, MBOX.x + (n % 2 ? 120 : -96), MBOX.y - 250 + (n % 3) * 40, 22, (tc - t0 - 0.3) / 0.4); }
      }
      comp(celB, 2);
    } else {
      // shot 1 has no cels in frame: only the set (the founders are found on the cut)
    }
    // ---- iris
    let ir = null;
    if (t < 0.9) { const p0 = toScreen(cam, TVC[0], TVC[1]); const d = clamp((t - 0.2) / 0.62); ir = [p0[0], p0[1], (190 + 14 * Math.sin(t * 30) * (t < 0.2 ? 1 : 0) + 2000 * d * d) * u]; }
    if (t > 13.25) { const d = smooth((t - 13.25) / 0.7); ir = [500 * u, 700 * u, lerp(1420, 660, d) * u]; }
    if (ir) { sc.setTransform(1, 0, 0, 1, 0, 0); sc.fillStyle = '#000'; sc.beginPath(); sc.rect(0, 0, W, H); sc.arc(ir[0], ir[1], ir[2], 0, TAU, true); sc.fill('evenodd'); sc.strokeStyle = 'rgba(0,0,0,0.5)'; sc.lineWidth = 10 * u; sc.beginPath(); sc.arc(ir[0], ir[1], ir[2], 0, TAU); sc.stroke(); }
    if (raw) { out.setTransform(1, 0, 0, 1, 0, 0); out.drawImage(sceneCv, 0, 0); } else film(out, sceneCv, i);
  }
  return { render };
}
