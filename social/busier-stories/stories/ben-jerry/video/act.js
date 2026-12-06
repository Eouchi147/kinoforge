// act.js: the direction. Every channel is a pure function of time, keyed to the words of timeline.json (looked up by
// text and beat, never by hard-coded seconds), so a re-voiced narration re-times everything.
//
// SET AND SHOT PLAN (one set per beat; every set change is a paper move that starts on the beat):
//  B0 kitchen   "Two friends learned to make ice cream from a five dollar mail course."
//               frame 0 is the hook: the friends at a 1970s kitchen table, the course booklet open on its stand between
//               them, a paper cone in a glass, warm lamp. They look up at each other ("Two friends"); Ben turns a page
//               ("learned"); Jerry lifts the cone ("ice cream") and licks it; Ben holds up the mailing envelope ("mail").
//               The camera starts tight on the table and pulls back until the whole paper stage and proscenium show.
//  T1 page turn the kitchen turns away like a page (hinged at the left edge) and reveals the porch under it.
//  B1 porch     morning, the paper sun rises on its string. Name cards drop on strings ("Ben Cohen", "Jerry Greenfield").
//               A plain bill (no figures) is torn in two ("split the cost"), both halves go into the mailbox, the flag
//               pops up ("Penn"), the door drops and the booklet springs out on a paper spring ("Penn State
//               correspondence course"). Jerry shows a ticked test sheet, Ben opens the booklet ("open book").
//  T2 rails     the porch slides off left on its wagon while the street set rolls in from the right.
//  B2 street    dusk, empty shopfronts. A golden bagel is flown in ("bagels"), a huge machine rolls in and looms
//               ("equipment"), two red strips cross it out ("too much."), machine and bagel leave ("So,"), a cone is
//               flown down to Ben and a scoop drops onto it ("ice cream.").
//  T3 fold      the street folds flat into the stage floor; the money set folds up from it, layer by layer.
//  B3 money     header card "Twelve thousand dollars"; Ben and Jerry slam down a stack each ("four thousand each");
//               a little pop-up bank unfolds on the desk and pushes out the third stack ("bank loan").
//  T4 page turn the money set turns away like a page onto a bare Vermont stage.
//  B4 station   snowy hills fold up in layers, the calendar page "May fifth, 1978" drops on strings; on "opened" the
//               gas station pops up (building, canopy, pumps on "gas station"), the road sign "Burlington, Vermont"
//               folds up; a rain cloud is flown in ("expected to fail"), yanked out, a banner unrolls ("free ice
//               cream") and a calendar page with a cone swings in ("first anniversary").
//  T5 flats     two wall flats slide in from the sides and close over the station: the shop door, close.
//  B5 door      the lesson. Ben, alone, looks at the booklet, shrugs ("expert"), tosses it ("start."), opens the door
//               ("opening the door"): warm light floods out.
//  B6 shop      Ben wedges the door open ("keep it open."); the door set folds down and a present-day cafe pops up
//               ("Busier"), its plinth on "system"; the sun and moon wheel turns to night and the Open sign lights ("never
//               closes"); a paper phone folds up on the cafe's own website, "Order ahead" is tapped ("ahead") and the order
//               slip flies into the cafe ("website"); a question bubble drops ("chat"), the answer types and fills
//               ("answers their questions"); the phone rings ("AI"), the card "AI receptionist" swings in, the call is
//               picked up ("picks up"); the wheel turns to day and back to night ("day and night"); the Busier card drops
//               on strings ("busier.ca") and holds. The camera visits each helper in turn (C.Sh.cam).
// Puppets and props are sampled on twos; camera, light and transitions on ones.
import * as THREE from 'three';
import { clamp, lerp, smooth, noise1, rng, put, piece, rect } from './paper.js';
import { FLOOR, makeSet, buildTheatre, xf, foldFlap, placeHang, addTo } from './sets.js';
import { buildKitchen, buildPorch } from './set_kitchen.js';
import { buildStreet, buildMoney, buildStation } from './set_mid.js';
import { buildDoor, buildShop } from './set_end.js';
import { makeBen, makeJerry } from './puppet.js';
import { chorKitchen, chorPorch } from './c_kitchen.js';
import { chorStreet, chorMoney, chorStation } from './c_mid.js';
import { chorDoor, chorShop } from './c_end.js';

