// c_kitchen.js: choreography for B0 (the kitchen hook) and B1 (the porch and the mailbox).
import { clamp, lerp, rng, put } from './paper.js';
import { FLOOR } from './sets.js';

const facePt = (P) => { const h = P.headF, d = P.dir, c = Math.cos(h.r), s = Math.sin(h.r); return [h.x + d * 44 * c + 84 * s, h.y + d * 44 * s - 84 * c]; };
export { facePt };

// ================================================================ B0: the kitchen
export function chorKitchen(C) {
  const { S, B, SETS, pairs, cast, tr, ramp, blink, settle, EASE } = C;
  const K = SETS.K, H = K.h, pr = pairs[0], ben = pr.ben, jer = pr.jerry;
  const tTwo = S('Two', 0), tFr = S('friends', 0), tLearn = S('learned', 0), tIce = S('ice', 0), tCream = S('cream', 0), tFive = S('five', 0), tMail = S('mail', 0), tCourse = S('course', 0), tEnd = B(1);
  const BX = H.bookAt[0], BY = H.bookAt[1], PW = 150 * 0.86, CX = H.coneAt[0], CY = H.coneAt[1];
  const flipU = (t) => ramp(t, tLearn - 0.04, tLearn + 0.34, 'io');
  const envGrab = tFive - 0.08, envUp = tMail - 0.02;
  const coneGrab = tIce - 0.12, coneUp = tCream + 0.02;
  // ---- Ben (left, faces right), seated on the stool
  const bSpine = tr([[0, 0.2], [tTwo - 0.06, 0.2], [tTwo + 0.16, 0.12, 'o'], [tLearn - 0.1, 0.12], [tLearn + 0.1, 0.32], [tLearn + 0.42, 0.24], [tIce, 0.16], [envGrab - 0.12, 0.16], [envGrab + 0.06, 0.34], [envUp, 0.06, 'o'], [tEnd + 1, 0.06]]);
  const bHead = tr([[0, 0.2], [tTwo - 0.06, 0.2], [tTwo + 0.16, -0.05, 'o'], [tLearn, -0.05], [tLearn + 0.12, 0.22], [tLearn + 0.5, 0.12], [tIce + 0.1, -0.08], [envGrab, 0.1], [envUp, -0.12, 'o'], [tCourse, -0.06], [tEnd + 1, -0.06]]);
  const bMouth = tr([[0, 'smile'], [tTwo + 0.1, 'grin'], [tLearn, 'smile'], [tIce + 0.2, 'o'], [tCream + 0.4, 'grin'], [tMail, 'oh'], [tCourse + 0.1, 'grin']]);
  const look = (P, t, pts) => { for (const [t1, p] of pts) if (t < t1) return p; return pts[pts.length - 1][1]; };
  // ---- Jerry (right, faces left), seated on the chair
  const jSpine = tr([[0, 0.12], [tTwo, 0.12], [tTwo + 0.2, 0.08, 'o'], [coneGrab - 0.1, 0.1], [coneGrab + 0.1, 0.24], [coneUp, 0.04, 'o'], [tCream + 0.5, 0.06], [tCream + 0.62, 0.12], [tCream + 0.8, 0.05], [tEnd + 1, 0.05]]);
  const jHead = tr([[0, 0.3], [tTwo, 0.3], [tTwo + 0.2, 0.0, 'o'], [coneUp - 0.1, -0.12], [tCream + 0.5, -0.12], [tCream + 0.62, 0.2], [tCream + 0.8, -0.05], [tMail, 0.06], [tEnd + 1, 0.06]]);
  const jMouth = tr([[0, 'flat'], [tTwo + 0.12, 'smile'], [coneUp - 0.1, 'oh'], [tCream + 0.5, 'o'], [tCream + 0.8, 'grin'], [tMail + 0.1, 'smile'], [tCourse + 0.2, 'grin']]);
  function update(t, tp) {
    cast(pr, K, true); ben.dir = 1; jer.dir = -1; pr.gB.position.z = 0; pr.gJ.position.z = 0;
    let world = { fB: [400, 1050], fJ: [640, 1040], hJ: [640, 1100], hB: [440, 1100] };
    for (let pass = 0; pass < 2; pass++) {
    const jr = rng(Math.round(tp * 30) * 613 + 17), J = (a) => (jr() - 0.5) * 2 * a;
    // the booklet: a loose page turns on "learned"
    const fu = flipU(tp), fsx = 0.86 * Math.cos(fu * Math.PI);
    put(H.pageFlip, BX + (fsx > 0 ? 2 : -2), BY - 2 - 10 * Math.sin(fu * Math.PI), 0, -5.7, fsx, 0.86); H.pageFlip.visible = Math.abs(fsx) > 0.01;
    // Ben
    const bh = [282, 1432 + 2 * Math.sin(tp * 1.7)];
    const ob = { hip: bh, spine: bSpine(tp) + 0.01 * Math.sin(tp * 1.8), head: bHead(tp), mouth: bMouth(tp), lid: Math.max(0.1, blink(tp, C.blinkAt(0, 0.31, 0.85))), eyeS: tp > tTwo && tp < tTwo + 0.5 ? 1.08 : 1,
      legN: { foot: [404, 1574] }, legF: { foot: [368, 1572] } };
    const bl = look(ben, tp, [[tTwo - 0.05, [BX + 30, BY - 30]], [tLearn - 0.08, world.fJ], [tLearn + 0.45, [BX - 40, BY - 40]], [envGrab - 0.05, [world.hJ[0], world.hJ[1] - 60]], [envUp, [436, 1262]], [tCourse, [430, 1040]], [99, world.fJ]]);
    ob.look = [bl[0], bl[1], 1];
    if (tp < tLearn - 0.1) ob.armN = { hand: [BX + 26, BY + 4 - 8 * ramp(tp, tTwo, tTwo + 0.2)], rotW: -1.25, shape: 'point', bend: 1 };
    else if (tp < tLearn + 0.42) { const u = fu, ex = BX + PW * Math.cos(u * Math.PI); ob.armN = { hand: [lerp(BX + 60, ex, ramp(tp, tLearn - 0.1, tLearn)), BY - 40 - 40 * Math.sin(u * Math.PI)], rotW: -1.2 - 0.4 * u, shape: 'mitt', bend: 1 }; }
    else if (tp < envGrab - 0.15) ob.armN = { hand: [lerp(BX - 100, 452, ramp(tp, tLearn + 0.42, tLearn + 0.7)), lerp(BY - 30, 1252, ramp(tp, tLearn + 0.42, tLearn + 0.7))], rotW: -1.4, bend: 1 };
    else if (tp < envGrab) { const u = ramp(tp, envGrab - 0.15, envGrab); ob.armN = { hand: [lerp(452, 446, u), lerp(1252, 1262, u)], rotW: -1.4, shape: 'fist', grip: u > 0.6, bend: 1 }; }
    else { const u = ramp(tp, envGrab, envUp, 'o'), wv = tp > envUp ? 0.12 * Math.sin((tp - envUp) * 11) * Math.exp(-(tp - envUp) * 0.8) : 0; ob.armN = { hand: [lerp(446, 438, u), lerp(1262, 1050, u)], rotW: lerp(-1.4, -2.6, u) + wv, shape: 'fist', grip: true, bend: 1 }; }
    ob.armF = { hand: [420 + 4 * Math.sin(tp * 1.3), 1254], rotW: -1.3, bend: 1 };
    // Jerry
    const jh = [758, 1414 + 2 * Math.sin(tp * 1.6 + 1)];
    const oj = { hip: jh, spine: jSpine(tp) + 0.01 * Math.sin(tp * 1.6 + 1), head: jHead(tp), mouth: jMouth(tp), lid: Math.max(0.1, blink(tp, C.blinkAt(0, 0.2, 0.78))), legN: { foot: [632, 1574] }, legF: { foot: [672, 1572] } };
    const jl = look(jer, tp, [[tTwo, [BX - 20, BY - 20]], [coneGrab - 0.1, world.fB], [tCream + 0.9, [world.hJ[0], world.hJ[1] - 70]], [tMail, world.fB], [99, [world.hB[0], world.hB[1] - 40]]]);
    oj.look = [jl[0], jl[1], 1];

    if (tp < tTwo + 0.1) oj.armN = { headRel: [46, 14], rot: 0.3, shape: 'fist', bend: 1 };
    else if (tp < coneGrab - 0.2) { const u = ramp(tp, tTwo + 0.1, tTwo + 0.4); oj.armN = { hand: [lerp(690, 604, u), lerp(1130, 1250, u)], rotW: lerp(2.6, 1.4, u), bend: 1 }; }
    else if (tp < coneGrab) { const u = ramp(tp, coneGrab - 0.2, coneGrab); oj.armN = { hand: [lerp(604, CX + 14, u), lerp(1250, CY - 6, u)], rotW: 1.5, shape: 'fist', grip: u > 0.7, bend: 1 }; }
    else { const u = ramp(tp, coneGrab, coneUp, 'o'), lick = ramp(tp, tCream + 0.45, tCream + 0.6) * (1 - ramp(tp, tCream + 0.7, tCream + 0.85)); oj.armN = { hand: [lerp(CX + 14, 664, u) - 14 * lick, lerp(CY - 6, 1080, u) - 10 * lick], rotW: 1.5, shape: 'fist', grip: true, bend: 1 }; }
    oj.armF = { hand: [664 + 3 * Math.sin(tp * 1.2), 1252], rotW: 1.35, bend: 1 };
    ben.apply(ob, Math.round(tp * 30)); jer.apply(oj, Math.round(tp * 30));
    world = { fB: facePt(ben), fJ: facePt(jer), hJ: [jer.hand.N.x, jer.hand.N.y], hB: [ben.hand.N.x, ben.hand.N.y] };
    }
    // the cone follows Jerry's hand once he has it
    if (tp >= coneGrab) { const hd = jer.hand.N; const cx = hd.x - 2, cy = hd.y + 18; put(H.coneM, hd.x, hd.y + 40, 0, 21.8, 1.1, 1.1); put(H.scoopM, hd.x, hd.y - 44, 0, 21.9, 1.1, 1.1); }
    else { put(H.coneM, CX, CY + 48, 0, -4.8, 1.1, 1.1); put(H.scoopM, CX, CY - 36, 0, -4.7, 1.1, 1.1); }
    // the envelope follows Ben's hand
    if (tp >= envGrab) { const hd = ben.hand.N, u = ramp(tp, envGrab, envGrab + 0.2); put(H.env, hd.x + 30, hd.y - 26, -0.1 + 0.25 * (hd.r + 2.6), 22.6, lerp(0.62, 0.8, u), lerp(0.42, 0.8, u)); }
    else put(H.env, 436, 1272, 0.12, -4.2, 0.62, 0.42);
    // the room breathes
    H.steam.forEach((m, k) => { const u = ((tp * 0.42 + k / 3) % 1); put(m, 398 + 5 * Math.sin(u * 5 + k * 2), 1218 - u * 46, 0.2 * Math.sin(u * 6 + k), -5.25 + k * 0.01, 0.8 + 0.5 * u, 0.7 + 0.6 * u); m.material.opacity = 0.5 * Math.sin(Math.min(1, u * 1.15) * Math.PI); });
    put(H.clockS, H.clock[0], H.clock[1], Math.floor(tp + 20) * Math.PI / 30, 4.0);
    H.stars.forEach((m, k) => { const s = 1 + 0.3 * Math.sin(tp * 3 + k * 1.7); m.scale.set(s, s, 1); });
    H.vines.forEach((v) => { let x = v.x, y = v.y; v.leaves.forEach((m, k) => { const a = 0.05 * Math.sin(tp * 1.3 + v.ph + k * 0.5) * (k + 1); put(m, x, y + k * 26, Math.PI + a + (k % 2 ? 0.5 : -0.5), m.position.z); x += Math.sin(a) * 26; }); });
    const L = H.lamp, sway = 0.012 * Math.sin(tp * 1.7) + 0.005 * Math.sin(tp * 2.9 + 1), ca = Math.cos(sway), sa = Math.sin(sway);
    for (const m of L.parts) { const [ox, oy] = m.userData.off; m.position.x = L.x + ox * ca - oy * sa; m.position.y = -(L.y + ox * sa + oy * ca); m.rotation.z = -sway; }
    H.lampSway = sway;
  }
  return { update, light: (t, Lt) => { if (t < B(1) + 0.3) { const sw = H.lampSway || 0; Lt.prac.x = H.lamp.x - Math.sin(sw) * 478; } } };
}

