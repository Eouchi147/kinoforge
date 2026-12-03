// cast.js: the two founders, built as 1930s rubber-hose players. Original designs: generic young men of 2008,
// told apart by build, hair and clothes only (SLIM: tall, lanky, hoodie, mop of hair; BUD: short, round, shirt and
// braces, curls). Pie-cut eyes, white gloves with three back lines, noodle limbs with no elbows.
// A pose is a flat object of numbers (POSE0). solve() places the skeleton, drawBack()/drawFront() ink the cels.
import { S, TAU, clamp, lerp, rot, INK, WHITE, grey, jit, ell, spline, poly, seg, qcurve, group, shape, hose, line, fill, noodle } from './ink.js';

export const POSE0 = {
  x: 0, y: 1070, ts: 1, lean: 0, bend: 0, neck: 1, hx: 0, hy: 0, ht: 0, hs: 1,
  lookX: 0, lookY: 0, cam: 1, eo: 1, pop: 1, lid: 0, pup: 1,
  brL: 0, brR: 0, baL: 0, baR: 0, sm: 0, mo: 0, mw: 1, msk: 0, tongue: 0, teeth: 0,
  lx: 0, ly: 0, lr: 0, lb: 0, lHead: 0, lox: 0, loy: 0,
  rx: 0, ry: 0, rr: 0, rb: 0, rHead: 0, rox: 0, roy: 0,
  la: 0, lf: 0, ra: 0, rf: 0, wink: 0, al: 1,
  bob: 1, spike: 0, tap: 0, stand: 0, earPencil: 0,
  lp: 'open', rp: 'open',
};

export const SLIM = { key: 'slim', hsc: 1.1, T: 250, shW: 132, hipW: 116, waist: 108, neckL: 40, neckW: 30, rx: 82, ry: 108, armL: 285, armW: 32, hand: 1.22, top: grey(0.56), topSh: grey(0.36), eyeY: -2, eyeX: 28, erx: 27, ery: 41, mouthY: 72, browY: -56 };
export const BUD = { key: 'bud', hsc: 1.18, T: 196, shW: 172, hipW: 232, waist: 214, neckL: 0, neckW: 60, rx: 110, ry: 96, armL: 200, armW: 34, hand: 1.16, top: grey(0.9), topSh: grey(0.7), eyeY: 2, eyeX: 27, erx: 26, ery: 36, mouthY: 58, browY: -44 };

// ---------------------------------------------------------------- skeleton
// ph: beat phase 0..1 (0 = on the beat). The body dips and squashes on the beat, the head follows a little late.
export function solve(C, p, ph) {
  const cb = Math.cos(TAU * ph), cb2 = Math.cos(TAU * (ph - 0.16)), b = p.bob;
  const ts = p.ts * (1 - 0.035 * b * cb);
  const P = [p.x, p.y + 5 * b * cb];
  const len = C.T * ts, sn = Math.sin(p.lean), cs = Math.cos(p.lean);
  const N = [P[0] + sn * len, P[1] - cs * len];
  const wx = clamp(1 / Math.sqrt(Math.max(0.2, ts)), 0.78, 1.5);
  const A = [cs, sn];
  const shh = C.shW / 2 * wx;
  const SL = [N[0] - A[0] * shh, N[1] - A[1] * shh + 16], SR = [N[0] + A[0] * shh, N[1] + A[1] * shh + 16];
  const hr = p.lean * 0.55 + p.ht; const hs = p.hs * (1 - 0.025 * b * cb2);
  const nl = C.neckL * p.neck;
  const NT = [N[0] + sn * nl, N[1] - cs * nl];
  const hv = rot(0, -C.ry * C.hsc * 0.8 * hs, hr);
  const H = [NT[0] + hv[0] + p.hx, NT[1] + hv[1] + p.hy + 5 * b * cb2];
  const hl = (ox, oy) => { const v = rot(ox * C.hsc, oy * hs * C.hsc, hr); return [H[0] + v[0], H[1] + v[1]]; };
  const la = hl(p.lox, p.loy), ra = hl(p.rox, p.roy);
  const HL = [lerp(p.lx, la[0], p.lHead), lerp(p.ly, la[1], p.lHead)], HR = [lerp(p.rx, ra[0], p.rHead), lerp(p.ry, ra[1], p.rHead)];
  const M = (u, v) => { const k = 4 * v * (1 - v) * p.bend; return [P[0] + (N[0] - P[0]) * v + A[0] * (u * wx + k), P[1] + (N[1] - P[1]) * v + A[1] * (u * wx + k)]; };
  return { C, p, P, N, A, SL, SR, NT, H, hr, hs, HL, HR, M, wx, ts, cb, cb2, hl, lag: [0, 0] };
}