export const EASE = { io: (u) => u * u * (3 - 2 * u), o: (u) => 1 - Math.pow(1 - u, 3), i: (u) => u * u * u, l: (u) => u, s: (u) => (u >= 1 ? 1 : 0),
  b: (u) => { const c = 1.7; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); } };
// keyed channel: [[t, value, ease into this key], ...]; numbers or arrays; strings step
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
// a damped settle after a landing at t0 (for things that drop and bounce)
export const settle = (t, t0, amp = 1, f = 18, k = 6) => (t < t0 ? 0 : amp * Math.exp(-(t - t0) * k) * Math.sin((t - t0) * f));

// ------------------------------------------------------------------ pose helpers (stage px; d = facing)
export function standPose(P, x, extra = {}) {
  const d = P.dir, L = P.s.thigh + P.s.shin, hipY = FLOOR - 26 - L * 0.975;
  return { hip: [x, hipY], spine: 0.02, head: 0, nod: 0, turn: 0, lid: 0.12, eyeS: 1, low: 0, mouth: 'smile',
    legN: { foot: [x + d * 16, FLOOR - 25] }, legF: { foot: [x - d * 16, FLOOR - 27] },
    armN: { hand: [x + d * 22, hipY + 34] }, armF: { hand: [x - d * 8, hipY + 30] }, ...extra };
}
export const rel = (P, hip, dx, dy) => [hip[0] + P.dir * dx, hip[1] + dy];

