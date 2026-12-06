// props.js: the objects that come alive (1930s grammar: everything has a face and bounces on the pulse) and the drawn
// effects. Helpers and effects copied from stories/dollar-shave/video/props.js; every object here is new for this story.
// No logos, no insignia: the only letters drawn here are "Booked" (the booking card).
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

// ---------------------------------------------------------------- the pizza pie with a face (toppings, a slice can be missing)
// x, y: centre of the pie seen from a little above. s: scale. o: { f, gone (slices missing 0..8), sq, steam, t, rot }
export function pizza(c, x, y, s, o = {}) {
  local(c, x, y, o.rot || 0, s, () => {
    squash(c, o.sq || 0); c.save(); c.scale(1, 0.62);
    const gone = o.gone || 0; const R = 150;
    const wedge = (k, r) => { const a0 = -PI / 2 + k * TAU / 8, a1 = a0 + TAU / 8; const p = new Path2D(); p.moveTo(0, 0); p.arc(0, 0, r, a0, a1); p.closePath(); return p; };
    // the crust ring and the cheese, slice by slice (missing slices leave the plate showing)
    for (let k = 0; k < 8; k++) { if (k < gone) continue; group([[wedge(k, R), P.crust]]); }
    for (let k = 0; k < 8; k++) { if (k < gone) continue; const p = wedge(k, R - 20); fill(p, P.mozz); }
    for (let k = 0; k < 8; k++) { if (k < gone) continue; const a = -PI / 2 + (k + 0.5) * TAU / 8; for (const [rr, da] of [[95, 0], [52, 0.2]]) { const q = new Path2D(); q.arc(Math.cos(a + da) * rr, Math.sin(a + da) * rr, rr > 60 ? 18 : 14, 0, TAU); shape(q, P.tomato); }
      const b = new Path2D(); b.ellipse(Math.cos(a - 0.22) * 112, Math.sin(a - 0.22) * 112, 9, 5, a, 0, TAU); fill(b, P.basil); }
    for (let k = 0; k < 8; k++) if (k >= gone) line(seg(0, 0, Math.cos(-PI / 2 + k * TAU / 8) * (R - 4), Math.sin(-PI / 2 + k * TAU / 8) * (R - 4)), S.ink * 0.5, 'rgba(168,102,45,0.6)');
    c.restore();
    if (o.f) face(c, 0, -18, 0.62, o.f, P.mozz, 0, { mY: 54, mWidth: 70, noBrows: true });
    if (o.steam) for (let k = 0; k < 3; k++) { const a = ((o.t || 0) * 0.7 + k / 3) % 1; const q = new Path2D(); const xx = (k - 1) * 46; q.moveTo(xx, -60 - a * 120); q.bezierCurveTo(xx + 20, -80 - a * 120, xx - 20, -110 - a * 120, xx + Math.sin(a * 6) * 10, -130 - a * 120); c.save(); c.globalAlpha = Math.sin(a * PI) * 0.8; line(q, S.ink * 0.9, WHITE); c.restore(); }
  });
}
// one slice held up (point up): x, y is the crust end. o: { bite (0..1 bite taken from the tip) }
export function slice(c, x, y, s, a = 0, o = {}) {
  local(c, x, y, a, s, () => {
    const b = o.bite || 0; const tip = -170 + b * 50;
    const sh = spline([[-60, 0], [-30, -90], [0, tip], [30, -90], [60, 0], [0, 10]], true, 0.6); group([[sh, P.mozz]]);
    shape(rrect(-68, -14, 136, 30, 14), P.crust);
    for (const [px, py, r] of [[-18, -50, 14], [20, -80, 11], [-2, -112, 9]]) { if (py < tip + 10) continue; const q = new Path2D(); q.arc(px, py, r, 0, TAU); shape(q, P.tomato); }
    if (b > 0) { for (let k = 0; k < 3; k++) { const q = new Path2D(); q.arc(-24 + k * 24, tip - 4, 14, 0, PI); fill(q, P.cream); } }
  });
}
// a cheese string from a to b that sags and thins as it stretches
export function cheese(c, ax, ay, bx, by, k = 1) {
  const d = Math.hypot(bx - ax, by - ay); const sag = Math.max(0, 140 - d * 0.25) * k; const p = new Path2D(); p.moveTo(ax, ay); p.quadraticCurveTo((ax + bx) / 2, (ay + by) / 2 + sag, bx, by);
  line(p, S.ink * 2 + Math.max(4, 22 - d * 0.03), INK); line(p, Math.max(4, 22 - d * 0.03), P.mozz);
}

