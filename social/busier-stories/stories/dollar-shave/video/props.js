// props.js: the objects that come alive (1930s grammar: everything has a face and bounces on the pulse) and the drawn
// effects. No logos, no marks, no fake words: the only letters drawn here are "Booked" (the ledger stamp) and the "$" on
// the money bags.
import { S, TAU, clamp, lerp, hash, rot, INK, WHITE, P, jit, ell, spline, poly, rrect, seg, qcurve, star, group, shape, hose, line, fill } from './ink.js';
import { face, glove, shoe } from './cast.js';

const PI = Math.PI;
// helper: run a drawing in a local frame (x, y, rotation, scale) with the pen kept even on screen
export function local(c, x, y, a, s, fn) { c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const i0 = S.ink; S.ink = i0 / s; fn(); S.ink = i0; c.restore(); }
// squash about the floor contact: sq > 0 squashes, sq < 0 stretches (volume kept)
function squash(c, sq) { c.scale(1 + sq * 0.6, 1 - sq); }

// ---------------------------------------------------------------- little hose legs and arms for objects
export function stubLegs(c, xs, top, ph, o = {}) { // xs: hip x offsets, top: hip y (negative), feet at 0
  const st = o.step || 0;
  const it = []; xs.forEach((x, i) => { const sw = Math.sin(st + i * PI) * (o.stride || 0); it.push({ p: qcurve(x, top, x + (i ? 8 : -8) + sw * 0.5, top * 0.45, x + sw + (i ? 6 : -6), -14 - Math.max(0, Math.sin(st + i * PI)) * (o.lift || 0)), fill: o.col || INK, w: o.w || 16 }); });
  group(it);
  xs.forEach((x, i) => { const sw = Math.sin(st + i * PI) * (o.stride || 0); shoe(x + sw + (i ? 6 : -6), -10 - Math.max(0, Math.sin(st + i * PI)) * (o.lift || 0), i ? 1 : -1, 0, INK, o.shoe || 0.6); });
}
export function stubArm(c, sx, sy, hx, hy, pose, side, o = {}) {
  const d = Math.hypot(hx - sx, hy - sy); const bend = o.bend || side; const mx = (sx + hx) / 2 - (hy - sy) / d * 30 * bend, my = (sy + hy) / 2 + (hx - sx) / d * 30 * bend;
  hose(qcurve(sx, sy, mx, my, hx, hy), o.w || 16, o.col || INK);
  glove(hx, hy, o.ang == null ? Math.atan2(hy - my, hx - mx) : o.ang, pose, side < 0 ? 1 : -1, o.gs || 0.7);
}

// ---------------------------------------------------------------- the server cabinet (it sweats, shakes and blows its top)
// x, y: floor centre. o: { sq, shake, lid (lift, world units), lidA, f (face), t (seconds, for the lights and reels), heat (0..1 redden), arms: [lx, ly, rx, ry] }
export const SRV = { w: 300, h: 500 };
export function server(c, x, y, o = {}) {
  const w = SRV.w, h = SRV.h, t = o.t || 0, heat = o.heat || 0;
  c.save(); c.translate(x + (o.shake || 0), y); squash(c, o.sq || 0); c.rotate(o.rock || 0);
  stubLegs(c, [-90, 90], -40, 0, { w: 22, shoe: 0.75 });
  // arms behind (flailing) when given
  if (o.arms) { const [lx, ly, rx, ry] = o.arms; stubArm(c, -w / 2 + 14, -h * 0.55, lx, ly, 'open', -1, { w: 18, gs: 0.8 }); stubArm(c, w / 2 - 14, -h * 0.55, rx, ry, 'open', 1, { w: 18, gs: 0.8 }); }
  const body = rrect(-w / 2, -h - 30, w, h, 26);
  const metal = heat > 0.01 ? mix(P.tealL, P.coral, heat) : P.tealL;
  shape(body, metal);
  c.save(); c.clip(body);
  c.fillStyle = 'rgba(255,255,255,0.18)'; c.fillRect(-w / 2 + 16, -h - 30, 22, h); c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(w / 2 - 34, -h - 30, 34, h);
  c.restore();
  // face plate
  shape(rrect(-w / 2 + 28, -h - 8, w - 56, 170, 18), WHITE);
  face(c, 0, -h + 50, 1.0, o.f || {}, WHITE, 0, { mY: 70, mWidth: 96, maxH: 60 });
  // drive bays with blinking lights
  for (let r = 0; r < 4; r++) {
    const yy = -h + 196 + r * 52; shape(rrect(-w / 2 + 30, yy, w - 60, 38, 6), P.tealD);
    for (let k = 0; k < 5; k++) { const on = hash(Math.floor(t * (6 + heat * 14)) * 31 + r * 7 + k) > (0.45 - heat * 0.3); const col = on ? (k % 2 ? P.ochre : P.coral) : P.tealK; const d = new Path2D(); d.arc(-w / 2 + 56 + k * 22, yy + 19, 6.5, 0, TAU); fill(d, col); }
    line(seg(w / 2 - 110, yy + 19, w / 2 - 46, yy + 19), S.ink * 0.8, P.tealK);
  }
  // two tape reels that spin faster as it heats
  for (const s of [-1, 1]) {
    const cx = s * 70, cy = -h + 452 - 30; const ang = t * (3 + heat * 20) * s;
    shape(ell(cx, cy, 48, 48), WHITE); shape(ell(cx, cy, 14, 14), P.greyD);
    for (let k = 0; k < 3; k++) { const a = ang + k * TAU / 3; const q = new Path2D(); q.moveTo(cx + Math.cos(a) * 18, cy + Math.sin(a) * 18); q.arc(cx, cy, 38, a - 0.35, a + 0.35); q.closePath(); fill(q, P.tealD); }
  }
  // rivets
  for (const [rx, ry] of [[-w / 2 + 14, -h - 14], [w / 2 - 14, -h - 14], [-w / 2 + 14, -46], [w / 2 - 14, -46]]) { const d = new Path2D(); d.arc(rx, ry, 5, 0, TAU); fill(d, P.ochre); }
  // the lid: a capped vent that rides up on the steam
  c.save(); c.translate(0, -h - 30 - (o.lid || 0)); c.rotate(o.lidA || 0);
  group([[rrect(-w / 2 - 16, -34, w + 32, 40, 12), P.teal], [rrect(-50, -78, 100, 50, 10), P.teal]]);
  for (let k = -2; k <= 2; k++) line(seg(k * 18, -70, k * 18, -40), S.ink * 0.8, P.tealD);
  c.restore();
  c.restore();
}
function mix(a, b, k) { const pa = parseInt(a.slice(1), 16), pb = parseInt(b.slice(1), 16); const r = lerp(pa >> 16, pb >> 16, k), g = lerp((pa >> 8) & 255, (pb >> 8) & 255, k), bl = lerp(pa & 255, pb & 255, k); return `rgb(${r | 0},${g | 0},${bl | 0})`; }
export { mix };

