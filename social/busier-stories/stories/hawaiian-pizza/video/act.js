// act.js: the direction. Every channel is a pure function of time, keyed to the words of ../timeline.json (looked up
// by text and beat, never by typed-in seconds), so a re-voiced narration re-times everything. A word that cannot be
// found throws (`word "x" not in beat n`).
//
// THE GRAMMAR: a paper road map. The story's places are cut-paper sets on real depth layers; the map is one sheet in
// the front layer that unfolds down over them along its creases and folds back up to reveal them, and the focus
// pulls between the sheet and the stage behind it. Places on the map pop up from it.
//  B0 map      frame 0: a Hawaiian pizza (pineapple rings) lying on a paper map of North America. "not invented in
//              Hawaii": the camera finds the islands, a pin, the tag "Hawaii", a torn red cross lands on it. "It was
//              invented in": a dashed route runs across the map, the pizza flies along it; "Chatham": the pin drops
//              and the tag "Chatham, Ontario" with it; the camera settles on the Great Lakes.
//  T1          the map folds up along its creases like a road map: behind it, the sea at dawn.
//  B1 sea      a liner sails from the right (Greece) to the left (Canada). Sam at the rail; "Sam Panopoulos" drops on
//              strings; "Canada": the far coast folds up with its pennant; "Greece": the tag on his suitcase swings
//              round; "1954.": a stamp slaps onto the suitcase.
//  T2          the sea sinks away, the restaurant folds up from the lot.
//  B2 diner    dusk. Sam in front of the restaurant; "brothers": the two brothers step in from the sides; "ran": arms
//              open; "Satellite": the sign lights and its bulbs chase; "Restaurant": the satellite on the mast spins;
//              "Chatham.": the road sign folds up.
//  T3          the camera pushes into the lit window and cuts inside.
//  B3 counter  "1962,": the calendar page drops. "canned": Sam lifts the can; "pineapple to on a pizza": the rings
//              leap from the can one by one and land on the pizza. "sweet and sour dishes": two bowls slide along the
//              pass under their tag. "bet on sweet with savory": a balance drops, a ring on one pan, a slice on the
//              other, and it settles level on "savory".
//  B4          close on the can: it turns until the plain word Hawaiian comes round ("brand to can"). "People told him
//              he was crazy": the camera finds three customers at the end of the counter, frowning, one tapping his
//              temple, doubt squiggles over their heads; Sam shrugs.
//  T5, B5 map  the map unfolds down over the diner; "caught on": little pizzas on pins pop up from Chatham outward,
//              wave after wave; "far beyond": the camera pulls back over the whole map, Hawaii included.
//  T6, B6      the map folds away. The lesson: Sam pushes the pizza along the counter ("new idea"), lifts a slice
//              ("only works"), holds it out to the doubtful man ("people"); he takes it ("get") and bites ("try"):
//              eyes wide, a grin, the others lean in and smile.
//  T7, B7      a street map of a town today unfolds down. A pizzeria pops up. "find": a big blue pin drops on it with a
//              ripple; "reach": a dashed path runs from a customer to its door and the customer walks it. "one system":
//              three stations pop up, joined by one ribbon. "menu online": a tablet with the menu (tag "menu online").
//              "pickup orders sent to your phone": an order slip flies into the owner's phone, lands as an order card,
//              a tick on "phone" (tag "pickup orders"). "a chat that answers questions": a question bubble, the answer
//              types and fills with a tick (tag "chat"); "day and night": the disc turns from sun to moon.
//  T8          on "busier.ca" a cream sheet unfolds down over the map: the Busier lockup, held to the last frame.
// Puppets and props are sampled on twos; camera, light and folds on ones.
import * as THREE from 'three';
import { clamp, lerp, noise1, put } from './paper.js';
import { FLOOR, xf, foldFlap, placeHang } from './sets.js';
import { buildMap, buildSea } from './set_map.js';
import { buildDiner, buildCounter } from './set_diner.js';
import { buildTown, buildLock } from './set_shop.js';
import { makeSam, makeBrotherA, makeBrotherB, makeCustW, makeCustM, makeCustO } from './puppet.js';
import { chorMap, chorSea, chorDiner } from './c_open.js';
import { chorCounter } from './c_counter.js';
import { chorTown, chorLock } from './c_end.js';

