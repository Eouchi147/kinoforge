// cast.js: the players, 1930s rubber-hose style (rig copied from stories/dollar-shave/video/cast.js). Generic cartoon
// figures, no likeness of anyone: THE STAR (a hockey player of the period, no crest, no number) and THE OFFICER (a city
// policeman, no badge), plus the small players (steel workers, counter operators, fans, a shop owner).
// A pose is a flat object of numbers (POSE0). Local space: the feet stand on y = 0, up is negative. drawActor() places it.
import { S, TAU, clamp, lerp, rot, INK, WHITE, P, jit, ell, spline, poly, rrect, seg, qcurve, group, shape, hose, line, fill, noodle, hash } from './ink.js';

export const POSE0 = {
  x: 0, y: -560, ts: 1, lean: 0, bend: 0, neck: 1, hx: 0, hy: 0, ht: 0, hs: 1,
  lookX: 0, lookY: 0, cam: 1, eo: 1, pop: 1, lid: 0, pup: 1, X: 0,
  brL: 0, brR: 0, baL: 0, baR: 0, sm: 0.4, mo: 0, mw: 1, msk: 0, tongue: 0, teeth: 0,
  lx: -150, ly: -330, lr: 0, lb: 0, lHead: 0, lox: 0, loy: 0,
  rx: 150, ry: -330, rr: 0, rb: 0, rHead: 0, rox: 0, roy: 0,
  la: 0, lf: 0, ra: 0, rf: 0, wink: 0, al: 1,
  bob: 1, hat: 1, hatHand: 0, mega: 0, talk: 0,
  flx: -70, fly: 0, frx: 70, fry: 0, fla: 0, fra: 0, kneeL: 0, kneeR: 0,
  lp: 'open', rp: 'open',
};

// ---------------------------------------------------------------- skeleton
// ph: beat phase 0..1 (0 = on the pulse). The body dips and squashes on the pulse, the head follows a little late.
export function solve(C, p, ph) {
  const cb = Math.cos(TAU * ph), cb2 = Math.cos(TAU * (ph - 0.16)), b = p.bob;
  const ts = p.ts * (1 - 0.04 * b * cb);
  const Pv = [p.x, p.y + 7 * b * cb];
  const len = C.T * ts, sn = Math.sin(p.lean), cs = Math.cos(p.lean);
  const N = [Pv[0] + sn * len, Pv[1] - cs * len];
  const wx = clamp(1 / Math.sqrt(Math.max(0.2, ts)), 0.78, 1.5);
  const A = [cs, sn];
  const shh = C.shW / 2 * wx;
  const SL = [N[0] - A[0] * shh, N[1] - A[1] * shh + 16], SR = [N[0] + A[0] * shh, N[1] + A[1] * shh + 16];
  const hr = p.lean * 0.55 + p.ht; const hs = p.hs * (1 - 0.03 * b * cb2);
  const nl = C.neckL * p.neck;
  const NT = [N[0] + sn * nl, N[1] - cs * nl];
  const hv = rot(0, -C.ry * C.hsc * 0.8 * hs, hr);
  const H = [NT[0] + hv[0] + p.hx, NT[1] + hv[1] + p.hy + 6 * b * cb2];
  const hl = (ox, oy) => { const v = rot(ox * C.hsc, oy * hs * C.hsc, hr); return [H[0] + v[0], H[1] + v[1]]; };
  const la = hl(p.lox, p.loy), ra = hl(p.rox, p.roy);
  const HL = [lerp(p.lx, la[0], p.lHead), lerp(p.ly, la[1], p.lHead)], HR = [lerp(p.rx, ra[0], p.rHead), lerp(p.ry, ra[1], p.rHead)];
  const M = (u, v) => { const k = 4 * v * (1 - v) * p.bend; return [Pv[0] + (N[0] - Pv[0]) * v + A[0] * (u * wx + k), Pv[1] + (N[1] - Pv[1]) * v + A[1] * (u * wx + k)]; };
  return { C, p, P: Pv, N, A, SL, SR, NT, H, hr, hs, HL, HR, M, wx, ts, cb, cb2, hl, lag: [0, 0] };
}