// ---------------------------------------------------------------- the brick oven with a face (it bakes, and in the hook it bakes shops)
// x, y: floor centre. o: { f, door (0..1 open), glow (0..1), sq, t }
export function oven(c, x, y, s, o = {}) {
  local(c, x, y, 0, s, () => {
    squash(c, o.sq || 0); const t = o.t || 0;
    const dome = spline([[-230, 0], [-236, -160], [-190, -300], [-90, -370], [0, -384], [90, -370], [190, -300], [236, -160], [230, 0]]);
    shape(dome, P.brick);
    c.save(); c.clip(dome); for (let r = 0; r < 9; r++) for (let k = 0; k < 9; k++) { const xx = -250 + k * 62 + (r % 2) * 31, yy = -390 + r * 44; c.fillStyle = hash(r * 17 + k) > 0.5 ? 'rgba(255,200,170,0.13)' : 'rgba(60,15,10,0.16)'; c.fillRect(xx + 3, yy + 3, 56, 38); } c.restore();
    line(dome, S.ink);
    shape(rrect(-60, -470, 120, 110, 10), P.brickD); shape(rrect(-74, -490, 148, 28, 8), P.greyD);
    // the mouth: an arched opening with fire inside; the door swings down
    const m = spline([[-110, -10], [-112, -110], [-70, -170], [0, -186], [70, -170], [112, -110], [110, -10]], true, 0.6); shape(m, P.ink);
    const g = o.glow == null ? 0.7 : o.glow; c.save(); c.clip(m);
    for (let k = 0; k < 7; k++) { const fx = -90 + k * 30, fh = 60 + 40 * Math.abs(Math.sin(t * 9 + k * 1.7)); c.fillStyle = k % 2 ? `rgba(246,180,60,${0.9 * g})` : `rgba(226,81,47,${0.9 * g})`; c.beginPath(); c.moveTo(fx - 22, -10); c.quadraticCurveTo(fx - 10, -10 - fh * 0.6, fx, -10 - fh); c.quadraticCurveTo(fx + 10, -10 - fh * 0.6, fx + 22, -10); c.fill(); }
    c.restore();
    const dr = o.door || 0; c.save(); c.translate(0, -10); c.scale(1, Math.cos(dr * PI * 0.5) || 0.001);
    if (dr < 0.98) { shape(spline([[-104, 0], [-106, -100], [-66, -160], [0, -176], [66, -160], [106, -100], [104, 0]], true, 0.5), P.greyD); shape(rrect(-30, -110, 60, 18, 8), P.brass); }
    c.restore();
    face(c, 0, -282, 0.9, o.f || { eo: 1, sm: 0.6 }, P.brick, 0, { mY: 60, mWidth: 74, noMouth: true });
    // cheeks glow when it is hot
    for (const sd of [-1, 1]) { c.save(); c.globalAlpha = 0.35 + 0.3 * g; shape(ell(sd * 120, -232, 26, 16), P.coralL); c.restore(); }
  });
}

// ---------------------------------------------------------------- a little pizza shop (toy size in the hook, small on the map of the finale)
// x, y: floor centre. s: scale. o: { lit (0..1), f (face in the windows), sq, col, hop, awn }
export function shop(c, x, y, s, o = {}) {
  local(c, x, y - (o.hop || 0), 0, s, () => {
    squash(c, o.sq || 0); const col = o.col || P.cream; const lit = o.lit || 0;
    shape(poly([[-90, 0], [-90, -130], [90, -130], [90, 0]], true, 0.5), col);
    shape(poly([[-110, -124], [0, -200], [110, -124]], true, 0.5), P.red);
    shape(rrect(-24, -28, 48, 30, 6), P.basilD); shape(rrect(-14, -230, 28, 50, 4), P.brickD);
    // striped awning
    const aw = poly([[-96, -86], [96, -86], [104, -58], [-104, -58]], true, 0.4); shape(aw, P.cream); c.save(); c.clip(aw); for (let k = -6; k < 7; k += 2) { c.fillStyle = P.tomato; c.fillRect(k * 16, -90, 16, 36); } c.restore(); line(aw, S.ink);
    // windows and door, warm when lit
    const wcol = lit > 0.5 ? P.ochreL : P.skyD;
    for (const sd of [-1, 1]) shape(rrect(sd * 54 - 22, -50, 44, 36, 4), wcol);
    shape(rrect(-20, -52, 40, 52, 4), lit > 0.5 ? P.ochre : P.woodD);
    if (o.f) face(c, 0, -112, 0.34, o.f, col, 0, { noBrows: true, ex: 30, mY: 44 });
    if (lit > 0.5) { c.save(); c.globalCompositeOperation = 'screen'; c.globalAlpha = 0.35 * lit; const g = c.createRadialGradient(0, -30, 10, 0, -30, 160); g.addColorStop(0, 'rgba(255,220,140,1)'); g.addColorStop(1, 'rgba(255,220,140,0)'); c.fillStyle = g; c.fillRect(-170, -190, 340, 260); c.restore(); }
  });
}

