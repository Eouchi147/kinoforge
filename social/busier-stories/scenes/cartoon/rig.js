// rig.js: the two founders as proper constructions (spine, shoulders, two-bone arms, hands with fingers, head with
// a face that acts). Generic characters by design: told apart by build, hair and clothes only.
//   TALL  : lanky, mustard hoodie, dark mop of hair
//   SHORT : stocky, pale shirt with rolled sleeves and a loosened tie, short copper hair with a cowlick
// A pose is a flat object of numbers (see POSE0). solve() does the kinematics, drawBody()/drawArm() do the ink.
import { TAU, clamp, lerp, smooth, n1, spline, ell, quad, poly, line, capsule, tube, rot2, W, trace, fillPts, inkLine, crescent, group, clipPts, INK, mixc } from './ink.js';

export const POSE0 = {
  px: 0, py: 0, lean: 0, curve: 0, st: 1, slump: 0, shrL: 0, shrR: 0,
  hx: 0, hy: 0, tilt: 0, turn: 0, nod: 0, hsq: 0,
  gx: 0, gy: 0, lid: 0.12, lidLow: 0, lidSl: 0, es: 1, pup: 1,
  bLy: 0, bLa: 0, bRy: 0, bRa: 0,
  mw: 1, mo: 0, ms: 0, mt: 0, mx: 0, my: 0, teeth: 0, tongue: 0, tout: 0,
  blush: 0, bags: 0,
  lx: 0, ly: 0, rx: 0, ry: 0, lb: 1, rb: -1, lhr: 0, rhr: 0,
  lsp: 0.15, lcu: 0.25, lth: 0.35, lpt: 0, rsp: 0.15, rcu: 0.25, rth: 0.35, rpt: 0,
  lfl: 1, rfl: -1,
  lhw: 0, lha: 0, rhw: 0, rha: 0, // absolute hand angle and its weight (0: hand follows the forearm)
  lew: 0, lex: 0, ley: 0, rew: 0, rex: 0, rey: 0, // elbow override (stage coords) and its weight: a 2D cheat for foreshortened arms
};

export const TALL = {
  key: 'tall', torso: 250, hip: 150, waist: 140, chest: 160, sh: 146, neckW: 42, neckL: 40,
  hw: 82, hh: 102, eyeY: -4, eyeGap: 31, erx: 23, ery: 31, pupil: 11.5, browGap: 13, browW: 8.5, browL: 38,
  mouthY: 60, mouthW: 25, mouthH: 36, L1: 132, L2: 122, armW: [50, 43, 37], hand: 1.0,
  col: { skin: '#f3bb8f', skinSh: '#d08a72', top: '#eeb034', topSh: '#c27a2e', topIn: '#9c5a2a', hair: '#2b2644', hairHi: '#4d4579', mouth: '#5b1c2c', tongue: '#ec6f7f', white: '#fffcf2', legs: '#3a4d7c', legsSh: '#27355c', shoe: '#ece5d3', shoeSh: '#c9412f' },
};
export const SHORT = {
  key: 'short', torso: 196, hip: 170, waist: 168, chest: 178, sh: 156, neckW: 58, neckL: 18,
  hw: 98, hh: 92, eyeY: -6, eyeGap: 35, erx: 25.5, ery: 28, pupil: 12.5, browGap: 12, browW: 10.5, browL: 42,
  mouthY: 54, mouthW: 30, mouthH: 34, L1: 106, L2: 98, armW: [56, 49, 36], hand: 1.04,
  col: { skin: '#f8cda8', skinSh: '#d9977c', top: '#e9efe2', topSh: '#a4b7c0', tie: '#b93a31', tieSh: '#7e2533', hair: '#cc6a2c', hairHi: '#ec9550', hairSh: '#96472a', mouth: '#5b1c2c', tongue: '#ec6f7f', white: '#fffcf2', legs: '#4c465d', legsSh: '#383349', shoe: '#6b4631', shoeSh: '#4a2f24' },
};

