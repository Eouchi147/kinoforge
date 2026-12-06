// cast.js: the players, 1930s rubber-hose style (rig copied from stories/dollar-shave/video/cast.js, players new).
// Original designs, no likeness of anyone: THE UNDERTAKER (tall, frock coat, stovepipe hat, grey mutton chops), THE
// OPERATOR (Gibson bun, headset and breastplate mouthpiece, long skirt), THE RIVAL (round, checked waistcoat, bowler,
// handlebar moustache), THE OWNER (a present-day tradesperson in bib overalls and a cap, the Busier beat), plus walkers.
// A pose is a flat object of numbers (POSE0). Local space: the feet stand on y = 0, up is negative. drawActor() places it.
import { S, TAU, clamp, lerp, rot, INK, WHITE, P, jit, ell, spline, poly, seg, qcurve, rrect, group, shape, hose, line, fill, noodle, hash } from './ink.js';

export const POSE0 = {
  x: 0, y: -560, ts: 1, lean: 0, bend: 0, neck: 1, hx: 0, hy: 0, ht: 0, hs: 1,
  lookX: 0, lookY: 0, cam: 1, eo: 1, pop: 1, lid: 0, pup: 1, X: 0,
  brL: 0, brR: 0, baL: 0, baR: 0, sm: 0.4, mo: 0, mw: 1, msk: 0, tongue: 0, teeth: 0,
  lx: -150, ly: -330, lr: 0, lb: 0, lHead: 0, lox: 0, loy: 0,
  rx: 150, ry: -330, rr: 0, rb: 0, rHead: 0, rox: 0, roy: 0,
  la: 0, lf: 0, ra: 0, rf: 0, wink: 0, al: 1,
  bob: 1, hat: 1, hatHand: 0, mega: 0, talk: 0,
  flx: -70, fly: 0, frx: 70, fry: 0, fla: 0, fra: 0, kneeL: 0, kneeR: 0,
  lp: 'open', rp: 'open', twirl: 0, skirtSw: 0,
};

// the four players (original designs, generic, no likeness of anyone)
export const UNDERTAKER = { key: 'undertaker', hsc: 1.0, T: 300, shW: 134, hipW: 112, waist: 100, neckL: 46, neckW: 26, rx: 70, ry: 116, armL: 330, armW: 26, hand: 1.12, legW: 28,
  top: '#3a312d', topSh: '#26201d', leg: P.grey, eyeX: 26, eyeY: -14, erx: 23, ery: 36, mouthY: 70, browY: -64 };
export const OPERATOR = { key: 'operator', hsc: 1.06, T: 220, shW: 128, hipW: 150, waist: 78, neckL: 30, neckW: 24, rx: 80, ry: 92, armL: 310, armW: 24, hand: 1.0, legW: 26,
  top: P.cream, topSh: P.tan, leg: P.tealD, skirt: P.tealD, eyeX: 28, eyeY: 0, erx: 25, ery: 37, mouthY: 56, browY: -54 };
export const RIVAL = { key: 'rival', hsc: 1.1, T: 190, shW: 172, hipW: 230, waist: 226, neckL: 0, neckW: 56, rx: 100, ry: 90, armL: 230, armW: 30, hand: 1.12, legW: 32,
  top: '#3a312d', topSh: '#26201d', leg: P.greyD, eyeX: 27, eyeY: -2, erx: 22, ery: 30, mouthY: 56, browY: -44 };
export const OWNER = { key: 'owner', hsc: 1.06, T: 236, shW: 156, hipW: 134, waist: 124, neckL: 30, neckW: 32, rx: 84, ry: 98, armL: 290, armW: 30, hand: 1.16, legW: 34,
  top: P.coral, topSh: P.brick, leg: P.teal, eyeX: 29, eyeY: -4, erx: 26, ery: 38, mouthY: 60, browY: -54 };