// ---------------------------------------------------------------- the jalopy with a face (a rounded little roadster)
// x, y: road contact under the middle. o: { dir, t (wheel spin), f, sq, bounce, puff }
export function jalopy(c, x, y, s, o = {}) {
  local(c, x, y - (o.bounce || 0), o.tilt || 0, s, () => {
    c.scale(o.dir || 1, 1); squash(c, o.sq || 0); const t = o.t || 0;
    for (const wx of [-120, 120]) { shape(ell(wx, -52, 52, 52), INK); shape(ell(wx, -52, 26, 26), P.cream); for (let k = 0; k < 4; k++) { const a = t * 12 + k * PI / 2; line(seg(wx, -52, wx + Math.cos(a) * 24, -52 + Math.sin(a) * 24), S.ink * 0.8); } }
    const body = spline([[-200, -60], [-196, -120], [-120, -140], [-40, -146], [10, -220], [110, -222], [130, -150], [210, -134], [214, -70], [170, -60], [70, -64], [-70, -64]]); shape(body, P.ochre);
    shape(poly([[22, -210], [100, -212], [118, -150], [10, -150]], true, 0.4), P.skyL);
    for (const wx of [-120, 120]) shape(spline([[wx - 70, -60], [wx - 60, -112], [wx, -124], [wx + 60, -112], [wx + 70, -60]], false), P.coral);
    face(c, 160, -110, 0.5, o.f || { eo: 1, sm: 0.8 }, P.ochre, 0, { noBrows: true, mY: 60, ex: 28 });
    shape(rrect(-214, -112, 26, 40, 6), P.brass);
  });
}

// ---------------------------------------------------------------- a wooden signpost (an arrow board on a post); the words are set by the scene
// x, y: foot of the post. w, h: board size. o: { dir (arrow side 1 right, -1 left, 0 plain), sw (swing angle), col }
export function signpost(c, x, y, ht, w, h, o = {}, inner) {
  c.save(); c.translate(x, y);
  group([[poly([[-14, 0], [-12, -ht], [12, -ht], [14, 0]], true, 0.5), P.wood]]);
  c.translate(0, -ht + 20); c.rotate(o.sw || 0);
  const d = o.dir || 0, hw = w / 2, a = h * 0.45;
  const pts = d > 0 ? [[-hw, -h], [hw, -h], [hw + a, -h / 2], [hw, 0], [-hw, 0]] : d < 0 ? [[-hw, -h], [hw, -h], [hw, 0], [-hw, 0], [-hw - a, -h / 2]] : [[-hw, -h], [hw, -h], [hw, 0], [-hw, 0]];
  const b = poly(pts, true, 0.5); shape(b, o.col || P.cream);
  c.save(); c.clip(b); for (let k = 1; k < 4; k++) { c.fillStyle = 'rgba(138,85,48,0.12)'; c.fillRect(-hw - a, -h + k * h / 4 - 2, w + 2 * a, 3); } c.restore();
  for (const [nx, ny] of [[-hw + 16, -h + 16], [hw - 16, -h + 16], [-hw + 16, -16], [hw - 16, -16]]) { const q = new Path2D(); q.arc(nx, ny, 4.5, 0, TAU); fill(q, P.woodD); }
  if (inner) { c.translate(0, -h / 2); inner(c); }
  c.restore();
}