// ---------------------------------------------------------------- the film machine on legs (camera, and projector in shot 2)
// x, y: floor centre. o: { dir (lens side: 1 right, -1 left), t, crank, f, sq, step, stride, beam }
export function machine(c, x, y, o = {}) {
  const t = o.t || 0, dir = o.dir || 1;
  c.save(); c.translate(x, y); squash(c, o.sq || 0); c.rotate(o.rock || 0);
  // tripod legs, alive: three hose legs with shoes
  stubLegs(c, [-40, 40], -300, 0, { w: 20, step: o.step || 0, stride: o.stride || 0, lift: o.stride ? 30 : 0, shoe: 0.7, col: P.woodD });
  hose(qcurve(0, -300, 0, -150, 0, -22), 18, P.woodD); shoe(0, -18, dir, 0, INK, 0.62);
  c.save(); c.scale(dir, 1);
  // body
  const body = rrect(-120, -460, 230, 170, 22);
  // reels on top (front and back), spinning
  for (const [rx, ry, rr] of [[-62, -540, 74], [64, -540, 74]]) {
    shape(ell(rx, ry, rr, rr), P.greyD); shape(ell(rx, ry, rr - 14, rr - 14), P.tealK);
    const a0 = t * 7; for (let k = 0; k < 5; k++) { const a = a0 + k * TAU / 5; const q = new Path2D(); q.arc(rx + Math.cos(a) * rr * 0.5, ry + Math.sin(a) * rr * 0.5, rr * 0.2, 0, TAU); fill(q, P.greyD); }
    shape(ell(rx, ry, 11, 11), P.ochre);
  }
  line(qcurve(-62, -470, 0, -500, 64, -470), S.ink * 1.4, INK); // film path
  shape(body, INK);
  c.save(); c.clip(body); c.fillStyle = 'rgba(255,255,255,0.09)'; c.fillRect(-120, -460, 230, 40); c.restore();
  // lens barrel
  group([[rrect(104, -420, 70, 92, 10), P.greyD], [ell(178, -374, 26, 52), P.gold]]); fill(ell(182, -374, 15, 34), P.tealK);
  c.fillStyle = 'rgba(255,255,255,0.5)'; c.beginPath(); c.ellipse(176, -392, 5, 10, 0, 0, TAU); c.fill();
  // crank on the side
  const ca = o.crank || 0; const cx = -96, cy = -360; const ex = cx + Math.cos(ca) * 44, ey = cy + Math.sin(ca) * 44;
  line(seg(cx, cy, ex, ey), S.ink * 2.2, INK); line(seg(cx, cy, ex, ey), S.ink * 0.9, P.ochre); shape(ell(ex, ey, 10, 10), P.ochre);
  c.restore();
  // face on a cream plate on the body (never mirrored)
  shape(rrect(dir * -6 - 84, -452, 168, 150, 30), WHITE);
  face(c, dir * -6, -402, 0.8, o.f || {}, WHITE, 0, { mY: 64, mWidth: 64 });
  c.restore();
  return [x + dir * 178 * 1, y - 374];
}

