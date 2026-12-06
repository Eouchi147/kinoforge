// props2.js: this film's own living props (new for "Ten cents in a garage"): the mug and the honey dip doughnut, the tyre
// that becomes one, the coffee pot, the dime, the car lift, the balance, price cards, the silver cup, stick and puck, the
// steam whistle, stack flames, the press camera, the swinging door, the little shops of the map, the watering can, the
// wall telephone, the street lamp and the trades van. Plain shapes, faces, no marks: no logo, no crest, no badge.
import { S, TAU, clamp, lerp, hash, rot, INK, WHITE, P, ell, spline, poly, rrect, seg, qcurve, star, group, shape, hose, line, fill } from './ink.js';
import { face, glove } from './cast.js';
import { local, stubLegs, stubArm, cloud } from './props.js';
const PI = Math.PI;
const sq_ = (c, sq) => c.scale(1 + sq * 0.6, 1 - sq);

// ---------------------------------------------------------------- steam curls (coffee): wavy ribbons that rise and fade
export function steam(c, x, y, h, t, n = 3, a = 0.8) {
  for (let k = 0; k < n; k++) { const ph = (t * 0.9 + k / n) % 1; const pth = new Path2D(); const x0 = x + (k - (n - 1) / 2) * 26; const y0 = y - ph * h * 0.4;
    for (let j = 0; j <= 10; j++) { const v = j / 10; const xx = x0 + Math.sin(v * 5 + t * 4 + k * 2) * 16 * (0.4 + v), yy = y0 - v * h * 0.7; j ? pth.lineTo(xx, yy) : pth.moveTo(xx, yy); }
    c.save(); c.globalAlpha = a * Math.sin(ph * PI); line(pth, S.ink * 2.2, INK); line(pth, S.ink * 1.0, WHITE); c.restore(); }
}

// ---------------------------------------------------------------- the mug (counter china, a face, little legs when it walks)
// x, y: floor centre. o: { f, sq, tilt, steam (0..1), t, legs, step, arms: [[hx, hy, pose], [hx, hy, pose]] (local), full }
export function mug(c, x, y, s, o = {}) {
  local(c, x, y, o.tilt || 0, s, () => {
    sq_(c, o.sq || 0); const t = o.t || 0; const lift = o.legs ? 70 : 0;
    if (o.legs) stubLegs(c, [-40, 40], -lift - 6, 0, { step: o.step || 0, stride: 18, lift: 14, w: 15, shoe: 0.55 });
    c.translate(0, -lift);
    group([{ p: qcurve(86, -184, 178, -150, 90, -84), fill: WHITE, w: 28 }]);
    const body = spline([[-92, -230], [92, -230], [86, -40], [70, -6], [-70, -6], [-86, -40]]); shape(body, WHITE);
    c.save(); c.clip(body); c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(40, -240, 80, 240); c.fillStyle = 'rgba(255,255,255,0.7)'; c.fillRect(-70, -210, 14, 160); c.restore();
    shape(ell(0, -230, 92, 22), P.paper); if (o.full !== false) shape(ell(0, -228, 78, 15), P.woodD);
    line(seg(-88, -70, 88, -70), S.ink * 0.7); // a band
    face(c, -6, -150, 0.66, o.f || {}, WHITE, 0, { mY: 60, mWidth: 58 });
    if (o.arms) o.arms.forEach(([hx, hy, pose], i) => stubArm(c, i ? 88 : -88, -130, hx, hy, pose || 'open', i ? 1 : -1, { w: 14, col: INK, gs: 0.62 }));
    if (o.steam) steam(c, 0, -250, 260 * o.steam, t, 3, 0.85 * o.steam);
  });
}