// ---------------------------------------------------------------- hats
// the undertaker's stovepipe: tall, a little waisted, a dark band
export function tophat(c, x, y, a = 0, s = 1, squash = 0) {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s * (1 + squash * 0.5), s * (1 - squash)); const ink0 = S.ink; S.ink = ink0 / s;
  group([[spline([[-96, 6], [-50, -6], [0, -8], [50, -6], [96, 6], [80, 20], [0, 12], [-80, 20]]), '#2a2421'], [poly([[-58, 0], [-64, -196], [-58, -208], [58, -208], [64, -196], [58, 0]], true, 0.6), '#2a2421']]);
  fill(poly([[-58, -12], [58, -12], [59, -44], [-59, -44]], true, 0.3), P.greyD);
  line(seg(-38, -190, -40, -60), S.ink * 1.1, 'rgba(245,236,215,0.28)');
  S.ink = ink0; c.restore();
}
export function cap(c, x, y, a = 0, s = 1) { // the owner's work cap
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  group([[spline([[-84, 0], [-76, -58], [-30, -88], [30, -88], [76, -58], [84, 0], [0, -6]]), P.teal], [spline([[40, -6], [120, -4], [150, 10], [110, 20], [30, 10]]), P.tealD]]);
  shape(ell(0, -86, 10, 7), P.tealD); line(qcurve(-40, -70, 0, -84, 40, -70), S.ink * 0.7, P.tealL);
  S.ink = ink0; c.restore();
}

// ---------------------------------------------------------------- heads
function headShape(C, chin) { const pts = []; for (let i = 0; i < 20; i++) { const a = i / 20 * TAU, s = Math.sin(a); const f = s > 0 ? 1 - chin * s * s : 1 + 0.02 * s; pts.push([C.rx * Math.cos(a) * f, C.ry * s]); } return spline(pts); }
function ears(C, y = 6) { return [[ell(-C.rx + 3, y, 14, 22), WHITE], [ell(C.rx - 3, y, 14, 22), WHITE]]; }
function eyes(k, lk) { const { C, p } = k; eye(-C.eyeX, C.eyeY, C.erx, C.ery, p, -1, lk, WHITE); eye(C.eyeX, C.eyeY, C.erx, C.ery, p, 1, lk, WHITE); const by = C.browY - (p.pop - 1) * 34; brow(-C.eyeX - 3, by - p.brL, p.baL, -1); brow(C.eyeX + 3, by - p.brR, p.baR, 1); }
function headFrame(k) { const { C } = k; const c = S.ctx; c.save(); c.translate(k.H[0], k.H[1]); c.rotate(k.hr); c.scale(C.hsc / Math.sqrt(k.hs), C.hsc * k.hs); }

function undertakerHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); const lg = k.lag; headFrame(k);
  const hd = headShape(C, 0.28);
  group([...ears(C, 0), [hd, WHITE]]);
  // mutton chops (grey) down both cheeks
  for (const s of [-1, 1]) shape(spline([[s * (C.rx - 2), -40], [s * (C.rx + 6), 10], [s * (C.rx - 4), 64], [s * 40, 84], [s * 44, 50], [s * (C.rx - 22), 0]]), P.greyD);
  // thin grey hair, parted (only seen when the hat is off) with two strands that spring
  shape(spline([[C.rx - 6, -60], [40, -108], [0, -116], [-44, -106], [-C.rx + 6, -60], [-30, -86], [20, -92]]), P.greyD);
  if (p.hat < 0.5) for (const s of [-1, 1]) line(qcurve(s * 10, -110, s * 30 + lg[0] * 0.5, -160 + lg[1] * 0.5, s * 6 + lg[0], -170 + lg[1]), S.ink * 1.2, INK);
  eyes(k, lk);
  // a long nose and a drooping moustache
  shape(spline([[-6 + lk[0] * 5, 10], [10 + lk[0] * 5, 6], [18 + lk[0] * 6, 40], [0 + lk[0] * 6, 52], [-16 + lk[0] * 6, 42]]), WHITE);
  mouth(lk[0] * 4, C.mouthY + 16, 54, p, WHITE, 40);
  const mt = p.mo * 6; shape(spline([[-58, 78 - mt], [-30, 54 - mt], [0, 60 - mt], [30, 54 - mt], [58, 78 - mt], [36, 70 - mt], [0, 68 - mt], [-36, 70 - mt]]), P.greyD);
  if (p.hat > 0.5) tophat(c, lg[0] * 0.15, -96, -0.04 + lg[0] * 0.002, 0.86);
  c.restore();
}
function operatorHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); headFrame(k);
  // the bun and the pompadour behind and above the face
  group([[ell(0, -112, 62, 40), INK], [ell(0, -150, 34, 26), INK]]);
  const hd = headShape(C, 0.12);
  group([...ears(C, 8), [hd, WHITE]]);
  shape(spline([[-C.rx - 4, -6], [-C.rx + 2, -66], [-40, -104], [0, -110], [40, -104], [C.rx - 2, -66], [C.rx + 4, -6], [C.rx - 18, -40], [30, -64], [0, -58], [-30, -64], [-C.rx + 18, -40]]), INK);
  line(qcurve(-40, -90, 0, -100, 34, -92), S.ink * 0.8, P.greyD);
  // the headset band and the earpiece
  line(qcurve(-C.rx + 2, -10, 0, -150, C.rx - 2, -10), S.ink * 1.6, P.greyD);
  shape(ell(-C.rx - 4, 6, 20, 26), P.greyD); shape(ell(-C.rx - 6, 6, 9, 12), INK);
  // cheeks
  c.fillStyle = 'rgba(224,105,74,0.32)'; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(s * 50, 40, 16, 10, 0, 0, TAU); c.fill(); }
  eyes(k, lk);
  if (p.eo > 0.3) for (const s of [-1, 1]) for (let j = 0; j < 3; j++) { const a = -Math.PI / 2 + s * (0.5 + j * 0.32); const ex = s * C.eyeX + Math.cos(a) * C.erx * (p.pop || 1), ey = C.eyeY - C.ery * (p.pop || 1) * 0.92 + (1 - clamp(p.eo)) * C.ery; line(seg(ex, ey, ex + Math.cos(a) * 14, ey + Math.sin(a) * 14 - 2), S.ink * 0.9); }
  shape(ell(lk[0] * 5, 30 + lk[1] * 3, 9, 7), WHITE);
  mouth(lk[0] * 4, C.mouthY + 6 + lk[1] * 2, 46 + p.talk * 6, p, WHITE, 36);
  c.restore();
}
function rivalHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); const lg = k.lag; headFrame(k);
  const pts = []; for (let i = 0; i < 18; i++) { const a = i / 18 * TAU, s = Math.sin(a), f = 1 + 0.08 * s; pts.push([C.rx * Math.cos(a) * f, C.ry * s * (s > 0 ? 1.04 : 0.96)]); }
  group([[ell(-C.rx - 2, 8, 15, 20), WHITE], [ell(C.rx + 2, 8, 15, 20), WHITE], [spline(pts), WHITE]]);
  line(qcurve(-40, 92, 0, 104, 40, 92), S.ink * 0.8); // the double chin
  shape(spline([[-C.rx + 6, -40], [-60, -80], [-4, -88], [-4, -70], [-50, -56]]), INK); shape(spline([[C.rx - 6, -40], [60, -80], [4, -88], [4, -70], [50, -56]]), INK); // slick, parted
  eyes(k, lk);
  shape(ell(lk[0] * 5, 30 + lk[1] * 3, 17, 13), WHITE);
  mouth(lk[0] * 4, C.mouthY + 10, 64, p, WHITE, 38);
  // the handlebar moustache, curls at both ends (twirls with p.twirl)
  const tw = p.twirl || 0; const mt = p.mo * 5;
  for (const s of [-1, 1]) { shape(spline([[0, 46 - mt], [s * 34, 40 - mt], [s * 70, 48 - mt], [s * 90, 30 - mt - tw * s * 6], [s * 84, 18 - mt], [s * 74, 30 - mt], [s * 50, 58 - mt], [0, 58 - mt]]), INK); }
  if (p.hat > 0.5) bowler(c, lg[0] * 0.15, -C.ry + 22, -0.08, 0.86);
  c.restore();
}
function ownerHead(k) {
  const { C, p } = k; const c = S.ctx; const lk = lookDir(k); const lg = k.lag; headFrame(k);
  const hd = headShape(C, 0.16);
  group([...ears(C, 6), [hd, WHITE]]);
  shape(spline([[C.rx + 2, -30], [C.rx - 2, -70], [50, -98], [0, -104], [-50, -98], [-C.rx + 2, -70], [-C.rx - 2, -28], [-C.rx + 14, -50], [-30, -60], [20, -66], [C.rx - 12, -48]]), P.kraftD);
  eyes(k, lk);
  shape(ell(2 + lk[0] * 6, 34 + lk[1] * 3, 15, 12), WHITE);
  mouth(2 + lk[0] * 4, C.mouthY + 8 + lk[1] * 2, 62 + p.talk * 6, p, WHITE);
  if (p.hat > 0.5) cap(c, lg[0] * 0.1, -78, -0.04, 0.96);
  c.restore();
}

