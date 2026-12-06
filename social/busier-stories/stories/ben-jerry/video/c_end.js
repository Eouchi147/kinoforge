// c_end.js: choreography for B5 (the door: the lesson) and B6 (keep it open; the cafe that never closes; the Busier card).
import { clamp, lerp, rng, put } from './paper.js';
import { FLOOR, placeHang } from './sets.js';
import { facePt } from './c_kitchen.js';

// ================================================================ B5 and the first line of B6: the door
export function chorDoor(C) {
  const { S, B, SETS, pairs, cast, ramp, blink, settle, standPose } = C;
  const Dr = SETS.Dr, H = Dr.h, pr = pairs[1], ben = pr.ben;
  const b5 = B(5), tLesson = S('lesson', 5), tNeed = S('need', 5), tExpert = S('expert', 5), tStart = S('start', 5), tLearn = S('learn', 5), tOpening = S('opening', 5), tDoor = S('door', 5);
  const tOnce = S('Once', 6), tKeep = S('keep', 6), tOpen2 = S('open', 6, 1), tBusier = S('Busier', 6);
  const toss0 = tStart - 0.1, toss1 = tStart + 0.45, walk0 = tLearn - 0.25, walk1 = tLearn + 0.35, open0 = tOpening - 0.04, open1 = tDoor + 0.25, kick = tKeep - 0.04, thumb = tOpen2 - 0.06;
  const HX = 808, KX = 545 - 808, KY = 1180;
  const doorA = (t) => 1.15 * ramp(t, open0, open1, 'io') + settle(t, open1, 0.03, 9, 3);
  const knobAt = (t) => { const a = doorA(t); return [HX + KX * Math.cos(a), KY, -KX * Math.sin(a)]; };
  function update(t, tp) {
    cast(pr, Dr, true, H.halfL); pr.gJ.visible = false; ben.dir = 1; pr.gB.position.z = 4;
    const f2 = Math.round(tp * 30);
    const wu = ramp(tp, walk0, walk1, 'io'), bx = lerp(300, 410, wu);
    const shrug = ramp(tp, tExpert - 0.1, tExpert + 0.1, 'o') * (1 - ramp(tp, tStart - 0.15, tStart));
    const think = ramp(tp, tNeed - 0.1, tNeed + 0.1) * (1 - ramp(tp, tExpert - 0.1, tExpert));
    const awe = ramp(tp, tDoor, tDoor + 0.3) * (1 - ramp(tp, tKeep - 0.3, tKeep));
    const step = Math.sin(wu * Math.PI * 2) * (wu > 0 && wu < 1 ? 1 : 0);
    const ob = standPose(ben, bx, { mouth: tp > thumb ? 'grin' : awe > 0.3 ? 'oh' : shrug > 0.3 ? 'smirk' : think > 0.3 ? 'flat' : tp > tStart ? 'smile' : 'flat', lid: Math.max(0.1, blink(tp, C.blinkAt(5, 0.6, 1.05, 1.35))) });
    ob.legN = { foot: [bx + 16 + 30 * Math.max(0, step), FLOOR - 25 - 18 * Math.max(0, step)] }; ob.legF = { foot: [bx - 16 + 30 * Math.max(0, -step), FLOOR - 27 - 18 * Math.max(0, -step)] };
    ob.hip = [bx, ob.hip[1] - 6 * Math.abs(step)];
    ob.spine = 0.03 - 0.08 * awe + 0.01 * Math.sin(tp * 1.8); ob.head = -0.1 * think - 0.15 * awe;
    const kn = knobAt(tp);
    let look = [ben.hand && ben.hand.N ? 380 : 380, 1080];
    if (tp < tNeed - 0.1) look = [bx + 70, 1120]; else if (tp < tExpert + 0.1) look = [bx + 120, 800]; else if (tp < toss1) look = [bx - 120, 1300]; else if (tp < tKeep - 0.3) look = [670, 1100]; else if (tp < thumb) look = [600, 1560]; else look = null;
    if (look) ob.look = [look[0], look[1], 1]; else { ob.eye = [-0.3, 0.05]; ob.turn = -0.6; }
    // the booklet in his hand, then tossed over his shoulder
    if (tp < toss0) ob.armN = { hand: [bx + 70 - 20 * think, 1150 - 30 * think], rotW: -2.2, shape: 'fist', grip: true, bend: 1 };
    else if (tp < tStart + 0.1) { const u = ramp(tp, toss0, tStart + 0.1); ob.armN = { hand: [lerp(bx + 70, bx - 60, u), lerp(1150, 1000, u)], rotW: -2.2 - u, shape: 'open', bend: 1 }; }
    else if (tp < open0 - 0.2) { const u = ramp(tp, tStart + 0.1, tStart + 0.4); ob.armN = { hand: [lerp(bx - 60, bx + 22, u), lerp(1000, 1310, u)], rotW: -0.2, bend: 1 }; }
    else if (tp < tDoor + 0.05) { const u = ramp(tp, open0 - 0.2, open0); ob.armN = { hand: [lerp(bx + 22, kn[0] - 6, u), lerp(1310, KY + 4, u)], rotW: -1.5, shape: 'fist', grip: u > 0.8, bend: 1 }; }
    else if (tp < thumb - 0.2) { const u = ramp(tp, tDoor + 0.05, tDoor + 0.35); ob.armN = { hand: [lerp(kn[0] - 6, bx + 40, u), lerp(KY + 4, 1300, u)], rotW: -0.3, bend: 1 }; }
    else { const u = ramp(tp, thumb - 0.2, thumb, 'o'); ob.armN = { hand: C.rel(ben, ob.hip, lerp(40, 70, u), lerp(-10, -230, u)), rotW: lerp(-0.3, -3.0, u), shape: 'fist', grip: true, bend: 1 }; }
    if (shrug > 0.01) { ob.armN = { hand: C.rel(ben, ob.hip, 70, lerp(10, -120, shrug)), rotW: -2.2, shape: 'open', grip: false, bend: 1 }; ob.armF = { hand: C.rel(ben, ob.hip, lerp(-8, -70, shrug), lerp(30, -110, shrug)), rotW: 2.0, shape: 'open', bend: 1 }; }
    if (think > 0.01 && tp < toss0) ob.armF = { headRel: [lerp(20, 10, think), lerp(60, -150, think)], rot: 0.4, shape: 'mitt', bend: 1 };
    // the kick: his near foot pushes the wedge under the open door
    const ku = ramp(tp, kick - 0.18, kick, 'o') * (1 - ramp(tp, kick + 0.1, kick + 0.3));
    if (ku > 0) ob.legN = { foot: [bx + 16 + 90 * ku, FLOOR - 25 - 30 * Math.sin(ku * Math.PI)], rot: -0.2 * ku };
    ben.apply(ob, f2);
    // the booklet
    const bk = H.book;
    if (tp < toss0 + 0.18) { const hd = ben.hand.N; put(bk, hd.x + 18, hd.y - 20, hd.r + 2.2 - 1.6, 33.3, 0.62, 0.62); }
    else { const u = ramp(tp, toss0 + 0.18, toss1, 'l'), x0 = bx - 40, y0 = 980; put(bk, lerp(x0, 90, u), lerp(y0, 1540, u * u) - 220 * Math.sin(u * Math.PI), -0.6 - 5 * u, 33.3, 0.62, lerp(0.62, 0.22, ramp(tp, toss1 - 0.08, toss1))); }
    // the door on its hinge, the knob with it, the light from inside
    const a = doorA(tp); H.door.rotation.y = a; H.knob.position.set(kn[0], -KY, -19.1 + kn[2]); H.knob.visible = a < 1.0;
    const lit = ramp(tp, open0, open1);
    H.insideGlow.material.opacity = 0.0; H.spill.material.opacity = 0.65 * lit; H.spill.visible = lit > 0.01;
    // the wedge: kicked into place under the door's edge
    const wu2 = ramp(tp, kick - 0.06, kick + 0.1, 'o'), dEdge = HX + KX * Math.cos(1.15) - 30;
    put(H.wedge, lerp(bx + 140, dEdge, wu2), FLOOR - 26 + settle(tp, kick + 0.1, -2, 30, 10), 0, 31.8);
    H.sconce.scale.setScalar(1 + 0.04 * Math.sin(t * 7) * Math.sin(t * 3.1));
  }
  const light = (t, L) => { if (t > b5 - 0.4 && t < tBusier + 0.5) { const fo = 1 - ramp(t, tBusier - 0.15, tBusier + 0.2); if (fo <= 0) return; const lit = ramp(t, open0, open1); L.prac.x = lerp(L.prac.x, lerp(440, 670, lit), fo); L.prac.y = lerp(L.prac.y, lerp(840, 1150, lit), fo); L.prac.z = lerp(L.prac.z, lerp(130, 160, lit), fo); L.prac.i = lerp(L.prac.i, lerp(0.55e6, 1.1e6, lit), fo); L.warm += 0.25 * lit * fo; } };
  return { update, light, doorA };
}