export function buildAct(TL, { FPS }) {
  // ---- the words
  const norm = (s) => String(s).toLowerCase().replace(/[^a-z0-9]/g, '');
  const W = (text, beat, n = 0) => { const t = norm(text); let k = 0; for (const w of TL.words) if (w.beat === beat && norm(w.w) === t) { if (k++ === n) return w; } throw new Error(`word "${text}" not in beat ${beat}`); };
  const S = (text, beat, n) => W(text, beat, n).start, E = (text, beat, n) => W(text, beat, n).end;
  const B = (i) => TL.beats[i].start, BE = (i) => TL.beats[i].end, DUR = TL.duration, NB = TL.beats.length;

  // ---- the theatre and the sets
  const base = makeSet('theatre'); const TH = buildTheatre(base);
  const SETS = { K: buildKitchen(), P: buildPorch(), St: buildStreet(), Mo: buildMoney(), Gs: buildStation(), Dr: buildDoor(), Sh: buildShop() };
  const { K, P, St, Mo, Gs, Dr, Sh } = SETS;
  // ---- the cast: two pairs of the same two friends, so the set that leaves and the set that arrives can both hold them
  const pair = (id) => { const gB = new THREE.Group(), gJ = new THREE.Group(); const ben = makeBen((m) => gB.add(m), 1, id * 2 + 1), jerry = makeJerry((m) => gJ.add(m), -1, id * 2 + 2); return { ben, jerry, gB, gJ }; };
  const pairs = [pair(0), pair(1)];
  const cast = (pr, set, vis = true, cont = null) => { const parent = cont ? cont : set ? set.w.mid.inner : null; for (const g of [pr.gB, pr.gJ]) { if (parent && g.parent !== parent) parent.add(g); g.visible = vis && !!parent; } };

  // blink times as fractions of a beat's span (no typed-in seconds)
  const blinkAt = (k, ...fr) => fr.map((f) => B(k) + f * (BE(k) - B(k)));
  const ctx = { W, S, E, B, BE, DUR, blinkAt, FPS, SETS, TH, pairs, cast, EASE, tr, ramp, blink, settle, standPose, rel, xf, foldFlap, placeHang, put };
  const C = { K: chorKitchen(ctx), P: chorPorch(ctx), St: chorStreet(ctx), Mo: chorMoney(ctx), Gs: chorStation(ctx), Dr: chorDoor(ctx), Sh: chorShop(ctx) };
  const tBusier = S('Busier', 6);

  // ---- transitions (on ones), each starts on (or just before) its beat
  const TT = {
    T1: [B(1) - 0.25, B(1) + 0.2],      // page turn  kitchen -> porch
    T2: [B(2) - 0.2, B(2) + 0.36],      // rails      porch -> street
    T3: [B(3) - 0.22, B(3) + 0.5],      // fold       street -> money
    T4: [B(4) - 0.25, B(4) + 0.2],      // page turn  money -> station
    T5: [B(5) - 0.2, B(5) + 0.3],       // flats      station -> door
    T6: [tBusier - 0.12, tBusier + 0.5], // fold       door -> shop
  };
  const turnShade = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0, depthTest: false, depthWrite: false }));
  turnShade.renderOrder = 999; turnShade.frustumCulled = false;
  const fin = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 4; const g = c.getContext('2d'); const gr = g.createLinearGradient(0, 0, 256, 0); gr.addColorStop(0, 'rgba(0,0,0,0.6)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 4); const t = new THREE.CanvasTexture(c); return new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false })); })();
  fin.renderOrder = 998; fin.frustumCulled = false;
  const curl = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0xfff4dc, transparent: true, opacity: 0, depthTest: false, depthWrite: false }));
  curl.renderOrder = 1000; curl.frustumCulled = false;
  function pageTurn(set, u) { // the set's page lifts from the right and folds onto the spine at the left edge
    const a = EASE.io(u) * Math.PI / 2, sx = Math.max(0.0001, Math.cos(a));
    xf(set, { sx, vis: sx > 0.003 });
    const M = set.w.mid.inner; for (const m of [turnShade, fin, curl]) if (m.parent !== M) M.add(m);
    turnShade.position.set(540, -900, 59); turnShade.scale.set(2400, 3400, 1); turnShade.material.opacity = 0.6 * Math.pow(Math.sin(a), 1.4); turnShade.visible = true;
    fin.position.set(1100 + 200 / Math.max(0.2, sx), -1000, 58); fin.scale.set(400 / Math.max(0.2, sx), 3400, 1); fin.material.opacity = 0.9 * Math.sin(2 * a); fin.visible = true;
    curl.position.set(1080, -1000, 60); curl.scale.set(30, 3400, 1); curl.material.opacity = 0.5 * Math.sin(2 * a); curl.visible = true;
  }
  const noTurn = () => { turnShade.visible = false; fin.visible = false; curl.visible = false; };
  const foldLayers = (set, t, t0, gap, dur, up = true) => { // pop-up: each depth layer folds up from the stage floor in turn
    const order = ['back', 'deco', 'cab', 'mid', 'front']; order.forEach((k, j) => { const u = ramp(t, t0 + j * gap, t0 + j * gap + dur, up ? 'b' : 'i'); const a = up ? lerp(-Math.PI / 2, 0, u) : lerp(0, -Math.PI / 2, u); const o = set.w[k].outer; o.rotation.x = a; o.visible = a > -1.56; });
  };
  const inT = (t, T) => t >= TT[T][0] && t < TT[T][1], uT = (t, T, e = 'io') => ramp(t, TT[T][0], TT[T][1], e);

  function stage(i) {
    const t = i / FPS, tp = Math.floor(i / 2) * 2 / FPS;
    let over = null; noTurn();
    for (const s of Object.values(SETS)) xf(s, { vis: false });
    for (const pr of pairs) cast(pr, null, false);
    const on = (s, a, b) => t >= a && t < b;
    if (on(K, 0, TT.T1[1])) { xf(K, {}); C.K.update(t, tp); if (inT(t, 'T1')) { pageTurn(K, uT(t, 'T1', 'l')); over = K; } }
    if (on(P, TT.T1[0], TT.T2[1])) { xf(P, { dx: -1400 * uT(t, 'T2', 'io') }); C.P.update(t, tp); }
    if (on(St, TT.T2[0], B(3) + 0.1)) { const u = uT(t, 'T2', 'o'); xf(St, { dx: 1400 * (1 - u) + settle(t, TT.T2[1], -14, 16, 6) }); if (t > B(3) - 0.25) foldLayers(St, t, B(3) - 0.24, 0, 0.24, false); C.St.update(t, tp); }
    if (on(Mo, B(3) - 0.1, TT.T4[1])) { xf(Mo, {}); if (t < B(3) + 1) foldLayers(Mo, t, B(3) - 0.1, 0.07, 0.36, true); C.Mo.update(t, tp); if (inT(t, 'T4')) { pageTurn(Mo, uT(t, 'T4', 'l')); over = Mo; } }
    if (on(Gs, TT.T4[0], TT.T5[1] + 0.05)) { xf(Gs, {}); C.Gs.update(t, tp); }
    if (on(Dr, TT.T5[0], TT.T6[1])) { xf(Dr, {}); const u = uT(t, 'T5', 'o'), sb = settle(t, TT.T5[1], 10, 18, 7); Dr.h.halfL.position.x = -1100 * (1 - u) - sb; Dr.h.halfR.position.x = 1100 * (1 - u) + sb; if (inT(t, 'T5')) over = Dr;
      if (t > tBusier - 0.2) foldLayers(Dr, t, tBusier - 0.12, 0, 0.34, false); C.Dr.update(t, tp); }
    if (on(Sh, TT.T5[1], DUR + 1)) { xf(Sh, {}); C.Sh.update(t, tp); }
    TH.foot.forEach((m, k) => { const s = 1 + 0.05 * noise1(t * 6 + k * 3, k); m.scale.set(s, s, 1); });
    TH.fringe.forEach((m, k) => { m.rotation.z = 0.04 * Math.sin(t * 1.3 + k * 0.6); });
    return { over };
  }

  // ---- camera (on ones): centre in stage px on the puppet plane, zoom, focus depth
  const camK = (t) => { const u = ramp(t, B(0) + 0.2, B(1) - 0.3, 'io'); return { x: lerp(520, 575, u), y: lerp(1124, 1062, u), zoom: lerp(1.5, 1.1, u), focus: 0 }; };
  const beatOf = (t) => { let k = 0; for (let j = 0; j < NB; j++) if (t >= B(j)) k = j; return k; };
  const camShop = tr(C.Sh.cam.map(([tt, v]) => [tt, v, 'io']));
  function camStd(t) {
    const k = beatOf(t), end = k + 1 < NB ? B(k + 1) : DUR + 10;
    const push = ramp(t, B(k), end - 0.45) * (1 - ramp(t, end - 0.45, end - 0.02));
    let c = { x: 575, y: 1062, zoom: 1.1 + 0.035 * push, focus: 0 };
    if (k === 5) c = { x: lerp(575, 600, push), y: lerp(1062, 1050, push), zoom: 1.1 + 0.08 * push, focus: 0 };
    if (k === 6) { const v = camShop(t); c = { x: v[0], y: v[1], zoom: v[2], focus: 0 }; }
    return c;
  }
  function camera(i) {
    const t = i / FPS;
    if (t < TT.T1[0]) return camK(t);
    if (t < TT.T1[1]) { const a = camK(t), b = camStd(t), u = uT(t, 'T1'); return { x: lerp(a.x, b.x, u), y: lerp(a.y, b.y, u), zoom: lerp(a.zoom, b.zoom, u), focus: 0 }; }
    return camStd(t);
  }
  // ---- light (on ones): one look per set, blended across the transitions
  const LOOK = {
    K: { key: 0.85, keyCol: [1, 0.86, 0.68], keyDir: [-0.44, 0.54, 0.72], amb: 0.62, ambCol: [0.4, 0.5, 0.8], prac: { x: 512, y: 740, z: 330, i: 1.3e6, col: [1, 0.78, 0.5] }, warm: 0.25, expo: 1.0, vig: 0.5 },
    P: { key: 1.2, keyCol: [1, 0.95, 0.85], keyDir: [0.4, 0.6, 0.7], amb: 0.9, ambCol: [0.62, 0.72, 0.9], prac: { x: 900, y: 470, z: 400, i: 0.5e6, col: [1, 0.9, 0.7] }, warm: 0.12, expo: 1.0, vig: 0.42 },
    St: { key: 1.0, keyCol: [1, 0.72, 0.52], keyDir: [0.5, 0.45, 0.75], amb: 0.6, ambCol: [0.55, 0.45, 0.8], prac: { x: 640, y: 860, z: 220, i: 0.9e6, col: [1, 0.82, 0.55] }, warm: 0.2, expo: 1.0, vig: 0.5 },
    Mo: { key: 1.05, keyCol: [1, 0.92, 0.8], keyDir: [-0.4, 0.55, 0.72], amb: 0.78, ambCol: [0.6, 0.66, 0.72], prac: { x: 850, y: 1120, z: 260, i: 0.8e6, col: [1, 0.86, 0.6] }, warm: 0.15, expo: 1.0, vig: 0.46 },
    Gs: { key: 1.3, keyCol: [1, 0.96, 0.88], keyDir: [0.45, 0.6, 0.66], amb: 0.95, ambCol: [0.66, 0.76, 0.95], prac: { x: 900, y: 350, z: 500, i: 0.4e6, col: [1, 0.92, 0.7] }, warm: 0.1, expo: 1.0, vig: 0.4 },
    Dr: { key: 0.62, keyCol: [0.82, 0.84, 1], keyDir: [0.4, 0.5, 0.75], amb: 0.66, ambCol: [0.45, 0.5, 0.85], prac: { x: 440, y: 840, z: 130, i: 0.55e6, col: [1, 0.8, 0.52] }, warm: 0.1, expo: 1.0, vig: 0.52 },
    Sh: { key: 1.25, keyCol: [1, 0.95, 0.86], keyDir: [0.35, 0.6, 0.72], amb: 0.95, ambCol: [0.64, 0.74, 0.94], prac: { x: 900, y: 400, z: 500, i: 0.4e6, col: [1, 0.85, 0.6] }, warm: 0.12, expo: 1.0, vig: 0.44 },
  };
  const mixL = (a, b, u) => { const o = {}; for (const k in a) { if (k === 'prac') { o.prac = {}; for (const q in a.prac) o.prac[q] = Array.isArray(a.prac[q]) ? a.prac[q].map((v, j) => lerp(v, b.prac[q][j], u)) : lerp(a.prac[q], b.prac[q], u); } else o[k] = Array.isArray(a[k]) ? a[k].map((v, j) => lerp(v, b[k][j], u)) : lerp(a[k], b[k], u); } return o; };
  const seq = [['K', null], ['P', 'T1'], ['St', 'T2'], ['Mo', 'T3'], ['Gs', 'T4'], ['Dr', 'T5'], ['Sh', 'T6']];
  function lights(t) {
    let L = LOOK.K, who = 'K';
    for (let j = 1; j < seq.length; j++) { const [s, T] = seq[j]; if (t >= TT[T][0]) { L = mixL(LOOK[seq[j - 1][0]], LOOK[s], uT(t, T)); who = s; } }
    L = JSON.parse(JSON.stringify(L));
    const prev = { St: 'P', Mo: 'St', Gs: 'Mo', Dr: 'Gs', Sh: 'Dr', P: 'K' };
    for (const k of [who, prev[who]]) if (k && C[k] && C[k].light) C[k].light(t, L);
    return L;
  }
  return { stage, camera, lights };
}
