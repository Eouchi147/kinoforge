// c_open.js: choreography for B0 and B5 (the map), B1 (the crossing) and B2 (the restaurant at dusk).
import { clamp, lerp, put } from './paper.js';
import { MAP } from './set_map.js';

// ================================================================ the map: B0 (the hook) and B5 (it caught on)
export function chorMap(C) {
  const { S, B, SETS, ramp, settle, EASE } = C;
  const H = SETS.Mp.h;
  const tNot = S('not', 0), tInv = S('invented', 0), tHaw = S('Hawaii', 0), tIt = S('It', 0), tCh = S('Chatham', 0), tOn = S('Ontario', 0);
  const tCaught = S('caught', 5), b5 = B(5);
  const crossAt = tHaw + 0.22, routeEnd = tCh - 0.04;
  const P0 = [520, 1000], PH = [330, 1236], PC = [800, 934];
  const routeU = (t) => ramp(t, tIt - 0.05, routeEnd, 'io');
  function update(t, tp) {
    const late = t > b5 - 1; // B5 state
    // the pizza: lies on the map (frame 0), hops to Hawaii, is turned away, then rides the route to Chatham
    const toH = ramp(tp, tInv - 0.05, tHaw - 0.02, 'io'), ru = routeU(tp);
    let x = lerp(P0[0], PH[0], toH), y = lerp(P0[1], PH[1], toH) - 120 * Math.sin(toH * Math.PI), s = lerp(1, 0.3, toH);
    if (ru > 0) { const p = H.routeAt(ru); x = lerp(PH[0], PC[0], ru) * 0 + p[0] + lerp(66, -66, ru); y = p[1] + lerp(-86, 50, ru) - 60 * Math.sin(ru * Math.PI); s = lerp(0.3, 0.36, ru); }
    const jolt = settle(tp, crossAt, 0.12, 30, 7);
    const land = settle(tp, routeEnd, -0.05, 22, 6);
    H.pizza.position.set(x, -y, 14); H.pizza.scale.set(s * (1 + land), s * (1 - land), 1); H.pizza.rotation.z = -(0.05 * Math.sin(t * 0.7) + jolt + ru * 1.4);
    H.rings.forEach((r, k) => { const b = 1 + 0.015 * Math.sin(t * 2 + k); r.scale.set(b, b, 1); });
    // Hawaii: pin drops, tag pops, the torn red cross lands over both
    const pinH = ramp(tp, tInv - 0.25, tInv + 0.05, 'i');
    put(H.pinH, MAP.hawaii[0], lerp(MAP.hawaii[1] - 420, MAP.hawaii[1], pinH) - settle(tp, tInv + 0.05, 8, 20, 7), 0, 6, 1, 1 - 0.15 * settle(tp, tInv + 0.05, 1, 30, 9)); H.pinH.visible = !late && tp > tInv - 0.25;
    const tg = ramp(tp, tHaw - 0.1, tHaw + 0.2, 'b');
    put(H.tagH, 186, 1060, 0.03 * Math.sin(t * 1.2), 7, tg, tg); H.tagH.visible = !late && tg > 0.01;
    const cr = ramp(tp, crossAt - 0.12, crossAt, 'i');
    put(H.cross, 196, 1128, -0.2 + 0.2 * cr + settle(tp, crossAt, 0.1, 24, 8), 8, lerp(2.6, 1.05, cr), lerp(2.6, 1.05, cr)); H.cross.visible = !late && tp > crossAt - 0.12;
    // the route: dashes appear behind the pizza
    H.route.forEach((m) => { m.visible = !late && ru > m.userData.u; });
    // Chatham: the pin drops as the pizza lands, then the tag
    const pinC = ramp(tp, routeEnd - 0.3, routeEnd, 'i');
    put(H.pinC, MAP.chatham[0], lerp(MAP.chatham[1] - 460, MAP.chatham[1], pinC) - settle(tp, routeEnd, 8, 20, 7), 0, 6.2); H.pinC.visible = late || tp > routeEnd - 0.3;
    const tc = late ? 1 : ramp(tp, tCh + 0.02, tCh + 0.3, 'b');
    put(H.tagC, 790, 700, -0.02 + 0.02 * Math.sin(t * 1.1), 7.2, tc, tc); H.tagC.visible = tc > 0.01;
    // palms sway
    H.palms.forEach((p, k) => { p.rotation.z = 0.05 * Math.sin(t * 1.6 + k); });
    // B5: pizzas on pins pop up from Chatham outward, wave after wave
    H.tokens.forEach((g, k) => { const t0 = tCaught - 0.15 + g.userData.d / 900 * 1.3; const u = late ? ramp(tp, t0, t0 + 0.3, 'b') : 0; g.visible = u > 0.01; g.scale.set(1, Math.max(0.01, u), 1); g.rotation.z = 0.04 * Math.sin(t * 2 + k); });
  }
  const light = (t, L) => { };
  return { update, light };
}

