// puppet.js: jointed cut-paper puppets. Each part is its own piece of paper pinned with a brass split pin at the
// shoulder, elbow, wrist, hip, knee, ankle and neck. Poses move pivots only (the cut never changes); arms and
// legs are solved (two-bone IK) so a hand lands exactly on what it holds and feet stay planted.
// Authoring space: the puppet faces +x, y down. dir = -1 mirrors it.
import * as THREE from 'three';
import { piece, put, brad, painted, kraft, stripes, gingham, rng, rgb, shade, mixc, lerp, clamp, circle, ellipse, poly, rect, rrect, limb, mk as mkc, ctx2d, TN } from './paper.js';

const SKIN = [233, 186, 146], SKIN_D = [214, 160, 122], MOUTH = [112, 40, 46];
const TINT_FAR = 0xc4c0c8;

const HANDS = {
  mitt: 'M -13 -6 L 13 -6 C 16 6 25 9 27 19 C 28 27 20 29 15 22 C 17 34 14 46 4 48 C -8 50 -17 38 -16 20 Z',
  fist: 'M -13 -6 L 13 -6 C 20 2 23 20 16 30 C 8 39 -10 39 -16 28 C -20 16 -18 2 -13 -6 Z',
  open: 'M -13 -6 L 13 -6 C 18 4 29 3 33 11 C 35 18 28 22 20 18 L 19 27 C 24 36 25 47 20 49 C 15 50 12 43 11 36 C 12 46 11 57 5 58 C -1 58 -1 48 -2 40 C -2 50 -6 57 -11 55 C -15 53 -13 42 -12 34 C -15 42 -20 47 -23 44 C -27 39 -20 26 -17 14 Z',
  point: 'M -13 -6 L 13 -6 C 20 2 22 18 16 28 C 12 33 6 34 3 32 L 4 55 C 4 63 -7 63 -7 55 L -7 32 C -14 32 -19 22 -17 8 Z',
};
const THUMB = 'M 3 5 C 14 4 22 11 20 22 C 13 27 4 23 1 14 Z';
const MOUTHS = {
  flat: rrect(-10, -2.2, 20, 4.4, 2.2),
  frown: 'M -12 5 Q 0 -8 12 5 Q 0 -1.5 -12 5 Z',
  o: ellipse(0, 0, 5.5, 6.5),
  oh: ellipse(0, 1, 9, 11.5),
  smile: 'M -13 -4 Q 0 10 13 -4 Q 0 3 -13 -4 Z',
  grin: 'M -16 -6 Q 0 -2 16 -6 Q 14 15 0 15 Q -14 15 -16 -6 Z',
  smirk: 'M -11 2 Q 2 3 12 -4 L 13 -0.5 Q 3 7 -11 6 Z',
};