// ---------------------------------------------------------------- hands: white gloves, three fingers and a thumb
export function glove(x, y, ang, pose, side = 1, sc = 1) {
  const c = S.ctx; c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc * side);
  const it = []; const F = (x0, y0, x1, y1, w = 15) => it.push({ p: seg(x0, y0, x1, y1), fill: WHITE, w });
  it.push({ p: seg(0, -14, 0, 14), fill: WHITE, w: 18 });
  const fan = (a, r0, r1, w) => F(26 + Math.cos(a) * r0, Math.sin(a) * r0, 26 + Math.cos(a) * r1, Math.sin(a) * r1, w);
  if (pose === 'open') { fan(-0.62, 16, 45); fan(0, 18, 50); fan(0.62, 16, 45); F(20, -17, 22, -43, 14); }
  else if (pose === 'flat') { fan(-0.24, 16, 48); fan(0, 18, 52); fan(0.24, 16, 48); F(20, -17, 38, -31, 14); }
  else if (pose === 'grip') { fan(-0.4, 14, 36); fan(0, 16, 39); fan(0.4, 14, 36); F(18, -17, 32, -34, 14); }
  else if (pose === 'point') { F(44, -7, 80, -9, 14); it.push([ell(47, 9, 10, 9), WHITE], [ell(42, 19, 9, 8), WHITE]); F(20, -17, 26, -39, 14); }
  else if (pose === 'thumb') { it.push([ell(46, -10, 11, 10), WHITE], [ell(50, 4, 11, 10), WHITE], [ell(45, 17, 10, 9), WHITE]); F(24, -14, 30, -48, 14); }
  else { it.push([ell(46, -14, 11, 10), WHITE], [ell(51, 0, 11, 10), WHITE], [ell(46, 14, 11, 10), WHITE]); F(20, -17, 40, -22, 13); } // fist
  it.push([ell(26, 0, 25, 23), WHITE]);
  // the flared cuff
  it.push([poly([[-4, -22], [8, -18], [8, 18], [-4, 22]]), WHITE]);
  group(it);
  const lw = S.ink * 0.62; line(seg(14, -9, 30, -10), lw); line(seg(13, 0, 31, 0), lw); line(seg(14, 9, 30, 10), lw);
  c.restore();
}

function arm(k, side) {
  const { C, p } = k; const Sh = side < 0 ? k.SL : k.SR, Hd = side < 0 ? k.HL : k.HR;
  const pose = side < 0 ? p.lp : p.rp; const hr = side < 0 ? p.lr : p.rr; const fa = side < 0 ? p.la : p.ra, fw = side < 0 ? p.lf : p.rf;
  let bend = side < 0 ? p.lb : p.rb;
  if (!bend) { // bow away from the body
    const mx = (Sh[0] + Hd[0]) / 2, dx = Hd[0] - Sh[0], dy = Hd[1] - Sh[1], d = Math.hypot(dx, dy) || 1;
    const nx = -dy / d; bend = ((mx + nx * 40) - k.N[0]) * side > ((mx - nx * 40) - k.N[0]) * side ? 1 : -1;
  }
  const nd = (x, y) => noodle(Sh[0], Sh[1], x, y, C.armL * p.al, bend, 150, 0);
  let a = nd(Hd[0], Hd[1]); let ang = a.ang + hr;
  if (fw > 0) { let d = fa - ang; while (d > Math.PI) d -= TAU; while (d < -Math.PI) d += TAU; ang += d * fw; }
  const pr = 26 * C.hand; const wr = [Hd[0] - Math.cos(ang) * pr, Hd[1] - Math.sin(ang) * pr];
  a = nd(wr[0], wr[1]);
  if (fw <= 0) ang = a.ang + hr;
  group([{ p: a.p, fill: C.top, w: C.armW }]);
  glove(wr[0], wr[1], ang, pose, side < 0 ? 1 : -1, C.hand);
  return { wr, ang };
}