// ---------------------------------------------------------------- kinematics
function ik(S, T, L1, L2, bend) {
  let dx = T[0] - S[0], dy = T[1] - S[1]; let d = Math.hypot(dx, dy) || 1e-3; const mx = (L1 + L2) * 0.995; let k = 1;
  if (d > mx) k = d / mx; // rubber-hose stretch instead of a locked elbow
  const l1 = L1 * k, l2 = L2 * k; const a = (l1 * l1 - l2 * l2 + d * d) / (2 * d); const h = Math.sqrt(Math.max(0, l1 * l1 - a * a));
  const ux = dx / d, uy = dy / d; return [S[0] + ux * a - uy * h * bend, S[1] + uy * a + ux * h * bend];
}
export function solve(c, p, pl) {
  const s = pl.s; const P = [p.px, p.py]; const tl = c.torso * p.st * (1 - 0.3 * p.slump);
  const N = [p.px + p.lean, p.py - tl]; const C = [(P[0] + N[0]) / 2 + p.curve + p.lean * 0.2, (P[1] + N[1]) / 2];
  let tx = N[0] - C[0], ty = N[1] - C[1]; const l = Math.hypot(tx, ty) || 1; tx /= l; ty /= l; const qx = -ty, qy = tx; // q: toward screen right
  const shH = c.sh / 2 * (1 - 0.1 * p.slump), drop = 20 - 18 * p.slump;
  const SL = [N[0] - tx * drop - qx * shH, N[1] - ty * drop - qy * shH - p.shrL];
  const SR = [N[0] - tx * drop + qx * shH, N[1] - ty * drop + qy * shH - p.shrR];
  const nl = c.neckL * (1 - 0.65 * p.slump); const NT = [N[0] + tx * nl + p.hx * 0.35, N[1] + ty * nl + p.hy * 0.3];
  const hv = rot2(0, -c.hh * 0.74, p.tilt); const H = [NT[0] + hv[0] + p.hx * 0.65, NT[1] + hv[1] + p.hy * 0.7 + p.slump * 22];
  const TL = [(p.lx - pl.x) / s, (p.ly - pl.y) / s], TR = [(p.rx - pl.x) / s, (p.ry - pl.y) / s];
  let EL = ik(SL, TL, c.L1, c.L2, p.lb), ER = ik(SR, TR, c.L1, c.L2, p.rb);
  if (p.lew > 0) EL = [lerp(EL[0], (p.lex - pl.x) / s, p.lew), lerp(EL[1], (p.ley - pl.y) / s, p.lew)];
  if (p.rew > 0) ER = [lerp(ER[0], (p.rex - pl.x) / s, p.rew), lerp(ER[1], (p.rey - pl.y) / s, p.rew)];
  const mixA = (a, b, w) => { let d = b - a; while (d > Math.PI) d -= TAU; while (d < -Math.PI) d += TAU; return a + d * w; };
  const aL = mixA(Math.atan2(TL[1] - EL[1], TL[0] - EL[0]) + p.lhr, p.lha, clamp(p.lhw)), aR = mixA(Math.atan2(TR[1] - ER[1], TR[0] - ER[0]) + p.rhr, p.rha, clamp(p.rhw));
  const st = (q) => [pl.x + q[0] * s, pl.y + q[1] * s];
  return { c, p, pl, P, N, C, T: [tx, ty], Q: [qx, qy], SL, SR, EL, ER, TL, TR, aL, aR, NT, H, st, head: st(H), handL: st(TL), handR: st(TR), neck: st(N) };
}