// ---------------------------------------------------------------- hands: white gloves, three fingers and a thumb
export function glove(x, y, ang, pose, side = 1, sc = 1) {
  const c = S.ctx; c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc * side);
  const it = []; const F = (x0, y0, x1, y1, w = 15) => it.push({ p: seg(x0, y0, x1, y1), fill: WHITE, w });
  it.push({ p: seg(0, -13, 0, 13), fill: WHITE, w: 17 });
  const fan = (a, r0, r1, w) => F(26 + Math.cos(a) * r0, Math.sin(a) * r0, 26 + Math.cos(a) * r1, Math.sin(a) * r1, w);
  if (pose === 'open') { fan(-0.62, 16, 45); fan(0, 18, 50); fan(0.62, 16, 45); F(20, -17, 22, -43, 14); }
  else if (pose === 'flat') { fan(-0.24, 16, 48); fan(0, 18, 52); fan(0.24, 16, 48); F(20, -17, 38, -31, 14); }
  else if (pose === 'grip') { fan(-0.4, 14, 36); fan(0, 16, 39); fan(0.4, 14, 36); F(18, -17, 32, -34, 14); }
  else if (pose === 'point') { F(44, -7, 80, -9, 14); it.push([ell(47, 9, 10, 9), WHITE], [ell(42, 19, 9, 8), WHITE]); F(20, -17, 26, -39, 14); }
  else { it.push([ell(46, -14, 11, 10), WHITE], [ell(51, 0, 11, 10), WHITE], [ell(46, 14, 11, 10), WHITE]); F(20, -17, 40, -22, 13); } // fist
  it.push([ell(26, 0, 25, 23), WHITE]);
  group(it);
  const lw = S.ink * 0.62; line(seg(12, -9, 29, -10), lw); line(seg(11, 0, 30, 0), lw); line(seg(12, 9, 29, 10), lw);
  c.restore();
}

function arm(k, side) { // p.lx, p.ly is the palm; the wrist sits behind it along the hand's angle
  const { C, p } = k; const Sh = side < 0 ? k.SL : k.SR, Hd = side < 0 ? k.HL : k.HR;
  const bend = side < 0 ? p.lb : p.rb; const pose = side < 0 ? p.lp : p.rp; const hr = side < 0 ? p.lr : p.rr; const fa = side < 0 ? p.la : p.ra, fw = side < 0 ? p.lf : p.rf;
  const nd = (x, y) => bend ? noodle(Sh[0], Sh[1], x, y, C.armL * p.al, bend, 150, 0) : noodle(Sh[0], Sh[1], x, y, C.armL * p.al, 1, 150, side, Hd[1] > 1040 || Hd[1] < Sh[1] - 60);
  let a = nd(Hd[0], Hd[1]); let ang = a.ang + hr;
  if (fw > 0) { let d = fa - ang; while (d > Math.PI) d -= TAU; while (d < -Math.PI) d += TAU; ang += d * fw; }
  const pr = 26 * C.hand; const wr = [Hd[0] - Math.cos(ang) * pr, Hd[1] - Math.sin(ang) * pr];
  a = nd(wr[0], wr[1]);
  if (fw <= 0) { ang = a.ang + hr; }
  group([{ p: a.p, fill: C.top, w: C.armW }]);
  glove(wr[0], wr[1], ang, pose, side < 0 ? 1 : -1, C.hand);
  return a;
}
export function drawArms(k) { arm(k, -1); arm(k, 1); }
export function drawArm(k, side) { arm(k, side); }

