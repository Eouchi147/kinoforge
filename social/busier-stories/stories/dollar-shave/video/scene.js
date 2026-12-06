// scene.js: "The $4,500 video" as a 1930s rubber-hose theatrical short (two-strip colour, 9:16, 30 fps).
// Every time below is looked up from timeline.json by word text and beat (tl.s('crashed', 3)), never hard-coded, so a
// re-voiced narration re-times the film. Drawings are on twos (restarted at every cut), camera and film damage on ones.
//
// SHOTS (cuts and irises on beat starts; inside a beat, cuts land 3 frames before their word)
//  0 hook      0 .. beat 1        Frame 0: the server cabinet mid-explosion (lid in the air, steam, sparks, film strips),
//                                 the founder recoiling, hat flying. Hat lands, lid bonks back, dizzy stars; "video": he
//                                 points at it, sheepish; "crashed": a second hiccup; "first hour": the wall clock races
//                                 an hour and rings. Iris closes on the cabinet.
//  1 march     beat 1 .. Michael  Art Deco title card: "March" lands, "2012." stamps.
//  2 projector Michael .. beat 2  Warehouse: the founder strides in, tips his hat on "Dubin", snaps his fingers on "posts":
//                                 the projector on legs wakes and throws the picture; the screen spells "Dollar" "Shave"
//                                 "Club" on the words. Iris closes on the screen.
//  3 shoot     beat 2 .. "It"     The shoot: clapperboard snaps on "shot"; on "eight hours" the wall clock races eight
//                                 turns and the light sweeps; on "warehouse" the camera pulls back on bouncing boxes.
//  4 cost      "It" .. beat 3     Title card: "about" "four thousand" "five hundred" "dollars." land on their words; the
//                                 small money bag hops on.
//  5 crash     beat 3 .. "In"     The cabinet swallows a stream of envelopes, sweats, shakes and blows its top on
//                                 "crashed." (the hook's image, now in its place).
//  6 flood     "In" .. beat 4     The loading door: the clock over it races on "forty eight hours"; the shutter flies up on
//                                 "twelve" and the customers pour in, envelopes flocking above them.
//  7 director  beat 4 .. beat 5   The stage: the director in the spotlight with his megaphone; on "fifty" a fat money bag
//                                 drops on the seesaw and catapults the small one.
//  8 lesson    beat 5 .. beat 6   Title card, two pages: "The lesson" / "You don't need a big budget." (the fat bag
//                                 deflates) / "You need a clear, honest pitch, with some personality." (the razor tips
//                                 its boater on "personality").
//  9 street    beat 6 .. Busier   The crowd bounces up to the barber shop; the door opens on "ready".
// 10 turn      Busier .. "an"     Title card, two pages. Page 1: "Busier" "is one system" "that answers" "every one:" land
//                                 on their words; five customers wait at the foot of the card, each pops a speech bubble
//                                 on "answers" and gets a tick on "every one:". Page 2 (flip on "a"): "a chat" lands, a
//                                 drawn web page springs up, a customer's bubble pops on "chat" and the reply bubble with a
//                                 tick answers on "website,"; "on your website," lands under it.
// 11 desk      "an" .. busier.ca  Inside the barber shop, a sign hangs from the ceiling with the feature's own words.
//                                 "an AI receptionist on your phone,": the candlestick telephone rings, wakes on "AI",
//                                 lifts its receiver on "receptionist" and talks through "phone,". Cut on "and": "online
//                                 booking,": it stamps Booked in the ledger on "booking,". Cut on "open": wide, "open day
//                                 and night.": the sun beams on "day", sets on "night." as the moon rises, the room goes
//                                 teal, the lamp glows and it stamps Booked again.
// 12 lockup    busier.ca .. end   Iris opens on the Busier lockup in an Art Deco frame (crisp, drawn after the film pass).
import { S, use, TAU, clamp, lerp, smooth, hash, rot, n1, INK, WHITE, P, seg, line, shape, ell, spline, poly, rrect, star, fill, qcurve } from './ink.js';
import { POSE0, FOUNDER, DIRECTOR, solve, drawActor, walker, bowler, beret, face, glove } from './cast.js';
import { local, server, SRV, machine, razor, clock, bag, phone, ledger, stamp, sun, moon, envelope, box, cloud, spark, impact, puff, sweat, takeLines, sparkle, dizzy, speedLines, clapper, screen, SCR, shutter, pole, seesaw, shade, mix } from './props.js';
import { WH, ST, SH as STR, IN, makeWarehouse, makeStage, makeStreet, makeInside, makeDesk, blit, rgba } from './sets.js';
import { CARD, makeCard, rays, drawCard, landWord, fitFont, lockup } from './cards.js';
import { makeFilm } from './film.js';

const FPS = 30, PI = Math.PI;
const E = {
  hold: (u) => (u >= 1 ? 1 : 0), lin: (u) => u, io: (u) => u * u * (3 - 2 * u), in: (u) => u * u, out: (u) => 1 - (1 - u) * (1 - u) * (1 - u),
  back: (u) => { const c = 2.2; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); },
};
class Tracks { // keyframe tracks, one per channel, so parts overlap (from scenes/vintage/scene.js)
  constructor(def) { this.def = def; this.tr = {}; }
  arr(k) { return this.tr[k] || (this.tr[k] = [[-10, this.def[k], 'hold']]); }
  val(k, t) { const a = this.tr[k]; if (!a) return this.def[k]; let i = a.length - 1; while (i > 0 && a[i][0] > t) i--; const k0 = a[i], k1 = a[i + 1]; if (!k1 || typeof k0[1] !== 'number' || typeof k1[1] !== 'number') return k0[1]; return k0[1] + (k1[1] - k0[1]) * E[k1[2]](clamp((t - k0[0]) / (k1[0] - k0[0]))); }
  cut(k, t) { const v = this.val(k, t); const a = this.arr(k); while (a.length > 1 && a[a.length - 1][0] >= t) a.pop(); return v; }
  set(t, vals) { for (const k in vals) { this.cut(k, t); this.arr(k).push([t, vals[k], 'hold']); } return this; }
  to(t, dur, vals, ease = 'io') { for (const k in vals) { if (typeof vals[k] !== 'number') { this.set(t, { [k]: vals[k] }); continue; } const v0 = this.cut(k, t); const a = this.arr(k); a.push([t, v0, 'hold']); a.push([t + dur, vals[k], ease]); } return this; }
  blink(t) { const v = this.val('eo', t); this.to(t, 0.06, { eo: 0.02 }, 'in'); this.to(t + 0.1, 0.1, { eo: v }, 'out'); return this; }
  at(t) { const p = {}; for (const k in this.def) p[k] = this.val(k, t); return p; }
}
const bump = (d, len = 0.2) => (d < 0 || d > len ? 0 : Math.sin(d / len * PI) * Math.exp(-d * 6)); // a squash pulse after an event
const wob = (d, a = 1, f = 22, k = 6) => (d < 0 ? 0 : a * Math.exp(-d * k) * Math.cos(d * f)); // a decaying wobble

