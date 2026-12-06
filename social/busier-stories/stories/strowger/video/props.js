// props.js: the objects that come alive (1930s grammar: everything has a face and bounces on the pulse) and the drawn
// effects (helpers copied from stories/dollar-shave/video/props.js; the objects are new for this story: the wall
// telephone, the calls, the wires, the switchboard jacks and cords, the stepping switch, the patent, the modern phone).
// No logos, no marks, no fake words: the only word drawn here is "Booked" (on the modern phone's booking card).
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


// ================================================================ the story's objects
// ---------------------------------------------------------------- wires: a sagging quadratic between two points
export function wirePt(a, b, sag, u) { const cx = (a[0] + b[0]) / 2, cy = (a[1] + b[1]) / 2 + sag; const v = 1 - u; return [v * v * a[0] + 2 * v * u * cx + u * u * b[0], v * v * a[1] + 2 * v * u * cy + u * u * b[1]]; }
export function wire(c, a, b, sag, w = 3.2, col = INK) { const p = new Path2D(); p.moveTo(a[0], a[1]); p.quadraticCurveTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag, b[0], b[1]); c.save(); c.lineCap = 'round'; c.strokeStyle = col; c.lineWidth = w; c.stroke(p); c.restore(); }
// a point along a path of [a, b, sag] segments, u in 0..1 over the whole path (by segment count)
export function pathPt(segs, u) { const n = segs.length; const k = clamp(u) * n; const i = Math.min(n - 1, Math.floor(k)); const [a, b, sag] = segs[i]; return wirePt(a, b, sag, k - i); }

// ---------------------------------------------------------------- a call: a little ball of crackling light with a face
// o: { t, hat ('top' | 'bowler' | null: what it asks for), urgent, f, s, glow }
export function call(c, x, y, s, o = {}) {
  const t = o.t || 0, urgent = !!o.urgent; const core = urgent ? '#f08060' : '#fff3cf', rim = urgent ? P.brick : P.ochre;
  c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(x, y, 4, x, y, 150 * s); g.addColorStop(0, urgent ? 'rgba(255,170,140,0.9)' : 'rgba(255,246,210,0.95)'); g.addColorStop(0.4, urgent ? 'rgba(255,140,110,0.35)' : 'rgba(255,236,180,0.4)'); g.addColorStop(1, 'rgba(255,230,170,0)'); c.fillStyle = g; c.beginPath(); c.arc(x, y, 150 * s, 0, TAU); c.fill(); c.restore();
  local(c, x, y, 0, s, () => {
    // the crackle: jagged rays that flicker
    for (let k = 0; k < 7; k++) { const a = k / 7 * TAU + t * 3 + hash(Math.floor(t * 15) * 7 + k) * 0.6; const r0 = 40, r1 = 66 + hash(Math.floor(t * 15) + k * 3) * 30; const m = (r0 + r1) / 2; line(poly([[Math.cos(a) * r0, Math.sin(a) * r0], [Math.cos(a + 0.18) * m, Math.sin(a + 0.18) * m], [Math.cos(a) * r1, Math.sin(a) * r1]], false, 0.6), S.ink * 1.1, rim); }
    if (urgent) { const pr = 70 + ((t * 2) % 1) * 50; const q = new Path2D(); q.arc(0, 0, pr, 0, TAU); line(q, S.ink * 1.2 * (1 - (t * 2) % 1), P.brick); }
    shape(ell(0, 0, 50, 48), core); c.save(); c.fillStyle = 'rgba(255,255,255,0.7)'; c.beginPath(); c.ellipse(-18, -22, 12, 8, -0.5, 0, TAU); c.fill(); c.restore();
    face(c, 0, -4, 0.36, o.f || { eo: 1, sm: 0.8, mo: 0.2 }, core, 0, { noBrows: !urgent, mY: 62, mWidth: 64, ex: 32 });
    if (o.hat === 'top') local(c, 0, -34, -0.12, 0.34, () => topHat0());
    else if (o.hat === 'bowler') local(c, 0, -34, 0.1, 0.34, () => bowler0());
  });
}
function topHat0() { group([[ell(0, 4, 92, 18), INK], [poly([[-56, 4], [-60, -180], [60, -180], [56, 4]], true, 0.6), INK]]); fill(poly([[-58, -14], [58, -14], [58, -44], [-58, -44]], true, 0.3), P.greyD); }
function bowler0() { group([[ell(0, 4, 110, 20), INK], [spline([[-72, 4], [-70, -60], [-38, -104], [0, -112], [38, -104], [70, -60], [72, 4]]), INK]]); fill(poly([[-72, -14], [72, -14], [72, -4], [-72, -4]], true, 0.3), P.coral); }
export { topHat0, bowler0 };