// ---------------------------------------------------------------- face parts
function eye(cx, cy, rx, ry, p, side, lk, skin) {
  if (side > 0 && p.wink > 0.5) p = { ...p, eo: 0 };
  const c = S.ctx; const pop = p.pop; rx *= pop; ry *= pop; cy -= (pop - 1) * ry * 0.35; cx += side * (pop - 1) * rx * 0.55;
  if (p.eo <= 0.08) { line(qcurve(cx - rx * 0.8, cy + 2, cx, cy + ry * 0.5, cx + rx * 0.8, cy + 2)); return; }
  const E = ell(cx, cy, rx, ry); shape(E, WHITE);
  const prx = 11.5 * p.pup, pry = 17 * p.pup;
  const lkk = pop > 1.2 ? 0.4 : 1; const px = cx + lk[0] * lkk * Math.max(0, rx - prx - 2), py = cy + lk[1] * lkk * Math.max(0, ry - pry - 2) + (1 - clamp(p.eo)) * ry * 0.5;
  c.save(); c.clip(E);
  c.fillStyle = INK; c.beginPath(); c.ellipse(px, py, prx, pry, 0, 0, TAU); c.fill();
  if (p.eo > 0.62) { c.fillStyle = WHITE; c.beginPath(); c.moveTo(px - 1, py + 1); c.arc(px - 1, py + 1, pry * 1.3, -1.25, -0.5); c.closePath(); c.fill(); } // the pie cut
  if (p.eo < 0.97) {
    const ly = cy - ry + 2 * ry * (1 - p.eo), tl = p.lid * 9 * -side;
    c.fillStyle = skin; c.beginPath(); c.moveTo(cx - rx - 6, cy - ry - 8); c.lineTo(cx + rx + 6, cy - ry - 8); c.lineTo(cx + rx + 6, ly - tl); c.lineTo(cx - rx - 6, ly + tl); c.closePath(); c.fill();
    c.strokeStyle = INK; c.lineWidth = S.ink * 0.9; c.beginPath(); c.moveTo(cx - rx - 6, ly + tl); c.lineTo(cx + rx + 6, ly - tl); c.stroke();
  }
  c.restore();
  line(E, S.ink);
}
function brow(cx, cy, ba, side) { // ba > 0: inner end up (worry); ba < 0: inner end down (resolve)
  const ix = cx - side * 17, ox = cx + side * 19;
  line(qcurve(ix, cy - ba * 10, cx, cy - 5 - Math.abs(ba) * 1, ox, cy + ba * 8), S.ink * 1.35);
}
function mouth(x, y, w, p, skin, maxH = 999) {
  const c = S.ctx; const sm = p.sm, op = p.mo; w *= p.mw;
  const L = [x - w / 2, y - sm * w * 0.2 - p.msk * 9], R = [x + w / 2, y - sm * w * 0.2 + p.msk * 9];
  const uy = y + sm * w * 0.34;
  if (op < 0.06) {
    line(qcurve(L[0], L[1], x, uy, R[0], R[1]));
  } else {
    const h = Math.min(maxH, op * w * 0.95); const P = new Path2D();
    P.moveTo(L[0], L[1]); P.quadraticCurveTo(x, uy + (sm > 0 ? 0 : -2), R[0], R[1]); P.quadraticCurveTo(x + w * 0.42, uy + h * 1.15, x, uy + h); P.quadraticCurveTo(x - w * 0.42, uy + h * 1.15, L[0], L[1]); P.closePath();
    c.save(); c.lineJoin = 'round'; c.strokeStyle = INK; c.lineWidth = S.ink * 2; c.stroke(P); c.fillStyle = INK; c.fill(P);
    c.clip(P);
    if (p.teeth > 0) { c.fillStyle = WHITE; c.beginPath(); c.moveTo(L[0] - 4, L[1] - 30); c.lineTo(R[0] + 4, R[1] - 30); c.lineTo(R[0] + 4, R[1] + 4); c.quadraticCurveTo(x, uy + 12 + p.teeth * 6, L[0] - 4, L[1] + 4); c.closePath(); c.fill(); }
    c.fillStyle = grey(0.62); c.beginPath(); c.ellipse(x + 2, uy + h * 1.02, w * 0.3, h * 0.42, 0, 0, TAU); c.fill();
    c.restore();
  }
  if (sm > 0.25) { const k = sm * 9; line(qcurve(L[0] - 3, L[1] - k, L[0] - 9, L[1], L[0] - 2, L[1] + k * 0.8), S.ink * 0.85); line(qcurve(R[0] + 3, R[1] - k, R[0] + 9, R[1], R[0] + 2, R[1] + k * 0.8), S.ink * 0.85); }
  if (p.tongue > 0.5) { shape(ell(R[0] - 6, R[1] + 3, 11, 8, -0.5), grey(0.7)); }
}
function lookDir(k) { // unit-ish vector in head space toward the look target; (0,0) when looking at the lens
  const p = k.p; let dx = p.lookX - k.H[0], dy = p.lookY - k.H[1]; const d = Math.hypot(dx, dy) || 1; const m = Math.min(1, d / 160) * (1 - p.cam);
  const v = rot(dx / d * m, dy / d * m, -k.hr); return v;
}