// ================================================================ B1: the porch
export function chorPorch(C) {
  const { S, B, SETS, pairs, cast, tr, ramp, blink, settle, EASE, placeHang } = C;
  const P = SETS.P, H = P.h, pr = pairs[1], ben = pr.ben, jer = pr.jerry;
  const b0 = B(1), tBen = S('Ben', 1), tJerry = S('Jerry', 1), tGreen = S('Greenfield', 1), tSplit = S('split', 1), tThe = S('the', 1, 0), tPenn = S('Penn', 1), tState = S('State', 1), tCorr = S('correspondence', 1),
    tThe2 = S('the', 1, 1), tTests = S('tests', 1), tOpen = S('open', 1), tBook = S('book', 1), tEnd = B(2);
  const [MX, MY] = H.mail;
  const cardBenLand = Math.max(tBen + 0.28, b0 + 0.2), cardJerLand = tJerry + 0.24;
  const drop = (t, tl, y1, dur = 0.32) => { const u = ramp(t, tl - dur, tl, 'i'); return lerp(-500, y1, u) - settle(t, tl, 22, 16, 5); };
  const billPick = tSplit - 0.6, billJ = tSplit - 0.3, billTear = tSplit, doorOpen1 = tThe - 0.04, inMail = tPenn - 0.22, doorClose1 = tPenn - 0.2;
  const flagUp = tPenn - 0.04, door2 = tPenn + 0.06, pop0 = tPenn + 0.12, pop1 = tState + 0.08;
  const testPick = tThe2 - 0.06, testUp = tTests + 0.12, coverFlip0 = tOpen - 0.06, coverFlip1 = tBook - 0.02;
  const bodyBen = (t) => { const bow = ramp(t, cardBenLand, cardBenLand + 0.18) * (1 - ramp(t, cardBenLand + 0.4, cardBenLand + 0.65)); return bow; };
  const bodyJer = (t) => { const bow = ramp(t, cardJerLand, cardJerLand + 0.18) * (1 - ramp(t, cardJerLand + 0.4, cardJerLand + 0.65)); return bow; };
  const bookAt = (t) => { const u = ramp(t, pop0, pop1, 'b'), bob = settle(t, pop1, 10, 13, 3.2); return { x: MX, y: lerp(MY + 10, 880, u) + bob, s: lerp(0.22, 1, ramp(t, pop0, pop1, 'o')), up: t >= pop0 }; };
  function update(t, tp) {
    cast(pr, P, true); ben.dir = 1; jer.dir = -1; pr.gB.position.z = 0; pr.gJ.position.z = 0;
    const f2 = Math.round(tp * 30);
    // the sun rises on its string at the top of the beat, then hangs and turns a little
    placeHang(H.sun, 900, lerp(1240, 470, ramp(t, b0 - 0.05, b0 + 1.4, 'o')) + 4 * Math.sin(t * 0.9), 0.02 * Math.sin(t * 0.7));
    // name cards
    placeHang(H.cardBen, 320, drop(t, cardBenLand, 585), 0.03 * Math.sin((t - cardBenLand) * 2.2) * Math.exp(-Math.max(0, t - cardBenLand) * 0.6) + 0.006 * Math.sin(t * 1.3));
    placeHang(H.cardJerry, 690, drop(t, cardJerLand, 530), -0.03 * Math.sin((t - cardJerLand) * 2.0) * Math.exp(-Math.max(0, t - cardJerLand) * 0.6) + 0.006 * Math.sin(t * 1.1 + 1));
    // Ben
    let world = { fB: [400, 940], fJ: [700, 900], hJ: [700, 1000] };
    for (let pass = 0; pass < 2; pass++) {
    const bx = 318, bh = [bx, 1305 + 1.5 * Math.sin(tp * 1.8)], jx = 770, jh = [jx, 1257 + 1.5 * Math.sin(tp * 1.6 + 1)];
    const laugh = (ph) => { const w = tp - tBook - ph; return w > 0 && w < 1.6 ? 5 * Math.exp(-w * 1.6) * Math.abs(Math.sin(w * 10)) : 0; };
    const ob = C.standPose(ben, bx, { hip: [bh[0], bh[1] + laugh(0)], spine: 0.03 + 0.22 * bodyBen(tp), head: 0.1 * bodyBen(tp), mouth: tp > tBook ? 'grin' : tp > pop0 ? 'oh' : tp > billTear ? 'o' : 'smile', lid: Math.max(0.1, blink(tp, C.blinkAt(1, 0.34, 0.82, 0.97))) });
    const oj = C.standPose(jer, jx, { hip: [jh[0], jh[1] + laugh(0.06)], spine: 0.03 + 0.2 * bodyJer(tp), head: -0.08 + 0.12 * bodyJer(tp), mouth: tp > tBook ? 'grin' : tp > pop0 ? 'oh' : tp > testUp ? 'smirk' : 'smile', lid: Math.max(0.1, blink(tp, C.blinkAt(1, 0.22, 0.58, 0.94))) });
    const bk = bookAt(tp);
    // looks
    let lb = [MX, 1000], lj = [MX, 1000];
    if (tp < cardBenLand + 0.5) { lb = [320, 640]; lj = world.fB; } else if (tp < cardJerLand + 0.5) { lb = [690, 600]; lj = [690, 600]; }
    else if (tp < billTear + 0.3) { lb = [540, 1090]; lj = [540, 1090]; } else if (tp < pop0) { lb = [MX, MY]; lj = [MX, MY]; }
    else if (tp < testPick) { lb = [bk.x, bk.y]; lj = [bk.x, bk.y]; } else if (tp < coverFlip0) { lb = [world.hJ[0], world.hJ[1] - 60]; lj = [700, 940]; }
    else if (tp < tBook) { lb = [bk.x - 60, bk.y]; lj = [bk.x - 40, bk.y]; } else { lb = world.fJ; lj = world.fB; }
    ob.look = [lb[0], lb[1], 1]; oj.look = [lj[0], lj[1], 1];
    // arms: the bill
    const L0 = [500, 1096], R0 = [580, 1096];
    const tearU = ramp(tp, billTear, billTear + 0.2, 'o'), inU = ramp(tp, doorOpen1 + 0.12, inMail, 'io');
    const Lp = [lerp(lerp(L0[0], 470, tearU), MX - 12, inU), lerp(lerp(L0[1], 1086, tearU), MY + 8, inU)], Rp = [lerp(lerp(R0[0], 616, tearU), MX + 12, inU), lerp(lerp(R0[1], 1086, tearU), MY + 8, inU)];
    const billOn = tp >= billPick && tp < inMail, jOn = tp >= billJ && tp < inMail;
    if (tp < billPick - 0.25) ob.armN = { hand: [bx + 30, 1336], rotW: -0.2, bend: 1 };
    else if (tp < billPick) { const u = ramp(tp, billPick - 0.25, billPick); ob.armN = { hand: [lerp(bx + 30, MX - 50, u), lerp(1336, 1040, u)], rotW: -1.2, shape: 'fist', grip: u > 0.7, bend: 1 }; }
    else if (tp < inMail + 0.12) ob.armN = { hand: [Lp[0] - 30, Lp[1] + 6], rotW: -1.5 + 0.4 * tearU, shape: 'fist', grip: true, bend: 1 };
    else if (tp < coverFlip0 - 0.25) { const u = ramp(tp, inMail + 0.12, inMail + 0.4); ob.armN = { hand: [lerp(MX - 40, bx + 40, u), lerp(MY, 1320, u)], rotW: -0.3, bend: 1 }; }
    else if (tp < coverFlip1 + 0.1) { const u = ramp(tp, coverFlip0, coverFlip1), sx = Math.cos(u * Math.PI), ex = bk.x - 75 + 150 * sx; ob.armN = { hand: [lerp(bx + 40, ex, ramp(tp, coverFlip0 - 0.25, coverFlip0)), lerp(1320, bk.y + 60, ramp(tp, coverFlip0 - 0.25, coverFlip0)) - 30 * Math.sin(u * Math.PI)], rotW: -1.6, shape: 'mitt', bend: 1 }; }
    else ob.armN = { hand: [lerp(bk.x - 140, bx + 60, ramp(tp, coverFlip1 + 0.1, coverFlip1 + 0.4)), lerp(bk.y + 40, 1150, ramp(tp, coverFlip1 + 0.1, coverFlip1 + 0.4))], rotW: -2.4, shape: 'fist', bend: 1 };
    ob.armF = { hand: [bx - 6 + 3 * Math.sin(tp * 1.4), 1334], rotW: -0.1, bend: 1 };
    if (tp < billJ - 0.25) oj.armN = { hand: [jx - 30, 1290], rotW: 0.2, bend: 1 };
    else if (tp < billJ) { const u = ramp(tp, billJ - 0.25, billJ); oj.armN = { hand: [lerp(jx - 30, R0[0] + 30, u), lerp(1290, R0[1] + 6, u)], rotW: 1.5, shape: 'fist', grip: u > 0.7, bend: 1 }; }
    else if (tp < inMail + 0.12) oj.armN = { hand: [Rp[0] + 30, Rp[1] + 6], rotW: 1.5 - 0.4 * tearU, shape: 'fist', grip: true, bend: 1 };
    else if (tp < testPick - 0.2) { const u = ramp(tp, inMail + 0.12, inMail + 0.4); oj.armN = { hand: [lerp(MX + 40, jx - 30, u), lerp(MY, 1290, u)], rotW: 0.2, bend: 1 }; }
    else if (tp < testPick) { const u = ramp(tp, testPick - 0.2, testPick); oj.armN = { hand: [lerp(jx - 30, MX + 60, u), lerp(1290, 1036, u)], rotW: 1.4, shape: 'fist', grip: u > 0.7, bend: 1 }; }
    else { const u = ramp(tp, testPick, testUp, 'o'); oj.armN = { hand: [lerp(MX + 60, 662, u), lerp(1036, 1084, u) + 3 * Math.sin(tp * 2)], rotW: lerp(1.4, 2.8, u), shape: 'fist', grip: true, bend: 1 }; }
    oj.armF = { hand: [jx + 8, 1288], rotW: 0.1, bend: 1 };
    if (tp > pop0 && tp < pop1 + 0.3) { const u = ramp(tp, pop0, pop0 + 0.15) * (1 - ramp(tp, pop1, pop1 + 0.3)); ob.spine -= 0.12 * u; oj.spine -= 0.12 * u; ob.eyeS = oj.eyeS = 1 + 0.15 * u; }
    ben.apply(ob, f2); jer.apply(oj, f2);
    world = { fB: facePt(ben), fJ: facePt(jer), hJ: [jer.hand.N.x, jer.hand.N.y] };
    }
    const bx = 318, L0 = [500, 1096], R0 = [580, 1096], bk = bookAt(tp);
    const tearU = ramp(tp, billTear, billTear + 0.2, 'o'), inU = ramp(tp, doorOpen1 + 0.12, inMail, 'io');
    const Lp = [lerp(lerp(L0[0], 470, tearU), MX - 12, inU), lerp(lerp(L0[1], 1086, tearU), MY + 8, inU)], Rp = [lerp(lerp(R0[0], 616, tearU), MX + 12, inU), lerp(lerp(R0[1], 1086, tearU), MY + 8, inU)];
    const billOn = tp >= billPick && tp < inMail, jOn = tp >= billJ && tp < inMail;
    // the bill: lying on the mailbox, picked up, torn, posted
    const lying = tp < billPick;
    const vis = tp < inMail + 0.04, sIn = lerp(1, 0.35, inU);
    if (lying) { put(H.bill.L, MX - 10, MY - 92, 0.05, 1.5, 0.9, 0.28); put(H.bill.R, MX - 10, MY - 92, 0.05, 1.5, 0.9, 0.28); }
    else { const hb = ben.hand.N, hj = jer.hand.N; const lx = billOn ? hb.x + 30 : Lp[0], rx = jOn ? hj.x - 30 : (tp < billJ ? Lp[0] : Rp[0]);
      const ly = billOn ? hb.y - 6 : Lp[1], ry = jOn ? hj.y - 6 : ly;
      put(H.bill.L, lx + 45, ly, -0.28 * tearU * (1 - inU), 23.6, sIn, sIn); put(H.bill.R, (tp < billJ ? lx + 45 : rx - 45), ry, 0.28 * tearU * (1 - inU), 23.6, sIn, sIn); }
    H.bill.L.visible = H.bill.R.visible = vis;
    // mailbox: door opens to post the halves, closes; the flag pops up; the door drops again and the booklet springs out
    const d1 = ramp(tp, doorOpen1, doorOpen1 + 0.14, 'o') * (1 - ramp(tp, doorClose1 + 0.04, doorClose1 + 0.16, 'i'));
    const d2 = ramp(tp, door2, door2 + 0.12, 'b');
    C.foldFlap(H.mailDoorF, -(1.45 * Math.max(d1, d2))); H.mailDoorF.outer.visible = true;
    const fl = tp < flagUp ? 1.5 : 1.5 * (1 - EASE.b(clamp((tp - flagUp) / 0.16)));
    put(H.flag, MX + 92, MY + 20, fl, 1.6);
    H.mailIn.visible = Math.max(d1, d2) > 0.02;
    // booklet on its spring
    const bg = H.bookG; bg.visible = bk.up; bg.position.set(bk.x - 75 * bk.s, -bk.y, 25); bg.scale.set(bk.s, bk.s, 1);
    const cu = ramp(tp, coverFlip0, coverFlip1, 'io'), csx = Math.cos(cu * Math.PI);
    const bkH = H.book; put(bkH.cover, 0, 0, 0, 0.4, Math.max(0.001, csx), 1); bkH.cover.visible = csx > 0.002; put(bkH.inside, 0, 0, 0, 0.3, Math.min(-0.001, csx), 1); bkH.inside.visible = csx < -0.002; put(bkH.right, 0, 0, 0, 0.1, 1, 1);
    const sTop = bk.y + 98 * bk.s, sLen = Math.max(4, (MY + 30) - sTop);
    put(H.spring, MX, MY + 30, 0.02 * Math.sin(tp * 6) * Math.exp(-Math.max(0, tp - pop1) * 2), 1.2, 0.8 + 0.2 * bk.s, sLen / 150); H.spring.visible = bk.up;
    // the test sheet: lying on the box, then held up to us
    if (tp < testPick) put(H.test, MX + 40, MY - 94, -0.04, 1.4, 0.8, 0.22); else { const hj = jer.hand.N, u = ramp(tp, testPick, testUp); put(H.test, hj.x - 20, hj.y - 70 * u, -0.08 * u, 23.2, lerp(0.8, 1.05, u), lerp(0.22, 1.05, u)); }
  }
  return { update, light: (t, Lt) => { if (t > B(1) - 0.3 && t < B(2) + 0.6) { Lt.prac.x = 900; Lt.prac.y = lerp(1240, 470, ramp(t, b0, b0 + 1.4, 'o')) ; } } };
}