// ---------------------------------------------------------------- the wall telephone (oak box, two bells for eyes, the mouthpiece for a mouth)
// x, y: top centre of the box on the wall. o: { ring, t, f, held (receiver off its hook), web (cobweb 0..1), crank }
export const WP = { hook: [-120, 70], cord: [-70, 420] };
export function wallPhone(c, x, y, s, o = {}) {
  const ring = o.ring || 0, t = o.t || 0;
  local(c, x + Math.sin(t * 95) * ring * 7 * s, y, Math.sin(t * 70) * ring * 0.035, s, () => {
    shape(rrect(-112, -24, 224, 560, 12), P.woodD); // backboard
    shape(rrect(-92, 0, 184, 180, 10), P.wood);
    line(rrect(-80, 12, 160, 156, 6), S.ink * 0.6, P.woodD);
    // the bells (domes) with the face's eyes painted on them
    for (const sd of [-1, 1]) { const bx = sd * 46 + Math.sin(t * 80 + sd) * ring * 4; shape(ell(bx, 58, 40, 38), P.cream); }
    line(seg(0, 58, Math.sin(t * 90) * ring * 26, 28), S.ink * 1.4); shape(ell(Math.sin(t * 90) * ring * 26, 26, 8, 8), P.greyD);
    // the crank on the right side
    const ca = o.crank || 0; local(c, 98, 100, ca, 1, () => { group([{ p: seg(0, 0, 0, 46), fill: P.greyD, w: 10 }, [ell(0, 48, 11, 11), P.woodD]]); }); shape(ell(98, 100, 10, 10), P.greyD);
    // mouthpiece arm and cup
    group([{ p: seg(0, 180, 0, 238), fill: P.greyD, w: 18 }]);
    shape(ell(0, 252, 46, 30), INK); shape(ell(0, 250, 36, 22), P.greyD);
    // lower box with the slanted shelf
    shape(poly([[-104, 300], [104, 300], [92, 280], [-92, 280]], true, 0.4), P.wood);
    shape(rrect(-84, 300, 168, 220, 8), P.wood); line(rrect(-70, 316, 140, 188, 6), S.ink * 0.6, P.woodD);
    // the face: eyes on the bells, a mouth in the cup
    face(c, 0, 58, 0.84, o.f || { eo: 0.06, sm: 0.1 }, P.cream, 0, { ex: 55, erx: 24, ery: 28, noMouth: true });
    { const f = o.f || {}; const mo = f.mo || 0; const mp = new Path2D(); if (mo < 0.08) { mp.moveTo(-20, 250 - (f.sm || 0) * 8); mp.quadraticCurveTo(0, 250 + (f.sm || 0) * 10, 20, 250 - (f.sm || 0) * 8); line(mp, S.ink * 1.2, INK); } else { shape(ell(0, 252, 22, 6 + mo * 14), INK); } }
    // the receiver on its hook, or just the empty hook
    line(seg(-92, 70, -128, 62), S.ink * 1.8, P.greyD);
    if (!o.held) { local(c, -132, 70, 0.06, 1, () => receiver0()); line(qcurve(-120, 190, -110, 360, -70, 420), S.ink * 1.1); }
    // ring lines
    if (ring > 0.05) for (let k = 0; k < 3; k++) { const rr = 120 + k * 26 + (t * 260 % 26); for (const sd of [-1, 1]) { const q = new Path2D(); q.arc(0, 58, rr, sd < 0 ? PI + 0.4 : -0.75, sd < 0 ? PI + 0.8 : -0.35); line(q, S.ink * 1.1); } }
    if (o.web > 0) cobweb(c, 112, -24, 120 * o.web, -1);
  });
}
export function receiver0() { group([[rrect(-14, 0, 28, 120, 10), INK], [spline([[-30, 112], [30, 112], [24, 146], [-24, 146]]), INK]]); c0().fillStyle = 'rgba(255,255,255,0.18)'; c0().fillRect(-7, 10, 5, 90); }
const c0 = () => S.ctx;
export function cobweb(c, x, y, r, dir = 1) { // a corner web from (x, y): radial threads and sagging rings, spreading down and to dir
  const col = 'rgba(245,236,215,0.8)'; const P0 = (a, rr) => [x + dir * Math.cos(a) * rr, y + Math.sin(a) * rr];
  for (let k = 0; k <= 4; k++) { const a = k / 4 * PI / 2; const q = P0(a, r); line(seg(x, y, q[0], q[1]), S.ink * 0.55, col); }
  for (let ring = 1; ring <= 3; ring++) { const rr = r * ring / 3.3; const p = new Path2D(); let q = P0(0, rr); p.moveTo(q[0], q[1]); for (let k = 1; k <= 4; k++) { const m = P0((k - 0.5) / 4 * PI / 2, rr * 0.82), e = P0(k / 4 * PI / 2, rr); p.quadraticCurveTo(m[0], m[1], e[0], e[1]); } line(p, S.ink * 0.45, col); }
}

