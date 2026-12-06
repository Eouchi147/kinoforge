// scene.js: "The Mountie's pizza" as a 1930s rubber-hose road short (three-strip colour, 9:16, 30 fps).
// The stage is ONE ROAD THAT ONLY CLIMBS: the story travels up a vertical strip of country (Edmonton in the snow, the
// Rockies, the Okanagan at Penticton), then up a head office tower, and its words are painted on things in the world
// (signposts, shop boards, hanging name boards, a roadside billboard, a chalk menu board). Beat changes push the next
// scene down from above, so the film keeps climbing. Every time is looked up from timeline.json by word text and beat
// (tl.s('pizza', 1)), never hard-coded. Drawings are on twos (restarted at every shot), camera and film on ones.
//
// SHOTS
//  0 hook      0 .. beat 1        The parlour: frame 0 is the Mountie's first bite (cheese string stretched to the slice,
//                                 hat in the air, eyes popping, the pie beaming). "pizza": the string snaps and he slurps
//                                 it; "of his life,": bliss, he floats, hearts. "then": pull back; "build": the oven wakes
//                                 and pops out a little shop; "Boston Pizza" lands on the wall board; "national chain.":
//                                 the oven pops out shop after shop, they hop along the counter and out the window, where
//                                 they light up across the snowy prairie.
//  1 edmonton  beat 1 .. beat 2   The street in the snow: he marches in and salutes on "officer"; a name board drops on
//                                 "RCMP officer" / "Jim Treliving"; the smell curls out of the door, hooks his nose on
//                                 "first" and floats him inside; the door slams on "pizza", the shop jumps, hearts out
//                                 of the chimney; "Boston Pizza" lands on the shop board; the signpost flips to
//                                 "Edmonton", "since 1964." swings under it; he comes out patting his belly on "open".
//  2 road      beat 2 .. beat 3   "left": he hangs his hat on the signpost; "force,": an apron flies out and wraps him;
//                                 he hops in the jalopy and on "1968" the camera cranes up through the clouds to the
//                                 Rockies (a "1968" milepost), the jalopy zigzags up the switchbacks; crane again and on
//                                 "opened" the Penticton shop's shutters bang open among orchards and the lake; "Boston
//                                 Pizza" lands on its board; "Penticton," / "B C." on the signpost; he tosses dough.
//  3 partners  beat 3 .. beat 4   Closer at the shop: the accountant walks in, opens his ledger on "accountant,", his name
//                                 board drops on "George Melville."; they shake on "became" and a bow ties their hands on
//                                 "partners."; they hop together.
//  4 tower     beat 4 .. beat 5   The head office tower: "1983," on a milepost; they step into the outside lift on
//                                 "bought"; it shoots up and the camera rides with it; the tower's face wakes on "parent";
//                                 on the roof they grab the big wheel on "took" and steer on "control.".
//  5 lesson    beat 5 .. beat 6   The billboard on the hill: "The lesson:" / "big brands" / "are built" / "one local
//                                 customer" / "at a time." land on their words; under it a giant pizza fills one slice per
//                                 customer and beams when it is whole.
//  6 calls     beat 6 .. Busier   Penticton at dusk: the hillside houses call down the telephone wires on "calls"; the shop
//                                 sprouts a second floor on "grow."; on "Answer every one." the owner juggles receivers.
//  7 turn      Busier .. "an"     The billboard at dusk: "Busier" / "is one system" / "that does:"; the bulbs light.
//  8 desk      "an" .. busier.ca  The parlour, a tin robot receptionist at a switchboard; the chalk board above carries
//                                 each feature's words. "AI receptionist": it plugs in and answers on "answers"; "business's
//                                 name,": its bubble shows the shop; "caller's own language,": three callers speak in three
//                                 scripts and it answers each in kind; "books the work,": a slot is picked on "books" and
//                                 "Booked" lands on "work,"; "day and night.": the window goes from sun to moon.
//  9 lockup    busier.ca .. end   The billboard at night, lit by its lamps over the valley lights: the Busier lockup.
import { S, use, TAU, clamp, lerp, smooth, hash, rot, n1, INK, WHITE, P, seg, line, shape, ell, spline, poly, rrect, star, fill, qcurve } from './ink.js';
import { POSE0, MOUNTIE, ACCT, solve, drawActor, walker, campaign, eyeshade, face, glove } from './cast.js';
import { local, mix, pizza, slice, cheese, oven, shop, jalopy, signpost, appleTree, pine, book, wheel, robot, bubble, booking, wallPhone, heart, sun, moon, cloud, spark, impact, puff, sweat, takeLines, sparkle, dizzy, speedLines } from './props.js';
import { IN, ST, TW, BB, makeInside, makeCounter, makeStrip, blitStrip, makeTower, makeHill, blit, rgba } from './sets.js';
import { landWord, fitFont, lockup } from './cards.js';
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
  blink(t) { const v = this.val('eo', t); this.to(t, 0.06, { eo: 0.02 }, 'in'); this.to(t + 0.1, 0.1, { eo: v }, 'out'); return this; }
  at(t) { const p = {}; for (const k in this.def) p[k] = this.val(k, t); return p; }
}
const bump = (d, len = 0.2) => (d < 0 || d > len ? 0 : Math.sin(d / len * PI) * Math.exp(-d * 6));
const wob = (d, a = 1, f = 22, k = 6) => (d < 0 ? 0 : a * Math.exp(-d * k) * Math.cos(d * f));
const k01 = (t, t0, d) => clamp((t - t0) / d);