// ================================================================ B6: the cafe that never closes, its three helpers, the Busier card
// "Busier" the cafe pops up, its plinth on "system"; "never closes" the wheel turns to night and the Open sign lights;
// "customers order ahead on your website" the phone folds up on the cafe's website, "Order ahead" is tapped on "ahead",
// the order is placed on "website" and its paper slip flies into the cafe; "a chat answers their questions" a question
// bubble drops on "chat", the answer bubble types on "answers" and fills on "questions"; "an AI receptionist picks up
// every call" the phone rings on "AI", the card "AI receptionist" swings in on "receptionist", the call is picked up on
// "picks"; "day and night" the wheel turns to day and back to night; the Busier card drops on "busier.ca" and holds.
export function chorShop(C) {
  const { S, E, SETS, ramp, settle, placeHang } = C;
  const Sh = SETS.Sh, H = Sh.h;
  const tBusier = S('Busier', 6), tSys = S('system', 6), tNever = S('never', 6), tCloses = E('closes', 6), tCust = S('customers', 6), tAhead = S('ahead', 6), tWeb = S('website', 6),
    tChat = S('chat', 6), tAns = S('answers', 6), tQs = S('questions', 6), tAI = S('AI', 6), tRec = S('receptionist', 6), tPicks = S('picks', 6), tDay = S('day', 6), tNight = S('night', 6), tCa = S('busierca', 6);
  const shop0 = tBusier + 0.08, plinth0 = tSys - 0.05, phone0 = tCust - 0.2, ring0 = S('an', 6) - 0.05, lockL = tCa + 0.06, out0 = lockL - 0.45, out1 = lockL - 0.05;
  const fold = (t, a, d = 0.38) => lerp(-Math.PI / 2, 0, ramp(t, a, a + d, 'b'));
  // the wheel: night on "never closes", day on "day", night again on "night" (the moon is up when w is odd)
  const wheelW = (t) => ramp(t, tNever - 0.1, tCloses - 0.1, 'io') + ramp(t, tDay - 0.12, tDay + 0.3, 'io') + ramp(t, tNight - 0.12, tNight + 0.4, 'io');
  const night = (t) => (1 - Math.cos(Math.PI * wheelW(t))) / 2;
  const swing = (t, tl, amp = 1.1) => { if (t < tl) return amp; const w = t - tl; return amp * Math.exp(-w * 2.6) * Math.cos(w * 7.5); };
  const drop = (tp, tl, y1) => lerp(-420, y1, ramp(tp, tl - 0.32, tl, 'o')) - 1500 * ramp(tp, out0, out1, 'i');
  let screenKey = '', bubKey = '';
  function update(t, tp) {
    C.foldFlap(H.shopF, fold(t, shop0, 0.42)); C.foldFlap(H.plinthF, fold(t, plinth0, 0.36)); C.foldFlap(H.phoneF, fold(t, phone0, 0.34));
    // the phone: the website, the tap, the order placed; then the call rings and is picked up
    const f2 = Math.floor(tp * 30);
    const mode = tp >= tPicks ? 3 : tp >= ring0 ? 1 : tp >= tWeb ? 5 : tp >= tAhead ? 4 : 0;
    const uTap = ramp(tp, tAhead, tWeb);
    const key = mode + ':' + (mode === 1 || mode === 3 ? f2 : mode === 4 ? Math.round(uTap * 8) : 0);
    if (key !== screenKey) { H.screen.userData.redraw({ mode, f: f2, u: uTap }); screenKey = key; }
    H.phoneF.outer.rotation.z = mode === 1 ? 0.035 * Math.sin(tp * 70) : 0;
    // the order slip: out of the phone on "website", over in an arc and in through the cafe door
    const tu = ramp(tp, tWeb + 0.05, tWeb + 0.75, 'io');
    H.ticket.visible = tp > tWeb + 0.05 && tu < 0.98;
    H.ticket.position.set(lerp(290, 745, tu), -(lerp(1060, 1300, tu) - 340 * Math.sin(tu * Math.PI)), 23.2);
    H.ticket.rotation.z = -0.5 * Math.sin(tu * Math.PI) + 0.2 * tu; const ts = lerp(1.1, 0.55, tu); H.ticket.scale.set(ts, ts, 1);
    // the chat: the question drops in, the answer types, then fills; both fly out before the card
    placeHang(H.qB, 470, drop(tp, tChat, 360) - settle(tp, tChat, 10, 14, 5), swing(tp, tChat, 0.25) + 0.012 * Math.sin(tp * 1.6)); H.qB.visible = tp > tChat - 0.34 && tp < out1;
    placeHang(H.aB, 680, drop(tp, tAns, 540) - settle(tp, tAns, 10, 14, 5), swing(tp, tAns, -0.25) + 0.012 * Math.sin(tp * 1.4 + 1)); H.aB.visible = tp > tAns - 0.34 && tp < out1;
    const bm = tp >= tQs - 0.05 ? 2 : tp >= tAns + 0.1 ? 1 : 0, bk = bm + ':' + (bm === 1 ? f2 : 0);
    if (bk !== bubKey) { H.aB.children[0].userData.redraw({ mode: bm, f: f2 }); bubKey = bk; }
    // the receptionist card swings in over the phone
    placeHang(H.recCard, 300, drop(tp, tRec, 760), swing(tp, tRec, 0.5) + 0.01 * Math.sin(tp * 1.7)); H.recCard.visible = tp > tRec - 0.34 && tp < out1;
    // day and night: the wheel turns, the night flat is flown in, windows, bulbs and the Open sign glow
    const n = night(t); H.wheel.rotation.z = -Math.PI * wheelW(t);
    placeHang(H.night, 0, lerp(-80, 1300, n), 0); H.night.visible = n > 0.001;
    const glow = 0.85 + 0.5 * n; H.winGlow.material.color.setScalar(glow); H.winGlow.material.opacity = 0.18 + 0.5 * n; H.doorGlow.material.opacity = 0.18 + 0.5 * n;
    H.openSign.material.color.setScalar(0.62 + 0.75 * n + 0.04 * n * Math.sin(t * 9));
    H.bulbs.forEach((b, k) => { b.material.color.setScalar(0.7 + 0.8 * n + 0.08 * Math.sin(t * 5 + k)); });
    H.roofLights.forEach((m, k) => { m.visible = n > 0.3 + k * 0.06; });
    H.clouds.forEach((c, k) => { c.position.x = c.userData.x0 === undefined ? (c.userData.x0 = c.position.x) : c.userData.x0 + 10 * Math.sin(t * 0.3 + k); });
    // the Busier card drops on two strings on "busier.ca" and holds, alive, to the last frame
    const ly = lerp(-700, 600, ramp(tp, lockL - 0.3, lockL, 'i')) - settle(t, lockL, 14, 13, 4) + 3 * Math.sin(t * 1.3);
    placeHang(H.lock, 517, ly, 0.03 * Math.sin((t - lockL) * 2.0) * Math.exp(-Math.max(0, t - lockL) * 0.9) + 0.008 * Math.sin(t * 1.1), 0.88); H.lock.visible = tp > lockL - 0.32;
  }
  const light = (t, L) => { const n = night(t), lk = ramp(t, lockL - 0.2, lockL + 0.3); L.key *= lerp(1, 0.42, n) * (1 - 0.15 * lk); L.amb *= lerp(1, 0.62, n); L.ambCol = L.ambCol.map((v, k) => lerp(v, [0.38, 0.45, 0.85][k], n)); L.keyCol = L.keyCol.map((v, k) => lerp(v, [0.62, 0.7, 1][k], n));
    L.prac.x = lerp(900, 480, n); L.prac.y = lerp(400, 1250, n); L.prac.z = lerp(500, 220, n); L.prac.i = lerp(0.4e6, 1.3e6, n); L.prac.col = [1, 0.8, 0.55]; L.vig += 0.12 * lk; };
  // camera beats inside B6 (stage px centre and zoom), all keyed to words: the phone, the chat, the receptionist, the sky, the card
  const cam = [[tBusier, [575, 1062, 1.1]], [tCust - 0.1, [575, 1062, 1.12]], [tCust + 0.45, [450, 1050, 1.3]], [tChat - 0.25, [450, 1050, 1.31]], [tChat + 0.3, [590, 860, 1.26]],
    [tAI - 0.2, [590, 860, 1.27]], [tAI + 0.35, [440, 1010, 1.28]], [tDay - 0.3, [440, 1010, 1.29]], [tDay + 0.25, [575, 1050, 1.12]], [tCa - 0.1, [575, 1050, 1.12]], [tCa + 1.6, [560, 1000, 1.17]]];
  return { update, light, cam };
}