// ---------------------------------------------------------------- face parts (shared with the living props)
export function eye(cx, cy, rx, ry, p, side, lk, skin) {
  if (side > 0 && p.wink > 0.5) p = { ...p, eo: 0 };
  const c = S.ctx; const pop = p.pop || 1; rx *= pop; ry *= pop; cy -= (pop - 1) * ry * 0.35; cx += side * (pop - 1) * rx * 0.55;
  if (p.X > 0.5) { const E = ell(cx, cy, rx, ry); shape(E, WHITE); line(seg(cx - rx * 0.5, cy - ry * 0.45, cx + rx * 0.5, cy + ry * 0.45), S.ink * 1.1); line(seg(cx + rx * 0.5, cy - ry * 0.45, cx - rx * 0.5, cy + ry * 0.45), S.ink * 1.1); return; }
  if (p.eo <= 0.08) { line(qcurve(cx - rx * 0.8, cy + 2, cx, cy + ry * 0.5, cx + rx * 0.8, cy + 2)); return; }
  const E = ell(cx, cy, rx, ry); shape(E, WHITE);
  const pp = p.pup == null ? 1 : p.pup; const prx = 11.5 * pp, pry = 17 * pp;
  const lkk = pop > 1.2 ? 0.4 : 1; const px = cx + lk[0] * lkk * Math.max(0, rx - prx - 2), py = cy + lk[1] * lkk * Math.max(0, ry - pry - 2) + (1 - clamp(p.eo)) * ry * 0.5;
  c.save(); c.clip(E);
  c.fillStyle = INK; c.beginPath(); c.ellipse(px, py, prx, pry, 0, 0, TAU); c.fill();
  if (p.eo > 0.62) { c.fillStyle = WHITE; c.beginPath(); c.moveTo(px - 1, py + 1); c.arc(px - 1, py + 1, pry * 1.3, -1.25, -0.5); c.closePath(); c.fill(); } // the pie cut
  if (p.eo < 0.97) {
    const ly = cy - ry + 2 * ry * (1 - p.eo), tl = (p.lid || 0) * 9 * -side;
    c.fillStyle = skin; c.beginPath(); c.moveTo(cx - rx - 6, cy - ry - 8); c.lineTo(cx + rx + 6, cy - ry - 8); c.lineTo(cx + rx + 6, ly - tl); c.lineTo(cx - rx - 6, ly + tl); c.closePath(); c.fill();
    c.strokeStyle = INK; c.lineWidth = S.ink * 0.9; c.beginPath(); c.moveTo(cx - rx - 6, ly + tl); c.lineTo(cx + rx + 6, ly - tl); c.stroke();
  }
  c.restore();
  line(E, S.ink);
}
export function brow(cx, cy, ba, side) { // ba > 0: inner end up (worry); ba < 0: inner end down (resolve)
  const ix = cx - side * 17, ox = cx + side * 19;
  line(qcurve(ix, cy - ba * 10, cx, cy - 5 - Math.abs(ba) * 1, ox, cy + ba * 8), S.ink * 1.35);
}
export function mouth(x, y, w, p, skin, maxH = 999) {
  const c = S.ctx; const sm = p.sm || 0, op = p.mo || 0; w *= p.mw == null ? 1 : p.mw; const msk = p.msk || 0;
  const L = [x - w / 2, y - sm * w * 0.2 - msk * 9], R = [x + w / 2, y - sm * w * 0.2 + msk * 9];
  const uy = y + sm * w * 0.34;
  if (op < 0.06) {
    line(qcurve(L[0], L[1], x, uy, R[0], R[1]));
  } else {
    const h = Math.min(maxH, op * w * 0.95); const Pp = new Path2D();
    Pp.moveTo(L[0], L[1]); Pp.quadraticCurveTo(x, uy + (sm > 0 ? 0 : -2), R[0], R[1]); Pp.quadraticCurveTo(x + w * 0.42, uy + h * 1.15, x, uy + h); Pp.quadraticCurveTo(x - w * 0.42, uy + h * 1.15, L[0], L[1]); Pp.closePath();
    c.save(); c.lineJoin = 'round'; c.strokeStyle = INK; c.lineWidth = S.ink * 2; c.stroke(Pp); c.fillStyle = INK; c.fill(Pp);
    c.clip(Pp);
    if (p.teeth > 0) { c.fillStyle = WHITE; c.beginPath(); c.moveTo(L[0] - 4, L[1] - 30); c.lineTo(R[0] + 4, R[1] - 30); c.lineTo(R[0] + 4, R[1] + 4); c.quadraticCurveTo(x, uy + 12 + p.teeth * 6, L[0] - 4, L[1] + 4); c.closePath(); c.fill(); }
    c.fillStyle = P.coral; c.beginPath(); c.ellipse(x + 2, uy + h * 1.02, w * 0.3, h * 0.42, 0, 0, TAU); c.fill();
    c.restore();
  }
  if (sm > 0.25) { const k = sm * 9; line(qcurve(L[0] - 3, L[1] - k, L[0] - 9, L[1], L[0] - 2, L[1] + k * 0.8), S.ink * 0.85); line(qcurve(R[0] + 3, R[1] - k, R[0] + 9, R[1], R[0] + 2, R[1] + k * 0.8), S.ink * 0.85); }
  if (p.tongue > 0.5) shape(ell(R[0] - 6, R[1] + 3, 11, 8, -0.5), P.coral);
}
// a whole face for any object: f = { eo, pop, lk:[x,y] (-1..1), sm, mo, mw, msk, teeth, brL, brR, baL, baR, X, wink, lid }
export function face(c, x, y, s, f, skin = WHITE, rotA = 0, opts = {}) {
  c.save(); c.translate(x, y); c.rotate(rotA); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  const lk = f.lk || [0, 0]; const ex = opts.ex || 30, mY = opts.mY || 62, mw = opts.mWidth || 62;
  eye(-ex, 0, opts.erx || 25, opts.ery || 37, f, -1, lk, skin); eye(ex, 0, opts.erx || 25, opts.ery || 37, f, 1, lk, skin);
  if (!opts.noBrows) { const by = -54 - ((f.pop || 1) - 1) * 30; brow(-ex - 3, by - (f.brL || 0), f.baL || 0, -1); brow(ex + 3, by - (f.brR || 0), f.baR || 0, 1); }
  if (!opts.noMouth) mouth(lk[0] * 4, mY, mw, f, skin, opts.maxH || 46);
  S.ink = ink0; c.restore();
}
function lookDir(k) { // unit-ish vector in head space toward the look target; (0,0) when looking at the lens
  const p = k.p; const dx = p.lookX - k.H[0], dy = p.lookY - k.H[1]; const d = Math.hypot(dx, dy) || 1; const m = Math.min(1, d / 160) * (1 - p.cam);
  return rot(dx / d * m, dy / d * m, -k.hr);
}

