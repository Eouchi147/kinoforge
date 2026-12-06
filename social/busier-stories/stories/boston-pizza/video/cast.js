// cast.js: the players, 1930s rubber-hose style (rig copied from stories/dollar-shave/video/cast.js, characters new).
// Original designs, no likeness of anyone and no insignia: THE MOUNTIE (a generic cartoon police officer in a scarlet
// tunic and a wide-brimmed campaign hat; after he leaves the force, a white shirt, neckerchief and apron) and THE
// ACCOUNTANT (round, spectacles, green eyeshade, mustard waistcoat, a pencil behind his ear), plus the customers.
// A pose is a flat object of numbers (POSE0). Local space: the feet stand on y = 0, up is negative. drawActor() places it.
import { S, TAU, clamp, lerp, rot, INK, WHITE, P, jit, ell, spline, poly, seg, qcurve, rrect, group, shape, hose, line, fill, noodle, hash } from './ink.js';
export const POSE0 = {
  x: 0, y: -560, ts: 1, lean: 0, bend: 0, neck: 1, hx: 0, hy: 0, ht: 0, hs: 1,
  lookX: 0, lookY: 0, cam: 1, eo: 1, pop: 1, lid: 0, pup: 1, X: 0,
  brL: 0, brR: 0, baL: 0, baR: 0, sm: 0.4, mo: 0, mw: 1, msk: 0, tongue: 0, teeth: 0,
  lx: -150, ly: -330, lr: 0, lb: 0, lHead: 0, lox: 0, loy: 0,
  rx: 150, ry: -330, rr: 0, rb: 0, rHead: 0, rox: 0, roy: 0,
  la: 0, lf: 0, ra: 0, rf: 0, wink: 0, al: 1,
  bob: 1, hat: 1, hatHand: 0, chef: 0, talk: 0, ledger: 0,
  flx: -70, fly: 0, frx: 70, fry: 0, fla: 0, fra: 0, kneeL: 0, kneeR: 0,
  lp: 'open', rp: 'open',
};

export const MOUNTIE = { key: 'mountie', hsc: 1.06, T: 250, shW: 170, hipW: 132, waist: 122, neckL: 26, neckW: 32, rx: 86, ry: 104, armL: 300, armW: 31, hand: 1.18, legW: 34,
  top: P.red, top2: WHITE, leg: P.night, eyeX: 29, eyeY: -6, erx: 27, ery: 40, mouthY: 64, browY: -58 };
export const ACCT = { key: 'acct', hsc: 1.04, T: 196, shW: 152, hipW: 176, waist: 172, neckL: 8, neckW: 34, rx: 92, ry: 94, armL: 250, armW: 29, hand: 1.12, legW: 32,
  top: P.cream, top2: P.cream, leg: P.greyD, eyeX: 30, eyeY: 0, erx: 25, ery: 36, mouthY: 60, browY: -50 };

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
  group([{ p: a.p, fill: p.chef > 0.5 ? C.top2 : C.top, w: C.armW }]);
  if (C.key === 'acct') { const m = noodle(Sh[0], Sh[1], wr[0], wr[1], C.armL * p.al, bend, 150, 0); const g = new Path2D(); g.arc(m.cx, m.cy, C.armW * 0.55, 0, TAU); shape(g, P.red); } // sleeve garter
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