// ---------------------------------------------------------------- the honey dip doughnut (and the tyre it was)
// x, y: floor contact. s: scale. o: { f, sq, spin (turn about the vertical, radians), tyre (0..1: 1 = a black tyre), drip, t }
export function doughnut(c, x, y, s, o = {}) {
  local(c, x, y, o.rock || 0, s, () => {
    sq_(c, o.sq || 0); const ty = clamp(o.tyre || 0); const t = o.t || 0;
    const R0 = 150, r0 = 50, T = 92; const cy = -T - 4;
    const body = ty > 0.5 ? P.ink : P.kraft, side = ty > 0.5 ? P.tealD : P.kraftD;
    // the side band (thickness), then the top ring with the hole
    shape(spline([[-R0, cy], [-R0 + 4, cy + 40], [-R0 * 0.7, cy + 82], [0, cy + 96], [R0 * 0.7, cy + 82], [R0 - 4, cy + 40], [R0, cy], [0, cy + 30]]), side);
    if (ty > 0.5) for (let k = -6; k <= 6; k++) { const xx = k * 22; line(seg(xx, cy + 30 + 10 * (1 - Math.abs(k) / 7), xx + 8, cy + 80 - 20 * Math.abs(k) / 7), S.ink * 1.2, P.greyD); }
    const top = new Path2D(); top.ellipse(0, cy, R0, 70, 0, 0, TAU); top.ellipse(0, cy - 4, r0 * 1.2, r0 * 0.5, 0, 0, TAU, true);
    c.save(); c.lineWidth = S.ink * 2; c.strokeStyle = INK; c.stroke(top); c.fillStyle = body; c.fill(top, 'evenodd'); c.restore();
    if (ty <= 0.5) { // the honey glaze: a thin glossy coat with a wavy edge, short drips over the front, highlights that slide as it turns
      const gz = new Path2D(); for (let k = 0; k <= 48; k++) { const a = k / 48 * TAU, r = (R0 - 16) * (1 + 0.035 * Math.sin(a * 7 + 1.3)); const x = Math.cos(a) * r, y = cy - 4 + Math.sin(a) * r * 0.47; k ? gz.lineTo(x, y) : gz.moveTo(x, y); } gz.closePath(); gz.ellipse(0, cy - 4, r0 * 1.36, r0 * 0.62, 0, 0, TAU, true);
      c.save(); c.fillStyle = P.paper; c.fill(gz, 'evenodd'); c.strokeStyle = INK; c.lineWidth = S.ink * 0.7; c.stroke(gz); c.restore();
      for (let k = 0; k < 3; k++) { const a = PI * (0.3 + k * 0.2), dx = Math.cos(a) * (R0 - 18), dy = cy - 4 + Math.sin(a) * (R0 - 18) * 0.47, L = 14 + 16 * hash(k * 7) + (o.drip || 0) * 8; shape(spline([[dx - 11, dy - 4], [dx + 11, dy - 4], [dx + 7, dy + L * 0.7], [dx, dy + L], [dx - 7, dy + L * 0.7]], true, 0.3), P.paper); }
      const sp = o.spin || 0; for (let k = 0; k < 2; k++) { const a = sp + k * PI; const q = new Path2D(); q.ellipse(0, cy - 4, R0 * 0.78, R0 * 0.36, 0, a + 0.2, a + 0.9); c.save(); c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 9; c.lineCap = 'round'; c.stroke(q); c.restore(); }
      shape(ell(0, cy + 2, r0 * 1.2, r0 * 0.5), P.kraftD); fill(ell(0, cy + 8, r0 * 1.0, r0 * 0.36), P.woodD);
    } else { line(ell(0, cy, R0 * 0.78, 52), S.ink * 0.7, P.greyD); shape(ell(0, cy - 4, r0 * 1.24, r0 * 0.54), P.grey); fill(ell(0, cy - 4, r0 * 0.9, r0 * 0.38), P.ink); }
    if (o.f) face(c, 0, cy + 50, 0.56, o.f, ty > 0.5 ? P.tealD : P.kraftD, 0, { mY: 46, mWidth: 70, noBrows: true, ery: 30, erx: 22, ex: 32, maxH: 30 });
  });
}

