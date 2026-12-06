// c_mid.js: choreography for B2 (the street: bagels, the machine, ice cream), B3 (the money) and B4 (the station).
import { clamp, lerp, rng, put } from './paper.js';
import { FLOOR, placeHang } from './sets.js';
import { facePt } from './c_kitchen.js';

const twoPass = (fn, world0) => { let world = world0; for (let pass = 0; pass < 2; pass++) world = fn(world); return world; };

// ================================================================ B2: the street
export function chorStreet(C) {
  const { S, B, SETS, pairs, cast, tr, ramp, blink, settle, standPose, EASE } = C;
  const St = SETS.St, H = St.h, pr = pairs[0], ben = pr.ben, jer = pr.jerry;
  const b2 = B(2), tBag = S('bagels', 2), tFirst = S('first', 2), tEq = S('equipment', 2), tCost = S('cost', 2), tToo = S('too', 2), tMuch = S('much', 2), tSo = S('so', 2), tIce = S('ice', 2), tCream = S('cream', 2), b3 = B(3);
  const BGX = 372, bagLand = tBag + 0.12, mIn0 = tEq - 0.2, mIn1 = tEq + 0.22, mOut0 = tSo - 0.02, mOut1 = tSo + 0.4;
  const coneLand = tIce + 0.02, scoopLand = tCream + 0.04, CX = 372, CY = 880;
  const machX = (t) => t < mOut0 ? lerp(1560, 772, ramp(t, mIn0, mIn1, 'o')) + settle(t, mIn1, -10, 20, 7) : lerp(772, 1700, ramp(t, mOut0, mOut1, 'i'));
  const up = (t, a, b) => ramp(t, a, a + 0.18, 'o') * (1 - ramp(t, b, b + 0.25));
  function update(t, tp) {
    cast(pr, St, true); ben.dir = 1; jer.dir = -1; pr.gB.position.z = 20; pr.gJ.position.z = 0;
    const f2 = Math.round(tp * 30);
    const bx = 240, jx = 530;
    const recoil = ramp(tp, tEq - 0.05, tEq + 0.15, 'o') * (1 - ramp(tp, tSo, tSo + 0.3)), slump = ramp(tp, tMuch, tMuch + 0.2) * (1 - ramp(tp, tSo - 0.05, tSo + 0.2)), cheer = ramp(tp, scoopLand, scoopLand + 0.15, 'o');
    const delight = up(tp, tBag + 0.05, tEq - 0.1);
    const hop = (ph) => cheer > 0 ? 6 * Math.abs(Math.sin((tp - scoopLand - ph) * 9)) * Math.exp(-(tp - scoopLand) * 1.5) : 0;
    twoPass((world) => {
      const ob = standPose(ben, bx, { mouth: cheer > 0.2 ? 'grin' : slump > 0.3 ? 'frown' : recoil > 0.3 ? 'oh' : delight > 0.3 ? 'grin' : tp > tSo ? 'smirk' : 'smile', lid: Math.max(0.1, blink(tp, C.blinkAt(2, 0.2, 0.47, 0.9))) });
      const oj = standPose(jer, jx, { mouth: cheer > 0.2 ? 'grin' : slump > 0.3 ? 'frown' : recoil > 0.3 ? 'o' : delight > 0.3 ? 'grin' : 'smile', lid: Math.max(0.1, blink(tp, C.blinkAt(2, 0.6, 0.85))) });
      ob.hip = [bx - 10 * recoil, ob.hip[1] - hop(0)]; oj.hip = [jx - 10 * recoil, oj.hip[1] - hop(0.07)];
      ob.spine = 0.03 - 0.12 * delight - 0.1 * recoil + 0.24 * slump + 0.01 * Math.sin(tp * 1.8); oj.spine = 0.03 - 0.1 * delight + 0.18 * recoil + 0.22 * slump + 0.01 * Math.sin(tp * 1.6);
      ob.head = -0.25 * delight + 0.25 * slump; oj.head = -0.3 * delight + 0.3 * slump - 0.2 * recoil;
      const bagY = 520 + 120;
      let lb, lj;
      if (tp < tBag) { lb = world.fJ; lj = world.fB; } else if (tp < tEq - 0.05) { lb = [BGX, bagY]; lj = [BGX, bagY]; } else if (tp < tMuch + 0.2) { lb = [machX(tp), 1100]; lj = [machX(tp), 1000]; }
      else if (tp < tSo + 0.4) { lb = world.fJ; lj = world.fB; } else if (tp < scoopLand + 0.3) { lb = [CX, CY - 200]; lj = [CX, CY - 160]; } else { lb = world.fJ; lj = world.fB; }
      ob.look = [lb[0], lb[1], 1]; oj.look = [lj[0], lj[1], 1];
      // arms
      if (delight > 0.01) { ob.armN = { hand: C.rel(ben, ob.hip, lerp(30, 70, delight), lerp(40, -330, delight)), rot: -0.2, shape: delight > 0.5 ? 'open' : 'mitt', bend: 1 }; ob.armF = { hand: C.rel(ben, ob.hip, lerp(-8, 10, delight), lerp(30, -320, delight)), rot: 0.2, shape: delight > 0.5 ? 'open' : 'mitt', bend: 1 }; }
      else if (recoil > 0.01) { ob.armN = { hand: C.rel(ben, ob.hip, lerp(22, 80, recoil), lerp(34, -150, recoil)), rot: -0.6, shape: 'open', bend: 1 }; }
      if (delight > 0.01) { oj.armN = { hand: C.rel(jer, oj.hip, lerp(22, 60, delight), lerp(34, -360, delight)), rot: -0.2, shape: delight > 0.5 ? 'open' : 'mitt', bend: 1 }; oj.armF = { hand: C.rel(jer, oj.hip, lerp(-8, 20, delight), lerp(30, -340, delight)), shape: delight > 0.5 ? 'open' : 'mitt', bend: 1 }; }
      else if (recoil > 0.01) { oj.armN = { hand: C.rel(jer, oj.hip, lerp(22, 40, recoil), lerp(34, -200, recoil)), rot: 0.5, shape: 'open', bend: 1 }; oj.armF = { hand: C.rel(jer, oj.hip, lerp(-8, -60, recoil), lerp(30, -180, recoil)), shape: 'open', bend: 1 }; }
      // ice cream: Ben reaches up and takes the cone; then both cheer
      const reach = ramp(tp, coneLand - 0.3, coneLand, 'o');
      if (tp > coneLand - 0.3) ob.armN = { hand: [lerp(bx + 30, CX - 2, reach), lerp(1300, CY + 54, reach) - 10 * cheer], rotW: lerp(-0.4, -3.0, reach), shape: 'fist', grip: reach > 0.8, bend: 1 };
      if (cheer > 0) { ob.armF = { hand: C.rel(ben, ob.hip, 20, lerp(30, -300, cheer)), shape: 'open', bend: 1 }; const cl = Math.abs(Math.sin((tp - scoopLand) * 10)) * Math.exp(-(tp - scoopLand) * 1.2); oj.armN = { hand: C.rel(jer, oj.hip, 70 - 20 * cl, -140), rotW: 1.2, shape: 'open', bend: 1 }; oj.armF = { hand: C.rel(jer, oj.hip, 50 + 20 * cl, -146), rotW: -1.2, shape: 'open', bend: 1 }; }
      ben.apply(ob, f2); jer.apply(oj, f2);
      return { fB: facePt(ben), fJ: facePt(jer) };
    }, { fB: [330, 900], fJ: [430, 860] });
    // the bagel: flown in on "bagels", droops on "too much", flown out on "So,"
    const bagY = tp < mOut0 ? lerp(-700, 520, ramp(tp, bagLand - 0.32, bagLand, 'i')) - settle(tp, bagLand, 20, 15, 5) : lerp(520, -800, ramp(tp, mOut0 + 0.05, mOut0 + 0.5, 'i'));
    placeHang(H.bagel, BGX, bagY, 0.04 * Math.sin((tp - bagLand) * 2.3) * Math.exp(-Math.max(0, tp - bagLand) * 0.5) + 0.01 * Math.sin(tp * 1.4) + 0.12 * slump);
    H.bagel.visible = tp > bagLand - 0.4;
    // the machine rolls in, gauges spin, it puffs; crossed out; rolls out
    const mx = machX(t); H.machine.position.set(mx, -1560, 0); H.machine.visible = t > mIn0 - 0.05 && t < mOut1 + 0.05;
    H.wheels.forEach((w) => { w.rotation.z = -(mx - 772) / 30; });
    H.needles.forEach((n, k) => { const sp = ramp(tp, tCost - 0.05, tCost + 0.3, 'o'); n.rotation.z = -(-0.9 + 2.2 * sp + 0.15 * Math.sin(tp * 17 + k * 2) * sp); });
    H.wheel.rotation.z = H.wheelSpokes.rotation.z = -tp * 2.4;
    H.puffs.forEach((m, k) => { const u = ((tp * 0.7 + k / 4) % 1), s = 0.4 + 1.1 * u; put(m, 120 + 30 * Math.sin(u * 4 + k), -900 - u * 160, 0, 1.2 + k * 0.01, s, s); m.visible = tp > tEq; });
    const slap = (ts) => { const u = ramp(tp, ts - 0.05, ts + 0.06, 'i'); return { s: lerp(1.7, 1, u) + settle(tp, ts + 0.06, 0.05, 30, 9), vis: tp > ts - 0.05 }; };
    const s1 = slap(tToo), s2 = slap(tMuch);
    put(H.x1, 0, -320, 0.85, 4, s1.s, s1.s); H.x1.visible = s1.vis; put(H.x2, 0, -320, -0.85, 4.1, s2.s, s2.s); H.x2.visible = s2.vis;
    // the cone is flown down to Ben's hand; the scoop drops onto it
    const cy = lerp(-700, CY, ramp(tp, coneLand - 0.4, coneLand, 'o'));
    if (tp < coneLand) placeHang(H.coneHang, CX, cy, 0.03 * Math.sin(tp * 3)); else { const hd = ben.hand.N; placeHang(H.coneHang, hd.x + 2, hd.y - 54, 0); }
    H.coneHang.visible = tp > coneLand - 0.42;
    const rim = tp < coneLand ? [CX, cy] : [ben.hand.N.x + 2, ben.hand.N.y - 54];
    const sf = ramp(tp, scoopLand - 0.28, scoopLand, 'i'), sq = settle(tp, scoopLand, 0.18, 26, 8);
    put(H.scoop, rim[0], lerp(-200, rim[1] + 4, sf), 0.6 * (1 - sf), 24.2, 1.35 * (1 + sq), 1.35 * (1 - sq)); H.scoop.visible = tp > scoopLand - 0.3;
    H.stars.forEach((m, k) => { const s = 1 + 0.35 * Math.sin(tp * 2.6 + k * 1.9); m.scale.set(s, s, 1); });
  }
  const light = (t, L) => { if (t > B(2) - 0.4 && t < B(3) + 0.5) { const dim = ramp(t, mIn0, mIn1) * (1 - ramp(t, mOut0, mOut1 + 0.3)); L.key *= 1 - 0.3 * dim; L.amb *= 1 - 0.15 * dim; L.keyCol = L.keyCol.map((v, k) => lerp(v, [0.7, 0.75, 1][k], dim)); } };
  return { update, light };
}