// ---------------------------------------------------------------- the razor with a face (a generic safety razor, no marks)
// x, y: floor. o: { sq, step, stride, f, arms: [lx, ly, rx, ry] (local), lp, rp, tip (hat tip angle) }
export function razor(c, x, y, s, o = {}) {
  local(c, x, y, o.rock || 0, s, () => {
    c.save(); squash(c, o.sq || 0);
    stubLegs(c, [-26, 26], -70, 0, { w: 16, step: o.step || 0, stride: o.stride || 0, lift: o.stride ? 20 : 0, shoe: 0.62 });
    // handle: knurled metal
    const hd = rrect(-26, -330, 52, 270, 24); shape(hd, P.ochre);
    c.save(); c.clip(hd); for (let yy = -320; yy < -70; yy += 16) { line(seg(-30, yy, 30, yy + 10), S.ink * 0.55, P.gold); line(seg(-30, yy + 10, 30, yy), S.ink * 0.55, P.gold); } c.fillStyle = 'rgba(255,255,255,0.3)'; c.fillRect(-16, -330, 9, 270); c.restore();
    shape(rrect(-34, -86, 68, 28, 12), P.gold);
    // arms
    const A = o.arms || [-120, -200, 120, -200];
    stubArm(c, -26, -250, A[0], A[1], o.lp || 'open', -1, { w: 15, col: INK, gs: 0.66 }); stubArm(c, 26, -250, A[2], A[3], o.rp || 'open', 1, { w: 15, col: INK, gs: 0.66 });
    // head: the blade bar as a wide T, and above it a domed cream cap that carries the face
    group([[rrect(-150, -404, 300, 56, 24), P.tealL], [rrect(-40, -356, 80, 34, 10), P.ochre], [spline([[-128, -398], [-120, -500], [-60, -560], [0, -570], [60, -560], [120, -500], [128, -398]]), WHITE]]);
    for (let k = -6; k <= 6; k++) line(seg(k * 21, -348, k * 21, -356), S.ink * 0.7, P.tealD);
    c.fillStyle = 'rgba(255,255,255,0.55)'; c.fillRect(-140, -394, 280, 8);
    c.restore();
    face(c, 0, -482 * (1 - (o.sq || 0)), 0.86, o.f || {}, WHITE, 0, { mY: 60, mWidth: 70, maxH: 30 });
    // a little straw boater for tipping
    c.save(); c.translate(0, -566 * (1 - (o.sq || 0))); c.rotate(o.tip || 0); c.translate(0, -(o.tipUp || 0));
    group([[ell(0, 6, 92, 16), P.ochreL], [poly([[-56, 4], [-52, -48], [52, -48], [56, 4]], true, 0.5), P.ochreL]]); fill(poly([[-54, -14], [54, -14], [54, -2], [-54, -2]], true, 0.3), P.coral);
    c.restore();
  });
}

// ---------------------------------------------------------------- the alarm clock with a face
// x, y: floor (or wall centre with o.wall). o: { r, hh, mh (hand angles, radians, 0 = 12 o'clock), ring (0..1), f, sq, t }
export function clock(c, x, y, o = {}) {
  const r = o.r || 120, ring = o.ring || 0, t = o.t || 0;
  c.save(); c.translate(x + Math.sin(t * 90) * ring * 8, y); squash(c, o.sq || 0); c.rotate(Math.sin(t * 70) * ring * 0.08);
  const cy = o.wall ? 0 : -r - 60;
  if (!o.wall) stubLegs(c, [-r * 0.45, r * 0.45], cy + r * 0.7, 0, { w: 16, shoe: 0.6 });
  // bells and hammer
  for (const s of [-1, 1]) { const a = -PI / 2 + s * 0.62 + Math.sin(t * 80 + s) * ring * 0.15; const bx = Math.cos(a) * r * 1.02, by = cy + Math.sin(a) * r * 1.02; group([[ell(bx, by, r * 0.36, r * 0.3, a + PI / 2), P.ochre]]); shape(ell(bx + Math.cos(a) * 4, by + Math.sin(a) * 4, 7, 7), P.gold); }
  line(seg(0, cy - r, Math.sin(t * 80) * ring * 30, cy - r - 40), S.ink * 1.6);
  if (ring > 0.05) for (let k = 0; k < 3; k++) { const q = new Path2D(); q.arc(0, cy - r * 0.8, r * (1.35 + k * 0.18 + (t * 4 % 0.18)), -PI * 0.85, -PI * 0.65); line(q, S.ink * 0.8); const q2 = new Path2D(); q2.arc(0, cy - r * 0.8, r * (1.35 + k * 0.18 + (t * 4 % 0.18)), -PI * 0.35, -PI * 0.15); line(q2, S.ink * 0.8); }
  shape(ell(0, cy, r, r), P.coral); shape(ell(0, cy, r * 0.84, r * 0.84), WHITE);
  for (let k = 0; k < 12; k++) { const a = k / 12 * TAU; line(seg(Math.sin(a) * r * 0.72, cy - Math.cos(a) * r * 0.72, Math.sin(a) * r * (k % 3 ? 0.78 : 0.66), cy - Math.cos(a) * r * (k % 3 ? 0.78 : 0.66)), S.ink * (k % 3 ? 0.7 : 1.1)); }
  // eyes in the upper dial, the hands below them like a moustache that turns
  face(c, 0, cy - r * 0.3, r / 210, o.f || {}, WHITE, 0, { noMouth: true, noBrows: true, ex: 34 });
  for (const [a, L, wd] of [[o.mh || 0, 0.66, 0.9], [o.hh || 0, 0.44, 1.3]]) { const ex = Math.sin(a) * r * L, ey = cy + r * 0.12 - Math.cos(a) * r * L; line(seg(0, cy + r * 0.12, ex, ey), S.ink * 2.2 * wd); line(seg(0, cy + r * 0.12, ex, ey), S.ink * 0.8 * wd, P.coral); }
  shape(ell(0, cy + r * 0.12, 9, 9), P.ochre);
  // smear arcs while the hands race
  if (o.race) { for (let k = 0; k < 2; k++) { const q = new Path2D(); q.arc(0, cy + r * 0.12, r * (0.5 + k * 0.12), (o.mh || 0) - PI / 2 - 1.6, (o.mh || 0) - PI / 2 - 0.2); line(q, S.ink * 0.7, 'rgba(27,19,15,0.6)'); } }
  const mo = o.f && o.f.mo || 0; const mp = new Path2D(); mp.moveTo(-r * 0.22, cy + r * 0.42); mp.quadraticCurveTo(0, cy + r * (0.52 + mo * 0.3), r * 0.22, cy + r * 0.42); line(mp, S.ink * 1.1);
  c.restore();
}