// ---------------------------------------------------------------- hats (also drawn alone when one flies or hangs)
// the campaign hat: a wide flat brim and a crown pinched into four dents (generic, no badge)
export function campaign(c, x, y, a = 0, s = 1) {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  group([[spline([[-150, 2], [-80, -12], [0, -14], [80, -12], [150, 2], [120, 20], [0, 14], [-120, 20]]), P.tan],
    [poly([[-70, -8], [-60, -70], [-28, -126], [0, -110], [28, -126], [60, -70], [70, -8]], true, 0.6), P.tan]]);
  fill(poly([[-70, -26], [70, -26], [69, -8], [-69, -8]], true, 0.3), P.woodD);
  line(qcurve(-30, -116, 0, -80, 30, -116), S.ink * 0.8, P.wood); line(qcurve(-48, -64, -20, -50, -14, -90), S.ink * 0.6, P.wood); line(qcurve(48, -64, 20, -50, 14, -90), S.ink * 0.6, P.wood);
  line(qcurve(-120, 8, 0, 18, 120, 8), S.ink * 0.6, 'rgba(90,53,32,0.5)');
  S.ink = ink0; c.restore();
}
// the accountant's eyeshade: a green translucent visor on a band
export function eyeshade(c, x, y, a = 0, s = 1) {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  hose(qcurve(-92, 6, 0, -14, 92, 6), 12, P.basilD);
  const v = spline([[-96, 4], [0, -10], [96, 4], [80, 46], [0, 60], [-80, 46]]);
  c.save(); c.globalAlpha = 0.82; shape(v, P.basilL); c.restore(); line(v, S.ink);
  line(qcurve(-70, 30, 0, 44, 70, 30), S.ink * 0.6, 'rgba(36,87,58,0.6)');
  S.ink = ink0; c.restore();
}
export function chefHat(c, x, y, a = 0, s = 1) { // a short cook's cap (worn in the Busier beat by the owner)
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  group([[rrect(-70, -60, 140, 62, 10), WHITE], [ell(-46, -78, 46, 40), WHITE], [ell(0, -96, 52, 46), WHITE], [ell(46, -78, 46, 40), WHITE]]);
  S.ink = ink0; c.restore();
}