export function create(cv, W, H, q, tl) {
  const out = cv.getContext('2d'); const u = W / 1080; const raw = !!(q && q.get('raw'));
  const mk = () => { const c = new OffscreenCanvas(W, H); return [c, c.getContext('2d')]; };
  const [sceneCv, sc] = mk(), [celCv, cc] = mk(), [pushCv, pc] = mk();
  const kS = Math.min(1.45, 1.38 * u + 0.08);
  const L = { ins: makeInside(kS), ctr: makeCounter(kS), strip: makeStrip(kS), tw: makeTower(kS), hill: makeHill(kS) };
  const film = makeFilm(W, H);
  const ws = tl.s, we = tl.e, B = (i) => tl.B(i).start, DUR = tl.duration;
  const A3 = 0.1;

  // ---------------------------------------------------------------- the shot table
  const SHOTS = [
    ['hook', 0], ['edmonton', B(1)], ['road', B(2)], ['partners', B(3)], ['tower', B(4)], ['lesson', B(5)], ['calls', B(6)],
    ['turn', ws('busier', 6) - A3], ['desk', ws('an', 6) - A3], ['lockup', ws('busier.ca', 6) - 0.06],
  ].map(([id, t0], n) => ({ id, n, t0, f0: Math.round(t0 * FPS) }));
  SHOTS.forEach((s, n) => { s.t1 = n + 1 < SHOTS.length ? SHOTS[n + 1].t0 : DUR + 1; });
  // the push: the next scene slides down from above (the road keeps climbing); PUSH_T seconds, centred a little before the cut
  const PUSH = new Set(['edmonton', 'tower', 'lesson', 'calls', 'turn', 'lockup']); const PUSH_T = 0.3, PUSH_LEAD = 0.12;
  const shotOf = (id) => SHOTS.find((x) => x.id === id);
  const shotAt = (t) => { let s = SHOTS[0]; for (const x of SHOTS) if (t >= x.t0) s = x; return s; };

  // ---------------------------------------------------------------- shared helpers
  const pulse = (ph) => Math.pow(Math.max(0, Math.cos(TAU * ph)), 4);
  function hatPoint(C, p, ph, x, y, s) { const k = solve(C, p, ph); const h = k.hl(0, -78); return [x + h[0] * s, y + h[1] * s]; }
  function mouthPoint(C, p, ph, x, y, s) { const k = solve(C, p, ph); const h = k.hl(2, C.mouthY + 12); return [x + h[0] * s, y + h[1] * s]; }
  function shadowAt(c, x, y, w, a = 0.3) { c.fillStyle = `rgba(26,20,16,${a})`; c.beginPath(); c.ellipse(x, y, w, w * 0.16, 0, 0, TAU); c.fill(); }
  function walkPose(p, ph, amt = 1, stride = 60) {
    const s = Math.sin(ph * TAU), cs = Math.cos(ph * TAU);
    p.flx = -70 + s * stride * amt; p.frx = 70 - s * stride * amt; p.fly = -Math.max(0, cs) * 40 * amt; p.fry = -Math.max(0, -cs) * 40 * amt; p.fla = -Math.max(0, cs) * 0.35 * amt; p.fra = Math.max(0, -cs) * 0.35 * amt;
    p.hy += -Math.abs(cs) * 10 * amt; p.lean += 0.06 * amt;
  }
  function multiples(c, n, back, fn) { for (let k = n; k >= 1; k--) { c.save(); c.globalAlpha = 0.18 + 0.12 * (n - k); fn(back * k / n); c.restore(); } fn(0); }
  function snow(c, x0, y0, w, h, t, n = 70, seed = 1, s = 1) { // flakes falling and drifting (seeded, a pure function of t)
    c.save(); c.fillStyle = 'rgba(255,255,255,0.9)';
    for (let k = 0; k < n; k++) { const sp = 60 + hash(seed * 31 + k) * 90; const yy = y0 + ((hash(seed * 7 + k) * h + t * sp) % h); const xx = x0 + ((hash(seed * 13 + k) * w + Math.sin(t * 1.3 + k) * 26) % w + w) % w; const r = (2.2 + hash(k * 3 + seed) * 4) * s; c.beginPath(); c.arc(xx, yy, r, 0, TAU); c.fill(); }
    c.restore();
  }
  function along(pts, a) { // a point and heading along a polyline, a in 0..1 by length
    let L0 = 0; const seg2 = []; for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg2.push(l); L0 += l; }
    let d = clamp(a) * L0; for (let i = 1; i < pts.length; i++) { if (d <= seg2[i - 1] || i === pts.length - 1) { const k = clamp(d / seg2[i - 1]); return [lerp(pts[i - 1][0], pts[i][0], k), lerp(pts[i - 1][1], pts[i][1], k), Math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0])]; } d -= seg2[i - 1]; }
    return [pts[0][0], pts[0][1], 0];
  }
  // a board that drops from above on two ropes and swings to rest (name boards); inner draws at its centre
  function hangBoard(c, x, y, w, h, tIn, tc, inner, col = P.cream) {
    const d = tc - tIn; if (d < -0.1) return; const k = E.back(clamp((d + 0.1) / 0.28)); const yy = lerp(y - 900, y, k); const sw = d > 0.18 ? wob(d - 0.18, 0.05, 9, 3) : 0;
    c.save(); c.translate(x, yy); c.rotate(sw);
    for (const sx of [-w / 2 + 30, w / 2 - 30]) line(seg(sx, -h / 2, sx, -h / 2 - 900), S.ink * 0.9, P.woodD);
    shape(rrect(-w / 2, -h / 2, w, h, 12), col); line(rrect(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 8), S.ink * 0.5, P.tomato);
    for (const sx of [-w / 2 + 30, w / 2 - 30]) shape(ell(sx, -h / 2 + 10, 7, 7), P.brass);
    inner(c); c.restore();
  }
  const OS = (sz, w = 700) => `${w} ${sz}px "Oswald"`; const BG = (sz) => `400 ${sz}px "Bangers"`; const FELL = (sz) => `italic 400 ${sz}px "IM Fell English"`;
  const W3 = (text, t, font, col, o) => ({ text, t: t - 0.03, font, col, o });
  function layoutLine(c, items, y, cx = 480, gap = 18, maxW = 600) { // centred as one line, shrunk to fit
    let tw = 0; for (const it of items) { c.font = it.font; it.w = c.measureText(it.text).width; tw += it.w; } tw += gap * (items.length - 1);
    if (tw > maxW) { const k = maxW / tw; tw = 0; for (const it of items) { it.font = it.font.replace(/(\d+)px/, (m, n) => `${Math.floor(n * k)}px`); c.font = it.font; it.w = c.measureText(it.text).width; tw += it.w; } tw += gap * (items.length - 1); }
    let x = cx - tw / 2; for (const it of items) { it.x = x + it.w / 2; it.y = y; x += it.w + gap; } return items;
  }
  const drawWords = (c, items, tc) => { for (const w of items) landWord(c, w.text, w.x, w.y, w.font, w.col, tc - w.t, w.o || {}); };
  const F = (o = {}) => new Tracks({ ...POSE0, ...o });

  // ================================================================ 0 hook: the first bite, the oven that bakes shops
  const tMount = ws('mountie', 0), tFirst0 = ws('first', 0), tPiz0 = ws('pizza', 0), tLife = ws('life', 0), tThen = ws('then', 0), tHelp = ws('helped', 0), tBuild = ws('build', 0), tBos0 = ws('boston', 0), tPz0 = ws('pizza', 0, 1), tNat = ws('national', 0), tChain = ws('chain', 0);
  const M0 = { x: 270, y: IN.counter + 560 * 0.8, s: 0.8 };
  const F0 = F({ hat: 0 });
  {
    const f = F0;
    f.set(-1, { hat: 0, pop: 1.5, pup: 0.62, brL: 16, brR: 16, mo: 0.15, sm: 0.5, cam: 1, rx: 300, ry: -720, rp: 'grip', lx: -170, ly: -720, lp: 'open', lean: -0.06, ts: 1.08, neck: 1.3 });
    f.to(0.0, 0.5, { rx: 330, ry: -700 }, 'out');
    f.set(tFirst0 - 0.06, { hat: 1 }).to(tFirst0 - 0.06, 0.06, { hs: 0.84, ts: 0.92 }, 'out').to(tFirst0, 0.14, { hs: 1, ts: 1, neck: 1 });
    f.to(tPiz0 - 0.04, 0.08, { mo: 0.9, pop: 1.2, sm: 0.2 }, 'out').to(tPiz0 + 0.14, 0.12, { mo: 0.1, sm: 0.9, pop: 1 });
    // "of his life,": bliss, eyes shut, hands clasped, he floats
    f.to(tLife - 0.2, 0.22, { eo: 0.04, sm: 1, mo: 0, brL: 8, brR: 8, baL: 0.8, baR: 0.8, lx: -40, ly: -640, rx: 40, ry: -630, lp: 'fist', rp: 'fist', lean: 0, ts: 1.06 });
    // "then": eyes open, he turns to the oven; "build": a jolt as it pops
    f.to(tThen + 0.1, 0.16, { eo: 1, pop: 1.2, cam: 0, lookX: 760, lookY: -500, sm: 0.7, mo: 0.3, lx: -150, ly: -620, rx: 150, ry: -640, lp: 'open', rp: 'open' });
    f.to(tBuild - 0.04, 0.08, { pop: 1.5, pup: 0.6, mo: 0.8, brL: 14, brR: 14, ts: 1.1 }, 'out').to(tBuild + 0.2, 0.2, { pop: 1.1, pup: 1, mo: 0.4, ts: 1, sm: 1, teeth: 1 });
    f.to(tBos0 - 0.1, 0.18, { cam: 1, lookX: 0, lookY: 0, rx: 190, ry: -900, rp: 'point', rf: 1, ra: -1.2, mo: 0.5 }, 'back');
    f.to(tNat - 0.1, 0.2, { cam: 0, lookX: 120, lookY: -700, rp: 'open', rf: 0, rx: 120, ry: -640 });
    f.to(tChain - 0.06, 0.12, { cam: 1, ts: 1.12, lx: -260, ly: -960, rx: 260, ry: -960, mo: 1, sm: 1, teeth: 1, pop: 1.3, hat: 0 }, 'back');
  }
  const BOARD0 = { x: 480, y: 300 };
  const DRAW = {};
  DRAW.hook = (X) => {
    const { tc, t, ph, pz } = X;
    const pull = E.io(k01(tc, tThen - 0.05, 0.55));
    const float = smooth(k01(tc, tLife - 0.2, 0.3)) * (1 - smooth(k01(tc, tThen, 0.3)));
    return {
      cam: () => ({ cx: lerp(390, 500, pull) + n1(t * 0.4, 2) * 4, cy: lerp(880, 900, pull), z: lerp(1.36, 1.0, pull) + 0.02 * smooth(t / 2) }),
      bg: (c) => {
        blit(c, L.ins);
        // snow outside, and the shops that settle on the prairie, lit
        const Wn = IN.win; c.save(); c.beginPath(); c.rect(Wn.x, Wn.y, Wn.w, Wn.h); c.clip();
        snow(c, Wn.x, Wn.y, Wn.w, Wn.h, tc, 40, 3, 0.8);
        for (let j = 0; j < SH0.n; j++) { const a = (tc - SH0.tb(j)) / SH0.d; if (a < 0.86) continue; const k = clamp((a - 0.86) / 0.14); const [hx, hy, hs] = SH0.spot(j); shop(c, hx, hy, hs * E.back(k), { lit: 1, sq: 0.06 * pulse(ph + j * 0.1) }); }
        c.restore();
        // the wall board: "Boston Pizza" (lands on its words)
        const d = tc - (tBos0 - 0.25); if (d > 0) { const k = E.back(clamp(d / 0.3)); c.save(); c.translate(BOARD0.x, lerp(-200, BOARD0.y, k)); c.rotate(wob(d - 0.3, 0.04, 8, 3));
          for (const sx of [-170, 170]) line(seg(sx, -60, sx, -400), S.ink * 0.9, INK);
          shape(rrect(-240, -62, 480, 124, 16), P.basilD); line(rrect(-228, -50, 456, 100, 10), S.ink * 0.6, P.brass);
          landWord(c, 'Boston', -100, 26, BG(84), P.mozz, tc - tBos0 + 0.03, { stroke: INK, sw: 7 }); landWord(c, 'Pizza', 120, 26, BG(84), P.tomato, tc - tPz0 + 0.03, { stroke: INK, sw: 7 });
          c.restore(); }
        shadowAt(c, IN.oven[0], IN.oven[1] + 4, 230, 0.3);
      },
      cel: (c) => {
        // the oven: asleep, wakes on "helped", opens on "build", then bakes shop after shop
        const dB = tc - tBuild; const baking = tc > tBuild - 0.06 && tc < tChain + 0.5;
        const pop = SH0.lastPop(tc); const kick = pop < 0.12 ? Math.sin(pop / 0.12 * PI) : 0;
        const of = tc < tHelp ? { eo: 0.05, sm: 0.5 } : { eo: 1, pop: 1 + 0.4 * kick + (dB > 0 && dB < 0.3 ? 0.4 : 0), sm: 0.8, lk: [-0.7, 0.2] };
        oven(c, IN.oven[0], IN.oven[1], 0.78, { f: of, door: baking ? 1 : 0, glow: baking ? 1 : 0.5, sq: 0.03 * pz - 0.12 * kick, t: tc });
        if (tc < tHelp) { const k = (tc * 0.8) % 1; c.save(); c.globalAlpha = 0.8; shape(ell(IN.oven[0] + 120 + k * 40, IN.oven[1] - 380 - k * 60, 10 + k * 20, 10 + k * 20), WHITE); c.restore(); }
        // the Mountie
        const f = F0.at(tc); const y = M0.y - float * 80 - (tc < 0.3 ? 30 * (1 - tc / 0.3) : 0);
        const r = drawActor(c, MOUNTIE, f, ph, M0.x, y, M0.s, [Math.sin(tc * 9) * 4, 0]);
        // the hat: in the air at frame 0, lands on "first"; flies again on "chain."
        if (f.hat < 0.5) { let hx, hy, ha; if (tc < tFirst0) { const k = E.in(clamp(tc / (tFirst0 - 0.06))); const hp = hatPoint(MOUNTIE, { ...F0.at(tFirst0), hat: 1 }, ph, M0.x, M0.y, M0.s); hx = hp[0] - 30 * (1 - k); hy = lerp(hp[1] - 300, hp[1], k); ha = 0.3 * (1 - k) + Math.sin(tc * 8) * 0.1 * (1 - k); } else { const d = tc - tChain; const hp = hatPoint(MOUNTIE, { ...f, hat: 1 }, ph, M0.x, y, M0.s); hx = hp[0] + d * 60; hy = hp[1] - Math.sin(clamp(d / 0.9) * PI) * 260; ha = d * 6; }
          campaign(c, hx, hy, ha, M0.s * 0.86 * MOUNTIE.hsc); }
        // the slice in his right hand, and the cheese string to his mouth until "pizza"
        const mp = mouthPoint(MOUNTIE, f, ph, M0.x, y, M0.s);
        const hasSlice = tc < tLife - 0.2 || tc > tThen + 0.1;
        if (hasSlice) { const hx = r.hand[0], hy = r.hand[1]; const ang = tc < tPiz0 ? Math.atan2(mp[1] - hy, mp[0] - hx) + PI / 2 : -0.3; const tip = [hx + Math.sin(ang) * 120 * M0.s * 0.9, hy - Math.cos(ang) * 120 * M0.s * 0.9];
          slice(c, hx, hy, M0.s * 0.9, ang, { bite: 1 });
          if (tc < tPiz0) cheese(c, tip[0], tip[1], mp[0], mp[1] + 4, 1);
          else { const d = tc - tPiz0; if (d < 0.25) { const k = E.out(d / 0.25); cheese(c, lerp(tip[0], mp[0], k), lerp(tip[1], mp[1], k) - Math.sin(k * PI) * 40, mp[0], mp[1] + 4, 1); if (d < 0.12) impact(c, mp[0] + 30, mp[1], d / 0.12, 0.6); } } }
        // hearts in the bliss
        if (tc > tLife - 0.15 && tc < tThen + 0.6) for (let k = 0; k < 6; k++) { const a = (tc - tLife + 0.15 - k * 0.14) / 0.9; if (a <= 0 || a >= 1) continue; heart(c, r.head[0] + (k % 2 ? 1 : -1) * (40 + a * 60) + Math.sin(a * 9 + k) * 14, r.head[1] - 60 - a * 280, 22 * Math.sin(a * PI) + 6); }
        if (tc > tChain) for (let k = 0; k < 4; k++) sparkle(c, [200, 420, 160, 460][k], [700, 640, 980, 860][k], 26, (tc - tChain - k * 0.1) / 0.5);
      },
      fg: (c) => { blit(c, L.ctr); },
      cel2: (c) => {
        // the pie on the counter, beaming, losing the slice he took
        const pf = tc < tLife ? { eo: 1, sm: 1, mo: 0.3, lk: [-0.6, -0.3], pop: tc < 0.6 ? 1.3 : 1 } : { eo: 1, sm: 1, mo: 0.15, lk: [0.5, -0.4] };
        pizza(c, 540, IN.counter - 30, 0.82, { gone: 1, f: pf, steam: 1, t: tc, sq: 0.04 * pz });
        // the shops: out of the oven, a hop onto the counter, a hop to the sill, then into the window (drawn in bg)
        for (let j = 0; j < SH0.n; j++) { const a = (tc - SH0.tb(j)) / SH0.d; if (a <= 0 || a >= 0.86) continue; const [x, y, s, sq] = SH0.path(j, a); shop(c, x, y, s, { lit: a > 0.3 ? 1 : 0, sq, f: { eo: 1, sm: 1, lk: [-0.8, 0] } }); }
      },
    };
  };
  // the shops of the hook: born in the oven's mouth, each follows the same hop path, then settles in the window
  const SH0 = {
    n: 11, d: 1.0,
    tb: (j) => (j === 0 ? tBuild - 0.02 : tNat - 0.18 + (j - 1) * Math.min(0.12, (tChain + 0.4 - tNat) / 10)),
    lastPop(tc) { let best = 9; for (let j = 0; j < this.n; j++) { const d = tc - this.tb(j); if (d >= 0) best = Math.min(best, d); } return best; },
    path(j, a) { // 0..0.3 out of the oven onto the counter, 0.3..0.62 up to the sill, 0.62..0.86 into the window
      const o = [IN.oven[0] - 10, IN.oven[1] - 40], c1 = [700 - (j % 3) * 20, IN.counter - 24], s1 = [430, IN.win.y + IN.win.h + 30], w1 = [IN.win.x + IN.win.w - 40, IN.win.y + IN.win.h - 60];
      const hop = (p0, p1, k, h) => [lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k) - Math.sin(k * PI) * h];
      if (a < 0.3) { const k = a / 0.3; const p = hop(o, c1, E.out(k), 160); return [p[0], p[1], lerp(0.12, 0.42, E.out(k)), k > 0.9 ? 0.2 : -0.1]; }
      if (a < 0.62) { const k = (a - 0.3) / 0.32; const p = hop(c1, s1, k, 260); return [p[0], p[1], lerp(0.42, 0.3, k), k < 0.12 ? 0.2 * (1 - k / 0.12) : -0.08]; }
      const k = (a - 0.62) / 0.24; const p = hop(s1, w1, k, 60); return [p[0], p[1], lerp(0.3, 0.16, k), 0];
    },
    spot(j) { const Wn = IN.win; const k = (j * 0.37) % 1; return [Wn.x + 30 + k * (Wn.w - 60), Wn.y + Wn.h - 76 - (j % 3) * 22, 0.12 - (j % 3) * 0.025]; },
  };

  // ================================================================ 1 edmonton
  const tRC = ws('rcmp', 1), tOff = ws('officer', 1), tJim = ws('jim', 1), tTre = ws('treliving', 1), tHad = ws('had', 1), tFirst1 = ws('first', 1), tPiz1 = ws('pizza', 1), tBos1 = ws('boston', 1), tPz1 = ws('pizza', 1, 1), tEd = ws('edmonton', 1), tOpen1 = ws('open', 1), tSince = ws('since', 1), t64 = ws('1964', 1);
  const S0 = ST.shop0, DO0 = S0.door; const DOORC0 = [DO0.x + DO0.w / 2, DO0.y + DO0.h];
  const MS1 = 0.52; const F1 = F({}); const FX1 = new Tracks({ x: -160, y: 1240, out: 0 });
  {
    const f = F1; f.set(-1, { cam: 0, lookX: 400, lookY: -600, sm: 0.6, mo: 0.2, lx: -150, ly: -430, rx: 150, ry: -430 });
    FX1.to(B(1), Math.max(0.4, tOff - B(1) - 0.1), { x: 380 }, 'out');
    f.to(tOff - 0.12, 0.14, { cam: 1, rHead: 1, rox: 50, roy: -100, rp: 'flat', rf: 1, ra: -2.6, ts: 1.08, sm: 0.9, teeth: 1, lean: -0.05, brL: 6, brR: 6 }, 'back');
    f.to(tOff + 0.5, 0.18, { rHead: 0, rx: 150, ry: -430, rp: 'open', rf: 0, ts: 1, lean: 0 });
    f.to(tJim - 0.06, 0.14, { lookX: -300, lookY: -900, cam: 0, sm: 1, teeth: 1, rx: 140, ry: -560, rp: 'thumb', rf: 1, ra: -1.4 }, 'back').to(tTre + 0.4, 0.2, { rp: 'open', rf: 0, rx: 150, ry: -430, teeth: 0 });
    // "had": the smell reaches him; "first": it hooks his nose and he floats
    f.to(tHad - 0.05, 0.12, { cam: 0, lookX: 900, lookY: -700, pop: 1.25, mo: 0.4, sm: 0.5, brL: 12, brR: 12 });
    f.to(tFirst1 - 0.08, 0.14, { eo: 0.05, sm: 1, mo: 0, lean: 0.35, lx: -200, ly: -360, rx: 60, ry: -360, flx: -120, fly: -30, frx: -30, fry: -60, fla: -0.6, fra: -0.3, pop: 1 });
    FX1.to(tFirst1 - 0.02, Math.max(0.2, tPiz1 - tFirst1), { x: DOORC0[0], y: 1180 }, 'in');
    FX1.set(tPiz1, { out: 1 });
    // "open": out of the door, patting his belly
    FX1.set(tOpen1 - 0.05, { out: 0, x: DOORC0[0] + 20, y: 1240 }).to(tOpen1 + 0.1, 0.4, { x: 400 }, 'out');
    f.set(tOpen1 - 0.05, { eo: 1, lean: 0, flx: -70, fly: 0, frx: 70, fry: 0, fla: 0, fra: 0, cam: 1, sm: 1, teeth: 1, mo: 0.3, lHead: 0, ts: 1.04, lx: -90, ly: -520, rx: 90, ry: -520, lp: 'flat', rp: 'flat' });
    f.blink(tSince + 0.1).to(t64 + 0.4, 0.2, { tongue: 1, msk: 0.6, mo: 0.2 });
  }
  DRAW.edmonton = (X) => {
    const { tc, t, ph, pz } = X; const dSlam = tc - tPiz1;
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 3) * 4, cy: 900, z: 1.0 + 0.04 * smooth((t - B(1)) / 7) + (dSlam > 0 && dSlam < 0.3 ? 0.015 * Math.sin(dSlam * 60) : 0) }),
      bg: (c) => {
        blitStrip(c, L.strip, 900, 1);
        // chimney smoke, and hearts out of the chimney after the slam
        for (let k = 0; k < 5; k++) { const a = ((tc * 0.35 + k / 5) % 1); c.save(); c.globalAlpha = 1 - a; cloud(c, S0.x + 435 + Math.sin(a * 5 + k) * 20 + a * 60, S0.y - S0.h - 160 - a * 340, 22 + a * 40, 60 + k, P.snow, 7); c.restore(); }
        if (dSlam > 0) for (let k = 0; k < 6; k++) { const a = (dSlam - k * 0.12) / 1.2; if (a > 0 && a < 1) heart(c, S0.x + 435 + Math.sin(a * 7 + k) * 40, S0.y - S0.h - 160 - a * 360, 26 * Math.sin(a * PI) + 6); }
        // the door (closed; open while he floats in; slams on "pizza"; opens again on "open")
        const open = tc > tFirst1 - 0.1 && tc < tPiz1 ? 1 : tc > tOpen1 - 0.12 && tc < tOpen1 + 0.5 ? 1 : 0;
        if (open) { c.fillStyle = P.ochre; c.fillRect(DO0.x, DO0.y, DO0.w, DO0.h); shape(poly([[DO0.x, DO0.y], [DO0.x + 26, DO0.y + 10], [DO0.x + 26, DO0.y + DO0.h - 8], [DO0.x, DO0.y + DO0.h]], true, 0.4), P.basilD); }
        // the smell: a ribbon curling out of the door that becomes a beckoning finger
        const dS = tc - tHad + 0.1; if (dS > 0 && tc < tPiz1 + 0.05) { const k = E.out(clamp(dS / 0.4)); const fx = FX1.val('x', tc), pts = []; const head = [lerp(DOORC0[0], fx + 60, k), lerp(DO0.y + 120, 1240 - MS1 * 846 + 26, k)];
          for (let i = 0; i <= 12; i++) { const v = i / 12; pts.push([lerp(DOORC0[0] - 20, head[0], v), lerp(DO0.y + 130, head[1], v) + Math.sin(v * 9 - tc * 8) * 26 * (1 - v * 0.5)]); }
          c.save(); c.globalAlpha = 0.85; const pth = new Path2D(); pts.forEach(([x, y], i) => (i ? pth.lineTo(x, y) : pth.moveTo(x, y))); line(pth, 30, 'rgba(26,20,16,0.6)'); line(pth, 22, P.mozz); c.restore();
          glove(head[0], head[1], PI + 0.2, tc > tFirst1 - 0.08 ? 'point' : 'open', 1, 0.5); }
        // window glow
        c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = `rgba(255,214,140,${0.18 + 0.06 * Math.sin(t * 3)})`; c.fillRect(S0.x + 250, S0.y - 320, 220, 210); c.restore();
        shadowAt(c, FX1.val('x', tc), 1244, 80, FX1.val('out', tc) ? 0 : 0.28); shadowAt(c, 760, 1304, 160, 0.3);
      },
      cel: (c) => {
        // passers-by in toques behind him
        for (let j = 0; j < 3; j++) { const a = ((tc - B(1)) * 0.11 + j * 0.37) % 1.3; const x = 1200 - a * 1400; walker(c, x, 1200, 0.42, j + 2, tc * 10 + j, { dir: -1, joy: 0.8, look: [-0.6, 0] }); }
        // the signpost: "Jim Treliving" board drops on its name; it flips to "Edmonton" with "since 1964." under it
        // the signpost springs up out of the snow on "Edmonton"
        const spr = E.back(clamp((tc - tEd + 0.14) / 0.24)); if (spr > 0) { c.save(); c.translate(245, 1250); c.scale(1, spr); c.translate(-245, -1250);
          signpost(c, 245, 1250, 300, 280, 104, { dir: 1, sw: wob(tc - tEd - 0.1, 0.06, 12, 4) }, (cx) => { landWord(cx, 'Edmonton', -6, 22, fitFont(cx, 'Edmonton', 700, 'Oswald', 64, 232), P.basilD, tc - tEd + 0.03, { shadow: false }); }); c.restore(); if (tc - tEd < 0.3) for (let k = 0; k < 3; k++) puff(c, 205 + k * 40, 1250, (tc - tEd + 0.1) / 0.35, 1.2); }
        if (tc > tSince - 0.2) { const d = tc - tSince + 0.2; const k = E.back(clamp(d / 0.3)); c.save(); c.translate(245, 1080); c.rotate(wob(d - 0.3, 0.12, 9, 3)); c.scale(1, k); line(seg(-60, -10, -60, 20), S.ink * 0.8, INK); line(seg(60, -10, 60, 20), S.ink * 0.8, INK); shape(rrect(-120, 20, 240, 86, 10), P.tomato);
          landWord(c, 'since', -52, 78, OS(40, 500), P.cream, tc - tSince + 0.03, { shadow: false }); landWord(c, '1964.', 50, 82, OS(52), P.mozz, tc - t64 + 0.03, { shadow: false, stroke: INK, sw: 5 }); c.restore(); }
        // the Mountie (inside the shop between "pizza" and "open")
        if (!FX1.val('out', tc)) { const f = F1.at(tc); const x = FX1.val('x', tc), y = FX1.val('y', tc); const walking = tc < tOff - 0.1 || (tc > tOpen1 && tc < tOpen1 + 0.5);
          if (walking) walkPose(f, (tc - B(1)) * 1.9, 1, 70);
          const sc2 = tc > tFirst1 - 0.02 && tc < tPiz1 ? lerp(MS1, 0.4, k01(tc, tFirst1, tPiz1 - tFirst1)) : MS1;
          drawActor(c, MOUNTIE, f, ph, x, y - (tc > tFirst1 - 0.08 && tc < tPiz1 ? 60 + Math.sin(tc * 6) * 10 : 0), sc2, [walking ? -8 : 0, 0]); }
        // the jalopy parked at the curb, dozing (it carries him off in the next beat)
        jalopy(c, 760, 1300, 0.8, { dir: 1, t: 0, sq: 0.03 * pz, f: { eo: tc > tPiz1 && tc < tPiz1 + 0.6 ? 1 : 0.05, sm: 0.6, pop: tc > tPiz1 && tc < tPiz1 + 0.6 ? 1.3 : 1 } });
        if (dSlam > 0 && dSlam < 0.3) { impact(c, DOORC0[0], DO0.y + 40, dSlam / 0.25, 1.6); takeLines(c, DOORC0[0], DO0.y + 120, 200, dSlam / 0.3, 9); }
        // the name board drops on "RCMP officer" / "Jim Treliving"
        if (tc < tEd + 0.2) { const up = tc > tEd - 0.15 ? E.in(clamp((tc - tEd + 0.15) / 0.3)) : 0; c.save(); c.translate(0, -up * 800);
          hangBoard(c, 330, 420, 380, 150, tRC - 0.08, tc, (cx) => { landWord(cx, 'RCMP', -84, -12, OS(44, 500), P.redD, tc - tRC + 0.03, { shadow: false }); landWord(cx, 'officer', 74, -12, OS(44, 500), INK, tc - tOff + 0.03, { shadow: false }); const nm = layoutLine(cx, [W3('Jim', tJim, OS(62), P.red), W3('Treliving', tTre, OS(62), P.red)], 50, 0, 16, 330); drawWords(cx, nm, tc); });
          c.restore(); }
      },
      post: (c) => {
        // the shop board: "Boston" "Pizza" in bulbs that chase once it is lit
        const on = tc > tBos1 - 0.06; for (let k = 0; k < 18; k++) { const bx = S0.sign.x - 200 + k * 400 / 17; const lit = on && (Math.floor(tc * 10) + k) % 3 !== 0; for (const by of [S0.sign.y - 52, S0.sign.y + 52]) { c.fillStyle = lit ? P.mozz : P.wheatD; c.beginPath(); c.arc(bx, by, 6, 0, TAU); c.fill(); } }
        landWord(c, 'Boston', S0.sign.x - 92, S0.sign.y + 28, BG(78), P.red, tc - tBos1 + 0.03, { stroke: INK, sw: 6 }); landWord(c, 'Pizza', S0.sign.x + 112, S0.sign.y + 28, BG(78), P.tomato, tc - tPz1 + 0.03, { stroke: INK, sw: 6 });
        snow(c, -100, -100, 1300, 2000, tc, 110, 11, 1.1);
      },
    };
  };

  // ================================================================ 2 road: hat on the peg, the apron, the jalopy, the climb
  const tLeft = ws('left', 2), tForce = ws('force', 2), tAnd2 = ws('and', 2), tIn2 = ws('in', 2), t68 = ws('1968', 2), tOpened = ws('opened', 2), tBos2 = ws('boston', 2), tPz2 = ws('pizza', 2), tFran = ws('franchise', 2), tPen = ws('penticton', 2), tB = ws('b', 2), tC = ws('c', 2);
  const CR1 = [tIn2 - 0.04, t68 - 0.02], CR2 = [tOpened - 0.3, tOpened - 0.02];
  const CAM2 = [{ cx: 440, cy: 1000, z: 1.18 }, { cx: 560, cy: -880, z: 1.0 }, { cx: 540, cy: -2930, z: 1.0 }];
  const F2 = F({ hat: 1 });
  {
    const f = F2; f.set(-1, { cam: 0, lookX: -300, lookY: -700, sm: 0.6, lx: -150, ly: -430, rx: 150, ry: -430 });
    // "left": he lifts the hat off (left hand) and hangs it on the peg
    f.to(tLeft - 0.14, 0.12, { lHead: 1, lox: -60, loy: -100, lp: 'grip', lf: 1, la: -1.4, sm: 0.3, baL: 0.5, baR: 0.5 }, 'out').set(tLeft - 0.02, { hat: 0, hatHand: 1 });
    f.to(tLeft + 0.02, 0.18, { lHead: 0, lx: -330, ly: -560, lf: 0 }, 'back').set(tLeft + 0.22, { hatHand: 0 }).to(tLeft + 0.24, 0.16, { lx: -150, ly: -430, lp: 'open' });
    // "force,": the apron wraps him in a spin
    f.set(tForce + 0.1, { chef: 1 }).to(tForce - 0.05, 0.1, { ts: 0.9, pop: 1.4, mo: 0.7 }, 'out').to(tForce + 0.2, 0.2, { ts: 1, pop: 1, mo: 0.3, sm: 1, teeth: 1, cam: 1, baL: 0, baR: 0 });
    // "and": the hop into the jalopy
    f.to(tAnd2 - 0.1, 0.1, { ts: 0.86, hy: 10 }, 'in').to(tAnd2, 0.12, { ts: 1.1, hy: 0, lx: -220, ly: -900, rx: 220, ry: -900 }, 'out');
    // in Penticton: he hops out on "opened", gestures to the shop, tosses dough from "Penticton,"
    f.set(tOpened, { ts: 1, lx: -150, ly: -430, rx: 150, ry: -430, cam: 1, sm: 1, teeth: 1, mo: 0.4 });
    f.to(tBos2 - 0.1, 0.16, { cam: 0, lookX: 300, lookY: -1100, rx: 200, ry: -820, rp: 'open', rf: 1, ra: -1.0, lean: -0.05 }, 'back');
    f.to(tPen - 0.1, 0.16, { cam: 1, rx: 60, ry: -1000, lx: -60, ly: -1000, rp: 'flat', lp: 'flat', rf: 1, ra: -PI / 2, lf: 1, la: -PI / 2, lean: 0, sm: 1, mo: 0.5 });
  }
  const R1 = ST.road1, R2 = ST.road2, M2X = 260;
  const PENSIGN = (cx) => { const tc = PENSIGN.tc; landWord(cx, 'Penticton,', 0, -6, fitFont(cx, 'Penticton,', 700, 'Oswald', 60, 224), P.basilD, tc - tPen + 0.03, { shadow: false }); landWord(cx, 'B', -26, 56, OS(56), P.redD, tc - tB + 0.03, { shadow: false }); landWord(cx, 'C.', 30, 56, OS(56), P.redD, tc - tC + 0.03, { shadow: false }); };
  DRAW.road = (X) => {
    const { tc, t, ph, pz } = X; PENSIGN.tc = tc;
    const k1 = E.io(k01(tc, CR1[0], CR1[1] - CR1[0])), k2 = E.io(k01(tc, CR2[0], CR2[1] - CR2[0]));
    const cam0 = tc < CR2[0] ? { cx: lerp(CAM2[0].cx, CAM2[1].cx, k1), cy: lerp(CAM2[0].cy, CAM2[1].cy, k1), z: lerp(CAM2[0].z, CAM2[1].z, k1) } : { cx: lerp(CAM2[1].cx, CAM2[2].cx, k2), cy: lerp(CAM2[1].cy - 220, CAM2[2].cy, k2), z: 1 };
    if (tc > CR1[1] && tc < CR2[0]) cam0.cy = CAM2[1].cy - 220 * E.io(k01(tc, CR1[1], CR2[0] - CR1[1]));
    const craning = (tc > CR1[0] && tc < CR1[1]) || (tc > CR2[0] && tc < CR2[1]);
    // the jalopy: parked, then off on "1968"; up the switchbacks between the cranes; arrives at the shop on "opened"
    let car = null;
    if (tc < CR1[0] + 0.1) { const d = tc - CR1[0] + 0.08; car = { x: 760 + (d > 0 ? E.in(clamp(d / 0.2)) * 500 : 0), y: 1300, a: 0, s: 0.8, rev: tc > tAnd2 + 0.1 }; }
    else if (tc < CR2[1]) { const a = k01(tc, CR1[1] - 0.12, CR2[1] - CR1[1] + 0.1); const pts = R1.concat(R2.slice(1)); const [x, y, h] = along(pts, E.io(a)); car = { x, y: y + 30, a: 0, s: 0.7, dir: Math.cos(h) < 0 ? -1 : 1, up: 1 }; }
    else { const d = tc - CR2[1]; car = { x: lerp(620, 700, E.out(clamp(d / 0.4))), y: -2690, a: 0, s: 0.7, park: 1, d }; }
    return {
      cam: () => ({ cx: cam0.cx + n1(t * 0.4, 5) * 4, cy: cam0.cy, z: cam0.z }),
      bg: (c) => {
        blitStrip(c, L.strip, cam0.cy, cam0.z);
        snow(c, -100, 0, 1300, 1900, tc, 80, 21, 1);
        // Penticton: the sun, a sailboat on the lake, the shutters
        sun(c, 880, -3640, 64, { t: tc, f: { eo: 1, sm: 1, lk: [-0.6, 0.6] } });
        local(c, 980 - ((tc * 12) % 200), -2930, Math.sin(tc * 2) * 0.05, 0.6, () => { shape(poly([[-60, 0], [60, 0], [44, 22], [-44, 22]], true, 0.4), P.woodD); shape(poly([[0, -6], [0, -120], [52, -6]], true, 0.4), WHITE); });
        const S2 = ST.shop2; const sh = E.back(k01(tc, tOpened - 0.04, 0.2));
        for (const wx of [S2.x + 40, S2.x + S2.w - 150]) { if (sh > 0) { c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = `rgba(255,214,140,${0.5 * clamp(sh)})`; c.fillRect(wx, S2.y - 300, 110, 140); c.restore(); }
          for (const sd of [0, 1]) { const ang = sh * 1.2; const hx = wx + sd * 110; const w = 55 * Math.cos(ang); const p = poly([[hx, S2.y - 302], [hx + (sd ? w : -w) * -1, S2.y - 296], [hx + (sd ? w : -w) * -1, S2.y - 166], [hx, S2.y - 160]], true, 0.4); shape(p, P.basil); } }
        if (tc > tOpened - 0.05) for (let k = 0; k < 3; k++) sparkle(c, [380, 760, 560][k], [-3300, -3280, -3450][k], 30, (tc - tOpened - k * 0.12) / 0.5);
        if (car && car.park) shadowAt(c, car.x, car.y + 4, 150, 0.3);
      },
      cel: (c) => {
        // Edmonton: the signpost with the hat on its peg
        if (cam0.cy > -400) {
          signpost(c, 245, 1250, 300, 280, 104, { dir: 1 }, (cx) => { landWord(cx, 'Edmonton', -6, 22, fitFont(cx, 'Edmonton', 700, 'Oswald', 64, 232), P.basilD, 9, { shadow: false }); });
          const hung = tc > tLeft + 0.2; if (hung) campaign(c, ST.shop0.peg[0] + 18, ST.shop0.peg[1] + 30 + wob(tc - tLeft - 0.2, 10, 14, 4), 0.25 + wob(tc - tLeft - 0.2, 0.2, 12, 4), 0.55);
          line(seg(245, ST.shop0.peg[1] + 26, 285, ST.shop0.peg[1] + 18), S.ink * 1.6, P.woodD);
          c.save(); c.translate(245, 1080); line(seg(-60, -10, -60, 20), S.ink * 0.8, INK); line(seg(60, -10, 60, 20), S.ink * 0.8, INK); shape(rrect(-120, 20, 240, 86, 10), P.tomato); landWord(c, 'since', -52, 78, OS(40, 500), P.cream, 9, { shadow: false }); landWord(c, '1964.', 50, 82, OS(52), P.mozz, 9, { shadow: false, stroke: INK, sw: 5 }); c.restore();
        }
        // the apron flies out of the door and wraps him on "force,"
        const fa = tc - tForce + 0.25; if (fa > 0 && fa < 0.4) { const k = E.in(fa / 0.35); const x = lerp(ST.shop0.door.x + 60, 470, k), y = lerp(1000, 1000, k) - Math.sin(k * PI) * 160; local(c, x, y, fa * 14, 0.6, () => { shape(spline([[-60, -80], [60, -80], [70, 60], [0, 90], [-70, 60]]), P.cream); line(qcurve(-60, -80, -120, -110, -150, -70), S.ink * 1.2, P.red); line(qcurve(60, -80, 120, -110, 150, -70), S.ink * 1.2, P.red); }); speedLines(c, x + 120, y, x + 260, y - 20, 4, 60, Math.floor(tc * 15)); }
        if (fa > 0.3 && fa < 0.7) { for (let k = 0; k < 4; k++) puff(c, 470 + (k - 1.5) * 60, 960 + (k % 2) * 50, (fa - 0.3 - k * 0.04) / 0.35, 1.4); }
        // the Mountie: on the sidewalk, a hop into the car, then driving; out at the Penticton shop
        const f = F2.at(tc);
        if (tc < tAnd2) { const r = drawActor(c, MOUNTIE, f, ph, 470, 1240, 0.52); if (f.hatHand > 0.5) campaign(c, r.handL[0] - 10, r.handL[1] - 24, -0.4, 0.46); if (fa > 0.25 && fa < 0.55) { for (let k = 0; k < 6; k++) { const a = fa * 20 + k; line(qcurve(470 + Math.cos(a) * 100, 960 + Math.sin(a) * 36, 470, 940, 470 - Math.cos(a) * 100, 920 - Math.sin(a) * 36), S.ink * 0.8); } } }
        else if (tc < tAnd2 + 0.3) { const k = E.io((tc - tAnd2) / 0.3); drawActor(c, MOUNTIE, f, ph, lerp(470, car.x - 30, k), lerp(1240, 1180, k) - Math.sin(k * PI) * 160, 0.52); }
        if (car) {
          const drv = (cx) => { const sD = car.s * 0.5, dir = car.dir || 1; const p = { ...POSE0, chef: 1, hat: 0, cam: 1, sm: 1, teeth: 1, mo: 0.4, lx: 160 * dir, ly: -560, rx: 240 * dir, ry: -600, lp: 'grip', rp: 'grip', ts: 1, pop: craning ? 1.4 : 1, lean: 0.08 * dir }; drawActor(cx, MOUNTIE, p, ph, car.x - 70 * dir * car.s, car.y - 100 * car.s + 560 * sD, sD); };
          if (!car.park || car.d < 0.05) { if (tc > tAnd2 + 0.25 || car.up) { c.save(); c.beginPath(); c.rect(car.x - 400, car.y - 2000, 800, 2000 - 90 * car.s); c.clip(); drv(c); c.restore(); } const sp = craning || car.up ? tc * 3 : 0; const shake = car.rev ? Math.sin(tc * 60) * 3 : 0; jalopy(c, car.x + shake, car.y, car.s, { dir: car.dir || 1, t: tc * (car.up ? 3 : 1), bounce: car.up ? Math.abs(Math.sin(tc * 14)) * 10 : 0, sq: 0.04 * pz, f: { eo: 1, sm: 1, mo: car.up ? 0.4 : 0.1, pop: craning ? 1.4 : 1, lk: [0.8, 0] } }); if (car.up || craning) speedLines(c, car.x - 260 * (car.dir || 1), car.y - 60, car.x - 120 * (car.dir || 1), car.y - 60, 5, 120, Math.floor(tc * 15)); if (car.rev) for (let k = 0; k < 3; k++) puff(c, car.x - 210, car.y - 40, ((tc * 3 + k / 3) % 1), 1); }
          else { signpost(c, 720, -2700, 320, 260, 150, { dir: 1, sw: wob(tc - tPen, 0.05, 12, 4) }, PENSIGN); jalopy(c, car.x, car.y, car.s, { dir: -1, t: 0, sq: car.d < 0.3 ? 0.2 * Math.sin(car.d / 0.3 * PI) : 0.03 * pz, f: { eo: 1, sm: 1, mo: 0.1, lk: [0.6, 0] } }); const k = E.out(clamp(car.d / 0.35)); const fp = { ...f }; drawActor(c, MOUNTIE, fp, ph, lerp(car.x - 20, M2X, k), -2722 - Math.sin(k * PI) * 140, 0.44); }
        }
        // the 1968 milepost in the Rockies
        signpost(c, 470, -720, 260, 220, 110, { dir: 0, sw: wob(tc - t68, 0.05, 12, 4) }, (cx) => { landWord(cx, '1968', 0, 32, OS(86), P.redD, tc - t68 + 0.03, { shadow: false }); });
        // dough tossed overhead from "Penticton,"
        if (tc > tPen - 0.1) { const d = tc - tPen + 0.1; const yy = -2722 - 0.44 * 1000 - Math.abs(Math.sin(d * 4.2)) * 160; local(c, M2X, yy, d * 9, 0.75, () => { c.scale(1, 0.4 + 0.3 * Math.abs(Math.cos(d * 9))); shape(ell(0, 0, 90, 90), P.mozz); line(ell(0, 0, 70, 70), S.ink * 0.5, P.crust); }); }
        // live apple trees in front of the orchard, bouncing on the pulse
        for (const [x, y, s, n] of [[110, -2600, 0.9, 1], [930, -2580, 1.0, 2]]) appleTree(c, x, y, s, { sq: 0.05 * pulse(ph + n * 0.2), seed: n, f: tc > tFran ? { eo: 1, sm: 1, mo: 0.3 } : { eo: 1, sm: 0.6 } });
      },
      post: (c) => {
        const S2 = ST.shop2;
        landWord(c, 'Boston', S2.sign.x - 92, S2.sign.y + 26, BG(74), P.red, tc - tBos2 + 0.03, { stroke: INK, sw: 6 }); landWord(c, 'Pizza', S2.sign.x + 108, S2.sign.y + 26, BG(74), P.tomato, tc - tPz2 + 0.03, { stroke: INK, sw: 6 });
        // "franchise": a string of pennants pops across the front
        if (tc > tFran - 0.06) { const k = E.back(k01(tc, tFran - 0.06, 0.25)); for (let j = 0; j < 9; j++) { const x = S2.x - 10 + j * 62, y = S2.y - S2.h + 150 + Math.sin(j / 8 * PI) * 30; local(c, x, y, Math.sin(tc * 4 + j) * 0.12, k, () => shape(poly([[-20, 0], [20, 0], [0, 40]], true, 0.4), [P.tomato, P.mozz, P.basil][j % 3])); } line(qcurve(S2.x - 10, S2.y - S2.h + 150, S2.x + S2.w / 2, S2.y - S2.h + 200 * k, S2.x + S2.w + 10, S2.y - S2.h + 150), S.ink * 0.6); }
        if (craning) { c.save(); c.globalAlpha = 0.5; for (let k = 0; k < 8; k++) cloud(c, -60 + k * 170 + Math.sin(k) * 40, cam0.cy - 400 + ((k * 260 + tc * 3000) % 1400), 90, 80 + k, WHITE, 8); c.restore(); }
      },
    };
  };

  // ================================================================ 3 partners
  const tThere = ws('there', 3), tMet = ws('met', 3), tAcc = ws('accountant', 3), tGeo = ws('george', 3), tMel = ws('melville', 3), tThey3 = ws('they', 3), tBec = ws('became', 3), tPart = ws('partners', 3);
  const F3 = F({ chef: 1, hat: 0 }); const G3 = new Tracks({ ...POSE0, x: 0 }); const GX3 = new Tracks({ x: 1180 });
  {
    const f = F3; f.set(-1, { chef: 1, hat: 0, cam: 0, lookX: 900, lookY: -800, sm: 0.8, mo: 0.2, lx: -150, ly: -430, rx: 150, ry: -430 });
    f.to(tMet - 0.1, 0.14, { pop: 1.2, sm: 1, teeth: 1, mo: 0.4, rx: 180, ry: -760, rp: 'open', rf: 1, ra: -1.1 }, 'back').to(tAcc + 0.2, 0.2, { pop: 1, rx: 150, ry: -430, rf: 0 });
    f.to(tGeo - 0.05, 0.12, { cam: 1, lookX: 0, lookY: 0 }).blink(tMel + 0.2);
    f.to(tBec - 0.12, 0.14, { cam: 0, rx: 300, ry: -520, rp: 'grip', rf: 1, ra: 0, lean: 0.06, sm: 1, teeth: 1, mo: 0.4 }, 'out');
    f.to(tPart - 0.05, 0.12, { cam: 1, lx: -220, ly: -900, lp: 'open', ts: 1.08 }, 'back');
    const g = G3; g.set(-1, { hat: 1, cam: 0, lookX: -400, lookY: -800, sm: 0.6, mo: 0.1, lx: -130, ly: -330, rx: 130, ry: -330, ledger: 1, lp: 'grip' });
    GX3.to(B(3), Math.max(0.3, tMet - B(3)), { x: 640 }, 'out');
    g.to(tAcc - 0.08, 0.14, { cam: 1, ledger: 2, lx: -170, ly: -520, rx: 170, ry: -520, lp: 'grip', rp: 'grip', sm: 0.9, teeth: 1, mo: 0.4, ts: 1.06 }, 'back');
    g.to(tGeo - 0.06, 0.14, { ledger: 1, lx: -130, ly: -330, rx: 150, ry: -330, rp: 'open', lookX: 0, lookY: 0, sm: 1, mo: 0.2 });
    g.to(tBec - 0.12, 0.14, { cam: 0, lx: -230, ly: -500, lp: 'grip', lf: 1, la: PI, lookX: -500, lookY: -800, sm: 1, teeth: 1 }, 'out');
    g.to(tPart - 0.05, 0.12, { cam: 1, rx: 220, ry: -900, rp: 'open', ts: 1.08 }, 'back');
  }
  const MX3 = 360, Y3 = -2722, S3 = 0.52;
  DRAW.partners = (X) => {
    const { tc, t, ph, pz } = X; const dP = tc - tPart;
    const hopP = dP > 0.15 ? Math.abs(Math.sin((dP - 0.15) * 6)) * 40 * Math.exp(-(dP - 0.15) * 0.8) : 0;
    return {
      cam: () => ({ cx: 560 + n1(t * 0.4, 6) * 4, cy: -2940 + 10 * smooth((t - B(3)) / 4), z: 1.25 + 0.03 * smooth((t - B(3)) / 4) }),
      bg: (c) => {
        blitStrip(c, L.strip, -2940, 1.25);
        sun(c, 880, -3640, 64, { t: tc, f: { eo: 1, sm: 1, lk: [-0.6, 0.6] } });
        const S2 = ST.shop2; for (const wx of [S2.x + 40, S2.x + S2.w - 150]) { c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = 'rgba(255,214,140,0.5)'; c.fillRect(wx, S2.y - 300, 110, 140); c.restore(); }
        shadowAt(c, MX3, Y3 + 4, 80, 0.28); shadowAt(c, GX3.val('x', tc), Y3 + 4, 80, 0.28);
      },
      cel: (c) => {
        const f = F3.at(tc); const g = G3.at(tc); const gx = GX3.val('x', tc);
        if (tc < tMet) walkPose(g, (tc - B(3)) * 2, 1, 60);
        const rm = drawActor(c, MOUNTIE, f, ph, MX3, Y3 - hopP, S3);
        const rg2 = drawActor(c, ACCT, g, ph, gx, Y3 - hopP, S3);
        // the ledger: under his arm, then open on "accountant,"
        if (g.ledger > 1.5) book(c, (rg2.hand[0] + rg2.handL[0]) / 2, (rg2.hand[1] + rg2.handL[1]) / 2 - 10, 0.56, 0, 1); else if (tc < tBec - 0.1) book(c, rg2.handL[0] + 10, rg2.handL[1] - 10, 0.5, -0.3, 0);
        if (g.ledger > 1.5) { const d = tc - tAcc; if (d > 0) for (let k = 0; k < 3; k++) sparkle(c, gx - 60 + k * 60, Y3 - 500, 22, (d - k * 0.1) / 0.45); }
        // the handshake, then a bow on "partners."
        const dB = tc - tBec; if (dB > 0 && dB < 0.6) { const mx = (rm.hand[0] + rg2.handL[0]) / 2, my = (rm.hand[1] + rg2.handL[1]) / 2; for (let k = 0; k < 2; k++) line(qcurve(mx - 40, my - 30 - k * 16, mx, my - 50 - k * 16, mx + 40, my - 30 - k * 16), S.ink * 0.8); }
        if (dP > -0.02) { const mx = MX3 + S3 * 300, my = Y3 - S3 * 520; const k = E.back(clamp((dP + 0.02) / 0.2)); local(c, mx + 10, my - hopP, Math.sin(tc * 5) * 0.08, k * 0.9, () => { shape(spline([[0, 0], [-80, -50], [-90, 30]]), P.red); shape(spline([[0, 0], [80, -50], [90, 30]]), P.red); shape(poly([[-6, 4], [-40, 90], [-14, 80]], true, 0.4), P.red); shape(poly([[6, 4], [40, 90], [14, 80]], true, 0.4), P.red); shape(ell(0, 0, 20, 18), P.redD); }); if (dP < 0.3) impact(c, mx, my - 30, dP / 0.25, 1.2); for (let k = 0; k < 4; k++) sparkle(c, [300, 820, 360, 780][k], [-3240, -3200, -2980, -2960][k], 30, (dP - 0.1 - k * 0.1) / 0.5); }
        for (const [x, y, s, n] of [[110, -2600, 0.9, 1], [930, -2580, 1.0, 2]]) appleTree(c, x, y, s, { sq: 0.05 * pulse(ph + n * 0.2), seed: n, f: { eo: 1, sm: dP > 0 ? 1 : 0.6, mo: dP > 0 ? 0.4 : 0 } });
        // "George Melville" drops on its words
        hangBoard(c, 610, -3400, 400, 120, tGeo - 0.12, tc, (cx) => { const nm = layoutLine(cx, [W3('George', tGeo, OS(60), P.basilD), W3('Melville.', tMel, OS(60), P.basilD)], 22, 0, 16, 350); drawWords(cx, nm, tc); });
      },
      post: (c) => { const S2 = ST.shop2; landWord(c, 'Boston', S2.sign.x - 92, S2.sign.y + 26, BG(74), P.red, 9, { stroke: INK, sw: 6 }); landWord(c, 'Pizza', S2.sign.x + 108, S2.sign.y + 26, BG(74), P.tomato, 9, { stroke: INK, sw: 6 }); },
    };
  };

  // ================================================================ 4 tower: the lift up the head office, the wheel on the roof
  const t83 = ws('1983', 4), tBought = ws('bought', 4), tInto = ws('into', 4), tParent = ws('parent', 4), tComp = ws('company', 4), tLater = ws('later', 4), tTook = ws('took', 4), tCtrl = ws('control', 4);
  const LIFT = [tInto - 0.05, tParent - 0.04], LIFT2 = [tLater - 0.25, tTook - 0.12];
  const camY4 = (tc) => { let y = 920; y = lerp(y, TW.face + 120, E.io(k01(tc, LIFT[0], LIFT[1] - LIFT[0]))); y = lerp(y, TW.roof - 80, E.io(k01(tc, LIFT2[0], LIFT2[1] - LIFT2[0]))); return y; };
  const cageY4 = (tc) => { const base = TW.base - 4; const top = TW.roof - 2; let y = lerp(base, TW.face + 470, E.io(k01(tc, LIFT[0] - 0.04, LIFT[1] - LIFT[0] + 0.04))); y = lerp(y, top, E.io(k01(tc, LIFT2[0] - 0.04, LIFT2[1] - LIFT2[0] + 0.04))); return y; };
  const P4 = new Tracks({ ax: -120, bx: -240, ay: 0 });
  {
    P4.to(B(4), Math.max(0.3, tBought - B(4) - 0.1), { ax: 200, bx: 290 }, 'out');
    P4.to(tBought - 0.08, 0.2, { ax: TW.rail - 32, bx: TW.rail + 40 }, 'io');
    P4.to(tTook - 0.12, 0.2, { ax: 460, bx: 640 }, 'out');
  }
  DRAW.tower = (X) => {
    const { tc, t, ph, pz } = X; const cy = camY4(tc), cgY = cageY4(tc); const dT = tc - tTook, dC = tc - tCtrl;
    const steer = dC > -0.05 ? Math.sin(clamp((dC + 0.05) / 0.9) * PI) : 0;
    const rising = (tc > LIFT[0] && tc < LIFT[1]) || (tc > LIFT2[0] && tc < LIFT2[1]);
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 8) * 4, cy, z: 1.0, roll: -0.03 * steer }),
      bg: (c) => {
        blit(c, L.tw);
        for (let k = 0; k < 6; k++) { const side = k % 2; const x = side ? 870 + ((k * 70 + tc * 30) % 260) : 40 + ((k * 90 + tc * 30) % 230); cloud(c, x, -2100 + k * 420, 60 + (k % 3) * 14, 90 + k, WHITE, 8); }
        // the face in the top windows: asleep until "parent", wakes and beams; winks on "control."
        const awake = tc > tParent - 0.06; const wk = dC > 0.1 && dC < 0.6;
        local(c, (TW.x0 + TW.x1) / 2, TW.face, 0, 1.2, () => { face(c, 0, 0, 1.2, awake ? { eo: 1, pop: tc < tParent + 0.3 ? 1.4 : 1, sm: 1, mo: tc > tComp && tc < tComp + 0.4 ? 0.6 : 0.2, teeth: 1, brL: 10, brR: 10, wink: wk ? 1 : 0, lk: [-0.5, 0.3] } : { eo: 0.05, sm: 0.4 }, '#fff3da', 0, { mY: 70, mWidth: 90 }); });
        if (awake && tc < tParent + 0.4) impact(c, (TW.x0 + TW.x1) / 2, TW.face - 120, (tc - tParent + 0.06) / 0.25, 1.6);
        // the flag on the roof
        line(seg(TW.x1 - 90, TW.roof, TW.x1 - 90, TW.roof - 300), S.ink * 1.4, P.greyD);
        const fl = new Path2D(); const fx = TW.x1 - 90, fy = TW.roof - 300; fl.moveTo(fx, fy); for (let k = 0; k <= 8; k++) fl.lineTo(fx + k * 18 * (steer > 0.1 ? -1 : 1), fy + Math.sin(tc * 8 + k * 0.8) * 8 + 4); for (let k = 8; k >= 0; k--) fl.lineTo(fx + k * 18 * (steer > 0.1 ? -1 : 1), fy + 70 + Math.sin(tc * 8 + k * 0.8) * 8); fl.closePath(); shape(fl, P.tomato);
        shadowAt(c, P4.val('ax', tc), TW.base + 64, 70, tc < tBought ? 0.28 : 0);
      },
      cel: (c) => {
        // little shops at the base, waving up at the parent
        for (const [x, n] of [[120, 1], [930, 2]]) shop(c, x, TW.base + 60, 0.7, { lit: 1, sq: 0.06 * pulse(ph + n * 0.3), f: { eo: 1, sm: 1, mo: tc > tParent ? 0.4 : 0.1, lk: [n === 1 ? 0.6 : -0.6, -0.8] } });
        // the 1983 milepost
        signpost(c, 680, TW.base + 70, 280, 230, 110, { dir: 0, sw: wob(tc - t83, 0.05, 12, 4) }, (cx) => { landWord(cx, '1983,', 0, 32, OS(84), P.redD, tc - t83 + 0.03, { shadow: false }); });
        // the lift cage (it rises with them)
        const cx0 = TW.rail; const inCage = tc > tBought + 0.08 && tc < tTook - 0.12;
        const gate = E.io(k01(tc, tInto - 0.1, 0.2)) * (1 - E.io(k01(tc, LIFT2[1] - 0.05, 0.2)));
        const sway = rising ? Math.sin(tc * 30) * 3 : 0;
        const drawPair = (y0, sc) => {
          const ax = inCage ? cx0 - 44 : P4.val('ax', tc), bx = inCage ? cx0 + 46 : P4.val('bx', tc);
          const walking = !inCage && (tc < tBought + 0.1 || (tc > tTook - 0.14 && tc < tTook + 0.1));
          const a = { ...POSE0, chef: 1, hat: 0, cam: rising ? 0 : 1, lookX: 0, lookY: -1500, sm: 1, teeth: 1, mo: rising ? 0.6 : 0.3, pop: rising ? 1.4 : 1, lx: -150, ly: -430, rx: 150, ry: -430 };
          const b = { ...POSE0, hat: 1, cam: rising ? 0 : 1, lookX: 0, lookY: -1500, sm: 1, mo: rising ? 0.6 : 0.2, pop: rising ? 1.4 : 1, lx: -130, ly: -330, rx: 130, ry: -330 };
          if (walking) { walkPose(a, tc * 2, 1, 60); walkPose(b, tc * 2 + 0.5, 1, 50); }
          if (tc > tBought - 0.1 && tc < tBought + 0.2) { a.rx = 200; a.ry = -700; a.rp = 'thumb'; }
          if (dT > -0.05) { const wy = TW.roof - 160; const hx = 540; a.rx = (hx - 90 - ax) / sc; a.ry = (wy - y0) / sc; a.rp = 'grip'; b.lx = (hx + 90 - bx) / sc; b.ly = (wy - y0) / sc; b.lp = 'grip'; a.lean = 0.1 * steer; b.lean = 0.1 * steer; a.mo = 0.8 * steer + 0.2; }
          drawActor(c, MOUNTIE, a, ph, ax + sway, y0, sc); drawActor(c, ACCT, b, ph, bx + sway, y0, sc);
        };
        const pairY = inCage ? cgY : tc < tTook - 0.12 ? TW.base + 60 : TW.roof - 2;
        const cage = (fn) => { const y = cgY; local(c, cx0 + sway, y, 0, 1.15, () => { shape(rrect(-120, -10, 240, 20, 4), P.greyD); for (const sx of [-110, 110]) line(seg(sx, 0, sx, -420), S.ink * 1.6, P.greyD); shape(rrect(-120, -440, 240, 26, 6), P.greyD); line(seg(0, -440, 0, -900), S.ink * 0.9, P.greyD); }); if (fn) fn(); local(c, cx0 + sway, y, 0, 1.15, () => { const gw = 220 * gate; for (let k = 0; k <= 8; k++) { const x = -110 + k * 220 / 8 * gate; if (gate > 0.05) line(seg(x, -10, x, -410), S.ink * 0.8, P.brass); } if (gate > 0.05) { line(seg(-110, -200, -110 + gw, -200), S.ink * 0.8, P.brass); } }); };
        if (inCage) cage(() => drawPair(cgY - 12, 0.42)); else { cage(null); drawPair(pairY, 0.42); }
        if (rising) speedLines(c, cx0 - 100, cgY + 200, cx0 - 100, cgY + 500, 5, 200, Math.floor(tc * 15));
        // the wheel on the roof: grabbed on "took", turned on "control."
        wheel(c, 540, TW.roof - 160, 0.62, 0.4 * Math.sin(tc * 1.2) * 0 + steer * 1.6 + wob(dC, 0.3, 10, 3));
        if (dT > 0 && dT < 0.25) impact(c, 540, TW.roof - 260, dT / 0.22, 1.2);
        if (dC > 0) for (let k = 0; k < 4; k++) sparkle(c, [330, 760, 300, 800][k], [TW.roof - 420, TW.roof - 380, TW.roof - 100, TW.roof - 160][k], 30, (dC - 0.1 - k * 0.1) / 0.5);
      },
    };
  };

  // ================================================================ 5 lesson: the billboard, the giant pizza filled one customer at a time
  const tLes = ws('lesson', 5), tThe5 = ws('the', 5), tBig = ws('big', 5), tBrand = ws('brands', 5), tAre = ws('are', 5), tBuilt = ws('built', 5), tOne5 = ws('one', 5), tLoc = ws('local', 5), tCust5 = ws('customer', 5), tAt = ws('at', 5), tA5 = ws('a', 5), tTime = ws('time', 5);
  let LW = null;
  const SLICE5 = (j) => lerp(tBig - 0.2, tTime - 0.05, j / 7); // eight customers, eight slices, the last on "time."
  DRAW.lesson = (X) => {
    const { tc, t, ph, pz } = X;
    let placed = 0; for (let j = 0; j < 8; j++) if (tc > SLICE5(j) + 0.35) placed++;
    const whole = tc > tTime + 0.25;
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 9) * 4, cy: 960, z: 1.0 + 0.03 * smooth((t - B(5)) / 4) }),
      bg: (c) => { blit(c, L.hill); for (let k = 0; k < 3; k++) cloud(c, ((k * 420 + t * 26) % 1500) - 200, 140 + k * 70, 60 + k * 10, 70 + k, rgba(WHITE, 0.9), 8); sun(c, 900, 190, 60, { t: tc, f: { eo: 1, sm: 1, lk: [-0.7, 0.5] } }); shadowAt(c, 480, 1262, 300, 0.25); },
      cel: (c) => {
        drawWords(c, LW, tc);
        // the table and the pie
        local(c, 480, 1262, 0, 1, () => { shape(rrect(-260, -80, 520, 30, 8), P.wood); for (const sx of [-220, 220]) shape(rrect(sx - 10, -50, 20, 60, 4), P.woodD); });
        pizza(c, 480, 1150, 1.1, { gone: 8 - placed, steam: whole ? 1 : 0, t: tc, sq: whole ? 0.12 * bump(tc - tTime - 0.25, 0.3) + 0.03 * pz : 0, f: placed > 0 ? { eo: 1, sm: whole ? 1 : 0.4 + placed * 0.07, mo: whole ? 0.5 : 0.1, teeth: whole ? 1 : 0, pop: whole && tc < tTime + 0.6 ? 1.3 : 1 } : null });
        // the customers: each walks in with one slice, tosses it in, waves, walks off
        for (let j = 0; j < 8; j++) {
          const tb = SLICE5(j); const a = tc - tb; if (a < -0.45 || a > 0.9) continue; const side = j % 2 ? 1 : -1;
          const x = 480 + side * (a < 0 ? lerp(560, 330, E.out(clamp((a + 0.45) / 0.45))) : a < 0.35 ? 330 : lerp(330, 600, E.in(clamp((a - 0.35) / 0.5)))), y = 1330;
          walker(c, x, y, 0.62, j + 7, tc * 11 + j, { dir: -side, joy: 1, mo: 0.3, wave: a > 0.35, look: [-side * 0.6, -0.4] });
          if (a < 0.35) { const k = clamp(a / 0.35); const sa = -PI / 4 + j * TAU / 8; const tx = 480 + Math.cos(sa) * 70, ty = 1150 + Math.sin(sa) * 44; const hx = x - side * 40, hy = 1330 - 0.62 * 260; slice(c, lerp(hx, tx, E.io(k)), lerp(hy, ty, E.io(k)) - Math.sin(k * PI) * 160, 0.6, k * 3 * side, {}); }
          if (a > 0.3 && a < 0.6) puff(c, 480 + Math.cos(-PI / 4 + j * TAU / 8) * 70, 1150, (a - 0.3) / 0.3, 0.9);
        }
        if (whole) for (let k = 0; k < 5; k++) sparkle(c, [300, 660, 250, 710, 480][k], [1080, 1070, 1200, 1210, 1010][k], 30, (tc - tTime - 0.25 - k * 0.1) / 0.5);
      },
    };
  };
  function buildLesson(c) {
    LW = [W3('The', tThe5, FELL(64), P.basilD), W3('lesson:', tLes, FELL(64), P.basilD)]; layoutLine(c, LW, 440, 480, 16, 560);
    LW.push(...layoutLine(c, [W3('big', tBig, OS(118), P.red, { stroke: INK, sw: 6 }), W3('brands', tBrand, OS(118), P.red, { stroke: INK, sw: 6 })], 590, 480, 22, 600));
    LW.push(...layoutLine(c, [W3('are', tAre, OS(80, 500), INK), W3('built', tBuilt, OS(80, 500), INK)], 700, 480, 18, 600));
    LW.push(...layoutLine(c, [W3('one', tOne5, OS(84), P.tomato, { stroke: INK, sw: 5 }), W3('local', tLoc, OS(84), P.tomato, { stroke: INK, sw: 5 }), W3('customer', tCust5, OS(84), P.tomato, { stroke: INK, sw: 5 })], 820, 480, 18, 600));
    LW.push(...layoutLine(c, [W3('at', tAt, OS(80, 500), INK), W3('a', tA5, OS(80, 500), INK), W3('time.', tTime, OS(80, 500), INK)], 930, 480, 18, 600));
  }

  // ================================================================ 6 calls: the wires, the shop grows, too many phones
  const tEvery = ws('every', 6), tCust6 = ws('customer', 6), tCalls = ws('calls', 6), tChance = ws('chance', 6), tGrow = ws('grow', 6), tAns = ws('answer', 6), tEv2 = ws('every', 6, 1), tOne6 = ws('one', 6);
  const POLES = [[150, -2900], [930, -2930]];
  DRAW.calls = (X) => {
    const { tc, t, ph, pz } = X; const S2 = ST.shop2; const dG = tc - tGrow; const grow = E.back(clamp((dG + 0.04) / 0.3));
    const dusk = 0.75;
    const wires = ST.houses2.map(([hx, hy], j) => { const top = [S2.x + S2.w / 2 + (j - 2) * 30, S2.y - S2.h - 60 - grow * 170]; return [[hx, hy - 56], [lerp(hx, top[0], 0.5), Math.min(hy, top[1]) - 60], top]; });
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 10) * 4, cy: -3060, z: 1.08 + 0.04 * smooth((t - B(6)) / 3.5) }),
      bg: (c) => {
        blitStrip(c, L.strip, -3060, 1.08);
        // dusk: the sky warms and darkens, windows light
        c.save(); c.globalCompositeOperation = 'multiply'; const gm = c.createLinearGradient(0, -4000, 0, -2600); gm.addColorStop(0, `rgba(70,60,130,${dusk})`); gm.addColorStop(0.55, `rgba(200,110,130,${dusk})`); gm.addColorStop(1, `rgba(150,110,150,${dusk})`); c.fillStyle = gm; c.fillRect(-400, -4300, 2000, 2600); c.globalCompositeOperation = 'screen'; const g = c.createLinearGradient(0, -3500, 0, -2950); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(255,140,80,0.35)'); c.fillStyle = g; c.fillRect(-400, -3500, 2000, 560); c.restore();
        moon(c, 860, -3680, 50, { f: { eo: 1, sm: 0.7 } });
        for (const [hx, hy] of ST.houses2) { c.fillStyle = 'rgba(255,214,120,0.95)'; c.fillRect(hx - 20, hy - 34, 14, 15); }
        // the second floor that sprouts on "grow."
        if (grow > 0) { local(c, S2.x + S2.w / 2, S2.y - S2.h + 4, 0, 1, () => { c.scale(1, Math.max(0.01, grow)); shape(rrect(-200, -190, 400, 190, 6), '#f7e2b8'); for (const wx of [-150, -40, 70]) shape(rrect(wx, -150, 80, 90, 6), P.ochreL); shape(poly([[-236, -186], [0, -320], [236, -186]], true, 0.5), P.tomato); }); if (dG > 0 && dG < 0.3) { impact(c, S2.x + S2.w / 2, S2.y - S2.h - 340, dG / 0.25, 1.8); for (let k = 0; k < 4; k++) puff(c, S2.x + 40 + k * 130, S2.y - S2.h, dG / 0.35, 1.5); } }
        // poles and wires from the hillside houses down to the shop
        for (const w of wires) { const p = new Path2D(); p.moveTo(w[0][0], w[0][1]); p.quadraticCurveTo(w[1][0], w[1][1], w[2][0], w[2][1]); line(p, S.ink * 0.8, INK); }
        c.save(); c.globalCompositeOperation = 'screen'; for (const [hx, hy] of ST.houses2) { c.fillStyle = 'rgba(255,200,120,0.25)'; c.beginPath(); c.arc(hx - 13, hy - 26, 40, 0, TAU); c.fill(); } c.restore();
      },
      cel: (c) => {
        // calls run down the wires as bright beads, from "customer" on, more on "every one."
        const beads = []; for (let j = 0; j < 5; j++) { beads.push(tCust6 + j * 0.13); beads.push(tAns - 0.1 + j * 0.09); beads.push(tEv2 + j * 0.08); }
        beads.forEach((tb, n) => { const a = (tc - tb) / 0.5; if (a <= 0 || a >= 1) return; const w = wires[n % 5]; const k = a; const x = (1 - k) * (1 - k) * w[0][0] + 2 * k * (1 - k) * w[1][0] + k * k * w[2][0], y = (1 - k) * (1 - k) * w[0][1] + 2 * k * (1 - k) * w[1][1] + k * k * w[2][1]; shape(star(x, y, 22, 9, 6, tc * 6), P.mozz); });
        // the shop shakes with rings
        const ringing = tc > tCalls - 0.05; const S2b = ST.shop2;
        if (ringing) for (let k = 0; k < 3; k++) { const rr = 280 + k * 40 + (tc * 300 % 40); for (const sd of [-1, 1]) { const q = new Path2D(); q.arc(S2b.x + S2b.w / 2, S2b.y - 300, rr, sd < 0 ? PI + 0.4 : -0.75, sd < 0 ? PI + 0.75 : -0.4); line(q, S.ink * 1.1, P.mozz); } }
        // the owner in the door: one receiver on "Answer", three on "every one."
        const dA = tc - tAns; if (dA > -0.1) { const n = tc > tEv2 ? 3 : 1; const x = S2b.door.x + 60, y = S2b.y + 2; const p = { ...POSE0, chef: 1, hat: 0, cam: 1, sm: n > 1 ? -0.4 : 0.6, mo: 0.5 + 0.3 * Math.abs(Math.sin(tc * 14)), pop: n > 1 ? 1.4 : 1.1, baL: n > 1 ? 1 : 0, baR: n > 1 ? 1 : 0, brL: 10, brR: 10, lHead: 1, lox: -86, loy: 10, lp: 'grip', rx: 220, ry: -760, rp: 'grip', ts: 1.02 };
          if (n > 1) { p.rHead = 0; p.rx = 260; p.ry = -620; }
          const r = drawActor(c, MOUNTIE, p, ph, x, y, 0.48);
          const rec = (hx, hy, a) => local(c, hx, hy, a, 0.5, () => { shape(rrect(-14, -60, 28, 120, 10), INK); shape(ell(0, -64, 22, 16), INK); shape(ell(0, 64, 22, 16), INK); });
          rec(r.handL[0], r.handL[1], -0.3); if (n > 1) { rec(r.hand[0], r.hand[1], 0.4); rec(r.head[0] + 50, r.head[1] - 40, 1.2); for (let k = 0; k < 4; k++) sweat(c, r.head[0], r.head[1] - 30, -PI / 2 + (k - 1.5) * 0.6, ((tc - tEv2) * 2 + k / 4) % 1, 1.2); }
        }
      },
      post: (c) => { const S2 = ST.shop2; landWord(c, 'Boston', S2.sign.x - 92, S2.sign.y + 26, BG(74), P.red, 9, { stroke: INK, sw: 6 }); landWord(c, 'Pizza', S2.sign.x + 108, S2.sign.y + 26, BG(74), P.tomato, 9, { stroke: INK, sw: 6 }); },
    };
  };

  // ================================================================ 7 turn: the billboard at dusk
  const tBu = ws('busier', 6), tIs = ws('is', 6), tOneS = ws('one', 6, 1), tSys = ws('system', 6), tThat = ws('that', 6), tDoes = ws('does', 6);
  let TW7 = null;
  function nightOver(c, k, lamps = 1) { // dusk to night over the hill, the billboard lamps throw light on the panel
    if (k <= 0) return; c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = `rgba(40,52,110,${0.8 * k})`; c.fillRect(-400, -300, 2000, 2600);
    c.globalCompositeOperation = 'screen'; for (const x of [BB.x0 + 120, (BB.x0 + BB.x1) / 2, BB.x1 - 120]) { const g = c.createLinearGradient(0, BB.y0 - 70, 0, BB.y1); g.addColorStop(0, `rgba(255,236,190,${0.75 * k * lamps})`); g.addColorStop(1, `rgba(255,236,190,${0.12 * k * lamps})`); c.fillStyle = g; c.beginPath(); c.moveTo(x - 14, BB.y0 - 70); c.lineTo(x + 14, BB.y0 - 70); c.lineTo(x + 230, BB.y1); c.lineTo(x - 230, BB.y1); c.closePath(); c.fill(); }
    c.fillStyle = `rgba(255,240,205,${0.5 * k * lamps})`; c.fillRect(BB.x0, BB.y0, BB.x1 - BB.x0, BB.y1 - BB.y0); c.restore();
  }
  function valleyLights(c, tc, k) { if (k <= 0) return; for (let j = 0; j < 26; j++) { const x = -40 + hash(j * 7) * 1160, y = 1110 + hash(j * 3) * 70; const tw = 0.6 + 0.4 * Math.sin(tc * 3 + j); c.fillStyle = `rgba(255,214,120,${k * tw})`; c.beginPath(); c.arc(x, y, 3.5 + hash(j) * 2, 0, TAU); c.fill(); } }
  DRAW.turn = (X) => {
    const { tc, t, ph, pz } = X;
    return {
      cam: () => ({ cx: 540 + n1(t * 0.4, 11) * 4, cy: 960, z: 1.0 + 0.03 * smooth((t - shotOf('turn').t0) / 2) }),
      bg: (c) => { blit(c, L.hill); c.save(); c.globalCompositeOperation = 'multiply'; const gm = c.createLinearGradient(0, -100, 0, 1300); gm.addColorStop(0, 'rgb(90,80,150)'); gm.addColorStop(0.7, 'rgb(230,140,140)'); gm.addColorStop(1, 'rgb(180,130,150)'); c.fillStyle = gm; c.fillRect(-400, -300, 2000, 1600); c.restore(); moon(c, 900, 170, 50, { f: { eo: 1, sm: 0.7 } }); },
      post: (c) => {
        nightOver(c, 0.35, clamp((tc - tBu + 0.1) / 0.15)); valleyLights(c, tc, 0.7);
        for (let k = 0; k < 3; k++) { const x = [BB.x0 + 120, (BB.x0 + BB.x1) / 2, BB.x1 - 120][k]; if (tc > tBu - 0.1 + k * 0.05) { c.fillStyle = P.mozz; c.beginPath(); c.arc(x, BB.y0 - 72, 12, 0, TAU); c.fill(); } }
        drawWords(c, TW7, tc);
      },
    };
  };
  function buildTurn(c) {
    TW7 = [W3('Busier', tBu, OS(150), P.red, { stroke: INK, sw: 7 })]; layoutLine(c, TW7, 560, 480, 18, 600);
    TW7.push(...layoutLine(c, [W3('is', tIs, OS(92, 500), INK), W3('one', tOneS, OS(92, 500), INK), W3('system', tSys, OS(92, 500), INK)], 720, 480, 20, 600));
    TW7.push(...layoutLine(c, [W3('that', tThat, OS(104), P.basilD), W3('does:', tDoes, OS(104), P.basilD)], 870, 480, 20, 600));
  }

  // ================================================================ 8 desk: the robot receptionist and the chalk board
  const tAn = ws('an', 6), tAI = ws('ai', 6), tRec = ws('receptionist', 6), tAnsw = ws('answers', 6), tEach = ws('each', 6), tCall = ws('call', 6), tIn1 = ws('in', 6), tYour1 = ws('your', 6), tBiz = ws('business\'s', 6), tName = ws('name', 6), tIn2b = ws('in', 6, 1), tYour2 = ws('your', 6, 1), tCaller = ws('caller\'s', 6), tOwn = ws('own', 6), tLang = ws('language', 6), tAnd6 = ws('and', 6), tBooks = ws('books', 6), tThe6 = ws('the', 6), tWork = ws('work', 6), tDay = ws('day', 6), tAnd7 = ws('and', 6, 1), tNight = ws('night', 6);
  const SEC = [tAn - A3, tIn1 - 0.12, tIn2b - 0.12, tAnd6 - 0.12, tDay - 0.12];
  const RB = { x: 470, y: 1330, s: 0.95 }, SWB = { x: 700, y: IN.counter - 12 }, BKC = { x: 680, y: 670, s: 0.9 };
  let CHALK = null;
  function buildChalk(c) {
    const f1 = OS(58, 500), f2 = OS(66), cw = P.cream, hi = P.mozz;
    CHALK = [
      { t0: -1, lines: [layoutLine(c, [W3('an', tAn, f1, cw), W3('AI', tAI, f2, hi), W3('receptionist', tRec, f2, hi)], 392, 480, 16, 600), layoutLine(c, [W3('answers', tAnsw, f1, cw), W3('each', tEach, f1, cw), W3('call', tCall, f2, hi)], 468, 480, 16, 600)] },
      { t0: SEC[1], lines: [layoutLine(c, [W3('in', tIn1, f1, cw), W3('your', tYour1, f1, cw)], 392, 480, 16, 600), layoutLine(c, [W3('business\'s', tBiz, f2, hi), W3('name,', tName, f2, hi)], 470, 480, 16, 600)] },
      { t0: SEC[2], lines: [layoutLine(c, [W3('in', tIn2b, f1, cw), W3('your', tYour2, f1, cw), W3('caller\'s', tCaller, f2, hi)], 392, 480, 16, 600), layoutLine(c, [W3('own', tOwn, f2, hi), W3('language,', tLang, f2, hi)], 470, 480, 16, 600)] },
      { t0: SEC[3], lines: [layoutLine(c, [W3('and', tAnd6, f1, cw), W3('books', tBooks, f2, hi)], 392, 480, 16, 600), layoutLine(c, [W3('the', tThe6, f1, cw), W3('work,', tWork, f2, hi)], 470, 480, 16, 600)] },
      { t0: SEC[4], lines: [layoutLine(c, [W3('day', tDay, OS(78), hi), W3('and', tAnd7, OS(62, 500), cw), W3('night.', tNight, OS(78), hi)], 440, 480, 18, 600)] },
    ];
  }
  function chalkBoard(o, uu, tc, t) { // drawn in screen space so every framing keeps it inside the safe area
    o.save(); o.setTransform(uu, 0, 0, uu, 0, 0); const sw = 0.006 * Math.sin(t * 1.6); o.translate(480, 0); o.rotate(sw); o.translate(-480, 0);
    const x0 = 140, x1 = 820, y0 = 316, y1 = 520;
    o.strokeStyle = INK; o.lineWidth = 5; for (const x of [x0 + 80, x1 - 80]) { o.beginPath(); o.moveTo(x, -10); o.lineTo(x, y0); o.stroke(); }
    o.fillStyle = 'rgba(26,20,16,0.3)'; o.beginPath(); o.roundRect(x0 + 8, y0 + 12, x1 - x0, y1 - y0, 14); o.fill();
    o.fillStyle = P.woodD; o.beginPath(); o.roundRect(x0 - 14, y0 - 14, x1 - x0 + 28, y1 - y0 + 28, 18); o.fill(); o.lineWidth = 5; o.stroke();
    o.fillStyle = '#23392f'; o.beginPath(); o.roundRect(x0, y0, x1 - x0, y1 - y0, 8); o.fill();
    o.fillStyle = 'rgba(255,255,255,0.05)'; for (let k = 0; k < 6; k++) { o.beginPath(); o.ellipse(x0 + 80 + k * 110, y0 + 60 + (k % 2) * 80, 90, 30, 0.3, 0, TAU); o.fill(); }
    let page = CHALK[0]; for (const p of CHALK) if (tc >= Math.max(p.t0, p.lines[0][0].t - 0.06)) page = p; // the old page stays until the new one's first word lands
    for (const ln of page.lines) drawWords(o, ln, tc);
    o.restore();
  }
  DRAW.desk = (X) => {
    const { tc, t, ph, pz } = X; const sec = tc < SEC[1] ? 0 : tc < SEC[2] ? 1 : tc < SEC[3] ? 2 : tc < SEC[4] ? 3 : 4;
    const FR = [{ cx: 590, cy: 915, z: 1.36 }, { cx: 600, cy: 880, z: 1.28 }, { cx: 520, cy: 880, z: 1.04 }, { cx: 600, cy: 860, z: 1.2 }, { cx: 500, cy: 890, z: 1.06 }];
    const t0s = [shotOf('desk').t0, ...SEC.slice(1)]; const kk = E.io(clamp((tc - t0s[sec]) / 0.3)); const A = FR[Math.max(0, sec - 1)], Bf = FR[sec];
    const cam0 = sec === 0 ? Bf : { cx: lerp(A.cx, Bf.cx, kk), cy: lerp(A.cy, Bf.cy, kk), z: lerp(A.z, Bf.z, kk) };
    const nk = E.io(clamp((tc - tAnd7 + 0.05) / (tNight + 0.2 - tAnd7))); const dayB = tc > tDay - 0.06 && tc < tNight ? Math.sin(clamp((tc - tDay + 0.06) / 0.3) * PI) : 0;
    const plug = E.back(clamp((tc - tAnsw + 0.08) / 0.18)); const talking = tc > tAnsw + 0.05;
    return {
      cam: () => ({ cx: cam0.cx + n1(t * 0.4, 12) * 4, cy: cam0.cy, z: cam0.z + 0.02 * smooth((t - t0s[sec]) / 1.5) }),
      bg: (c) => {
        blit(c, L.ins);
        const Wn = IN.win; c.save(); c.beginPath(); c.rect(Wn.x, Wn.y, Wn.w, Wn.h); c.clip();
        const sky = c.createLinearGradient(0, Wn.y, 0, Wn.y + Wn.h); sky.addColorStop(0, mix('#9fc3d6', '#16203c', nk)); sky.addColorStop(1, mix('#dbe9ee', '#2a3a66', nk)); c.fillStyle = sky; c.fillRect(Wn.x, Wn.y, Wn.w, Wn.h * 0.86);
        if (nk > 0) for (let k = 0; k < 14; k++) { c.fillStyle = `rgba(255,240,200,${nk * (0.5 + 0.5 * Math.sin(tc * 5 + k))})`; c.beginPath(); c.arc(Wn.x + hash(k) * Wn.w, Wn.y + 30 + hash(k * 3) * Wn.h * 0.4, 2.5, 0, TAU); c.fill(); }
        if (nk < 1) sun(c, Wn.x + 110, Wn.y + 140 + nk * 360 - dayB * 30, 50 * (1 + dayB * 0.2), { t: tc * (1 + dayB * 3), f: { eo: 1, sm: 1, mo: dayB * 0.6, pop: 1 + dayB * 0.3, teeth: dayB > 0.3 ? 1 : 0 } });
        if (nk > 0) moon(c, Wn.x + 290, Wn.y + 480 - nk * 320, 56, { f: { eo: 0.06, sm: 0.7 } });
        for (const [hx, hw, hh] of [[Wn.x + 60, 110, 90], [Wn.x + 200, 90, 120], [Wn.x + 330, 120, 80]]) { c.fillStyle = mix(P.cream, '#2a3350', nk); c.fillRect(hx - hw / 2, Wn.y + Wn.h - 70 - hh, hw, hh); c.fillStyle = nk > 0.5 ? 'rgba(255,214,120,0.95)' : 'rgba(110,80,60,0.5)'; c.fillRect(hx - hw * 0.28, Wn.y + Wn.h - 70 - hh * 0.62, hw * 0.2, hh * 0.26); }
        c.fillStyle = mix(P.snow, '#9aa6c4', nk); c.fillRect(Wn.x, Wn.y + Wn.h - 72, Wn.w, 72);
        for (let j = 0; j < 3; j++) { const a = ((tc - shotOf('desk').t0) * 0.2 + j * 0.33) % 1.2; walker(c, Wn.x - 60 + a * 520, Wn.y + Wn.h - 10, 0.22, j + 30, tc * 12 + j, { joy: 1, dir: j % 2 ? -1 : 1 }); }
        snow(c, Wn.x, Wn.y, Wn.w, Wn.h, tc, 30, 5, 0.7);
        c.restore();
        // the booking card on the wall
        const bk = E.back(clamp((tc - SEC[3] - 0.02) / 0.25));
        if (bk > 0) booking(c, BKC.x, BKC.y, BKC.s * bk, { pick: E.back(clamp((tc - tBooks + 0.04) / 0.16)), stamp: clamp((tc - tWork + 0.04) / 0.12), a: wob(tc - tWork, 0.04, 12, 4) });
        shadowAt(c, IN.oven[0] + 160, IN.oven[1] + 4, 120, 0.2);
      },
      cel: (c) => {
        // the robot: hands on the switchboard; plugs in on "answers"; reaches to the card on "books"
        const reachB = E.io(clamp((tc - tBooks + 0.2) / 0.2)) * (1 - E.io(clamp((tc - tWork + 0.12) / 0.2)));
        const plugH = [lerp(150, 230, plug), lerp(-250, -300, plug)]; let arm = [plugH[0], plugH[1], 'grip'];
        if (reachB > 0) arm = [lerp(plugH[0], (BKC.x + 40 * BKC.s - RB.x) / RB.s, reachB), lerp(plugH[1], (BKC.y + 30 * BKC.s - RB.y) / RB.s, reachB), reachB > 0.5 ? 'point' : 'grip'];
        const ring = tc < tAnsw - 0.05 ? 1 : 0;
        const ff = { eo: 1, pop: tc > tAI - 0.04 && tc < tAI + 0.3 ? 1.35 : 1, sm: 1, mo: talking ? 0.2 + 0.45 * Math.abs(Math.sin(tc * 14)) : 0.2, teeth: 1, lk: sec === 2 ? [Math.sin(tc * 3) > 0 ? -0.7 : 0.7, -0.2] : sec === 3 ? [0.7, -0.6] : [0.6, 0.3] };
        robot(c, RB.x, RB.y, RB.s, { f: ff, t: tc, sq: 0.03 * pz, arm, armL: [-170, -280 + Math.sin(tc * 3) * 16, 'open'] });
        if (tc > tAI - 0.04 && tc < tAI + 0.25) impact(c, RB.x, RB.y - 640 * RB.s, (tc - tAI + 0.04) / 0.22, 1.2);
        // its reply bubbles
        const hd = [RB.x, RB.y - 470 * RB.s];
        if (sec === 1) { const k = E.back(clamp((tc - tBiz + 0.06) / 0.2)); if (k > 0) bubble(c, hd[0] + 220, hd[1] - 120, k * 1.15, 'shop', { w: 250, h: 200, tail: [-0.6, -1], inner: (cx) => { shop(cx, 0, 70, 0.62, { lit: 1, f: { eo: 1, sm: 1 } }); } }); }
        if (sec === 2) {
          const kinds = [['arabic', P.lakeD], ['cjk', P.tomato], ['deva', P.basilD]];
          kinds.forEach(([kd, col], j) => { const tq = tCaller - 0.1 + j * Math.max(0.2, (tLang + 0.1 - tCaller) / 3); const ta = tq + 0.18; const y = 610 + j * 150;
            const kq = E.back(clamp((tc - tq) / 0.16)); if (kq > 0) { local(c, 165, y, 0, kq * 1.1, () => { shape(ell(0, 0, 50, 50), WHITE); line(ell(0, 0, 40, 40), S.ink * 0.5, col); face(c, 0, -2, 0.42, { eo: 1, sm: 0.8, mo: tc < ta ? 0.4 : 0.1, lk: [0.6, 0] }, WHITE, 0, { noBrows: true }); }); bubble(c, 310, y - 44, kq * 0.95, kd, { w: 210, h: 100, tail: [-0.8, -0.6], ink: col, seed: j }); }
            const ka = E.back(clamp((tc - ta) / 0.16)); if (ka > 0) bubble(c, 700, y - 30, ka * 0.95, kd, { w: 210, h: 100, tail: [-0.8, 1], col: rgba(col, 1), ink: WHITE, seed: j + 5 }); });
        }
      },
      fg: (c) => { blit(c, L.ctr); },
      cel2: (c) => {
        // the switchboard on the counter: a lamp flashes and a bell rings until it answers; the cord plugs in on "answers"
        local(c, SWB.x, SWB.y, 0, 1, () => {
          shape(rrect(-110, -150, 220, 150, 12), P.wood); shape(rrect(-94, -136, 188, 96, 8), P.woodD);
          for (let r = 0; r < 2; r++) for (let k = 0; k < 5; k++) { const lit = r === 0 && k === 2 && (tc < tAnsw ? Math.floor(tc * 8) % 2 === 0 : tc > tAnsw); shape(ell(-70 + k * 35, -116 + r * 44, 9, 9), lit ? P.mozz : INK); }
          shape(ell(80, -170, 26, 22), P.brass);
        });
        const ring = tc < tAnsw - 0.05; if (ring) for (let k = 0; k < 3; k++) { const rr = 50 + k * 18 + ((tc * 200) % 18); for (const sd of [-1, 1]) { const q = new Path2D(); q.arc(SWB.x + 80, SWB.y - 170, rr, sd < 0 ? PI + 0.5 : -0.65, sd < 0 ? PI + 0.9 : -0.25); line(q, S.ink * 1.0); } }
        { const hx = RB.x + lerp(150, 230, plug) * RB.s, hy = RB.y + lerp(-250, -300, plug) * RB.s; const jack = [SWB.x - 0, SWB.y - 116]; const p = new Path2D(); p.moveTo(hx, hy); p.quadraticCurveTo((hx + jack[0]) / 2, Math.max(hy, jack[1]) + 60, plug > 0.5 ? jack[0] : hx + 30, plug > 0.5 ? jack[1] : hy + 40); line(p, S.ink * 1.6, P.tomato); }
        if (tc > tAnsw - 0.02 && tc < tAnsw + 0.25) impact(c, SWB.x, SWB.y - 120, (tc - tAnsw + 0.02) / 0.22, 0.9);
        if (tc > tWork) for (let k = 0; k < 3; k++) sparkle(c, BKC.x - 100 + k * 100, BKC.y - 150 - (k % 2) * 30, 26, (tc - tWork - 0.05 - k * 0.08) / 0.45);
      },
      post: (c) => {
        if (nk > 0) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = `rgba(80,95,150,${0.5 * nk})`; c.fillRect(-400, -300, 2000, 2600); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(RB.x, 900, 30, RB.x, 900, 600); g.addColorStop(0, `rgba(255,214,140,${0.4 * nk})`); g.addColorStop(1, 'rgba(255,214,140,0)'); c.fillStyle = g; c.fillRect(-200, 300, 1400, 1300); c.restore(); }
      },
      screen: (o, uu) => chalkBoard(o, uu, tc, t),
    };
  };

  // ================================================================ 9 lockup: the billboard at night
  const sL = shotOf('lockup'); const LK = { x: 480, y: 640 };
  const LKS = [[150, 1420, 0.42], [820, 1400, 0.4], [330, 1560, 0.5], [660, 1580, 0.5], [130, 1760, 0.6], [900, 1740, 0.58], [480, 1800, 0.62]];
  DRAW.lockup = (X) => {
    const { tc, t } = X; const life = t - sL.t0;
    return {
      cam: () => ({ cx: 540, cy: 960, z: 1 }),
      bg: (c) => {
        blit(c, L.hill);
        for (let k = 0; k < 40; k++) { const tw = 0.5 + 0.5 * Math.sin(t * 2 + k * 1.7); c.fillStyle = `rgba(255,250,230,${tw})`; c.beginPath(); c.arc(-60 + hash(k * 5) * 1200, -60 + hash(k * 9) * 700, 2 + hash(k) * 2.5, 0, TAU); c.fill(); }
        // below the billboard, shops light up across the hill one at a time, a customer stepping into each
        for (let j = 0; j < LKS.length; j++) { const [x, y, s] = LKS[j]; const tOn = sL.t0 + 0.5 + j * 0.5; const on = clamp((t - tOn) / 0.1); const a = (t - tOn + 0.6) / 0.6;
          if (a > 0 && a < 1) walker(c, x - 180 * s + a * 170 * s, y, s * 1.1, j + 50, t * 11 + j, { joy: 1, dir: 1 });
          const up = E.back(clamp((t - tOn + 0.05) / 0.25)); if (up > 0) shop(c, x, y, s * up, { lit: on > 0.5 ? 1 : 0, sq: 0.04 * Math.sin(t * 3 + j) }); }
      },
      post: (c) => {
        nightOver(c, 1, 1); valleyLights(c, t, 1);
        c.save(); c.globalCompositeOperation = 'screen'; for (let k = 0; k < 40; k++) { const tw = 0.4 + 0.6 * Math.max(0, Math.sin(t * 2 + k * 1.7)); c.fillStyle = `rgba(255,250,230,${tw})`; c.beginPath(); c.arc(-60 + hash(k * 5) * 1200, -60 + hash(k * 9) * 300, 2 + hash(k) * 2.5, 0, TAU); c.fill(); } c.restore();
        moon(c, 930, 150, 56, { f: { eo: 0.06, sm: 0.8 } });
        for (const x of [BB.x0 + 120, (BB.x0 + BB.x1) / 2, BB.x1 - 120]) { c.fillStyle = P.mozz; c.beginPath(); c.arc(x, BB.y0 - 72, 12, 0, TAU); c.fill(); }
        for (let j = 0; j < LKS.length; j++) { const [x, y, s] = LKS[j]; const tOn = sL.t0 + 0.5 + j * 0.5; const on = clamp((t - tOn) / 0.1); if (on <= 0) continue; c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(x, y - 50 * s, 10, x, y - 50 * s, 260 * s); g.addColorStop(0, `rgba(255,210,130,${0.55 * on})`); g.addColorStop(1, 'rgba(255,210,130,0)'); c.fillStyle = g; c.fillRect(x - 300 * s, y - 330 * s, 600 * s, 600 * s); c.restore(); if (t - tOn < 0.5) sparkle(c, x + 30, y - 220 * s, 22, (t - tOn) / 0.5); }
        // fireflies over the grass
        for (let k = 0; k < 14; k++) { const x = 100 + hash(k * 3) * 880 + Math.sin(t * 0.9 + k) * 40, y = 1250 + hash(k * 7) * 500 + Math.cos(t * 1.1 + k * 2) * 30; const g = 0.5 + 0.5 * Math.sin(t * 4 + k * 2.3); c.fillStyle = `rgba(246,220,138,${g})`; c.beginPath(); c.arc(x, y, 4, 0, TAU); c.fill(); }
      },
      postFilm: (o, uu, off = 0) => {
        const k = clamp(life / 0.32); const s = lerp(0.82, 1, E.back(k)) * (1 + 0.006 * Math.sin(life * 2.4));
        o.save(); o.setTransform(uu, 0, 0, uu, 0, off); o.globalAlpha = clamp(k * 2); lockup(o, LK.x, LK.y, s, life); o.restore();
      },
      dirt: 0.3,
    };
  };

  buildLesson(cc); buildTurn(cc); buildChalk(cc);

  // ================================================================ render one frame
  function setCam(c, cam) { const z = cam.z * u; c.setTransform(z, 0, 0, z, (540 - cam.cx * cam.z) * u, (960 - cam.cy * cam.z) * u); if (cam.roll) { c.translate(cam.cx, cam.cy + 300); c.rotate(cam.roll); c.translate(-cam.cx, -cam.cy - 300); } }
  function comp(target, cel, k, fi) { const m = [(hash(fi * 3 + k) - 0.5) * 2 * u, (hash(fi * 5 + k) - 0.5) * 2 * u]; target.save(); target.setTransform(1, 0, 0, 1, 0, 0); target.shadowColor = 'rgba(20,10,5,0.32)'; target.shadowBlur = 10 * u; target.shadowOffsetX = 5 * u; target.shadowOffsetY = 8 * u; target.drawImage(cel, m[0], m[1]); target.restore(); }
  function drawShot(shot, i, t, tgt) { // paints one shot's frame into the target context; returns its descriptor
    const fi = shot.f0 + Math.floor((i - shot.f0) / 2) * 2; const tc = fi / FPS; // drawings on twos, restarted at the shot
    const ph = tl.ph(tc); const X = { i, fi, t, tc, ph, pz: pulse(ph), shot };
    const D = DRAW[shot.id](X); const cam = D.cam();
    tgt.setTransform(1, 0, 0, 1, 0, 0); tgt.globalAlpha = 1; tgt.globalCompositeOperation = 'source-over'; tgt.fillStyle = '#000'; tgt.fillRect(0, 0, W, H);
    setCam(tgt, cam); tgt.imageSmoothingQuality = 'high'; use(tgt); S.ink = 6.2 / cam.z; S.seed = fi; S.n = 0; S.boil = 0.8 / cam.z;
    D.bg(tgt);
    const cel = (fn, k) => { cc.setTransform(1, 0, 0, 1, 0, 0); cc.clearRect(0, 0, W, H); setCam(cc, cam); use(cc); S.n = 1000 * k; fn(cc); use(tgt); comp(tgt, celCv, k, fi); setCam(tgt, cam); };
    if (D.cel) cel(D.cel, 1);
    if (D.fg) { setCam(tgt, cam); D.fg(tgt); }
    if (D.cel2) cel(D.cel2, 2);
    if (D.post) { setCam(tgt, cam); D.post(tgt); }
    if (D.screen) { use(tgt); D.screen(tgt, u); }
    return D;
  }
  const [push2Cv, p2] = mk();
  function render(i, t) {
    const shot = shotAt(t); const next = SHOTS[shot.n + 1];
    let A = null, Bn = null;
    if (PUSH.has(shot.id) && shot.n > 0 && t < shot.t0 + PUSH_T - PUSH_LEAD) { A = SHOTS[shot.n - 1]; Bn = shot; }
    else if (next && PUSH.has(next.id) && t >= next.t0 - PUSH_LEAD) { A = shot; Bn = next; }
    let D, off = null;
    if (!Bn) D = drawShot(shot, i, t, sc);
    else { // the push: the incoming scene slides down from above, the outgoing one drops out of the bottom
      const k = E.io(clamp((t - (Bn.t0 - PUSH_LEAD)) / PUSH_T));
      drawShot(A, i, t, pc); D = drawShot(Bn, i, t, p2);
      sc.setTransform(1, 0, 0, 1, 0, 0); sc.globalAlpha = 1; sc.globalCompositeOperation = 'source-over';
      sc.drawImage(pushCv, 0, k * H); sc.drawImage(push2Cv, 0, (k - 1) * H);
      sc.fillStyle = 'rgba(26,20,16,0.9)'; sc.fillRect(0, k * H - 7 * u, W, 14 * u);
      off = (k - 1) * H;
    }
    if (raw) { out.setTransform(1, 0, 0, 1, 0, 0); out.drawImage(sceneCv, 0, 0); } else film(out, sceneCv, i, { dirt: D.dirt == null ? 1 : D.dirt });
    if (D.postFilm) { out.save(); D.postFilm(out, u, off || 0); out.restore(); }
  }
  return { render, SHOTS };
}