// ================================================================ B1: the crossing from Greece
export function chorSea(C) {
  const { S, B, SETS, CAST, cast, ramp, settle, blink, standPose, rel, placeHang } = C;
  const H = SETS.Se.h, sam = CAST.samSea;
  const b1 = B(1), tSam = S('Sam', 1), tCanada = S('Canada', 1), tGreece = S('Greece', 1), tYear = S('1954', 1), b2 = B(2);
  const cardL = Math.max(tSam + 0.32, b1 + 0.4), flagL = tCanada + 0.12, stampL = tYear + 0.06;
  const DECK = 1240, SX = 470;
  const drop = (t, tl, y1, dur = 0.32) => lerp(-600, y1, ramp(t, tl - dur, tl, 'i')) - settle(t, tl, 18, 15, 5);
  function update(t, tp) {
    // the ship bobs and drifts from the right (Greece) to the left (Canada)
    const bob = 6 * Math.sin(t * 1.9), roll = 0.008 * Math.sin(t * 1.3 + 0.5), dx = lerp(110, -50, ramp(t, b1 - 0.4, b2, 'l'));
    H.ship.position.set(dx, -bob, 0); H.ship.rotation.z = roll;
    cast(sam, H.ship, true, 6);
    const f2 = Math.round(tp * 30);
    const shade = ramp(tp, tCanada - 0.15, tCanada + 0.15) * (1 - ramp(tp, tGreece - 0.1, tGreece + 0.1));
    const back = ramp(tp, tGreece - 0.05, tGreece + 0.2) * (1 - ramp(tp, tYear + 0.5, tYear + 0.8));
    const o = standPose(sam, SX, { mouth: tp > tYear ? 'grin' : tp > tCanada ? 'smile' : 'flat', lid: Math.max(0.1, blink(tp, C.blinkAt(1, 0.12, 0.5, 0.88))) }, DECK);
    o.hip[1] += 1.5 * Math.sin(tp * 1.8); o.spine = 0.02 + 0.06 * shade - 0.05 * back + 0.01 * Math.sin(tp * 1.7);
    // looks: up at his name card, out to the coast, back at his suitcase, out again
    let look = [SX - 300, 800];
    if (tp < cardL + 0.4) look = [SX + 40, 520]; else if (tp < tCanada - 0.2) look = [SX - 260, 860]; else if (back > 0.4) look = [700, 1150]; else look = [SX - 400, 880];
    o.look = [look[0], look[1], 1]; o.head = -0.12 * shade + 0.25 * back; o.turn = back > 0.4 ? -0.7 : 0;
    // hands: on the rail; shading his eyes toward the coast; a hand to the case
    o.armN = { hand: [SX - 60, 1156], rotW: 1.4, shape: 'fist', grip: true, bend: 1 };
    o.armF = { hand: [SX + 50, 1156], rotW: 1.6, shape: 'fist', bend: 1 };
    if (shade > 0.01) o.armN = { headRel: [lerp(90, 60, shade), lerp(20, -116, shade)], rot: 1.9, shape: 'open', bend: 1 };
    if (back > 0.01) o.armF = { hand: [lerp(SX + 50, 610, back), lerp(1156, 1100, back)], rotW: 1.2, shape: 'mitt', bend: 1 };
    sam.apply(o, f2);
    // the name card, the Canada card (over the coast), the coast folding up
    placeHang(H.card, 470, drop(t, cardL, 380), 0.02 * Math.sin((t - cardL) * 2.3) * Math.exp(-Math.max(0, t - cardL) * 0.6) + 0.006 * Math.sin(t * 1.2));
    H.card.visible = t > cardL - 0.34;
    placeHang(H.flagC, 262, drop(t, flagL, 640), -0.03 * Math.sin((t - flagL) * 2.1) * Math.exp(-Math.max(0, t - flagL) * 0.6) + 0.006 * Math.sin(t * 1.4)); H.flagC.visible = t > flagL - 0.34;
    C.foldFlap(H.coast, lerp(-Math.PI / 2, 0, ramp(t, tCanada - 0.2, tCanada + 0.2, 'b')));
    H.beam.rotation.z = -0.25 * Math.sin(t * 1.4); H.beam.material.opacity = 0.35 + 0.2 * Math.sin(t * 3);
    // the tag on the case swings round on "Greece", the stamp slaps on "1954."
    const sw = tp < tGreece - 0.1 ? 0.08 * Math.sin(t * 1.5) : 0.9 * Math.exp(-(tp - tGreece + 0.1) * 2.6) * Math.cos((tp - tGreece + 0.1) * 8);
    H.tagGg.rotation.z = -sw; const tgs = 0.75 + 0.25 * ramp(tp, tGreece - 0.1, tGreece + 0.15, 'b'); H.tagG.scale.set(tgs, tgs, 1);
    const st = ramp(tp, stampL - 0.12, stampL, 'i'); const ss = 0.82 * lerp(2.4, 1, st) * (1 - 0.06 * settle(tp, stampL, 1, 30, 8));
    H.stamp.scale.set(ss, ss, 1); H.stamp.visible = tp > stampL - 0.12; H.stamp.rotation.z = -(-0.12 + 0.3 * (1 - st));
    // sea, sky, smoke and gulls
    H.waves.forEach((m, k) => { m.position.x = 30 * Math.sin(t * (0.8 + k * 0.3) + k); m.position.y = -(4 * Math.sin(t * 1.4 + k * 2)); });
    H.near.forEach((m, k) => { m.position.x = 40 * Math.sin(t * (0.9 + k * 0.35) + 2 + k); m.position.y = -(8 * Math.sin(t * 1.6 + k * 1.7)); });
    H.smoke.forEach((m, k) => { const u = (t * 0.45 + k / 4) % 1; put(m, 640 + 120 * u + 10 * Math.sin(u * 6 + k), 720 - 260 * u, 0, -16 - k * 0.01, 0.5 + 1.1 * u, 0.5 + 1.1 * u); });
    H.gulls.forEach((m, k) => { const u = t * 0.08 + k * 0.23; m.position.x = 200 + ((u * 900) % 1100) - 100; m.position.y = -(480 + (k % 2) * 70 + 20 * Math.sin(t * 1.3 + k)); m.scale.y = 0.6 + 0.4 * Math.abs(Math.sin(t * 5 + k)); });
    H.clouds.forEach((m, k) => { if (m.userData.x0 === undefined) m.userData.x0 = m.position.x; m.position.x = m.userData.x0 - 12 * t * (0.5 + k * 0.2); });
    H.sun.position.y = -(lerp(900, 820, ramp(t, b1 - 0.5, b2, 'l')));
  }
  return { update, light: (t, L) => { } };
}