// ================================================================ B3: the money
export function chorMoney(C) {
  const { S, B, SETS, pairs, cast, ramp, blink, settle, standPose } = C;
  const Mo = SETS.Mo, H = Mo.h, pr = pairs[1], ben = pr.ben, jer = pr.jerry;
  const b3 = B(3), tTh = S('thousand', 3, 0), tFour = S('four', 3, 0), tEach = S('each', 3), tAnd = S('and', 3), tFour2 = S('four', 3, 1), tTh3 = S('thousand', 3, 2), tBank = S('bank', 3), tLoan = S('loan', 3), b4 = B(4);
  const c1Land = Math.max(tTh, b3 + 0.42), slamB = tFour + 0.02, slamJ = tEach + 0.02, c2Land = tEach - 0.05, c2Out = tAnd + 0.05, bankUp0 = tFour2 - 0.08, bankUp1 = tFour2 + 0.25, c3Land = tTh3 + 0.08, loan0 = tBank - 0.1, loan1 = tLoan + 0.05;
  const drop = (t, tl, y1, dur = 0.3) => lerp(-600, y1, ramp(t, tl - dur, tl, 'i')) - settle(t, tl, 18, 15, 5);
  const SY = 1236;
  function update(t, tp) {
    cast(pr, Mo, true); ben.dir = 1; jer.dir = -1; pr.gB.position.z = 0; pr.gJ.position.z = 0;
    const f2 = Math.round(tp * 30), bx = 330, jx = 800;
    const sb = ramp(tp, slamB - 0.14, slamB, 'i'), sj = ramp(tp, slamJ - 0.14, slamJ, 'i');
    const stB = [lerp(420, 430, sb), lerp(1176, SY, sb) - settle(tp, slamB, 3, 30, 10)], stJ = [lerp(700, 712, sj), lerp(1160, SY, sj) - settle(tp, slamJ, 3, 30, 10)];
    const cheer = ramp(tp, loan1 + 0.1, loan1 + 0.3, 'o');
    twoPass((world) => {
      const ob = standPose(ben, bx, { mouth: cheer > 0.3 ? 'grin' : tp > slamB ? 'smile' : 'flat', lid: Math.max(0.1, blink(tp, C.blinkAt(3, 0.5, 0.93))) });
      const oj = standPose(jer, jx, { mouth: cheer > 0.3 ? 'grin' : tp > slamJ ? 'smile' : 'smirk', lid: Math.max(0.1, blink(tp, C.blinkAt(3, 0.25, 0.61))) });
      ob.spine = 0.06 + 0.12 * sb * (1 - ramp(tp, slamB + 0.2, slamB + 0.5)) + 0.01 * Math.sin(tp * 1.8); oj.spine = 0.06 + 0.12 * sj * (1 - ramp(tp, slamJ + 0.2, slamJ + 0.5)) + 0.01 * Math.sin(tp * 1.6);
      ob.hip = [ob.hip[0], ob.hip[1] - (cheer > 0 ? 5 * Math.abs(Math.sin((tp - loan1) * 9)) * Math.exp(-(tp - loan1) * 1.5) : 0)]; oj.hip = [oj.hip[0], oj.hip[1] - (cheer > 0 ? 5 * Math.abs(Math.sin((tp - loan1 - 0.06) * 9)) * Math.exp(-(tp - loan1) * 1.5) : 0)];
      let lb, lj;
      if (tp < c1Land + 0.5) { lb = [560, 600]; lj = [560, 600]; } else if (tp < tFour - 0.2) { lb = world.fJ; lj = world.fB; } else if (tp < slamJ + 0.2) { lb = [stB[0], stB[1] - 40]; lj = [stJ[0], stJ[1] - 40]; }
      else if (tp < bankUp1 + 0.3) { lb = [570, 1100]; lj = [570, 1100]; } else if (tp < loan1 + 0.2) { lb = [570, 1200]; lj = [570, 1200]; } else { lb = world.fJ; lj = world.fB; }
      ob.look = [lb[0], lb[1], 1]; oj.look = [lj[0], lj[1], 1];
      ob.armN = { hand: [stB[0] - 50, stB[1] - 46], rotW: -1.5, shape: 'mitt', bend: 1 }; ob.armF = { hand: [stB[0] - 70, stB[1] - 20], rotW: -1.3, bend: 1 };
      if (tp > slamB + 0.4) { const u = ramp(tp, slamB + 0.4, slamB + 0.7); ob.armN = { hand: [lerp(stB[0] - 50, 380, u), lerp(stB[1] - 46, 1214, u)], rotW: -1.4, bend: 1 }; ob.armF = { hand: [lerp(stB[0] - 70, 350, u), lerp(stB[1] - 20, 1216, u)], rotW: -1.3, bend: 1 }; }
      oj.armN = { hand: [stJ[0] + 50, stJ[1] - 46], rotW: 1.5, shape: 'mitt', bend: 1 }; oj.armF = { hand: [stJ[0] + 70, stJ[1] - 20], rotW: 1.3, bend: 1 };
      if (tp > slamJ + 0.4) { const u = ramp(tp, slamJ + 0.4, slamJ + 0.7); oj.armN = { hand: [lerp(stJ[0] + 50, 760, u), lerp(stJ[1] - 46, 1214, u)], rotW: 1.4, bend: 1 }; oj.armF = { hand: [lerp(stJ[0] + 70, 790, u), lerp(stJ[1] - 20, 1216, u)], rotW: 1.3, bend: 1 }; }
      if (cheer > 0) { ob.armF = { hand: C.rel(ben, ob.hip, lerp(-70, -60, cheer), lerp(-20, -330, cheer)), shape: 'fist', bend: 1 }; oj.armF = { hand: C.rel(jer, oj.hip, lerp(-70, -60, cheer), lerp(-20, -380, cheer)), shape: 'fist', bend: 1 }; }
      ben.apply(ob, f2); jer.apply(oj, f2);
      return { fB: facePt(ben), fJ: facePt(jer) };
    }, { fB: [400, 900], fJ: [720, 860] });
    put(H.stacks[0], stB[0], stB[1], 0, 29.4); put(H.stacks[1], stJ[0], stJ[1], 0, 29.42);
    const lu = ramp(tp, loan0, loan1, 'o'); put(H.stacks[2], 570, lerp(1196, SY, lu) - settle(tp, loan1, 3, 30, 10), 0, 29.44, lerp(0.4, 1, lu), lerp(0.4, 1, lu)); H.stacks[2].visible = tp > loan0;
    C.foldFlap(H.bankF, lerp(-Math.PI / 2, 0, ramp(tp, bankUp0, bankUp1, 'b')));
    placeHang(H.card1, 560, drop(tp, c1Land, 500), 0.02 * Math.sin((tp - c1Land) * 2.1) * Math.exp(-Math.max(0, tp - c1Land) * 0.5) + 0.005 * Math.sin(tp * 1.2));
    placeHang(H.card2, 560, tp < c2Out ? drop(tp, c2Land, 740) : lerp(740, -700, ramp(tp, c2Out, c2Out + 0.35, 'i')), -0.025 * Math.sin((tp - c2Land) * 2.4) * Math.exp(-Math.max(0, tp - c2Land) * 0.6));
    placeHang(H.card3, 560, drop(tp, c3Land, 712), 0.025 * Math.sin((tp - c3Land) * 2.2) * Math.exp(-Math.max(0, tp - c3Land) * 0.6) + 0.004 * Math.sin(tp * 1.4));
    H.card1.visible = tp > c1Land - 0.35; H.card2.visible = tp > c2Land - 0.35 && tp < c2Out + 0.4; H.card3.visible = tp > c3Land - 0.35;
    put(H.clockM, 860, 520, Math.floor(tp * 2) * 0.05, 1.8);
  }
  return { update };
}

