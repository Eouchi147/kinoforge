// act.js: the direction. Every channel is a pure function of time, keyed to the words of ../timeline.json (looked up
// by text and beat, never by typed-in seconds), so a re-voiced narration re-times everything. A word that cannot be
// found throws.
//
// THE GRAMMAR: one world of cut paper joined by red coiled phone cords; the camera only moves by following a cord.
// Words are cut letters that flip up on their baseline and down again.
//  B0 room     frame 0 is the finished tableau: six at six red phones, a raw turkey, 1981 on the wall. "Butterball"
//              flips up along the tablecloth; a nod ripple; each hand settles on its handset.
//  B1 town     tilt down along the cords through the torn floor: houses fold up row by row, one window lights with a
//              caller in it, a ring pulse climbs its cord, more windows light, the camera rides the pulse up.
//  B2 room     the phone rings, she answers; then the next and the next, faster and faster, every answered call
//              sending a question slip up onto the wallpaper; 1981 flips down and 11,000 flips up in its place.
//  B3 rooms    track right along the last cord: a frozen turkey thaws on a kitchen counter while the clock runs; a
//              turkey sits belted in a parked car as the moon sets and frost creeps on the glass; a turkey on a
//              striped towel in the sun, a brush, a plain bottle, one drop. Played straight.
//  B4 room     the cord snaps taut and whips the camera back to one of the six, the turkey now golden: she nods,
//              settles, answers.
//  B5 room     pull back: the wallpaper rolls down strip by strip, slips falling; November; tiers of experts rise
//              behind the six; 100,000; a wave of ringing, text bubbles left, chat bubbles right.
//  B6 stage    blackout, then one spot: one house, one cord, one phone. The window lights, the pulse runs, it rings,
//              she answers, a warm glow runs back and the window turns gold.
//  B7 shop     tilt down a second cord to a shop at night: question slips pile up beside a ringing phone. On
//              "Busier" the cord turns blue and splits in two; the laptop and the phone wake. Close on the laptop:
//              the chat on the shop's website answers, day turns to night in the window, cards of the shop's own
//              information hop into the reply. Close on the phone: it rings, it is answered, the reply carries the
//              shop's own sign. On "busier.ca" the lockup card flips up from the counter.
// Figures and props are sampled on twos; camera, light, letters and cords on ones.
import * as THREE from 'three';
import { clamp, lerp, noise1, put } from './paper.js';
import { C, EASE, ramp, settle, art, add, grp, cord, glowDot, lay } from './kit.js';
import { buildRoom, buildTown, buildKitchen, buildDrive, buildPatio, buildStage, buildShop, SEATS, NECK, TABLE, FS, O, HOUSES, LAP } from './places.js';

const tr = (keys) => (t) => {
  if (t <= keys[0][0]) return keys[0][1];
  for (let j = 1; j < keys.length; j++) if (t < keys[j][0]) { const [ta, va] = keys[j - 1], [tb, vb, e = 'io'] = keys[j], u = EASE[e](clamp((t - ta) / Math.max(1e-6, tb - ta))); return vb.map((v, k) => lerp(va[k], v, u)); }
  return keys[keys.length - 1][1];
};
const bump = (t, t0, d) => (t < t0 || t > t0 + d ? 0 : Math.sin((t - t0) / d * Math.PI));
const hash = (a, b) => { const x = Math.sin(a * 12.9898 + b * 78.233) * 43758.5453; return x - Math.floor(x); };
const REST = { e: [90, 118], h: [54, 162] }, ONP = { e: [94, 114], h: [14, 106] }, EAR = { e: [102, 92], h: [62, -34] };
const mix2 = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u)];

