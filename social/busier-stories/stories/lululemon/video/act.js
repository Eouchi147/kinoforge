// act.js: the direction of "Up a flight of stairs". Every channel is a pure function of time, keyed to the words of
// timeline.json (looked up by text and beat; a missing word throws), so a re-voiced narration re-times everything.
//
// GRAMMAR: one paper street, one narrow house in cutaway. The house's two facade flats hang on strings: they fly out to
// open the house and drop back in to hide it. The camera cranes up and down the house (street, stairs, shop) instead
// of changing sets; the hour changes the light (night rain, grey day, dawn and dusk, sun, night).
//  B0 hook    night rain. Frame 0: the closed house between lit neighbours, warm blinds upstairs, umbrellas passing.
//             "hidden": the upper flat flies out (a quiet shop, one staffer waiting); "flight": the lower flat flies out
//             (the drab stairs, a bare bulb); the camera tilts down the stairs; "few people walked in": passers-by
//             walk past the stairs, one glances up and walks on.
//  B1         grey day upstairs. "Chip Wilson" card drops on the founder at his cutting table; he cuts cloth on
//             "founded"; the hand-lettered "Lululemon" sign drops on the wall; on "Vancouver" the camera cranes out to
//             the whole city under the mountains, a "Vancouver" banner and a "1998" card fly in.
//  B2         the flats drop back in: a grey street. "West 4th Avenue" sign folds up from the sidewalk; push on the
//             plain door; "up a drab flight of stairs": the flats fly out, the bulb flickers on, tilt up the stairs.
//  B3         the empty shop: the staffer sighs ("Sales were low"), then wheels a rack of samples down the stairs and
//             out of the door; the lower flat drops: the rack stands outside the plain door, at the bottom of the stairs.
//  B4         dawn in the windows ("mornings"), dusk and lamps ("evenings"); the racks are pushed aside, the teacher
//             comes up the stairs, mats unroll ("yoga"), the class raises arms ("classes"), tree pose ("right in the shop").
//  B5         sun. People with rolled mats come up the stairs ("came for class"); upstairs one holds a top against
//             herself ("saw the clothes"); then the stairs are full: they came back with friends.
//  B6 lesson  night, the flats drop in: the house is hidden, passers-by miss it ("cannot find you"); the windows light,
//             the door opens and a mat unrolls across the sidewalk ("a reason"); they turn and come to the door.
//  B7 Busier  pan along the night street to a present-day studio and shop; a paper phone rises on its rod and searches;
//             the studio lights ("studio"); the phone shows its website ("website"), a "Google profile" card drops and
//             ticks complete ("completed"), online booking picks a time ("booking"), "Booked" ("book on the spot"); the
//             Busier lockup rolls down on a paper blind on "busier.ca" and holds to the end.
// Puppets and props are sampled on twos; camera, light and flats on ones.
import * as THREE from 'three';
import { clamp, lerp, noise1, rng, put } from './paper.js';
import { FLOOR, UP, STAIR, stairY, buildWorld, buildEnd, LAYERS, foldFlap, placeHang, poseRack, poseMat } from './world.js';
import { makePerson } from './puppet.js';

export const EASE = { io: (u) => u * u * (3 - 2 * u), o: (u) => 1 - Math.pow(1 - u, 3), i: (u) => u * u * u, l: (u) => u,
  b: (u) => { const c = 1.7; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); } };
export const ramp = (t, a, b, e = 'io') => EASE[e](clamp((t - a) / Math.max(1e-6, b - a)));
export const settle = (t, t0, amp = 1, f = 18, k = 6) => (t < t0 ? 0 : amp * Math.exp(-(t - t0) * k) * Math.sin((t - t0) * f));
const blink = (t, seed) => { const p = 3.1 + (seed % 3) * 0.7, u = ((t + seed * 1.37) % p); return u < 0.1 ? 0.95 : 0.12; };
const mixA = (a, b, u) => a.map((v, k) => lerp(v, b[k], u));
// keyed track: [[t, value(s), ease], ...]
export function tr(keys) { keys = keys.slice().sort((a, b) => a[0] - b[0]); return (t) => { if (t <= keys[0][0]) return keys[0][1]; for (let j = 1; j < keys.length; j++) if (t < keys[j][0]) { const [ta, va] = keys[j - 1], [tb, vb, e = 'io'] = keys[j]; const u = EASE[e](clamp((t - ta) / Math.max(1e-6, tb - ta))); return Array.isArray(vb) ? vb.map((v, k) => lerp(va[k], v, u)) : lerp(va, vb, u); } return keys[keys.length - 1][1]; }; }

const SC = 0.52; // puppet scale on this street