export class Puppet {
  /** spec: { dir, x, y (hip), dims, stocks: { top, topD, bottom, shoe, hair }, kind: 'A' | 'B' } */
  constructor(spec, addMesh) {
    this.s = spec; this.dir = spec.dir; this.P = {}; this.brads = []; this.eyeKey = ['', '']; this.id = spec.id || 1;
    const S = spec, T = S.torso, bw = S.bw, fw = S.fw, st = S.stocks, me = this;
    const mk = (name, o, z, tint) => { const m = piece(o); if (tint) m.material.color.set(tint); m.userData.z = z; me.P[name] = m; addMesh(m); return m; };
    const pin = (name, r, z) => { const b = brad(r); b.userData.z = z; me.P[name] = b; me.brads.push(b); addMesh(b); return b; };
    const skin = S.skinStock;
    // ---- legs
    const shoeD = 'M -20 -17 L 12 -19 C 22 -9 44 -3 60 4 C 73 9 75 22 68 25 L -22 25 C -29 12 -27 -4 -20 -17 Z';
    const shoePaint = (g) => { g.fillStyle = rgb(S.sole, 0.95); g.fillRect(-30, 16, 110, 12); g.strokeStyle = rgb(S.lace, 0.8); g.lineWidth = 2.2; g.lineCap = 'round'; for (let k = 0; k < 3; k++) { g.beginPath(); g.moveTo(10 + k * 9, -12 + k * 4.5); g.lineTo(18 + k * 9, -4 + k * 4.5); g.stroke(); } if (S.shoeStripe) { g.fillStyle = rgb(S.shoeStripe, 0.9); g.fillRect(-26, 2, 22, 5); } };
    for (const [side, zo, tint] of [['F', -17, TINT_FAR], ['N', -13, 0]]) {
      mk('shin' + side, { d: limb(S.shin, S.shinW[0], S.shinW[1]), stock: st.bottom, prot: 1.5, paint: (g) => { g.fillStyle = rgb(S.cuff, 0.9); g.fillRect(-40, S.shin - 10, 80, 40); g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(-40, S.shin - 12, 80, 2.5); } }, zo - 0.5, tint);
      mk('thigh' + side, { d: limb(S.thigh, S.thighW[0], S.thighW[1]), stock: st.bottom, prot: 1.5 }, zo, tint);
      mk('shoe' + side, { d: shoeD, stock: st.shoe, paint: shoePaint }, zo - 0.25, tint);
      pin('kneePin' + side, 4.6, zo + 0.3);
    }
    // ---- far arm (behind the body)
    const armPieces = (side, zo, tint) => {
      mk('uarm' + side, { d: limb(S.uarm, S.uarmW[0], S.uarmW[1]), stock: st.top, prot: 1.45 }, zo, tint);
      mk('farm' + side, { d: limb(S.farm, S.farmW[0], S.farmW[1]), stock: S.bareArms ? skin : st.top, prot: 1.45, paint: (g) => {
        if (S.bareArms) { g.fillStyle = g.createPattern(st.top, 'repeat'); g.fillRect(-40, -40, 80, 62); g.fillStyle = 'rgba(40,50,80,0.25)'; g.fillRect(-40, 19, 80, 3); g.fillStyle = 'rgba(255,255,255,0.5)'; g.fillRect(-40, 10, 80, 2); }
        else { g.fillStyle = rgb(S.cuffTop, 0.92); g.fillRect(-40, S.farm - 12, 80, 50); g.strokeStyle = 'rgba(0,0,0,0.16)'; g.lineWidth = 1.4; for (let x = -18; x < 20; x += 5) { g.beginPath(); g.moveTo(x, S.farm - 11); g.lineTo(x, S.farm + 26); g.stroke(); } }
      } }, zo + 1.5, tint);
      for (const h in HANDS) mk('hand' + side + '_' + h, { d: HANDS[h], stock: skin, res: 2.5, core: [250, 232, 214], paint: (g) => { g.strokeStyle = 'rgba(150,96,70,0.5)'; g.lineWidth = 1.5; g.lineCap = 'round'; if (h === 'mitt') for (const x of [-7, -1, 5]) { g.beginPath(); g.moveTo(x, 30); g.lineTo(x + 1, 42); g.stroke(); } if (h === 'fist' || h === 'point') for (const y of [14, 21, 28]) { g.beginPath(); g.moveTo(-14, y); g.lineTo(h === 'point' && y > 26 ? -8 : 2, y + 1); g.stroke(); } } }, zo + 3, tint);
      mk('thumb' + side, { d: THUMB, stock: skin, res: 2.5, core: [250, 232, 214] }, zo + 4.6, tint);
      pin('shoulderPin' + side, 5, zo + 0.4); pin('elbowPin' + side, 4.4, zo + 1.9); pin('wristPin' + side, 3.2, zo + 3.3);
    };
    armPieces('F', 2, TINT_FAR);
    // ---- trunk
    mk('pelvis', { d: 'M -36 -36 L 32 -36 Q 42 -10 35 22 Q 20 37 -8 35 Q -42 31 -42 0 Z', stock: st.bottom, prot: 1.5, paint: S.pelvisPaint }, 7);
    const chestD = `M ${-bw + 6} 30 L ${fw - 4} 30 Q ${fw + S.belly} -30 ${fw + 2} ${-T * 0.55} Q ${fw} ${-T + 30} ${fw - 24} ${-T + 5} L ${-bw + 26} ${-T + 1} Q ${-bw - 10} ${-T + 22} ${-bw - 6} ${-T * 0.5} Q ${-bw - 4} -20 ${-bw + 6} 30 Z`;
    mk('chest', { d: chestD, stock: st.top, prot: S.chestProt === undefined ? 0 : S.chestProt, paint: S.chestPaint }, 9);
    if (false) {
      mk('hood', { d: `M ${-bw - 8} ${-T + 56} Q ${-bw - 30} ${-T - 4} ${-bw + 18} ${-T - 24} Q -8 ${-T - 32} 14 ${-T - 8} L 8 ${-T + 18} Q -24 ${-T + 32} ${-bw - 8} ${-T + 56} Z`, stock: st.topD, prot: 0.6 }, 9.8);
      mk('pocket', { d: `M ${-bw + 30} -18 L ${fw - 14} -18 L ${fw - 4} 10 L ${-bw + 18} 10 Z`, stock: st.topD, prot: 1.4, core: [250, 200, 180] }, 9.6);
      for (const k of [0, 1]) mk('string' + k, { d: rrect(-2.2, 0, 4.4, 62 + k * 10, 2) + circle(0, 66 + k * 10, 4.2, 10), fill: [240, 232, 214], res: 3, coreW: 0 }, 10.6 + k * 0.1);
    } else if (S.collar) {
      mk('collarB', { d: S.collar[0], stock: st.collar || st.top, prot: 0 }, 10.2);
      mk('collarF', { d: S.collar[1], stock: st.collar || st.top, prot: 0 }, 10.3);
    }
    if (S.pocketD) mk('pocket', { d: S.pocketD, stock: st.pocket || st.top, prot: 0.8, core: [240, 220, 200] }, 9.6);
    mk('neck', { d: 'M -18 12 L 18 12 L 15 -30 L -15 -30 Z', fill: S.skinD || SKIN_D, core: [246, 224, 204] }, 10);
    // ---- head
    mk('head', { d: S.headD, stock: skin, res: 3, core: [250, 232, 214], prot: 0.3 }, 13.5);
    mk('ear', { d: ellipse(0, 0, 11, 16, -0.15), fill: S.skinD || SKIN_D, res: 3, core: [246, 224, 204], paint: (g) => { g.strokeStyle = 'rgba(150,90,70,0.6)'; g.lineWidth = 2; g.beginPath(); g.arc(1, 0, 6, 1.9, 4.6); g.stroke(); } }, 14);
    mk('cheek', { d: circle(0, 0, 12.5, 22), fill: [236, 160, 140], res: 3, coreW: 0, shadow: false }, 13.9);
    mk('nose', { d: S.noseD, fill: [226, 164, 128], res: 3, core: [250, 226, 206] }, 15.2);
    const eyeD = [ellipse(0, 0, 13, 15.5, 0, 26), ellipse(0, 0, 9.5, 14, 0, 24)];
    for (const k of [0, 1]) mk('eye' + k, { d: eyeD[k], fill: [250, 248, 240], res: 5, coreW: 0, dynamic: true, shadow: false, cutOpts: { amp: 0.25, hf: 0.1, fib: 0.1 }, paint: (g, sh, e) => {
      e = e || { px: 0, py: 0, lid: 0, low: 0 }; const R = k ? 6.6 : 7.8, rx = k ? 9.5 : 13, ry = k ? 14 : 15.5;
      const px = clamp(e.px, -1, 1) * (rx - R * 0.72), py = clamp(e.py, -1, 1) * (ry - R * 0.8);
      g.fillStyle = 'rgba(180,150,140,0.28)'; g.fillRect(-20, -20, 40, 7.5);                         // the lid's own shadow on the white
      g.fillStyle = 'rgb(34,28,40)'; g.beginPath(); g.arc(px, py, R, 0, 7); g.fill();
      g.fillStyle = 'rgba(255,255,255,0.92)'; g.beginPath(); g.arc(px - R * 0.34, py - R * 0.38, R * 0.26, 0, 7); g.fill();
      if (e.lid > 0.01) { const y = -ry + e.lid * 2 * ry; g.fillStyle = rgb(S.skinD || SKIN_D); g.fillRect(-20, -22, 40, y + 22); g.fillStyle = 'rgba(70,40,34,0.9)'; g.fillRect(-20, y - 1.2, 40, 2.4); }
      if (e.low > 0.01) { const y = ry - e.low * 2 * ry; g.fillStyle = rgb(S.skinC || SKIN); g.beginPath(); g.ellipse(0, y + 24, 22, 24, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(120,70,56,0.7)'; g.lineWidth = 1.6; g.beginPath(); g.ellipse(0, y + 24, 22, 24, 0, 3.9, 5.5); g.stroke(); }
      g.strokeStyle = 'rgba(70,44,38,0.55)'; g.lineWidth = 1.5; g.stroke(sh.p);
    } }, 14.5 + k * 0.05);
    for (const k of [0, 1]) mk('brow' + k, { d: k ? 'M -10 2 Q 0 -5 10 0 L 10 4 Q 0 0 -10 6 Z' : 'M -15 3 Q -2 -6 15 -1 L 15 4.5 Q -2 0 -15 8 Z', stock: st.hair, res: 4, coreW: 0.5, core: [200, 180, 160] }, 15.8);
    for (const m in MOUTHS) mk('mouth_' + m, { d: MOUTHS[m], fill: MOUTH, res: 5, coreW: 0, shadow: false, paint: m === 'grin' ? (g) => { g.fillStyle = 'rgb(250,246,236)'; g.fillRect(-20, -8, 40, 8.5); g.fillStyle = 'rgb(216,110,110)'; g.beginPath(); g.ellipse(1, 15, 9, 6.5, 0, 0, 7); g.fill(); } : (m === 'oh' ? (g) => { g.fillStyle = 'rgb(206,100,104)'; g.beginPath(); g.ellipse(0, 11, 7, 5, 0, 0, 7); g.fill(); } : null) }, 14.4);
    S.hair(mk, st);
    // ---- near arm (in front of everything)
    armPieces('N', 20, 0);
    pin('hipPin', 5.2, 9.4); pin('neckPin', 4, 13.9);
    this.L = { eyeC: S.eyes, mouthC: S.mouthC, browC: S.brows, noseC: S.noseC || [0, 0], earC: S.earC, cheekC: S.cheekC };
  }

  /** apply a pose. f2 = frame on twos (drives the paper jitter). */
  apply(o, f2) {
    const S = this.s, d = this.dir, P = this.P, T = S.torso, id = this.id;
    const jr = rng(f2 * 977 + id * 131 + 5); const J = (amp) => (jr() - 0.5) * 2 * amp;
    const place = (name, x, y, r, sx = 1, sy = 1, vis = true) => { const m = P[name]; m.visible = vis; if (!vis) return; put(m, x + J(0.3), y + J(0.3), r + J(0.0035), m.userData.z, sx * (m.userData.brad ? m.userData.brad : 1) * (m.userData.brad ? 1 : d), sy * (m.userData.brad || 1)); };
    const at = (F, lx, ly) => { const c = Math.cos(F.r), s = Math.sin(F.r), X = d * lx; return [F.x + X * c - ly * s, F.y + X * s + ly * c]; };
    const sub = (F, lx, ly, lr = 0) => { const p = at(F, lx, ly); return { x: p[0], y: p[1], r: F.r + d * lr }; };
    const hipF = { x: o.hip[0], y: o.hip[1], r: d * (o.pelvis || 0) };
    place('pelvis', hipF.x, hipF.y, hipF.r);
    const waist = sub(hipF, 0, -26, o.spine - (o.pelvis || 0));
    place('chest', waist.x, waist.y, waist.r);
    // legs
    for (const side of ['F', 'N']) {
      const L = o['leg' + side], H = at(hipF, side === 'F' ? 6 : -2, 2), A = L.foot;
      const { e, a1, a2 } = ik(H, A, S.thigh, S.shin, (L.bend === undefined ? -1 : L.bend) * d);
      place('thigh' + side, H[0], H[1], a1); place('shin' + side, e[0], e[1], a2);
      const an = [e[0] - Math.sin(a2) * S.shin, e[1] + Math.cos(a2) * S.shin];
      place('shoe' + side, an[0], an[1], d * (L.rot || 0)); place('kneePin' + side, e[0], e[1], a2);
    }
    place('hipPin', hipF.x - d * 2, hipF.y + 2, hipF.r);
    // trunk extras
    if (S.collar) { const c = sub(waist, 8, -T + 6); place('collarB', c.x, c.y, c.r); place('collarF', c.x, c.y, c.r); }
    if (S.pocketD) place('pocket', waist.x, waist.y, waist.r);
    const neck = sub(waist, 8, -T + 6, (o.head || 0) * 0.45); place('neck', neck.x, neck.y, neck.r);
    // head and face
    const hd = sub(neck, 2, -10, (o.head || 0) * 0.55); this.headF = hd;
    place('head', hd.x, hd.y, hd.r); place('neckPin', hd.x, hd.y, hd.r);
    const turn = o.turn || 0, nod = o.nod || 0, fx = -turn * 13, fy = nod * 9; // features slide on the head: a cheap, readable head turn
    const feat = (name, c, kx = 1, ky = 1, r = 0, sx = 1, sy = 1, vis = true) => { const p = at(hd, c[0] + fx * kx, c[1] + fy * ky); place(name, p[0], p[1], hd.r + d * r, sx, sy, vis); return p; };
    feat('ear', this.L.earC, -0.35, 0.2); feat('cheek', this.L.cheekC, 0.8, 0.9);
    feat('nose', this.L.noseC, 0.75, 1);
    let E = o.eye || [0, 0]; const lid = o.lid === undefined ? 0.1 : o.lid, es = o.eyeS || 1, low = o.low || 0;
    if (o.look) { const c = at(hd, this.L.eyeC[0][0] + 14, this.L.eyeC[0][1]), vx = o.look[0] - c[0], vy = o.look[1] - c[1], n = Math.hypot(vx, vy) || 1, cr = Math.cos(hd.r), sr = Math.sin(hd.r), k = (o.look[2] === undefined ? 1 : o.look[2]) * Math.min(1, n / 60);
      E = [d * (vx * cr + vy * sr) / n * k + E[0], (-vx * sr + vy * cr) / n * k + E[1]]; }
    for (const k of [0, 1]) {
      const key = [E[0].toFixed(2), E[1].toFixed(2), lid.toFixed(2), low.toFixed(2)].join();
      if (key !== this.eyeKey[k]) { P['eye' + k].userData.redraw({ px: E[0], py: E[1], lid, low }); this.eyeKey[k] = key; }
      feat('eye' + k, this.L.eyeC[k], k ? 1.25 : 1, 1, 0, es * (k ? 1 - 0.12 * Math.max(0, -turn) + 0.3 * Math.max(0, turn) * 0 : 1), es);
      const b = o['brow' + k] || [0, 0]; feat('brow' + k, [this.L.browC[k][0], this.L.browC[k][1] + b[0] - (es - 1) * 14], k ? 1.25 : 1, 1, b[1]);
    }
    for (const m in MOUTHS) feat('mouth_' + m, this.L.mouthC, 0.9, 1, o.mouthRot || 0, o.mouthS || 1, o.mouthS || 1, (o.mouth || 'flat') === m);
    S.placeHair(this, hd, o, place, at, sub);
    // arms
    this.hand = {};
    for (const side of ['F', 'N']) {
      const A = o['arm' + side], Sh = at(waist, side === 'F' ? S.shF[0] : S.shN[0], side === 'F' ? S.shF[1] : S.shN[1]);
      let tgt = A.hand; if (A.headRel) tgt = at(hd, A.headRel[0], A.headRel[1]); if (!tgt) { const a = waist.r + d * (A.a || 0), b = a + d * (A.b || 0); const e0 = [Sh[0] - Math.sin(a) * S.uarm, Sh[1] + Math.cos(a) * S.uarm]; tgt = [e0[0] - Math.sin(b) * S.farm, e0[1] + Math.cos(b) * S.farm]; }
      const { e, a1, a2, w } = ik(Sh, tgt, S.uarm, S.farm, (A.bend === undefined ? 1 : A.bend) * d);
      place('uarm' + side, Sh[0], Sh[1], a1); place('farm' + side, e[0], e[1], a2);
      const hr = A.rotW !== undefined ? A.rotW : a2 + d * (A.rot || 0), shape = A.shape || 'mitt';
      for (const h in HANDS) place('hand' + side + '_' + h, w[0], w[1], hr, 1, 1, h === shape);
      place('thumb' + side, w[0], w[1], hr, 1, 1, !!A.grip);
      place('shoulderPin' + side, Sh[0], Sh[1], a1); place('elbowPin' + side, e[0], e[1], a2); place('wristPin' + side, w[0], w[1], hr);
      this.hand[side] = { x: w[0], y: w[1], r: hr, palm: [w[0] - Math.sin(hr) * 20, w[1] + Math.cos(hr) * 20] };
    }
    this.waistF = waist;
  }
}
// two-bone IK: joint at H, tip at target (clamped to reach). Limbs are drawn pointing down, so the bone angle is
// measured from +y, clockwise positive (canvas convention).
export function ik(H, Tg, L1, L2, bend) {
  let dx = Tg[0] - H[0], dy = Tg[1] - H[1], D = Math.hypot(dx, dy) || 1e-6; const ux = dx / D, uy = dy / D;
  const Dc = clamp(D, Math.abs(L1 - L2) + 0.5, L1 + L2 - 0.5), a = (L1 * L1 - L2 * L2 + Dc * Dc) / (2 * Dc), h = Math.sqrt(Math.max(0, L1 * L1 - a * a));
  const e = [H[0] + ux * a - uy * h * bend, H[1] + uy * a + ux * h * bend], w = [H[0] + ux * Dc, H[1] + uy * Dc];
  return { e, w, a1: Math.atan2(-(e[0] - H[0]), e[1] - H[1]), a2: Math.atan2(-(w[0] - e[0]), w[1] - e[1]) };
}


// ------------------------------------------------------------------ the people of this film (generic: build, hair and clothes only, no likeness)
const hairSys = (parts) => ({
  hair: (mk, st) => { parts.forEach((p, k) => { const m = mk(p.name, { d: p.d, stock: p.stock ? p.stock(st) : st.hair, edge: p.edge || 'torn', res: 3, core: p.core || [226, 210, 194], seed: p.seed || 400 + k, paint: p.paint }, p.z); m.userData.t = p.t || [0, 0, 0]; m.userData.lag = p.lag || 0; }); },
  placeHair: (me, hd, o, place, at) => { for (const p of parts) { const m = me.P[p.name], [x, y, r] = m.userData.t, q = at(hd, x, y); place(p.name, q[0], q[1], hd.r + me.dir * (r + (o.tuft || 0) * m.userData.lag)); } },
});
let STK = null;
function stocks() {
  if (STK) return STK;
  STK = {
    skinO: kraft([214, 170, 130], 81, { fib: 70, laid: 0.01, mott: 0.022 }),
    skinL: kraft([238, 196, 160], 82, { fib: 70, laid: 0.01, mott: 0.022 }),
    skinB: kraft([168, 116, 84], 83, { fib: 70, laid: 0.01, mott: 0.022 }),
    shirt: kraft([246, 244, 236], 84, { fib: 120, laid: 0.015 }),
    apron: kraft([250, 250, 244], 85, { fib: 90, laid: 0.0 }),
    slacks: painted([52, 52, 62], 86, { dir: 1.5, contrast: 0.12, strokes: 100, wid: [6, 22] }),
    shoe: painted([30, 26, 26], 87, { dir: 0.2, contrast: 0.14 }),
    hairBk: painted([30, 24, 24], 88, { dir: 0.7, contrast: 0.26, strokes: 110, wid: [5, 16] }),
    hairBr: painted([96, 56, 40], 89, { dir: 0.9, contrast: 0.22, strokes: 110, wid: [5, 16] }),
    hairBl: painted([214, 180, 110], 90, { dir: 0.9, contrast: 0.2, strokes: 110, wid: [5, 16] }),
    hairGr: painted([190, 190, 186], 91, { dir: 0.9, contrast: 0.18, strokes: 110, wid: [5, 16] }),
    vest: painted([96, 104, 112], 92, { dir: 1.4, contrast: 0.12 }),
    teal: painted([46, 140, 140], 93, { dir: 1.3, contrast: 0.12 }),
    tealD: painted([30, 92, 96], 94, { dir: 1.2, contrast: 0.12 }),
    stripe: stripes(kraft([236, 232, 220], 95, { fib: 100 }), [196, 60, 60], { pitch: 26, w: 9, angle: 1, a: 0.85 }),
    khaki: painted([186, 160, 112], 96, { dir: 1.5, contrast: 0.12, strokes: 100, wid: [6, 22] }),
    mustard: painted([214, 164, 60], 97, { dir: 1.3, contrast: 0.12 }),
    brown: painted([110, 76, 52], 98, { dir: 1.5, contrast: 0.12, strokes: 100, wid: [6, 22] }),
    navy: painted([40, 52, 90], 99, { dir: 1.4, contrast: 0.12 }),
    pink: painted([232, 150, 160], 100, { dir: 1.3, contrast: 0.1 }),
    sneaker: kraft([234, 228, 212], 101, { fib: 120, laid: 0.02 }),
  };
  return STK;
}
const HEAD_A = 'M -50 -66 C -54 -118 -24 -150 14 -150 C 52 -150 72 -122 72 -84 C 72 -64 70 -44 62 -30 C 52 -8 32 4 10 4 C -26 4 -48 -24 -50 -66 Z';
const HEAD_B = 'M -56 -62 C -58 -112 -26 -142 12 -142 C 52 -142 76 -112 76 -76 C 76 -40 56 4 12 6 C -30 6 -54 -22 -56 -62 Z';
const HEAD_C = 'M -48 -70 C -50 -120 -20 -148 14 -148 C 50 -148 68 -120 68 -86 C 68 -60 64 -38 56 -24 C 46 -6 30 2 12 2 C -22 2 -46 -28 -48 -70 Z';
const apronPaint = (bw, fw, T) => (g) => { g.fillStyle = 'rgba(250,250,244,0.97)'; g.beginPath(); g.moveTo(-bw * 0.2, -T * 0.62); g.lineTo(fw - 2, -T * 0.62); g.lineTo(fw + 8, 40); g.lineTo(-bw * 0.4, 40); g.closePath(); g.fill(); g.strokeStyle = 'rgba(160,150,140,0.5)'; g.lineWidth = 2; g.stroke(); g.fillStyle = 'rgba(250,250,244,0.97)'; g.fillRect(-bw - 10, -T * 0.25, bw + fw + 20, 10); };
const apronLow = (g) => { g.fillStyle = 'rgba(250,250,244,0.97)'; g.beginPath(); g.moveTo(-26, -40); g.lineTo(44, -40); g.lineTo(46, 40); g.lineTo(-30, 40); g.closePath(); g.fill(); g.strokeStyle = 'rgba(160,150,140,0.5)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-26, 38); g.lineTo(46, 38); g.stroke(); };
function person(addMesh, dir, id, o) {
  return new Puppet({ id, dir, torso: 180, bw: 64, fw: 58, belly: 12, thigh: 155, shin: 150, thighW: [30, 24], shinW: [22, 17], uarm: 112, farm: 104, uarmW: [24, 20], farmW: [20, 16.5], bareArms: true,
    shN: [2, -148], shF: [22, -146], cuff: [40, 40, 50], cuffTop: [240, 238, 230], sole: [24, 20, 20], lace: [90, 90, 90], chestProt: 0,
    collar: ['M -30 4 L -4 -20 L 12 10 Z', 'M 46 6 L 18 -20 L 6 14 Z'],
    headD: HEAD_A, noseD: 'M -4 -14 Q 24 -2 20 10 Q 12 20 -4 14 Z', noseC: [66, -72], eyes: [[30, -88], [58, -90]], brows: [[30, -113], [59, -114]], mouthC: [47, -30], earC: [-14, -70], cheekC: [16, -56],
    ...o }, addMesh);
}
// Sam: the cook and owner. Dark combed hair, a small moustache, white shirt, white apron
export function makeSam(addMesh, dir = 1, id = 1) {
  const S = stocks();
  const parts = [
    { name: 'hairBack', d: 'M -36 -140 C -70 -128 -74 -86 -66 -54 C -60 -40 -52 -34 -42 -34 C -44 -62 -38 -86 -26 -100 Z', z: 13.2 },
    { name: 'hair', d: 'M 70 -104 C 76 -140 50 -170 6 -168 C -36 -166 -70 -136 -64 -88 C -54 -100 -40 -108 -24 -112 C 4 -120 34 -122 52 -116 C 60 -112 66 -108 70 -104 Z', z: 16.6 },
    { name: 'quiff', d: 'M -20 0 Q -10 -30 26 -30 Q 48 -26 50 -6 Q 30 -16 -20 0 Z', z: 16.9, t: [14, -146, 0.1], lag: 0.8 },
    { name: 'stache', d: 'M 30 -42 Q 46 -54 64 -46 Q 70 -42 66 -38 Q 50 -46 34 -36 Z', z: 15.4, core: [200, 180, 170] },
  ];
  return person(addMesh, dir, id, { skinStock: S.skinO, skinC: [214, 170, 130], skinD: [190, 146, 108], stocks: { top: S.shirt, topD: S.shirt, bottom: S.slacks, shoe: S.shoe, hair: S.hairBk, collar: S.shirt },
    chestPaint: apronPaint(64, 58, 180), pelvisPaint: apronLow, headD: HEAD_A, ...hairSys(parts) });
}
// a brother: tall and slim, grey waistcoat
export function makeBrotherA(addMesh, dir = 1, id = 2) {
  const S = stocks();
  const parts = [
    { name: 'hairBack', d: 'M -36 -140 C -66 -126 -70 -90 -62 -60 C -58 -48 -50 -42 -42 -42 C -44 -70 -38 -92 -26 -104 Z', z: 13.2 },
    { name: 'hair', d: 'M 66 -104 C 74 -138 46 -164 6 -164 C -34 -164 -64 -134 -60 -90 C -50 -104 -36 -112 -18 -116 C 10 -122 40 -122 66 -104 Z', z: 16.6 },
  ];
  return person(addMesh, dir, id, { torso: 196, thigh: 168, shin: 162, bw: 58, fw: 52, belly: 4, uarm: 120, farm: 110, shN: [2, -162], shF: [20, -160], skinStock: S.skinO, skinC: [214, 170, 130], skinD: [190, 146, 108],
    stocks: { top: S.vest, topD: S.vest, bottom: S.slacks, shoe: S.shoe, hair: S.hairBk, collar: S.shirt }, cuffTop: [240, 238, 230], headD: HEAD_C,
    chestPaint: (g) => { g.fillStyle = 'rgba(246,244,236,0.98)'; g.beginPath(); g.moveTo(8, -196); g.lineTo(34, -196); g.lineTo(22, -120); g.closePath(); g.fill(); g.fillStyle = 'rgba(40,40,46,0.8)'; for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(30, -110 + k * 32, 3.2, 0, 7); g.fill(); } },
    farmPaintTop: true, ...hairSys(parts) });
}
// a brother: round, receding hair, white shirt, bow tie, apron
export function makeBrotherB(addMesh, dir = 1, id = 3) {
  const S = stocks();
  const parts = [
    { name: 'hairBack', d: 'M -44 -128 C -76 -110 -76 -76 -68 -50 C -62 -38 -54 -34 -46 -36 C -46 -62 -42 -88 -30 -104 Z', z: 13.2 },
    { name: 'side', d: 'M -40 -120 C -20 -132 10 -136 30 -132 C 10 -128 -16 -122 -40 -110 Z', z: 16.6 },
  ];
  return person(addMesh, dir, id, { torso: 166, bw: 76, fw: 68, belly: 30, thigh: 138, shin: 136, thighW: [33, 27], shinW: [25, 19], uarm: 96, farm: 90, uarmW: [27, 23], farmW: [21, 18], shN: [0, -134], shF: [22, -132],
    skinStock: S.skinO, skinC: [214, 170, 130], skinD: [190, 146, 108], stocks: { top: S.shirt, topD: S.shirt, bottom: S.brown, shoe: S.shoe, hair: S.hairBk, collar: S.shirt }, headD: HEAD_B,
    noseD: 'M -4 -12 Q 14 -18 22 -4 Q 24 12 8 14 Q -2 14 -4 12 Z', noseC: [70, -66], eyes: [[32, -84], [61, -86]], brows: [[32, -108], [62, -109]], mouthC: [46, -30], earC: [-16, -64], cheekC: [14, -44],
    chestPaint: (g) => { apronPaint(76, 68, 166)(g); g.fillStyle = 'rgb(196,42,50)'; g.beginPath(); g.moveTo(10, -170); g.lineTo(28, -160); g.lineTo(10, -150); g.closePath(); g.moveTo(46, -170); g.lineTo(28, -160); g.lineTo(46, -150); g.closePath(); g.fill(); },
    pelvisPaint: apronLow, collar: ['M -36 0 Q -6 -16 30 -8 L 30 2 Q -6 -6 -36 10 Z', 'M -36 0 Q -6 -16 30 -8 L 30 2 Q -6 -6 -36 10 Z'], ...hairSys(parts) });
}
// customer 1: a woman with a high 1960s hairdo, teal top, navy slacks
export function makeCustW(addMesh, dir = 1, id = 4) {
  const S = stocks();
  const parts = [
    { name: 'hairBack', d: 'M -40 -150 C -86 -130 -88 -70 -70 -36 C -60 -20 -46 -16 -36 -20 C -46 -60 -40 -96 -26 -112 Z', z: 13.2 },
    { name: 'hair', d: 'M 72 -100 C 84 -150 54 -196 4 -196 C -46 -196 -80 -160 -70 -96 C -58 -110 -40 -118 -18 -122 C 12 -128 44 -124 72 -100 Z', z: 16.6 },
    { name: 'band', d: 'M -60 -128 Q 6 -150 70 -120 L 70 -110 Q 6 -140 -60 -118 Z', z: 16.8, stock: () => S.pink, edge: 'cut' },
  ];
  return person(addMesh, dir, id, { torso: 168, bw: 58, fw: 54, belly: 2, thigh: 146, shin: 144, thighW: [27, 21], shinW: [20, 15], uarm: 104, farm: 98, uarmW: [21, 18], farmW: [17, 14], shN: [2, -138], shF: [20, -136],
    skinStock: S.skinL, skinC: [238, 196, 160], skinD: [216, 172, 138], stocks: { top: S.teal, topD: S.tealD, bottom: S.navy, shoe: S.shoe, hair: S.hairBr, collar: S.shirt }, cuff: [30, 40, 70], cuffTop: [46, 140, 140], headD: HEAD_C,
    collar: ['M -34 0 Q -6 -14 30 -6 L 30 4 Q -6 -4 -34 10 Z', 'M -34 0 Q -6 -14 30 -6 L 30 4 Q -6 -4 -34 10 Z'],
    chestPaint: (g) => { g.fillStyle = 'rgba(250,246,236,0.9)'; for (let k = 0; k < 3; k++) { g.beginPath(); g.arc(30, -130 + k * 34, 3.2, 0, 7); g.fill(); } }, ...hairSys(parts) });
}
// customer 2: a man with a fair crew cut and a striped shirt
export function makeCustM(addMesh, dir = 1, id = 5) {
  const S = stocks();
  const parts = [
    { name: 'hairBack', d: 'M -36 -136 C -66 -124 -70 -92 -62 -66 C -58 -56 -52 -52 -44 -52 C -44 -76 -38 -96 -26 -108 Z', z: 13.2 },
    { name: 'hair', d: 'M 66 -112 C 70 -144 44 -162 6 -162 C -32 -162 -62 -138 -60 -100 C -40 -112 -10 -120 20 -122 C 40 -122 56 -118 66 -112 Z', z: 16.6 },
  ];
  return person(addMesh, dir, id, { skinStock: S.skinB, skinC: [168, 116, 84], skinD: [146, 98, 70], stocks: { top: S.stripe, topD: S.stripe, bottom: S.khaki, shoe: S.brown, hair: S.hairBk, collar: S.shirt }, cuff: [150, 128, 90], cuffTop: [236, 232, 220], headD: HEAD_A,
    noseD: 'M -4 -12 Q 14 -18 22 -4 Q 24 12 8 14 Q -2 14 -4 12 Z', ...hairSys(parts) });
}
// customer 3: an older man, grey hair, mustard cardigan
export function makeCustO(addMesh, dir = 1, id = 6) {
  const S = stocks();
  const parts = [
    { name: 'hairBack', d: 'M -40 -124 C -74 -108 -76 -76 -68 -50 C -62 -38 -54 -34 -46 -36 C -46 -62 -42 -88 -30 -100 Z', z: 13.2 },
    { name: 'side', d: 'M -44 -112 C -24 -128 8 -132 30 -128 C 8 -122 -18 -116 -44 -102 Z', z: 16.6 },
    { name: 'stache', d: 'M 30 -42 Q 46 -56 66 -46 Q 72 -40 66 -36 Q 50 -46 34 -36 Z', z: 15.4, core: [230, 230, 226] },
  ];
  return person(addMesh, dir, id, { torso: 170, bw: 70, fw: 64, belly: 22, skinStock: S.skinL, skinC: [238, 196, 160], skinD: [216, 172, 138], stocks: { top: S.mustard, topD: S.mustard, bottom: S.brown, shoe: S.shoe, hair: S.hairGr, collar: S.shirt }, cuffTop: [214, 164, 60], headD: HEAD_B,
    noseD: 'M -4 -12 Q 14 -18 22 -4 Q 24 12 8 14 Q -2 14 -4 12 Z', noseC: [70, -66], eyes: [[32, -84], [61, -86]], brows: [[32, -108], [62, -109]], mouthC: [46, -30], earC: [-16, -64], cheekC: [14, -44],
    chestPaint: (g) => { g.fillStyle = 'rgba(80,50,20,0.6)'; for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(34, -120 + k * 34, 4, 0, 7); g.fill(); } g.strokeStyle = 'rgba(120,80,30,0.5)'; g.lineWidth = 2; g.beginPath(); g.moveTo(30, -170); g.lineTo(34, 30); g.stroke(); }, ...hairSys(parts) });
}