// ---------------------------------------------------------------- the stepping switch (the undertaker's machine), with a face
// x, y: base on the table. o: { level 0..9, pos 0..9 (the wiper climbs to a level, then turns to a contact), f, t, arms }
export function stepper(c, x, y, s, o = {}) {
  const lv = o.level || 0, ps = o.pos || 0, t = o.t || 0;
  local(c, x, y, 0, s, () => {
    squash(c, o.sq || 0);
    shape(rrect(-170, -26, 340, 34, 10), P.woodD); // base board
    // the shaft
    group([{ p: seg(0, -26, 0, -470), fill: P.greyD, w: 22 }]);
    // the contact bank: ten half rings, back halves first
    const lvlY = (k) => -110 - k * 26, R = 130;
    for (let k = 0; k < 10; k++) { const q = new Path2D(); q.ellipse(0, lvlY(k), R, R * 0.3, 0, PI * 1.05, PI * 1.95); line(q, S.ink * 2.2, INK); line(q, S.ink * 0.9, P.gold); }
    // the wiper arm at its level and position
    const wy = lvlY(lv) , wa = PI * (1.1 + ps / 9 * 0.8); const tip = [Math.cos(wa) * (R - 8), wy + Math.sin(wa) * (R - 8) * 0.3];
    group([{ p: seg(0, wy, tip[0], tip[1]), fill: P.coral, w: 12 }]); shape(ell(tip[0], tip[1], 9, 7), P.ochreL);
    shape(rrect(-20, wy - 12, 40, 24, 6), P.ochre);
    for (let k = 0; k < 10; k++) { const q = new Path2D(); q.ellipse(0, lvlY(k), R, R * 0.3, 0, PI * 0.05, PI * 0.95); line(q, S.ink * 2.2, INK); line(q, S.ink * 0.9, P.gold); }
    // the bank's side frame
    for (const sd of [-1, 1]) shape(rrect(sd * R - 12, -360, 24, 270, 6), P.greyD);
    // the magnet housing on top, with the face; two coils for ears
    for (const sd of [-1, 1]) { shape(rrect(sd * 128 - 32, -600, 64, 100, 16), P.brick); for (let k = 0; k < 4; k++) line(seg(sd * 128 - 30, -584 + k * 22, sd * 128 + 30, -584 + k * 22), S.ink * 0.6, P.brickD); }
    shape(rrect(-110, -650, 220, 200, 40), P.ochre);
    c.save(); c.fillStyle = 'rgba(255,255,255,0.22)'; c.fillRect(-88, -634, 20, 164); c.restore();
    face(c, 0, -570, 0.95, o.f || { eo: 1, sm: 0.7 }, P.ochre, 0, { mY: 66, mWidth: 76, maxH: 30 });
    if (o.arms) { stubArm(c, -150, -380, o.arms[0], o.arms[1], o.arms[4] || 'open', -1, { w: 14, col: P.greyD, gs: 0.7 }); stubArm(c, 150, -380, o.arms[2], o.arms[3], o.arms[5] || 'open', 1, { w: 14, col: P.greyD, gs: 0.7 }); }
    if (o.click > 0 && o.click < 1) { const k = o.click; for (let j = 0; j < 5; j++) { const a = -PI / 2 + (j - 2) * 0.5; line(seg(tip[0] + Math.cos(a) * (14 + k * 20), tip[1] + Math.sin(a) * (14 + k * 20), tip[0] + Math.cos(a) * (30 + k * 40), tip[1] + Math.sin(a) * (30 + k * 40)), S.ink * (1 - k * 0.6), P.ochreL); } }
  });
}
export function stepperTip(o) { const lv = o.level || 0, ps = o.pos || 0; const R = 130, wy = -110 - lv * 26, wa = PI * (1.1 + ps / 9 * 0.8); return [Math.cos(wa) * (R - 8), wy + Math.sin(wa) * (R - 8) * 0.3]; }