export const EASE = { io: (u) => u * u * (3 - 2 * u), o: (u) => 1 - Math.pow(1 - u, 3), i: (u) => u * u * u, l: (u) => u, s: (u) => (u >= 1 ? 1 : 0),
  b: (u) => { const c = 1.7; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); } };
export function tr(keys) {
  keys = keys.slice().sort((a, b) => a[0] - b[0]);
  return (t) => {
    if (t <= keys[0][0]) return keys[0][1];
    for (let j = 1; j < keys.length; j++) if (t < keys[j][0]) {
      const [ta, va] = keys[j - 1], [tb, vb, e = 'io'] = keys[j];
      if (typeof vb !== 'number' && !Array.isArray(vb)) return va;
      const u = EASE[e](clamp((t - ta) / Math.max(1e-6, tb - ta)));
      return Array.isArray(vb) ? vb.map((v, k) => lerp(va[k], v, u)) : lerp(va, vb, u);
    }
    return keys[keys.length - 1][1];
  };
}
export const ramp = (t, a, b, e = 'io') => EASE[e](clamp((t - a) / Math.max(1e-6, b - a)));
export const blink = (t, times, len = 0.1) => { for (const b of times) if (t >= b && t < b + len) return 1; return 0; };
export const settle = (t, t0, amp = 1, f = 18, k = 6) => (t < t0 ? 0 : amp * Math.exp(-(t - t0) * k) * Math.sin((t - t0) * f));
// pop a group up from its base line (u 0..1, overshoot allowed)
export const pop = (g, u) => { g.scale.y = Math.max(0.001, u); g.scale.x = 1 + 0.06 * Math.sin(clamp(u) * Math.PI); g.visible = u > 0.01; };

// ------------------------------------------------------------------ pose helpers (stage px; d = facing)
export function standPose(P, x, extra = {}, floor = FLOOR) {
  const d = P.dir, L = P.s.thigh + P.s.shin, hipY = floor - 26 - L * 0.975;
  return { hip: [x, hipY], spine: 0.02, head: 0, nod: 0, turn: 0, lid: 0.12, eyeS: 1, low: 0, mouth: 'smile',
    legN: { foot: [x + d * 16, floor - 25] }, legF: { foot: [x - d * 16, floor - 27] },
    armN: { hand: [x + d * 22, hipY + 34] }, armF: { hand: [x - d * 8, hipY + 30] }, ...extra };
}
export function sitPose(P, x, seatY, extra = {}, floor = FLOOR) {
  const d = P.dir, hipY = seatY - 30;
  return { hip: [x, hipY], spine: 0.06, head: 0, lid: 0.12, mouth: 'flat',
    legN: { foot: [x + d * 80, seatY + 100], bend: 1 }, legF: { foot: [x + d * 60, seatY + 100], bend: 1 },
    armN: { hand: [x + d * 70, hipY - 40] }, armF: { hand: [x + d * 50, hipY - 30] }, ...extra };
}
export const rel = (P, hip, dx, dy) => [hip[0] + P.dir * dx, hip[1] + dy];
export const facePt = (P) => { const h = P.headF, d = P.dir, c = Math.cos(h.r), s = Math.sin(h.r); return [h.x + d * 44 * c + 84 * s, h.y + d * 44 * s - 84 * c]; };