// ---------------------------------------------------------------- SLIM
function slimHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); const lg = k.lag;
  c.save(); c.translate(k.H[0], k.H[1]); c.rotate(k.hr); c.scale(C.hsc / Math.sqrt(k.hs), C.hsc * k.hs);
  const pts = []; for (let i = 0; i < 18; i++) { const a = i / 18 * TAU, s = Math.sin(a), f = s > 0 ? 1 - 0.2 * s * s : 1 + 0.02 * s; pts.push([C.rx * Math.cos(a) * f, C.ry * s]); }
  if (p.earPencil > 0.5) { // the pencil he will need, parked behind the ear
    c.save(); c.translate(C.rx - 2, -22); c.rotate(-0.42); shape(poly([[-40, -6], [30, -6], [46, 0], [30, 6], [-40, 6]]), grey(0.78)); fill(poly([[36, -4], [46, 0], [36, 4]]), INK); shape(poly([[-48, -6], [-40, -6], [-40, 6], [-48, 6]]), grey(0.35)); c.restore();
  }
  group([[ell(-C.rx + 4, 4, 15, 22), WHITE], [ell(C.rx - 4, 4, 15, 22), WHITE], [spline(pts), WHITE]]);
  line(qcurve(-C.rx - 1, -4, -C.rx + 8, 4, -C.rx - 1, 12), S.ink * 0.7); line(qcurve(C.rx + 1, -4, C.rx - 8, 4, C.rx + 1, 12), S.ink * 0.7);
  // hair: a floppy mop with three tufts that trail behind every move
  const sp = p.spike, tx = lg[0], ty = lg[1];
  const hair = spline([
    [C.rx + 6, -34], [C.rx + 16, -74], [72 + tx * 0.5, -116 - sp * 14 + ty * 0.4], [84 + tx * 1.0 + sp * 16, -150 - sp * 34 + ty], [48 + tx * 0.6, -128 - sp * 8],
    [30 + tx * 1.1, -170 - sp * 44 + ty], [4 + tx * 0.5, -134 - sp * 8], [-34 + tx * 1.2 - sp * 6, -164 - sp * 44 + ty], [-52 + tx * 0.5, -124 - sp * 6],
    [-92 + tx * 1.0 - sp * 16, -132 - sp * 30 + ty], [-C.rx - 14, -80], [-C.rx - 5, -30], [-C.rx + 12, -50], [-48, -66], [-6, -84], [34, -92], [60, -74], [C.rx - 10, -52],
  ]);
  shape(hair, grey(0.13));
  line(qcurve(40 + tx * 0.5, -122, 66, -112, 76, -86), S.ink * 0.8, grey(0.75)); line(qcurve(-50, -108, -30, -118, -12, -112), S.ink * 0.7, grey(0.6));
  const ey = C.eyeY;
  eye(-C.eyeX, ey, C.erx, C.ery, p, -1, lk, WHITE); eye(C.eyeX, ey, C.erx, C.ery, p, 1, lk, WHITE);
  const by = C.browY - (p.pop - 1) * 34;
  brow(-C.eyeX - 3, by - p.brL, p.baL, -1); brow(C.eyeX + 3, by - p.brR, p.baR, 1);
  shape(ell(3 + lk[0] * 5, 44 + lk[1] * 3, 14, 19, 0.12), WHITE); // a long nose
  mouth(2 + lk[0] * 4, C.mouthY + 8 + lk[1] * 2, 62, p, WHITE);
  c.restore();
}
function slimBody(k) {
  const { C, p, M } = k; const lg = k.lag;
  shape(ell(...M(0, 1.03), 78 * k.wx, 34, p.lean), C.topSh); // the hood, bunched behind the neck
  const T = [M(-C.hipW / 2, -0.4), M(-C.hipW / 2, 0.1), M(-C.waist / 2, 0.5), M(-C.shW / 2 - 2, 0.86), M(-C.shW / 2 + 10, 1.0), M(-30, 1.05), M(30, 1.05), M(C.shW / 2 - 10, 1.0), M(C.shW / 2 + 2, 0.86), M(C.waist / 2, 0.5), M(C.hipW / 2, 0.1), M(C.hipW / 2, -0.4)];
  shape(spline(T), C.top);
  // neck, then the collar that swallows its base
  const nb = M(0, 1.0); hose(seg(nb[0], nb[1], lerp(nb[0], k.H[0], 0.8), lerp(nb[1], k.H[1], 0.8)), C.neckW, WHITE);
  const c0 = M(0, 1.0); shape(ell(c0[0], c0[1] + 2, 36 * k.wx, 13, p.lean), C.top);
  const pk = [M(-48, 0.14), M(-40, 0.36), M(0, 0.39), M(40, 0.36), M(48, 0.14)]; line(spline(pk, false), S.ink * 0.85);
  for (const s of [-1, 1]) { // drawstrings swing after the body
    const a = M(s * 15, 0.97), L = 74; const e = [a[0] + lg[0] * 1.3 + s * 3 + p.lean * -30, a[1] + L + Math.min(0, lg[1]) * 0.5];
    hose(qcurve(a[0], a[1], a[0] + lg[0] * 0.3, a[1] + L * 0.6, e[0], e[1]), 5.5, WHITE); shape(ell(e[0], e[1] + 5, 6.5, 9), WHITE);
  }
}
function sneaker(x, y, dir, tap) {
  const c = S.ctx; c.save(); c.translate(x, y); c.scale(dir, 1); c.rotate(-tap);
  group([[spline([[-30, -30], [-4, -38], [30, -30], [70, -16], [92, 0], [90, 12], [-30, 12], [-36, -8]]), grey(0.2)], [ell(74, 0, 22, 15), WHITE]]);
  shape(new Path2D(`M -34 6 L 94 6 L 92 18 L -34 18 Z`), WHITE);
  line(seg(8, -34, 20, -22), S.ink * 0.7, WHITE); line(seg(22, -32, 34, -20), S.ink * 0.7, WHITE);
  c.restore();
}
function slimLegs(k, ph) {
  const { p } = k; const x = p.x; const tapA = p.tap * Math.max(0, Math.cos(TAU * ph)) * 0.3, tapB = p.tap * Math.max(0, Math.cos(TAU * (ph + 0.5))) * 0.3;
  const y0 = 1150, fy = 1640; const fl = x - 70, fr = x + 70;
  const a = qcurve(x - 34, y0, x - 30, 1400, fl + 6, fy - 34), b = qcurve(x + 34, y0, x + 30, 1400, fr - 6, fy - 34);
  group([{ p: a, fill: grey(0.24), w: 30 }, { p: b, fill: grey(0.24), w: 30 }]);
  sneaker(fl, fy, -1, tapA); sneaker(fr, fy, 1, tapB);
}