// ---------------------------------------------------------------- heads
function headShape(C, k, flat) { const pts = []; for (let i = 0; i < 18; i++) { const a = i / 18 * TAU, s = Math.sin(a), f = s > 0 ? 1 - flat * s * s : 1 + 0.02 * s; pts.push([C.rx * Math.cos(a) * f, C.ry * s]); } return spline(pts); }
function mountieHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); const lg = k.lag;
  c.save(); c.translate(k.H[0], k.H[1]); c.rotate(k.hr); c.scale(C.hsc / Math.sqrt(k.hs), C.hsc * k.hs);
  group([[ell(-C.rx + 3, 6, 15, 22), WHITE], [ell(C.rx - 3, 6, 15, 22), WHITE], [headShape(C, k, 0.1), WHITE]]);
  line(qcurve(-C.rx - 1, -2, -C.rx + 8, 6, -C.rx - 1, 14), S.ink * 0.7); line(qcurve(C.rx + 1, -2, C.rx - 8, 6, C.rx + 1, 14), S.ink * 0.7);
  // short dark hair: sideburns and a cropped top (seen when the hat is off)
  shape(spline([[C.rx - 2, -20], [C.rx - 4, -66], [40, -98], [0, -104], [-40, -98], [-C.rx + 4, -66], [-C.rx + 2, -20], [-C.rx + 14, -40], [-30, -70], [30, -72], [C.rx - 14, -40]]), INK);
  if (p.hat < 0.5) { const tx = lg[0], ty = lg[1]; line(qcurve(4, -100, 18 + tx * 0.6, -136 + ty * 0.6, 40 + tx, -120 + ty), S.ink * 1.5, INK); }
  const ey = C.eyeY;
  eye(-C.eyeX, ey, C.erx, C.ery, p, -1, lk, WHITE); eye(C.eyeX, ey, C.erx, C.ery, p, 1, lk, WHITE);
  const by = C.browY - (p.pop - 1) * 34; brow(-C.eyeX - 3, by - p.brL, p.baL, -1); brow(C.eyeX + 3, by - p.brR, p.baR, 1);
  shape(ell(2 + lk[0] * 6, 34 + lk[1] * 3, 18, 14), WHITE);
  mouth(2 + lk[0] * 4, C.mouthY + 10 + lk[1] * 2, 64 + p.talk * 6, p, WHITE);
  // a neat moustache that twitches when he talks
  const mt = p.mo * 5; shape(spline([[-40, 52 - mt], [-16, 44 - mt], [2, 50 - mt], [20, 44 - mt], [44, 52 - mt], [22, 58 - mt], [2, 55 - mt], [-18, 58 - mt]]), INK);
  if (p.hat > 0.5) campaign(c, lg[0] * 0.15, -78, -0.04 + lg[0] * 0.002, 0.86);
  c.restore();
}
function acctHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); const lg = k.lag;
  c.save(); c.translate(k.H[0], k.H[1]); c.rotate(k.hr); c.scale(C.hsc / Math.sqrt(k.hs), C.hsc * k.hs);
  // the pencil behind his ear, then the head over it
  c.save(); c.translate(C.rx - 6, -40); c.rotate(-0.5); group([[poly([[-8, -70], [8, -70], [8, 40], [-8, 40]], true, 0.4), P.ochre]]); shape(poly([[-8, 40], [8, 40], [0, 62]], true, 0.3), P.tan); fill(ell(0, 58, 3, 5), INK); shape(rrect(-8, -84, 16, 16, 4), P.coral); c.restore();
  group([[ell(-C.rx - 2, 8, 16, 21), WHITE], [ell(C.rx + 2, 8, 16, 21), WHITE], [headShape(C, k, 0.04), WHITE]]);
  line(qcurve(-C.rx - 6, 0, -C.rx + 4, 8, -C.rx - 6, 16), S.ink * 0.7); line(qcurve(C.rx + 6, 0, C.rx - 4, 8, C.rx + 6, 16), S.ink * 0.7);
  // bald crown, two side tufts that bounce
  for (const sd of [-1, 1]) shape(spline([[sd * (C.rx - 2), -10], [sd * (C.rx + 16), -34 + lg[1] * 0.2], [sd * (C.rx - 4), -52], [sd * (C.rx - 22), -36]]), INK);
  line(qcurve(-30, -78, 0, -86, 26, -80), S.ink * 0.7, 'rgba(27,19,15,0.25)');
  const ey = C.eyeY;
  eye(-C.eyeX, ey, C.erx, C.ery, p, -1, lk, WHITE); eye(C.eyeX, ey, C.erx, C.ery, p, 1, lk, WHITE);
  // round spectacles
  for (const sd of [-1, 1]) { const g = new Path2D(); g.arc(sd * C.eyeX, ey + 2, 40, 0, TAU); line(g, S.ink * 1.1); }
  line(qcurve(-C.eyeX + 38, ey - 4, 0, ey - 12, C.eyeX - 38, ey - 4), S.ink * 1.1);
  const by = C.browY - 4 - (p.pop - 1) * 30; brow(-C.eyeX - 3, by - p.brL, p.baL, -1); brow(C.eyeX + 3, by - p.brR, p.baR, 1);
  shape(ell(lk[0] * 5, 40 + lk[1] * 3, 14, 12), WHITE);
  mouth(lk[0] * 4, C.mouthY + 10 + lk[1] * 2, 58, p, WHITE, 40);
  if (p.hat > 0.5) eyeshade(c, lg[0] * 0.1, -62, -0.03, 0.9);
  c.restore();
}