// ---------------------------------------------------------------- body
export function drawBody(ctx, r, o = {}) {
  const { c, p, pl, P, N, C, T, Q, SL, SR, NT, H } = r; const col = c.col; const lag = o.lag || [0, 0]; const lx = INK.light[0], ly = INK.light[1];
  const cdx = lx * 11, cdy = ly * 11;
  ctx.save(); ctx.translate(pl.x, pl.y); ctx.scale(pl.s, pl.s);
  const sp = (u) => { const a = 1 - u; return [a * a * P[0] + 2 * a * u * C[0] + u * u * N[0], a * a * P[1] + 2 * a * u * C[1] + u * u * N[1]]; };
  const tg = (u) => { let x = 2 * (1 - u) * (C[0] - P[0]) + 2 * u * (N[0] - C[0]), y = 2 * (1 - u) * (C[1] - P[1]) + 2 * u * (N[1] - C[1]); const m = Math.hypot(x, y) || 1; return [x / m, y / m]; };
  const side = (u, hw, sg) => { const q = sp(u), t = tg(u); return [q[0] - sg * t[1] * hw, q[1] + sg * t[0] * hw]; };
  const aw = c.armW[0]; const ext = o.standing ? 30 : 90; const br = 1 + 0.012 * (o.breath || 0);
  const nkL = [N[0] - Q[0] * c.neckW * 0.62, N[1] - Q[1] * c.neckW * 0.62 + 3], nkR = [N[0] + Q[0] * c.neckW * 0.62, N[1] + Q[1] * c.neckW * 0.62 + 3];
  const shLt = [SL[0] - aw * 0.10, SL[1] - aw * 0.47], shRt = [SR[0] + aw * 0.10, SR[1] - aw * 0.47];
  const torso = spline([
    [P[0] - c.hip / 2 + 8, P[1] + ext], side(0.04, c.hip / 2, -1), side(0.45, c.waist / 2 * br, -1), side(0.76, c.chest / 2 * br, -1),
    [SL[0] - aw * 0.44, SL[1] + 6], shLt, [lerp(shLt[0], nkL[0], 0.62), lerp(shLt[1], nkL[1], 0.62) + 3], nkL, nkR,
    [lerp(shRt[0], nkR[0], 0.62), lerp(shRt[1], nkR[1], 0.62) + 3], shRt, [SR[0] + aw * 0.44, SR[1] + 6],
    side(0.76, c.chest / 2 * br, 1), side(0.45, c.waist / 2 * br, 1), side(0.04, c.hip / 2, 1), [P[0] + c.hip / 2 - 8, P[1] + ext],
  ], true, 9);
  const shapes = [];
  if (c.key === 'tall') { // the hood, bunched behind the neck, shares the torso's silhouette
    const hc = [N[0] + T[0] * 4, N[1] + T[1] * 4 + 2]; shapes.push({ pts: W(ell(hc[0], hc[1], 70, 36, Math.atan2(Q[1], Q[0]))), fill: col.top, sh: col.topSh });
  }
  shapes.push({ pts: W(torso), fill: col.top, sh: col.topSh });
  group(ctx, shapes, { dx: cdx, dy: cdy, w: 4.4 });
  const ang = Math.atan2(Q[1], Q[0]);
  if (c.key === 'tall') {
    // hood interior, in the dark tone, then the neck comes out of it
    fillPts(ctx, W(ell(N[0] + T[0] * 12, N[1] + T[1] * 12, 46, 20, ang)), col.topIn);
  }
  // neck
  const nw = c.neckW / 2; const hb = [H[0] + rot2(0, c.hh * 0.55, p.tilt)[0], H[1] + rot2(0, c.hh * 0.55, p.tilt)[1]];
  const neck = [[N[0] - Q[0] * nw, N[1] - Q[1] * nw + 14], [hb[0] - nw * 0.92, hb[1]], [hb[0] + nw * 0.92, hb[1]], [N[0] + Q[0] * nw, N[1] + Q[1] * nw + 14]];
  fillPts(ctx, W(poly(neck)), col.skinSh);
  inkLine(ctx, W(line(neck[0][0], neck[0][1], neck[1][0], neck[1][1])), { w: 3.6, t0: 1, t1: 1 }); inkLine(ctx, W(line(neck[3][0], neck[3][1], neck[2][0], neck[2][1])), { w: 3.6, t0: 1, t1: 1 });
  if (c.key === 'tall') {
    // hood front edges cross below the throat; two drawstrings hang and drag behind the body's motion
    const v = [N[0] - T[0] * 34, N[1] - T[1] * 34];
    const eL = [N[0] - Q[0] * 52, N[1] - Q[1] * 52 - 4], eR = [N[0] + Q[0] * 52, N[1] + Q[1] * 52 - 4];
    const fl = spline([eL, [N[0] - Q[0] * 40, N[1] + 16], [v[0] - 12, v[1] - 6], v, [v[0] + 12, v[1] - 6], [N[0] + Q[0] * 40, N[1] + 16], eR], false, 6);
    const band = fl.concat(spline([eR, [N[0] + Q[0] * 30 + 2, N[1] + 2], [N[0], N[1] + 12], [N[0] - Q[0] * 30 - 2, N[1] + 2], eL], false, 6));
    fillPts(ctx, W(band), col.top); inkLine(ctx, W(fl), { w: 4.2, t0: 0.5, t1: 0.5 });
    inkLine(ctx, W(spline([[N[0] - Q[0] * 30, N[1] + 2], [N[0], N[1] + 13], [N[0] + Q[0] * 30, N[1] + 2]], false, 6)), { w: 3 });
    for (const sg of [-1, 1]) {
      const a = [v[0] + sg * 13, v[1] - 2]; const sw = clamp(lag[0] * 0.9, -26, 26) + sg * 3, len = 62 + sg * 6 + clamp(lag[1] * 0.4, -10, 10);
      const b = [a[0] + sw, a[1] + len]; const st = quad(a[0], a[1], a[0] + sw * 0.15, a[1] + len * 0.6, b[0], b[1], 5);
      inkLine(ctx, W(st), { w: 6.5, t0: 1, t1: 1, vary: 0.1 }); inkLine(ctx, W(st), { w: 3, t0: 1, t1: 1, vary: 0.1, color: '#f6e9c8' });
      const tip = W(capsule(b[0], b[1], b[0] + sw * 0.06, b[1] + 9, 3.6)); group(ctx, [{ pts: tip, fill: '#f6e9c8' }], { w: 1.6 });
    }
    // kangaroo pocket edge
    const pk = sp(0.2); inkLine(ctx, W(spline([[pk[0] - 50, pk[1] + 26], [pk[0] - 40, pk[1] - 10], [pk[0], pk[1] - 18], [pk[0] + 40, pk[1] - 10], [pk[0] + 50, pk[1] + 26]], false, 7)), { w: 3 });
  } else {
    // shirt: placket, pocket, collar leaves and a loosened tie that swings late
    const top = [N[0] - T[0] * 6, N[1] - T[1] * 6], mid = sp(0.3);
    inkLine(ctx, W(quad(top[0] + 10, top[1], (top[0] + mid[0]) / 2 + 12, (top[1] + mid[1]) / 2, mid[0] + 8, mid[1] + 40, 7)), { w: 2.6 });
    const pk = side(0.66, c.chest / 2 * 0.55, 1); inkLine(ctx, W(spline([[pk[0] - 16, pk[1] - 8], [pk[0] - 15, pk[1] + 16], [pk[0], pk[1] + 22], [pk[0] + 15, pk[1] + 16], [pk[0] + 16, pk[1] - 8]], false, 6)), { w: 2.6 });
    const sw = clamp(lag[0] * 1.1, -34, 34);
    const kn = [top[0] + 2, top[1] + 30]; const tip = [kn[0] + sw + 4, kn[1] + 118 + clamp(lag[1] * 0.3, -8, 8)];
    const tie = spline([[kn[0] - 9, kn[1] + 4], [kn[0] - 17 + sw * 0.4, kn[1] + 70], [tip[0] - 15, tip[1] - 16], tip, [tip[0] + 15, tip[1] - 18], [kn[0] + 19 + sw * 0.4, kn[1] + 66], [kn[0] + 9, kn[1] + 4]], true, 7);
    const knot = spline([[kn[0] - 13, kn[1] - 12], [kn[0] + 13, kn[1] - 12], [kn[0] + 9, kn[1] + 10], [kn[0] - 9, kn[1] + 10]], true, 5);
    group(ctx, [{ pts: W(tie), fill: col.tie, sh: col.tieSh }, { pts: W(knot), fill: col.tie }], { w: 3.4, dx: cdx * 0.6, dy: cdy * 0.6 });
    // collar leaves
    const cl = (sg) => spline([[N[0] + sg * Q[0] * (nw + 2), N[1] - 8], [N[0] + sg * Q[0] * (nw + 26), N[1] + 4], [N[0] + sg * 40, N[1] + 46], [N[0] + sg * 10, N[1] + 30], [N[0] + sg * 2, N[1] + 6]], true, 6);
    group(ctx, [{ pts: W(cl(-1)), fill: col.top, sh: col.topSh }, { pts: W(cl(1)), fill: col.top }], { w: 3.4, dx: cdx * 0.5, dy: cdy * 0.5 });
  }
  drawHead(ctx, r, lag);
  ctx.restore();
}