// ---------------------------------------------------------------- trees (apple trees bounce on the pulse; pines sway)
export function appleTree(c, x, y, s, o = {}) {
  local(c, x, y, 0, s, () => {
    squash(c, o.sq || 0); hose(qcurve(0, 0, -8, -60, 4, -120), 30, P.wood);
    const cr = []; for (let k = 0; k < 7; k++) { const a = k / 7 * TAU; cr.push([ell(Math.cos(a) * 64, -190 + Math.sin(a) * 50, 58, 52), k % 2 ? P.basil : P.basilL]); } cr.push([ell(0, -190, 72, 64), P.basil]); group(cr);
    for (let k = 0; k < 7; k++) { const a = k * 2.3 + (o.seed || 0); const q = new Path2D(); q.arc(Math.cos(a) * 60, -186 + Math.sin(a) * 52, 11, 0, TAU); shape(q, P.apple); }
    if (o.f) face(c, 0, -196, 0.42, o.f, P.basil, 0, { noBrows: true, mY: 56 });
  });
}
export function pine(c, x, y, s, a = 0, col = P.pine) {
  local(c, x, y, a, s, () => { hose(seg(0, 0, 0, -50), 18, P.woodD); group([[poly([[-80, -40], [0, -170], [80, -40]], true, 0.6), col], [poly([[-64, -110], [0, -230], [64, -110]], true, 0.6), col], [poly([[-46, -180], [0, -290], [46, -180]], true, 0.6), col]]); });
}

// ---------------------------------------------------------------- the ledger the accountant carries (closed or open, no writing)
export function book(c, x, y, s, a = 0, open = 0) {
  local(c, x, y, a, s, () => {
    if (open < 0.5) { group([[rrect(-70, -50, 140, 100, 8), P.basilD]]); shape(rrect(-62, -42, 14, 84, 3), P.ochre); line(seg(-30, -10, 40, -10), S.ink * 0.6, 'rgba(246,220,138,0.6)'); }
    else { group([[rrect(-140, -50, 280, 100, 8), P.basilD]]); shape(rrect(-132, -44, 128, 88, 4), P.cream); shape(rrect(4, -44, 128, 88, 4), P.cream); for (let r = 0; r < 4; r++) for (const sd of [-1, 1]) line(seg(sd * 16, -26 + r * 18, sd * 116, -26 + r * 18), S.ink * 0.4, P.tan); }
  });
}

// ---------------------------------------------------------------- the steering wheel on the head office roof
export function wheel(c, x, y, s, a = 0) {
  local(c, x, y, 0, s, () => {
    hose(seg(0, 0, 0, 200), 26, P.woodD);
    c.save(); c.rotate(a);
    for (let k = 0; k < 8; k++) { const ang = k * TAU / 8; hose(seg(Math.cos(ang) * 40, Math.sin(ang) * 40, Math.cos(ang) * 150, Math.sin(ang) * 150), 14, P.wood); shape(ell(Math.cos(ang) * 158, Math.sin(ang) * 158, 14, 14), P.wood); }
    const r = new Path2D(); r.arc(0, 0, 112, 0, TAU); line(r, 30 + S.ink * 2); line(r, 30, P.wood); shape(ell(0, 0, 40, 40), P.brass);
    c.restore();
  });
}