// ================================================================ B4: the station
export function chorStation(C) {
  const { S, B, SETS, pairs, cast, ramp, blink, settle, standPose } = C;
  const Gs = SETS.Gs, H = Gs.h, pr = pairs[0], ben = pr.ben, jer = pr.jerry;
  const b4 = B(4), tMay = S('May', 4), tOpened = S('opened', 4), tGas = S('gas', 4), tStation = S('station', 4), tBurl = S('Burlington', 4), tExp = S('expected', 4), tFail = S('fail', 4), tSo = S('so', 4), tProm = S('promised', 4), tFree = S('free', 4), tFirst = S('first', 4), tAnn = S('anniversary', 4), b5 = B(5);
  const hill0 = b4 + 0.12, cal1Land = tMay + 0.04, cal1Out = tOpened - 0.12;
  const bld0 = tOpened - 0.06, can0 = tOpened + 0.12, pump0 = tGas - 0.12, sign0 = tBurl - 0.12, cast0 = tOpened + 0.2;
  const cloudLand = tFail - 0.05, cloudOut = tSo - 0.02, ban0 = tFree - 0.06, ban1 = tFree + 0.4, cal2Land = tFirst + 0.04;
  const drop = (t, tl, y1, dur = 0.3) => lerp(-700, y1, ramp(t, tl - dur, tl, 'i')) - settle(t, tl, 18, 15, 5);
  const fold = (t, a, d = 0.36) => lerp(-Math.PI / 2, 0, ramp(t, a, a + d, 'b'));
  function update(t, tp) {
    cast(pr, Gs, true, H.castF.inner); ben.dir = 1; jer.dir = -1; pr.gB.position.z = 10; pr.gJ.position.z = 0;
    const f2 = Math.round(tp * 30), bx = 420, jx = 770;
    H.hills.forEach((f, k) => C.foldFlap(f, fold(t, hill0 + k * 0.1, 0.42))); C.foldFlap(H.pines, fold(t, hill0 + 0.32, 0.4));
    C.foldFlap(H.bld, fold(t, bld0, 0.4)); C.foldFlap(H.can, fold(t, can0, 0.36)); C.foldFlap(H.pumps, fold(t, pump0, 0.34)); C.foldFlap(H.sign, fold(t, sign0, 0.34)); C.foldFlap(H.castF, fold(t, cast0, 0.4));
    const doubt = ramp(tp, tExp - 0.05, tExp + 0.2) * (1 - ramp(tp, tSo, tSo + 0.3)), proud = ramp(tp, tStation - 0.1, tStation + 0.15, 'o') * (1 - ramp(tp, tBurl + 0.3, tBurl + 0.6)), happy = ramp(tp, tFree, tFree + 0.2, 'o');
    twoPass((world) => {
      const ob = standPose(ben, bx, { mouth: happy > 0.3 ? 'grin' : doubt > 0.3 ? 'frown' : proud > 0.3 ? 'grin' : 'smile', lid: Math.max(0.1 + 0.3 * doubt, blink(tp, C.blinkAt(4, 0.49, 0.73, 0.95))) });
      const oj = standPose(jer, jx, { mouth: happy > 0.3 ? 'grin' : doubt > 0.3 ? 'flat' : tp > tProm - 0.1 ? 'smirk' : 'smile', lid: Math.max(0.1 + 0.3 * doubt, blink(tp, C.blinkAt(4, 0.2, 0.56, 0.93))) });
      ob.spine = 0.03 + 0.2 * doubt + 0.01 * Math.sin(tp * 1.8); oj.spine = 0.03 + 0.06 * doubt + 0.01 * Math.sin(tp * 1.6); ob.head = 0.25 * doubt - 0.15 * proud; oj.head = 0.22 * doubt;
      let lb, lj;
      if (tp < tBurl - 0.1) { lb = world.fJ; lj = world.fB; } else if (tp < tExp - 0.1) { lb = [300, 1210]; lj = [300, 1210]; } else if (tp < tSo) { lb = [600, 480]; lj = [600, 480]; }
      else if (tp < tFirst - 0.1) { lb = [640, 930]; lj = [640, 930]; } else if (tp < tAnn + 0.6) { lb = [350, 720]; lj = [350, 720]; } else { lb = world.fJ; lj = world.fB; }
      ob.look = [lb[0], lb[1], 1]; oj.look = [lj[0], lj[1], 1];
      if (proud > 0.01) ob.armN = { hand: C.rel(ben, ob.hip, lerp(22, 150, proud), lerp(34, -170, proud)), rot: -0.4, shape: 'open', bend: 1 };
      if (doubt > 0.01) { ob.armN = { headRel: [lerp(80, 30, doubt), lerp(60, -150, doubt)], rot: 0.5, shape: 'mitt', bend: 1 }; oj.armN = { hand: C.rel(jer, oj.hip, 10, 30 - 10 * doubt), rot: 0, bend: 1 }; }
      const pf = ramp(tp, tProm - 0.12, tProm + 0.06, 'o') * (1 - ramp(tp, tFree + 0.4, tFree + 0.7));
      if (pf > 0.01) oj.armN = { hand: C.rel(jer, oj.hip, lerp(22, 70, pf), lerp(34, -300, pf)), rotW: lerp(0, 3.2, pf), shape: 'point', bend: 1 };
      if (happy > 0.01 && tp > tFree + 0.4) { const u = ramp(tp, tFree + 0.4, tFree + 0.65); ob.armF = { hand: C.rel(ben, ob.hip, lerp(-8, -60, u), lerp(30, -330, u)), shape: 'fist', bend: 1 }; oj.armF = { hand: C.rel(jer, oj.hip, lerp(-8, -60, u), lerp(30, -380, u)), shape: 'fist', bend: 1 }; oj.armN = { hand: C.rel(jer, oj.hip, lerp(70, 30, u), lerp(-300, 30, u)), bend: 1 }; }
      ben.apply(ob, f2); jer.apply(oj, f2);
      return { fB: facePt(ben), fJ: facePt(jer) };
    }, { fB: [600, 900], fJ: [620, 860] });
    placeHang(H.sun, 900, lerp(1400, 350, ramp(t, b4 + 0.3, b4 + 1.6, 'o')) + 4 * Math.sin(t * 0.8), 0.02 * Math.sin(t * 0.6));
    placeHang(H.cal1, 520, tp < cal1Out ? drop(tp, cal1Land, 560) : lerp(560, -800, ramp(tp, cal1Out, cal1Out + 0.4, 'i')), 0.025 * Math.sin((tp - cal1Land) * 2.2) * Math.exp(-Math.max(0, tp - cal1Land) * 0.5));
    H.cal1.visible = tp > cal1Land - 0.35 && tp < cal1Out + 0.45;
    placeHang(H.cloud, 600, tp < cloudOut ? drop(tp, cloudLand, 330, 0.35) : lerp(330, -800, ramp(tp, cloudOut, cloudOut + 0.4, 'i')), 0.03 * Math.sin(tp * 2.1));
    H.cloud.visible = tp > cloudLand - 0.4 && tp < cloudOut + 0.45;
    H.drops.forEach((d, k) => { d.position.y = -(190 + (k % 2) * 30 + 10 * Math.sin(tp * 3 + k)); });
    const bu = ramp(tp, ban0, ban1, 'o'); put(H.banner, 400, 928, 0, 33, Math.max(0.001, bu), 1); H.banner.visible = bu > 0.002; put(H.roll, 400 + 480 * bu + 6, 928, bu * 8, 33.2, 1, 1); H.roll.visible = tp > ban0 - 0.1 && bu < 0.995;
    placeHang(H.cal2, 350, drop(tp, cal2Land, 600), -0.03 * Math.sin((tp - cal2Land) * 2.4) * Math.exp(-Math.max(0, tp - cal2Land) * 0.5) + 0.005 * Math.sin(tp * 1.3));
    H.cal2.visible = tp > cal2Land - 0.35;
  }
  const light = (t, L) => { const doubt = ramp(t, tExp - 0.05, tExp + 0.25) * (1 - ramp(t, tSo, tSo + 0.35)); L.key *= 1 - 0.45 * doubt; L.amb *= 1 - 0.2 * doubt; if (t > b4 - 0.3 && t < b5 + 0.5) { L.prac.y = lerp(1400, 350, ramp(t, b4 + 0.3, b4 + 1.6, 'o')); L.prac.i *= 1 - 0.8 * doubt; } };
  return { update, light };
}