// ---------------------------------------------------------------- bodies
function mountieBody(k) {
  const { C, p, M } = k; const c = S.ctx; const chef = p.chef > 0.5;
  const T = [M(-C.hipW / 2, -0.32), M(-C.hipW / 2 - 4, 0.1), M(-C.waist / 2, 0.48), M(-C.shW / 2 - 2, 0.86), M(-C.shW / 2 + 12, 1.0), M(-26, 1.05), M(26, 1.05), M(C.shW / 2 - 12, 1.0), M(C.shW / 2 + 2, 0.86), M(C.waist / 2, 0.48), M(C.hipW / 2 + 4, 0.1), M(C.hipW / 2, -0.32)];
  const nb = M(0, 0.98); hose(seg(nb[0], nb[1], lerp(nb[0], k.H[0], 0.8), lerp(nb[1], k.H[1], 0.8)), C.neckW, WHITE);
  const body = spline(T);
  if (!chef) {
    shape(body, P.red);
    c.save(); c.clip(body); c.fillStyle = 'rgba(255,255,255,0.12)'; const a = M(-C.shW / 2 + 10, 0.9), b = M(-C.shW / 2 + 30, -0.3); c.fillRect(Math.min(a[0], b[0]) - 4, a[1], 22, b[1] - a[1]); c.restore();
    // the high collar, brass buttons, the brown belt with its cross strap (no badge, no crest)
    shape(poly([M(-30, 1.06), M(30, 1.06), M(26, 0.95), M(-26, 0.95)], true, 0.4), P.redD);
    for (const v of [0.86, 0.7, 0.36, 0.2]) { const q = M(0, v); shape(ell(q[0], q[1], 7, 7), P.brass); }
    const b1 = M(-C.waist / 2 - 2, 0.5), b2 = M(C.waist / 2 + 2, 0.5), b3 = M(C.waist / 2 + 2, 0.42), b4 = M(-C.waist / 2 - 2, 0.42);
    shape(poly([b1, b2, b3, b4], true, 0.4), P.woodD); const bk = M(0, 0.46); shape(rrect(bk[0] - 14, bk[1] - 12, 28, 24, 4), P.brass);
    const s1 = M(C.shW / 2 - 18, 1.0), s2 = M(-C.waist / 2 + 6, 0.5); hose(seg(s1[0], s1[1], s2[0], s2[1]), 14, P.woodD);
    for (const s of [-1, 1]) { const q = M(s * 40, 0.66); shape(rrect(q[0] - 18, q[1] - 8, 36, 30, 5), P.redD); } // pocket flaps
  } else {
    shape(body, WHITE);
    // red neckerchief, then the apron tied over it
    for (const s of [-1, 1]) shape(poly([M(s * 34, 1.04), M(0, 0.9), M(s * 22, 0.84)], true, 0.5), P.red);
    shape(spline([M(-10, 0.93), M(10, 0.93), M(20, 0.66), M(2, 0.7)]), P.red);
    const ap = spline([M(-46, 0.86), M(46, 0.86), M(50, 0.5), M(C.hipW / 2 + 8, -0.3), M(C.hipW / 2 + 10, -0.75), M(0, -0.8), M(-C.hipW / 2 - 10, -0.75), M(-C.hipW / 2 - 8, -0.3), M(-50, 0.5)]);
    shape(ap, P.cream); const pk = M(0, 0.1); shape(rrect(pk[0] - 34, pk[1] - 16, 68, 40, 6), P.cream);
    const st1 = M(-C.waist / 2 - 4, 0.5), st2 = M(C.waist / 2 + 4, 0.5); line(seg(st1[0], st1[1], st2[0], st2[1]), S.ink * 1.4, P.red);
    c.save(); c.clip(ap); c.fillStyle = 'rgba(226,81,47,0.18)'; for (let v = -0.7; v < 0.9; v += 0.22) { const a = M(-140, v), b = M(140, v); c.fillRect(Math.min(a[0], b[0]), a[1] - 5, Math.abs(b[0] - a[0]), 10); } c.restore();
  }
}
function acctBody(k) {
  const { C, p, M } = k; const c = S.ctx;
  const T = [M(-C.hipW / 2, -0.36), M(-C.hipW / 2 - 6, 0.12), M(-C.waist / 2, 0.52), M(-C.shW / 2 - 4, 0.84), M(-C.shW / 2 + 14, 1.0), M(-30, 1.05), M(30, 1.05), M(C.shW / 2 - 14, 1.0), M(C.shW / 2 + 4, 0.84), M(C.waist / 2, 0.52), M(C.hipW / 2 + 6, 0.12), M(C.hipW / 2, -0.36)];
  const body = spline(T); shape(body, P.cream);
  // the mustard waistcoat over the shirt, a thin dark tie, buttons and a watch chain
  const vest = spline([M(-C.shW / 2 + 4, 0.9), M(-24, 0.98), M(0, 0.62), M(24, 0.98), M(C.shW / 2 - 4, 0.9), M(C.waist / 2 + 2, 0.4), M(C.hipW / 2 + 2, -0.1), M(0, -0.3), M(-C.hipW / 2 - 2, -0.1), M(-C.waist / 2 - 2, 0.4)]);
  shape(vest, P.ochre);
  shape(poly([M(-6, 1.0), M(6, 1.0), M(8, 0.66), M(0, 0.6), M(-8, 0.66)], true, 0.4), P.ink);
  for (const v of [0.5, 0.3, 0.1]) { const q = M(0, v); shape(ell(q[0], q[1], 6, 6), P.woodD); }
  const w1 = M(-4, 0.3), w2 = M(54, 0.22); line(qcurve(w1[0], w1[1], (w1[0] + w2[0]) / 2, w1[1] + 26, w2[0], w2[1]), S.ink * 0.9, P.brass);
}