function eyeDraw(ctx, c, p, ex, ey, rx, ry, sd) {
  const col = c.col; const lid = clamp(p.lid, 0, 1), low = clamp(p.lidLow, 0, 1); const sl = p.lidSl * sd * ry * 0.5;
  if (lid >= 0.94) { // closed: a single line, arched when happy
    const up = low > 0.35 ? -ry * 0.42 : ry * 0.28; const y = ey + (low > 0.35 ? ry * 0.1 : ry * 0.25);
    inkLine(ctx, W(quad(ex - rx * 0.95, y - sl * 0.4, ex, y + up * 2 - up * 0.2, ex + rx * 0.95, y + sl * 0.4)), { w: 5, t0: 0.35, t1: 0.35 }); return;
  }
  const pts = W(ell(ex, ey, rx, ry));
  fillPts(ctx, pts, col.white);
  ctx.save(); clipPts(ctx, pts);
  ctx.fillStyle = 'rgba(96,104,160,0.24)'; ctx.beginPath(); ctx.ellipse(ex, ey - ry * 1.42, rx * 1.5, ry * 0.9, 0, 0, TAU); ctx.fill();
  const pr = c.pupil * p.pup * Math.sqrt(p.es); const pxx = ex + clamp(p.gx, -1, 1) * (rx - pr * 0.75), pyy = ey + clamp(p.gy, -1, 1) * (ry - pr * 0.8);
  ctx.fillStyle = INK.color; ctx.beginPath(); ctx.ellipse(pxx, pyy, pr, pr * 1.12, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(pxx - pr * 0.36, pyy - pr * 0.42, pr * 0.3, 0, TAU); ctx.fill();
  const lidY = ey - ry + 2 * ry * lid; const arch = ry * 0.5 * (1 - lid);
  const lc = quad(ex - rx - 3, lidY + arch * 0.55 - sl, ex, lidY - arch * 0.75, ex + rx + 3, lidY + arch * 0.55 + sl, 4);
  if (lid > 0.02) { ctx.fillStyle = col.skin; ctx.beginPath(); ctx.moveTo(ex - rx - 6, ey - ry - 8); ctx.lineTo(ex + rx + 6, ey - ry - 8); for (let i = lc.length - 1; i >= 0; i--) ctx.lineTo(lc[i][0], lc[i][1]); ctx.closePath(); ctx.fill(); }
  let lw = null;
  if (low > 0.02) { const y = ey + ry - 2 * ry * low * 0.55; lw = quad(ex - rx - 3, y + ry * 0.3, ex, y - ry * 0.45, ex + rx + 3, y + ry * 0.3, 4); ctx.fillStyle = col.skin; ctx.beginPath(); ctx.moveTo(ex - rx - 6, ey + ry + 8); ctx.lineTo(ex + rx + 6, ey + ry + 8); for (let i = lw.length - 1; i >= 0; i--) ctx.lineTo(lw[i][0], lw[i][1]); ctx.closePath(); ctx.fill(); }
  if (lid > 0.02) inkLine(ctx, W(lc), { w: 5.2, t0: 1, t1: 1 });
  if (lw) inkLine(ctx, W(lw), { w: 3.2, t0: 1, t1: 1 });
  ctx.restore();
  // the rim of the eye is not drawn below a raised lower lid: the cheek takes over there (a ring there reads as glasses)
  if (lw) { ctx.save(); ctx.beginPath(); ctx.moveTo(ex - rx - 9, ey - ry - 9); ctx.lineTo(ex + rx + 9, ey - ry - 9); ctx.lineTo(ex + rx + 9, lw[lw.length - 1][1]); for (let i = lw.length - 1; i >= 0; i--) ctx.lineTo(lw[i][0], lw[i][1]); ctx.lineTo(ex - rx - 9, lw[0][1]); ctx.closePath(); ctx.clip(); }
  inkLine(ctx, pts, { closed: true, w: 3, lightW: 0 });
  if (lw) ctx.restore();
  if (lid <= 0.02) inkLine(ctx, W(ell(ex, ey, rx, ry, 0, Math.PI * 1.08, Math.PI * 1.92)), { w: 5, t0: 0.4, t1: 0.4 });
}

function mouthDraw(ctx, c, p, cx, cy) {
  const col = c.col; const w = c.mouthW * p.mw, sm = p.ms, op = clamp(p.mo, 0, 1.4), Hh = c.mouthH * op;
  ctx.save(); ctx.translate(cx + p.mx, cy + p.my); ctx.rotate(p.mt);
  const yc = -sm * w * 0.36;
  if (op < 0.07) {
    const ym = sm * w * 0.42; const pts = W(quad(-w, yc, 0, 2 * ym - yc, w, yc, 4)); inkLine(ctx, pts, { w: 4.6, t0: 0.4, t1: 0.4 });
    if (sm > 0.45) for (const sg of [-1, 1]) inkLine(ctx, W(quad(sg * (w + 5), yc - 7, sg * (w + 1), yc - 1, sg * (w + 6), yc + 6, 3)), { w: 3 });
    if (p.tout > 0.05) { const t = W(ell(w * 0.55, yc * 0.3 + sm * 6 + 1, 8 * p.tout, 9 * p.tout, 0.3)); group(ctx, [{ pts: t, fill: col.tongue }], { w: 2.2 }); }
  } else {
    const k = clamp(sm, 0, 1); const yU = yc + sm * 5 - Hh * 0.36 * (1 - k), yL = yU + Hh;
    const up = quad(-w, yc, 0, 2 * yU - yc, w, yc, 4), lo = quad(w, yc, 0, 2 * yL - yc, -w, yc, 4); const pts = W(up.concat(lo.slice(1, -1)));
    fillPts(ctx, pts, col.mouth);
    ctx.save(); clipPts(ctx, pts);
    if (p.tongue > 0.02) { ctx.fillStyle = col.tongue; ctx.beginPath(); ctx.ellipse(w * 0.08, yL + Hh * 0.08, w * 0.62, Hh * 0.42 * p.tongue, 0, 0, TAU); ctx.fill(); }
    if (p.teeth > 0.02) { const th = Math.min(Hh * 0.34, 11) * p.teeth; ctx.fillStyle = col.white; ctx.beginPath(); ctx.moveTo(-w - 2, yc - 20); ctx.lineTo(w + 2, yc - 20); ctx.lineTo(w + 2, yc + th); ctx.quadraticCurveTo(0, 2 * (yU + th) - (yc + th), -w - 2, yc + th); ctx.closePath(); ctx.fill(); }
    ctx.restore();
    inkLine(ctx, pts, { closed: true, w: 3.8, lightW: 0 });
    if (sm > 0.45) for (const sg of [-1, 1]) inkLine(ctx, W(quad(sg * (w + 6), yc - 8, sg * (w + 1), yc - 1, sg * (w + 7), yc + 6, 3)), { w: 3 });
  }
  ctx.restore();
}

function drawHead(ctx, r, lag) {
  const { c, p, H } = r; const col = c.col; const hw = c.hw, hh = c.hh; const tr = p.turn, nd = p.nod; const lx = INK.light[0], ly = INK.light[1];
  ctx.save(); ctx.translate(H[0], H[1]); ctx.rotate(p.tilt); ctx.scale(1 + 0.16 * p.hsq, 1 - 0.16 * p.hsq);
  const lg = rot2(lag[0], lag[1], -p.tilt);
  const dir = clamp(tr * 5, -1, 1); const fx = tr * hw * 0.3, fy = c.eyeY + nd * hh * 0.2;
  const tall = c.key === 'tall';
  const half = tall
    ? [[0, -hh], [hw * 0.62, -hh * 0.86], [hw * 0.98, -hh * 0.36], [hw * 0.96, hh * 0.2], [hw * 0.78, hh * 0.64], [hw * 0.4, hh * 0.95]]
    : [[0, -hh], [hw * 0.6, -hh * 0.9], [hw * 0.96, -hh * 0.42], [hw * 1.04, hh * 0.14], [hw * 0.9, hh * 0.62], [hw * 0.48, hh * 0.96]];
  const chin = [tr * hw * 0.1, hh * 1.01];
  const skull = spline(half.concat([chin], half.slice(1).reverse().map((q) => [-q[0], q[1]])), true, 8);
  const earY = fy + (tall ? 20 : 22), eo = tall ? hw - 3 : hw + 3, erx = tall ? 15 : 19, ery = tall ? 23 : 24;
  const earL = ell(-eo - tr * hw * 0.16, earY, erx * (1 + 0.3 * tr), ery), earR = ell(eo - tr * hw * 0.16, earY, erx * (1 - 0.3 * tr), ery);
  group(ctx, [{ pts: W(earL), fill: col.skin, sh: col.skinSh }, { pts: W(earR), fill: col.skin, sh: col.skinSh }, { pts: W(skull), fill: col.skin, sh: col.skinSh }], { dx: lx * 12, dy: ly * 12, w: 4.4 });
  for (const sg of [-1, 1]) inkLine(ctx, W(quad(sg * (eo + 4) - tr * hw * 0.16, earY - 9, sg * (eo - 5) - tr * hw * 0.16, earY + 1, sg * (eo + 3) - tr * hw * 0.16, earY + 9, 3)), { w: 2.4 });
  // blush and tired eyes
  if (p.blush > 0.02) for (const sg of [-1, 1]) { ctx.fillStyle = `rgba(236,96,84,${0.34 * p.blush})`; ctx.beginPath(); ctx.ellipse(fx + sg * (c.eyeGap + 14), fy + c.ery + 22, 19, 12, 0, 0, TAU); ctx.fill(); }
  // eyes
  const eyes = [];
  for (const sg of [-1, 1]) {
    const far = sg * tr > 0 ? Math.abs(tr) : 0, near = sg * tr < 0 ? Math.abs(tr) : 0;
    const ex = fx + sg * c.eyeGap * (1 - 0.2 * far + 0.05 * near), rx = c.erx * p.es * (1 - 0.24 * far), ry = c.ery * p.es;
    eyes.push([ex, rx, ry, sg]);
    if (p.bags > 0.02) inkLine(ctx, W(quad(ex - rx * 0.9, fy + ry + 5, ex, fy + ry + 12, ex + rx * 0.9, fy + ry + 4, 4)), { w: 2.2 * p.bags, color: col.skinSh });
    eyeDraw(ctx, c, p, ex, fy, rx, ry, sg);
  }
  // nose
  if (tall) {
    const nx = fx + tr * hw * 0.2, ny = fy + c.ery * 0.25;
    const pts = spline([[nx - dir * 3, ny], [nx + dir * 7, ny + 20], [nx + dir * (17 + Math.abs(tr) * 12), ny + 38], [nx + dir * (12 + Math.abs(tr) * 10), ny + 47], [nx - dir * 3, ny + 44]], false, 4);
    inkLine(ctx, W(pts), { w: 4.2, t0: 0.15, t1: 0.5 });
  } else {
    const nx = fx + tr * hw * 0.24 + dir * 4, ny = fy + c.ery * 0.9 + 6;
    fillPts(ctx, W(ell(nx, ny, 14, 11.5)), mixc(col.skin, '#ea8f7c', 0.5));
    inkLine(ctx, W(ell(nx, ny, 14, 11.5, 0, dir > 0 ? -0.5 : Math.PI - 2.6, dir > 0 ? 2.6 : Math.PI + 0.5)), { w: 3.6 });
    // freckles
    for (const sg of [-1, 1]) for (let k = 0; k < 3; k++) { ctx.fillStyle = 'rgba(190,104,70,0.55)'; ctx.beginPath(); ctx.arc(fx + sg * (c.eyeGap + 2 + k * 11 - (k === 1 ? 0 : 0)), fy + c.ery + 13 + (k === 1 ? 7 : 0), 2.2, 0, TAU); ctx.fill(); }
  }
  // mouth
  mouthDraw(ctx, c, p, fx * 0.9 + tr * hw * 0.08, fy + c.mouthY - nd * hh * 0.03);
  // brows: hair-dark, tapered, they do most of the acting
  for (const [ex, rx, ry, sg] of eyes) {
    const by = fy - ry - c.browGap + (sg < 0 ? p.bLy : p.bRy), ba = sg < 0 ? p.bLa : p.bRa, bl = c.browL * (rx / c.erx) * 0.5 / Math.sqrt(p.es) * p.es;
    const xi = ex - sg * bl, xo = ex + sg * bl * 1.05; const yi = by - ba * bl, yo = by + ba * bl + 3;
    inkLine(ctx, W(quad(xi, yi, ex, (yi + yo) / 2 - 8, xo, yo, 4)), { w: c.browW, t0: 0.85, t1: 0.3, color: tall ? col.hair : col.hairSh });
  }
  // hair
  if (tall) {
    const top = -hh - 50, hl = nd * hh * 0.16; const k = (y) => clamp((-y - 10) / (hh + 50)); const L = (q) => [q[0] + lg[0] * k(q[1]) * 1.0, q[1] + lg[1] * k(q[1]) * 0.7];
    const outer = spline([[-hw - 8, 16], [-hw - 20, -hh * 0.36], [-hw - 14, -hh * 0.86], [-hw * 0.62, top + 8], [-hw * 0.08, top - 8], [hw * 0.42, top + 2], [hw * 0.86, top + 30], [hw + 20, -hh * 0.52], [hw + 14, -hh * 0.06], [hw + 5, 16]].map(L), false, 6);
    // scalloped tufts on the silhouette
    const n = outer.length; const tuft = outer.map((q, i) => { const u = i / (n - 1); const a = Math.sin(u * Math.PI); const b = 6.5 * a * Math.sin(u * TAU * 4.6 + 0.6); const pr = outer[Math.max(0, i - 1)], nx = outer[Math.min(n - 1, i + 1)]; let tx = nx[0] - pr[0], ty = nx[1] - pr[1]; const m = Math.hypot(tx, ty) || 1; return [q[0] + ty / m * b, q[1] - tx / m * b]; });
    const line2 = spline([[hw + 3, 14], [hw - 2, -hh * 0.2], [hw * 0.6 + fx * 0.5, -hh * 0.5 + hl], [hw * 0.22 + fx * 0.6, -hh * 0.36 + hl], [-hw * 0.1 + fx * 0.6, -hh * 0.56 + hl], [-hw * 0.52 + fx * 0.5, -hh * 0.4 + hl], [-hw + 4, -hh * 0.16], [-hw - 4, 14]], false, 6);
    const hair = W(tuft.concat(line2));
    group(ctx, [{ pts: hair, fill: col.hair }], { w: 4.6 });
    ctx.save(); clipPts(ctx, hair);
    inkLine(ctx, W(spline([[-hw * 0.9, -hh * 0.7], [-hw * 0.5, top + 30], [hw * 0.1, top + 16], [hw * 0.55, top + 30]].map(L), false, 6)), { w: 10, color: col.hairHi, t0: 0.1, t1: 0.1 });
    inkLine(ctx, W(spline([[hw * 0.2, -hh * 0.52 + hl], [hw * 0.3, -hh * 0.8], [hw * 0.62, -hh * 0.98]].map(L), false, 6)), { w: 5, color: col.hairHi, t0: 0.1, t1: 0.1 });
    ctx.restore();
  } else {
    const hl = nd * hh * 0.16; const L = (q) => [q[0] + lg[0] * 0.3, q[1]];
    const outer = spline([[-hw - 5, 12], [-hw - 9, -hh * 0.45], [-hw * 0.74, -hh - 6], [-hw * 0.1, -hh - 17], [hw * 0.62, -hh - 12], [hw + 7, -hh * 0.5], [hw + 5, 12]].map(L), false, 6);
    const line2 = spline([[hw + 1, 10], [hw - 5, -hh * 0.2], [hw * 0.66 + fx * 0.5, -hh * 0.56 + hl], [hw * 0.1 + fx * 0.6, -hh * 0.44 + hl], [-hw * 0.34 + fx * 0.6, -hh * 0.6 + hl], [-hw * 0.6 + fx * 0.5, -hh * 0.5 + hl], [-hw + 6, -hh * 0.14], [-hw - 1, 10]], false, 6);
    // cowlick: a tuft at the crown that follows through
    const cb = [-hw * 0.22, -hh - 10], ct = [cb[0] + 20 + lg[0] * 1.6, cb[1] - 36 + lg[1] * 0.9];
    const cow = spline([[cb[0] - 13, cb[1] + 8], [cb[0] - 4 + lg[0] * 0.6, cb[1] - 22], ct, [cb[0] + 16 + lg[0] * 0.7, cb[1] - 12], [cb[0] + 18, cb[1] + 8]], true, 5);
    const hair = W(outer.concat(line2));
    group(ctx, [{ pts: W(cow), fill: col.hair }, { pts: hair, fill: col.hair }], { w: 4.4 });
    ctx.save(); clipPts(ctx, hair);
    inkLine(ctx, W(spline([[-hw * 0.8, -hh * 0.62], [-hw * 0.3, -hh - 2], [hw * 0.3, -hh - 2], [hw * 0.75, -hh * 0.7]], false, 6)), { w: 9, color: col.hairHi, t0: 0.1, t1: 0.1 });
    inkLine(ctx, W(quad(-hw * 0.36 + fx * 0.6, -hh * 0.6 + hl, -hw * 0.3, -hh * 0.86, -hw * 0.12, -hh - 6, 5)), { w: 3, color: col.hairSh });
    ctx.restore();
  }
  ctx.restore();
}

// ---------------------------------------------------------------- arms and hands
export function drawHand(ctx, c, x, y, ang, flip, hp) {
  const col = c.col; ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(c.hand, c.hand * flip);
  const sp = hp.sp, cu = hp.cu, th = hp.th, pt = hp.pt || 0; const shapes = [];
  const base = [[39, -17], [43, 0], [39, 17]], lens = [35, 38, 31];
  for (let k = 0; k < 3; k++) {
    const ck = k === 0 ? lerp(cu, 0, pt) : lerp(cu, Math.max(cu, 0.95), pt); const a = (k - 1) * (0.1 + sp * 0.5); const L = lens[k] * (1 - 0.66 * ck); const bx = base[k][0] - ck * 5, by = base[k][1];
    shapes.push({ pts: W(capsule(bx - 10, by, bx + Math.cos(a) * L, by + Math.sin(a) * L, 7.4, 7 - ck)), fill: col.skin });
  }
  const ta = -(0.35 + th * 1.05), tl = 31 * (1 - 0.3 * cu * (1 - th));
  shapes.push({ pts: W(capsule(12, -13, 12 + Math.cos(ta) * tl, -13 + Math.sin(ta) * tl, 9, 7.6)), fill: col.skin });
  shapes.push({ pts: W(spline([[-7, -17], [14, -24], [38, -24], [47 - cu * 4, 0], [38, 24], [14, 23], [-7, 17]], true, 6)), fill: col.skin });
  group(ctx, shapes, { w: 3.5, lightW: 0.2 });
  if (cu > 0.6) for (let k = 0; k < 2; k++) inkLine(ctx, W(quad(40 - cu * 5, -8 + k * 17, 46 - cu * 5, -8 + k * 17 + 2, 51 - cu * 5, -8 + k * 17, 3)), { w: 2.2 * smooth(0.6, 0.9, cu) });
  ctx.restore();
}
const handPose = (p, s) => (s === 'L' ? { sp: p.lsp, cu: p.lcu, th: p.lth, pt: p.lpt } : { sp: p.rsp, cu: p.rcu, th: p.rth, pt: p.rpt });

export function drawArm(ctx, r, sd, o = {}) {
  const { c, p, pl } = r; const col = c.col; const S = sd === 'L' ? r.SL : r.SR, El = sd === 'L' ? r.EL : r.ER, Tg = sd === 'L' ? r.TL : r.TR, ang = sd === 'L' ? r.aL : r.aR;
  const lx = INK.light[0], ly = INK.light[1];
  ctx.save(); ctx.translate(pl.x, pl.y); ctx.scale(pl.s, pl.s);
  const [w0, w1, w2] = c.armW;
  const smear = o.smear; // [dx, dy] in local units: where the hand was one drawing ago
  if (smear && Math.hypot(smear[0], smear[1]) > 26) {
    // smear frame: two fading echoes of the hand, close behind it on its path
    const m = Math.hypot(smear[0], smear[1]), k = Math.min(1, 110 / m);
    for (const [u, al] of [[0.62, 0.14], [0.3, 0.3]]) { ctx.globalAlpha = al; drawHand(ctx, c, Tg[0] + smear[0] * k * u, Tg[1] + smear[1] * k * u, ang, sd === 'L' ? p.lfl : p.rfl, handPose(p, sd)); }
    ctx.globalAlpha = 1;
  }
  if (o.onlyHand) { drawHand(ctx, c, Tg[0], Tg[1], ang, sd === 'L' ? p.lfl : p.rfl, handPose(p, sd)); ctx.restore(); return; }
  if (!o.noHand) drawHand(ctx, c, Tg[0], Tg[1], ang, sd === 'L' ? p.lfl : p.rfl, handPose(p, sd));
  // two bones, each a tapered tube with a slight bow, joined by a round elbow; one shared silhouette line.
  // The line fades out toward the shoulder so the arm grows out of the body instead of sitting on it.
  const bow = (a, b, k) => { const dx = b[0] - a[0], dy = b[1] - a[1]; return quad(a[0], a[1], (a[0] + b[0]) / 2 - dy * k, (a[1] + b[1]) / 2 + dx * k, b[0], b[1], 8); };
  const bs = sd === 'L' ? p.lb : p.rb; const tall = c.key === 'tall';
  const up = tube(bow(S, El, 0.05 * bs), (u) => lerp(w0, w1, u), true, true);
  const fw0 = tall ? w1 : w2 + 7, fw1 = tall ? w2 : w2 - 2;
  const fo = tube(bow(El, Tg, -0.04 * bs), (u) => lerp(fw0, fw1, u), true, false);
  const n = up.left.length, i0 = 0;
  const capE = []; { const cE = El, fr = up.left[n - 1]; const rr = Math.hypot(fr[0] - cE[0], fr[1] - cE[1]), a0 = Math.atan2(fr[1] - cE[1], fr[0] - cE[0]); for (let i = 1; i < 6; i++) { const a = a0 - Math.PI * i / 6; capE.push([cE[0] + Math.cos(a) * rr, cE[1] + Math.sin(a) * rr]); } }
  const upLine = W(up.left.slice(i0).concat(capE, up.right.slice(i0).reverse()));
  const upPts = W(up.pts), foPts = W(fo.pts); const sleeve = tall ? col.top : col.top, sleeveSh = col.topSh;
  if (tall) {
    inkLine(ctx, upLine, { w: 8.8, t0: 0.7, t1: 0.7 }); inkLine(ctx, foPts, { closed: true, w: 8.8 });
    crescent(ctx, upPts, sleeve, sleeveSh, lx * 9, ly * 9); crescent(ctx, foPts, sleeve, sleeveSh, lx * 9, ly * 9);
    // ribbed cuff
    const m = fo.left.length; const a = [(fo.left[m - 3][0] + fo.right[m - 3][0]) / 2, (fo.left[m - 3][1] + fo.right[m - 3][1]) / 2], b = Tg;
    const cuff = tube(line(a[0], a[1], b[0] + (b[0] - a[0]) * 0.25, b[1] + (b[1] - a[1]) * 0.25, 4), () => w2 * 1.0, false, false);
    group(ctx, [{ pts: W(cuff.pts), fill: col.topSh }], { w: 3.6 });
  } else {
    group(ctx, [{ pts: foPts, fill: col.skin, sh: col.skinSh }], { w: 3.8, dx: lx * 7, dy: ly * 7 });
    inkLine(ctx, upLine, { w: 8.8, t0: 0.7, t1: 0.7 }); crescent(ctx, upPts, sleeve, sleeveSh, lx * 9, ly * 9);
    // the rolled cuff sits at the elbow, across the forearm
    let dx = Tg[0] - El[0], dy = Tg[1] - El[1]; const dl = Math.hypot(dx, dy) || 1; dx /= dl; dy /= dl;
    const roll = tube(line(El[0] + dx * w1 * 0.2, El[1] + dy * w1 * 0.2, El[0] + dx * (w1 * 0.2 + 15), El[1] + dy * (w1 * 0.2 + 15), 4), () => fw0 + 9, false, false);
    group(ctx, [{ pts: W(roll.pts), fill: col.top, sh: col.topSh }], { w: 3.6, dx: lx * 5, dy: ly * 5 });
  }
  ctx.restore();
}

// legs: seen under the table (seated) or behind it (standing). Stage coordinates, kept simple and in shadow.
export function drawLegs(ctx, c, feet, s = 1) {
  const col = c.col;
  for (const f of feet) { // f: {kx, ky, fx, fy, dir}
    const cen = spline([[f.kx, f.ky], [(f.kx + f.fx) / 2 + (f.bow || 0), (f.ky + f.fy) / 2], [f.fx, f.fy]], false, 10);
    const tb = tube(cen, (u) => lerp(58, 44, u) * s, true, false);
    const d = f.dir || 1; const shoe = spline([[f.fx - 30 * s * d, f.fy - 14 * s], [f.fx + 10 * s * d, f.fy - 18 * s], [f.fx + 58 * s * d, f.fy + 6 * s], [f.fx + 62 * s * d, f.fy + 26 * s], [f.fx - 32 * s * d, f.fy + 26 * s]], true, 7);
    group(ctx, [{ pts: W(shoe), fill: col.shoe }, { pts: W(tb.pts), fill: col.legs, sh: col.legsSh }], { w: 4 * s, dx: 8, dy: -6 });
    inkLine(ctx, W(line(f.fx - 30 * s * d, f.fy + 17 * s, f.fx + 60 * s * d, f.fy + 17 * s)), { w: 5 * s, color: col.shoeSh, t0: 1, t1: 1 });
  }
}