// ---------------------------------------------------------------- the AI receptionist: a friendly tin robot with a headset at a small switchboard
// x, y: floor centre (it stands behind the counter). o: { f, arm: [hx, hy, pose], armL, talk, t, sq, glow }
export function robot(c, x, y, s, o = {}) {
  local(c, x, y, 0, s, () => {
    squash(c, o.sq || 0); const t = o.t || 0;
    stubLegs(c, [-40, 40], -120, 0, { w: 20, col: P.tinD, shoe: 0.62 });
    if (o.armL) stubArm(c, -78, -280, o.armL[0], o.armL[1], o.armL[2] || 'open', -1, { w: 18, col: P.tinD, gs: 0.8 });
    const body = rrect(-90, -330, 180, 220, 30); shape(body, P.tin);
    c.save(); c.clip(body); c.fillStyle = 'rgba(255,255,255,0.25)'; c.fillRect(-74, -330, 22, 220); c.fillStyle = 'rgba(0,0,0,0.12)'; c.fillRect(52, -330, 38, 220); c.restore();
    shape(rrect(-56, -290, 112, 70, 10), P.tinD);
    for (let k = 0; k < 4; k++) { const on = hash(Math.floor(t * 6) * 13 + k) > 0.4; shape(ell(-36 + k * 24, -255, 8, 8), on ? (k % 2 ? P.ochre : P.basilL) : P.greyD); }
    for (const v of [-190, -160, -130]) line(seg(-60, v, 60, v), S.ink * 0.5, P.tinD);
    // neck spring and head
    for (let k = 0; k < 3; k++) shape(ell(0, -340 - k * 12, 24, 7), P.tinD);
    const hd = rrect(-100, -540, 200, 170, 60); shape(hd, P.tin);
    c.save(); c.clip(hd); c.fillStyle = 'rgba(255,255,255,0.25)'; c.fillRect(-84, -540, 20, 170); c.restore();
    hose(qcurve(0, -540, 6, -580, 0, -610), 8, P.tinD); const gl = 0.6 + 0.4 * Math.sin(t * 8); shape(ell(0, -616, 16, 16), `rgba(226,81,47,${gl})`);
    face(c, 0, -460, 0.66, o.f || { eo: 1, sm: 0.8 }, P.tin, 0, { noBrows: true, mY: 64, mWidth: 70 });
    // the headset: band over the head, earpiece, mouthpiece on a little boom
    line(qcurve(-104, -470, 0, -580, 104, -470), S.ink * 2.6); line(qcurve(-104, -470, 0, -580, 104, -470), S.ink * 1.2, P.greyD);
    shape(ell(-104, -462, 22, 30), INK); hose(qcurve(-104, -440, -96, -390, -50, -386), 8, INK); shape(ell(-44, -386, 12, 10), INK);
    if (o.arm) stubArm(c, 78, -280, o.arm[0], o.arm[1], o.arm[2] || 'grip', 1, { w: 18, col: P.tinD, gs: 0.8 });
  });
}
// a speech bubble with a drawn script inside (no real words): kind 'latin' | 'arabic' | 'cjk' | 'deva' | 'shop'
export function bubble(c, x, y, s, kind, o = {}) {
  local(c, x, y, 0, s, () => {
    const w = o.w || 230, h = o.h || 120, tail = o.tail || [-0.3, 1];
    const b = rrect(-w / 2, -h / 2, w, h, h * 0.45); shape(poly([[tail[0] * w * 0.5 - 18, h / 2 - 8], [tail[0] * w * 0.5 + 18, h / 2 - 8], [tail[0] * w * 0.5 + tail[1] * 40, h / 2 + 46]], true, 0.4), o.col || WHITE); shape(b, o.col || WHITE);
    const ink = o.ink || INK; const lw = S.ink * 0.9;
    if (kind === 'latin') { for (let r = 0; r < 2; r++) { let xx = -w / 2 + 34; const yy = -14 + r * 34; for (let k = 0; k < 9; k++) { const q = new Path2D(); const ww = 10 + hash(r * 31 + k + (o.seed || 0)) * 10; q.moveTo(xx, yy + 6); q.bezierCurveTo(xx + ww * 0.3, yy - 10, xx + ww * 0.7, yy + 14, xx + ww, yy - 2); line(q, lw, ink); xx += ww + (k % 3 === 2 ? 12 : 3); if (xx > w / 2 - 40) break; } } }
    else if (kind === 'arabic') { for (let r = 0; r < 2; r++) { const yy = -10 + r * 36; const q = new Path2D(); q.moveTo(w / 2 - 34, yy); for (let k = 0; k < 6; k++) { const x0 = w / 2 - 34 - k * 26; q.quadraticCurveTo(x0 - 8, yy + 12, x0 - 14, yy); q.lineTo(x0 - 14, yy - 14 + (k % 2) * 8); q.moveTo(x0 - 14, yy); } line(q, lw, ink); for (let k = 0; k < 3; k++) { const d = new Path2D(); d.arc(w / 2 - 50 - k * 44, yy + (k % 2 ? -18 : 14), 3.5, 0, TAU); fill(d, ink); } } }
    else if (kind === 'cjk') { for (let k = 0; k < 4; k++) { const cx = -w / 2 + 44 + k * 48, cy = 0; const q = new Path2D(); q.moveTo(cx - 14, cy - 12 + (k % 2) * 4); q.lineTo(cx + 14, cy - 12); q.moveTo(cx, cy - 20); q.lineTo(cx - (k % 2 ? 8 : 0), cy + 18); q.moveTo(cx - 14, cy + 4); q.lineTo(cx + 12, cy + 2 + (k % 3) * 4); if (k % 2) { q.moveTo(cx + 6, cy - 4); q.lineTo(cx + 14, cy + 16); } line(q, lw, ink); } }
    else if (kind === 'deva') { for (let r = 0; r < 2; r++) { const yy = -18 + r * 38; line(seg(-w / 2 + 30, yy, w / 2 - 30, yy), lw, ink); for (let k = 0; k < 6; k++) { const xx = -w / 2 + 40 + k * 28; const q = new Path2D(); q.moveTo(xx, yy); q.bezierCurveTo(xx - 10, yy + 10, xx + 12, yy + 14, xx + 2, yy + 22); if (k % 2) { q.moveTo(xx + 10, yy); q.lineTo(xx + 10, yy + 22); } line(q, lw, ink); } } }
    else if (kind === 'shop') { if (o.inner) o.inner(c); }
  });
}
// the booking card on the wall: a week of slots, one picked, "Booked" tag flips onto it. o: { pick (0..1), stamp (0..1), t }
export function booking(c, x, y, s, o = {}) {
  local(c, x, y, o.a || 0, s, () => {
    shape(rrect(-170, -150, 340, 300, 16), P.cream); fill(rrect(-164, -144, 328, 54, 12), P.basil);
    for (let k = 0; k < 2; k++) { const q = new Path2D(); q.arc(-110 + k * 220, -150, 10, 0, TAU); shape(q, P.brass); }
    for (let r = 0; r < 3; r++) for (let k = 0; k < 4; k++) { const sx = -144 + k * 74, sy = -72 + r * 70; const pk = r === 1 && k === 2; shape(rrect(sx, sy, 62, 56, 8), pk && (o.pick || 0) > 0.5 ? P.ochreL : WHITE); }
    const pk = o.pick || 0; if (pk > 0) { const q = new Path2D(); q.arc(-144 + 2 * 74 + 31, -2 + 28, 40 * (0.6 + 0.4 * pk), 0, TAU); line(q, S.ink * 1.3, P.tomato); }
    const st = o.stamp || 0;
    if (st > 0) { c.save(); c.translate(0, 112); c.rotate(-0.06); const k = 1 + (1 - st) * 0.5; c.scale(k, k); c.globalAlpha = clamp(st * 1.5);
      c.fillStyle = P.tomato; c.beginPath(); c.roundRect(-118, -40, 236, 80, 14); c.fill(); c.strokeStyle = INK; c.lineWidth = 5; c.stroke();
      c.fillStyle = WHITE; c.font = '700 60px "Oswald"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('Booked', 0, 2); c.restore(); }
  });
}
// the wall telephone (crank box, earpiece on a cord): the caller side in the Busier beat
export function wallPhone(c, x, y, s, o = {}) {
  local(c, x + Math.sin((o.t || 0) * 90) * (o.ring || 0) * 5, y, 0, s, () => {
    group([[rrect(-70, -120, 140, 240, 14), P.wood]]); shape(ell(-30, -76, 18, 18), P.brass); shape(ell(30, -76, 18, 18), P.brass);
    shape(rrect(-20, -30, 40, 60, 8), INK); hose(qcurve(-20, 40, -50, 70, -20, 100), 10, INK); shape(rrect(70, -40, 20, 60, 6), INK);
    if ((o.ring || 0) > 0.05) for (let k = 0; k < 3; k++) { const rr = 120 + k * 24 + ((o.t || 0) * 240 % 24); for (const sd of [-1, 1]) { const q = new Path2D(); q.arc(0, -70, rr, sd < 0 ? PI + 0.5 : -0.65, sd < 0 ? PI + 0.9 : -0.25); line(q, S.ink * 1.1); } }
  });
}
export function heart(c, x, y, r, col = P.tomato) { shape(spline([[x, y + r], [x - r * 1.1, y - r * 0.1], [x - r * 0.6, y - r * 0.9], [x, y - r * 0.45], [x + r * 0.6, y - r * 0.9], [x + r * 1.1, y - r * 0.1]], true, 0.4), col); }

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