// ---------------------------------------------------------------- hats (also drawn alone when one flies or hangs on a peg)
// the officer's peaked cap: a generic dark crown, a pale band and a shiny visor. No badge, no insignia.
export function peakCap(c, x, y, a = 0, s = 1) {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  group([[spline([[-104, -10], [-118, -70], [-60, -104], [40, -108], [116, -80], [104, -12], [0, -2]]), P.tealD], [poly([[-94, -30], [94, -30], [96, 2], [-96, 2]], true, 0.4), P.tan], [spline([[-40, 0], [60, -4], [130, 14], [116, 30], [40, 24], [-30, 14]]), INK]]);
  line(qcurve(-70, -82, -10, -98, 60, -92), S.ink * 0.8, P.greyD);
  line(qcurve(44, 8, 84, 10, 112, 20), S.ink * 0.7, P.grey);
  S.ink = ink0; c.restore();
}
// a folded paper counter cap (the operators)
export function paperCap(c, x, y, a = 0, s = 1) {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  group([[poly([[-80, 0], [-60, -60], [60, -60], [80, 0]], true, 0.6), WHITE]]); line(seg(-74, -18, 74, -18), S.ink * 0.8);
  S.ink = ink0; c.restore();
}
// a steel worker's hard hat (brim and ridge, plain)
export function hardHat(c, x, y, a = 0, s = 1, col = P.tan) {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  group([[ell(0, 0, 96, 16), col], [spline([[-72, 2], [-66, -56], [0, -84], [66, -56], [72, 2]]), col]]);
  line(qcurve(0, -82, 4, -40, 0, -2), S.ink * 0.9); line(qcurve(-40, -66, -20, -78, 6, -80), S.ink * 0.7, WHITE);
  S.ink = ink0; c.restore();
}

// ---------------------------------------------------------------- the players
// THE STAR: a generic hockey player of the period (crew cut, striped sweater with no crest or number, skates).
export const STAR = { key: 'star', hsc: 1.06, T: 236, shW: 176, hipW: 140, waist: 134, neckL: 22, neckW: 34, rx: 88, ry: 98, armL: 280, armW: 36, hand: 1.2, legW: 36,
  top: P.tealD, topSh: INK, leg: P.tealD, eyeX: 29, eyeY: -2, erx: 26, ery: 38, mouthY: 62, browY: -54, skates: 1 };
// THE OFFICER: a generic city policeman of the period (peaked cap, double-breasted tunic, belt; no badge).
export const OFFICER = { key: 'officer', hsc: 1.08, T: 250, shW: 168, hipW: 140, waist: 128, neckL: 26, neckW: 34, rx: 86, ry: 104, armL: 290, armW: 32, hand: 1.18, legW: 34,
  top: P.brick, topSh: INK, leg: P.tealD, eyeX: 29, eyeY: -2, erx: 26, ery: 39, mouthY: 64, browY: -56 };