// ---------------------------------------------------------------- the coffee pot (a percolator with a face)
// x, y: floor. o: { f, tilt, pour (0..1 stream), t, steam, arms }
export function coffeePot(c, x, y, s, o = {}) {
  local(c, x, y, o.tilt || 0, s, () => {
    const t = o.t || 0;
    group([{ p: qcurve(70, -280, 150, -240, 80, -90), fill: INK, w: 26 }, [spline([[-84, -6], [-96, -150], [-70, -260], [70, -260], [96, -150], [84, -6]]), P.steel], [poly([[-90, -150], [-150, -230], [-170, -226], [-110, -128]], true, 0.4), P.steel], [ell(0, -270, 74, 18), P.grey], [ell(0, -300, 26, 24), P.paper]]);
    c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(-64, -240, 14, 200);
    face(c, 0, -150, 0.62, o.f || {}, P.steel, 0, { mY: 58 });
    if (o.arms) o.arms.forEach(([hx, hy, pose], i) => stubArm(c, i ? 84 : -84, -120, hx, hy, pose || 'open', i ? 1 : -1, { w: 14, col: INK, gs: 0.62 }));
    if (o.steam) steam(c, -150, -240, 200 * o.steam, t, 2, 0.8 * o.steam);
  });
}

// ---------------------------------------------------------------- the dime: a plain silver coin with a face (no coin design)
// x, y: centre. o: { spin (radians: the coin's turn, width = |cos|), f, a }
export function dime(c, x, y, s, o = {}) {
  local(c, x, y, o.a || 0, s, () => {
    const w = Math.max(0.08, Math.abs(Math.cos(o.spin || 0)));
    c.save(); c.scale(w, 1); group([[ell(8, 0, 80, 80), P.greyD], [ell(0, 0, 80, 80), P.ochre]]); line(ell(0, 0, 66, 66), S.ink * 0.8, P.grey);
    for (let k = 0; k < 40; k++) { const a = k / 40 * TAU; line(seg(Math.cos(a) * 74, Math.sin(a) * 74, Math.cos(a) * 80, Math.sin(a) * 80), S.ink * 0.35, P.grey); }
    if (w > 0.45 && o.f) face(c, 0, -6, 0.42, o.f, P.ochre, 0, { mY: 52, noBrows: true, mWidth: 54 });
    c.restore();
  });
}

// ---------------------------------------------------------------- the car lift: a polished ram on a floor plate, a platform with arms
export function lift(c, x, y, h, o = {}) {
  local(c, x, y, 0, 1, () => {
    group([[ell(0, 0, 150, 26), P.greyD], [rrect(-34, -h, 68, h, 6), P.paper], [rrect(-200, -h - 34, 400, 34, 6), P.steel]]);
    c.fillStyle = 'rgba(255,255,255,0.6)'; c.fillRect(-22, -h + 10, 10, h - 20); c.fillStyle = 'rgba(0,0,0,0.18)'; c.fillRect(12, -h + 10, 18, h - 20);
    for (const sd of [-1, 1]) group([[poly([[sd * 150, -h - 34], [sd * 210, -h - 60], [sd * 220, -h - 44], [sd * 170, -h - 20]], true, 0.4), P.greyD]]);
    line(seg(-180, -h - 18, 180, -h - 18), S.ink * 0.6, P.grey);
  });
}