// ---------------------------------------------------------------- bodies
function torso(k, below = -0.32) { const { C, M } = k; return [M(-C.hipW / 2, below), M(-C.hipW / 2 - 4, 0.1), M(-C.waist / 2, 0.48), M(-C.shW / 2 - 2, 0.86), M(-C.shW / 2 + 12, 1.0), M(-26, 1.04), M(26, 1.04), M(C.shW / 2 - 12, 1.0), M(C.shW / 2 + 2, 0.86), M(C.waist / 2, 0.48), M(C.hipW / 2 + 4, 0.1), M(C.hipW / 2, below)]; }
function neck(k, col = WHITE) { const { C, M } = k; const nb = M(0, 0.98); hose(seg(nb[0], nb[1], lerp(nb[0], k.H[0], 0.8), lerp(nb[1], k.H[1], 0.8)), C.neckW, col); }
function undertakerBody(k) {
  const { C, M } = k; neck(k);
  // the frock coat: tails to the knee, split at the back
  const tails = [M(-C.hipW / 2 - 14, -0.9), M(-6, -0.86), M(0, -0.6), M(6, -0.86), M(C.hipW / 2 + 14, -0.9), M(C.hipW / 2 + 4, 0.1), M(-C.hipW / 2 - 4, 0.1)];
  if (!C.shirt) shape(poly(tails, true, 0.6), C.topSh);
  shape(spline(torso(k, C.shirt ? -0.3 : -0.4)), C.top);
  if (C.shirt) for (const s of [-1, 1]) line(seg(...M(s * 40, 0.9), ...M(s * 44, 0.1)), S.ink * 0.6, P.tan);
  // waistcoat, shirt front, cravat
  shape(poly([M(-34, 1.03), M(34, 1.03), M(30, 0.2), M(0, 0.1), M(-30, 0.2)], true, 0.5), P.greyD);
  shape(poly([M(-22, 1.03), M(22, 1.03), M(0, 0.62)], true, 0.5), WHITE);
  shape(spline([M(-16, 1.0), M(16, 1.0), M(10, 0.82), M(0, 0.76), M(-10, 0.82)]), INK);
  if (!C.shirt) for (const s of [-1, 1]) shape(poly([M(s * 34, 1.04), M(s * 8, 0.5), M(s * 54, 0.74), M(s * 42, 0.88)], true, 0.5), C.topSh);
  for (const v of [0.46, 0.32, 0.18]) { const q = M(0, v); const d = new Path2D(); d.arc(q[0], q[1], 4.5, 0, TAU); fill(d, INK); }
  line(qcurve(...M(-2, 0.38), ...M(-28, 0.3), ...M(-30, 0.42)), S.ink * 0.9, P.gold); // the watch chain
}
function operatorBody(k) {
  const { C, M } = k; neck(k);
  shape(spline(torso(k, -0.1)), C.top);
  // high collar with a brooch, a pleated front, a belt
  shape(rrect(...M(-22, 1.08), 44, 30, 8), C.top); shape(ell(...M(0, 0.96), 8, 8), P.coral);
  for (const s of [-1, 1]) line(seg(...M(s * 14, 0.9), ...M(s * 10, 0.3)), S.ink * 0.6, P.tan);
  // the mouthpiece horn on its breastplate (the operator's headset)
  const bp = M(0, 0.7); group([[rrect(bp[0] - 28, bp[1] - 10, 56, 40, 10), P.greyD], [poly([[bp[0] - 14, bp[1] - 8], [bp[0] + 14, bp[1] - 8], [bp[0] + 30, bp[1] - 56], [bp[0] - 30, bp[1] - 56]], true, 0.4), INK]]);
  shape(ell(bp[0], bp[1] - 56, 30, 10), P.greyD);
  // leg-of-mutton sleeves at the shoulders
  for (const sh of [k.SL, k.SR]) shape(ell(sh[0], sh[1] + 20, 44, 52), C.top);
}
function rivalBody(k) {
  const { C, M } = k;
  const T = [M(-C.hipW / 2, -0.36), M(-C.hipW / 2 - 4, 0.12), M(-C.waist / 2, 0.52), M(-C.shW / 2 - 4, 0.84), M(-C.shW / 2 + 14, 1.0), M(-34, 1.06), M(34, 1.06), M(C.shW / 2 - 14, 1.0), M(C.shW / 2 + 4, 0.84), M(C.waist / 2, 0.52), M(C.hipW / 2 + 4, 0.12), M(C.hipW / 2, -0.36)];
  shape(spline(T), C.top);
  // the checked waistcoat over the belly
  const wv = spline([M(-60, 1.0), M(60, 1.0), M(100, 0.5), M(80, -0.2), M(0, -0.3), M(-80, -0.2), M(-100, 0.5)]);
  shape(wv, P.ochre); const c = S.ctx; c.save(); c.clip(wv);
  for (let v = -0.4; v < 1.2; v += 0.12) { const a = M(-140, v), b = M(140, v); line(seg(a[0], a[1], b[0], b[1]), 7, 'rgba(110,42,32,0.55)'); }
  for (let u = -140; u < 140; u += 34) { const a = M(u, -0.4), b = M(u, 1.2); line(seg(a[0], a[1], b[0], b[1]), 7, 'rgba(110,42,32,0.45)'); }
  c.restore(); line(wv, S.ink);
  for (const v of [0.7, 0.45, 0.2]) { const q = M(0, v); const d = new Path2D(); d.arc(q[0], q[1], 6, 0, TAU); fill(d, P.gold); }
  shape(poly([M(-24, 1.06), M(24, 1.06), M(0, 0.86)], true, 0.5), WHITE);
  shape(ell(...M(0, 1.0), 12, 10), P.brick);
  line(qcurve(...M(4, 0.4), ...M(50, 0.28), ...M(60, 0.42)), S.ink * 0.9, P.gold);
}
function ownerBody(k) {
  const { C, M } = k; neck(k);
  shape(spline(torso(k)), C.top);
  // bib overalls: the bib, two straps, a pencil in the pocket
  const bib = poly([M(-48, 0.74), M(48, 0.74), M(C.hipW / 2 + 2, 0.1), M(C.hipW / 2, -0.34), M(-C.hipW / 2, -0.34), M(-C.hipW / 2 - 2, 0.1)], true, 0.5); shape(bib, C.leg);
  for (const s of [-1, 1]) { hose(seg(...M(s * 40, 0.74), ...M(s * 52, 1.02)), 14, C.leg); shape(ell(...M(s * 40, 0.72), 7, 7), P.gold); }
  shape(rrect(...M(-30, 0.6), 60, 46, 6), P.tealD); line(seg(...M(14, 0.66), ...M(18, 0.8)), S.ink * 1.4, P.ochre);
  shape(poly([M(-18, 1.04), M(18, 1.04), M(0, 0.9)], true, 0.5), C.topSh);
}