// ---------------------------------------------------------------- BUD
function budHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); const lg = k.lag;
  c.save(); c.translate(k.H[0], k.H[1]); c.rotate(k.hr); c.scale(C.hsc / Math.sqrt(k.hs), C.hsc * k.hs);
  const pts = []; for (let i = 0; i < 18; i++) { const a = i / 18 * TAU, s = Math.sin(a), f = s > 0 ? 1 + 0.07 * Math.sin(a * 2) * 0 + 0.06 * s : 1 + 0.08 * s; pts.push([C.rx * Math.cos(a) * f, C.ry * s * (s > 0 ? 1 : 0.97)]); }
  group([[ell(-C.rx - 2, 6, 17, 21), WHITE], [ell(C.rx + 2, 6, 17, 21), WHITE], [spline(pts), WHITE]]);
  line(qcurve(-C.rx - 6, -2, -C.rx + 4, 6, -C.rx - 6, 14), S.ink * 0.7); line(qcurve(C.rx + 6, -2, C.rx - 4, 6, C.rx + 6, 14), S.ink * 0.7);
  // hair: a cap of tight curls and one spring curl on top that boings after him
  const sp = p.spike; const top = [], inn = [];
  const n = 7; for (let i = 0; i <= n; i++) { const a = Math.PI + i / n * Math.PI, r = i % 1 ? 0 : 0; top.push([Math.cos(a) * (C.rx + 4), Math.sin(a) * (C.ry + 10) - 6]); if (i < n) { const am = a + Math.PI / n / 2; top.push([Math.cos(am) * (C.rx + 15 + sp * 6), Math.sin(am) * (C.ry + 24 + sp * 10) - 6]); } }
  const m = 6; for (let i = 0; i <= m; i++) { const u = 1 - i / m, x = lerp(-C.rx + 14, C.rx - 14, u); inn.push([x, -52 - Math.sin(u * Math.PI) * 14 + (i % 2 ? -11 : 4)]); }
  shape(spline([...top, ...inn], true), grey(0.13));
  const cx0 = 6, cy0 = -C.ry - 12, ex = cx0 + 16 + lg[0] * 1.4, eyy = cy0 - 44 - sp * 22 + lg[1] * 1.2;
  { const P = new Path2D(); P.moveTo(cx0, cy0 + 6); P.bezierCurveTo(cx0 - 26, cy0 - 26 - sp * 8, ex + 22, eyy - 16, ex + 12, eyy + 10); P.bezierCurveTo(ex + 4, eyy + 26, ex - 16, eyy + 14, ex - 6, eyy + 2); line(P, S.ink * 1.5, grey(0.13)); }
  line(qcurve(40, -96, 64, -88, 78, -68), S.ink * 0.8, grey(0.7));
  const ey = C.eyeY;
  eye(-C.eyeX, ey, C.erx, C.ery, p, -1, lk, WHITE); eye(C.eyeX, ey, C.erx, C.ery, p, 1, lk, WHITE);
  const by = C.browY - (p.pop - 1) * 30;
  brow(-C.eyeX - 3, by - p.brL, p.baL, -1); brow(C.eyeX + 3, by - p.brR, p.baR, 1);
  for (const s of [-1, 1]) for (const [fx, fy] of [[62, 34], [74, 44], [58, 48]]) { const q = new Path2D(); q.arc(s * fx, fy, 2.6, 0, TAU); fill(q, INK); } // freckles
  shape(ell(lk[0] * 5, 38 + lk[1] * 3, 13, 11), WHITE); // a button nose
  mouth(lk[0] * 4, C.mouthY + 6 + lk[1] * 2, 84, p, WHITE, 40);
  c.restore();
}
function budBody(k) {
  const { C, p, M } = k;
  const T = [M(-C.hipW / 2, -0.4), M(-C.hipW / 2 - 4, 0.12), M(-C.waist / 2, 0.52), M(-C.shW / 2 - 4, 0.84), M(-C.shW / 2 + 14, 1.0), M(-34, 1.06), M(34, 1.06), M(C.shW / 2 - 14, 1.0), M(C.shW / 2 + 4, 0.84), M(C.waist / 2, 0.52), M(C.hipW / 2 + 4, 0.12), M(C.hipW / 2, -0.4)];
  const body = spline(T); shape(body, C.top);
  const c = S.ctx; c.save(); c.clip(body);
  for (const s of [-1, 1]) { const a = M(s * 52, 1.08), b = M(s * 66, 0.5), d = M(s * 62, -0.3); hose(spline([a, b, d], false), 17, grey(0.2)); }
  c.restore();
  for (const v of [0.72, 0.5, 0.28]) { const q = M(0, v); const d = new Path2D(); d.arc(q[0], q[1], 4.2, 0, TAU); fill(d, INK); }
  line(seg(...M(0, 0.9), ...M(0, 0.05)), S.ink * 0.55);
  // collar
  for (const s of [-1, 1]) shape(poly([M(s * 40, 1.07), M(s * 2, 0.97), M(s * 34, 0.8)]), WHITE);
}
function roundShoe(x, y, dir, a) {
  const c = S.ctx; c.save(); c.translate(x, y); c.rotate(a); c.scale(dir, 1);
  shape(spline([[-24, -22], [4, -30], [40, -22], [64, -2], [58, 16], [-22, 16], [-30, -4]]), grey(0.16));
  line(qcurve(34, -12, 48, -6, 52, 4), S.ink * 0.8, grey(0.8));
  c.restore();
}
function budLegs(k, ph) {
  const { p } = k; const x = p.x; const sw = Math.sin(TAU * ph) * 0.22 * p.tap;
  const y0 = 1150, L = 400;
  const fl = [x - 52 + Math.sin(sw) * L * 0.5, y0 + L - 4], fr = [x + 52 - Math.sin(-sw) * L * 0.5 * -1, y0 + L - 4];
  const a = noodle(x - 46, y0, fl[0], fl[1], L + 6, -0.3), b = noodle(x + 46, y0, fr[0], fr[1], L + 6, 0.3);
  group([{ p: a.p, fill: grey(0.3), w: 36 }, { p: b.p, fill: grey(0.3), w: 36 }]);
  roundShoe(fl[0] - 4, fl[1] + 18, -1, sw * 0.8); roundShoe(fr[0] + 4, fr[1] + 18, 1, sw * 0.8);
}