// ---------------------------------------------------------------- the patent: a parchment that unrolls, an engraving of the machine, ribbon and seal
// x, y: top roller centre. o: { open 0..1, seal 0..1 (the seal drops and squashes), h, t }
export function patent(c, x, y, s, o = {}) {
  const H = (o.h || 760) * clamp(o.open || 0), Wd = 560;
  local(c, x, y, 0, s, () => {
    if (H > 4) {
      const pg = poly([[-Wd / 2, 0], [Wd / 2, 0], [Wd / 2 + 4, H], [-Wd / 2 - 4, H]], true, 0.4); shape(pg, P.paper);
      c.save(); c.clip(pg);
      const g = c.createLinearGradient(-Wd / 2, 0, Wd / 2, 0); g.addColorStop(0, 'rgba(120,80,40,0.25)'); g.addColorStop(0.12, 'rgba(120,80,40,0)'); g.addColorStop(0.88, 'rgba(120,80,40,0)'); g.addColorStop(1, 'rgba(120,80,40,0.25)'); c.fillStyle = g; c.fillRect(-Wd / 2, 0, Wd, H);
      // double rule border and the text block (grey bars, no words)
      c.strokeStyle = P.woodD; c.lineWidth = 3; c.strokeRect(-Wd / 2 + 24, 24, Wd - 48, (o.h || 760) - 48); c.lineWidth = 1.4; c.strokeRect(-Wd / 2 + 34, 34, Wd - 68, (o.h || 760) - 68);
      for (let r = 0; r < 5; r++) { c.fillStyle = 'rgba(40,24,14,0.4)'; c.fillRect(-Wd / 2 + 60, 236 + r * 26, (Wd - 120) * (r === 4 ? 0.6 : 1), 9); }
      // the engraving: the machine in fine lines
      c.save(); c.translate(-110, 560); c.scale(0.42, 0.42); c.strokeStyle = 'rgba(40,24,14,0.75)'; c.lineWidth = 3.4;
      c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -470); c.stroke(); for (let k = 0; k < 10; k++) { c.beginPath(); c.ellipse(0, -110 - k * 26, 130, 39, 0, 0, TAU); c.stroke(); } c.strokeRect(-86, -600, 172, 150); c.strokeRect(-170, -26, 340, 34); c.restore();
      for (let r = 0; r < 7; r++) { c.fillStyle = 'rgba(40,24,14,0.35)'; c.fillRect(30, 380 + r * 26, 190 * (r % 3 === 2 ? 0.7 : 1), 8); }
      c.restore(); line(pg, S.ink);
      // the bottom roller follows the edge
      shape(rrect(-Wd / 2 - 20, H - 18, Wd + 40, 36, 18), P.paper); line(seg(-Wd / 2 - 10, H, Wd / 2 + 10, H), S.ink * 0.6, P.tan);
    }
    shape(rrect(-Wd / 2 - 30, -22, Wd + 60, 44, 22), P.kraft); shape(ell(-Wd / 2 - 30, 0, 14, 22), P.woodD); shape(ell(Wd / 2 + 30, 0, 14, 22), P.woodD);
    // ribbon and wax seal (lower right of the sheet)
    const sk = o.seal || 0; if (sk > 0 && H > 600) {
      const sy = (o.h || 760) - 150, sx = 170; const drop = 1 - Math.min(1, sk * 1.6); const sq = sk > 0.62 && sk < 0.9 ? Math.sin((sk - 0.62) / 0.28 * PI) * 0.25 : 0;
      local(c, sx, sy - drop * 300, 0, 1 + drop * 0.3, () => {
        for (const sd of [-1, 1]) shape(poly([[sd * 6, 10], [sd * 40, 120], [sd * 22, 108], [sd * 10, 124], [sd * -6, 20]], true, 0.4), P.coral);
        c.save(); c.scale(1 + sq * 0.5, 1 - sq); const pts = []; for (let k = 0; k < 16; k++) { const a = k / 16 * TAU, r = 58 + (k % 2) * 7; pts.push([Math.cos(a) * r, Math.sin(a) * r]); } shape(spline(pts), P.brick); shape(ell(0, 0, 38, 38), P.brickD); line(star(0, 0, 26, 11, 6), S.ink * 0.8, P.coralL); c.restore();
      });
    }
  });
}