// ---------------------------------------------------------------- legs and shoes
function legs(k) {
  const { C, p } = k; const ph0 = k.P;
  const hipY = ph0[1] + 64; const fl = [p.flx, p.fly], fr = [p.frx, p.fry];
  if (C.skirt) { // a long bell skirt to the floor; only the shoe tips peek out
    const hx = C.hipW / 2; const sw = Math.sin(TAU * (k.cb * 0.1)) * 6 + (p.skirtSw || 0);
    shoe(fl[0] * 0.5, fl[1] - 12, -1, p.fla, INK, 0.8); shoe(fr[0] * 0.5, fr[1] - 12, 1, p.fra, INK, 0.8);
    shape(spline([[ph0[0] - hx * 0.6, hipY - 70], [ph0[0] + hx * 0.6, hipY - 70], [hx * 1.3 + sw, -60], [hx * 1.45 + sw, -14], [0, -6], [-hx * 1.45 + sw, -14], [-hx * 1.3 + sw, -60]]), C.skirt);
    line(qcurve(-hx * 0.4 + sw * 0.3, hipY, -hx * 0.7 + sw, -200, -hx * 0.8 + sw, -30), S.ink * 0.6, 'rgba(0,0,0,0.3)');
    line(qcurve(hx * 0.4 + sw * 0.3, hipY, hx * 0.7 + sw, -200, hx * 0.8 + sw, -30), S.ink * 0.6, 'rgba(0,0,0,0.3)');
    shape(rrect(ph0[0] - C.waist / 2 - 6, hipY - 92, C.waist + 12, 26, 8), P.brick);
    return;
  }
  const hl = [ph0[0] - C.hipW * 0.26, hipY], hr = [ph0[0] + C.hipW * 0.26, hipY];
  const fL = [fl[0] + 8, fl[1] - 26], fR = [fr[0] - 8, fr[1] - 26];
  const Ll = Math.hypot(fL[0] - hl[0], fL[1] - hl[1]) * (1.015 + p.kneeL * 0.3), Lr = Math.hypot(fR[0] - hr[0], fR[1] - hr[1]) * (1.015 + p.kneeR * 0.3);
  const minL = C.key === 'rival' ? 400 : 470;
  const a = noodle(hl[0], hl[1], fL[0], fL[1], Math.max(Ll, minL), 1, 150), b = noodle(hr[0], hr[1], fR[0], fR[1], Math.max(Lr, minL), -1, 150);
  group([{ p: a.p, fill: C.leg, w: C.legW }, { p: b.p, fill: C.leg, w: C.legW }]);
  if (C.key === 'undertaker') { for (const q of [a, b]) line(q.p, 2.2, 'rgba(27,19,15,0.35)'); } // pinstripe hint
  const shoeCol = C.key === 'owner' ? P.woodD : INK;
  shoe(fl[0], fl[1] - 16, -1, p.fla, shoeCol); shoe(fr[0], fr[1] - 16, 1, p.fra, shoeCol);
}