export function buildAct(TL, { FPS }) {
  // ---- the words (by text and beat; a word that is not there stops the film loudly)
  const norm = (s) => String(s).toLowerCase().replace(/[^a-z0-9]/g, '');
  const W = (text, beat, n = 0) => { const t = norm(text); let k = 0; for (const w of TL.words) if (w.beat === beat && norm(w.w) === t) { if (k++ === n) return w; } const msg = `act.js: word "${text}" (#${n}) not found in beat ${beat} of timeline.json`; console.error(msg); throw new Error(msg); };
  const S = (text, beat, n) => W(text, beat, n).start;
  const B = (i) => TL.beats[i].start, DUR = TL.duration, NB = TL.beats.length;
  if (NB !== 8) throw new Error('act.js: expected 8 beats, timeline has ' + NB);

  const H = buildWorld(); buildEnd(H);
  // ---- the people (generic paper figures)
  const SPEC = {
    founder: { build: 'tall', skin: 'a', head: 'long', hair: 'short', hairCol: [176, 140, 96], top: [58, 96, 72], topKind: 'fleece', bottom: [176, 156, 118], shoe: [90, 64, 44] },
    staff: { build: 'slim', skin: 'b', head: 'round', hair: 'bun', hairCol: [44, 32, 28], top: [40, 40, 46], topKind: 'long', bottom: [74, 76, 84], shoe: [40, 40, 44] },
    p3: { build: 'mid', skin: 'c', head: 'long', hair: 'beanie', hairCol: [30, 24, 22], hat: [176, 64, 52], top: [44, 58, 92], topKind: 'coat', bottom: [52, 70, 108], shoe: [70, 54, 40] },
    p4: { build: 'slim', skin: 'a', head: 'round', hair: 'bob', hairCol: [120, 70, 40], top: [232, 190, 60], topKind: 'coat', bottom: [36, 36, 40], shoe: [180, 60, 50] },
    p5: { build: 'slim', skin: 'd', head: 'round', hair: 'long', hairCol: [26, 20, 20], top: [222, 88, 76], topKind: 'tee', bottom: [140, 142, 150], shoe: [236, 232, 220] },
    teacher: { build: 'slim', skin: 'b', head: 'long', hair: 'pony', hairCol: [70, 44, 30], top: [52, 140, 142], topKind: 'tank', bottom: [110, 62, 104], shoe: [214, 200, 186] },
    p7: { build: 'mid', skin: 'd', head: 'round', hair: 'curly', hairCol: [24, 20, 20], top: [150, 152, 160], topKind: 'hoodie', bottom: [40, 46, 60], shoe: [230, 226, 214] },
    p8: { build: 'slim', skin: 'a', head: 'long', hair: 'bun', hairCol: [176, 80, 40], top: [62, 112, 76], topKind: 'coat', bottom: [58, 52, 60], shoe: [60, 50, 46] },
  };
  const PP = {}; let pid = 1;
  for (const k in SPEC) { const g = new THREE.Group(); g.scale.set(SC, SC, 0.5); LAYERS.mid.add(g); const pup = makePerson((m) => g.add(m), { id: pid++, dir: 1, ...SPEC[k] }); PP[k] = { g, pup, k, seed: pid }; }
  const LEG = (P) => P.pup.s.thigh + P.pup.s.shin;
  // pose builders: world in, puppet-local out (the group is scaled by SC about the origin)
  const stand = (P, x, gy, o = {}) => { const d = P.pup.dir, X = x / SC, G = gy / SC, hy = G - 26 - LEG(P) * 0.975;
    return { hip: [X, hy], spine: 0.02, head: 0, lid: 0.12, mouth: 'smile', legN: { foot: [X + d * 16, G - 25] }, legF: { foot: [X - d * 16, G - 27] }, armN: { hand: [X + d * 22, hy + 34] }, armF: { hand: [X - d * 8, hy + 30] }, ...o }; };
  const walk = (P, x, gyFn, dist, o = {}) => { // no-slip step cycle: each foot plants for half a cycle, swings for the other half
    const d = P.pup.dir, A = 34, c = dist / SC / (4 * A), X = x / SC; const feet = [];
    for (const k of [0, 1]) { let u = (c + k * 0.5) % 1; if (u < 0) u += 1; const off = u < 0.5 ? A * (1 - 4 * u) : -A + 4 * A * (u - 0.5), lift = u < 0.5 ? 0 : 20 * Math.sin((u - 0.5) * 2 * Math.PI); const fx = x + d * off * SC; feet.push([fx / SC, gyFn(fx) / SC - 25 - lift, gyFn(fx) / SC]); }
    const gAvg = (feet[0][2] + feet[1][2]) / 2, hy = Math.min(gAvg, Math.max(feet[0][2], feet[1][2]) + 0) - 26 - LEG(P) * 0.95 + 3 * Math.cos(4 * Math.PI * c);
    const sw = Math.sin(2 * Math.PI * c);
    return { hip: [X, hy], spine: 0.06, head: 0, lid: 0.12, mouth: 'smile', legN: { foot: [feet[0][0], feet[0][1]] }, legF: { foot: [feet[1][0], feet[1][1]] }, armN: { hand: [X + d * (10 + 30 * sw), hy + 36] }, armF: { hand: [X - d * (10 + 26 * sw), hy + 34] }, ...o };
  };
  const L = (p) => [p[0] / SC, p[1] / SC];
  const show = (P, pose, z, f2, d) => { P.pup.dir = d; P.g.visible = true; P.g.position.z = z; P.pup.apply(pose, f2 + P.seed * 7); for (const m of P.g.children) m.renderOrder = z + 0.5 * m.position.z; P.z = z; };
  const handW = (P, side = 'N') => [P.pup.hand[side].x * SC, P.pup.hand[side].y * SC, P.pup.hand[side].r];
  // the path into the shop: sidewalk from the right to the door, up the stairs, then right along the shop floor
  const PATH = { x0: 1400, door: STAIR.x0, top: STAIR.x0 - STAIR.run * STAIR.n };
  const segA = PATH.x0 - PATH.door, segB = PATH.door - PATH.top;
  const along = (dd) => { if (dd < segA) return { x: PATH.x0 - dd, gy: FLOOR, dir: -1, out: true }; if (dd < segA + segB) { const x = PATH.door - (dd - segA); return { x, gy: stairY(x), dir: -1, out: false }; } return { x: PATH.top + (dd - segA - segB), gy: UP, dir: 1, out: false }; };
  const gyAt = (dd) => (x) => (dd < segA ? FLOOR : dd < segA + segB ? stairY(x) : UP);
  const walker = (P, dd, f2, extra = {}, zIn = 6, zOut = 42) => { const a = along(dd); P.pup.dir = a.dir; const o = walk(P, a.x, gyAt(dd), dd, extra); show(P, o, a.out ? zOut : zIn, f2, a.dir); return a; };
  const carryMat = (P, m, f2) => { const h = handW(P, 'N'); put(m, h[0] + P.pup.dir * 16, h[1] - 6, 0.05 * P.pup.dir, null, 0.72, 0.72); m.position.z = P.z + 12; m.renderOrder = P.z + 12; m.visible = true; };
  const umb = (P, u, us = 0.62) => { const h = handW(P, 'N'); u.position.set(h[0], -(h[1] - 100 * us), P.z + 12.5); u.scale.set(us, us, 1); u.rotation.z = -0.06 * P.pup.dir; u.visible = true; for (const m of u.userData.parts) m.renderOrder = P.z + 12.5 + m.position.z; };
  const umbPose = (P, o) => { const d = P.pup.dir; o.armN = { hand: [o.hip[0] + d * 34, o.hip[1] - 150], rotW: -1.4 * d, shape: 'fist', grip: true, bend: 1 }; return o; };

  // ---- cue times (all from words)
  const T = {
    first: S('first', 0), hidden: S('hidden', 0), up0: S('up', 0), flight0: S('flight', 0), stairs0: S('stairs', 0), few: S('few', 0), people0: S('people', 0), walked: S('walked', 0),
    chip: S('Chip', 1), founded: S('founded', 1), lulu: S('lululemon', 1), van: S('Vancouver', 1), y98: S('1998', 1),
    the2: S('The', 2), west: S('West', 2), plain: S('plain', 2), door: S('door', 2), up2: S('up', 2), drab: S('drab', 2), flight2: S('flight', 2), stairs2: S('stairs', 2),
    sales: S('Sales', 3), low: S('low', 3), staff: S('Staff', 3), put: S('put', 3), rack: S('rack', 3), samples: S('samples', 3), at3: S('at', 3), bottom: S('bottom', 3), stairs3: S('stairs', 3),
    morn: S('mornings', 4), even: S('evenings', 4), racks: S('racks', 4), pushed: S('pushed', 4), aside: S('aside', 4), teacher: S('teacher', 4), yoga: S('yoga', 4), classes: S('classes', 4), right: S('right', 4), shop4: S('shop', 4),
    people5: S('People', 5), class5: S('class', 5), saw: S('saw', 5), clothes: S('clothes', 5), came2: S('came', 5, 1), friends: S('friends', 5), shop5: S('shop', 5),
    lesson: S('lesson', 6), cannot: S('cannot', 6), find6: S('find', 6), give: S('give', 6), reason: S('reason', 6), come: S('come', 6),
    search: S('search', 7), studio: S('studio', 7), busier: S('Busier', 7), website: S('website', 7), shows: S('shows', 7), google: S('Google', 7), profile: S('profile', 7), completed: S('completed', 7),
    online: S('online', 7), booking: S('booking', 7), book: S('book', 7), spot: S('spot', 7), ca: S('busierca', 7),
  };
  // scene boundaries: each cut lands a few frames before its beat's first word
  const CUT = [0, Math.min(B(1), T.chip) - 0.12, B(2) - 0.12, B(3) - 0.1, B(4) - 0.1, B(5) - 0.1, B(6) - 0.15, B(7) - 0.1, DUR + 1];
  const sceneOf = (t) => { let k = 0; for (let j = 1; j < 8; j++) if (t >= CUT[j]) k = j; return k; };

  // ---- the flats (on ones): fly = px the flat has been lifted
  const FLY = 1500;
  const flyOut = (t, t0, d = 0.6) => FLY * ramp(t, t0, t0 + d, 'io');
  const dropIn = (t, t0, d = 0.5) => FLY * (1 - ramp(t, t0, t0 + d, 'i')) - settle(t, t0 + d, 16, 16, 6);
  function flats(t, k) {
    let g = 0, u = 0;
    if (k === 0) { u = flyOut(t, T.hidden - 0.06); g = flyOut(t, T.flight0 - 0.12); }
    else if (k === 1) { u = FLY; g = FLY; }
    else if (k === 2) { g = t < T.up2 - 0.05 ? dropIn(t, CUT[2] - 0.05, 0.45) : flyOut(t, T.up2 - 0.05, 0.55); u = t < T.flight2 ? dropIn(t, CUT[2], 0.45) : flyOut(t, T.flight2, 0.6); }
    else if (k === 3) { u = FLY; g = dropIn(t, T.bottom - 0.05, 0.45); }
    else if (k === 4) { u = FLY; g = 0; }
    else if (k === 5) { u = FLY; g = FLY; }
    else if (k >= 6) { u = k === 6 ? dropIn(t, CUT[6] - 0.05, 0.45) : 0; g = k === 6 ? dropIn(t, CUT[6], 0.45) : 0; }
    H.facU.position.y = u; H.facG.position.y = g; H.facU.visible = u < FLY - 1; H.facG.visible = g < FLY - 1;
    return { u, g };
  }

  // ---- the hour (sky, windows, glows, rain) per scene
  const MOOD = {
    night: { sky: [34, 42, 84], stars: 1, win: 1, city: 1, refl: 0.6, lamp: 1, cloud: [70, 76, 104], rain: 1 },
    grey: { sky: [176, 186, 200], stars: 0, win: 0.25, city: 0.1, refl: 0.35, lamp: 0.2, cloud: [200, 204, 212], rain: 0.6 },
    clear: { sky: [196, 206, 218], stars: 0, win: 0.15, city: 0, refl: 0.2, lamp: 0, cloud: [236, 236, 240], rain: 0 },
    sun: { sky: [120, 178, 232], stars: 0, win: 0.1, city: 0, refl: 0.15, lamp: 0, cloud: [250, 250, 252], rain: 0 },
  };
  const moodAt = (t, k) => {
    if (k === 0) return MOOD.night;
    if (k === 1) { const u = ramp(t, T.van - 0.2, T.van + 0.8); const o = {}; for (const q in MOOD.grey) o[q] = Array.isArray(MOOD.grey[q]) ? mixA(MOOD.grey[q], MOOD.clear[q], u) : lerp(MOOD.grey[q], MOOD.clear[q], u); o.rain = 0; return o; }
    if (k === 2 || k === 3) return { ...MOOD.grey, rain: k === 2 ? 0.6 : 0.4 * ramp(t, T.at3, T.bottom) };
    if (k === 4 || k === 5) return MOOD.sun;
    return { ...MOOD.night, rain: k === 7 ? 0.55 : 0.85 };
  };
  // the window sky upstairs: dawn, day, dusk (u: 0 night, 1 dawn, 2 day)
  const DAWN = [255, 176, 136], DUSK = [70, 66, 128], DAYW = [176, 214, 240], GREYW = [190, 198, 210];
  function hour(t, k, fl) {
    const m = moodAt(t, k);
    H.sky.material.color.setRGB(...m.sky.map((v) => v / 255)); H.stars.material.opacity = m.stars; H.stars.visible = m.stars > 0.01;
    H.towerLights.material.opacity = m.city; H.towerLights.visible = m.city > 0.01;
    H.clouds.forEach((c) => { c.material.color.setRGB(...m.cloud.map((v) => v / 255)); c.position.x = c.userData.x0 + 40 * Math.sin(t * 0.07 + c.userData.k) + (k === 1 ? 260 * ramp(t, T.van, T.van + 1.5) * (c.userData.k % 2 ? 1 : -1) : 0); });
    placeHang(H.moon, 870, k === 0 || k >= 6 ? 140 + 6 * Math.sin(t * 0.4) : -3000, 0.04 * Math.sin(t * 0.5));
    placeHang(H.sun, 900, k === 4 || k === 5 ? -200 + 8 * Math.sin(t * 0.5) : (k === 1 ? lerp(800, -250, ramp(t, T.van, T.van + 1.6, 'o')) : -3000), 0.02 * Math.sin(t * 0.6));
    H.leftWins.forEach((w) => { w.material.opacity = w.userData.on ? m.win : 0; w.visible = w.userData.on && m.win > 0.02; });
    H.rightWins.forEach((w) => { w.material.opacity = w.userData.on ? m.win : 0; w.visible = w.userData.on && m.win > 0.02; });
    H.leftShop.material.color.setScalar(lerp(0.75, 1.05, m.win));
    H.refl.material.opacity = m.refl * (0.85 + 0.15 * Math.sin(t * 3.3)); H.refl.visible = m.refl > 0.02;
    H.lampHead.material.color.setScalar(lerp(0.6, 1.1, m.lamp)); H.lampPool.material.opacity = 0.16 * m.lamp; H.lampPool.visible = m.lamp > 0.05;
    // the warm blinds upstairs (facade windows): lit at night, dark when the house is "hidden" in the lesson until a reason is given
    let fw = k === 0 ? 1 : k === 6 ? ramp(t, T.give - 0.1, T.reason) : k === 7 ? 1 : 0.35;
    H.facWin.forEach((w, j) => { w.material.color.setScalar(lerp(0.18, 1.0, fw) * (0.97 + 0.03 * Math.sin(t * 5 + j))); });
    // the window sky inside the shop
    let ws = GREYW, sunY = 900, moonY = 900;
    if (k === 0 || k === 6 || k === 7) { ws = [40, 46, 90]; moonY = 600; }
    if (k === 1) ws = mixA(GREYW, DAYW, ramp(t, T.van - 0.3, T.van + 0.5));
    if (k === 4) { const a = ramp(t, T.morn - 0.15, T.morn + 0.45), b = ramp(t, T.even - 0.1, T.even + 0.45), c2 = ramp(t, T.classes - 0.1, T.classes + 0.4), d2 = ramp(t, T.right, T.right + 0.45);
      const dayness = a * (1 - b) + c2 * (1 - d2); ws = mixA(mixA([30, 34, 70], DAWN, a * (1 - b)), DUSK, b * (1 - c2)); if (c2 > 0) ws = mixA(ws, DAWN, c2 * (1 - d2)); if (d2 > 0) ws = mixA(ws, DUSK, d2);
      sunY = lerp(820, 600, dayness); moonY = lerp(820, 590, (b * (1 - c2)) + d2 * 1); H.dayness = dayness; }
    if (k === 5) { ws = DAYW; sunY = 580; }
    H.winSky.material.color.setRGB(...ws.map((v) => v / 255));
    put(H.winSun, 790, sunY + 3 * Math.sin(t), 0, -33.8); put(H.winMoon, 420, moonY + 3 * Math.sin(t * 0.8), 0, -33.7);
    H.winRain.material.opacity = (k === 1 ? 0.6 * (1 - ramp(t, T.van, T.van + 1)) : k === 3 ? 0.5 : k === 0 ? 0.4 : 0); H.winRain.visible = H.winRain.material.opacity > 0.01; H.winRain.position.y = -((t * 140) % 40);
    // the pendant lamps upstairs
    const lampOn = k === 0 || k === 6 || k === 7 ? 1 : k === 4 ? 1 - (H.dayness || 0) * 0.85 : k === 1 || k === 3 ? 0.55 : 0.3;
    H.lamps.forEach((l, j) => { l.material.color.setScalar(lerp(0.5, 1.15, lampOn) * (1 + 0.02 * Math.sin(t * 9 + j))); }); H.lampCone.forEach((c) => { c.material.opacity = 0.16 * lampOn; c.visible = lampOn > 0.05; });
    return m;
  }
  // rain: streaks around wherever the camera looks; the front layer ones are soft (out of focus)
  function rain(t, cam, amt) {
    const vw = 1080 / cam.zoom * 1.3, vh = 1920 / cam.zoom * 1.3;
    H.rain.forEach((m, j) => { const [a, b, c] = m.userData.r; const on = amt > a * 0.999; m.visible = on; if (!on) return;
      const sp = 1.6 + c; let wx = cam.x + (a - 0.5) * vw - 60 * t * 0.0, wy = cam.y + ((((b + t * sp * 0.9) % 1) + 1) % 1 - 0.5) * vh; wx += (wy - cam.y) * -0.12;
      if (m.userData.front) { const s = LAYERS.front.scale.x; wx = (wx - 540 * (1 - s)) / s; wy = (wy - 1000 * (1 - s)) / s; }
      m.position.x = wx; m.position.y = -wy; m.material.opacity = (m.userData.front ? 0.35 : 0.55) * Math.min(1, amt * 1.4); });
  }

  // ---- props reset each frame
  const hideAll = () => {
    for (const k in PP) PP[k].g.visible = false;
    for (const m of H.rolled) m.visible = false; for (const u of H.umbrellas) u.visible = false; H.held.visible = false;
    H.table.visible = false; H.sign.visible = false; H.cardChip.visible = false; H.banner.visible = false; H.year.visible = false;
    H.mats.forEach((m) => { m.g.visible = false; }); H.welcome.g.visible = false; H.racks.forEach((r) => { r.g.visible = true; });
    H.phone.visible = false; H.pin.visible = false; H.profile.visible = false; H.blind.visible = false; H.doorGlow.visible = false;
    foldFlap(H.signF, -Math.PI / 2); foldFlap(H.bookedF, -Math.PI / 2); H.doorG.rotation.y = 0;
    H.bulb.material.color.setScalar(0.25); H.bulbHalo.visible = false; H.salonGlow.material.opacity = 0; H.salonGlow.visible = false;
  };
  const drop = (t, tl, y1, d = 0.3) => lerp(y1 - 1200, y1, ramp(t, tl - d, tl, 'i')) - settle(t, tl, 18, 15, 5);
  const sway = (t, tl, a = 0.04) => a * Math.sin((t - tl) * 2.1) * Math.exp(-Math.max(0, t - tl) * 0.7) + 0.006 * Math.sin(t * 1.2);
  const bulb = (t, on) => { const fl = on <= 0 ? 0 : on < 1 ? ((Math.floor(t * 30) * 7919) % 5 > 1 ? 1 : 0.2) : 1; H.bulb.material.color.setScalar(lerp(0.25, 1.0, fl)); H.bulbHalo.visible = fl > 0.5; H.bulbHalo.material.opacity = 0.55 * fl; const sw = 0.05 * Math.sin(t * 1.7); H.bulbCord.rotation.z = -sw; put(H.bulb, 470 + Math.sin(sw) * 98, 1110, 0, -19.9); put(H.bulbHalo, 470 + Math.sin(sw) * 98, 1110, 0, -21); };
  const racksHome = (t, kick = 0) => { poseRack(H.racks[0], 340, UP, t, kick); poseRack(H.racks[1], 680, UP, t + 1, kick); H.racks[0].g.position.z = -8; for (const it of H.racks[0].items) it.m.renderOrder = -8 + it.m.position.z; };
  const setRackZ = (R, z) => { R.g.position.z = z; R.g.traverse((m) => { if (m.isMesh) m.renderOrder = z + m.position.z; }); };

  // ================================================================ the scenes
  function scene0(t, tp, f2) { // night: hidden up a flight of stairs; few people walked in
    racksHome(t); bulb(t, ramp(t, T.flight0, T.flight0 + 0.3) > 0.99 ? 1 : ramp(t, T.flight0, T.flight0 + 0.3) > 0 ? 0.5 : 0);
    const st = PP.staff, sx = 720; const o = stand(st, sx, UP, { mouth: 'flat', lid: blink(tp, 2), spine: 0.04 + 0.01 * Math.sin(tp * 1.4), head: 0.1, look: [...L([300, 1000]), 1] }); o.armN = { hand: L([sx - 30, UP - 170]), rotW: 0.4, bend: 1 }; o.armF = { hand: L([sx + 6, UP - 172]), rotW: -0.3, bend: 1 }; show(st, o, 2, f2, -1);
    // passers-by with umbrellas: one walks right past the frame, one comes the other way and glances at the stairs
    const p5x = 300 + 190 * tp, p3x = 760 - 250 * (tp - T.people0), p4x = 1180 - 240 * (tp - T.walked);
    const pass = (P, x, d, u, look) => { P.pup.dir = d; const oo = umbPose(P, walk(P, x, () => FLOOR, Math.abs(x), { mouth: 'flat', lid: blink(tp, P.seed) })); if (look) { oo.look = [...L(look), 1]; oo.head = -0.18; } P.pup.dir = d; show(P, oo, 42, f2, d); umb(P, u); };
    if (p5x < 1500) pass(PP.p5, p5x, 1, H.umbrellas[3]);
    const glance = tp > T.few - 0.2 && tp < T.walked + 0.4;
    if (p3x < 1500 && p3x > -300) pass(PP.p3, p3x, -1, H.umbrellas[0], glance ? [520, 1050] : null);
    if (p4x < 1500 && p4x > -300) pass(PP.p4, p4x, -1, H.umbrellas[1]);
  }
  function scene1(t, tp, f2) { // grey day upstairs: Chip Wilson founded Lululemon; then Vancouver, 1998
    racksHome(t); bulb(t, 0.0);
    H.table.visible = true; H.table.position.set(570, -(UP - 206), 0);
    const P = PP.founder, x = 390, cut = ramp(tp, T.founded - 0.1, T.founded + 0.5);
    const o = stand(P, x, UP, { mouth: tp > T.lulu ? 'grin' : 'smile', lid: blink(tp, 5), spine: 0.12, head: 0.12, look: [...L([600, UP - 230]), 1] });
    const snip = Math.abs(Math.sin(cut * Math.PI * 3)) * (cut > 0 && cut < 1 ? 1 : 0);
    o.armN = { hand: L([480 + 60 * cut, UP - 236]), rotW: -1.5, shape: 'fist', grip: true, bend: 1 }; o.armF = { hand: L([520, UP - 214]), rotW: -1.6, bend: 1 };
    if (tp > T.lulu - 0.1) { const u = ramp(tp, T.lulu - 0.1, T.lulu + 0.25, 'o'); o.armF = { hand: L([lerp(520, 560, u), lerp(UP - 214, UP - 360, u)]), rotW: -2.6, shape: 'open', bend: 1 }; o.look = [...L([600, 500]), 1]; o.head = -0.2 * u; }
    show(P, o, 2, f2, 1);
    const h = handW(P, 'N'); const tx = h[0] - 560, ty = h[1] - (UP - 206);
    H.scBlade.forEach((m, j) => { put(m, tx + 8, ty - 4, (j ? 1 : -1) * (0.08 + 0.3 * snip), -5.5 + j * 0.1); m.position.z = 13 + j * 0.1; m.renderOrder = 13 + j * 0.1; });
    put(H.cloth, 40 + 30 * cut, -12 - 4 * cut, 0.04 * cut, -5.7);
    placeHang(H.cardChip, 450, drop(tp, T.chip + 0.25, 440), sway(tp, T.chip + 0.25)); H.cardChip.visible = tp > T.chip - 0.1 && tp < T.van + 0.6;
    placeHang(H.sign, 610, drop(tp, T.lulu + 0.18, 565), sway(tp, T.lulu + 0.18, 0.03)); H.sign.visible = tp > T.lulu - 0.15;
    placeHang(H.banner, 540, drop(tp, T.van + 0.35, -620, 0.4), sway(tp, T.van + 0.35, 0.03), 1.55); H.banner.visible = tp > T.van - 0.1;
    placeHang(H.year, 540, drop(tp, T.y98 + 0.12, -340, 0.35), sway(tp, T.y98 + 0.12, 0.05), 1.6); H.year.visible = tp > T.y98 - 0.3;
  }
  function scene2(t, tp, f2, fl) { // a grey street: West 4th Avenue, a plain door, a drab flight of stairs
    racksHome(t); bulb(t, tp > T.drab + 0.35 ? 1 : tp > T.drab ? 0.5 : 0);
    foldFlap(H.signF, lerp(-Math.PI / 2, 0, ramp(tp, T.west - 0.12, T.west + 0.3, 'b')) + 0.02 * Math.sin(tp * 2));
    placeHang(H.banner, 540, -620 - FLY * ramp(t, CUT[2], CUT[2] + 0.5, 'i'), 0, 1.55); H.banner.visible = t < CUT[2] + 0.5;
    placeHang(H.year, 540, -340 - FLY * ramp(t, CUT[2], CUT[2] + 0.5, 'i'), 0, 1.6); H.year.visible = t < CUT[2] + 0.5;
    const p4x = -150 + 210 * (tp - CUT[2]); PP.p4.pup.dir = 1; const o = umbPose(PP.p4, walk(PP.p4, p4x, () => FLOOR, p4x + 200, { mouth: 'flat', lid: blink(tp, 3) })); PP.p4.pup.dir = 1; if (p4x < 1400) { show(PP.p4, o, 42, f2, 1); umb(PP.p4, H.umbrellas[1]); }
    const st = PP.staff, sx = 720; const os = stand(st, sx, UP, { mouth: 'flat', lid: blink(tp, 2), spine: 0.05, look: [...L([300, 1050]), 1] }); show(st, os, 2, f2, -1);
  }
  // the rack of samples: down the stairs (tilted along them, bumping on each step), then out of the door
  const rackDown = (t) => { const u = ramp(t, T.rack - 0.05, T.at3 - 0.05, 'l'), x = lerp(PATH.top + 20, PATH.door - 10, u); const yy = stairY(x) + 6 * Math.abs(Math.sin(u * STAIR.n * Math.PI)); return { x, y: yy, rot: u > 0 && u < 1 ? 0.55 : 0 }; };
  function scene3(t, tp, f2) { // sales were low; staff put a rack of samples at the bottom of the stairs
    poseRack(H.racks[1], 680, UP, t + 1);
    bulb(t, 1);
    const R = H.racks[0], st = PP.staff;
    let rx = 340, ry = UP, rr = 0, rz = -8;
    const go = ramp(tp, T.staff + 0.1, T.rack - 0.1);
    if (tp < T.rack - 0.05) { rx = lerp(340, PATH.top + 20, go); }
    else if (tp < T.at3 - 0.05) { const p = rackDown(tp); rx = p.x; ry = p.y; rr = p.rot; }
    else { rx = lerp(PATH.door - 10, 640, ramp(tp, T.at3 - 0.05, T.bottom - 0.1)); ry = FLOOR; rz = 34.6; }
    poseRack(R, rx, ry, t, tp > T.rack - 0.1 && tp < T.bottom + 0.6 ? 0.25 : 0.02, rr); setRackZ(R, rz);
    // the staffer
    let o, d = -1, z = 2;
    if (tp < T.staff) { const sx = 740; o = stand(st, sx, UP, { mouth: tp > T.low ? 'frown' : 'flat', lid: Math.max(blink(tp, 2), tp > T.low ? 0.45 : 0.15), spine: 0.08 + 0.1 * ramp(tp, T.low - 0.1, T.low + 0.3), head: 0.2, look: [...L([300, 1000]), 0.6] }); o.armN = { headRel: [40, 20], rot: 0.3, shape: 'fist', bend: 1 }; o.armF = { hand: L([sx + 50, UP - 170]), rotW: -0.3, bend: 1 }; }
    else if (tp < T.rack - 0.05) { const x = lerp(740, rx + 130, ramp(tp, T.staff, T.staff + 0.5)); o = walk(st, x, () => UP, x, { mouth: 'flat' }); o.armN = { hand: L([rx + 112, UP - 200]), rotW: 1.6, shape: 'fist', grip: true, bend: 1 }; o.look = [...L([rx - 100, UP - 100]), 1]; }
    else if (tp < T.at3 + 0.2) { const x = Math.min(rx + 110 - (rx > PATH.door - 40 ? 0 : 0), PATH.door + 40) - 100 + 100 * 0; const sx2 = Math.max(PATH.top + 10, rx - 150); o = walk(st, sx2, stairY, sx2, { mouth: 'o' }); o.spine = 0.0; d = 1; o.armN = { hand: L([rx - 60, ry - 260]), rotW: -1.6, shape: 'fist', grip: true, bend: 1 }; o.look = [...L([rx + 60, ry - 100]), 1]; z = 6; }
    else { const x = lerp(PATH.door - 120, 860, ramp(tp, T.at3 + 0.2, T.bottom + 0.1)); o = x < 858 ? walk(st, x, (q) => (q > PATH.door ? FLOOR : stairY(q)), x) : stand(st, 860, FLOOR, { mouth: 'smile', lid: blink(tp, 2) }); d = tp > T.bottom + 0.2 ? -1 : 1; o.look = [...L([640, FLOOR - 220]), 1]; if (tp > T.stairs3) { o.armN = { hand: L([830, FLOOR - 170]), rotW: 0.3, bend: 1 }; } z = 42; }
    show(st, o, z, f2, d);
    if (tp > T.stairs3 - 0.4) { const p3x = 1250 - 260 * (tp - T.stairs3 + 0.4); const op = umbPose(PP.p3, walk(PP.p3, p3x, () => FLOOR, p3x, { mouth: 'flat', look: [...L([640, 1400]), 1] })); show(PP.p3, op, 44, f2, -1); umb(PP.p3, H.umbrellas[0]); }
  }
  function scene4(t, tp, f2) { // mornings and evenings: racks pushed aside, a teacher runs yoga right in the shop
    bulb(t, 0.6);
    const pu = ramp(tp, T.pushed - 0.05, T.aside + 0.35), r0 = lerp(340, 150, pu), r1 = lerp(680, 930, pu);
    poseRack(H.racks[0], r0, UP, t, pu > 0 && pu < 1 ? 0.3 : 0.03); poseRack(H.racks[1], r1, UP, t + 1, pu > 0 && pu < 1 ? 0.3 : 0.03); setRackZ(H.racks[0], -8);
    const mx = [220, 460, 680];
    H.mats.forEach((m, j) => { poseMat(m, mx[j], UP + 1, ramp(tp, T.yoga - 0.12 + j * 0.12, T.yoga + 0.38 + j * 0.12, 'o')); m.g.visible = tp > T.yoga - 0.15; });
    const arms = ramp(tp, T.classes - 0.1, T.classes + 0.3), tree = ramp(tp, T.right - 0.1, T.right + 0.3);
    const yogaPose = (P, x, d, seed) => { const o = stand(P, x, UP, { mouth: 'smile', lid: Math.max(blink(tp, seed), 0.12 + 0.4 * tree), spine: 0.0 }); const hy = o.hip[1], X = o.hip[0];
      if (arms > 0) { const top = hy - (P.pup.s.torso + 150 + 30 * arms); o.armN = { hand: [lerp(X + d * 22, X + d * 8, arms), lerp(hy + 34, top, arms)], rotW: lerp(0, -Math.PI, arms) * d, shape: 'open', bend: -1 }; o.armF = { hand: [lerp(X - d * 8, X + d * 2, arms), lerp(hy + 30, top + 6, arms)], rotW: lerp(0, -Math.PI, arms) * d, shape: 'open', bend: -1 }; o.head = -0.15 * arms; }
      if (tree > 0) { const kneeY = hy + P.pup.s.thigh + 10; o.legN = { foot: [lerp(X + d * 16, X - d * 6, tree), lerp(UP / SC - 25, kneeY - 10, tree)], bend: -1, rot: 0.8 * tree }; o.legF = { foot: [X - d * 2, UP / SC - 27] }; o.hip = [X - d * 4 * tree + 2 * Math.sin(tp * 3 + seed) * tree, hy]; }
      return o; };
    // the two who push the racks, then join the class on the mats
    const p1 = PP.founder, p2 = PP.staff;
    if (tp < T.aside + 0.35) { const o1 = (pu > 0 && pu < 1) ? walk(p1, r0 + 160, () => UP, r0) : stand(p1, r0 + 160, UP, { lid: blink(tp, 5) }); o1.armN = { hand: L([r0 + 118, UP - 200]), rotW: 1.6, shape: 'fist', grip: true, bend: 1 }; o1.spine = 0.2; o1.mouth = pu > 0 ? 'grin' : 'smile'; show(p1, o1, 2, f2, -1);
      const o2 = (pu > 0 && pu < 1) ? walk(p2, r1 - 160, () => UP, r1) : stand(p2, r1 - 160, UP, { lid: blink(tp, 2) }); o2.armN = { hand: L([r1 - 118, UP - 196]), rotW: -1.6, shape: 'fist', grip: true, bend: 1 }; o2.spine = 0.2; o2.mouth = 'smile'; show(p2, o2, 2.5, f2, 1); }
    else if (tp < T.classes - 0.1) { const u1 = ramp(tp, T.aside + 0.35, T.teacher + 0.3); const x1 = lerp(300, 565, u1); show(p1, u1 > 0 && u1 < 1 ? walk(p1, x1, () => UP, x1) : stand(p1, x1, UP, { lid: blink(tp, 5), look: [...L([320, UP - 300]), 1] }), 2, f2, u1 < 1 ? 1 : -1);
      const u2 = ramp(tp, T.aside + 0.35, T.teacher + 0.1); const x2 = lerp(780, 785, u2); show(p2, stand(p2, x2, UP, { lid: blink(tp, 2), look: [...L([320, UP - 300]), 1] }), 2.5, f2, -1); }
    else { show(p1, yogaPose(p1, 565, -1, 5), 2, f2, -1); show(p2, yogaPose(p2, 785, -1, 2), 2.5, f2, -1); }
    // the teacher comes up the stairs and takes the front mat
    const tc = PP.teacher, a0 = T.teacher - 1.3, a1 = T.teacher - 0.25, a2 = T.teacher + 0.3;
    if (tp > a0) { if (tp < a1) { const x = lerp(560, PATH.top, ramp(tp, a0, a1, 'l')); show(tc, walk(tc, x, stairY, 800 - x, { mouth: 'smile' }), 6, f2, -1); }
      else if (tp < a2) { const x = lerp(PATH.top, 325, ramp(tp, a1, a2)); show(tc, walk(tc, x, () => UP, x + 300, { mouth: 'smile' }), 3, f2, 1); }
      else if (tp < T.classes - 0.1) { const o = stand(tc, 325, UP, { mouth: 'grin', lid: blink(tp, 7), look: [...L([680, UP - 300]), 1] }); o.armN = { hand: L([380, UP - 260]), rotW: -2.2, shape: 'open', bend: 1 }; show(tc, o, 3, f2, 1); }
      else show(tc, yogaPose(tc, 325, 1, 7), 3, f2, 1); }
  }
  function scene5(t, tp, f2) { // people came for class, saw the clothes, came back with friends
    racksHome(t); bulb(t, 0.6);
    const sub = tp < T.saw - 0.1 ? 0 : tp < T.came2 - 0.1 ? 1 : 2; H.sub5 = sub;
    if (sub === 0) { // three with rolled mats walk up from the street
      [[PP.p5, 0, 0], [PP.p7, -150, 1], [PP.p4, -300, 2]].forEach(([P, off, j]) => { const dd = Math.max(0, 300 * (tp - T.class5) + segA + off); if (dd > segA + segB + 260) return; walker(P, dd, f2, { mouth: 'smile', lid: blink(tp, P.seed) }); P.pup.apply && 0; const o = P.pup; carryMat(P, H.rolled[j], f2); });
      [PP.founder].forEach((P) => show(P, stand(P, 830, UP, { lid: blink(tp, 5), look: [...L([300, 1000]), 1] }), 2, f2, -1));
    } else if (sub === 1) { // upstairs: she holds a top against herself, eyes wide
      const P = PP.p5, x = 520, hold = ramp(tp, T.saw - 0.05, T.clothes + 0.1);
      const o = stand(P, x, UP, { mouth: hold > 0.6 ? 'grin' : 'o', eyeS: 1 + 0.15 * hold, lid: 0.1, spine: -0.03, look: [...L([lerp(380, 470, hold), UP - 260]), 1] });
      o.armN = { hand: L([lerp(430, 505, hold), lerp(UP - 300, UP - 300, hold)]), rotW: 1.5, shape: 'fist', grip: true, bend: 1 }; o.armF = { hand: L([lerp(400, 470, hold), UP - 260]), rotW: 1.6, shape: 'open', bend: 1 }; show(P, o, 3, f2, -1);
      const h = handW(P, 'N'); put(H.held, h[0] - 6, h[1] + 6, 0.05 * Math.sin(tp * 3), null, 0.95, 0.95); H.held.position.z = 3 + 12; H.held.renderOrder = 15; H.held.visible = true;
      const Q = PP.p7, oq = stand(Q, 700, UP, { mouth: 'smile', lid: blink(tp, 9), nod: 0.3 * Math.sin(tp * 6) * hold, look: [...L([500, UP - 280]), 1] }); show(Q, oq, 2, f2, -1);
      const R0 = H.racks[0]; R0.items[0].m.visible = hold < 0.05;
    } else { // they came back with friends: the stairs fill up
      [[PP.p5, 1010], [PP.p8, 930], [PP.p7, 720], [PP.p3, 640], [PP.p4, 420]].forEach(([P, d0]) => { const dd = d0 + 280 * (tp - T.came2); walker(P, Math.min(dd, segA + segB + 380), f2, { mouth: 'grin', lid: blink(tp, P.seed) }); });
      const f = PP.founder; show(f, stand(f, 860, UP, { mouth: 'grin', lid: blink(tp, 5), look: [...L([500, UP - 250]), 1] }), 2, f2, -1);
      const s2 = PP.staff, o2 = stand(s2, 560, UP, { mouth: 'grin', lid: blink(tp, 2), look: [...L([300, 1000]), 1] }); o2.armN = { hand: L([520, UP - 260]), rotW: -2.4, shape: 'open', bend: 1 }; show(s2, o2, 2, f2, -1);
    }
    if (sub !== 1) H.racks[0].items[0].m.visible = true;
  }
  function scene6(t, tp, f2) { // the lesson: hidden, missed; a reason given, they come
    racksHome(t); bulb(t, 0);
    const open = ramp(tp, T.give - 0.05, T.reason - 0.05, 'io'); H.doorG.rotation.y = 1.15 * open; H.doorGlow.visible = open > 0.01; H.doorGlow.material.opacity = 0.9 * open;
    H.welcome.g.scale.y = 1.8; poseMat(H.welcome, 780, FLOOR + 1, ramp(tp, T.reason - 0.1, T.reason + 0.45, 'o'), -1); H.welcome.g.visible = tp > T.reason - 0.15;
    const turn = T.come - 0.12;
    [[PP.p3, H.umbrellas[0], 1250, 0], [PP.p4, H.umbrellas[1], 1450, 1]].forEach(([P, u, x0, j]) => {
      const vx = 280, xm = x0 - vx * (Math.min(tp, turn) - CUT[6]);
      let x = xm, d = -1, look = null;
      if (tp > turn) { const back = ramp(tp, turn + 0.15, DUR, 'l'); x = xm + 260 * (tp - turn - 0.15) * (tp > turn + 0.15 ? 1 : 0); d = tp > turn + 0.12 ? 1 : -1; look = [850, 1300]; }
      const moving = !(tp > turn && tp < turn + 0.15);
      const o = umbPose(P, moving ? walk(P, x, () => FLOOR, Math.abs(x)) : stand(P, x, FLOOR)); o.mouth = tp > turn ? 'o' : 'flat'; o.lid = blink(tp, P.seed); if (look) o.look = [...L(look), 1];
      show(P, o, 42 + j, f2, d); umb(P, u);
    });
  }
  let screenKey = '', profKey = '';
  function scene7(t, tp, f2, cam) { // Busier: a studio and shop found, its website, Google profile, online booking, Booked; the lockup
    racksHome(t);
    const lit = ramp(tp, T.studio - 0.1, T.studio + 0.4); H.salonGlow.visible = true; H.salonGlow.material.opacity = 0.04 + 0.12 * lit; H.salonIn.material.color.setScalar(lerp(0.45, 0.92, lit));
    // the paper phone rises on its rod from below the frame
    const up = ramp(tp, T.search - 0.45, T.search - 0.05, 'o') * (1 - ramp(tp, T.ca - 0.4, T.ca - 0.05, 'i'));
    const px = 1180, py = lerp(2300, 1090, up) + settle(tp, T.search - 0.05, -10, 14, 5) + 4 * Math.sin(tp * 1.5);
    H.phone.visible = up > 0.001; H.phone.position.set(px, -py, 52); H.phone.rotation.z = -0.03 * Math.sin(tp * 1.1);
    const mode = tp >= T.book - 0.05 ? 2 : tp >= T.online - 0.05 ? 6 : tp >= T.website - 0.05 ? 5 : tp >= T.studio - 0.05 ? 4 : 0;
    const f = mode === 0 ? Math.floor((tp - T.search + 0.3) * 30 / 2) : mode === 5 ? Math.floor((tp - T.website) * 15) : 0, pick = tp > T.booking + 0.2 ? 1 : 0;
    const key = mode + ':' + Math.min(f, 40) + ':' + pick; if (key !== screenKey) { H.screen.userData.redraw({ mode, f: Math.max(0, f), pick }); screenKey = key; }
    // the Google profile card drops beside it and ticks itself complete
    const pl = T.google + 0.15; const n = tp < T.profile ? 0 : Math.min(4, 1 + Math.floor((tp - T.profile) / Math.max(0.12, (T.completed + 0.25 - T.profile) / 3)));
    const pk = String(n); if (pk !== profKey) { H.profile.children[0].userData.redraw({ n }); profKey = pk; }
    placeHang(H.profile, 1500, drop(tp, pl, 880) - FLY * ramp(tp, T.online - 0.1, T.online + 0.35, 'i'), sway(tp, pl, 0.035)); H.profile.visible = tp > pl - 0.35 && tp < T.online + 0.4;
    // Booked flips up in the studio window
    foldFlap(H.bookedF, lerp(-Math.PI / 2, 0, ramp(tp, T.spot - 0.15, T.spot + 0.2, 'b')));
    // the lockup rolls down on its blind, on "busier.ca", and holds alive to the end
    const bz = 0.7, bx = cam.x + (480 - 540) / cam.zoom, by = cam.y + (400 - 960) / cam.zoom;
    const roll = ramp(tp, T.ca - 0.12, T.ca + 0.45, 'o'), yIn = lerp(-500, 0, ramp(tp, T.ca - 0.45, T.ca - 0.1, 'o'));
    H.blind.visible = tp > T.ca - 0.45; H.blind.position.set(bx, -(by + yIn), 57); H.blind.scale.set(bz, bz, 1);
    H.blindCard.scale.y = Math.max(0.001, roll + settle(tp, T.ca + 0.45, 0.02, 14, 5)); H.blindCard.visible = roll > 0.002;
    H.cord.position.set(250, -(434 * roll + 4), 0); H.cord.rotation.z = -(0.25 * Math.sin((tp - T.ca) * 4) * Math.exp(-Math.max(0, tp - T.ca) * 0.8) + 0.03 * Math.sin(tp * 1.3));
    H.blind.rotation.z = -0.004 * Math.sin(tp * 0.9);
    // a customer: she finds it, books, and heads for the studio door
    const c0 = T.online - 0.2, c1 = T.spot + 0.9;
    if (tp > c0 - 0.1) { const P = PP.p5, x = lerp(880, 1820, ramp(tp, c0, c1, 'l')); P.pup.dir = 1; const o = umbPose(P, walk(P, x, () => FLOOR, x, { mouth: tp > T.book ? 'grin' : 'smile', lid: blink(tp, 3) })); if (tp < T.book + 0.3) o.look = [...L([1180, 1100]), 1]; show(P, o, 44, f2, 1); umb(P, H.umbrellas[3]); }
  }

  // ---- camera (on ones): centre in stage px, zoom
  const CAM = [
    tr([[0, [560, 1040, 1.02]], [T.first, [560, 1000, 1.06]], [T.hidden + 0.5, [560, 780, 1.32]], [T.stairs0 + 0.35, [600, 1230, 1.3]], [T.walked + 0.4, [640, 1290, 1.24]], [DUR, [640, 1290, 1.24]]]),
    tr([[CUT[1], [550, 840, 1.48]], [T.van - 0.05, [560, 830, 1.54]], [T.van + 0.95, [560, 420, 0.62]], [B(2), [560, 400, 0.6]]]),
    tr([[CUT[2], [560, 420, 0.62]], [CUT[2] + 0.75, [620, 1250, 1.38]], [T.plain - 0.2, [600, 1260, 1.42]], [T.door + 0.25, [830, 1350, 1.85]], [T.up2 + 0.1, [830, 1350, 1.85]], [T.flight2 + 0.1, [560, 1200, 1.45]], [T.stairs2 + 0.35, [480, 1000, 1.5]], [B(3), [500, 960, 1.5]]]),
    null,
    tr([[CUT[4], [560, 850, 1.48]], [T.teacher, [540, 845, 1.55]], [T.right - 0.1, [550, 850, 1.5]], [T.shop4 + 0.5, [560, 860, 1.22]], [B(5), [560, 860, 1.2]]]),
    null,
    tr([[CUT[6], [560, 1060, 1.0]], [T.give, [620, 1150, 1.1]], [T.come + 0.5, [700, 1250, 1.28]], [B(7), [710, 1260, 1.3]]]),
    tr([[CUT[7], [710, 1260, 1.3]], [T.search, [1320, 1290, 1.35]], [T.ca, [1330, 1300, 1.4]], [DUR, [1335, 1300, 1.43]]]),
  ];
  function cam3(t) { // follow the rack down the stairs
    const a = [600, 850, 1.62], c = [700, 1330, 1.52];
    if (t < T.rack - 0.3) return tr([[CUT[3], [500, 960, 1.5]], [CUT[3] + 0.45, a], [T.rack - 0.3, [560, 850, 1.6]]])(t);
    const p = rackDown(Math.min(t, T.at3) - 0.15), fol = [p.x + 30, p.y - 150, 1.42];
    const u = ramp(t, T.rack - 0.3, T.rack + 0.1), w = ramp(t, T.at3 - 0.1, T.bottom + 0.2);
    return mixA(mixA([560, 850, 1.6], fol, u), c, w);
  }
  function cam5(t) { const sub = t < T.saw - 0.1 ? 0 : t < T.came2 - 0.1 ? 1 : 2; if (sub === 0) return mixA([600, 1150, 1.05], [520, 1120, 1.1], ramp(t, CUT[5], T.saw)); if (sub === 1) return mixA([560, 840, 1.85], [580, 840, 1.95], ramp(t, T.saw - 0.1, T.came2)); return mixA([560, 1100, 1.0], [560, 1080, 0.96], ramp(t, T.came2, B(6))); }
  function camera(i) {
    const t = i / FPS, k = sceneOf(t); let c = k === 3 ? cam3(t) : k === 5 ? cam5(t) : CAM[k](t);
    const br = 1 + 0.004 * Math.sin(t * 0.9); // a hand-held breath
    return { x: c[0] + 3 * noise1(t * 0.5, 3), y: c[1] + 3 * noise1(t * 0.43, 7), zoom: c[2] * br, focus: 0 };
  }
  // ---- light (on ones): one look per scene
  const LOOK = {
    0: { key: 0.55, keyCol: [0.7, 0.78, 1], keyDir: [0.35, 0.55, 0.75], amb: 0.6, ambCol: [0.36, 0.44, 0.8], prac: { x: 560, y: 720, z: 0, i: 0.7e6, col: [1, 0.78, 0.5] }, warm: 0.12, expo: 1.0, vig: 0.55 },
    1: { key: 0.95, keyCol: [0.92, 0.94, 1], keyDir: [-0.4, 0.55, 0.72], amb: 0.85, ambCol: [0.62, 0.68, 0.8], prac: { x: 600, y: 640, z: 260, i: 0.6e6, col: [1, 0.86, 0.66] }, warm: 0.08, expo: 1.0, vig: 0.46 },
    2: { key: 0.9, keyCol: [0.9, 0.93, 1], keyDir: [0.4, 0.55, 0.72], amb: 0.85, ambCol: [0.62, 0.68, 0.8], prac: { x: 470, y: 1120, z: -5, i: 0.4e6, col: [1, 0.86, 0.6] }, warm: 0.05, expo: 1.0, vig: 0.48 },
    3: { key: 0.85, keyCol: [0.92, 0.94, 1], keyDir: [-0.35, 0.55, 0.72], amb: 0.8, ambCol: [0.6, 0.66, 0.8], prac: { x: 470, y: 1110, z: -5, i: 0.7e6, col: [1, 0.84, 0.58] }, warm: 0.08, expo: 1.0, vig: 0.5 },
    4: { key: 1.0, keyCol: [1, 0.9, 0.8], keyDir: [0.5, 0.5, 0.72], amb: 0.85, ambCol: [0.62, 0.6, 0.8], prac: { x: 600, y: 640, z: 280, i: 0.9e6, col: [1, 0.82, 0.6] }, warm: 0.2, expo: 1.0, vig: 0.46 },
    5: { key: 1.3, keyCol: [1, 0.96, 0.86], keyDir: [0.45, 0.6, 0.66], amb: 0.95, ambCol: [0.66, 0.76, 0.95], prac: { x: 900, y: 300, z: 500, i: 0.4e6, col: [1, 0.92, 0.7] }, warm: 0.12, expo: 1.0, vig: 0.4 },
    6: { key: 0.5, keyCol: [0.7, 0.78, 1], keyDir: [0.35, 0.55, 0.75], amb: 0.58, ambCol: [0.36, 0.44, 0.8], prac: { x: 850, y: 1350, z: 200, i: 0.2e6, col: [1, 0.8, 0.52] }, warm: 0.1, expo: 1.0, vig: 0.56 },
    7: { key: 0.55, keyCol: [0.72, 0.8, 1], keyDir: [0.35, 0.55, 0.75], amb: 0.62, ambCol: [0.38, 0.46, 0.82], prac: { x: 1350, y: 1300, z: 260, i: 0.5e6, col: [1, 0.82, 0.56] }, warm: 0.12, expo: 1.0, vig: 0.5 },
  };
  function lights(t) {
    const k = sceneOf(t); const L0 = JSON.parse(JSON.stringify(LOOK[k]));
    if (k === 0) { L0.prac.y = lerp(720, 900, ramp(t, T.flight0, T.stairs0)); L0.prac.z = lerp(0, 120, ramp(t, T.flight0, T.flight0 + 0.6)); L0.prac.i *= 1 + 0.03 * Math.sin(t * 7); }
    if (k === 4) { const d = H.dayness || 0; L0.key *= lerp(0.55, 1.1, d); L0.keyCol = mixA([0.7, 0.74, 1], [1, 0.84, 0.66], d); L0.amb *= lerp(0.7, 1, d); L0.prac.i = lerp(1.2e6, 0.4e6, d); }
    if (k === 6) { const o = ramp(t, T.give, T.reason); L0.prac.i = lerp(0.15e6, 1.1e6, o); L0.warm += 0.2 * o; }
    if (k === 7) { L0.prac.i = lerp(0.4e6, 1.2e6, ramp(t, T.studio - 0.1, T.studio + 0.4)); L0.vig += 0.08 * ramp(t, T.ca, T.ca + 0.6); }
    return L0;
  }
  function stage(i) {
    const t = i / FPS, tp = Math.floor(i / 2) * 2 / FPS, f2 = Math.round(tp * 30), k = sceneOf(t);
    hideAll(); const fl = flats(t, k); const m = hour(t, k, fl);
    const c = camera(i); rain(t, c, m.rain * (k === 3 && fl.g > 1 ? 0 : 1));
    [scene0, scene1, scene2, scene3, scene4, scene5, scene6, scene7][k](t, tp, f2, c);
    // the street tree and the pole breathe
    H.leaves.forEach((lf) => { const [x, y, j] = lf.userData.p0; lf.position.x = x + 3 * Math.sin(t * 1.3 + j); lf.rotation.z = 0.05 * Math.sin(t * 1.1 + j * 0.7); });
    H.clockM.rotation.z = -(t * 0.9); H.clockH.rotation.z = -(t * 0.075 + 1.2);
  }
  return { stage, camera, lights, T };
}