// ---------------------------------------------------------------- the switchboard's jacks, lamps and cords (the board itself is painted in sets.js)
export function jack(c, x, y, s = 1, lit = 0, icon = null) {
  local(c, x, y, 0, s, () => {
    shape(ell(0, -40, 13, 13), lit > 0 ? mix(P.tan, '#fff4c8', lit) : P.tan); // the lamp cap above
    if (lit > 0.2) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(0, -40, 2, 0, -40, 50); g.addColorStop(0, `rgba(255,236,170,${0.8 * lit})`); g.addColorStop(1, 'rgba(255,236,170,0)'); c.fillStyle = g; c.beginPath(); c.arc(0, -40, 50, 0, TAU); c.fill(); c.restore(); }
    shape(ell(0, 0, 16, 16), P.gold); shape(ell(0, 0, 7, 7), INK);
    if (icon) { shape(rrect(-26, 22, 52, 34, 6), P.cream); local(c, 0, 50, 0, 0.17, () => (icon === 'top' ? topHat0() : bowler0())); }
  });
}
// a cord from a plug seated in the shelf (a) to the jack it is plugged into (b), sagging; the plug drawn at b (or in hand)
export function cord(c, a, b, slack = 140, col = P.brickD) {
  const d = Math.hypot(b[0] - a[0], b[1] - a[1]); const sag = Math.max(40, slack + d * 0.25);
  const p = new Path2D(); p.moveTo(a[0], a[1]); p.bezierCurveTo(a[0], a[1] + sag, b[0], b[1] + sag, b[0], b[1] + 30);
  c.save(); c.lineCap = 'round'; c.strokeStyle = INK; c.lineWidth = 15; c.stroke(p); c.strokeStyle = col; c.lineWidth = 8; c.stroke(p); c.restore();
  group([[rrect(b[0] - 9, b[1] + 4, 18, 40, 5), P.gold], [rrect(b[0] - 12, b[1] + 30, 24, 26, 6), INK]]);
}