// ---------------------------------------------------------------- the balance (two pans on a beam). Returns the pans' centres.
export function balance(c, x, y, s, tilt) {
  const L = 250; const pv = [x, y - 470 * s]; const ends = [-1, 1].map((sd) => { const [dx, dy] = rot(sd * L * s, 0, tilt); return [pv[0] + dx, pv[1] + dy]; });
  local(c, x, y, 0, s, () => {
    group([[spline([[-120, 0], [-100, -36], [100, -36], [120, 0]]), P.steel], [rrect(-14, -470, 28, 440, 6), P.paper]]);
    c.save(); c.translate(0, -470); c.rotate(tilt); group([[rrect(-L - 10, -12, 2 * L + 20, 24, 10), P.paper]]); c.restore();
    shape(ell(0, -470, 26, 26), P.steel); shape(star(0, -500, 18, 8, 4), P.paper);
  });
  const pans = ends.map(([ex, ey]) => { const py = ey + 190 * s; local(c, ex, ey, 0, s, () => { for (const sd of [-1, 1]) line(seg(0, 0, sd * 110, 190), S.ink * 0.9); shape(spline([[-130, 186], [130, 186], [100, 222], [-100, 222]]), P.paper); }); return [ex, py]; });
  return pans;
}

// ---------------------------------------------------------------- a price card on a string (a white card, ink border, set type)
export function priceCard(c, x, y, s, text, o = {}) {
  local(c, x, y, o.a || 0, s, () => {
    const fl = o.flip == null ? 1 : o.flip; c.save(); c.scale(1, Math.max(0.02, fl));
    c.font = o.font || '900 italic 70px "Playfair Display"'; const w = c.measureText(text).width + 70;
    group([[rrect(-w / 2, 0, w, 120, 12), WHITE]]); line(rrect(-w / 2 + 10, 10, w - 20, 100, 8), S.ink * 0.5);
    c.fillStyle = INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(text, 0, 64); c.restore();
    line(seg(0, 0, 0, -80), S.ink * 0.8);
  });
}

// ---------------------------------------------------------------- a silver championship cup (a generic two-handled loving cup on a tiered base)
export function trophy(c, x, y, s, o = {}) {
  local(c, x, y, o.a || 0, s, () => {
    const it = [[spline([[-150, -40], [150, -40], [130, 0], [-130, 0]]), P.steel], [rrect(-120, -110, 240, 70, 10), P.ochre], [rrect(-96, -170, 192, 64, 10), P.paper], [poly([[-30, -170], [30, -170], [20, -250], [-20, -250]], true, 0.4), P.ochre]];
    for (const sd of [-1, 1]) it.push({ p: qcurve(sd * 110, -420, sd * 200, -380, sd * 90, -290), fill: P.ochre, w: 20 });
    it.push([spline([[-140, -440], [140, -440], [120, -330], [60, -260], [-60, -260], [-120, -330]]), P.ochre]); group(it);
    shape(ell(0, -440, 140, 30), P.paper); fill(ell(0, -440, 118, 20), P.grey);
    c.fillStyle = 'rgba(255,255,255,0.75)'; c.beginPath(); c.ellipse(-80, -360, 14, 50, 0.3, 0, TAU); c.fill();
    for (const y0 of [-60, -135]) for (let k = 0; k < 6; k++) line(seg(-90 + k * 36, y0 - 8, -90 + k * 36, y0 + 8), S.ink * 0.5, P.grey);
    if (o.f) face(c, 10, -360, 0.5, o.f, P.ochre, 0, { mY: 54, noBrows: true });
    if (o.shine) for (let k = 0; k < 4; k++) { const a = (o.t || 0) * 2 + k * PI / 2; shape(star(Math.cos(a) * 190, -360 + Math.sin(a) * 120, 22, 7, 4), WHITE); }
  });
}
// a hockey stick held at the hand (x, y), pointing at angle a (the blade at the far end), and a puck
export function stick(c, x, y, a, s = 1) { local(c, x, y, a, s, () => { group([[poly([[-40, -9], [380, -9], [380, 9], [-40, 9]], true, 0.4), P.tan], [poly([[370, -10], [400, 40], [490, 52], [492, 74], [380, 70], [362, 10]], true, 0.4), P.tan]]); fill(rrect(-40, -11, 70, 22, 4), INK); fill(rrect(380, 30, 60, 20, 3), INK); }); }
export function puck(c, x, y, s = 1) { local(c, x, y, 0, s, () => { group([[rrect(-40, -14, 80, 28, 10), INK]]); shape(ell(0, -14, 40, 11), P.greyD); }); }