function headBase(k, jaw) {
  const { C } = k; const pts = []; for (let i = 0; i < 18; i++) { const a = i / 18 * TAU, s = Math.sin(a), f = s > 0 ? 1 + jaw * s * s : 1 + 0.02 * s; pts.push([C.rx * Math.cos(a) * f, C.ry * s]); }
  group([[ell(-C.rx + 3, 6, 15, 22), WHITE], [ell(C.rx - 3, 6, 15, 22), WHITE], [spline(pts), WHITE]]);
  line(qcurve(-C.rx - 1, -2, -C.rx + 8, 6, -C.rx - 1, 14), S.ink * 0.7); line(qcurve(C.rx + 1, -2, C.rx - 8, 6, C.rx + 1, 14), S.ink * 0.7);
}
function features(k, lk, noseW) {
  const { C, p } = k; const ey = C.eyeY;
  eye(-C.eyeX, ey, C.erx, C.ery, p, -1, lk, WHITE); eye(C.eyeX, ey, C.erx, C.ery, p, 1, lk, WHITE);
  const by = C.browY - (p.pop - 1) * 34;
  brow(-C.eyeX - 3, by - p.brL, p.baL, -1); brow(C.eyeX + 3, by - p.brR, p.baR, 1);
  shape(ell(2 + lk[0] * 6, 36 + lk[1] * 3, noseW, 13), WHITE);
  mouth(2 + lk[0] * 4, C.mouthY + 8 + lk[1] * 2, 66 + p.talk * 6, p, WHITE);
}
function starHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); const lg = k.lag;
  c.save(); c.translate(k.H[0], k.H[1]); c.rotate(k.hr); c.scale(C.hsc / Math.sqrt(k.hs), C.hsc * k.hs);
  headBase(k, 0.08);
  // a flat-top crew cut, bristling a little after every jolt
  const br = lg[1] * 0.2; shape(spline([[C.rx - 2, -36], [C.rx + 2, -84 + br], [40, -112 + br], [-40, -112 + br], [-C.rx - 2, -84 + br], [-C.rx + 2, -36], [-C.rx + 18, -60], [0, -70], [C.rx - 18, -60]]), INK);
  for (let j = -3; j <= 3; j++) line(seg(j * 22, -108 + br, j * 22 + lg[0] * 0.1, -122 + br * 1.4), S.ink * 0.8);
  features(k, lk, 16);
  // the gap tooth grin of a hockey player when he smiles wide
  if (p.teeth > 0.5 && p.mo > 0.2) fill(rrect(-4, C.mouthY + 8 + p.sm * 22, 12, 16, 3), INK);
  c.restore();
}
function officerHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); const lg = k.lag;
  c.save(); c.translate(k.H[0], k.H[1]); c.rotate(k.hr); c.scale(C.hsc / Math.sqrt(k.hs), C.hsc * k.hs);
  headBase(k, 0.16);
  shape(spline([[C.rx, -30], [C.rx - 4, -66], [0, -84], [-C.rx + 4, -66], [-C.rx, -30], [-C.rx + 16, -52], [0, -58], [C.rx - 16, -52]]), INK);
  features(k, lk, 18);
  line(qcurve(-22, C.mouthY + 52, 2, C.mouthY + 60, 26, C.mouthY + 52), S.ink * 0.7); // a cleft chin
  if (p.hat > 0.5) peakCap(c, lg[0] * 0.15, -70, -0.04 + lg[0] * 0.002, 0.9);
  c.restore();
}
function starBody(k) {
  const { C, M } = k; const c = S.ctx;
  const nb = M(0, 0.98); hose(seg(nb[0], nb[1], lerp(nb[0], k.H[0], 0.8), lerp(nb[1], k.H[1], 0.8)), C.neckW, WHITE);
  const T = [M(-C.hipW / 2 - 6, -0.3), M(-C.hipW / 2 - 4, 0.1), M(-C.waist / 2, 0.48), M(-C.shW / 2 - 4, 0.86), M(-C.shW / 2 + 16, 1.02), M(-26, 1.05), M(26, 1.05), M(C.shW / 2 - 16, 1.02), M(C.shW / 2 + 4, 0.86), M(C.waist / 2, 0.48), M(C.hipW / 2 + 4, 0.1), M(C.hipW / 2 + 6, -0.3)];
  const body = spline(T); shape(body, C.top);
  c.save(); c.clip(body); for (const [v, w] of [[0.02, 30], [0.14, 12]]) { const a = M(-200, v), b = M(200, v); hose(seg(a[0], a[1], b[0], b[1]), w, WHITE); } c.restore(); line(body, S.ink);
  // laced V collar
  shape(poly([M(-26, 1.05), M(26, 1.05), M(0, 0.78)], true, 0.5), WHITE); for (const v of [0.86, 0.94]) line(seg(...M(-8, v), ...M(8, v + 0.03)), S.ink * 0.7);
  // padded hockey pants
  shape(spline([M(-C.hipW / 2 - 10, -0.12), M(C.hipW / 2 + 10, -0.12), M(C.hipW / 2 + 22, -0.5), M(8, -0.46), M(-8, -0.46), M(-C.hipW / 2 - 22, -0.5)]), INK);
}
function officerBody(k) {
  const { C, M } = k; const c = S.ctx;
  const nb = M(0, 0.98); hose(seg(nb[0], nb[1], lerp(nb[0], k.H[0], 0.8), lerp(nb[1], k.H[1], 0.8)), C.neckW, WHITE);
  const T = [M(-C.hipW / 2 - 8, -0.36), M(-C.hipW / 2 - 4, 0.1), M(-C.waist / 2, 0.48), M(-C.shW / 2 - 2, 0.86), M(-C.shW / 2 + 12, 1.0), M(-24, 1.04), M(24, 1.04), M(C.shW / 2 - 12, 1.0), M(C.shW / 2 + 2, 0.86), M(C.waist / 2, 0.48), M(C.hipW / 2 + 4, 0.1), M(C.hipW / 2 + 8, -0.36)];
  shape(spline(T), C.top);
  shape(poly([M(-24, 1.04), M(24, 1.04), M(16, 0.9), M(-16, 0.9)], true, 0.5), WHITE); // shirt collar
  shape(poly([M(-8, 0.98), M(8, 0.98), M(4, 0.74), M(-4, 0.74)], true, 0.5), INK); // tie
  for (const sd of [-1, 1]) for (const v of [0.78, 0.6, 0.42, 0.24]) { const q = M(sd * 34, v); shape(ell(q[0], q[1], 8, 8), P.tan); }
  const b0 = M(-C.waist / 2 - 6, 0.1), b1 = M(C.waist / 2 + 6, 0.1); hose(seg(b0[0], b0[1], b1[0], b1[1]), 26, INK); shape(rrect(...M(-16, 0.16), 32, 24, 4), P.tan);
  line(qcurve(...M(-C.shW / 2 + 16, 0.98), ...M(10, 0.6), ...M(C.waist / 2 - 4, 0.12)), S.ink * 2.2, INK); // the cross strap
}