// ================================================================ B2: the Satellite Restaurant at dusk
export function chorDiner(C) {
  const { S, B, SETS, CAST, cast, ramp, settle, blink, standPose, rel, facePt } = C;
  const H = SETS.Dn.h, sam = CAST.sam, bA = CAST.broA, bB = CAST.broB;
  const b2 = B(2), tBro = S('brothers', 2), tRan = S('ran', 2), tSat = S('Satellite', 2), tRest = S('Restaurant', 2), tCh = S('Chatham', 2), b3 = B(3);
  const XS = 560, XA = 200, XB = 800;
  function update(t, tp) {
    const M = SETS.Dn.w.mid.inner;
    cast(sam, M, true, 30); cast(bA, M, true, 26); cast(bB, M, true, 26);
    const f2 = Math.round(tp * 30);
    // the brothers step in from the sides on "brothers"
    const wA = ramp(tp, tBro - 0.35, tBro + 0.35, 'o'), wB = ramp(tp, tBro - 0.25, tBro + 0.45, 'o');
    const xa = lerp(-160, XA, wA), xb = lerp(1240, XB, wB);
    const stepA = wA > 0 && wA < 1 ? Math.sin(wA * Math.PI * 4) : 0, stepB = wB > 0 && wB < 1 ? Math.sin(wB * Math.PI * 4) : 0;
    const ran = ramp(tp, tRan - 0.1, tRan + 0.2, 'o') * (1 - ramp(tp, tRest + 0.3, tRest + 0.7));
    const look = ramp(tp, tSat - 0.1, tSat + 0.2) * (1 - ramp(tp, tCh - 0.1, tCh + 0.1));
    const os = standPose(sam, XS, { mouth: ran > 0.3 ? 'grin' : 'smile', lid: Math.max(0.1, blink(tp, C.blinkAt(2, 0.15, 0.62))) });
    os.spine = 0.02 - 0.08 * ran + 0.01 * Math.sin(tp * 1.7); os.head = -0.2 * look;
    os.look = tp < tBro + 0.3 ? [XA + 60, 1000, 1] : look > 0.4 ? [560, 640, 1] : [XB, 1000, 1];
    if (ran > 0.01) { os.armN = { hand: rel(sam, os.hip, lerp(22, 150, ran), lerp(34, -150, ran)), rot: -0.4, shape: 'open', bend: 1 }; os.armF = { hand: rel(sam, os.hip, lerp(-8, -150, ran), lerp(30, -140, ran)), rot: 0.4, shape: 'open', bend: 1 }; }
    sam.apply(os, f2);
    const oa = standPose(bA, xa, { mouth: tp > tRan ? 'grin' : 'smile', lid: Math.max(0.1, blink(tp, C.blinkAt(2, 0.4, 0.8))) });
    oa.legN = { foot: [xa + 16 + 26 * Math.max(0, stepA), 1575 - 16 * Math.max(0, stepA)] }; oa.legF = { foot: [xa - 16 + 26 * Math.max(0, -stepA), 1573 - 16 * Math.max(0, -stepA)] }; oa.hip[1] -= 5 * Math.abs(stepA);
    oa.look = look > 0.4 ? [560, 640, 1] : [XS + 40, 1000, 1]; oa.head = -0.2 * look; oa.spine = 0.03 + 0.01 * Math.sin(tp * 1.5 + 1);
    if (tp > tRan) { const u = ramp(tp, tRan, tRan + 0.3, 'o'); oa.armN = { hand: rel(bA, oa.hip, lerp(22, 110, u), lerp(34, -250, u)), rot: -0.2, shape: 'open', bend: 1 }; }
    bA.apply(oa, f2);
    const ob = standPose(bB, xb, { mouth: tp > tRan ? 'grin' : 'smile', lid: Math.max(0.1, blink(tp, C.blinkAt(2, 0.3, 0.7))) });
    ob.legN = { foot: [xb - 16 - 26 * Math.max(0, stepB), 1575 - 16 * Math.max(0, stepB)] }; ob.legF = { foot: [xb + 16 - 26 * Math.max(0, -stepB), 1573 - 16 * Math.max(0, -stepB)] }; ob.hip[1] -= 5 * Math.abs(stepB);
    ob.look = look > 0.4 ? [540, 640, 1] : [XS - 20, 1000, 1]; ob.head = -0.2 * look; ob.spine = 0.03 + 0.01 * Math.sin(tp * 1.6 + 2);
    if (tp > tRan) { const u = ramp(tp, tRan + 0.05, tRan + 0.35, 'o'); ob.armN = { hand: rel(bB, ob.hip, lerp(22, 60, u), lerp(34, -20, u)), rotW: 2.6, shape: 'fist', bend: 1 }; ob.armF = { hand: rel(bB, ob.hip, lerp(-8, -50, u), lerp(30, -10, u)), rotW: -2.4, shape: 'fist', bend: 1 }; }
    bB.apply(ob, f2);
    // the building folds up with its layer; the sign pops up on its mast after it
    C.foldFlap(H.bld, lerp(-Math.PI / 2, 0, ramp(t, b2 - 0.05, b2 + 0.4, 'b')));
    C.foldFlap(H.signF, lerp(-Math.PI / 2, 0, ramp(t, b2 + 0.15, b2 + 0.55, 'b')));
    // "Satellite": the sign lights, the bulbs chase; "Restaurant": the satellite spins up
    const lit = ramp(t, tSat - 0.05, tSat + 0.25);
    H.signGlow.material.opacity = 0.32 * lit;
    H.bulbs.forEach((b, k) => { const on = lit > 0 ? 0.55 + 0.45 * ((Math.floor(t * 10) + k) % 3 === 0 ? 1 : 0.35) : 0.3; b.material.color.setScalar(lerp(0.45, 1.3, lit) * on); });
    const spin = t * 0.6 + 6 * ramp(t, tRest - 0.1, tRest + 0.9, 'io');
    H.sat.rotation.z = -spin * 0.6; H.orbit.rotation.z = 0.3 + spin * 0.4;
    // "Chatham.": the road sign folds up
    C.foldFlap(H.roadF, lerp(-Math.PI / 2, 0, ramp(t, tCh - 0.22, tCh + 0.16, 'b')));
    H.townLights.forEach((m, k) => { m.material.color.setScalar(0.8 + 0.2 * Math.sin(t * 2 + k * 1.7)); });
    H.moon.position.y = -(330 + 6 * Math.sin(t * 0.5));
  }
  const light = (t, L) => { const lit = ramp(t, tSat - 0.05, tSat + 0.25); L.prac.x = 540; L.prac.y = lerp(1200, 760, lit); L.prac.z = lerp(320, 360, lit); L.prac.i = lerp(0.5e6, 0.8e6, lit); L.prac.z = 520; };
  return { update, light };
}