// ---------------------------------------------------------------- the steam whistle on its pipe (eyes in the bell, a mouth that blows)
export function whistle(c, x, y, s, blow, t) {
  local(c, x, y, 0, s, () => {
    const b = clamp(blow); group([[rrect(-16, -40, 32, 140, 6), P.greyD], [rrect(-60, -60, 120, 40, 8), P.steel], [spline([[-50, -60], [-56, -200 - b * 20], [-30, -250 - b * 30], [30, -250 - b * 30], [56, -200 - b * 20], [50, -60]]), P.paper], [ell(0, -258 - b * 50, 24, 12), P.steel]]);
    face(c, 0, -160, 0.48, { eo: 1, pop: 1 + b * 0.5, pup: 1 - b * 0.4, mo: b * 0.9, sm: b ? 0 : 0.4, brL: b * 12, brR: b * 12 }, P.paper, 0, { mY: 50, noBrows: false, mWidth: 50 });
    if (b > 0.05) { for (let k = 0; k < 7; k++) { const ph = (t * 2.2 + k / 7) % 1; cloud(c, Math.sin(k * 2.3 + t) * 40 * ph, -300 - ph * 600 * b, (40 + ph * 120) * b, 30 + k, WHITE, 8); } }
  });
}
// a stack flame: a licking white tongue with a dark core, boiling on twos
export function flame(c, x, y, w, h, t, seed = 1) {
  const pts = []; const n = 9; for (let k = 0; k <= n; k++) { const v = k / n, sd = k % 2 ? 1 : 0.55; const yy = -h * (0.2 + 0.8 * Math.sin(v * PI)) * (0.7 + 0.3 * Math.sin(t * 9 + k + seed)) * sd; pts.push([(v - 0.5) * w + Math.sin(t * 7 + k * 1.7 + seed) * 10, yy]); }
  local(c, x, y, 0, 1, () => { shape(spline([[-w / 2, 6], ...pts, [w / 2, 6]]), P.glow); c.fillStyle = rgbaW(0.5); c.beginPath(); c.ellipse(0, -h * 0.15, w * 0.22, h * 0.25, 0, 0, TAU); c.fill(); });
}
const rgbaW = (a) => `rgba(200,198,190,${a})`;

// ---------------------------------------------------------------- a press camera on a tripod with a flash pan held high
export function pressCam(c, x, y, s, flash, o = {}) {
  local(c, x, y, 0, s, () => {
    for (const sd of [-1, 0.2, 1]) line(seg(0, -240, sd * 90, 0), S.ink * 1.6);
    group([[rrect(-80, -360, 160, 120, 10), INK], [rrect(-20, -330, 120, 70, 8), P.greyD], [ell(110, -295, 40, 40), P.steel]]); shape(ell(110, -295, 24, 24), INK);
    shape(ell(124, -306, 8, 8), WHITE);
    line(seg(-60, -360, -110, -520), S.ink * 1.4); group([[poly([[-170, -540], [-50, -540], [-60, -520], [-160, -520]], true, 0.4), P.steel]]);
    if (flash > 0) { const f = clamp(flash); shape(star(-110, -560, 60 + 170 * f, 26 + 60 * f, 12, f), WHITE); cloud(c, -110, -620 - (1 - f) * 120, 50 + (1 - f) * 70, 7, P.paper, 8); }
  });
}

// ---------------------------------------------------------------- the swinging kitchen door leaf (a = 0 shut, +-1 wide open)
export function swingDoor(c, x, y, w, h, a) {
  const k = Math.cos(clamp(Math.abs(a)) * PI * 0.45); local(c, x, y, 0, 1, () => { c.scale(k, 1); group([[rrect(0, 0, w, h, 6), P.paper]]); shape(ell(w * 0.5, h * 0.3, 40, 40), P.night); line(ell(w * 0.5, h * 0.3, 40, 40), S.ink); fill(rrect(w * 0.15, h * 0.55, w * 0.7, 14, 4), P.steel); });
}