// ---------------------------------------------------------------- money bags (small and fat), each with a face
// x, y: floor. s: scale. o: { fat (0..1), sq, f, hat (top hat), rock }
export function bag(c, x, y, s, o = {}) {
  local(c, x, y, o.rock || 0, s, () => {
    squash(c, o.sq || 0);
    const f = o.fat || 0; const w = lerp(110, 230, f), h = lerp(200, 300, f);
    const sack = spline([[-w * 0.36, -h * 0.82], [-w * 0.9, -h * 0.5], [-w, -h * 0.18], [-w * 0.84, -10], [0, 0], [w * 0.84, -10], [w, -h * 0.18], [w * 0.9, -h * 0.5], [w * 0.36, -h * 0.82]]);
    const neck = spline([[-w * 0.5, -h * 0.98], [-w * 0.22, -h * 0.86], [0, -h * 0.84], [w * 0.22, -h * 0.86], [w * 0.5, -h * 0.98], [w * 0.2, -h * 1.12], [-w * 0.2, -h * 1.12]]);
    group([[sack, P.kraft], [neck, P.kraft]]);
    c.save(); c.clip(sack); c.fillStyle = 'rgba(255,255,255,0.16)'; c.beginPath(); c.ellipse(-w * 0.45, -h * 0.45, w * 0.22, h * 0.3, 0.3, 0, TAU); c.fill(); c.fillStyle = 'rgba(0,0,0,0.12)'; c.beginPath(); c.ellipse(w * 0.6, -h * 0.25, w * 0.4, h * 0.4, 0, 0, TAU); c.fill(); c.restore();
    hose(qcurve(-w * 0.34, -h * 0.84, 0, -h * 0.78, w * 0.34, -h * 0.84), 12, P.brick);
    // the dollar sign, painted on the sack
    c.save(); c.font = `900 ${Math.round(lerp(64, 110, f))}px "Playfair Display"`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    c.strokeStyle = INK; c.lineWidth = S.ink * 1.6; c.strokeText('$', w * 0.5, -h * 0.2); c.fillStyle = P.ochreL; c.fillText('$', w * 0.5, -h * 0.2); c.restore();
    face(c, -w * 0.08, -h * 0.56, lerp(0.62, 0.9, f), o.f || {}, P.kraft, 0, { mY: 58, mWidth: 70, noBrows: !o.brows, maxH: 34 });
    if (o.hat) { group([[ell(0, -h * 1.1, 90, 18), INK], [poly([[-56, -h * 1.1], [-50, -h * 1.1 - 120], [50, -h * 1.1 - 120], [56, -h * 1.1]], true, 0.5), INK]]); fill(poly([[-54, -h * 1.1 - 34], [54, -h * 1.1 - 34], [54, -h * 1.1 - 14], [-54, -h * 1.1 - 14]], true, 0.3), P.coral); }
  });
}