export function buildAct(TL, { FPS }) {
  // ---- the words
  const norm = (s) => String(s).toLowerCase().replace(/[^a-z0-9]/g, '');
  const W = (text, beat, n = 0) => { const t = norm(text); let k = 0; for (const w of TL.words) if (w.beat === beat && norm(w.w) === t) { if (k++ === n) return w; } throw new Error(`word "${text}" not in beat ${beat}`); };
  const S = (text, beat, n) => W(text, beat, n).start, E = (text, beat, n) => W(text, beat, n).end;
  const B = (i) => TL.beats[i].start, BE = (i) => TL.beats[i].end, DUR = TL.duration, NB = TL.beats.length;
  if (NB !== 8) throw new Error('expected 8 beats, timeline has ' + NB);

  // ---- the sets and the cast
  const SETS = { Mp: buildMap(), Se: buildSea(), Dn: buildDiner(), Ct: buildCounter(), Tw: buildTown(), Lk: buildLock() };
  const { Mp, Se, Dn, Ct, Tw, Lk } = SETS;
  const grp = () => new THREE.Group();
  const mkP = (fn, dir, id) => { const g = grp(); const p = fn((m) => g.add(m), dir, id); p.g = g; return p; };
  const CAST = { samSea: mkP(makeSam, -1, 11), sam: mkP(makeSam, 1, 12), broA: mkP(makeBrotherA, 1, 13), broB: mkP(makeBrotherB, -1, 14), custW: mkP(makeCustW, 1, 15), custM: mkP(makeCustM, 1, 16), custO: mkP(makeCustO, 1, 17) };
  const cast = (p, cont, vis = true, z = 0) => { if (cont && p.g.parent !== cont) cont.add(p.g); p.g.visible = vis && !!cont; p.g.position.z = z; };
  const blinkAt = (k, ...fr) => fr.map((f) => B(k) + f * (BE(k) - B(k)));
  const ctx = { W, S, E, B, BE, DUR, FPS, SETS, CAST, cast, blinkAt, EASE, tr, ramp, blink, settle, pop, standPose, sitPose, rel, facePt, xf, foldFlap, placeHang, put };

  // ---- the folds and cuts (on ones); each starts on (or just before) its beat
  const tCa = S('busier.ca', 7);
  const TT = {
    T1: [B(1) - 0.16, B(1) + 0.46],   // map folds up         -> sea
    T2: [B(2) - 0.2, B(2) + 0.42],    // sea sinks, diner up  -> diner
    T3: [B(3) - 0.45, B(3)],          // push into the window, cut inside
    T5: [B(5) - 0.14, B(5) + 0.38],   // map unfolds over the counter
    T6: [B(6) - 0.16, B(6) + 0.36],   // map folds away       -> counter
    T7: [B(7) - 0.12, B(7) + 0.4],    // town map unfolds
    T8: [tCa - 0.4, tCa + 0.02],      // lockup sheet unfolds
  };
  ctx.TT = TT; ctx.tCa = tCa;
  const C = { Mp: chorMap(ctx), Se: chorSea(ctx), Dn: chorDiner(ctx), Ct: chorCounter(ctx), Tw: chorTown(ctx), Lk: chorLock(ctx) };
  const uT = (t, T, e = 'io') => ramp(t, TT[T][0], TT[T][1], e);
  // a sheet folding: u = 0 flat (covering), 1 folded away. sy squeezes the sheet to its top edge.
  const sheet = (set, u) => { const sy = Math.max(0.0005, 1 - u); xf(set, { sy, vis: sy > 0.002 }); set.h.creases.update(u); };
  const foldLayers = (set, t, t0, gap, dur) => { ['back', 'deco', 'cab', 'mid', 'front'].forEach((k, j) => { const u = ramp(t, t0 + j * gap, t0 + j * gap + dur, 'b'); const o = set.w[k].outer; o.rotation.x = lerp(-Math.PI / 2, 0, u); o.visible = u > 0.01; }); };

  // the map is used twice (B0, B5): its covering state over time
  const mapFold = (t) => { if (t < TT.T5[0] - 1) return uT(t, 'T1'); return 1 - uT(t, 'T5') + uT(t, 'T6'); };
  function stage(i) {
    const t = i / FPS, tp = Math.floor(i / 2) * 2 / FPS;
    for (const s of Object.values(SETS)) xf(s, { vis: false });
    for (const p of Object.values(CAST)) p.g.visible = false;
    const on = (a, b) => t >= a && t < b;
    // map (B0 and B5)
    const mf = mapFold(t);
    if (mf < 0.999) { sheet(Mp, mf); C.Mp.update(t, tp); }
    const mapCovers = mf < 0.001, townCovers = t >= TT.T7[1] && t < TT.T8[0], lockCovers = t >= TT.T8[1];
    // sea
    if (on(TT.T1[0], TT.T2[1]) && !mapCovers) { xf(Se, { dy: 1500 * uT(t, 'T2', 'i') }); C.Se.update(t, tp); }
    // diner
    if (on(TT.T2[0], B(3))) { xf(Dn, {}); foldLayers(Dn, t, TT.T2[0] + 0.1, 0.05, 0.36); C.Dn.update(t, tp); }
    // counter (B3, B4, B6 and under the map in B5)
    if (on(B(3), TT.T7[1]) && !mapCovers && !townCovers && !lockCovers) { xf(Ct, {}); C.Ct.update(t, tp); }
    // town (B7) and the lockup sheet
    if (t >= TT.T7[0] && !lockCovers) { sheet(Tw, 1 - uT(t, 'T7')); C.Tw.update(t, tp); }
    if (t >= TT.T8[0]) { sheet(Lk, 1 - uT(t, 'T8', 'o')); C.Lk.update(t, tp); }
    return {};
  }

  // ---- camera (on ones): centre in stage px, zoom, focus depth (0 = the stage, FG = the paper sheet in front)
  const FG = 230;
  const b3 = B(3);
  const camKeys = [
    // B0 the map
    [0, [530, 990, 1.0]], [S('not', 0) - 0.1, [520, 1000, 1.07]], [S('Hawaii', 0) + 0.05, [300, 1150, 1.45]], [S('It', 0), [312, 1142, 1.48]],
    [S('Chatham', 0) - 0.05, [600, 1000, 1.08]], [S('Ontario', 0) + 0.1, [800, 900, 1.38]], [TT.T1[0], [812, 896, 1.42]],
    // B1 the sea
    [TT.T1[1], [520, 960, 1.08]], [S('Canada', 1) + 0.1, [480, 950, 1.1]], [S('Greece', 1) + 0.15, [600, 1030, 1.2]], [TT.T2[0], [610, 1040, 1.24]],
    // B2 the diner, then the push into the window and the cut
    [TT.T2[1], [540, 1010, 1.05]], [S('Chatham', 2) + 0.2, [530, 1000, 1.1]], [TT.T3[0], [528, 1002, 1.11]], [b3 - 0.001, [375, 1190, 2.6], 'i'],
    [b3, [700, 1100, 1.5], 's'], [b3 + 0.6, [700, 1100, 1.38], 'o'],
    // B3 inside: the can and the pizza, the pass, the balance
    [S('canned', 3) - 0.3, [690, 1110, 1.4]], [S('pineapple', 3), [650, 1160, 1.5]], [S('served', 3) - 0.2, [650, 1164, 1.52]], [S('sweet', 3) + 0.2, [800, 900, 1.36]],
    [S('bet', 3) - 0.15, [810, 900, 1.37]], [S('sweet', 3, 1), [600, 1020, 1.2]], [B(4), [600, 1010, 1.22]],
    // B4 the can turns; the customers
    [S('brand', 4) - 0.25, [705, 1230, 2.1]], [S('People', 4) - 0.15, [705, 1230, 2.14]], [S('told', 4) + 0.3, [420, 1080, 1.08]], [TT.T5[0], [430, 1080, 1.1]],
    // B5 the map again
    [S('caught', 5), [840, 900, 1.36]], [S('beyond', 5) + 0.3, [560, 980, 1.02]], [TT.T6[0], [560, 975, 1.0]],
    // B6 the lesson
    [TT.T6[1], [500, 1100, 1.16]], [S('people', 6) - 0.3, [490, 1100, 1.22]], [S('try', 6) + 0.1, [400, 1110, 1.42]], [TT.T7[0], [404, 1104, 1.44]],
    // B7 the town
    [TT.T7[1], [470, 960, 1.0]], [S('find', 7) - 0.2, [440, 900, 1.08]], [S('find', 7) + 0.3, [470, 780, 1.32]], [S('reach', 7) + 0.3, [330, 930, 1.16]],
    [S('restaurant', 7), [430, 930, 1.1]], [S('system', 7) + 0.3, [470, 1060, 1.04]], [S('menu', 7) + 0.1, [228, 1120, 1.75]], [S('pickup', 7) + 0.15, [470, 1100, 1.7]],
    [S('chat', 7) + 0.1, [720, 1100, 1.7]], [S('day', 7) - 0.05, [720, 1080, 1.66]], [tCa - 0.42, [470, 980, 1.0]],
    // the lockup: settle, then a slow push to the end
    [tCa + 0.1, [470, 960, 1.0]], [DUR, [470, 950, 1.045], 'l'],
  ];
  const camT = tr(camKeys);
  // focus: on the sheet whenever a sheet covers the stage, pulled during each fold
  const sheetShown = (t) => { const m = 1 - mapFold(t), tw = uT(t, 'T7'), lk = t >= TT.T8[0] ? 1 : 0; return Math.max(m, tw, lk); };
  function camera(i) {
    const t = i / FPS, v = camT(t), br = 1 + 0.004 * Math.sin(t * 0.9);
    const x = v[0] + 3 * noise1(t * 0.35, 2), y = v[1] + 3 * noise1(t * 0.3, 7);
    return { x, y, zoom: v[2] * br, focus: FG * EASE.io(sheetShown(t)) };
  }
  // ---- light (on ones): one look per place, blended across the folds
  const LOOK = {
    Mp: { key: 1.15, keyCol: [1, 0.96, 0.88], keyDir: [-0.35, 0.6, 0.72], amb: 0.95, ambCol: [0.7, 0.76, 0.9], prac: { x: 700, y: 600, z: 600, i: 0.4e6, col: [1, 0.9, 0.7] }, warm: 0.12, expo: 1.0, vig: 0.42 },
    Se: { key: 1.1, keyCol: [1, 0.86, 0.72], keyDir: [0.5, 0.45, 0.75], amb: 0.85, ambCol: [0.7, 0.72, 0.92], prac: { x: 820, y: 860, z: 300, i: 0.7e6, col: [1, 0.84, 0.6] }, warm: 0.2, expo: 1.0, vig: 0.44 },
    Dn: { key: 0.78, keyCol: [1, 0.74, 0.6], keyDir: [-0.5, 0.4, 0.75], amb: 0.72, ambCol: [0.5, 0.52, 0.88], prac: { x: 540, y: 1200, z: 320, i: 1.0e6, col: [1, 0.8, 0.55] }, warm: 0.12, expo: 1.0, vig: 0.5 },
    Ct: { key: 1.05, keyCol: [1, 0.93, 0.8], keyDir: [-0.3, 0.6, 0.74], amb: 0.86, ambCol: [0.66, 0.72, 0.86], prac: { x: 700, y: 760, z: 380, i: 0.9e6, col: [1, 0.84, 0.6] }, warm: 0.16, expo: 1.0, vig: 0.46 },
    Tw: { key: 1.2, keyCol: [1, 0.97, 0.92], keyDir: [-0.3, 0.6, 0.74], amb: 0.98, ambCol: [0.74, 0.8, 0.94], prac: { x: 470, y: 700, z: 600, i: 0.3e6, col: [1, 0.92, 0.8] }, warm: 0.06, expo: 1.0, vig: 0.38 },
    Lk: { key: 1.1, keyCol: [1, 0.98, 0.94], keyDir: [-0.25, 0.55, 0.8], amb: 1.0, ambCol: [0.8, 0.84, 0.94], prac: { x: 470, y: 800, z: 600, i: 0.3e6, col: [1, 0.95, 0.85] }, warm: 0.05, expo: 1.0, vig: 0.3 },
  };
  const mixL = (a, b, u) => { const o = {}; for (const k in a) { if (k === 'prac') { o.prac = {}; for (const q in a.prac) o.prac[q] = Array.isArray(a.prac[q]) ? a.prac[q].map((v, j) => lerp(v, b.prac[q][j], u)) : lerp(a.prac[q], b.prac[q], u); } else o[k] = Array.isArray(a[k]) ? a[k].map((v, j) => lerp(v, b[k][j], u)) : lerp(a[k], b[k], u); } return o; };
  const seq = [['Mp', null], ['Se', 'T1'], ['Dn', 'T2'], ['Ct', 'T3'], ['Mp', 'T5'], ['Ct', 'T6'], ['Tw', 'T7'], ['Lk', 'T8']];
  function lights(t) {
    let L = LOOK.Mp, who = 'Mp';
    for (let j = 1; j < seq.length; j++) { const [s, T] = seq[j]; if (t >= TT[T][0]) { L = mixL(LOOK[seq[j - 1][0]], LOOK[s], T === 'T3' ? (t >= B(3) ? 1 : 0) : uT(t, T)); who = s; } }
    L = JSON.parse(JSON.stringify(L));
    if (C[who] && C[who].light) C[who].light(t, L);
    return L;
  }
  return { stage, camera, lights };
}