// ---------------------------------------------------------------- furniture that travels with the actor
export function chair(x, topY, hw) {
  const ink0 = S.ink; S.ink = ink0 * 0.6; const w = grey(0.44);
  group([{ p: seg(x - hw, 1190, x - hw - 8, 1668), fill: w, w: 19 }, { p: seg(x + hw, 1190, x + hw + 8, 1668), fill: w, w: 19 }]);
  const sp = []; for (const u of [-0.5, 0, 0.5]) sp.push({ p: seg(x + u * hw, 1100, x + u * hw * 1.08, topY + 26), fill: w, w: 12 });
  group([...sp, { p: seg(x - hw, 1100, x - hw - 8, topY + 8), fill: w, w: 20 }, { p: seg(x + hw, 1100, x + hw + 8, topY + 8), fill: w, w: 20 },
    [spline([[x - hw - 24, topY + 2], [x, topY - 14], [x + hw + 24, topY + 2], [x + hw + 20, topY + 40], [x, topY + 26], [x - hw - 20, topY + 40]]), w]]);
  S.ink = ink0;
}

export function drawBack(k, ph) { // everything behind the table: chair, legs, body, head
  const { C } = k;
  const i0 = S.ink;
  if (C.key === 'slim') { chair(k.p.x, 866, 98); slimLegs(k, ph); slimBody(k); S.ink = i0 / C.hsc; slimHead(k); }
  else { chair(k.p.x, 906, 124); budLegs(k, ph); budBody(k); S.ink = i0 / C.hsc; budHead(k); }
  S.ink = i0;
}
export function eyePos(k, side = 0) { return k.hl(side * k.C.eyeX, k.C.eyeY); }