// ---------------------------------------------------------------- legs and shoes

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
  if (C.key === 'mountie' && p.chef < 0.5) { // tall brown riding boots
    for (const [f, q] of [[fl, a], [fr, b]]) { const top = lerp(f[1] - 26, q.cy, 0.55); const bt = poly([[f[0] - 22, top], [f[0] + 22, top], [f[0] + 20, f[1] - 14], [f[0] - 20, f[1] - 14]], true, 0.6); shape(bt, P.woodD); line(seg(f[0] - 12, top + 14, f[0] - 10, f[1] - 30), S.ink * 0.6, P.wood); }
    shoe(fl[0], fl[1] - 16, -1, p.fla, P.woodD); shoe(fr[0], fr[1] - 16, 1, p.fra, P.woodD);
  } else { shoe(fl[0], fl[1] - 16, -1, p.fla); shoe(fr[0], fr[1] - 16, 1, p.fra); }
}

// ---------------------------------------------------------------- one actor, placed in the world
// x, y: feet on the floor (world). s: scale. Returns the solved rig plus a few world points.
export function drawActor(c, C, p, ph, x, y, s, lag = [0, 0]) {
  const k = solve(C, p, ph); k.lag = lag;
  c.save(); c.translate(x, y); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  legs(k);
  if (C.key === 'acct') acctBody(k); else mountieBody(k);
  const back = p.rx < k.N[0] - 40 && p.lx < k.N[0] - 40 ? 1 : 0;
  let rw = null;
  if (back) rw = arm(k, 1);
  S.ink = ink0 / s / C.hsc;
  if (C.key === 'acct') acctHead(k); else mountieHead(k);
  S.ink = ink0 / s;
  const lw = arm(k, -1); if (!back) rw = arm(k, 1);
  S.ink = ink0; c.restore();
  const W = (q) => [x + q[0] * s, y + q[1] * s];
  return { k, head: W(k.H), hand: W(k.HR), handL: W(k.HL), wrR: rw && W(rw.wr), angR: rw && rw.ang, wrL: lw && W(lw.wr), angL: lw && lw.ang, top: W(k.hl(0, -100)) };
}