// ---------------------------------------------------------------- the candlestick telephone (the AI front desk)
// x, y: desk top. s: scale. o: { lift (receiver to its ear 0..1), ring (0..1), t, f, arm: [hx, hy, pose] (its right hand, local), sq }
export function phone(c, x, y, s, o = {}) {
  const ring = o.ring || 0, t = o.t || 0, lift = o.lift || 0;
  local(c, x + Math.sin(t * 95) * ring * 6 * s, y, Math.sin(t * 75) * ring * 0.06, s, () => {
    c.save(); squash(c, o.sq || 0);
    // base
    group([[spline([[-120, 0], [-110, -40], [-50, -64], [50, -64], [110, -40], [120, 0]]), INK]]);
    line(qcurve(-90, -26, 0, -50, 90, -26), S.ink * 0.9, P.greyD);
    // stem
    group([[poly([[-24, -60], [24, -60], [18, -380], [-18, -380]], true, 0.5), INK]]);
    c.fillStyle = 'rgba(255,255,255,0.14)'; c.fillRect(-12, -370, 7, 300);
    // the cord to the receiver
    const rx0 = 110 - lift * 20, ry0 = -300 - lift * 170;
    const cord = new Path2D(); cord.moveTo(20, -120); cord.bezierCurveTo(80, -60, 150, -120, rx0 + 10, ry0 + 70); line(cord, S.ink * 1.2);
    // hook (the receiver hangs there until it answers)
    line(seg(18, -320, 70, -330), S.ink * 1.8);
    // mouthpiece on top, with the face on its cup
    group([[ell(0, -420, 90, 82), P.ochre], [rrect(-18, -400, 36, 30, 8), P.gold]]);
    shape(ell(0, -420, 64, 58), WHITE);
    c.restore();
    face(c, 0, -440, 0.72, o.f || {}, WHITE, 0, { mY: 66, mWidth: 64 });
    // receiver: a black bell shape that rises to the side of its head when it answers
    local(c, rx0, ry0, lerp(0.15, -0.5, lift), 1, () => { group([[rrect(-18, -40, 36, 120, 14), INK], [spline([[-40, 80], [40, 80], [30, 120], [-30, 120]]), INK]]); c.fillStyle = 'rgba(255,255,255,0.15)'; c.fillRect(-8, -30, 6, 100); });
    // its right arm (stamps the ledger)
    if (o.arm) stubArm(c, 30, -250, o.arm[0], o.arm[1], o.arm[2] || 'grip', 1, { w: 16, col: INK, gs: 0.8 });
    if (o.armL) stubArm(c, -30, -250, o.armL[0], o.armL[1], o.armL[2] || 'open', -1, { w: 16, col: INK, gs: 0.8 });
    // ring lines
    if (ring > 0.05) for (let k = 0; k < 3; k++) { const rr = 130 + k * 26 + (t * 260 % 26); for (const sd of [-1, 1]) { const q = new Path2D(); q.arc(0, -430, rr, sd < 0 ? PI + 0.5 : -0.65, sd < 0 ? PI + 0.9 : -0.25); line(q, S.ink * 1.1); } }
  });
}

// ---------------------------------------------------------------- the ledger and the stamp
// x, y: centre of the open book (lying on the desk, drawn in mild perspective). marks: [{ row, k (0..1 ink-in), a }]
export function ledger(c, x, y, s, marks = []) {
  local(c, x, y, 0, s, () => {
    c.save(); c.transform(1, 0, -0.18, 0.52, 0, 0);
    group([[rrect(-250, -170, 500, 340, 14), P.brick]]);
    group([[spline([[-236, -150], [-120, -162], [-6, -150], [-6, 152], [-120, 140], [-236, 152]]), P.cream], [spline([[6, -150], [120, -162], [236, -150], [236, 152], [120, 140], [6, 152]]), P.cream]]);
    line(seg(0, -150, 0, 152), S.ink * 1.1);
    for (let r = 0; r < 6; r++) { const yy = -112 + r * 46; for (const sd of [-1, 1]) { line(seg(sd * 26, yy, sd * 222, yy), S.ink * 0.5, P.tan); } fill(rrect(-210, yy - 20, 80 + hash(r * 3) * 60, 9, 4), 'rgba(27,19,15,0.35)'); }
    c.restore();
    // stamped marks, set as words (the only word the film stamps)
    for (const m of marks) {
      if (m.k <= 0) continue; const yy = (-112 + m.row * 46 - 10) * 0.52; const xx = 120 + (-112 + m.row * 46) * 0.18 * -0.52;
      c.save(); c.translate(xx, yy); c.transform(1, 0, -0.18, 0.52, 0, 0); c.rotate(m.a || -0.08); const sc = 1 + (1 - m.k) * 0.4; c.scale(sc, sc);
      c.globalAlpha = clamp(m.k * 1.4); c.strokeStyle = P.brick; c.lineWidth = 6; c.strokeRect(-104, -34, 208, 64);
      c.fillStyle = P.brick; c.font = '900 52px "Playfair Display"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('Booked', 0, 0);
      c.restore();
    }
  });
}
export function stamp(c, x, y, s, a = 0) { // the rubber stamp held upright: x, y is its rubber face
  local(c, x, y, a, s, () => { group([[rrect(-56, -30, 112, 30, 6), P.woodD], [rrect(-60, -6, 120, 14, 4), P.brick], [rrect(-14, -110, 28, 84, 8), P.wood], [ell(0, -120, 34, 26), P.coral]]); });
}

