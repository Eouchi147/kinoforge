// c_counter.js: inside the Satellite Restaurant. B3 (1962, the can, the rings, sweet and sour, the balance), B4 (the
// can turns to its word; the doubtful customers) and B6 (the lesson: a slice handed over, a bite, a grin).
import { clamp, lerp, put } from './paper.js';
import { FLOOR, placeHang } from './sets.js';
import { CT } from './set_diner.js';

export function chorCounter(C) {
  const { S, E, B, SETS, CAST, cast, ramp, settle, blink, standPose, sitPose, rel, facePt, tr } = C;
  const H = SETS.Ct.h, sam = CAST.sam, cW = CAST.custW, cM = CAST.custM, cO = CAST.custO;
  const b3 = B(3), b4 = B(4), b5 = B(5), b6 = B(6), b7 = B(7);
  const t1962 = S('1962', 3), tCanned = S('canned', 3), tPine = S('pineapple', 3), tPizza = S('pizza', 3), tServed = S('served', 3), tSweet = S('sweet', 3), tSour = S('sour', 3), tBet = S('bet', 3), tSweet2 = S('sweet', 3, 1), tSavory = S('savory', 3);
  const tNamed = S('named', 4), tBrand = S('brand', 4), tCan = S('can', 4), tPeople = S('People', 4), tTold = S('told', 4), tCrazy = S('crazy', 4);
  const tLesson = S('lesson', 6), tNew = S('new', 6), tOnly = S('only', 6), tPeople6 = S('people', 6), tGet = S('get', 6), tTry = S('try', 6), tIt = S('it', 6);
  const [PX, PY] = CT.pizza, [CX, CY] = CT.can;
  // the can: grabbed on "canned", tipped over the pizza, put back; turned to its word in B4
  const grab = tCanned - 0.3, lift = tCanned + 0.15, tip = tPine - 0.08, back0 = tPizza + 0.35, back1 = tPizza + 0.75;
  const ringT = (k) => tPine + 0.02 + k * 0.13; // each ring leaves the can
  const RING_FLY = 0.34;
  const canAt = (t) => {
    const up = ramp(t, grab + 0.15, lift, 'io'), tl = ramp(t, tip - 0.1, tip + 0.15, 'io'), dn = ramp(t, back0, back1, 'io');
    const k = up * (1 - dn);
    return { x: lerp(CX, 660, k), y: lerp(CY, 1110, k), r: -lerp(0, 1.9, tl * (1 - dn)), held: t > grab && t < back1 + 0.1 };
  };
  const turnU = (t) => 0.75 + 0.5 * ramp(t, tNamed + 0.1, tCan + 0.05, 'io'); // 0.75 shows the drawing, 1.25 the word
  const slideP = (t) => ramp(t, tLesson - 0.05, tNew + 0.2, 'io'); // the pizza slides toward the customers
  const liftS = tOnly - 0.15, offer = tPeople6 - 0.1, take = tGet, bite = tTry + 0.1;
  const blinkS = [...C.blinkAt(3, 0.08, 0.5, 0.95), ...C.blinkAt(4, 0.5), ...C.blinkAt(6, 0.2)];
  function update(t, tp) {
    const M = SETS.Ct.w.mid.inner, f2 = Math.round(tp * 30);
    cast(sam, M, true, 4); cast(cW, M, true, 18); cast(cM, M, true, 18); cast(cO, M, true, 10);
    sam.dir = -1;
    // ---------------------------------------------------------------- props first (hands read them)
    const ca = canAt(tp), pz = slideP(tp), pzx = lerp(PX, 560, pz);
    H.pizza.position.x = pzx; H.board.position.x = pzx;
    // rings: hidden until each lands; the flyers arc from the can mouth to their home on the pizza
    H.rings.forEach((r, k) => { r.visible = tp >= ringT(k) + RING_FLY || t > b4; });
    const mouth = [ca.x - 80, ca.y + 30];
    H.fly.forEach((f, k) => { const u = ramp(tp, ringT(k), ringT(k) + RING_FLY, 'l'); f.visible = u > 0 && u < 1 && t < b4; if (!f.visible) return;
      const [hx, hy, ha] = H.rings[k].userData.home, gx = pzx + hx, gy = PY + hy * 0.36, ue = u * u * (3 - 2 * u);
      put(f, lerp(mouth[0], gx, ue), lerp(mouth[1], gy, ue) - 110 * Math.sin(u * Math.PI), ha * u + 4 * u, 40, 1, lerp(1, 0.36, ramp(u, 0.6, 1))); });
    H.can.position.set(ca.x, -ca.y, ca.held ? 30 : 26); H.can.rotation.z = ca.r; H.can.userData.turn(turnU(tp));
    // the calendar page drops on "1962"
    const calL = t1962 + 0.08;
    placeHang(H.cal, 520, lerp(-700, 640, ramp(t, calL - 0.3, calL, 'i')) - settle(t, calL, 14, 15, 5), 0.02 * Math.sin((t - calL) * 2.2) * Math.exp(-Math.max(0, t - calL) * 0.6) + 0.005 * Math.sin(t * 1.2)); H.cal.visible = t > calL - 0.3 && t < tServed + 0.3;
    H.cal.position.y += 1400 * ramp(t, tServed - 0.25, tServed + 0.25, 'i');
    // sweet and sour: two bowls slide along the pass on their words, the tag drops between them
    const bw = [ramp(tp, tSweet - 0.3, tSweet + 0.05, 'o'), ramp(tp, tSour - 0.3, tSour + 0.05, 'o')];
    H.bowls.forEach((g, k) => { g.position.set(lerp(1380, [880, 1000][k], bw[k]), -(884 + settle(tp, [tSweet, tSour][k] + 0.05, 3, 20, 8)), 2.6); g.visible = bw[k] > 0; });
    const ssL = tSweet + 0.1;
    placeHang(H.tagSS, 920, lerp(-600, 430, ramp(t, ssL - 0.3, ssL, 'i')) - settle(t, ssL, 12, 15, 5) - 1400 * ramp(t, tBet - 0.2, tBet + 0.2, 'i'), 0.015 * Math.sin(t * 1.4)); H.tagSS.visible = t > ssL - 0.3 && t < tBet + 0.2;
    H.steam.forEach((m, k) => { const u = (t * 0.5 + k / 3) % 1; put(m, 880 + k * 60 + 6 * Math.sin(u * 6 + k), 860 - 90 * u, 0, 2.2 + k * 0.01, 0.8 + 0.4 * u, 0.8 + 0.4 * u); m.material.opacity = 0.55 * Math.sin(u * Math.PI); m.visible = bw[Math.min(1, k)] > 0.9 || k === 2; });
    // the balance drops on "bet", tips toward the ring, and comes level on "savory"
    const balL = tBet + 0.12;
    placeHang(H.bal, 600, lerp(-900, 440, ramp(t, balL - 0.32, balL, 'i')) - settle(t, balL, 14, 14, 5) - 1500 * ramp(t, b4 - 0.1, b4 + 0.35, 'i'), 0.01 * Math.sin(t * 1.3));
    H.bal.visible = t > balL - 0.32 && t < b4 + 0.4;
    const tilt = lerp(0.22, 0, ramp(tp, tSavory - 0.15, tSavory + 0.2, 'io')) + settle(tp, tSavory + 0.2, 0.06, 12, 4) + 0.02 * Math.sin(t * 2.2) * ramp(tp, balL, balL + 0.3);
    H.beam.rotation.z = tilt; H.pans.forEach((pg) => { const sx = pg.userData.sx; pg.position.set(sx * 230 * Math.cos(tilt), -120 - sx * 230 * Math.sin(tilt), 0.2); });
    // the slice for the lesson: lifted from the pizza, offered, taken, bitten
    const liftU = ramp(tp, liftS, liftS + 0.3, 'o');
    H.gapW.visible = tp > liftS && t > b6 - 0.2;
    H.bunting.forEach((m, k) => { m.rotation.z = 0.06 * Math.sin(t * 1.5 + k * 0.7); });
    // the clock and the oven
    H.hand1.rotation.z = -(t * 0.5); H.hand2.rotation.z = -(t * 0.04 + 1.2);
    H.oven.material.color.setScalar(0.9 + 0.12 * Math.sin(t * 7) * Math.sin(t * 2.3));
    // ---------------------------------------------------------------- Sam (behind the counter, facing left)
    for (let pass = 0; pass < 2; pass++) {
    const shrug = ramp(tp, tCrazy + 0.05, tCrazy + 0.3, 'o') * (1 - ramp(tp, b5 - 0.2, b5));
    const os = standPose(sam, CT.samX, { mouth: 'smile', lid: Math.max(0.1, blink(tp, blinkS)) });
    os.hip[1] += 1.5 * Math.sin(tp * 1.7); os.spine = 0.04 + 0.01 * Math.sin(tp * 1.6);
    let look = [PX, PY - 20];
    // arms by default: hands spreading on the pizza
    const sp = Math.sin(tp * 5);
    os.armN = { hand: [PX + 60 + 30 * sp, PY - 14], rotW: -1.4, shape: 'open', bend: 1 };
    os.armF = { hand: [PX + 130 - 20 * sp, PY - 18], rotW: -1.5, shape: 'mitt', bend: 1 };
    if (tp > b3 + 0.2 && tp < t1962 + 0.6) look = [540, 600];
    if (tp > grab - 0.2 && tp < back1 + 0.2) {
      const reach = ramp(tp, grab - 0.2, grab, 'io');
      os.armN = { hand: ca.held ? [ca.x + 66, ca.y] : [lerp(PX + 60, CX + 70, reach), lerp(PY - 14, CY, reach)], rotW: -1.6 + (ca.held ? ca.r * 0.8 : 0), shape: 'fist', grip: ca.held, bend: 1 };
      os.armF = { hand: [lerp(PX + 130, ca.x + 20, ramp(tp, tip - 0.2, tip)), lerp(PY - 18, ca.y + 60, ramp(tp, tip - 0.2, tip))], rotW: -1.3, shape: 'mitt', bend: 1 };
      look = tp < tip ? [ca.x, ca.y] : [PX, PY - 20]; os.mouth = tp > tPine ? 'o' : 'smile';
    }
    if (tp > tPizza && tp < tServed - 0.3) os.mouth = 'grin';
    if (tp > tServed - 0.3 && tp < tBet) { look = [920, 860]; os.head = -0.1; os.turn = 0.5; }
    if (tp > tBet && tp < b4) { look = [600, 600]; os.head = -0.18; os.mouth = tp > tSavory ? 'grin' : 'smirk'; }
    // B4: his hand turns the can; then the customers doubt him, he shrugs
    if (tp > b4 - 0.2 && tp < tPeople) { const k = ramp(tp, b4 - 0.2, b4 + 0.1); os.armN = { hand: [lerp(PX + 60, CX + 74, k), lerp(PY - 14, CY + 10, k)], rotW: -1.6, shape: 'mitt', bend: 1 }; look = [CX, CY]; os.mouth = 'smile'; }
    if (tp > tPeople - 0.2 && tp < b6) { look = [CT.stoolM + 40, 1060]; os.mouth = shrug > 0.3 ? 'smirk' : 'flat'; }
    if (shrug > 0.01) { os.armN = { hand: rel(sam, os.hip, lerp(22, 80, shrug), lerp(34, -120, shrug)), rotW: -2.2, shape: 'open', bend: 1 }; os.armF = { hand: rel(sam, os.hip, lerp(-8, -60, shrug), lerp(30, -110, shrug)), rotW: 2.0, shape: 'open', bend: 1 }; os.head = 0.1 * shrug; }
    // B6: pushes the pizza along, lifts a slice, offers it
    let samHand = null;
    if (tp > b6 - 0.2) {
      os.mouth = 'smile';
      const pushU = slideP(tp);
      if (tp < liftS - 0.2) { os.armN = { hand: [pzx + 120, PY - 10], rotW: -1.5, shape: 'open', bend: 1 }; look = [pzx, PY]; if (tp > tNew) { os.armF = { hand: rel(sam, os.hip, 90, -60), rotW: -2.0, shape: 'open', bend: 1 }; look = [CT.stoolM + 40, 1040]; } }
      else if (tp < offer) { const u = ramp(tp, liftS - 0.2, liftS); const hp = [lerp(pzx + 120, pzx - 60, u), lerp(PY - 10, PY - 6 - 90 * liftU, u)]; os.armN = { hand: hp, rotW: -1.6, shape: 'fist', grip: u > 0.8, bend: 1 }; look = [hp[0] - 60, hp[1]]; samHand = hp; os.mouth = 'grin'; }
      else if (tp < take + 0.15) { const u = ramp(tp, offer, offer + 0.3, 'o'); const hp = [lerp(pzx - 60, 520, u), lerp(PY - 96, 1200, u)]; os.armN = { hand: hp, rotW: -1.6, shape: 'fist', grip: true, bend: 1 }; look = facePtM; samHand = hp; os.mouth = 'grin'; }
      else { const u = ramp(tp, take + 0.15, take + 0.45); os.armN = { hand: [lerp(520, 660, u), lerp(1200, 1310, u)], rotW: -1.5, shape: 'open', bend: 1 }; look = facePtM; os.mouth = tp > bite + 0.3 ? 'grin' : 'smile'; }
      void pushU;
    }
    os.look = [look[0], look[1], 1];
    sam.apply(os, f2);
    // ---------------------------------------------------------------- the customers at the end of the counter
    const doubt = ramp(tp, tPeople - 0.1, tPeople + 0.2) * (1 - ramp(tp, b5 - 0.3, b5));
    const tap = ramp(tp, tTold, tTold + 0.25) * (1 - ramp(tp, b5 - 0.3, b5));
    const come = ramp(tp, bite + 0.25, bite + 0.6);
    // M: seated nearest the counter; takes the slice and bites
    const om = sitPose(cM, CT.stoolM, CT.seat, { mouth: come > 0.4 ? 'grin' : doubt > 0.3 ? 'frown' : 'flat', lid: Math.max(doubt > 0.3 ? 0.32 : 0.12, blink(tp, [...C.blinkAt(4, 0.3), ...C.blinkAt(6, 0.4)])) });
    om.legN = { foot: [CT.stoolM + 74, CT.ring - 22], bend: 1 }; om.legF = { foot: [CT.stoolM + 52, CT.ring - 20], bend: 1 };
    om.spine = 0.08 + 0.12 * doubt * 0 - 0.08 * doubt + 0.01 * Math.sin(tp * 1.5); om.head = -0.1 * doubt;
    om.armN = { hand: [CT.end + 4, CT.top - 6], rotW: -1.5, shape: 'mitt', bend: 1 }; om.armF = { hand: [CT.end - 20, CT.top - 2], rotW: -1.4, bend: 1 };
    om.look = [CT.samX - 40, 980, 1];
    if (tap > 0.01) { const w = Math.sin(tp * 18) * 6; om.armN = { headRel: [lerp(60, -10, tap), lerp(40, -120 + w, tap)], rot: 2.4, shape: 'point', bend: 1 }; }
    let slice = null;
    if (tp > take - 0.15 && tp < b7) {
      const r0 = ramp(tp, take - 0.15, take + 0.05, 'io'), toMouth = ramp(tp, take + 0.1, tTry - 0.02, 'io');
      const mouthP = world.mM;
      const hp = [lerp(lerp(CT.end - 10, 520, r0), mouthP[0] + 100, toMouth), lerp(lerp(CT.top, 1200, r0), mouthP[1] + 62, toMouth) - 20 * ramp(tp, bite + 0.4, bite + 0.9)];
      om.armN = { hand: hp, rotW: -1.6, shape: 'fist', grip: true, bend: 1 }; om.look = [hp[0] - 30, hp[1], 1]; om.mouth = tp > bite - 0.12 && tp < bite + 0.25 ? 'oh' : om.mouth; om.eyeS = 1 + 0.18 * ramp(tp, bite + 0.1, bite + 0.3) * (1 - 0.6 * come);
      om.spine = 0.02 - 0.06 * toMouth; om.head = -0.08 * toMouth;
      if (come > 0.2) om.look = [CT.samX - 60, 980, 1];
      slice = { x: hp[0], y: hp[1], who: 'M' };
    }
    cM.apply(om, f2);
    // W: seated, arms folded in doubt, then leans in and smiles
    const ow = sitPose(cW, CT.stoolW, CT.seat, { mouth: come > 0.4 ? 'grin' : doubt > 0.3 ? 'frown' : 'smile', lid: Math.max(doubt > 0.3 ? 0.3 : 0.12, blink(tp, [...C.blinkAt(4, 0.6), ...C.blinkAt(6, 0.7)])) });
    ow.legN = { foot: [CT.stoolW + 70, CT.ring - 22], bend: 1 }; ow.legF = { foot: [CT.stoolW + 48, CT.ring - 20], bend: 1 };
    ow.spine = 0.06 - 0.1 * doubt + 0.14 * come + 0.01 * Math.sin(tp * 1.4 + 1); ow.head = -0.05 * doubt + 0.08 * come;
    ow.look = come > 0.2 ? [world.mM[0] + 40, world.mM[1], 1] : doubt > 0.2 ? [CT.samX - 40, 1000, 1] : [world.mM[0], world.mM[1] + 20, 1];
    ow.armN = { hand: rel(cW, ow.hip, lerp(70, 40, doubt), lerp(-40, -110, doubt)), rotW: doubt > 0.3 ? -2.6 : -1.5, shape: 'mitt', bend: 1 }; ow.armF = { hand: rel(cW, ow.hip, lerp(50, 66, doubt), lerp(-30, -100, doubt)), rotW: -1.4, bend: 1 };
    if (come > 0.01) { ow.armN = { hand: rel(cW, ow.hip, lerp(40, 100, come), lerp(-110, -160, come)), rotW: -2.0, shape: 'open', bend: 1 }; }
    cW.apply(ow, f2);
    // O: standing behind, shakes his head, then nods and smiles
    const oo = standPose(cO, CT.oldX, { mouth: come > 0.4 ? 'grin' : doubt > 0.3 ? 'frown' : 'flat', lid: Math.max(doubt > 0.3 ? 0.35 : 0.14, blink(tp, [...C.blinkAt(4, 0.2), ...C.blinkAt(6, 0.55)])) });
    const shake = doubt * Math.sin(tp * 14) * (tp > tTold ? 1 : 0);
    oo.turn = 0.5 * shake; oo.head = 0.06 * shake - 0.05 * doubt + 0.1 * Math.sin(tp * 6) * come * (1 - ramp(tp, bite + 1.2, bite + 1.6));
    oo.spine = 0.02 + 0.08 * come + 0.01 * Math.sin(tp * 1.3 + 2);
    oo.look = come > 0.2 ? [world.mM[0], world.mM[1], 1] : [CT.samX - 60, 1000, 1];
    oo.armN = { hand: rel(cO, oo.hip, 30, 40), rotW: -0.3, shape: 'mitt', bend: 1 }; oo.armF = { hand: rel(cO, oo.hip, -6, 36), bend: 1 };
    if (doubt > 0.01) oo.armN = { hand: rel(cO, oo.hip, lerp(30, 120, doubt), lerp(40, -60, doubt)), rotW: -2.4 + 0.5 * Math.sin(tp * 9) * doubt, shape: 'open', bend: 1 };
    cO.apply(oo, f2);
    world = { mM: facePt(cM) };
    // the slice: in Sam's hand, then M's; bitten on "try"
    const bitten = tp >= bite;
    H.slice.visible = false; H.sliceB.visible = false;
    if (samHand) { const s = H.slice; s.visible = true; put(s, samHand[0] - 104, samHand[1] + 6, Math.PI / 2 + 0.08 * (1 - liftU), 40, 1, lerp(0.5, 1, liftU)); }
    else if (slice) { const s = bitten ? H.sliceB : H.slice; s.visible = true; put(s, slice.x - 104, slice.y + 6, Math.PI / 2 - 0.1, 40); }
    }
    // doubt squiggles over their heads on "told to crazy"; little bursts round M's head after the bite
    const dq = ramp(tp, tTold - 0.05, tTold + 0.25, 'b') * (1 - ramp(tp, b5 - 0.3, b5));
    const heads = [facePt(cO), facePt(cW), facePt(cM)].map((p) => [p[0] - 30, p[1] - 150]);
    H.doubt.forEach((m, k) => { const [x, y] = heads[k]; put(m, x, y - 30 * dq, t * (k % 2 ? -3 : 3), 45, dq, dq); m.visible = dq > 0.02; });
    const bu = ramp(tp, bite + 0.15, bite + 0.5, 'o'), bo = 1 - ramp(tp, bite + 0.9, bite + 1.3);
    H.pop.forEach((m, k) => { const a = -Math.PI / 2 + (k - 2.5) * 0.45, R = 90 + 50 * bu, c = world.mM; put(m, c[0] - 20 + Math.cos(a) * R, c[1] - 20 + Math.sin(a) * R, a + Math.PI / 2, 45, 1, bu * bo); m.visible = bu * bo > 0.02; });
  }
  let world = { mM: [430, 1140] }, facePtM = [430, 1140];
  const update2 = (t, tp) => { update(t, tp); facePtM = world.mM; };
  return { update: update2, light: (t, L) => { } };
}