// ---------------------------------------------------------------- legs and shoes (skates for the star)
export function shoe(x, y, dir, a, col = INK, sc = 1) {
  const c = S.ctx; c.save(); c.translate(x, y); c.rotate(a); c.scale(dir * sc, sc);
  shape(spline([[-30, -26], [6, -34], [46, -26], [76, -4], [70, 18], [-28, 18], [-36, -4]]), col);
  line(qcurve(40, -16, 56, -8, 62, 4), S.ink * 0.8, col === INK ? P.greyD : P.cream);
  c.restore();
}
function legs(k) {
  const { C, p } = k; const ph0 = k.P;
  const hipY = ph0[1] + 64; const fl = [p.flx, p.fly], fr = [p.frx, p.fry];
  const hl = [ph0[0] - C.hipW * 0.26, hipY], hr = [ph0[0] + C.hipW * 0.26, hipY];
  const fL = [fl[0] + 8, fl[1] - 26], fR = [fr[0] - 8, fr[1] - 26];
  const Ll = Math.hypot(fL[0] - hl[0], fL[1] - hl[1]) * (1.015 + p.kneeL * 0.3), Lr = Math.hypot(fR[0] - hr[0], fR[1] - hr[1]) * (1.015 + p.kneeR * 0.3);
  const a = noodle(hl[0], hl[1], fL[0], fL[1], Math.max(Ll, 470), 1, 150), b = noodle(hr[0], hr[1], fR[0], fR[1], Math.max(Lr, 470), -1, 150);
  group([{ p: a.p, fill: C.leg, w: C.legW }, { p: b.p, fill: C.leg, w: C.legW }]);
  if (C.skates) { for (const [f, d, an] of [[fl, -1, p.fla], [fr, 1, p.fra]]) skate(f[0], f[1] - 16, d, an); }
  else { shoe(fl[0], fl[1] - 16, -1, p.fla); shoe(fr[0], fr[1] - 16, 1, p.fra); }
}

export function skate(x, y, dir, a) { // a laced boot on a long steel blade
  const c = S.ctx; c.save(); c.translate(x, y); c.rotate(a); c.scale(dir, 1);
  shape(spline([[-26, -60], [24, -64], [34, -20], [70, -6], [66, 14], [-30, 14], [-34, -20]]), INK);
  for (let j = 0; j < 3; j++) line(seg(-10, -50 + j * 14, 16, -50 + j * 14), S.ink * 0.6, WHITE);
  group([[rrect(-44, 22, 128, 10, 5), P.tan]]); line(seg(-20, 14, -20, 22), S.ink); line(seg(50, 14, 50, 22), S.ink);
  c.restore();
}