// ---------------------------------------------------------------- sun and moon (faces)
export function sun(c, x, y, r, o = {}) {
  local(c, x, y, 0, 1, () => {
    const a0 = (o.t || 0) * 0.6; for (let k = 0; k < 12; k++) { const a = a0 + k * TAU / 12; shape(poly([[Math.cos(a - 0.12) * r * 1.05, Math.sin(a - 0.12) * r * 1.05], [Math.cos(a) * r * 1.5, Math.sin(a) * r * 1.5], [Math.cos(a + 0.12) * r * 1.05, Math.sin(a + 0.12) * r * 1.05]], true, 0.4), P.ochre); }
    shape(ell(0, 0, r, r), P.ochreL); face(c, 0, -r * 0.12, r / 130, o.f || { sm: 1, eo: 1 }, P.ochreL, 0, { mY: 60, noBrows: true });
  });
}
export function moon(c, x, y, r, o = {}) {
  local(c, x, y, -0.3, 1, () => {
    const m = new Path2D(); m.arc(0, 0, r, -PI * 0.62, PI * 0.62, false); m.bezierCurveTo(r * 0.1, r * 0.5, r * 0.1, -r * 0.5, Math.cos(-PI * 0.62) * r, Math.sin(-PI * 0.62) * r); m.closePath();
    shape(m, P.cream); face(c, r * 0.42, -r * 0.08, r / 230, o.f || { eo: 0.06, sm: 0.6 }, P.cream, 0, { noBrows: true, ex: 24, mY: 66, mWidth: 50 });
  });
}

// ---------------------------------------------------------------- envelopes (orders) with flapping wings
export function envelope(c, x, y, s, flap = 0, a = 0) {
  local(c, x, y, a, s, () => {
    const f = Math.sin(flap); for (const sd of [-1, 1]) shape(spline([[sd * 30, -6], [sd * (70 + 10 * f), -30 - f * 30], [sd * 92, -4 - f * 26], [sd * 60, 10]]), WHITE);
    group([[rrect(-56, -34, 112, 72, 6), P.cream]]); line(poly([[-52, -30], [0, 8], [52, -30]], false, 0.4), S.ink * 0.8); shape(ell(0, 6, 11, 11), P.coral);
  });
}

// ---------------------------------------------------------------- cardboard box (kraft, taped, a printed up-arrow and nothing else)
export function box(c, x, y, w, h, o = {}) {
  c.save(); c.translate(x, y); squash(c, o.sq || 0); c.rotate(o.a || 0);
  const d = h * 0.18;
  group([[poly([[-w / 2, -h], [w / 2, -h], [w / 2, 0], [-w / 2, 0]], true, 0.5), o.col || P.kraft], [poly([[-w / 2, -h], [-w / 2 + d, -h - d * 0.8], [w / 2 + d, -h - d * 0.8], [w / 2, -h]], true, 0.5), P.tan], [poly([[w / 2, -h], [w / 2 + d, -h - d * 0.8], [w / 2 + d, -d * 0.8], [w / 2, 0]], true, 0.5), P.kraftD]]);
  fill(poly([[-w * 0.08, -h], [w * 0.08, -h], [w * 0.08, -h * 0.62], [-w * 0.08, -h * 0.62]], true, 0.3), P.tan);
  line(seg(-w * 0.28, -h * 0.25, -w * 0.28, -h * 0.5), S.ink * 0.8, P.kraftD); line(poly([[-w * 0.34, -h * 0.44], [-w * 0.28, -h * 0.52], [-w * 0.22, -h * 0.44]], false, 0.3), S.ink * 0.8, P.kraftD);
  c.restore();
}