// ---------------------------------------------------------------- a little shop of the map: sprouts from a seed, grows into a shop
// x, y: ground point. g: growth (0 seed, 0.4 sprout with leaves, 1 a whole shop). o: { f, sq, t }
export function shop(c, x, y, s, g, o = {}) {
  if (g <= 0) return;
  local(c, x, y, 0, s, () => {
    sq_(c, o.sq || 0); const sp = clamp(g / 0.45), sh = clamp((g - 0.4) / 0.6);
    if (sh < 1) { const h = 120 * sp * (1 - sh); line(qcurve(0, 0, 10, -h * 0.5, 0, -h), S.ink * 2.4); for (const sd of [-1, 1]) shape(spline([[0, -h * 0.7], [sd * 50 * sp, -h * 0.9], [sd * 60 * sp, -h * 0.7], [sd * 20, -h * 0.6]]), P.paper); }
    if (sh > 0) { c.save(); const e = sh < 1 ? 1 + 0.25 * Math.sin(sh * PI) : 1; c.scale(e * sh, sh); group([[rrect(-90, -150, 180, 150, 6), P.paper], [poly([[-110, -146], [0, -230], [110, -146]], true, 0.5), INK]]);
      fill(rrect(-70, -120, 80, 70, 4), P.night); shape(rrect(30, -110, 44, 110, 4), P.greyD); for (let k = 0; k < 5; k++) fill(poly([[-90 + k * 36, -150], [-72 + k * 36, -150], [-81 + k * 36, -128]], true, 0.3), k % 2 ? INK : P.grey);
      shape(ell(0, -180, 26, 26), P.kraft); fill(ell(0, -180, 9, 9), INK);
      if (o.f) face(c, -30, -90, 0.28, o.f, P.night, 0, { noBrows: true, noMouth: true, ex: 26 });
      c.restore(); }
  });
}
// ---------------------------------------------------------------- the watering can, spout forward (a: tilt; pour: 0..1)
export function wateringCan(c, x, y, s, a, pour, t) {
  local(c, x, y, a, s, () => {
    group([[poly([[60, -40], [210, -120], [220, -104], [70, -10]], true, 0.4), P.steel], [rrect(-80, -110, 160, 120, 18), P.steel], { p: qcurve(-70, -100, -10, -190, 70, -100), fill: P.steel, w: 18 }]);
    shape(ell(222, -114, 18, 28, 0.5), P.greyD); c.fillStyle = 'rgba(255,255,255,0.4)'; c.fillRect(-60, -96, 12, 90);
    if (pour > 0) for (let k = 0; k < 9; k++) { const ph = (t * 3 + k / 9) % 1; const dx = 230 + ph * 60 + (k % 3 - 1) * 14, dy = -110 + ph * ph * 260; c.save(); c.globalAlpha = pour; shape(ell(dx, dy, 6, 10), WHITE); c.restore(); }
  });
}