// ---------------------------------------------------------------- one actor, placed in the world
// x, y: feet on the floor (world). s: scale. Returns the solved rig plus world points (head, wrists and hand angles).
export function drawActor(c, C, p, ph, x, y, s, lag = [0, 0]) {
  const k = solve(C, p, ph); k.lag = lag;
  c.save(); c.translate(x, y); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  legs(k);
  if (C.key === 'officer') officerBody(k); else starBody(k);
  const back = p.rx < k.N[0] - 40 && p.lx < k.N[0] - 40 ? 1 : 0; // both hands far left: draw the right arm behind the head
  let rw = null;
  if (back) rw = arm(k, 1);
  S.ink = ink0 / s / C.hsc;
  if (C.key === 'officer') officerHead(k); else starHead(k);
  S.ink = ink0 / s;
  const lw = arm(k, -1); if (!back) rw = arm(k, 1);
  S.ink = ink0; c.restore();
  const W = (q) => [x + q[0] * s, y + q[1] * s];
  return { k, head: W(k.H), hand: W(k.HR), handL: W(k.HL), top: W(k.hl(0, -100)), wr: W(rw.wr), ar: rw.ang, wl: W(lw.wr), al: lw.ang };
}

// ---------------------------------------------------------------- the small players: workers, operators, fans
// kind: 'worker' (hard hat, work coat, lunch pail), 'operator' (paper cap, white apron), 'fan' (hat and coat, seeded),
// 'owner' (shirt sleeves and apron, bare head). Seeded variety by n.
const COATS = [P.wood, P.greyD, P.kraftD, P.brick, P.steel, P.woodD, P.coral, P.tealL];
const FANHATS = ['fedora', 'cap', 'cloche', 'fedora', 'none', 'cap'];
// x, y: feet (world). s: scale. n: who (seed). w: walk phase (radians). o: { kind, joy, look, wave, jump, dir, mo, sit, pail, cup, arms: [a, b] }
export function walker(c, x, y, s, n, w, o = {}) {
  const kind = o.kind || 'fan';
  const coat = kind === 'operator' ? P.paper : kind === 'owner' ? P.tan : COATS[n % COATS.length];
  const round = hash(n * 13 + 1) > 0.5, hw = round ? 62 : 50;
  const jump = o.jump || 0, joy = o.joy == null ? 0.7 : o.joy, sit = o.sit || 0;
  const bob = sit ? Math.abs(Math.sin(w)) * 4 : Math.abs(Math.sin(w)) * 18;
  c.save(); c.translate(x, y - jump); c.scale(s * (o.dir || 1), s); const ink0 = S.ink; S.ink = ink0 / s * 0.62;
  const by = -150 - bob, st = sit ? 0 : Math.sin(w) * 34;
  // legs (sitting: thighs forward on the stool, shins down)
  if (sit) { group([{ p: qcurve(-14, by + 50, 40, by + 60, 70, by + 70), fill: P.tealD, w: 22 }, { p: qcurve(10, by + 50, 50, by + 64, 86, by + 74), fill: P.tealD, w: 22 }, { p: seg(70, by + 70, 66, -12), fill: P.tealD, w: 20 }, { p: seg(86, by + 74, 96, -12), fill: P.tealD, w: 20 }]); shoe(66, -8, 1, 0, INK, 0.6); shoe(96, -8, 1, 0, INK, 0.6); }
  else { group([{ p: qcurve(-18, by + 50, -20 + st * 0.5, -60, -24 + st, -12), fill: P.tealD, w: 20 }, { p: qcurve(18, by + 50, 20 - st * 0.5, -60, 24 - st, -12), fill: P.tealD, w: 20 }]); shoe(-24 + st, -8, -1, 0, INK, 0.62); shoe(24 - st, -8, 1, 0, INK, 0.62); }
  const sq = 1 + 0.06 * Math.cos(w * 2);
  const body = spline([[-hw * sq, by + 60], [-hw * 0.8, by - 30], [-hw * 0.5, by - 80], [hw * 0.5, by - 80], [hw * 0.8, by - 30], [hw * sq, by + 60], [0, by + 70]]);
  shape(body, coat);
  if (kind === 'operator' || kind === 'owner') { const ap = spline([[-hw * 0.6, by + 64], [-hw * 0.5, by - 40], [hw * 0.5, by - 40], [hw * 0.6, by + 64]]); shape(ap, WHITE); line(seg(-hw * 0.7, by - 20, hw * 0.7, by - 20), S.ink * 1.4); }
  else { for (const v of [-40, -10, 20]) { const d = new Path2D(); d.arc(0, by + v, 4.5, 0, TAU); fill(d, INK); } if (kind === 'worker') { line(seg(-hw * 0.5, by - 76, -hw * 0.2, by - 20), S.ink * 0.9); line(seg(hw * 0.5, by - 76, hw * 0.2, by - 20), S.ink * 0.9); } }
  // arms: swing opposite the legs; a wave lifts one; o.arms sets both (angles from straight down, radians)
  const hands = [];
  for (const sd of [-1, 1]) {
    let a = sd < 0 ? (o.wave ? -2.3 + Math.sin(w * 3) * 0.4 : 0.25 - Math.sin(w) * 0.5) : 0.25 + Math.sin(w) * 0.5;
    if (o.arms) a = o.arms[sd < 0 ? 0 : 1];
    const sx = sd * hw * 0.62, sy = by - 66; const ex = sx + sd * Math.sin(a + 0.2) * 92, ey = sy + Math.cos(a + 0.2) * 92;
    hose(qcurve(sx, sy, sx + sd * 34, sy + 30, ex, ey), 17, kind === 'operator' ? P.paper : coat); shape(ell(ex, ey, 17, 16), WHITE); hands.push([ex, ey]);
  }
  if (kind === 'worker' && o.pail !== false) { const [hx, hy] = hands[1]; line(qcurve(hx - 16, hy + 6, hx, hy - 14, hx + 16, hy + 6), S.ink * 1.2); group([[rrect(hx - 34, hy + 6, 68, 44, 6), P.steel], [spline([[hx - 34, hy + 10], [hx, hy - 6], [hx + 34, hy + 10]], false), P.steel]]); line(seg(hx - 34, hy + 22, hx + 34, hy + 22), S.ink * 0.7); }
  // head
  const hy = by - 140, lk = o.look || [0, 0];
  shape(ell(0, hy, 66, 62), WHITE);
  face(c, 0, hy - 4, 0.74, { eo: o.eo == null ? 1 : o.eo, lk, sm: joy, mo: o.mo || 0, teeth: o.teeth || 0, pop: o.pop || 1 }, WHITE, 0, { mY: 58, noBrows: true, mWidth: 54, ex: 28, erx: 22, ery: 32 });
  if (kind === 'worker') hardHat(c, 0, hy - 40, 0.04 * Math.sin(n), 0.78, n % 3 ? P.tan : P.paper);
  else if (kind === 'operator') paperCap(c, 0, hy - 46, 0.06, 0.8);
  else if (kind === 'owner') shape(spline([[-62, hy - 24], [-44, hy - 64], [0, hy - 72], [44, hy - 64], [62, hy - 24], [30, hy - 46], [-20, hy - 48]]), P.greyD);
  else {
    const hat = FANHATS[(n * 5 + 3) % FANHATS.length];
    if (hat === 'fedora') { group([[ell(0, hy - 48, 92, 15), P.greyD], [spline([[-56, hy - 50], [-50, hy - 104], [0, hy - 96], [50, hy - 104], [56, hy - 50]]), P.greyD]]); fill(poly([[-54, hy - 66], [54, hy - 66], [54, hy - 54], [-54, hy - 54]], true, 0.3), INK); }
    else if (hat === 'cap') shape(spline([[-64, hy - 34], [-50, hy - 80], [0, hy - 92], [50, hy - 80], [66, hy - 40], [100, hy - 30], [60, hy - 26], [0, hy - 40]]), P.kraftD);
    else if (hat === 'cloche') { shape(spline([[-74, hy - 10], [-66, hy - 66], [0, hy - 94], [66, hy - 66], [74, hy - 10], [40, hy - 34], [0, hy - 40], [-40, hy - 34]]), P.brick); shape(ell(44, hy - 54, 12, 12), P.paper); }
    else shape(spline([[-60, hy - 24], [-40, hy - 62], [0, hy - 70], [40, hy - 62], [60, hy - 24], [30, hy - 44], [-20, hy - 46]]), INK);
  }
  S.ink = ink0; c.restore();
  const sd = s * (o.dir || 1); return { hands: hands.map(([hx, hy2]) => [x + hx * sd, y - jump + hy2 * s]), head: [x, y - jump + hy * s] };
}