// ---------------------------------------------------------------- effects
// a puffy cloud: a ring of bumps around a centre, outlined once (steam and smoke)
export function cloud(c, x, y, r, seed = 1, col = WHITE, n = 9) {
  const it = []; for (let k = 0; k < n; k++) { const a = k / n * TAU + hash(seed * 7 + k) * 0.4; const rr = r * (0.42 + 0.22 * hash(seed * 13 + k)); it.push([ell(x + Math.cos(a) * r * 0.62, y + Math.sin(a) * r * 0.5, rr, rr * 0.92), col]); }
  it.push([ell(x, y, r * 0.75, r * 0.62), col]);
  group(it);
  const hl = new Path2D(); hl.arc(x - r * 0.25, y - r * 0.2, r * 0.38, PI * 1.1, PI * 1.6); line(hl, S.ink * 0.7, 'rgba(27,19,15,0.25)');
}
export function spark(c, x, y, a, L, u) { // a flying spark: a short streak with a star head
  if (u <= 0 || u >= 1) return; const k = 1 - u;
  const hx = x + Math.cos(a) * L, hy = y + Math.sin(a) * L + u * u * 120;
  line(seg(hx - Math.cos(a) * 46 * k, hy - Math.sin(a) * 46 * k, hx, hy), S.ink * 1.6, P.ochre);
  shape(star(hx, hy, 20 * k + 6, 8 * k + 3, 4, a), P.ochreL);
}
export function impact(c, x, y, u, s = 1) {
  if (u <= 0 || u >= 1) return; c.save(); c.translate(x, y); c.scale(s, s);
  const r0 = 26 + u * 46; for (let i = 0; i < 9; i++) { const a = i / 9 * TAU + 0.3, r1 = r0 + (34 + (i % 2) * 16) * (1 - u * 0.6); line(seg(Math.cos(a) * r0, Math.sin(a) * r0 * 0.7, Math.cos(a) * r1, Math.sin(a) * r1 * 0.7), S.ink * (1 - u * 0.4)); }
  if (u < 0.6) shape(star(0, 0, 30 + u * 20, 13 + u * 8, 6, u * 2), P.ochreL);
  c.restore();
}
export function puff(c, x, y, u, s = 1) {
  if (u <= 0 || u >= 1) return; const ink0 = S.ink; S.ink = ink0 * 0.75;
  for (const [dx, dy, r] of [[-1, -0.2, 16], [1, -0.3, 14], [0.2, -1, 12], [-0.6, 0.3, 11]]) { const d = 18 + u * 56; const rr = r * (1 - u * 0.75) * s; shape(spline([[x + dx * d - rr, y + dy * d], [x + dx * d, y + dy * d - rr], [x + dx * d + rr, y + dy * d], [x + dx * d, y + dy * d + rr * 0.8]], true, 1.5), WHITE); }
  S.ink = ink0;
}
export function sweat(c, x, y, a, u, s = 1) {
  if (u <= 0 || u >= 1) return; const d = 20 + u * 60, px = x + Math.cos(a) * d, py = y + Math.sin(a) * d + u * u * 30;
  c.save(); c.translate(px, py); c.rotate(a + PI / 2); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 * 0.75 / s; const k = 1 - u * 0.5;
  shape(spline([[0, -16 * k], [8 * k, 2], [0, 10 * k], [-8 * k, 2]]), WHITE); S.ink = ink0; c.restore();
}
export function takeLines(c, x, y, r, u, n = 11) {
  if (u <= 0 || u >= 1) return; for (let i = 0; i < n; i++) { const a = PI + (i + 0.5) / n * PI + (i % 2) * 0.03, r0 = r + u * 30 + (i % 2) * 10, r1 = r0 + (40 + (i % 3) * 14) * (1 - u * 0.5); line(seg(x + Math.cos(a) * r0, y + Math.sin(a) * r0, x + Math.cos(a) * r1, y + Math.sin(a) * r1), S.ink * 0.9); }
}
export function sparkle(c, x, y, r, u) {
  if (u <= 0 || u >= 1) return; const k = Math.sin(u * PI); const R = r * (0.4 + 0.6 * k), q = R * 0.24; const ink0 = S.ink; S.ink = ink0 * 0.7;
  shape(poly([[x, y - R], [x + q, y - q], [x + R, y], [x + q, y + q], [x, y + R], [x - q, y + q], [x - R, y], [x - q, y - q]], true, 0.4), P.ochreL); S.ink = ink0;
}
export function dizzy(c, x, y, rx, t, n = 4) { // stars circling a dazed head
  for (let k = 0; k < n; k++) { const a = t * 5 + k * TAU / n; const sx = x + Math.cos(a) * rx, sy = y + Math.sin(a) * rx * 0.28; const s = 0.7 + 0.3 * Math.sin(a); shape(star(sx, sy, 20 * s, 8 * s, 5, a), P.ochreL); }
}
export function speedLines(c, x0, y0, x1, y1, n, w, seed) { // streaks behind a fast mover
  const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
  for (let k = 0; k < n; k++) { const o = (k / (n - 1) - 0.5) * w; const a = 0.1 + 0.5 * hash(seed + k), b = 0.6 + 0.4 * hash(seed + k * 3); line(seg(x0 + dx * a + nx * o, y0 + dy * a + ny * o, x0 + dx * b + nx * o, y0 + dy * b + ny * o), S.ink * 0.7); }
}

// ---------------------------------------------------------------- the clapperboard with a face (blank slate, no writing)
// x, y: centre of the slate. o: { open (clapper angle, radians), f, a }
export function clapper(c, x, y, s, o = {}) {
  local(c, x, y, o.a || 0, s, () => {
    shape(rrect(-150, -60, 300, 210, 10), INK);
    shape(rrect(-128, -36, 256, 160, 8), P.greyD);
    face(c, 0, 30, 0.8, o.f || {}, P.greyD, 0, { mY: 64, mWidth: 70 });
    c.save(); c.translate(-150, -64); c.rotate(-(o.open || 0));
    const bar = poly([[0, -46], [300, -46], [300, 0], [0, 0]], true, 0.4); shape(bar, WHITE);
    c.save(); c.clip(bar); for (let k = -1; k < 8; k++) fill(poly([[k * 46, 0], [k * 46 + 26, 0], [k * 46 + 50, -46], [k * 46 + 24, -46]], true, 0.2), INK); c.restore(); line(bar, S.ink);
    c.restore();
    shape(ell(-150, -64, 10, 10), P.ochre);
  });
}