// ---------------------------------------------------------------- the customers: small bouncing townsfolk (winter and summer)
const COATS = [P.coral, P.basil, P.ochre, P.lakeD, P.violet, P.kraft, P.brick, P.teal];
const HATS = ['toque', 'cap', 'cloche', 'fedora', 'none', 'toque', 'cloche', 'cap'];
// x, y: feet (world). s: scale. n: who (seed). w: walk phase (radians, advances with the step). o: { joy, look, wave, jump, carry }
export function walker(c, x, y, s, n, w, o = {}) {
  const coat = COATS[n % COATS.length], hat = HATS[(n * 5 + 3) % HATS.length], round = hash(n * 13 + 1) > 0.5, hw = round ? 62 : 48;
  const jump = o.jump || 0, joy = o.joy == null ? 0.7 : o.joy;
  const bob = Math.abs(Math.sin(w)) * 18;
  c.save(); c.translate(x, y - jump); c.scale(s * (o.dir || 1), s); const ink0 = S.ink; S.ink = ink0 / s * 0.62;
  const by = -150 - bob, st = Math.sin(w) * 34;
  // legs
  group([{ p: qcurve(-18, by + 50, -20 + st * 0.5, -60, -24 + st, -12), fill: P.greyD, w: 20 }, { p: qcurve(18, by + 50, 20 - st * 0.5, -60, 24 - st, -12), fill: P.greyD, w: 20 }]);
  shoe(-24 + st, -8, -1, 0, INK, 0.62); shoe(24 - st, -8, 1, 0, INK, 0.62);
  // body: a coat, buttoned
  const sq = 1 + 0.06 * Math.cos(w * 2);
  shape(spline([[-hw * sq, by + 60], [-hw * 0.8, by - 30], [-hw * 0.5, by - 80], [hw * 0.5, by - 80], [hw * 0.8, by - 30], [hw * sq, by + 60], [0, by + 70]]), coat);
  for (const v of [-40, -10, 20]) { const d = new Path2D(); d.arc(0, by + v, 4.5, 0, TAU); fill(d, INK); }
  // arms swing opposite to the legs; a wave lifts one
  const wa = o.wave ? -2.3 + Math.sin(w * 3) * 0.4 : 0.25 - Math.sin(w) * 0.5;
  for (const sd of [-1, 1]) {
    const a = sd < 0 ? wa : 0.25 + Math.sin(w) * 0.5; const sx = sd * hw * 0.62, sy = by - 66; const ex = sx + sd * Math.sin(a + 0.2) * 92, ey = sy + Math.cos(a + 0.2) * 92;
    hose(qcurve(sx, sy, sx + sd * 34, sy + 30, ex, ey), 17, coat); shape(ell(ex, ey, 17, 16), WHITE);
  }
  // head
  const hy = by - 140, lk = o.look || [0, 0];
  shape(ell(0, hy, 66, 62), WHITE);
  face(c, 0, hy - 4, 0.74, { eo: 1, lk, sm: joy, mo: o.mo || 0, teeth: 0 }, WHITE, 0, { mY: 58, noBrows: true, mWidth: 54, ex: 28, erx: 22, ery: 32 });
  if (hat === 'toque') { shape(spline([[-66, hy - 30], [-58, hy - 80], [0, hy - 104], [58, hy - 80], [66, hy - 30], [0, hy - 40]]), COATS[(n + 3) % 8]); shape(rrect(-68, hy - 44, 136, 22, 10), P.cream); shape(ell(0, hy - 108, 20, 18), P.cream); }
  else if (hat === 'cap') { shape(spline([[-64, hy - 34], [-50, hy - 80], [0, hy - 92], [50, hy - 80], [66, hy - 40], [100, hy - 30], [60, hy - 26], [0, hy - 40]]), P.kraftD); }
  else if (hat === 'cloche') { shape(spline([[-74, hy - 10], [-66, hy - 66], [0, hy - 94], [66, hy - 66], [74, hy - 10], [40, hy - 34], [0, hy - 40], [-40, hy - 34]]), P.brick); shape(ell(44, hy - 54, 12, 12), P.ochre); }
  else if (hat === 'fedora') { group([[ell(0, hy - 44, 92, 16), P.woodD], [spline([[-54, hy - 44], [-50, hy - 96], [-10, hy - 104], [0, hy - 92], [10, hy - 104], [50, hy - 96], [54, hy - 44]]), P.woodD]]); fill(poly([[-52, hy - 60], [52, hy - 60], [53, hy - 48], [-53, hy - 48]], true, 0.3), P.ink); }
  else { shape(spline([[-60, hy - 24], [-40, hy - 62], [0, hy - 70], [40, hy - 62], [60, hy - 24], [30, hy - 44], [-20, hy - 46]]), INK); }
  S.ink = ink0; c.restore();
}
