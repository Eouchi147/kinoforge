// props.js: the objects that come alive (1930s grammar: everything has a face and bounces on the pulse) and the drawn
// effects, copied from stories/dollar-shave/video/props.js (clock, telephone, ledger, stamp, sun, moon, effects) plus
// this film's own props in props2.js. No logos, no marks: the only word drawn here is "Booked" (the ledger stamp).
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
function mix(a, b, k) { const pa = parseInt(a.slice(1), 16), pb = parseInt(b.slice(1), 16); const r = lerp(pa >> 16, pb >> 16, k), g = lerp((pa >> 8) & 255, (pb >> 8) & 255, k), bl = lerp(pa & 255, pb & 255, k); return `rgb(${r | 0},${g | 0},${bl | 0})`; }
export { mix };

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