// ---------------------------------------------------------------- the projection screen (shot 2), hung from a roller
export const SCR = { x: 150, y: 220, w: 620, h: 400 };
export function screen(c, o = {}) {
  const { x, y, w, h } = SCR; const sw = o.sway || 0;
  c.save(); c.translate(x + w / 2, y - 60); c.rotate(sw); c.translate(-(x + w / 2), -(y - 60));
  line(seg(x + 40, y - 300, x + 40, y - 30), S.ink * 0.9); line(seg(x + w - 40, y - 300, x + w - 40, y - 30), S.ink * 0.9);
  shape(rrect(x - 30, y - 40, w + 60, 40, 18), P.woodD);
  shape(poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], true, 0.5), o.lit ? '#fbf1d6' : P.paper);
  if (o.lit) { c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); const g = c.createRadialGradient(x + w / 2, y + h / 2, 30, x + w / 2, y + h / 2, w * 0.7); g.addColorStop(0, `rgba(255,248,220,${0.6 * o.lit})`); g.addColorStop(1, 'rgba(255,248,220,0)'); c.fillStyle = g; c.fillRect(x, y, w, h); if (o.inner) o.inner(c); c.restore(); }
  c.lineWidth = 14; c.strokeStyle = INK; c.strokeRect(x + 7, y + 7, w - 14, h - 14);
  shape(rrect(x + w / 2 - 20, y + h - 4, 40, 24, 8), P.woodD);
  c.restore();
}

// ---------------------------------------------------------------- the loading door shutter (rolls up; bulges when pushed)
export function shutter(c, D, open, bulge, t) {
  const hh = D.h * (1 - open); if (hh < 4) { shape(rrect(D.x - 20, D.y - 46, D.w + 40, 50, 16), P.greyD); return; }
  c.save(); c.beginPath(); c.rect(D.x, D.y, D.w, D.h); c.clip();
  const sh = new Path2D(); const by = D.y + hh; const bl = bulge * 26 * Math.sin(t * 40);
  sh.moveTo(D.x, D.y); sh.lineTo(D.x + D.w, D.y); sh.lineTo(D.x + D.w, by); sh.quadraticCurveTo(D.x + D.w / 2, by + bl * 0.4, D.x, by); sh.closePath();
  shape(sh, P.teal);
  for (let yy = by - 34; yy > D.y; yy -= 34) { const k = Math.sin((yy - D.y) / D.h * Math.PI); line(qcurve(D.x, yy, D.x + D.w / 2, yy + bl * k * 1.4, D.x + D.w, yy), S.ink * 0.8, P.tealD); }
  shape(rrect(D.x + D.w / 2 - 40, by - 30, 80, 22, 8), P.greyD);
  c.restore();
  shape(rrect(D.x - 20, D.y - 46, D.w + 40, 50, 16), P.greyD);
}

// ---------------------------------------------------------------- the barber pole (stripes climb forever)
export function pole(c, x, y, h, t) {
  shape(rrect(x - 30, y - 30, 60, 30, 12), P.gold); shape(ell(x, y - 40, 22, 22), P.gold);
  const body = rrect(x - 26, y, 52, h, 14); shape(body, WHITE);
  c.save(); c.clip(body); const off = (t * 90) % 60; for (let k = -2; k < h / 30 + 4; k++) { const yy = y + k * 60 - off; fill(poly([[x - 30, yy], [x + 30, yy - 36], [x + 30, yy - 12], [x - 30, yy + 24]], true, 0.2), k % 2 ? P.coral : P.teal); } c.fillStyle = 'rgba(255,255,255,0.35)'; c.fillRect(x - 16, y, 9, h); c.restore();
  line(body, S.ink); shape(rrect(x - 30, y + h, 60, 30, 12), P.gold);
}

// ---------------------------------------------------------------- the seesaw (shot 7)
export function seesaw(c, x, y, L, a) { // x, y: fulcrum top. a: plank angle (positive: right end down)
  shape(poly([[x - 70, y + 120], [x + 70, y + 120], [x, y]], true, 0.6), P.brick); shape(ell(x, y, 16, 16), P.ochre);
  local(c, x, y, a, 1, () => { shape(rrect(-L / 2, -26, L, 26, 8), P.ochre); for (let k = -L / 2 + 40; k < L / 2; k += 80) line(seg(k, -22, k, -4), S.ink * 0.6, P.gold); });
}

// ---------------------------------------------------------------- the window shade (rolls up on "new website")
export function shade(c, Wn, up, t) {
  const hh = Wn.h * (1 - up); if (hh > 4) { const p = poly([[Wn.x, Wn.y], [Wn.x + Wn.w, Wn.y], [Wn.x + Wn.w, Wn.y + hh], [Wn.x, Wn.y + hh]], true, 0.4); shape(p, P.paper); c.save(); c.clip(p); for (let yy = Wn.y + 40; yy < Wn.y + hh; yy += 60) line(seg(Wn.x, yy, Wn.x + Wn.w, yy), S.ink * 0.4, P.tan); c.restore(); shape(rrect(Wn.x + Wn.w / 2 - 6, Wn.y + hh, 12, 40, 6), P.woodD); shape(ell(Wn.x + Wn.w / 2, Wn.y + hh + 48, 14, 14), P.ochre); }
  const rr = 18 + up * 10; shape(rrect(Wn.x - 14, Wn.y - rr, Wn.w + 28, rr * 2, rr), P.paper);
  line(seg(Wn.x + Wn.w / 2 + Math.cos(t * 30) * 30 * (up > 0 && up < 1 ? 1 : 0), Wn.y - rr * 0.6, Wn.x + Wn.w / 2, Wn.y + rr * 0.6), S.ink * 0.6, P.tan);
}