// ---------------------------------------------------------------- one actor, placed in the world
// x, y: feet on the floor (world). s: scale. Returns the solved rig plus a few world points.
export function drawActor(c, C, p, ph, x, y, s, lag = [0, 0]) {
  const k = solve(C, p, ph); k.lag = lag;
  c.save(); c.translate(x, y); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  legs(k);
  ({ undertaker: undertakerBody, operator: operatorBody, rival: rivalBody, owner: ownerBody })[C.key](k);
  const back = p.rx < k.N[0] - 40 && p.lx < k.N[0] - 40 ? 1 : 0;
  let rw = null;
  if (back) rw = arm(k, 1);
  S.ink = ink0 / s / C.hsc;
  ({ undertaker: undertakerHead, operator: operatorHead, rival: rivalHead, owner: ownerHead })[C.key](k);
  S.ink = ink0 / s;
  const lw = arm(k, -1); if (!back) rw = arm(k, 1);
  S.ink = ink0; c.restore();
  const W = (q) => [x + q[0] * s, y + q[1] * s];
  return { k, head: W(k.H), hand: W(k.HR), handL: W(k.HL), wrR: W(rw.wr), wrL: W(lw.wr), top: W(k.hl(0, -100)), hatAt: W(k.hl(0, C.key === 'undertaker' ? -96 : -C.ry + 22)) };
}

// ---------------------------------------------------------------- skeleton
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