// ---------------------------------------------------------------- the wall telephone: a wooden box, two bells for eyes, a crank, the earpiece on a hook
// x, y: box centre. o: { ring, lift (earpiece to the caller 0..1), ear: [x, y] world target for the earpiece, f, t }
export function wallPhone(c, x, y, s, o = {}) {
  const ring = o.ring || 0, t = o.t || 0;
  local(c, x + Math.sin(t * 90) * ring * 5, y, Math.sin(t * 70) * ring * 0.04, s, () => {
    group([[rrect(-110, -200, 220, 400, 16), P.wood], [rrect(-80, 120, 160, 60, 10), P.woodD]]);
    for (let k = 0; k < 6; k++) line(seg(-100, -170 + k * 60, 100, -170 + k * 60), S.ink * 0.4, P.woodD);
    for (const sd of [-1, 1]) { group([[ell(sd * 50, -130, 46, 46), P.paper]]); }
    face(c, 0, -130, 0.86, o.f || { eo: 1 }, P.paper, 0, { noMouth: true, noBrows: true, ex: 50, erx: 30, ery: 34 });
    group([[poly([[-20, 0], [20, 0], [10, 70], [-10, 70]], true, 0.4), INK], [ell(0, 80, 46, 26), INK]]); // the mouthpiece horn
    const m = o.f ? o.f.mo || 0 : 0; shape(ell(0, 80, 30 * (0.6 + m * 0.4), 14 + m * 10), m > 0.2 ? INK : P.greyD);
    line(seg(110, -40, 160, -40), S.ink * 2); shape(ell(166, -40, 14, 14), P.paper); // the crank
    if (ring > 0.05) for (let k = 0; k < 3; k++) { const rr = 160 + k * 24 + (t * 240 % 24); for (const sd of [-1, 1]) { const q = new Path2D(); q.arc(0, -130, rr, sd < 0 ? PI + 0.5 : -0.65, sd < 0 ? PI + 0.9 : -0.25); line(q, S.ink * 1.1); } }
  });
  // the earpiece on its cord: on the hook at the box's left, or lifted to o.ear
  const hk = [x - 140 * s, y - 60 * s]; const ep = o.lift > 0 && o.ear ? [lerp(hk[0], o.ear[0], o.lift), lerp(hk[1], o.ear[1], o.lift)] : hk;
  const cd = new Path2D(); cd.moveTo(x - 90 * s, y + 40 * s); cd.bezierCurveTo(x - 160 * s, y + 160 * s, ep[0] - 40 * s, ep[1] + 160 * s, ep[0], ep[1] + 50 * s); line(cd, S.ink * 1.2);
  local(c, ep[0], ep[1], o.lift > 0 ? -0.2 : 0, s, () => group([[rrect(-18, -50, 36, 110, 12), INK], [ell(0, -56, 36, 18), INK]]));
}
// ---------------------------------------------------------------- a street lamp (gas style) with its pool of light
export function streetLamp(c, x, y, h, on = 1) {
  local(c, x, y, 0, 1, () => {
    if (on) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(0, -h, 10, 0, -h * 0.5, h * 0.9); g.addColorStop(0, `rgba(255,253,240,${0.5 * on})`); g.addColorStop(1, 'rgba(255,253,240,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(-30, -h); c.lineTo(30, -h); c.lineTo(h * 0.5, 0); c.lineTo(-h * 0.5, 0); c.closePath(); c.fill(); c.restore(); }
    group([[rrect(-12, -h, 24, h, 4), INK], [poly([[-50, -h], [50, -h], [36, -h - 90], [-36, -h - 90]], true, 0.4), on ? P.glow : P.grey], [poly([[-60, -h - 90], [60, -h - 90], [0, -h - 140]], true, 0.4), INK], [rrect(-40, -24, 80, 24, 6), INK]]);
  });
}
// ---------------------------------------------------------------- the plumber's van (a rounded panel van, plain sides)
export function van(c, x, y, s, o = {}) {
  local(c, x, y, 0, s, () => {
    group([[spline([[-220, -30], [-224, -180], [-150, -230], [120, -230], [200, -170], [230, -90], [230, -30]]), P.paper]]);
    fill(rrect(130, -200, 70, 70, 10), P.night); line(seg(-150, -120, 220, -120), S.ink * 0.6);
    for (const wx of [-140, 140]) { group([[ell(wx, -24, 46, 46), INK]]); shape(ell(wx, -24, 20, 20), P.grey); }
    if (o.f) face(c, 166, -150, 0.3, o.f, P.night, 0, { noBrows: true, noMouth: true, ex: 20 });
  });
}