// ---------------------------------------------------------------- the modern phone (the AI receptionist): a slab with a face on its screen and a headset
// x, y: its feet on the counter. o: { ring, t, f, screen ('face' | 'book'), pick 0..1, booked 0..1, arms, sq, step }
export function mobile(c, x, y, s, o = {}) {
  const ring = o.ring || 0, t = o.t || 0;
  local(c, x + Math.sin(t * 90) * ring * 6 * s, y, Math.sin(t * 70) * ring * 0.05, s, () => {
    squash(c, o.sq || 0);
    stubLegs(c, [-50, 50], -60, 0, { w: 16, step: o.step || 0, stride: o.step ? 20 : 0 });
    const bx = -110, by = -470, bw = 220, bh = 420;
    group([[rrect(bx, by, bw, bh, 34), '#22201e']]);
    const scr = rrect(bx + 14, by + 26, bw - 28, bh - 52, 22); shape(scr, o.screen === 'book' ? P.cream : '#f3ead2');
    c.save(); c.clip(scr);
    if (o.screen === 'book') { // a booking card: a little month of slots, one picked, then Booked
      fill(rrect(bx + 14, by + 26, bw - 28, 60, 0), P.teal);
      for (let r = 0; r < 4; r++) for (let q = 0; q < 3; q++) { const sx = bx + 34 + q * 58, sy = by + 108 + r * 50; const picked = r === 2 && q === 1; const k = picked ? clamp(o.pick || 0) : 0; fill(rrect(sx, sy, 46, 36, 8), k > 0 ? mix('#e8dcc0', P.coral, k) : '#e8dcc0'); }
      const bk = clamp(o.booked || 0); if (bk > 0) { c.save(); c.translate(0, by + 340); const sc = 1 + (1 - bk) * 0.6; c.scale(sc, sc); c.globalAlpha = clamp(bk * 1.5); fill(rrect(-84, -30, 168, 58, 14), P.teal); c.fillStyle = P.cream; c.font = '700 44px "Instrument Sans"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('Booked', 0, 0); c.restore(); }
    } else {
      face(c, 0, by + 190, 0.95, o.f || { eo: 1, sm: 0.8 }, '#f3ead2', 0, { mY: 70, mWidth: 70, maxH: 44 });
    }
    c.fillStyle = 'rgba(255,255,255,0.14)'; c.beginPath(); c.moveTo(bx + 30, by + 26); c.lineTo(bx + 80, by + 26); c.lineTo(bx + 14, by + 160); c.lineTo(bx + 14, by + 80); c.fill();
    c.restore();
    // the headset: a band over the top, an earpiece, a little microphone arm
    line(qcurve(bx + 10, by + 40, 0, by - 70, bx + bw - 10, by + 40), S.ink * 1.8, P.greyD);
    shape(ell(bx - 4, by + 60, 18, 26), P.greyD); line(qcurve(bx - 4, by + 80, bx - 20, by + 180, bx + 30, by + 230), S.ink * 1.2, P.greyD); shape(ell(bx + 34, by + 232, 10, 10), INK);
    if (o.arms) { stubArm(c, bx + 4, by + 280, o.arms[0], o.arms[1], o.arms[4] || 'open', -1, { w: 14, col: '#22201e', gs: 0.72 }); stubArm(c, bx + bw - 4, by + 280, o.arms[2], o.arms[3], o.arms[5] || 'open', 1, { w: 14, col: '#22201e', gs: 0.72 }); }
    if (ring > 0.05) for (let k = 0; k < 3; k++) { const rr = 270 + k * 26 + (t * 260 % 26); for (const sd of [-1, 1]) { const q = new Path2D(); q.arc(0, by + 160, rr, sd < 0 ? PI + 0.35 : -0.75, sd < 0 ? PI + 0.75 : -0.35); line(q, S.ink * 1.1); } }
  });
}
// a small pocket phone in someone's hand (the owner's)
export function pocketPhone(c, x, y, a, s, ring = 0, t = 0) { local(c, x + Math.sin(t * 90) * ring * 4, y, a, s, () => { group([[rrect(-26, -48, 52, 96, 10), '#22201e']]); fill(rrect(-20, -40, 40, 78, 6), ring > 0 ? P.coralL : '#c9d8d0'); }); }

// ---------------------------------------------------------------- a thought cloud (bubbles trail from the thinker), contents drawn clipped
export function thought(c, x, y, w, h, u, from, fn) {
  if (u <= 0) return; const k = clamp(u); const e = 1 - Math.pow(1 - k, 3);
  for (let j = 0; j < 3; j++) { const kk = clamp(u * 3 - j * 0.5); if (kk <= 0) continue; const px = lerp(from[0], x, (j + 1) / 4), py = lerp(from[1], y + h / 2, (j + 1) / 4); shape(ell(px, py, 12 + j * 8, 10 + j * 7), WHITE); }
  local(c, x, y, 0, Math.max(0.01, e), () => {
    const pts = []; const n = 14; for (let j = 0; j < n; j++) { const a = j / n * TAU; const bump = j % 2 ? 0.92 : 1.06; pts.push([Math.cos(a) * w / 2 * bump, Math.sin(a) * h / 2 * bump]); }
    const p = spline(pts); shape(p, WHITE); c.save(); c.clip(p); fn(c); c.restore(); line(p, S.ink);
  });
}

// ---------------------------------------------------------------- pictograms (no words): the owner's shop, for "in your business's name"
export function shopIcon(c, x, y, s) {
  local(c, x, y, 0, s, () => {
    shape(rrect(-60, -20, 120, 90, 6), P.cream); shape(rrect(-14, 20, 28, 50, 4), P.teal);
    const aw = poly([[-72, -20], [72, -20], [62, -56], [-62, -56]], true, 0.4); shape(aw, P.coral); c.save(); c.clip(aw); for (let k = -60; k < 70; k += 24) { c.fillStyle = P.cream; c.fillRect(k, -60, 12, 44); } c.restore(); line(aw, S.ink);
    shape(rrect(-50, 4, 26, 24, 3), P.tealL); shape(rrect(24, 4, 26, 24, 3), P.tealL);
  });
}