export function create(cv, W, H, q, tl) {
  const out = cv.getContext('2d'); const u = W / 1080; const raw = !!(q && q.get('raw'));
  const mk = () => { const c = new OffscreenCanvas(W, H); return [c, c.getContext('2d')]; };
  const [sceneCv, sc] = mk(), [celCv, cc] = mk();
  const kS = Math.min(1.45, 1.38 * u + 0.08);
  const L = { wh: makeWarehouse(kS), st: makeStage(kS), sr: makeStreet(kS), ins: makeInside(kS), desk: makeDesk(kS), card: makeCard(Math.min(1, u * 1.05 + 0.05)) };
  const film = makeFilm(W, H);
  const ws = tl.s, we = tl.e, B = (i) => tl.B(i).start, DUR = tl.duration;
  const A3 = 0.1; // cuts inside a beat land 3 frames before their word

  // ---------------------------------------------------------------- the shot table
  const SHOTS = [
    ['hook', 0], ['march', B(1)], ['projector', ws('michael', 1) - A3], ['shoot', B(2)], ['cost', ws('it', 2, 1) - A3], ['crash', B(3)],
    ['flood', ws('in', 3, 1) - A3], ['director', B(4)], ['lesson', B(5)], ['street', B(6)], ['turn', ws('busier', 6) - A3], ['desk', ws('an', 6) - A3], ['lockup', ws('busier.ca', 6) - 0.08],
  ].map(([id, t0], n, a) => ({ id, n, t0, f0: Math.round(t0 * FPS) }));
  SHOTS.forEach((s, n) => { s.t1 = n + 1 < SHOTS.length ? SHOTS[n + 1].t0 : DUR + 1; });
  const IRIS_OUT = new Set(['hook', 'projector', 'cost', 'flood', 'director', 'lesson', 'desk']);
  const IRIS_IN = new Set(['march', 'shoot', 'crash', 'director', 'lesson', 'street', 'lockup']);
  const shotOf = (id) => SHOTS.find((x) => x.id === id);
  const shotAt = (i) => { let s = SHOTS[0]; for (const x of SHOTS) if (i >= x.f0) s = x; return s; };

  // ---------------------------------------------------------------- shared helpers
  const pulse = (ph) => Math.pow(Math.max(0, Math.cos(TAU * ph)), 4); // 1 on the strong beat of the score
  const look = (p, wx, wy, x, y, s) => { p.lookX = (wx - x) / s; p.lookY = (wy - y) / s; };
  function hatPoint(C, p, ph, x, y, s) { const k = solve(C, p, ph); const h = k.hl(0, -86); return [x + h[0] * s, y + h[1] * s]; }
  function shadowAt(c, x, y, w, a = 0.3) { c.fillStyle = `rgba(27,19,15,${a})`; c.beginPath(); c.ellipse(x, y, w, w * 0.16, 0, 0, TAU); c.fill(); }
  function walkPose(p, ph, amt = 1, stride = 60) { // a strutting walk: feet alternate, body bobs, arms swing
    const s = Math.sin(ph * TAU), cs = Math.cos(ph * TAU);
    p.flx = -70 + s * stride * amt; p.frx = 70 - s * stride * amt; p.fly = -Math.max(0, cs) * 40 * amt; p.fry = -Math.max(0, -cs) * 40 * amt; p.fla = -Math.max(0, cs) * 0.35 * amt; p.fra = Math.max(0, -cs) * 0.35 * amt;
    p.hy += -Math.abs(cs) * 10 * amt; p.lean += 0.06 * amt;
  }
  // a fast prop leaves multiples (ghost drawings) behind it, a 1930s smear
  function multiples(c, n, back, fn) { for (let k = n; k >= 1; k--) { c.save(); c.globalAlpha = 0.18 + 0.12 * (n - k); fn(back * k / n); c.restore(); } fn(0); }
  function lightBeam(c, x0, x1, y0, dx, y1, a) { // window light falling across the floor
    c.save(); c.globalCompositeOperation = 'screen'; const g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, `rgba(255,236,190,${a})`); g.addColorStop(1, 'rgba(255,236,190,0)'); c.fillStyle = g;
    c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y0); c.lineTo(x1 + dx, y1); c.lineTo(x0 + dx, y1); c.closePath(); c.fill(); c.restore();
  }
  function filmStrip(c, pts, w = 34) { // a ribbon of film with sprocket holes along a path
    if (pts.length < 2) return; const pth = new Path2D(); pth.moveTo(pts[0][0], pts[0][1]); for (let k = 1; k < pts.length; k++) pth.lineTo(pts[k][0], pts[k][1]);
    line(pth, w + S.ink * 2, INK); line(pth, w - 8, P.greyD);
    for (let k = 1; k < pts.length; k++) { const [x0, y0] = pts[k - 1], [x1, y1] = pts[k]; const a = Math.atan2(y1 - y0, x1 - x0), nx = -Math.sin(a), ny = Math.cos(a); const mx = (x0 + x1) / 2, my = (y0 + y1) / 2;
      for (const sd of [-1, 1]) { const h = new Path2D(); h.arc(mx + nx * sd * (w / 2 - 6), my + ny * sd * (w / 2 - 6), 3.4, 0, TAU); fill(h, P.cream); }
      if (k % 2) { c.save(); c.translate(mx, my); c.rotate(a); c.fillStyle = rgba(P.ochreL, 0.7); c.fillRect(-9, -8, 18, 16); c.restore(); } }
  }

  // ---------------------------------------------------------------- the server explosion (shots 0 and 5), as a function of time since the pop
  const SV = { x: 650, y: 1262, s: 1.12 };
  const svTop = () => SV.y - SV.s * (SRV.h + 30);
  function burst(c, d, big = 1, seed = 1) {
    const tx = SV.x, ty = svTop() - 10;
    // the burst behind it all: a jagged two-colour star that flashes and shrinks away
    if (d < 0.75) { const k = d / 0.75, r0 = (220 + 200 * Math.sqrt(k)) * big * (1 - k * k); if (r0 > 10) { const pts = []; const n = 14; for (let j = 0; j < n * 2; j++) { const a = j * PI / n + d * 0.8; const rr = j % 2 ? r0 * (0.5 + 0.12 * hash(seed + j)) : r0 * (0.95 + 0.25 * hash(seed * 3 + j)); pts.push([tx + Math.cos(a) * rr, ty + 40 + Math.sin(a) * rr * 0.9]); } shape(poly(pts, true, 1), P.ochre); const p2 = pts.map(([x, y]) => [tx + (x - tx) * 0.62, ty + 40 + (y - ty - 40) * 0.62]); shape(poly(p2, true, 1), P.coral); } }
  }
  function blast(c, d, big = 1, seed = 1) { // steam column, sparks and film strips d seconds after a pop
    const tx = SV.x, ty = svTop() - 10;
    // film strips flung out of the top, curling
    if (big > 0.5) for (const [sd, ph0] of [[-1, 0.3], [1, 1.4]]) { const life = clamp(d / 1.1); if (life <= 0 || life >= 1) continue; const pts = []; const L = 14; for (let k = 0; k < L; k++) { const v = k / (L - 1) * life; const a = -PI / 2 + sd * (0.5 + v * 2.6) + Math.sin(d * 3 + k * 0.4) * 0.15; const r = 40 + v * 520 * (1 - 0.3 * life); pts.push([tx + sd * 30 + Math.cos(a) * r * 0.8, ty + Math.sin(a) * r - v * 120 + life * life * 260 * v]); } filmStrip(c, pts); }
    // steam: puffs that rise, swell and thin
    const N = big > 0.5 ? 16 : 6; for (let j = N - 1; j >= 0; j--) { const a = d - j * (big > 0.5 ? 0.05 : 0.06); if (a <= 0 || a > 1.6) continue; const yy = ty - (900 * a - 260 * a * a) * (0.6 + 0.4 * big); const r = (36 + 120 * Math.sqrt(a)) * (0.7 + 0.3 * big) * (1 - smooth((a - 1.1) / 0.5)); if (r < 4) continue; const xx = tx + n1(a * 3 + j, j) * 60 * a + (hash(seed * 31 + j) - 0.5) * 90 * a; cloud(c, xx, yy, r, seed * 17 + j, WHITE); }
    // sparks
    const NS = big > 0.5 ? 16 : 9; for (let j = 0; j < NS; j++) { const a = -PI / 2 + (hash(seed * 7 + j) - 0.5) * 2.6; const L = (260 + hash(seed * 11 + j) * 420) * big; const uu = d / (0.55 + hash(j) * 0.25); spark(c, tx + (hash(j * 5) - 0.5) * 120, ty + 30, a, L * Math.sqrt(clamp(uu)), uu); }
    if (d < 0.18) impact(c, tx, ty + 20, d / 0.18, 2.2 * big);
  }

  // ================================================================ choreography (all keyed to words)
  const F = (o = {}) => new Tracks({ ...POSE0, ...o });
  // ---- shot 0: hook
  const tCr0 = ws('crashed', 0), tVid0 = ws('video', 0), tFirst0 = ws('first', 0), tHour0 = ws('hour', 0);
  const T0 = { pop: -0.32, lidLand: Math.min(1.35, tVid0 - 0.5), hatLand: Math.min(0.95, tVid0 - 0.9) };
  const F0 = F({ hat: 0 });
  {
    const f = F0, RE = { lean: -0.3, ts: 1.12, neck: 1.5, pop: 1.55, pup: 0.62, mo: 1, sm: 0.3, teeth: 0, brL: 15, brR: 15, lx: -270, ly: -930, rx: 250, ry: -1000, lp: 'open', rp: 'open', flx: -160, frx: 30, fry: -70, fra: 0.5, cam: 1 };
    f.set(-1, RE);
    f.to(0.0, 0.32, { lean: -0.36, ry: -1030, lx: -290 });
    f.to(0.32, 0.22, { lean: -0.08, ts: 0.86, neck: 1, pop: 1.15, pup: 0.9, mo: 0.4, lx: -175, ly: -520, rx: 175, ry: -540, flx: -110, frx: 70, fry: 0, fra: 0 }, 'in');
    f.to(0.54, 0.22, { ts: 1.0, lean: 0, pop: 1, pup: 1, mo: 0.15, sm: -0.2, brL: 8, brR: 8 }, 'out');
    f.set(T0.hatLand, { hat: 1 }).to(T0.hatLand, 0.06, { hs: 0.84, ts: 0.9, eo: 0.1 }, 'out').to(T0.hatLand + 0.06, 0.16, { hs: 1, ts: 1, eo: 1 });
    f.to(T0.hatLand + 0.2, 0.12, { cam: 0, lookX: 560, lookY: -820, baL: 0.6, baR: 0.6 });
    f.to(T0.lidLand - 0.02, 0.05, { hy: 8, eo: 0.15, ts: 0.94 }, 'out').to(T0.lidLand + 0.08, 0.14, { hy: 0, eo: 1, ts: 1 });
    // "video": he turns to the lens with a sheepish grin and points at the culprit
    f.to(tVid0 - 0.12, 0.16, { cam: 1, sm: 0.85, teeth: 1, mo: 0.3, brL: 10, brR: 4, baL: 0.6, baR: 0.2, rx: 250, ry: -740, rp: 'point', rf: 1, ra: -0.15, lx: -120, ly: -470, lp: 'fist', lean: -0.06 }, 'back');
    // "crashed": the second hiccup makes him jump
    f.to(tCr0 - 0.1, 0.08, { ts: 0.84, hy: 10 }, 'in').to(tCr0, 0.07, { ts: 1.14, pop: 1.5, pup: 0.65, mo: 0.9, sm: 0.2, teeth: 0, lx: -230, ly: -900, rx: 210, ry: -900, rp: 'open', lp: 'open', rf: 0 }, 'out');
    f.to(tCr0 + 0.32, 0.2, { ts: 1, pop: 1, pup: 1, mo: 0.1, sm: -0.5, baL: 1, baR: 1, brL: 8, brR: 8, lx: -160, ly: -460, rx: 160, ry: -470, cam: 0, lookX: 560, lookY: -820 });
    f.blink(tCr0 + 1.0);
    // "first hour": eyes up to the clock, then a wince when it rings
    f.to(tFirst0 - 0.1, 0.12, { lookX: 120, lookY: -1500, brL: 12, brR: 12, sm: -0.2, mo: 0.2 });
    f.to(tHour0 + 0.05, 0.06, { eo: 0.04, sm: -0.6, mo: 0, hs: 0.92, lHead: 1, lox: -86, loy: 10, rHead: 1, rox: 86, roy: 10, lp: 'flat', rp: 'flat' }, 'out');
  }
  const SV0 = new Tracks({ eo: 1, pop: 1.6, pup: 0.6, mo: 1, sm: 0, brL: 16, brR: 16, baL: 0, baR: 0, X: 0, lid: 0, lk0: 0, lk1: 0 });
  {
    const s = SV0; s.set(-1, { eo: 1, pop: 1.6, pup: 0.6, mo: 1, brL: 16, brR: 16 });
    s.to(0.5, 0.3, { pop: 1.2, mo: 0.6 });
    s.set(T0.lidLand, { X: 1, mo: 0.3, sm: -0.4, pop: 1, brL: 4, brR: 4 });
    s.set(T0.lidLand + 1.0, { X: 0 }).to(T0.lidLand + 1.0, 0.1, { eo: 0.62, lid: 1, sm: -0.5, mo: 0.15, baL: 1, baR: 1 });
    s.to(tCr0 - 0.06, 0.06, { eo: 1, pop: 1.5, pup: 0.6, mo: 1, brL: 14, brR: 14, lid: 0 }, 'out').to(tCr0 + 0.4, 0.25, { pop: 1, pup: 1, mo: 0.2, eo: 0.6, lid: 1, brL: 2, brR: 2 });
    s.to(tFirst0, 0.1, { lk0: -0.5, lk1: -0.8 }).to(tHour0 + 0.05, 0.08, { eo: 0.05, sm: -0.8, mo: 0 });
  }

  // ---- shot 2: projector
  const s2 = SHOTS[2], tMich = ws('michael', 1), tDub = ws('dubin', 1), tPosts = ws('posts', 1), tVid1 = ws('video', 1), tComp = ws('company', 1), tDol = ws('dollar', 1), tShv = ws('shave', 1), tClub = ws('club', 1);
  const F2 = F({ x: 0 }); const FX2 = new Tracks({ x: -260 });
  {
    const f = F2; f.set(-1, { sm: 0.7, mo: 0.2, teeth: 0, cam: 0, lookX: 300, lookY: -700, lx: -140, ly: -420, rx: 140, ry: -420, lp: 'open', rp: 'open', hatHand: 0 });
    FX2.set(-1, { x: -260 }).to(s2.t0, Math.max(0.3, tDub - s2.t0 - 0.12), { x: 260 }, 'out');
    f.to(tDub - 0.14, 0.12, { cam: 1, sm: 1, teeth: 1, mo: 0.45, lean: -0.04, lHead: 1, lox: -70, loy: -96, lp: 'grip', lf: 1, la: -1.2 }, 'out').set(tDub - 0.02, { hatHand: 1 });
    f.to(tDub + 0.04, 0.16, { lHead: 0, lx: -200, ly: -1080, lf: 1, la: -1.9 }, 'back');
    f.to(tDub + 0.48, 0.16, { lHead: 1, lox: -70, loy: -96 }).set(tDub + 0.64, { hatHand: 0 }).to(tDub + 0.64, 0.18, { lHead: 0, lx: -140, ly: -430, lf: 0, lp: 'open' });
    // "posts": the finger snap that wakes the projector
    f.to(tPosts - 0.2, 0.12, { rx: 170, ry: -880, rp: 'grip', rf: 1, ra: -1.3, ts: 0.94, lookX: 600, lookY: -500, cam: 0, mo: 0, sm: 0.6, teeth: 0 }).set(tPosts - 0.03, { rp: 'point' }).to(tPosts - 0.03, 0.06, { ts: 1.06, rx: 190, ry: -930 }, 'out');
    f.to(tPosts + 0.2, 0.2, { ts: 1, rx: 150, ry: -430, rp: 'open', rf: 0, lookX: 260, lookY: -1300, sm: 0.8, mo: 0.35 });
    f.to(tComp - 0.3, 0.2, { lx: -60, ly: -860, lp: 'open', lf: 1, la: -2.2, lean: -0.05 }, 'back').blink(tComp + 0.2);
    f.to(tDol - 0.1, 0.18, { cam: 1, ts: 1.08, sm: 1, teeth: 1, mo: 0.5, brL: 10, brR: 10, lx: -170, ly: -470, lf: 0, rx: 190, ry: -880, rp: 'thumb', rf: 1, ra: -1.4 }, 'back');
    f.to(tClub + 0.3, 0.2, { cam: 0, lookX: 260, lookY: -1300 }).blink(tClub + 0.9);
  }

  // ---- shot 3: the shoot
  const s3 = SHOTS[3], tShot = ws('shot', 2), tEight = ws('eight', 2), tHrs = we('hours', 2), tWare = ws('warehouse', 2), tComp2 = ws("company's", 2);
  const RACE3 = [tEight - 0.06, tHrs + 0.5];
  const F3 = F({});
  {
    const f = F3; f.set(-1, { cam: 0, lookX: 780, lookY: -620, sm: 0.9, teeth: 1, mo: 0.3, talk: 1, lx: -150, ly: -460, rx: 220, ry: -760, rp: 'open', rf: 1, ra: -0.6, lean: 0.03 });
    f.to(tShot - 0.1, 0.06, { eo: 0.2, hs: 0.94 }).to(tShot + 0.04, 0.1, { eo: 1, hs: 1 });
    f.to(RACE3[0], 0.1, { lookX: 120, lookY: -1500, mo: 0.6, pop: 1.2 }).to(RACE3[1] - 0.1, 0.12, { lookX: 780, lookY: -620, pop: 1, mo: 0.3 });
    f.to(tWare - 0.18, 0.2, { cam: 1, lx: -280, ly: -900, rx: 280, ry: -900, lp: 'open', rp: 'open', rf: 0, ts: 1.08, sm: 1, mo: 0.6, lean: 0 }, 'back');
  }

  // ---- shot 5: crash
  const s5 = SHOTS[5], tFirst3 = ws('first', 3), tServ = ws('server', 3), tPop5 = ws('crashed', 3);
  const F5 = F({});
  {
    const f = F5; f.set(-1, { cam: 0, lookX: 560, lookY: -820, sm: -0.3, mo: 0.15, baL: 0.6, baR: 0.6, lx: -150, ly: -440, rx: 150, ry: -440 });
    f.to(tFirst3 - 0.1, 0.2, { lHead: 1, lox: -20, loy: 70, rHead: 1, rox: 20, roy: 74, lp: 'fist', rp: 'fist', baL: 1, baR: 1, sm: -0.8, ts: 0.92, kneeL: 0.5, kneeR: 0.5, flx: -40, frx: 40 });
    f.to(tServ - 0.1, 0.1, { pop: 1.25, eo: 1, brL: 12, brR: 12 });
    const RE = { lean: -0.3, ts: 1.12, neck: 1.5, pop: 1.55, pup: 0.62, mo: 1, sm: 0.3, brL: 15, brR: 15, lHead: 0, rHead: 0, lx: -270, ly: -930, rx: 250, ry: -1000, lp: 'open', rp: 'open', flx: -160, frx: 30, fry: -70, fra: 0.5, cam: 1, kneeL: 0, kneeR: 0, hat: 0 };
    f.to(tPop5 - 0.12, 0.1, { ts: 0.86, hy: 12 }, 'in').to(tPop5, 0.08, RE, 'out').to(tPop5 + 0.08, 0.3, { lean: -0.36, ry: -1030, lx: -290 });
  }

  // ---- shot 6: flood
  const s6 = SHOTS[6], tForty = ws('forty', 3), tHrs3 = we('hours', 3), tTwelve = ws('twelve', 3), tPeople = ws('people', 3), tSigned = ws('signed', 3), tOrd = ws('ordered', 3);
  const OPEN6 = tTwelve - 0.06;
  const F6 = F({});
  {
    const f = F6; f.set(-1, { cam: 0, lookX: 600, lookY: -900, sm: -0.2, mo: 0.2, baL: 0.5, baR: 0.5, lx: -150, ly: -440, rx: 150, ry: -440 });
    f.to(tForty - 0.1, 0.14, { lookX: 700, lookY: -1500, brL: 10, brR: 10 });
    f.to(OPEN6, 0.07, { ts: 1.16, neck: 1.6, pop: 1.6, pup: 0.6, mo: 1, sm: 0.4, brL: 16, brR: 16, lx: -240, ly: -880, rx: 240, ry: -880, lp: 'open', rp: 'open', lookX: 600, lookY: -700, hat: 0 }, 'out');
    f.to(OPEN6 + 0.3, 0.2, { ts: 1.02, neck: 1, pop: 1.1, pup: 1, mo: 0.6, sm: 1, teeth: 1, baL: 0, baR: 0 });
    f.to(tPeople, 0.12, { cam: 1, lean: -0.05 }).to(tSigned, 0.2, { lx: -180, ly: -780, rx: 200, ry: -820, rp: 'open' });
  }

  // ---- shot 7: director
  const s7 = SHOTS[7], tDir = ws('director', 4), tSaid = ws('said', 4), tVid4 = ws('video', 4), tWould = ws('would', 4), tMost = ws('most', 4), tFifty = ws('fifty', 4), tThou4 = ws('thousand', 4);
  const D7 = new Tracks({ ...POSE0, mega: 1 });
  {
    const d = D7; d.set(-1, { mega: 1, cam: 1, sm: 0.4, mo: 0, rx: 120, ry: -420, rp: 'grip', lx: -160, ly: -420, flx: -60, frx: 60 });
    d.to(tDir - 0.1, 0.16, { rx: 170, ry: -760, rf: 1, ra: -0.9, ts: 1.06, brL: 10, brR: 10 }, 'back');
    d.to(tSaid - 0.06, 0.08, { mo: 0.9, ts: 1.12, lean: 0.06, pop: 1.1 }, 'out').to(tSaid + 0.5, 0.15, { mo: 0.2, ts: 1.04, lean: 0, pop: 1 });
    d.to(tVid4 - 0.1, 0.16, { cam: 0, lookX: 600, lookY: -200, lx: 60, ly: -640, lp: 'point', lf: 1, la: -0.2, mo: 0.5 }, 'back').to(tVid4 + 0.4, 0.1, { mo: 0.1 });
    d.to(tWould - 0.1, 0.2, { cam: 1, lx: -300, ly: -900, lp: 'open', lf: 0, rx: 280, ry: -860, mo: 0.8, ts: 1.12, lean: 0, fly: -30, fry: -30 }, 'back');
    d.to(tMost + 0.3, 0.2, { mo: 0.3 });
    d.to(tFifty - 0.4, 0.12, { cam: 0, lookX: 420, lookY: -1400, mo: 0.4, fly: 0, fry: 0 });
    d.to(tFifty, 0.06, { ts: 0.82, hy: 20, pop: 1.5, pup: 0.6, mo: 1, eo: 1 }, 'out').to(tFifty + 0.1, 0.2, { ts: 1.05, hy: 0 }).to(tFifty + 0.5, 0.25, { pop: 1, pup: 1, mo: 0.3, sm: 0.8, cam: 1 });
  }

  // ---- shot 11: desk (the features, each on its own words)
  const s10 = shotOf('desk'), tAI = ws('ai', 6), tRec = ws('receptionist', 6), tPhE = we('phone', 6), tAnd1 = ws('and', 6, 1), tOnl = ws('online', 6), tBkg = ws('booking', 6), tOpen = ws('open', 6), tDay = ws('day', 6), tNight = ws('night', 6);
  const CUT_BOOK = tAnd1 - A3, CUT_NIGHT = tOpen - A3;
  const PH = new Tracks({ eo: 0.05, pop: 1, mo: 0, sm: 0.4, brL: 0, brR: 0, lid: 0.0, lift: 0, ring: 0, sq: 0, hx: 250, hy: -230, lk0: 0, lk1: 0, talk: 0 });
  {
    // dozing on the counter; a customer calls on the cut: it rings, wakes on "AI", lifts the receiver on "receptionist" and talks through "phone,"
    const p = PH; p.set(-1, { eo: 0.05, sm: 0.5 });
    p.to(s10.t0, 0.05, { ring: 1 });
    p.to(tAI - 0.04, 0.06, { eo: 1, pop: 1.5, brL: 14, brR: 14, sq: -0.14, mo: 0.5, sm: 0.6, lk0: 0.6, lk1: 0.2 }, 'out').to(tAI + 0.08, 0.14, { pop: 1, sq: 0, sm: 1, brL: 10, brR: 10 }, 'back');
    p.to(tRec - 0.06, 0.12, { ring: 0, lift: 1 }, 'out').to(tRec + 0.08, 0.05, { talk: 1, lk0: -0.6, lk1: 0 });
    // "online booking,": it hangs up, raises the stamp on "online" and brings it down on "booking,"
    p.to(Math.max(tPhE, CUT_BOOK - 0.05), 0.1, { talk: 0, lift: 0, mo: 0.2, lk0: 0.5, lk1: 0.4 }, 'out');
    p.to(tOnl - 0.05, 0.16, { hx: 280, hy: -400 }, 'out').to(tBkg - 0.04, 0.05, { hx: 368, hy: -62, sq: 0.1 }, 'in').to(tBkg + 0.06, 0.16, { hx: 250, hy: -230, sq: 0, sm: 1, lk0: 0, lk1: 0 });
    // "night.": one more ring after dark, and it books again
    p.to(tNight - 0.32, 0.05, { ring: 1 }).to(tNight - 0.12, 0.08, { ring: 0, hx: 280, hy: -400 }, 'out').to(tNight + 0.08, 0.05, { hx: 362, hy: -26, sq: 0.1 }, 'in').to(tNight + 0.18, 0.16, { hx: 250, hy: -230, sq: 0, sm: 1, talk: 0, lift: 0 });
  }

  // ================================================================ the shots
  const DRAW = {};
  // -------------------------------------------------------------- 0 hook and 5 crash share the server corner
  function serverCorner(X, mode) {
    const { tc, ph, pz } = X; const s = mode === 'hook' ? 0 : 1;
    const tp = s ? tPop5 : T0.pop; const d = tc - tp;
    // the cabinet's state
    let sq = 0.03 * pz, shake = 0, lid = 0, lidA = 0, heat = 0, arms = null, f;
    if (s && d < 0) { // before the pop: swallowing, sweating, shaking
      const hk = clamp((tc - tFirst3 + 0.3) / (tPop5 - tFirst3 + 0.3));
      heat = 0.8 * hk; shake = Math.sin(tc * 70) * (4 + 16 * hk * hk); sq = 0.03 * pz + 0.05 * Math.sin(tc * 30) * hk;
      lid = Math.abs(Math.sin(tc * 33)) * 22 * hk; lidA = Math.sin(tc * 27) * 0.08 * hk;
      if (d > -0.12) { sq = -0.16 * (1 - (-d) / 0.12) - 0.04; } // the stretch just before
      const chew = Math.abs(Math.sin(tc * 13));
      f = { eo: 1, pop: 1 + 0.35 * hk, pup: 1 - 0.3 * hk, mo: 0.45 + 0.45 * chew, sm: -0.3 * hk, brL: 4 + 10 * hk, brR: 4 + 10 * hk, baL: hk, baR: hk, lk: [-0.5, -0.4] };
      arms = [-230 - 30 * hk, -560 - Math.sin(tc * 20) * 60 * hk, 230 + 30 * hk, -560 + Math.sin(tc * 20) * 60 * hk];
    } else { // the pop and after
      const g = 2489, T = (s ? 3.0 : T0.lidLand - T0.pop); const v = g * T / 2;
      lid = Math.max(0, v * d - g / 2 * d * d); lidA = d < T ? d * 9 : 0.14;
      if (d >= T && !s) { const dl = d - T; lid = 0; lidA = 0.14; sq = 0.03 * pz + 0.14 * bump(dl, 0.25); }
      sq += -0.24 * Math.exp(-d * 6) * Math.cos(d * 25);
      heat = 0.7 * Math.exp(-d * 1.5) + 0.15;
      shake = d < 0.6 ? Math.sin(tc * 80) * 10 * (1 - d / 0.6) : 0;
      if (!s) { const dc = tc - tCr0; if (dc > -0.1) { sq += dc < 0 ? -0.12 * (1 + dc / 0.1) : -0.2 * Math.exp(-dc * 7) * Math.cos(dc * 26); lid += dc > 0 && dc < 0.4 ? Math.sin(dc / 0.4 * PI) * 140 : 0; heat += 0.4 * Math.exp(-Math.max(0, dc) * 2) * (dc > 0 ? 1 : 0); } }
      const sv = SV0.at(tc); f = s ? { eo: 1, pop: 1.6, pup: 0.6, mo: 1, brL: 16, brR: 16, lk: [0, 0] } : { ...sv, lk: [sv.lk0, sv.lk1] };
      const fl = d < 1.2 ? 1 - d / 1.2 : 0; arms = d < 1.2 ? [-260, -640 - Math.sin(tc * 26) * 80 * fl, 260, -640 + Math.sin(tc * 26) * 80 * fl] : [-200, -300, 200, -300];
      if (!s && tc > T0.lidLand && tc < T0.lidLand + 1.0) f.X = 1;
    }
    return { sq, shake, lid, lidA, heat, arms, f, d, tp };
  }
  function drawServerCorner(X, mode) {
    const { tc, t, ph, pz } = X; const s = mode === 'hook' ? 0 : 1;
    const st = serverCorner(X, mode);
    return {
      cam: () => s ? { cx: 540 + n1(t * 0.4, 2) * 4, cy: 940, z: 1.04 + 0.05 * smooth((t - s5.t0) / 2.2) + (st.d > 0 && st.d < 0.3 ? 0.03 * Math.sin(st.d * 60) * (1 - st.d / 0.3) : 0) } : { cx: 540 + n1(t * 0.4, 2) * 4, cy: 940 - 10 * smooth(t / 4), z: 1.04 + 0.05 * smooth(t / 4.6) + (t < 0.4 ? 0.02 * Math.sin(t * 60) * (1 - t / 0.4) : 0) },
      bg: (c) => {
        blit(c, L.wh);
        const fl = 0.11 + 0.02 * Math.sin(t * 3.1);
        for (const [x, y, w, h] of WH.win) lightBeam(c, x, x + w, y + h, 560, 2000, fl);
        // the wall clock between the windows (it races an hour on "first hour")
        const [kx, ky] = WH.clock; let mh = tc * 0.5, ring = 0, race = 0;
        const tf = s ? tFirst3 : tFirst0; const th = s ? ws('hour', 3) : tHour0;
        { const k = clamp((tc - tf + 0.06) / Math.max(0.2, th - tf + 0.1)); mh += TAU * E.io(k); race = k > 0 && k < 1 ? 1 : 0; const dr = tc - th; if (dr > 0 && dr < 0.6) ring = 1 - dr / 0.6; }
        clock(c, kx, ky, { wall: 1, r: 66, mh, hh: mh / 12 + 2.2, ring, race, t: tc, f: { eo: 1, lk: [Math.sin(tc * 2) * 0.3, 0], pop: ring ? 1.3 : 1 } });
        shadowAt(c, SV.x, SV.y + 4, 210, 0.34); shadowAt(c, 300, 1300, 130, 0.3);
      },
      cel: (c) => {
        // the founder
        const f = (s ? F5 : F0).at(tc); const x = 300, y = 1296, sc = 0.64;
        let jump = 0; if (!s) { const dc = tc - tCr0; if (dc > 0 && dc < 0.36) jump = Math.sin(dc / 0.36 * PI) * 70; if (tc < 0.32) jump = 90 * (1 - tc / 0.32) + 10; } else { const dp = tc - tPop5; if (dp > 0) jump = Math.max(0, 90 * Math.sin(Math.min(1, dp / 0.6) * PI)); }
        const lag = [Math.sin(tc * 9) * 6, -jump * 0.2];
        // hat: flying (frame 0 shows it in the air) or riding
        let hatFly = null;
        if (!s) {
          const hl = hatPoint(FOUNDER, { ...F0.at(T0.hatLand), hat: 1 }, ph, x, y, sc);
          const dh = tc - T0.pop, Th = T0.hatLand - T0.pop; if (tc < T0.hatLand) { const k = dh / Th; hatFly = [lerp(x - 40, hl[0], k) - Math.sin(k * PI) * 60, lerp(y - 640, hl[1], k) - Math.sin(k * PI) * 640, dh * 11 * (1 - k) - 0.06]; }
          const dc = tc - tCr0; if (dc > 0 && dc < 0.45) { const k = dc / 0.45; const hl2 = hatPoint(FOUNDER, { ...F0.at(tc), hat: 1 }, ph, x, y - jump, sc); hatFly = [hl2[0] + Math.sin(k * PI) * 20, hl2[1] - Math.sin(k * PI) * 170, Math.sin(k * TAU) * 0.6]; f.hat = 0; }
        } else { const dp = tc - tPop5; if (dp > 0) { const k = dp / 1.1; hatFly = [x - 30 - dp * 140, y - 760 - (1300 * dp - 1100 * dp * dp) * 0.5, dp * 10]; f.hat = 0; } }
        drawActor(c, FOUNDER, f, ph, x, y - jump, sc, lag);
        // the cabinet (the burst flashes behind it)
        if (st.d > -0.02) burst(c, Math.max(0, st.d), 1, s ? 5 : 1);
        if (!s) { const dc = tc - tCr0; if (dc > 0) burst(c, dc, 0.55, 9); }
        local(c, SV.x, SV.y, 0, SV.s, () => server(c, 0, 0, { sq: st.sq, shake: st.shake / SV.s, lid: st.lid / SV.s, lidA: st.lidA, f: st.f, t: tc, heat: clamp(st.heat), arms: st.arms }));
        // sweat before the pop, envelopes into its mouth (shot 5)
        const mouth = [SV.x, SV.y - SV.s * (SRV.h - 50 - 70)];
        if (s && st.d < 0) {
          for (let j = 0; j < 40; j++) { const tb = s5.t0 - 0.4 + j * 0.06; const a = (tc - tb) / 0.62; if (a <= 0 || a >= 1) continue; const y0 = 200 + hash(j * 3) * 500; const e = a * a; const ex = lerp(-120, mouth[0], e), ey = lerp(y0, mouth[1], e) - Math.sin(a * PI) * 160; envelope(c, ex, ey, lerp(0.7, 0.35, e), tc * 30 + j, Math.sin(j) * 0.3); }
          const hk = clamp((tc - tFirst3 + 0.3) / (tPop5 - tFirst3 + 0.3));
          for (let j = 0; j < 12; j++) { const t0 = tFirst3 - 0.2 + j * 0.13; sweat(c, SV.x + (j % 2 ? 170 : -170), svTop() + 80 + (j % 3) * 40, j % 2 ? -0.4 : PI + 0.4, (tc - t0) / 0.4, 1.3); }
          if (hk > 0.3) for (let j = 0; j < 3; j++) { const t0 = Math.floor(tc * 8) / 8 + j * 0.04; puff(c, SV.x + (j - 1) * 150, svTop() - 20, (tc - t0) / 0.3, 1.2 * hk); }
        }
        if (st.d > -0.02) blast(c, Math.max(0, st.d), 1, s ? 5 : 1);
        if (!s) { const dc = tc - tCr0; if (dc > 0) blast(c, dc, 0.55, 9); }
        if (!s && tc > T0.lidLand && tc < T0.lidLand + 1.0) dizzy(c, SV.x, svTop() - 30, 120, tc);
        if (!s && tc > T0.lidLand) { impact(c, SV.x - 120, svTop() - 10, (tc - T0.lidLand) / 0.2, 1.2); for (let j = 0; j < 6; j++) { const t0 = T0.lidLand + 0.4 + j * 0.55; const a = (tc - t0) / 1.4; if (a > 0 && a < 1) cloud(c, SV.x + 60 + Math.sin(a * 5 + j) * 30, svTop() - 60 - a * 300, 26 + a * 34, 40 + j, P.cream, 7); } }
        if (hatFly) multiples(c, 2, 0.05, (bk) => bowler(c, hatFly[0] - bk * 400, hatFly[1] + bk * 300, hatFly[2] - bk * 4, sc * 0.97));
        // foreground boxes on the floor, bouncing on the beat
        box(c, 70, 1720, 260, 220, { sq: 0.04 * pz }); box(c, 1010, 1760, 300, 240, { sq: 0.04 * pulse(ph + 0.5) }); box(c, 980, 1530, 200, 150, { sq: 0.05 * pulse(ph + 0.5) });
      },
      irisAt: () => [SV.x, svTop() + 120],
    };
  }
  DRAW.hook = (X) => drawServerCorner(X, 'hook');
  DRAW.crash = (X) => drawServerCorner(X, 'crash');

  // -------------------------------------------------------------- card shots (march, cost, lesson)
  function cardShot(X, words, extra) {
    const { t, tc } = X;
    return {
      cam: () => ({ cx: 540 + n1(t * 0.5, 1) * 3, cy: 960 + n1(t * 0.4, 5) * 3, z: 1 }),
      bg: (c) => { rays(c, t, CARD.cx, 820); drawCard(c, L.card); },
      cel: (c) => { for (const w of words(tc)) landWord(c, w.text, w.x, w.y, w.font, w.col, tc - w.t, w.o || {}); if (extra) extra(c); },
      irisAt: () => [CARD.cx, 820],
    };
  }
  function layoutLine(c, items, y, cx = CARD.cx, gap = 22, maxW = 590) { // items: [{ text, t, font, col }] centred as one line, shrunk to fit the panel
    let tw = 0; for (const it of items) { c.font = it.font; it.w = c.measureText(it.text).width; tw += it.w; } tw += gap * (items.length - 1);
    if (tw > maxW) { const k = maxW / tw; tw = 0; for (const it of items) { it.font = it.font.replace(/(\d+)px/, (m, n) => `${Math.floor(n * k)}px`); c.font = it.font; it.w = c.measureText(it.text).width; tw += it.w; } tw += gap * (items.length - 1); }
    let x = cx - tw / 2; for (const it of items) { it.x = x + it.w / 2; it.y = y; x += it.w + gap; } return items;
  }
  const PF = (sz, it = false) => `${it ? 'italic ' : ''}900 ${sz}px "Playfair Display"`;
  {
    const tM = ws('march', 1), t12 = ws('2012', 1);
    const words = [{ text: 'March', t: tM - 0.03, font: PF(118, true), col: P.brick, x: CARD.cx, y: 690 }, { text: '2012.', t: t12 - 0.03, font: '400 290px "Bebas Neue"', col: INK, x: CARD.cx + 8, y: 1010, o: { stroke: P.ochre, sw: 10 } }];
    DRAW.march = (X) => cardShot(X, () => words, (c) => { const d = X.tc - t12; if (d > 0) { impact(c, CARD.cx - 250, 860, d / 0.25, 1.4); impact(c, CARD.cx + 250, 900, (d - 0.04) / 0.25, 1.2); } for (let k = 0; k < 4; k++) sparkle(c, [210, 760, 230, 740][k], [520, 540, 1140, 1130][k], 30, (X.tc - t12 - 0.2 - k * 0.15) / 0.5); });
  }
  {
    const tAb = ws('about', 2, 1), tFo = ws('four', 2), tTh = ws('thousand', 2), tFi = ws('five', 2), tHu = ws('hundred', 2), tDo = ws('dollars', 2);
    let words = null;
    const build = (c) => {
      words = [];
      words.push({ text: 'about', t: tAb - 0.03, font: PF(78, true), col: P.brick, x: CARD.cx, y: 590 });
      words.push(...layoutLine(c, [{ text: 'four', t: tFo - 0.03, font: PF(104), col: INK }, { text: 'thousand', t: tTh - 0.03, font: PF(104), col: INK }], 730));
      words.push(...layoutLine(c, [{ text: 'five', t: tFi - 0.03, font: PF(104), col: INK }, { text: 'hundred', t: tHu - 0.03, font: PF(104), col: INK }], 860));
      words.push({ text: 'dollars.', t: tDo - 0.03, font: PF(126, true), col: P.coral, x: CARD.cx, y: 1010, o: { stroke: INK, sw: 6 } });
    };
    DRAW.cost = (X) => cardShot(X, () => words, (c) => {
      const d = X.tc - tDo; if (d > -0.3) { const hop = d < 0 ? 0 : d < 0.35 ? Math.sin(d / 0.35 * PI) * 160 : 0; const x = CARD.cx + lerp(340, 0, clamp((d + 0.3) / 0.45)); bag(c, x, 1188 - hop, 0.62, { sq: (d > 0.35 && d < 0.55 ? 0.2 * Math.sin((d - 0.35) / 0.2 * PI) : 0) + 0.04 * X.pz, f: { eo: 1, sm: 0.8, mo: d > 0.3 ? 0.2 : 0, lk: [-0.2, 0.3], pop: d > 0.35 && d < 0.6 ? 1.2 : 1 } }); if (d > 0.35) puff(c, x, 1190, (d - 0.35) / 0.3, 1.2); }
    });
    DRAW.cost.build = build;
  }
  {
    const tL = ws('lesson', 5), tY = ws('you', 5), tDn = ws("don't", 5), tNe = ws('need', 5), tA = ws('a', 5), tBig = ws('big', 5), tBud = ws('budget', 5);
    const tY2 = ws('you', 5, 1), tNe2 = ws('need', 5, 1), tA2 = ws('a', 5, 1), tCl = ws('clear', 5), tHo = ws('honest', 5), tPi = ws('pitch', 5), tWi = ws('with', 5), tSo = ws('some', 5), tPe = ws('personality', 5);
    const FLIP = tY2 - 0.16;
    let p1 = null, p2 = null;
    const build = (c) => {
      p1 = [{ text: 'The lesson', t: tL - 0.03, font: PF(84, true), col: P.coral, x: CARD.cx, y: 600, o: { stroke: INK, sw: 5 } }];
      p1.push(...layoutLine(c, [{ text: 'You', t: tY - 0.03, font: PF(92), col: INK }, { text: "don't", t: tDn - 0.03, font: PF(92), col: INK }, { text: 'need', t: tNe - 0.03, font: PF(92), col: INK }], 800));
      p1.push(...layoutLine(c, [{ text: 'a', t: tA - 0.03, font: PF(108), col: P.brick }, { text: 'big', t: tBig - 0.03, font: PF(108), col: P.brick }, { text: 'budget.', t: tBud - 0.03, font: PF(108), col: P.brick }], 930));
      p2 = [];
      p2.push(...layoutLine(c, [{ text: 'You', t: tY2 - 0.03, font: PF(80), col: INK }, { text: 'need', t: tNe2 - 0.03, font: PF(80), col: INK }, { text: 'a', t: tA2 - 0.03, font: PF(80), col: INK }], 545));
      p2.push(...layoutLine(c, [{ text: 'clear,', t: tCl - 0.03, font: PF(104), col: P.brick }, { text: 'honest', t: tHo - 0.03, font: PF(104), col: P.brick }], 668));
      p2.push(...layoutLine(c, [{ text: 'pitch,', t: tPi - 0.03, font: PF(104), col: P.brick }], 780));
      p2.push(...layoutLine(c, [{ text: 'with', t: tWi - 0.03, font: PF(80), col: INK }, { text: 'some', t: tSo - 0.03, font: PF(80), col: INK }], 880));
      p2.push({ text: 'personality.', t: tPe - 0.03, font: fitFont(c, 'personality.', 'italic 900', 'Playfair Display', 112, 520), col: P.coral, x: CARD.cx - 20, y: 1010, o: { stroke: INK, sw: 6 } });
    };
    DRAW.lesson = (X) => {
      const base = cardShot(X, (tc) => {
        if (tc < FLIP) return p1;
        return p2;
      }, (c) => {
        const tc = X.tc;
        // page 1 words pop off on the flip (drawn shrinking)
        if (tc >= FLIP && tc < FLIP + 0.16) for (const w of p1) { const k = 1 - (tc - FLIP) / 0.16; landWord(c, w.text, w.x, w.y - (1 - k) * 40, w.font, w.col, 1, { ...(w.o || {}), s: k }); }
        // the fat bag deflates on "budget."
        const db = tc - tBud; const fat = db < 0 ? 1 : lerp(1, 0.08, E.out(clamp(db / 0.5))); const bx = tc < FLIP ? CARD.cx : lerp(CARD.cx, 210, E.io(clamp((tc - FLIP) / 0.4)));
        const by = tc < FLIP ? 1190 : lerp(1190, 1240, E.io(clamp((tc - FLIP) / 0.4)));
        const wob2 = db > 0 && db < 0.7 ? Math.sin(db * 40) * 0.2 * (1 - db / 0.7) : 0;
        bag(c, bx + wob2 * 40, by, 0.48, { fat, hat: 1, brows: 1, rock: wob2, sq: 0.04 * X.pz, f: db < 0 ? { eo: 0.75, lid: 1, sm: 0.9, brL: 6, brR: 6 } : { eo: 1, pop: 1.3, mo: 0.7, sm: -0.5, baL: 1, baR: 1, brL: 12, brR: 12 } });
        if (db > 0 && db < 0.6) for (let k = 0; k < 4; k++) puff(c, bx + (k - 1.5) * 60, by - 120, (db - k * 0.08) / 0.35, 1);
        // the razor pops up on "personality" and tips its boater
        const dp = tc - tPe; if (dp > -0.25) { const up = E.back(clamp((dp + 0.25) / 0.3)); const tip = dp > 0.1 && dp < 0.9 ? Math.sin(clamp((dp - 0.1) / 0.8) * PI) : 0; razor(c, 790, 1240 + (1 - up) * 300, 0.32, { sq: 0.04 * X.pz, tip: -tip * 0.5, tipUp: tip * 70, arms: [-110, -260, 70, -560 - tip * 40], rp: 'grip', f: { eo: 1, sm: 1, mo: 0.3, teeth: 1, wink: dp > 0.25 && dp < 0.7 ? 1 : 0 } }); if (dp > 0.2) { sparkle(c, 840, 960, 36, (dp - 0.2) / 0.5); sparkle(c, 690, 930, 24, (dp - 0.35) / 0.5); } }
      });
      return base;
    };
    DRAW.lesson.build = build;
  }

  // -------------------------------------------------------------- 2 projector
  DRAW.projector = (X) => {
    const { tc, t, ph, pz } = X; const MX = 700, MY = 1300, MS = 0.78;
    const wake = tc - tPosts; const lit = clamp(wake / 0.08);
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 7) * 4, cy: 900, z: 1.0 + 0.04 * smooth((t - s2.t0) / 4) }),
      bg: (c) => {
        blit(c, L.wh); const fl = 0.08 + 0.02 * Math.sin(t * 2.3); for (const [x, y, w, h] of WH.win) lightBeam(c, x, x + w, y + h, 560, 2000, fl * (1 - 0.5 * lit));
        if (lit > 0) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = `rgba(120,90,80,${0.35 * lit})`; c.fillRect(-400, -300, 2000, 2500); c.restore(); }
        shadowAt(c, MX, MY + 4, 120, 0.3); shadowAt(c, FX2.val('x', tc), 1300, 120, 0.3);
      },
      cel: (c) => {
        // the screen and what it shows
        const flick = 0.85 + 0.15 * hash(X.i * 7);
        const inner = (cx) => {
          const { x, y, w, h } = SCR;
          if (tc < tDol - 0.1) { // a silhouette film: the razor dancing
            cx.save(); cx.globalAlpha = 0.85; const bx = x + w / 2 + Math.sin(tc * 6) * 60; razor(cx, bx, y + h - 40, 0.55, { sq: 0.06 * pz, step: tc * 12, stride: 30, arms: [-130, -340 + Math.sin(tc * 12) * 60, 130, -340 - Math.sin(tc * 12) * 60], f: { eo: 1, sm: 1, mo: 0.4, teeth: 1 } }); cx.restore();
          } else { // the title, word by word
            const ws3 = [['Dollar', tDol], ['Shave', tShv], ['Club', tClub]];
            ws3.forEach(([wd, tw], n) => landWord(cx, wd, x + w / 2, y + 122 + n * 112, '900 100px "Cinzel"', P.brick, tc - tw + 0.03, { stroke: P.ochreL, sw: 6 }));
            for (let k = 0; k < 3; k++) sparkle(cx, x + 60 + k * 250, y + 50 + (k % 2) * 300, 26, (tc - tClub - 0.1 - k * 0.12) / 0.5);
          }
          // projector flicker: vertical bands
          cx.fillStyle = `rgba(30,20,10,${0.08 * (1 - flick)})`; cx.fillRect(x, y, w, h);
        };
        screen(c, { lit: lit * flick, inner: lit > 0 ? inner : null, sway: 0.006 * Math.sin(t * 1.3) });
        // the beam
        const lens = [MX - 178 * MS, MY - 374 * MS];
        if (lit > 0) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createLinearGradient(lens[0], lens[1], SCR.x + SCR.w / 2, SCR.y + SCR.h / 2); g.addColorStop(0, `rgba(255,240,200,${0.55 * lit * flick})`); g.addColorStop(1, `rgba(255,240,200,${0.12 * lit})`); c.fillStyle = g; c.beginPath(); c.moveTo(lens[0], lens[1] - 10); c.lineTo(SCR.x + SCR.w, SCR.y + SCR.h); c.lineTo(SCR.x + SCR.w, SCR.y + 20); c.lineTo(SCR.x, SCR.y); c.lineTo(SCR.x, SCR.y + SCR.h * 0.6); c.lineTo(lens[0], lens[1] + 10); c.closePath(); c.fill(); c.restore();
          for (let k = 0; k < 10; k++) { const a = (tc * 0.3 + hash(k) ) % 1; const px = lerp(lens[0], SCR.x + hash(k * 3) * SCR.w, a), py = lerp(lens[1], SCR.y + hash(k * 5) * SCR.h, a); c.fillStyle = 'rgba(255,245,215,0.7)'; c.beginPath(); c.arc(px, py, 3, 0, TAU); c.fill(); } }
        // the projector on legs, asleep until the snap
        const mf = wake < 0 ? { eo: 0.05, sm: 0.4, mo: 0.0 } : { eo: 1, pop: wake < 0.3 ? 1.5 : 1, sm: 0.9, mo: wake < 0.3 ? 0.6 : 0.2, teeth: 1, lk: [-0.5, -0.6] };
        const hop = wake > 0 && wake < 0.3 ? Math.sin(wake / 0.3 * PI) * 50 : 0;
        local(c, MX, MY - hop, 0, MS, () => machine(c, 0, 0, { dir: -1, t: wake > 0 ? tc : 0, crank: wake > 0 ? tc * 9 : 0.6, f: mf, sq: 0.04 * pz + (wake > 0 && wake < 0.12 ? -0.15 : 0) }));
        if (wake > 0) impact(c, MX - 40, MY - 600, wake / 0.2, 0.9);
        // the founder
        const f = F2.at(tc); const x = FX2.val('x', tc), y = 1300, sc = 0.62; const walking = tc < tDub - 0.12;
        if (walking) walkPose(f, (tc - s2.t0) * 1.8, 1, 70);
        const hatHand = f.hatHand > 0.5; if (hatHand) f.hat = 0;
        const r = drawActor(c, FOUNDER, f, ph, x, y, sc, [walking ? -10 : 0, 0]);
        if (hatHand) bowler(c, r.handL[0] + 8, r.handL[1] - 30, -0.3, sc * 0.97);
        const ds = tc - tPosts + 0.03; if (ds > 0 && ds < 0.25) { impact(c, r.hand[0] + 30, r.hand[1] - 30, ds / 0.22, 0.7); takeLines(c, r.hand[0], r.hand[1], 40, ds / 0.25, 6); }
        box(c, 80, 1760, 280, 230, { sq: 0.04 * pz }); box(c, 1000, 1700, 260, 200, { sq: 0.04 * pulse(ph + 0.5) });
      },
      irisAt: () => [SCR.x + SCR.w / 2, SCR.y + SCR.h / 2],
    };
  };

  // -------------------------------------------------------------- 3 the shoot
  DRAW.shoot = (X) => {
    const { tc, t, i } = X;
    const racing = tc > RACE3[0] && tc < RACE3[1]; const rk = clamp((tc - RACE3[0]) / (RACE3[1] - RACE3[0]));
    const ph = racing ? (X.ph * 3) % 1 : X.ph; const pz = pulse(ph);
    const pull = E.io(clamp((t - (tComp2 - 0.1)) / (tWare + 0.5 - tComp2)));
    return {
      cam: () => ({ cx: lerp(520, 560, pull) + n1(t * 0.4, 3) * 4, cy: lerp(900, 960, pull), z: lerp(1.12, 0.9, pull) }),
      bg: (c) => {
        blit(c, L.wh);
        // the light sweeps while eight hours race by
        const sweep = racing ? Math.sin(rk * PI * 4) : 0; const fl = 0.12 * (1 - 0.6 * Math.abs(Math.sin(rk * PI * 4)) * (racing ? 1 : 0));
        for (const [x, y, w, h] of WH.win) lightBeam(c, x, x + w, y + h, 560 + sweep * 500, 2000, fl);
        let mh = tc * 0.5; if (tc > RACE3[0]) mh += TAU * 8 * E.io(rk);
        clock(c, WH.clock[0], WH.clock[1], { wall: 1, r: 66, mh, hh: mh / 12 + 1, race: racing ? 1 : 0, t: tc, f: { eo: 1, pop: racing ? 1.4 : 1, lk: [Math.sin(mh) * 0.6, -Math.cos(mh) * 0.6] } });
        shadowAt(c, 290, 1300, 120, 0.3); shadowAt(c, 520, 1305, 90, 0.3); shadowAt(c, 740, 1300, 110, 0.3);
      },
      cel: (c) => {
        // stacks of boxes on both sides, bouncing on the beat (seen as the camera pulls back)
        for (const [x, y, w, h, k] of [[-40, 1420, 220, 180, 0], [-30, 1240, 180, 150, 1], [-70, 1100, 160, 140, 2], [1090, 1440, 240, 190, 3], [1110, 1250, 200, 160, 4], [1080, 1090, 170, 150, 5], [150, 1560, 200, 160, 6], [940, 1600, 220, 170, 7]]) box(c, x, y, w, h, { sq: 0.05 * pulse(ph + k * 0.13) });
        // the camera on legs, cranking
        local(c, 750, 1300, 0, 0.66, () => machine(c, 0, 0, { dir: -1, t: tc * (racing ? 3 : 1), crank: tc * (racing ? 30 : 10), f: { eo: 1, sm: 0.8, lk: [-0.7, 0.1], mo: 0.1 }, sq: 0.05 * pz, step: racing ? tc * 30 : 0, stride: racing ? 16 : 0 }));
        // the razor, co-star
        const rb = racing ? Math.abs(Math.sin(tc * 30)) * 30 : 0;
        razor(c, 520, 1305 - rb, 0.5, { sq: 0.06 * pz, step: tc * (racing ? 30 : 0), stride: racing ? 26 : 0, arms: [-120, -300 + Math.sin(tc * 4) * 30, 140, -330 - Math.sin(tc * 4) * 30], f: { eo: 1, sm: 1, mo: 0.25 + 0.2 * Math.abs(Math.sin(tc * 7)), teeth: 1, lk: [0.6, 0], pop: racing ? 1.3 : 1 }, tip: tc > tWare ? -0.3 * Math.sin(clamp((tc - tWare) / 0.6) * PI) : 0 });
        // the founder pitching to the lens
        const f = F3.at(tc); f.mo = f.mo + (f.talk ? 0.3 * Math.abs(Math.sin(tc * (racing ? 40 : 13))) : 0);
        if (racing) { f.rx += Math.sin(tc * 40) * 60; f.ry += Math.cos(tc * 40) * 50; f.lean += Math.sin(tc * 30) * 0.05; }
        drawActor(c, FOUNDER, f, ph, 290, 1300, 0.6);
        // the clapperboard snaps on "shot"
        const dcl = tc - tShot; if (dcl > -0.35 && dcl < 0.45) { const inn = E.out(clamp((dcl + 0.35) / 0.2)), away = E.in(clamp((dcl - 0.12) / 0.3)); const x = 470 + away * 700, y = lerp(1900, 820, inn) - away * 300; const open = dcl < 0 ? 0.55 : 0.55 * clamp(1 - dcl / 0.04); multiples(c, away > 0 ? 3 : 0, 1, (bk) => clapper(c, x - bk * 120, y + bk * 50, 0.95, { open, a: -0.1 + away * 0.6, f: { eo: 1, sm: 0.9, mo: dcl > 0 && dcl < 0.2 ? 0.8 : 0.2, pop: dcl > 0 && dcl < 0.15 ? 1.4 : 1 } })); if (dcl > 0) impact(c, 330, 690, dcl / 0.2, 1.1); }
        if (racing) speedLines(c, 900, 360, 200, 360, 5, 120, Math.floor(tc * 15));
      },
      irisAt: () => [520, 800],
    };
  };

  // -------------------------------------------------------------- 6 flood
  const D6 = WH.door; const DOORC = [D6.x + D6.w / 2, D6.y + D6.h];
  DRAW.flood = (X) => {
    const { tc, t, ph, pz } = X;
    const open = E.out(clamp((tc - OPEN6) / 0.18)); const push = tc < OPEN6 ? clamp((tc - s6.t0) / (OPEN6 - s6.t0)) : 0;
    const raceK = clamp((tc - tForty + 0.06) / (tHrs3 - tForty + 0.4));
    return {
      cam: () => ({ cx: 740 + n1(t * 0.4, 9) * 4, cy: 920, z: 1.0 + (tc > OPEN6 && tc < OPEN6 + 0.3 ? 0.02 * Math.sin((tc - OPEN6) * 50) * (1 - (tc - OPEN6) / 0.3) : 0) }),
      bg: (c) => {
        blit(c, L.wh); for (const [x, y, w, h] of WH.win) lightBeam(c, x, x + w, y + h, 560, 2000, 0.1);
        if (open > 0) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createLinearGradient(0, D6.y + D6.h, 0, 1900); g.addColorStop(0, `rgba(255,236,190,${0.3 * open})`); g.addColorStop(1, 'rgba(255,236,190,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(D6.x, D6.y + D6.h); c.lineTo(D6.x + D6.w, D6.y + D6.h); c.lineTo(D6.x + D6.w + 300, 1900); c.lineTo(D6.x - 300, 1900); c.closePath(); c.fill(); c.restore(); }
        shutter(c, D6, open, push * (tc < OPEN6 ? 1 : 0), tc);
        let mh = tc * 0.5 + TAU * 4 * E.io(raceK); clock(c, D6.x + D6.w / 2, D6.y - 130, { wall: 1, r: 70, mh, hh: mh / 12 + 3, race: raceK > 0 && raceK < 1 ? 1 : 0, ring: tc > tHrs3 + 0.3 && tc < tHrs3 + 0.8 ? 1 : 0, t: tc, f: { eo: 1, pop: raceK > 0 && raceK < 1 ? 1.4 : 1 } });
        shadowAt(c, 420, 1300, 120, 0.3);
      },
      cel: (c) => {
        // the customers pour through the door (drawn back to front)
        const crowd = [];
        if (open > 0) for (let j = 0; j < 46; j++) {
          const tb = OPEN6 + 0.05 + j * 0.075; const a = (tc - tb) / 1.5; if (a <= 0) continue;
          const side = (hash(j * 7) - 0.5) * 2; const ex = DOORC[0] + side * 640, ey = 1700 + hash(j * 3) * 400;
          const e = Math.min(a, 1.4); const x = lerp(DOORC[0] + side * 60, ex, e), y = lerp(DOORC[1] - 4, ey, e);
          if (y > 2200) continue; crowd.push([y, () => walker(c, x, y, lerp(0.34, 0.86, clamp((y - 1080) / 800)), j, tc * 11 + j, { joy: 0.9, mo: 0.3, wave: j % 5 === 0, dir: side < 0 ? -1 : 1, jump: Math.abs(Math.sin(tc * 9 + j)) * 20 })]);
        }
        crowd.sort((a, b) => a[0] - b[0]); for (const [, fn] of crowd) fn();
        // envelopes flock above them
        if (tc > tTwelve) for (let j = 0; j < 26; j++) { const tb = tTwelve + j * 0.07; const a = (tc - tb) / 1.6; if (a <= 0 || a > 1) continue; const x = lerp(DOORC[0], 200 + hash(j * 9) * 1100, a) + Math.sin(a * 9 + j) * 40; const y = lerp(D6.y + 200, 300 + hash(j * 4) * 500, E.out(a)) + Math.cos(a * 7 + j) * 30; envelope(c, x, y, 0.55, tc * 26 + j, Math.sin(j + tc) * 0.3); }
        // the founder, swept aside
        const f = F6.at(tc); let fx = 420; if (tc > tPeople) fx = 420 - 60 * E.out(clamp((tc - tPeople) / 0.4));
        const spin = tc > tSigned && tc < tSigned + 0.5 ? Math.sin((tc - tSigned) / 0.5 * PI) * 0.15 : 0; f.lean += spin;
        let hatFly = null; const dh = tc - OPEN6; if (dh > 0 && dh < 0.55) { const hp = hatPoint(FOUNDER, { ...f, hat: 1 }, ph, fx, 1300, 0.62); hatFly = [hp[0], hp[1] - Math.sin(dh / 0.55 * PI) * 220, dh * 12]; } else if (dh >= 0.55) f.hat = 1;
        drawActor(c, FOUNDER, f, ph, fx, 1300, 0.62);
        if (hatFly) bowler(c, hatFly[0], hatFly[1], hatFly[2], 0.6);
        if (tc > OPEN6) { takeLines(c, fx, 640, 150, (tc - OPEN6) / 0.3); impact(c, DOORC[0], D6.y + 30, (tc - OPEN6) / 0.22, 1.6); }
        box(c, 300, 1800, 280, 220, { sq: 0.04 * pz });
      },
      irisAt: () => [DOORC[0], 900],
    };
  };

  // -------------------------------------------------------------- 7 director
  DRAW.director = (X) => {
    const { tc, t, ph, pz } = X; const FL = [690, 1240], PL = 340, DX = 200, DY = 1365;
    const d = tc - tFifty; const fall = 0.42;
    // seesaw angle: right end down (small bag) until the fat bag lands on the left end
    const ang = d < 0 ? 0.3 + 0.02 * pz : -0.3 + wob(d, 0.9, 20, 5) * -0.3 * 0 + (d < 0.08 ? lerp(0.3, -0.36, d / 0.08) : -0.3 - 0.06 * Math.exp(-(d - 0.08) * 6) * Math.cos((d - 0.08) * 30));
    const endL = [FL[0] - Math.cos(ang) * PL / 2, FL[1] - Math.sin(ang) * PL / 2 - 26], endR = [FL[0] + Math.cos(ang) * PL / 2, FL[1] + Math.sin(ang) * PL / 2 - 26];
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 4) * 4, cy: 960, z: 1.0 + 0.03 * smooth((t - s7.t0) / 5) + (d > 0 && d < 0.3 ? 0.03 * Math.sin(d * 60) * (1 - d / 0.3) : 0) }),
      bg: (c) => {
        blit(c, L.st);
        // footlights glow and the spotlight on the director
        for (let x = 40; x < 1060; x += 120) { c.fillStyle = 'rgba(255,220,150,0.9)'; c.beginPath(); c.ellipse(x, ST.apron + 50, 26, 12, 0, 0, TAU); c.fill(); }
        c.save(); c.globalCompositeOperation = 'screen'; const sp = clamp((tc - tDir + 0.1) / 0.1);
        const g = c.createRadialGradient(DX, DY - 10, 20, DX, DY - 10, 300); g.addColorStop(0, `rgba(255,240,200,${0.5 * sp})`); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; c.beginPath(); c.ellipse(DX, DY, 300, 90, 0, 0, TAU); c.fill();
        const g2 = c.createLinearGradient(0, -100, 0, DY); g2.addColorStop(0, `rgba(255,240,200,${0.04 * sp})`); g2.addColorStop(1, `rgba(255,240,200,${0.22 * sp})`); c.fillStyle = g2; c.beginPath(); c.moveTo(DX - 60, -100); c.lineTo(DX + 60, -100); c.lineTo(DX + 300, DY); c.lineTo(DX - 300, DY); c.closePath(); c.fill(); c.restore();
        shadowAt(c, DX, DY + 4, 140, 0.32); shadowAt(c, FL[0], FL[1] + 124, 160, 0.3);
      },
      cel: (c) => {
        // the director
        const p = D7.at(tc); const r = drawActor(c, DIRECTOR, p, ph, DX, DY, 0.6);
        if (p.mo > 0.5 && r.mega) for (let k = 0; k < 3; k++) { const rr = 40 + k * 36 + (tc * 200 % 36); const a = Math.atan2(r.mega[1] - r.hand[1], r.mega[0] - r.hand[0]); const q = new Path2D(); q.arc(r.mega[0], r.mega[1], rr, a - 0.5, a + 0.5); line(q, S.ink * 0.9); }
        seesaw(c, FL[0], FL[1], PL, ang);
        // the small bag (the shoot's budget): sits on the right end, then flies
        let sb = [endR[0], endR[1]], sr = ang, ssq = 0.04 * pz;
        if (d > 0.05) { const fd = d - 0.05; const T = 1.0; if (fd < T) { const k = fd / T; sb = [lerp(endR[0], endL[0] + 10, k), endR[1] - (2400 * fd - 2400 * fd * fd / T) * 0.5]; sr = fd * 14; } else { const land = endL[1] - (300 * 1.1 + 120) * 0.76 + 10; sb = [endL[0] + 10, land]; sr = 0; ssq = 0.25 * bump(fd - T, 0.3); } }
        const fatY = d < 0 ? lerp(-500, endL[1], E.in(clamp((d + fall) / fall))) : endL[1];
        const fsq = d < 0 ? -0.14 * clamp((d + fall) / fall) : 0.3 * Math.exp(-d * 7) * Math.cos(d * 22) + 0.03 * pz;
        if (d > -fall) multiples(c, d < 0 ? 3 : 0, 1, (bk) => bag(c, endL[0], fatY - bk * 160, 0.76, { fat: 1, hat: 1, brows: 1, sq: fsq, f: d < 0.4 ? { eo: 1, pop: 1.2, sm: 0.6, mo: 0.4 } : { eo: 0.7, lid: 1, sm: 1, brL: 6, brR: 6, lk: [0.5, -0.2] } }));
        const sf = d < 0 ? { eo: 1, sm: 0.6, lk: [-0.6, 0], pop: tc > tVid4 && tc < tVid4 + 0.5 ? 1.25 : 1 } : { eo: 1, pop: 1.5, mo: 0.9, sm: 0.3, brL: 14, brR: 14 };
        if (d > 0.05 && d < 1.05) speedLines(c, sb[0], sb[1] + 260, sb[0], sb[1] + 40, 4, 80, Math.floor(tc * 15));
        bag(c, sb[0], sb[1], 0.62, { rock: sr, sq: ssq, f: d > 1.05 ? { X: 1, mo: 0.2 } : sf });
        if (d > 1.05) dizzy(c, sb[0], sb[1] - 170, 80, tc);
        if (d > 0) { for (const sd of [-1, 1]) puff(c, endL[0] + sd * 200, endL[1] + 10, d / 0.4, 1.6); impact(c, endL[0], endL[1] - 140, d / 0.2, 1.8); }
        if (d < 0 && d > -fall) speedLines(c, endL[0], fatY - 600, endL[0], fatY - 300, 6, 260, Math.floor(tc * 15));
        // "would cost most companies": the hand-wave of a big number, little top hats bob up from the house
        if (tc > tMost - 0.1) for (let k = 0; k < 5; k++) { const a = clamp((tc - tMost - k * 0.08 + 0.1) / 0.25); const y = ST.apron + 150 - E.back(a) * 60; if (a > 0) { local(c, 120 + k * 210, y, Math.sin(tc * 6 + k) * 0.1, 0.5, () => { shape(ell(0, 0, 70, 66), WHITE); face(c, 0, -4, 0.7, { eo: 1, pop: tc > tFifty ? 1.4 : 1, mo: tc > tFifty ? 0.8 : 0, sm: 0.3 }, WHITE, 0, { noBrows: true }); group2(c); }); } }
      },
      irisAt: () => [endL[0], endL[1] - 240],
    };
  };
  function group2(c) { shape(rrect(-46, -150, 92, 90, 6), INK); shape(rrect(-80, -66, 160, 18, 8), INK); fill(rrect(-46, -86, 92, 14, 2), P.coral); }

  // -------------------------------------------------------------- 9 street
  const s9 = shotOf('street'), tCrowd = ws('crowd', 6), tShows = ws('shows', 6), tReady = ws('ready', 6), tBook = ws('book', 6);
  DRAW.street = (X) => {
    const { tc, t, ph, pz } = X; const DO = STR.door; const open = E.back(clamp((tc - tReady + 0.06) / 0.22));
    const NQ = 9, QX = DO.x - 30, QY = 1300, SP = 96;
    const tIn = (j) => tReady + 0.12 + j * 0.2;
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 6) * 4, cy: 960, z: 1.0 + 0.03 * smooth((t - s9.t0) / 3) }),
      bg: (c) => {
        blit(c, L.sr);
        // drifting clouds and the sun with a face
        for (let k = 0; k < 3; k++) cloud(c, ((k * 420 + t * 30) % 1500) - 200, 140 + k * 60, 60 + k * 10, 70 + k, P.cream, 8);
        sun(c, 880, 160, 70, { t: tc, f: { eo: 1, sm: 1, lk: [-0.6, 0.6] } });
        pole(c, STR.pole.x, STR.pole.y, STR.pole.h, tc);
        // the door swings open on "ready": warm light spills on the sidewalk
        if (open > 0) { c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = `rgba(255,220,160,${0.3 * clamp(open)})`; c.beginPath(); c.moveTo(DO.x, DO.y + DO.h); c.lineTo(DO.x + DO.w, DO.y + DO.h); c.lineTo(DO.x + DO.w + 120, 1460); c.lineTo(DO.x - 60, 1460); c.closePath(); c.fill(); c.restore();
          c.fillStyle = `rgba(255,214,150,${0.85 * clamp(open)})`; c.fillRect(DO.x + 10, DO.y + 10, DO.w - 20, DO.h - 10); }
        const dw = DO.w * (1 - 0.86 * clamp(open)); const door = poly([[DO.x, DO.y], [DO.x + dw, DO.y + 14 * clamp(open)], [DO.x + dw, DO.y + DO.h - 14 * clamp(open)], [DO.x, DO.y + DO.h]], true, 0.5);
        shape(door, P.coral); if (dw > 60) { const gl = poly([[DO.x + dw * 0.18, DO.y + 40], [DO.x + dw * 0.82, DO.y + 46], [DO.x + dw * 0.82, DO.y + 230], [DO.x + dw * 0.18, DO.y + 226]], true, 0.4); shape(gl, P.ochreL); shape(ell(DO.x + dw * 0.85, DO.y + 260, 9, 9), P.gold); }
        
      },
      cel: (c) => {
        const items = [];
        for (let j = 0; j < NQ; j++) {
          const te = s9.t0 - 0.2 + j * 0.13; if (tc < te) continue;
          let shift = 0; for (let k = 0; k < j; k++) shift += E.io(clamp((tc - tIn(k)) / 0.3));
          const slot = QX - (j - shift) * SP; const arrive = E.out(clamp((tc - te) / 0.8)); let x = lerp(-180 - j * 70, slot, arrive), y = QY, s = 0.95;
          const di = tc - tIn(j); if (di > 0) { const k = clamp(di / 0.4); x = lerp(QX, DO.x + DO.w / 2, k); y = lerp(QY, DO.y + DO.h - 6, k); s = lerp(0.95, 0.74, k); if (k >= 1) continue; }
          const walking = arrive < 1 || (di > 0) || (shift % 1 > 0.02);
          items.push([y, () => walker(c, x, y, s, j + 3, walking ? tc * 12 + j : PI / 2 + Math.sin(tc * 2 + j) * 0.1, { joy: 0.9, mo: tc > tReady ? 0.3 : 0.1, dir: 1, jump: (walking ? 0 : Math.abs(Math.sin(tc * 5.2 + j * 0.7)) * 26) + 8 * pulse(ph + j * 0.1), wave: j === 1 && tc > tShows && tc < tReady, look: tc > tBook && j > 2 ? [0, 0] : [0.6, 0] })]);
        }
        // more of the crowd crossing the street toward the shop
        for (let j = 0; j < 5; j++) { const te = s9.t0 + 0.1 + j * 0.35; const a = (tc - te) / 2.6; if (a <= 0 || a >= 1) continue; const x = lerp(-160, 760 + j * 30, a), y = 1600 + (j % 3) * 90 - a * 120; items.push([y, () => walker(c, x, y, 1.1 + (j % 3) * 0.1, j + 20, tc * 11 + j, { joy: 1, mo: 0.3, dir: 1, wave: j % 2 === 0, jump: Math.abs(Math.sin(tc * 6 + j)) * 14 })]); }
        items.sort((a, b) => a[0] - b[0]); for (const [, fn] of items) fn();
      },
      irisAt: () => [600, 900],
    };
  };

  // -------------------------------------------------------------- 10 turn: two title-card pages (the turn line, then the chat)
  {
    const tBu = ws('busier', 6), tIs = ws('is', 6), tOne = ws('one', 6), tSys = ws('system', 6), tTh = ws('that', 6), tAns = ws('answers', 6), tEv = ws('every', 6), tOne1 = ws('one', 6, 1), tOneE = we('one', 6, 1);
    const tA = ws('a', 6), tCh = ws('chat', 6), tOn = ws('on', 6), tYr = ws('your', 6), tWeb = ws('website', 6);
    const FLIP = tA - 0.16;
    let p1 = null, p2 = null;
    DRAW.turn = (X) => cardShot(X, (tc) => (tc < FLIP ? p1 : p2), (c) => {
      const { tc, pz } = X;
      if (tc >= FLIP && tc < FLIP + 0.16) for (const w of p1) { const k = 1 - (tc - FLIP) / 0.16; landWord(c, w.text, w.x, w.y - (1 - k) * 40, w.font, w.col, 1, { ...(w.o || {}), s: k }); }
      if (tc < FLIP + 0.16) { // page 1: five customers at the foot of the card; a bubble each on "answers", a tick each on "every one:"
        const off = tc < FLIP ? 0 : E.in(clamp((tc - FLIP) / 0.16)) * 260;
        for (let j = 0; j < 5; j++) {
          const x = 236 + j * 122, y = 1196 + off, tq = tAns + j * 0.07, tk = tEv + j * ((tOneE - tEv) / 5);
          const happy = tc > tk;
          walker(c, x, y, 0.4, j + 40, PI / 2 + Math.sin(tc * 2.2 + j) * 0.12, { joy: happy ? 1 : 0.5, mo: happy ? 0.4 : 0.1, dir: j < 2 ? 1 : -1, jump: (happy ? Math.abs(Math.sin((tc - tk) * 9)) * 22 * Math.exp(-(tc - tk) * 2) : 0) + 5 * pulse(X.ph + j * 0.1) });
          const b = E.back(clamp((tc - tq) / 0.18)); if (b <= 0) continue;
          local(c, x + (j < 2 ? 34 : -34), y - 220, 0, b, () => {
            shape(poly([[-14, 22], [14, 22], [j < 2 ? -22 : 22, 50]], true, 0.4), WHITE); shape(ell(0, 0, 50, 34), WHITE);
            const kk = E.back(clamp((tc - tk) / 0.14));
            if (kk > 0) { local(c, 0, 2, 0, kk, () => { line(poly([[-20, 0], [-6, 14], [22, -16]], false, 0.3), S.ink * 1.8, P.teal); }); }
            else { line(seg(-26, -8, 22, -8), S.ink * 0.7, P.tan); line(seg(-26, 8, 10, 8), S.ink * 0.7, P.tan); }
          });
        }
      }
      if (tc >= FLIP) { // page 2: the web page, the customer's bubble on "chat", the answer on "website,"
        const up = E.back(clamp((tc - FLIP - 0.04) / 0.22)); const bx = 210, by = 625, bw = 540, bh = 410;
        local(c, CARD.cx, by + bh, 0.02 * Math.sin((tc - FLIP) * 7) * Math.exp(-(tc - FLIP) * 3), up, () => {
          c.translate(-CARD.cx, -(by + bh));
          shape(rrect(bx, by, bw, bh, 18), P.cream); fill(rrect(bx + 4, by + 4, bw - 8, 52, 14), P.teal); line(seg(bx, by + 58, bx + bw, by + 58), S.ink * 0.8);
          for (let k = 0; k < 3; k++) shape(ell(bx + 34 + k * 30, by + 30, 9, 9), [P.coral, P.ochre, P.cream][k]);
          fill(rrect(bx + 140, by + 20, 300, 20, 10), 'rgba(245,236,215,0.75)');
          local(c, bx + 70, by + 90, 0, 0.42, () => pole(c, 0, 0, 300, tc));
          for (let r = 0; r < 4; r++) fill(rrect(bx + 130, by + 96 + r * 32, 330 - (r % 3) * 70, 12, 6), 'rgba(27,19,15,0.28)');
          // the chat button in the corner; the bubbles grow out of it
          shape(ell(bx + bw - 50, by + bh - 46, 30, 30), P.coral); line(qcurve(bx + bw - 64, by + bh - 50, bx + bw - 50, by + bh - 36, bx + bw - 36, by + bh - 50), S.ink * 0.8, P.cream);
          const q = E.back(clamp((tc - tCh + 0.04) / 0.2));
          if (q > 0) local(c, bx + 190, by + 300, 0, q, () => { shape(rrect(-150, -44, 270, 88, 30), WHITE); shape(poly([[-120, 40], [-90, 40], [-140, 70]], true, 0.4), WHITE); fill(rrect(-120, -16, 200, 11, 5), 'rgba(27,19,15,0.35)'); fill(rrect(-120, 8, 130, 11, 5), 'rgba(27,19,15,0.35)'); });
          const a = E.back(clamp((tc - tWeb + 0.04) / 0.2));
          if (a > 0) local(c, bx + 340, by + bh - 60, 0, a, () => { shape(rrect(-140, -46, 250, 84, 30), P.teal); shape(poly([[70, 34], [100, 34], [130, 62]], true, 0.4), P.teal); fill(rrect(-116, -18, 150, 11, 5), 'rgba(245,236,215,0.8)'); fill(rrect(-116, 6, 110, 11, 5), 'rgba(245,236,215,0.8)'); line(poly([[50, 0], [64, 14], [90, -16]], false, 0.3), S.ink * 1.6, P.cream); });
        });
        if (tc > tWeb) for (let k = 0; k < 3; k++) sparkle(c, [220, 760, 740][k], [640, 650, 1080][k], 28, (tc - tWeb - 0.08 - k * 0.1) / 0.45);
      }
    });
    DRAW.turn.build = (c) => {
      p1 = [{ text: 'Busier', t: tBu - 0.03, font: PF(124, true), col: P.coral, x: CARD.cx, y: 570, o: { stroke: INK, sw: 6 } }];
      p1.push(...layoutLine(c, [{ text: 'is', t: tIs - 0.03, font: PF(88), col: INK }, { text: 'one', t: tOne - 0.03, font: PF(88), col: INK }, { text: 'system', t: tSys - 0.03, font: PF(88), col: INK }], 690));
      p1.push(...layoutLine(c, [{ text: 'that', t: tTh - 0.03, font: PF(88), col: P.brick }, { text: 'answers', t: tAns - 0.03, font: PF(88), col: P.brick }], 800));
      p1.push(...layoutLine(c, [{ text: 'every', t: tEv - 0.03, font: PF(100, true), col: P.coral, o: { stroke: INK, sw: 5 } }, { text: 'one:', t: tOne1 - 0.03, font: PF(100, true), col: P.coral, o: { stroke: INK, sw: 5 } }], 920));
      p2 = layoutLine(c, [{ text: 'a', t: tA - 0.03, font: PF(96, true), col: P.coral, o: { stroke: INK, sw: 5 } }, { text: 'chat', t: tCh - 0.03, font: PF(96, true), col: P.coral, o: { stroke: INK, sw: 5 } }], 580);
      p2.push(...layoutLine(c, [{ text: 'on', t: tOn - 0.03, font: PF(78), col: INK }, { text: 'your', t: tYr - 0.03, font: PF(78), col: INK }, { text: 'website,', t: tWeb - 0.03, font: PF(78), col: P.brick }], 1150));
    };
  }

  // -------------------------------------------------------------- 11 desk: the receptionist, the booking, day and night
  // the hanging sign carries each feature's own words; it is drawn in screen space so every framing keeps it in the safe area
  const SIGN = { x0: 140, x1: 820, y0: 300, y1: 500 };
  const tAn = ws('an', 6), tOn1 = ws('on', 6, 1), tYr1 = ws('your', 6, 1), tPhS = ws('phone', 6), tDayA = ws('and', 6, 2);
  let SIGNW = null;
  function buildSign(c) {
    const f1 = PF(66), f2 = PF(66, true), w = (text, t, font, col, o) => ({ text, t: t - 0.03, font, col, o });
    SIGNW = [
      { t0: -1, lines: [layoutLine(c, [w('an', tAn, f1, INK), w('AI', tAI, f1, P.coral, { stroke: INK, sw: 4 }), w('receptionist', tRec, f1, P.coral, { stroke: INK, sw: 4 })], 388, CARD.cx, 18, 620), layoutLine(c, [w('on', tOn1, f2, INK), w('your', tYr1, f2, INK), w('phone,', tPhS, f2, P.brick)], 468, CARD.cx, 18, 620)] },
      { t0: CUT_BOOK, lines: [layoutLine(c, [w('and', tAnd1, f2, INK), w('online', tOnl, f1, P.coral, { stroke: INK, sw: 4 })], 388, CARD.cx, 18, 620), layoutLine(c, [w('booking,', tBkg, PF(74), P.brick)], 470, CARD.cx, 18, 620)] },
      { t0: CUT_NIGHT, lines: [layoutLine(c, [w('open', tOpen, f1, P.coral, { stroke: INK, sw: 4 }), w('day', tDay, f1, INK)], 388, CARD.cx, 18, 620), layoutLine(c, [w('and', tDayA, f2, INK), w('night.', tNight, PF(74, true), P.teal)], 470, CARD.cx, 18, 620)] },
    ];
  }
  function sign(o, uu, tc, t) {
    o.save(); o.setTransform(uu, 0, 0, uu, 0, 0);
    const sw = 0.006 * Math.sin(t * 1.6); o.translate(480, 0); o.rotate(sw); o.translate(-480, 0);
    const { x0, x1, y0, y1 } = SIGN;
    o.strokeStyle = INK; o.lineWidth = 5; for (const x of [x0 + 70, x1 - 70]) { o.beginPath(); o.moveTo(x, -10); o.lineTo(x, y0 + 4); o.stroke(); for (let y = 10; y < y0; y += 26) { o.beginPath(); o.ellipse(x, y, 5, 10, 0, 0, TAU); o.stroke(); } }
    o.fillStyle = 'rgba(27,19,15,0.25)'; o.beginPath(); o.roundRect(x0 + 8, y0 + 12, x1 - x0, y1 - y0, 16); o.fill();
    o.fillStyle = P.cream; o.beginPath(); o.roundRect(x0, y0, x1 - x0, y1 - y0, 16); o.fill(); o.lineWidth = 6; o.stroke();
    o.strokeStyle = P.gold; o.lineWidth = 4; o.beginPath(); o.roundRect(x0 + 14, y0 + 14, x1 - x0 - 28, y1 - y0 - 28, 10); o.stroke();
    for (const [cx, cy, a] of [[x0 + 14, y0 + 14, 0], [x1 - 14, y0 + 14, PI / 2], [x1 - 14, y1 - 14, PI], [x0 + 14, y1 - 14, -PI / 2]]) { o.fillStyle = P.ochre; o.beginPath(); o.moveTo(cx, cy); o.arc(cx, cy, 30, a, a + PI / 2); o.closePath(); o.fill(); }
    let page = SIGNW[0]; for (const p of SIGNW) if (tc >= p.t0) page = p;
    for (const ln of page.lines) for (const w of ln) landWord(o, w.text, w.x, w.y, w.font, w.col, tc - w.t, w.o || {});
    o.restore();
  }
  DRAW.desk = (X) => {
    const { tc, t, ph, pz } = X; const Wn = IN.win;
    const nk = E.io(clamp((tc - tDayA + 0.04) / (tNight + 0.16 - tDayA))); const dayB = tc > tDay - 0.04 && tc < tNight ? Math.sin(clamp((tc - tDay + 0.04) / 0.36) * PI) : 0;
    const PX = 340, PY = 1088, PS = 1.12, LX = 660, LY = 1094, LS = 0.86;
    const pp = PH.at(tc);
    const marks = [{ row: 1, k: clamp((tc - tBkg) / 0.06), a: -0.08 }, { row: 3, k: clamp((tc - tNight - 0.13) / 0.06), a: 0.05 }];
    // three framings, cut 3 frames before "an", "and" and "open": the telephone, the ledger, the whole shop
    const sec = tc < CUT_BOOK ? 0 : tc < CUT_NIGHT ? 1 : 2; const t0 = [s10.t0, CUT_BOOK, CUT_NIGHT][sec];
    const FR = [{ cx: 430, cy: 860, z: 1.14 }, { cx: 590, cy: 930, z: 1.2 }, { cx: 560, cy: 900, z: 1.0 }][sec];
    return {
      cam: () => ({ cx: FR.cx + n1(t * 0.4, 8) * 4, cy: FR.cy, z: FR.z + 0.035 * smooth((t - t0) / 1.6) }),
      bg: (c) => {
        blit(c, L.ins);
        // the view through the window: the street by day, then night and the moon
        c.save(); c.beginPath(); c.rect(Wn.x, Wn.y, Wn.w, Wn.h); c.clip();
        const sky = c.createLinearGradient(0, Wn.y, 0, Wn.y + Wn.h); sky.addColorStop(0, mix('#f3d9a0', '#132a2a', nk)); sky.addColorStop(1, mix('#f8ecd0', '#24433f', nk)); c.fillStyle = sky; c.fillRect(Wn.x, Wn.y, Wn.w, Wn.h);
        if (nk > 0) for (let k = 0; k < 16; k++) { c.fillStyle = `rgba(255,240,200,${nk * (0.5 + 0.5 * Math.sin(tc * 5 + k))})`; c.beginPath(); c.arc(Wn.x + hash(k) * Wn.w, Wn.y + 200 + hash(k * 3) * Wn.h * 0.4, 2.5, 0, TAU); c.fill(); }
        const sy = Wn.y + 250 + nk * 300 - dayB * 40; if (nk < 1) sun(c, Wn.x + 92, sy, 54 * (1 + dayB * 0.18), { t: tc * (1 + dayB * 3), f: { eo: 1, sm: 1, mo: dayB * 0.6, pop: 1 + dayB * 0.3, teeth: dayB > 0.3 ? 1 : 0 } });
        if (nk > 0) moon(c, Wn.x + 270, Wn.y + 560 - nk * 290, 60, { f: { eo: 0.06, sm: 0.7 } });
        for (const [bx, bw, bh] of [[Wn.x - 10, 110, 150], [Wn.x + 110, 90, 210], [Wn.x + 210, 140, 130], [Wn.x + 330, 90, 180]]) { c.fillStyle = mix(P.coralL, '#1b3533', nk); c.fillRect(bx, Wn.y + Wn.h - bh, bw, bh); for (let yy = Wn.y + Wn.h - bh + 20; yy < Wn.y + Wn.h - 20; yy += 40) for (let xx = bx + 14; xx < bx + bw - 16; xx += 30) { c.fillStyle = nk > 0.5 ? 'rgba(255,214,120,0.9)' : 'rgba(110,42,32,0.45)'; c.fillRect(xx, yy, 12, 20); } }
        // passers-by outside keep the street alive
        for (let j = 0; j < 4; j++) { const a = ((tc - s10.t0) * 0.22 + j * 0.27) % 1.2; walker(c, Wn.x - 60 + a * 520, Wn.y + Wn.h - 6, 0.26, j + 30, tc * 12 + j, { joy: 1, dir: j % 2 ? -1 : 1 }); }
        c.restore();
        shade(c, Wn, 1, tc);
      },
      fg: (c) => { blit(c, L.desk); },
      cel2: (c) => {
        ledger(c, LX, LY, LS, marks);
        local(c, 930, 1086, 0, 0.9, () => { shape(rrect(-60, -16, 120, 16, 6), P.gold); line(seg(0, -16, 0, -190), S.ink * 3); shape(spline([[-110, -170], [0, -240], [110, -170], [90, -150], [-90, -150]]), P.teal); });
        const hand = [pp.hx, pp.hy];
        const pf = { eo: pp.eo, pop: pp.pop, mo: pp.talk ? 0.2 + 0.4 * Math.abs(Math.sin(tc * 15)) : pp.mo, sm: pp.sm, brL: pp.brL, brR: pp.brR, teeth: pp.eo > 0.5 ? 1 : 0, lk: [pp.lk0, pp.lk1] };
        phone(c, PX, PY, PS, { lift: pp.lift, ring: pp.ring, t: tc, f: pf, arm: [hand[0], hand[1], 'fist'], armL: [-170, -170 + Math.sin(tc * 3) * 20, 'open'], sq: pp.sq + 0.03 * pz });
        const hw = [PX + hand[0] * PS, PY + hand[1] * PS]; stamp(c, hw[0] + 8, hw[1] + 40, 0.62, 0);
        for (const tb of [tBkg, tNight + 0.13]) { const dd = tc - tb; if (dd > 0 && dd < 0.25) { impact(c, hw[0] + 10, hw[1] + 50, dd / 0.22, 1.1); puff(c, hw[0] + 8, hw[1] + 50, dd / 0.3, 1); } }
        for (const tb of [tBkg, tNight + 0.13]) for (let k = 0; k < 3; k++) sparkle(c, LX + 60 + k * 70, LY - 90 - (k % 2) * 40, 26, (tc - tb - 0.1 - k * 0.08) / 0.45);
        if (pp.eo < 0.2) { const k = (tc * 0.8) % 1; c.save(); c.globalAlpha = 0.8; shape(ell(PX + 70 + k * 40, PY - 520 * PS - k * 60, 10 + k * 22, 10 + k * 22), WHITE); c.restore(); }
      },
      post: (c) => { // night falls over the room, the lamp keeps the desk warm; then the hanging sign
        if (nk > 0) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = `rgba(70,110,120,${0.55 * nk})`; c.fillRect(-400, -300, 2000, 2600); c.globalCompositeOperation = 'screen';
          const g = c.createRadialGradient(840, 1040, 30, 840, 1040, 520); g.addColorStop(0, `rgba(255,214,140,${0.45 * nk})`); g.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = g; c.fillRect(200, 500, 1100, 1100);
          const g2 = c.createRadialGradient(Wn.x + Wn.w / 2, Wn.y + Wn.h / 2, 30, Wn.x + Wn.w / 2, Wn.y + Wn.h / 2, 300); g2.addColorStop(0, `rgba(200,230,210,${0.12 * nk})`); g2.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g2; c.fillRect(Wn.x - 300, Wn.y - 300, Wn.w + 600, Wn.h + 600); c.restore(); }
        sign(c, u, tc, t);
      },
      irisAt: () => [PX, PY - 440 * PS],
    };
  };

  // -------------------------------------------------------------- 12 lockup
  const s11 = shotOf('lockup'); const LK = { x: CARD.cx, y: 790 };
  DRAW.lockup = (X) => {
    const { tc, t } = X; const life = t - s11.t0;
    return {
      cam: () => ({ cx: 540, cy: 960, z: 1 }),
      bg: (c) => { rays(c, t, CARD.cx, 820); drawCard(c, L.card); },
      cel: (c) => { for (let k = 0; k < 6; k++) { const per = 1.2, ph0 = (life - 0.3 - k * 0.2); const kk = ph0 - Math.floor(ph0 / per) * per; if (ph0 > 0) sparkle(c, [190, 770, 200, 760, 480, 480][k], [500, 520, 1150, 1140, 300, 1190][k], 26, kk / 0.6); } },
      postFilm: (o, uu) => { // crisp lockup over the film
        const k = clamp(life / 0.32); const s = lerp(0.82, 1, E.back(k)) * (1 + 0.006 * Math.sin(life * 2.4));
        o.save(); o.setTransform(uu, 0, 0, uu, 0, 0); o.globalAlpha = clamp(k * 2); lockup(o, LK.x, LK.y, s, life); o.restore();
      },
      irisAt: () => [LK.x, LK.y + 20],
      dirt: 0.3,
    };
  };

  // build the layouts that need a measuring context
  DRAW.cost.build(cc); DRAW.lesson.build(cc); DRAW.turn.build(cc); buildSign(cc);

  // ================================================================ render one frame
  function setCam(c, cam) { c.setTransform(cam.z * u, 0, 0, cam.z * u, (540 - cam.cx * cam.z) * u, (960 - cam.cy * cam.z) * u); }
  function toScreen(cam, x, y) { return [((x - cam.cx) * cam.z + 540) * u, ((y - cam.cy) * cam.z + 960) * u]; }
  function comp(cel, k, fi) { const m = [(hash(fi * 3 + k) - 0.5) * 2 * u, (hash(fi * 5 + k) - 0.5) * 2 * u]; sc.save(); sc.setTransform(1, 0, 0, 1, 0, 0); sc.shadowColor = 'rgba(20,10,5,0.32)'; sc.shadowBlur = 10 * u; sc.shadowOffsetX = 5 * u; sc.shadowOffsetY = 8 * u; sc.drawImage(cel, m[0], m[1]); sc.restore(); }

  function render(i, t) {
    const shot = shotAt(i); const fi = shot.f0 + Math.floor((i - shot.f0) / 2) * 2; const tc = fi / FPS;
    const ph = tl.ph(tc); const X = { i, fi, t, tc, ph, pz: pulse(ph), shot };
    const D = DRAW[shot.id](X); const cam = D.cam();
    // painting and live set
    sc.setTransform(1, 0, 0, 1, 0, 0); sc.globalAlpha = 1; sc.globalCompositeOperation = 'source-over'; sc.fillStyle = '#000'; sc.fillRect(0, 0, W, H);
    setCam(sc, cam); sc.imageSmoothingQuality = 'high'; use(sc); S.ink = 6.2 / cam.z; S.seed = fi; S.n = 0; S.boil = 0.8 / cam.z;
    D.bg(sc);
    // cels
    const cel = (fn, k) => { cc.setTransform(1, 0, 0, 1, 0, 0); cc.clearRect(0, 0, W, H); setCam(cc, cam); use(cc); S.n = 1000 * k; fn(cc); use(sc); comp(celCv, k, fi); setCam(sc, cam); };
    if (D.cel) cel(D.cel, 1);
    if (D.fg) { setCam(sc, cam); D.fg(sc); }
    if (D.cel2) cel(D.cel2, 2);
    if (D.post) { setCam(sc, cam); D.post(sc); }
    // iris in and out
    let ir = null; const ia = D.irisAt ? D.irisAt() : [540, 960]; const p0 = toScreen(cam, ia[0], ia[1]); const R = Math.hypot(W, H);
    if (IRIS_IN.has(shot.id)) { const k = (t - shot.t0) / 0.36; if (k < 1) ir = [p0[0], p0[1], R * E.in(clamp(k)) * 1.05 + 2 * u]; }
    if (IRIS_OUT.has(shot.id)) { const k = (shot.t1 - t) / 0.34; if (k < 1) { const r = R * E.in(clamp(k)) * 1.05; ir = ir ? [ir[0], ir[1], Math.min(ir[2], r)] : [p0[0], p0[1], r]; } }
    if (ir) { sc.setTransform(1, 0, 0, 1, 0, 0); sc.fillStyle = '#000'; sc.beginPath(); sc.rect(0, 0, W, H); sc.arc(ir[0], ir[1], Math.max(0.5, ir[2]), 0, TAU, true); sc.fill('evenodd'); sc.strokeStyle = 'rgba(0,0,0,0.5)'; sc.lineWidth = 12 * u; sc.beginPath(); sc.arc(ir[0], ir[1], Math.max(0.5, ir[2]), 0, TAU); sc.stroke(); }
    if (raw) { out.setTransform(1, 0, 0, 1, 0, 0); out.drawImage(sceneCv, 0, 0); } else film(out, sceneCv, i, { dirt: D.dirt == null ? 1 : D.dirt });
    if (D.postFilm) { out.save(); if (ir) { out.beginPath(); out.arc(ir[0], ir[1], Math.max(0.5, ir[2]), 0, TAU); out.clip(); } D.postFilm(out, u); out.restore(); }
  }
  return { render, SHOTS };
}