export function buildAct(TL, env) {
  const { FPS } = env;
  const norm = (s) => String(s).toLowerCase().replace(/[^a-z0-9]/g, '');
  const W = (text, beat, n = 0) => { const t = norm(text); let k = 0; for (const w of TL.words) if (w.beat === beat && norm(w.w) === t) { if (k++ === n) return w; } throw new Error(`word "${text}" not in beat ${beat}`); };
  const S = (text, beat, n) => W(text, beat, n).start, E = (text, beat, n) => W(text, beat, n).end;
  const B = (i) => TL.beats[i].start, DUR = TL.duration;
  if (TL.beats.length !== 8) throw new Error('expected 8 beats, timeline has ' + TL.beats.length);

  const R = buildRoom(env), T = buildTown(env), K = buildKitchen(env), D = buildDrive(env), Pt = buildPatio(env), L = buildStage(env), Sh = buildShop(env);
  const PL = { room: R, town: T, kitchen: K, drive: D, patio: Pt, stage: L, shop: Sh };
  const HOME = { room: [540, 960], town: [540, 3000], kitchen: [1935, 900], drive: [3085, 900], patio: [4235, 900], stage: [-2460, 960], shop: [-2460, 2960] };

  // ---- the cords of the world (one layer for all of them: they join the places)
  const Wd = grp(env.layer(env.G.mid, 0), 0, 0, 0), W2 = grp(env.layer(env.G.mid, 0), 0, 0, 0);
  const apexW = (j) => { const h = T.h.houses[j]; return [h.apex[0], h.apex[1] + O.town[1]]; };
  const toTown = [0, 4, 7, 5, 8];
  const cords = toTown.map((j, k) => { const a = apexW(j), sx = SEATS[k];
    return add(Wd, cord([[sx, 1322], [sx + (540 - sx) * 0.2, 1560], [540 + (k - 2) * 26, 1850], [540 + (k - 2) * 12, 2030], [lerp(540, a[0], 0.55), lerp(2030, a[1], 0.45)], a]), 0, 0, 0, 12 + k * 0.1); });
  for (const j of [1, 2, 3, 6]) { const a = apexW(j); add(Wd, cord([[540 + (j - 3) * 9, 2000], [lerp(540, a[0], 0.5), lerp(2030, a[1], 0.4)], a]), 0, 0, 0, 11.5); }
  const HERO = cords[2].userData.sp;                       // seat 3's cord: u = 0 at the table, 1 at the caller's roof
  const floorPts = [[SEATS[5], 1322], [1012, 1440], [1110, 1540]]; for (let x = 1400; x <= 4900; x += 250) floorPts.push([x, 1560 + 16 * Math.sin(x / 280)]);
  const floorCord = add(Wd, cord(floorPts), 0, 0, 0, 13), tautCord = add(Wd, cord([[SEATS[5], 1322], [1012, 1440], [1110, 1548], [4900, 1556]], { amp: 0.6, pitch: 10 }), 0, 0, 0, 13);
  const pulse = add(Wd, glowDot(52, [255, 236, 190], 0.95), 0, 0, 0, 14);
  // the second cord: from the house of the lesson down to the shop counter, then one branch to the laptop, one to the phone
  const sx0 = O.shop[0], sy0 = O.shop[1];
  const blueMain = add(W2, cord([[-2850, 1236], [-2892, 1480], [-2720, 1880], [-2420, 2300], [sx0 + 600, sy0 + 700], [sx0 + 600, sy0 + 1044]], { dyn: true }), 0, 0, 0, 14);
  const brA = add(W2, cord([[sx0 + 600, sy0 + 1044], [sx0 + 570, sy0 + 1028], [sx0 + 540, sy0 + 1040], [sx0 + 518, sy0 + 1044]], { dyn: true, col: null }), 0, 0, 0, 14.2);
  const brB = add(W2, cord([[sx0 + 600, sy0 + 1044], [sx0 + 650, sy0 + 1026], [sx0 + 700, sy0 + 1040], [sx0 + 732, sy0 + 1044]], { dyn: true, col: null }), 0, 0, 0, 14.2);
  const bluePulse = add(W2, glowDot(40, [150, 200, 255], 0.9), 0, 0, 0, 15);
  // the soft sound of an answer (three arcs by the mouthpiece)
  const sound = add(R.mid, art([-6, -46, 64, 46], (g) => { g.strokeStyle = 'rgba(250,240,220,0.95)'; g.lineCap = 'round'; for (let k = 0; k < 3; k++) { g.lineWidth = 5 - k; g.beginPath(); g.arc(0, 0, 18 + k * 16, -0.62, 0.62); g.stroke(); } }, { res: 3, shadow: false }), 0, 0, 0, 29);

  // ---- times
  const tButter = S('Butterball', 0) - 0.05, tNod = S('six', 0), tHands = S('six', 0, 1);
  const tTilt = S('Anyone', 1) - 0.1, tCall = S('call', 1), tFree = S('free', 1), tAsk = S('ask', 1), tRide = S('turkey', 1) - 0.1, tArrive = tRide + 0.6;
  const NS = R.h.slips.length, tA = B(2) + 0.12, tB = S('questions', 2) + 0.25, ORDER = [2, 4, 0, 5, 1, 3];
  const tEv = (j) => tA + (tB - tA) * Math.pow(j / (NS - 1), 0.6), tLift = SEATS.map((_, k) => tEv(ORDER.indexOf(k)));
  const t11 = S('11,000', 2) - 0.05;
  const tThaw = S('thaw', 3), tGo2 = S('Some', 3) + 0.05, tDome = S('car', 3), tNight = S('overnight', 3) - 0.1, tGo3 = S('Another', 3) - 0.1, tBaste = S('basting', 3), tSun = S('suntan', 3) - 0.06, tLotion = S('lotion', 3);
  const tWhip = B(4) - 0.1, tPeel = S('forty', 5) - 0.1, tNov = S('November', 5) - 0.06, tTiers = S('fifty', 5) - 0.3, t100 = S('100,000', 5) - 0.06, tRing5 = S('phone', 5), tText = S('text', 5), tChat5 = S('chat', 5);
  const tCut = B(6), tPeople = S('people', 6), tRem = S('remember', 6), tAns6 = S('answered', 6);
  const tDown = B(7) - 0.1, tBusier = S('Busier', 7), tSys = S('system', 7), tChat = S('chat', 7), tWeb = S('website', 7), tAnsC = S('answers', 7, 1), tDay = S('day', 7), tNgt = E('night', 7), tOwn = S('own', 7), tInfo = S('information', 7),
    tAnd = S('and', 7, 1), tAI = S('AI', 7), tAnsP = S('answers', 7, 2), tIn = S('in', 7), tName = S('business’s', 7) - 0.1, tCa = S('busier.ca', 7);

  // ---- the six at their phones (pose and handset), on twos
  const sixBlink = SEATS.map((_, k) => Array.from({ length: 14 }, (_, n) => 1.3 + n * 4.1 + hash(k, n) * 3));
  function poseBust(b, ph, x, neck, k, t, uOn, uLift, o = {}) {
    const e = mix2(mix2(REST.e, ONP.e, uOn), EAR.e, uLift), h = mix2(mix2(REST.h, ONP.h, uOn), EAR.h, uLift);
    const lid = sixBlink[k].some((q) => t >= q && t < q + 0.12) ? 1 : (o.calm ? 0.5 : 0);
    b.pose({ nod: o.nod || 0, tilt: 0.05 * uLift + (o.tilt || 0), lid, talk: o.talk, R: { e, h, r: uLift > 0.02 ? lerp(Math.atan2(-(h[0] - e[0]), h[1] - e[1]), Math.PI * 0.96, uLift) : undefined } });
    // the handset: on its cradle, or carried to the ear by the hand
    const cx = x, cy = neck + (TABLE - NECK) - 53, hx = x + FS * (h[0] - 4), hy = neck + FS * (h[1] - 14) + (o.nod || 0) * 4;
    put(ph.hs, lerp(cx, hx, uLift), lerp(cy, hy, uLift) - 30 * Math.sin(uLift * Math.PI), 1.42 * uLift, 26, 0.86, 0.86);
    ph.coil.visible = uLift > 0.05; if (ph.coil.visible) { const ax = x + 34, ay = neck + (TABLE - NECK) - 16, bx = lerp(cx, hx, uLift) + 8 * uLift, by = lerp(cy, hy, uLift) + 44 * uLift, dx = bx - ax, dy = by - ay; put(ph.coil, ax, ay, Math.atan2(-dx, dy), 25.5, 1, Math.hypot(dx, dy) / 100); }
  }
  const ringing = (m, on, tp, b, x, y) => { m.visible = on && hash(Math.floor(tp * 15), 3) > 0.3; if (b) put(b, x, y, on ? 0.05 * Math.sin(tp * 70) : 0, null, 0.86, 0.86); };

  function room(t, tp) {
    const H = R.h;
    H.year.flip(t, -5, B(2) - 0.05); H.n11.flip(t, t11, tWhip - 0.4); H.nov.flip(t, tNov, S('Now', 5) + 0.15); H.n100.flip(t, t100, tCut + 1); H.butter.flip(t, tButter);
    // the six
    H.six.forEach((b, k) => { const uOn = ramp(tp, tHands + k * 0.09, tHands + k * 0.09 + 0.3), uLift = ramp(tp, tLift[k], tLift[k] + 0.3, 'o'), hero = k === 3;
      const inB4 = t >= tWhip && t < B(5) + 0.4, talk = inB4 ? (hero && tp >= S('answer', 4) && tp < E('answer', 4) + 0.15 && hash(k, Math.floor(tp * 7.5)) > 0.35) : (uLift > 0.9 && hash(k, Math.floor(tp * 7.5)) > 0.5);
      const nod = bump(tp, tNod + k * 0.1, 0.36) + (hero ? bump(tp, S('line', 4), 0.42) : 0) + (uLift > 0.9 && !inB4 ? 0.25 * Math.max(0, Math.sin(tp * 2.2 + k * 1.7)) : 0);
      poseBust(b, H.ph[k], SEATS[k], NECK, k, tp, uOn, uLift, { nod, talk, calm: inB4 && (hero ? tp >= S('one', 4) : true) });
      const rings = k === 2 ? (tp >= tArrive - 0.05 && tp < tLift[k]) : (tp >= tLift[k] - 0.34 && tp < tLift[k]); ringing(H.ph[k].mk, rings, tp, H.ph[k].b, SEATS[k], TABLE + 4); });
    const ua = ramp(t, S('answer', 4), S('answer', 4) + 0.25, 'b') * (1 - ramp(t, E('answer', 4) + 0.2, E('answer', 4) + 0.5)); sound.visible = ua > 0.02; put(sound, SEATS[3] - 70, NECK - 14, -0.5, 29, -ua, ua);
    H.raw.visible = t < tWhip; H.gold.visible = !H.raw.visible;
    // slips fly up onto the wall with every answered call, and fall when the wallpaper comes down
    H.slips.forEach((s, j) => { const te = tEv(j), u = ramp(t, te, te + 0.42, 'o'), sx = SEATS[ORDER[j % 6]], strip = clamp(Math.floor((s.x + 484) / 256), 0, 6), tf = tPeel + strip * 0.07 + 0.75 * clamp((s.y + 520) / 1680), f = Math.max(0, t - tf);
      s.m.visible = u > 0.01 && f < 0.7; if (!s.m.visible) return; const sc = 0.35 + 0.65 * u + 0.12 * Math.sin(u * Math.PI);
      put(s.m, lerp(sx, s.x, u), lerp(700, s.y, u) - 70 * Math.sin(u * Math.PI) + 1500 * f * f, -s.rot + (1 - u) * 1.6 + f * 3 * (s.k - 0.5), null, sc, sc); });
    // the wallpaper rolls down, the lamps are lifted away
    H.strips.forEach((s, k) => { const u = ramp(t, tPeel + k * 0.07, tPeel + k * 0.07 + 0.8); s.h.scale.y = Math.max(0.0005, 1 - u); s.h.visible = u < 0.999; s.roll.visible = u > 0.001 && u < 0.999; put(s.roll, s.x, 1160 - 1680 * (1 - u), 0, 4, 1, 1 + u * 0.5); });
    H.lamps.position.y = 900 * ramp(t, tPeel - 0.25, tPeel + 0.45, 'i');
    // forty years later: the tiers, the ringing, the bubbles
    H.tiers.forEach((q, j) => { const u = ramp(t, tTiers + j * 0.2, tTiers + j * 0.2 + 0.6, 'b'); q.g.visible = u > 0.001; q.g.position.y = -lerp(TABLE + 150, q.y, u);
      q.marks.forEach((m, k) => { const tm = tRing5 + (k / q.n) * 0.5 + j * 0.12; m.visible = tp >= tm && tp < tm + 0.34 && hash(k + j * 9, Math.floor(tp * 15)) > 0.25; }); });
    H.bub.forEach((b, i) => { const t0 = (i < 3 ? tText : tChat5) + (i % 3) * 0.11, u = ramp(t, t0, t0 + 0.34, 'b'); b.visible = u > 0.02; b.rotation.x = (1 - u) * Math.PI / 2; b.rotation.z = 0.03 * Math.sin(t * 1.3 + i); });
  }

  function town(t, tp) {
    const H = T.h, order = [5, 4, 8, 6, 1, 2, 0, 3];
    H.houses.forEach((q, k) => { const row = k < 4 ? 0 : k < 7 ? 1 : 2, t0 = tTilt + 0.28 + row * 0.15 + (k % 4) * 0.03, u = ramp(t, t0, t0 + 0.42, 'b'); q.h.visible = u > 0.01; q.h.rotation.x = (1 - u) * Math.PI / 2;
      const lit = k === 7 ? t >= tCall : t >= tAsk + order.indexOf(k) * 0.13; q.hs.glow.visible = lit && (t - (k === 7 ? tCall : tAsk + order.indexOf(k) * 0.13) > 0.1 || hash(k, Math.floor(t * 30)) > 0.4); if (q.hs.caller) q.hs.caller.visible = q.hs.glow.visible; });
  }
  // the ring pulse on the caller's cord: it leaves the roof on "free" and reaches the phone as the camera rides up
  function ride(t) {
    const u = t < tRide ? lerp(1, 0.66, ramp(t, tFree, tRide, 'io')) : lerp(0.66, 0, ramp(t, tRide, tArrive, 'io')); pulse.visible = t >= tFree && t < tArrive + 0.05;
    const p = HERO.at(u), k = 1 + 0.25 * Math.sin(t * 22); put(pulse, p[0], p[1], 0, 14, k, k); return p;
  }

  function kitchen(t, tp) {
    const H = K.h, u = ramp(t, tThaw, tThaw + 1.0);
    H.frost.material.opacity = 1 - u; H.frost.visible = u < 0.99;
    H.flakes.forEach((m, k) => { const t0 = tThaw + hash(k, 1) * 0.5, f = (tp - t0) / 0.9; m.visible = f > 0 && f < 1; if (m.visible) put(m, 575 + (hash(k, 2) - 0.5) * 480, 900 + hash(k, 3) * 110 + 190 * f * f, f * 3 * (hash(k, 4) - 0.5), 16, 1 - f * 0.5, 1 - f * 0.5); });
    H.puddle.scale.x = Math.max(0.001, ramp(t, tThaw + 0.2, tThaw + 1.5, 'o')); H.puddle.visible = t > tThaw + 0.2;
    H.drops.forEach((d, k) => { const f = ((tp - tThaw - 0.35 - k * 0.23) / 0.62); const q = f - Math.floor(f); d.m.visible = f > 0 && t < tGo2 + 0.6; if (d.m.visible) put(d.m, d.x, 1124 + 270 * q * q, 0, 13.5, 1, 1 + q * 0.4); });
    const turns = 3 * ramp(t, S('how', 3), tGo2 + 0.3, 'io') + t * 0.002; put(H.mn, 850, 440, turns * Math.PI * 2, 3.8); put(H.hr, 850, 440, 1.2 + turns * Math.PI * 2 / 12 * 4, 3.6);
  }
  function drive(t, tp) {
    const H = D.h, u = ramp(t, tNight, tGo3 + 0.1, 'io'), a = lerp(-2.5, -0.35, u);
    put(H.moonG, 600 + 520 * Math.cos(a), 760 + 520 * Math.sin(a) * 0.9, 0, 1);
    const on = t >= tDome ? (t - tDome > 0.16 || hash(1, Math.floor(t * 30)) > 0.5 ? 1 : 0.3) : 0; H.dome.visible = on > 0; H.dome.material.opacity = on;
    H.frost.material.opacity = ramp(t, tNight + 0.25, tGo3, 'io'); H.frost.visible = H.frost.material.opacity > 0.01;
    return on;
  }
  function patio(t, tp) {
    const H = Pt.h, us = ramp(t, tSun, tSun + 0.55, 'b');
    put(H.sunG, 300, lerp(820, 330, us), 0, 1); H.sun.rotation.z = t * 0.25;
    const d1 = bump(tp, tBaste, 0.3), d2 = bump(tp, tBaste + 0.34, 0.3), dab = Math.max(d1, d2), ub = ramp(tp, S('asked', 3), S('asked', 3) + 0.3, 'o') * (1 - ramp(tp, tSun + 0.1, tSun + 0.45));
    H.brush.visible = ub > 0.02; put(H.brush, lerp(380, 520, ub) + (d2 > 0 ? 40 : 0), lerp(420, 760, ub) + dab * 78, -0.45 + 0.1 * dab, 18);
    const sq = bump(tp, tLotion, 0.36), tilt = ramp(tp, tLotion - 0.2, tLotion + 0.05, 'o') * (1 - ramp(tp, tLotion + 0.75, tLotion + 1.0));
    H.bottle.rotation.z = 0.62 * tilt; H.bottle.scale.x = 1 - 0.2 * sq; H.bottle.position.set(880 - 40 * tilt, -1052 + 30 * tilt, 16);
    const f = (tp - tLotion - 0.12) / 0.32; H.drop.visible = f > 0 && f < 1; if (H.drop.visible) put(H.drop, lerp(770, 606, f), lerp(900, 866, f) - 60 * Math.sin(f * Math.PI), 0, 17);
    H.splat.visible = f >= 1; if (f >= 1) { const k = 1 + settle(tp, tLotion + 0.44, 0.3, 20, 9); H.splat.scale.set(k, 2 - k, 1); }
  }

  function stage(t, tp) {
    const H = L.h, lit = t >= tPeople, uL = ramp(tp, tAns6, tAns6 + 0.32, 'o'), gold = ramp(t, tAns6 + 0.85, tAns6 + 1.25, 'o');
    H.house.glow.visible = lit; H.house.caller.visible = lit; H.halo.visible = lit; const hs = 0.5 + 1.5 * gold + 0.04 * Math.sin(t * 5); H.halo.scale.set(hs, hs, 1);
    const up = ramp(t, tPeople + 0.12, tRem + 0.25, 'io'); H.pulse.visible = t > tPeople + 0.12 && up < 1; const p = H.cord.userData.sp.at(up), k = 1 + 0.25 * Math.sin(t * 22); put(H.pulse, p[0], p[1], 0, 9, k, k);
    const uw = ramp(t, tAns6 + 0.3, tAns6 + 0.9, 'io'); H.warm.visible = uw > 0 && uw < 1; const q = H.cord.userData.sp.at(1 - uw); put(H.warm, q[0], q[1], 0, 9);
    ringing(H.mk, tp >= tRem + 0.2 && tp < tAns6, tp, H.b, 780, 1080);
    poseBust(H.she, H, 780, 1076 - (TABLE - NECK), 3, tp, ramp(tp, tRem + 0.3, tAns6), uL, { nod: bump(tp, tAns6 + 0.5, 0.5) * 0.7, calm: tp < tRem, talk: uL > 0.95 && tp > tAns6 + 0.6 && hash(3, Math.floor(tp * 7.5)) > 0.5 });
    return gold;
  }

  let blueKey = -1;
  function shop(t, tp) {
    const H = Sh.h, sp = blueMain.userData.sp;
    // the question slips come down the cord and pile up; they leave when the chat starts to answer
    H.slips.forEach((m, j) => { const t0 = tDown + 0.5 + j * 0.24, u = ramp(t, t0, t0 + 0.55, 'i'), v = ramp(t, t0 + 0.55, t0 + 0.8, 'o'), gone = ramp(t, tAnsC + j * 0.07, tAnsC + j * 0.07 + 0.3, 'i');
      m.visible = u > 0 && gone < 1; if (!m.visible) return; const p = sp.at(lerp(0.6, 1, u)), px = 628 + (j % 4) * 20 - (j > 3 ? 30 : 0), py = 1022 - Math.floor(j / 4) * 12 - (j % 2) * 4;
      put(m, lerp(p[0] - sx0, px, v), lerp(p[1] - sy0, py, v) - 40 * Math.sin(v * Math.PI) - 260 * gone * gone, (hash(j, 5) - 0.5) * 0.7 * v + u * 6.283 * (1 - v) + gone * 2, 18 + j * 0.1, 1 - gone * 0.5, 1 - gone * 0.5); });
    // the cord turns blue from the house to the counter, then splits in two
    const ub = ramp(t, tBusier, tBusier + 0.7, 'io'), us = ramp(t, tBusier + 0.7, tSys + 0.1, 'o'), key = Math.round(ub * 400) + Math.round(us * 60) * 1000;
    if (key !== blueKey) { blueKey = key; blueMain.userData.redraw(ub, 'm' + Math.round(ub * 400)); brA.userData.redraw(us, 'a' + Math.round(us * 60)); brB.userData.redraw(us, 'b' + Math.round(us * 60)); }
    brA.visible = brB.visible = us > 0.01;
    const lp = ((t - tSys) * 0.22) % 1; bluePulse.visible = t > tSys + 0.3; const bp = sp.at(0.55 + 0.45 * lp); put(bluePulse, bp[0], bp[1], 0, 15, 0.8, 0.8); bluePulse.material.opacity = Math.sin(lp * Math.PI);
    // the phone: it rings and nobody answers; then it wakes; then the AI receptionist answers it
    const ring1 = tp >= S('customers’', 7) - 0.3 && tp < tBusier, ring2 = tp >= tAI - 0.15 && tp < tAnsP, ans = ramp(t, tAnsP, tAnsP + 0.25);
    const on = t < tBusier ? ramp(t, S('customers’', 7) - 0.45, S('customers’', 7) - 0.3) : t < tSys ? 1 - ramp(t, tBusier, tBusier + 0.25) : ramp(t, tSys, tSys + 0.3);
    H.phn.userData.redraw({ on, call: (t < tBusier + 0.3 || t >= tAI - 0.15) ? 1 : 0, ans: t >= tAI - 0.15 ? ans : 0, ph: (tp * 1.1) % 1 + tp * 0.3 }, [on.toFixed(2), tp.toFixed(3), ans.toFixed(2)].join());
    ringing(H.mk, ring1, tp); ringing(H.mkB, ring2, tp); H.phn.rotation.z = (ring1 || ring2) ? 0 : 0;
    // the laptop: the site wakes, the chat opens, a question, the reply types, the shop's cards hop in, a tick
    const cards = H.cards.map((m, k) => { const t0 = tOwn + k * 0.24, u = ramp(t, t0, t0 + 0.42, 'io'), sh = ramp(t, tSys + 0.1 + k * 0.08, tSys + 0.4 + k * 0.08, 'b'); m.visible = sh > 0.02 && u < 1;
      const hx = 538 + k * 30, hy = 1004 - k * 3, tx = LAP[0] + 160 + 28 + k * 30, ty = LAP[1] + LAP[3] - 8 - 172 + 132; put(m, lerp(hx, tx, u), lerp(hy, ty, u) - 130 * Math.sin(u * Math.PI), (k - 1) * 0.16 * (1 - u), 19 + k * 0.1, sh * lerp(0.9, 0.3, u), sh * lerp(0.9, 0.3, u)); return u >= 1 ? 1 : 0; });
    const nc = (cards[0] + cards[1] + cards[2]) / 3, st = { on: ramp(t, tSys, tSys + 0.3), open: ramp(t, tChat - 0.08, tChat + 0.3, 'o'), q: ramp(t, tWeb, tWeb + 0.2), a: ramp(t, tAnsC, tDay + 0.1, 'l'), cards: nc, tick: ramp(t, tInfo + 0.55, tInfo + 0.8, 'o') };
    H.lap.userData.redraw(st, Object.values(st).map((v) => v.toFixed(3)).join());
    const sky = t < tDay ? 1 - ramp(t, tDay - 0.3, tDay) : ramp(t, tDay + 0.12, tNgt + 0.3, 'io'); H.sky.userData.redraw(sky, sky.toFixed(3));
    H.lab1.flip(t, tChat + 0.12, tAnd - 0.1); H.lab2.flip(t, tAI - 0.02, tCa - 0.3); H.lab3.flip(t, tIn - 0.05, tCa - 0.3);
    const ur = ramp(t, tName, tName + 0.36, 'b'); H.reply.visible = ur > 0.02; H.reply.rotation.x = (1 - ur) * Math.PI / 2;
    const ul = ramp(t, tCa - 0.02, tCa + 0.5, 'b'); H.lock.visible = ul > 0.01; H.lock.rotation.x = (1 - ul) * Math.PI / 2;
  }

  // ---- camera (on ones): centre in world px, zoom
  const sh = HOME.shop, camKeys = [
    [0, [540, 960, 1.0]], [tTilt, [540, 956, 1.025]],
    [tTilt + 0.75, [540, 3000, 1.0]], [tCall - 0.1, [540, 3000, 1.0]], [tCall + 0.5, [468, 3120, 1.2]], [tRide, [466, 3112, 1.23]],
    [tArrive, [500, 985, 1.18]], [tA + 0.05, [500, 985, 1.18]], [tA + 0.75, [540, 935, 1.0], 'o'], [B(3) - 0.08, [540, 928, 1.05], 'l'],
    [B(3) + 0.72, [HOME.kitchen[0], 900, 1.15]], [tGo2, [HOME.kitchen[0] + 14, 900, 1.19], 'l'], [tGo2 + 0.6, [O.drive[0] + 520, 1050, 1.95]], [tDome + 0.3, [O.drive[0] + 524, 1048, 2.0], 'l'], [tNight + 0.55, [HOME.drive[0], 900, 1.13]], [tGo3, [HOME.drive[0] + 10, 900, 1.16], 'l'], [tGo3 + 0.6, [HOME.patio[0], 900, 1.15]], [tWhip, [HOME.patio[0] + 14, 900, 1.19], 'l'],
    [tWhip + 0.5, [604, 812, 2.86], 'o'], [B(5) - 0.05, [607, 810, 2.96], 'l'],
    [S('later', 5), [540, 930, 1.0]], [tTiers, [540, 925, 1.0]], [t100, [540, 890, 0.86]], [tCut - 0.001, [540, 886, 0.84], 'l'],
    [tCut, [HOME.stage[0], 960, 1.04], 's'], [tDown, [HOME.stage[0], 952, 1.12], 'l'],
    [tDown + 0.8, [sh[0], 2960, 1.0]], [tChat - 0.3, [sh[0], 2954, 1.03], 'l'], [tChat + 0.25, [sx0 + 340, sy0 + 836, 1.68]], [tAnd - 0.05, [sx0 + 342, sy0 + 832, 1.74], 'l'],
    [tAnd + 0.45, [sx0 + 772, sy0 + 836, 1.68]], [tCa - 0.1, [sx0 + 770, sy0 + 832, 1.74], 'l'], [tCa + 0.45, [sh[0], sy0 + 852, 1.1]], [DUR, [sh[0], sy0 + 846, 1.15], 'l'],
  ];
  const camT = tr(camKeys);
  function camera(i) {
    const t = i / FPS, v = camT(t), br = 1 + 0.004 * Math.sin(t * 0.9);
    return { x: v[0] + 3 * noise1(t * 0.35, 2), y: v[1] + 3 * noise1(t * 0.3, 7), zoom: v[2] * br, focus: 0 };
  }

  // ---- light: one look per place, blended by where the camera is
  const LOOK = {
    room: { key: 1.1, keyCol: [1, 0.94, 0.84], keyDir: [-0.3, 0.6, 0.74], amb: 0.92, ambCol: [0.74, 0.7, 0.84], prac: { x: 540, y: 330, z: 520, i: 0.9e6, col: [1, 0.86, 0.62] }, warm: 0.16, expo: 1, vig: 0.46 },
    town: { key: 0.56, keyCol: [0.72, 0.76, 1], keyDir: [0.4, 0.5, 0.76], amb: 0.7, ambCol: [0.5, 0.5, 0.92], prac: { x: 868, y: 2370, z: 420, i: 1.2e6, col: [1, 0.92, 0.75] }, warm: 0, expo: 1, vig: 0.5 },
    kitchen: { key: 1.12, keyCol: [1, 0.93, 0.8], keyDir: [-0.3, 0.6, 0.74], amb: 0.9, ambCol: [0.74, 0.72, 0.8], prac: { x: 1935, y: 460, z: 520, i: 0.8e6, col: [1, 0.86, 0.6] }, warm: 0.18, expo: 1, vig: 0.46 },
    drive: { key: 0.56, keyCol: [0.72, 0.76, 1], keyDir: [-0.4, 0.5, 0.76], amb: 0.66, ambCol: [0.5, 0.5, 0.92], prac: { x: 3070, y: 1040, z: 260, i: 0.04e6, col: [1, 0.84, 0.56] }, warm: 0, expo: 1, vig: 0.5 },
    patio: { key: 1.26, keyCol: [1, 0.97, 0.9], keyDir: [-0.3, 0.62, 0.72], amb: 1.0, ambCol: [0.78, 0.84, 0.92], prac: { x: 3960, y: 330, z: 520, i: 0.8e6, col: [1, 0.9, 0.66] }, warm: 0.1, expo: 1, vig: 0.4 },
    stage: { key: 0.5, keyCol: [1, 0.9, 0.78], keyDir: [0.05, 0.8, 0.6], amb: 0.36, ambCol: [0.52, 0.46, 0.74], prac: { x: -2440, y: 800, z: 560, i: 2.6e6, col: [1, 0.86, 0.66] }, warm: 0.1, expo: 1, vig: 0.62 },
    shop: { key: 0.66, keyCol: [0.84, 0.86, 1], keyDir: [-0.3, 0.6, 0.74], amb: 0.7, ambCol: [0.58, 0.62, 0.92], prac: { x: -2460, y: 2700, z: 560, i: 1.5e6, col: [1, 0.88, 0.7] }, warm: 0.02, expo: 1, vig: 0.5 },
  };
  const NUM = ['key', 'amb', 'warm', 'expo', 'vig'], VEC = ['keyCol', 'keyDir', 'ambCol'];
  let domeOn = 0, goldOn = 0;
  function lights(t) {
    const c = camT(t), w = {}; let sum = 0;
    for (const k in HOME) { const d = Math.hypot(c[0] - HOME[k][0], (c[1] - HOME[k][1]) * 0.6); w[k] = Math.pow(Math.max(0, 1 - d / 1250), 2); sum += w[k]; }
    if (sum < 1e-6) { let best = 'room', bd = 1e9; for (const k in HOME) { const d = Math.hypot(c[0] - HOME[k][0], c[1] - HOME[k][1]); if (d < bd) { bd = d; best = k; } } w[best] = 1; sum = 1; }
    const o = { prac: { x: 0, y: 0, z: 0, i: 0, col: [0, 0, 0] } }; for (const n of NUM) o[n] = 0; for (const v of VEC) o[v] = [0, 0, 0];
    for (const k in HOME) { const q = w[k] / sum; if (q <= 0) continue; const Lk = LOOK[k]; for (const n of NUM) o[n] += Lk[n] * q; for (const v of VEC) for (let j = 0; j < 3; j++) o[v][j] += Lk[v][j] * q; for (const n of ['x', 'y', 'z', 'i']) o.prac[n] += Lk.prac[n] * q; for (let j = 0; j < 3; j++) o.prac.col[j] += Lk.prac.col[j] * q; }
    o.prac.i += 0.13e6 * domeOn * (w.drive / sum || 0) + 1.6e6 * goldOn * (w.stage / sum || 0);
    // the close-up: the room dims and a pool of light finds the one who answers
    const sp = ramp(t, tWhip + 0.15, tWhip + 0.6) * (1 - ramp(t, B(5) - 0.1, B(5) + 0.5));
    if (sp > 0) { o.key *= 1 - 0.72 * sp; o.amb *= 1 - 0.58 * sp; const q = { x: 664, y: 806, z: 92, i: 4.4e4 }; for (const n in q) o.prac[n] = lerp(o.prac[n], q[n], sp); o.vig = lerp(o.vig, 0.6, sp); }
    // the blackout before the lesson, and the spot that finds the stage
    o.expo *= t < tCut ? 1 - ramp(t, tCut - 0.34, tCut - 0.04) : ramp(t, tCut, tCut + 0.6, 'o');
    return o;
  }

  function stageAll(i) {
    const t = i / FPS, tp = Math.floor(i / 2) * 2 / FPS, c = camT(t);
    const x = c[0], y = c[1];
    R.show(x > -900 && x < 2300 && y < 2500); T.show(x > -900 && x < 1800 && y > 1300); K.show(x > 760 && x < 3250); D.show(x > 1950 && x < 4400); Pt.show(x > 3100); L.show(x < -1200 && y < 2500); Sh.show(x < -1200 && y > 1400);
    Wd.visible = c[0] > -1200; W2.visible = !Wd.visible;
    if (Wd.visible) { ride(t); const taut = t >= tWhip - 0.02 && t < tWhip + 0.6; tautCord.visible = taut; floorCord.visible = !taut; }
    if (R.L[0].visible) room(t, tp); if (T.L[0].visible) town(t, tp); if (K.L[0].visible) kitchen(t, tp); domeOn = D.L[0].visible ? drive(t, tp) : 0; if (Pt.L[0].visible) patio(t, tp);
    goldOn = L.L[0].visible ? stage(t, tp) : 0; if (Sh.L[0].visible) shop(t, tp);
    return {};
  }
  return { stage: stageAll, camera, lights };
}