// ---------------------------------------------------------------- hats (also drawn alone when one flies off)
export function bowler(c, x, y, a = 0, s = 1) {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  group([[spline([[-118, 4], [-60, -10], [0, -12], [60, -10], [118, 4], [96, 22], [0, 12], [-96, 22]]), INK], [spline([[-76, 0], [-74, -70], [-40, -112], [0, -120], [40, -112], [74, -70], [76, 0]]), INK]]);
  fill(poly([[-76, -14], [76, -14], [76, -4], [-76, -4]], true, 0.3), P.coral);
  line(qcurve(-40, -96, -10, -112, 24, -108), S.ink * 0.9, P.greyD);
  S.ink = ink0; c.restore();
}
export function beret(c, x, y, a = 0, s = 1) {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); const ink0 = S.ink; S.ink = ink0 / s;
  shape(spline([[-128, 6], [-110, -40], [-30, -70], [80, -60], [138, -18], [120, 12], [0, 2]]), P.coral);
  shape(spline([[-6, -66], [2, -92], [12, -66]], true, 0.5), P.coral);
  line(qcurve(-90, -22, -20, -48, 70, -40), S.ink * 0.7, P.coralL);
  S.ink = ink0; c.restore();
}

export function shoe(x, y, dir, a, col = INK, sc = 1) {
  const c = S.ctx; c.save(); c.translate(x, y); c.rotate(a); c.scale(dir * sc, sc);
  shape(spline([[-30, -26], [6, -34], [46, -26], [76, -4], [70, 18], [-28, 18], [-36, -4]]), col);
  line(qcurve(40, -16, 56, -8, 62, 4), S.ink * 0.8, col === INK ? P.greyD : P.cream);
  c.restore();
}

// ---------------------------------------------------------------- the crowd: small bouncing customers
const COATS = [P.coral, P.teal, P.ochre, P.brick, P.tealL, P.kraft, P.sage, P.coralL];
const HATS = ['boater', 'cap', 'cloche', 'derby', 'none', 'boater', 'cloche', 'cap'];
// x, y: feet (world). s: scale. n: who (seed). w: walk phase (radians, advances with the step). o: { joy, look, wave, jump }
export function walker(c, x, y, s, n, w, o = {}) {
  const coat = COATS[n % COATS.length], hat = HATS[(n * 5 + 3) % HATS.length], round = hash(n * 13 + 1) > 0.5, hw = round ? 62 : 48;
  const jump = o.jump || 0, joy = o.joy == null ? 0.7 : o.joy;
  const bob = Math.abs(Math.sin(w)) * 18;
  c.save(); c.translate(x, y - jump); c.scale(s * (o.dir || 1), s); const ink0 = S.ink; S.ink = ink0 / s * 0.62;
  const by = -150 - bob, st = Math.sin(w) * 34;
  // legs
  group([{ p: qcurve(-18, by + 50, -20 + st * 0.5, -60, -24 + st, -12), fill: P.tealK, w: 20 }, { p: qcurve(18, by + 50, 20 - st * 0.5, -60, 24 - st, -12), fill: P.tealK, w: 20 }]);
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
  if (hat === 'boater') { group([[ell(0, hy - 50, 86, 16), P.ochreL], [poly([[-52, hy - 52], [-48, hy - 96], [48, hy - 96], [52, hy - 52]], true, 0.5), P.ochreL]]); fill(poly([[-50, hy - 64], [50, hy - 64], [50, hy - 54], [-50, hy - 54]], true, 0.3), P.brick); }
  else if (hat === 'cap') { shape(spline([[-64, hy - 34], [-50, hy - 80], [0, hy - 92], [50, hy - 80], [66, hy - 40], [100, hy - 30], [60, hy - 26], [0, hy - 40]]), P.kraftD); }
  else if (hat === 'cloche') { shape(spline([[-74, hy - 10], [-66, hy - 66], [0, hy - 94], [66, hy - 66], [74, hy - 10], [40, hy - 34], [0, hy - 40], [-40, hy - 34]]), P.brick); shape(ell(44, hy - 54, 12, 12), P.ochre); }
  else if (hat === 'derby') bowler(c, 0, hy - 44, 0.05, 0.6);
  else { shape(spline([[-60, hy - 24], [-40, hy - 62], [0, hy - 70], [40, hy - 62], [60, hy - 24], [30, hy - 44], [-20, hy - 46]]), INK); }
  S.ink = ink0; c.restore();
}
