// puppet.js: jointed cut-paper puppets. Each part is its own piece of paper pinned with a brass split pin at the
// shoulder, elbow, wrist, hip, knee, ankle and neck. Poses move pivots only (the cut never changes); arms and
// legs are solved (two-bone IK) so a hand lands exactly on what it holds and feet stay planted.
// Authoring space: the puppet faces +x, y down. dir = -1 mirrors it.
import * as THREE from 'three';
import { piece, put, brad, painted, kraft, stripes, gingham, rng, rgb, shade, mixc, lerp, clamp, circle, ellipse, poly, rect, rrect, limb } from './paper.js';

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
  /** spec: { dir, x, y (hip), dims..., stocks: { top, topD, bottom, shoe, hair }, kind: 'A' | 'B' } */
  constructor(spec, addMesh) {
    this.s = spec; this.dir = spec.dir; this.P = {}; this.brads = []; this.eyeKey = ['', '']; this.id = spec.kind === 'A' ? 1 : 2;
    const S = spec, T = S.torso, bw = S.bw, fw = S.fw, st = S.stocks, me = this;
    const mk = (name, o, z, tint) => { const m = piece(o); if (tint) m.material.color.set(tint); m.userData.z = z; me.P[name] = m; addMesh(m); return m; };
    const pin = (name, r, z) => { const b = brad(r); b.userData.z = z; me.P[name] = b; me.brads.push(b); addMesh(b); return b; };
    const skin = S.skinStock;
    // ---- legs
    const shoeD = 'M -20 -17 L 12 -19 C 22 -9 44 -3 60 4 C 73 9 75 22 68 25 L -22 25 C -29 12 -27 -4 -20 -17 Z';
    const shoePaint = (g) => { g.fillStyle = rgb(S.sole, 0.95); g.fillRect(-30, 16, 110, 12); g.strokeStyle = rgb(S.lace, 0.8); g.lineWidth = 2.2; g.lineCap = 'round'; for (let k = 0; k < 3; k++) { g.beginPath(); g.moveTo(10 + k * 9, -12 + k * 4.5); g.lineTo(18 + k * 9, -4 + k * 4.5); g.stroke(); } if (S.kind === 'A') { g.fillStyle = rgb([200, 62, 48], 0.9); g.fillRect(-26, 2, 22, 5); } };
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
    mk('pelvis', { d: 'M -36 -36 L 32 -36 Q 42 -10 35 22 Q 20 37 -8 35 Q -42 31 -42 0 Z', stock: st.bottom, prot: 1.5 }, 7);
    const chestD = `M ${-bw + 6} 30 L ${fw - 4} 30 Q ${fw + S.belly} -30 ${fw + 2} ${-T * 0.55} Q ${fw} ${-T + 30} ${fw - 24} ${-T + 5} L ${-bw + 26} ${-T + 1} Q ${-bw - 10} ${-T + 22} ${-bw - 6} ${-T * 0.5} Q ${-bw - 4} -20 ${-bw + 6} 30 Z`;
    mk('chest', { d: chestD, stock: st.top, prot: S.kind === 'B' ? 0 : 1.4, paint: S.chestPaint }, 9);
    if (S.kind === 'A') {
      mk('hood', { d: `M ${-bw - 8} ${-T + 56} Q ${-bw - 30} ${-T - 4} ${-bw + 18} ${-T - 24} Q -8 ${-T - 32} 14 ${-T - 8} L 8 ${-T + 18} Q -24 ${-T + 32} ${-bw - 8} ${-T + 56} Z`, stock: st.topD, prot: 0.6 }, 9.8);
      mk('pocket', { d: `M ${-bw + 30} -18 L ${fw - 14} -18 L ${fw - 4} 10 L ${-bw + 18} 10 Z`, stock: st.topD, prot: 1.4, core: [250, 200, 180] }, 9.6);
      for (const k of [0, 1]) mk('string' + k, { d: rrect(-2.2, 0, 4.4, 62 + k * 10, 2) + circle(0, 66 + k * 10, 4.2, 10), fill: [240, 232, 214], res: 3, coreW: 0 }, 10.6 + k * 0.1);
    } else {
      mk('collarB', { d: `M -30 4 L -6 -18 L 10 8 Z`, stock: st.top, prot: 0 }, 10.2);
      mk('collarF', { d: `M 44 6 L 16 -18 L 6 12 Z`, stock: st.top, prot: 0 }, 10.3);
    }
    mk('neck', { d: 'M -18 12 L 18 12 L 15 -30 L -15 -30 Z', fill: SKIN_D, core: [246, 224, 204] }, 10);
    // ---- head
    mk('head', { d: S.headD, stock: skin, res: 3, core: [250, 232, 214], prot: 0.3 }, 13.5);
    mk('ear', { d: ellipse(0, 0, 11, 16, -0.15), fill: SKIN_D, res: 3, core: [246, 224, 204], paint: (g) => { g.strokeStyle = 'rgba(150,90,70,0.6)'; g.lineWidth = 2; g.beginPath(); g.arc(1, 0, 6, 1.9, 4.6); g.stroke(); } }, 14);
    mk('cheek', { d: circle(0, 0, 12.5, 22), fill: [236, 160, 140], res: 3, coreW: 0, shadow: false }, 13.9);
    mk('nose', { d: S.noseD, fill: [226, 164, 128], res: 3, core: [250, 226, 206] }, 15.2);
    const eyeD = [ellipse(0, 0, 13, 15.5, 0, 26), ellipse(0, 0, 9.5, 14, 0, 24)];
    for (const k of [0, 1]) mk('eye' + k, { d: eyeD[k], fill: [250, 248, 240], res: 5, coreW: 0, dynamic: true, shadow: false, cutOpts: { amp: 0.25, hf: 0.1, fib: 0.1 }, paint: (g, sh, e) => {
      e = e || { px: 0, py: 0, lid: 0, low: 0 }; const R = k ? 6.6 : 7.8, rx = k ? 9.5 : 13, ry = k ? 14 : 15.5;
      const px = clamp(e.px, -1, 1) * (rx - R * 0.72), py = clamp(e.py, -1, 1) * (ry - R * 0.8);
      g.fillStyle = 'rgba(180,150,140,0.28)'; g.fillRect(-20, -20, 40, 7.5);                         // the lid's own shadow on the white
      g.fillStyle = 'rgb(34,28,40)'; g.beginPath(); g.arc(px, py, R, 0, 7); g.fill();
      g.fillStyle = 'rgba(255,255,255,0.92)'; g.beginPath(); g.arc(px - R * 0.34, py - R * 0.38, R * 0.26, 0, 7); g.fill();
      if (e.lid > 0.01) { const y = -ry + e.lid * 2 * ry; g.fillStyle = rgb(SKIN_D); g.fillRect(-20, -22, 40, y + 22); g.fillStyle = 'rgba(70,40,34,0.9)'; g.fillRect(-20, y - 1.2, 40, 2.4); }
      if (e.low > 0.01) { const y = ry - e.low * 2 * ry; g.fillStyle = rgb(SKIN); g.beginPath(); g.ellipse(0, y + 24, 22, 24, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(120,70,56,0.7)'; g.lineWidth = 1.6; g.beginPath(); g.ellipse(0, y + 24, 22, 24, 0, 3.9, 5.5); g.stroke(); }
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
    if (S.kind === 'A') {
      place('hood', waist.x, waist.y, waist.r + d * (o.hoodLag || 0)); place('pocket', waist.x, waist.y, waist.r);
      for (const k of [0, 1]) { const p = at(waist, 30 + k * 12, -T + 22 + k * 3); place('string' + k, p[0], p[1], (o.strings ? o.strings[k] : 0) + waist.r * 0.25); }
    } else { const c = sub(waist, 8, -T + 6); place('collarB', c.x, c.y, c.r); place('collarF', c.x, c.y, c.r); }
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

// ------------------------------------------------------------------ the two founders (generic: build, hair and clothes only)
export function buildFounders(addMesh) {
  const skinStock = kraft(SKIN, 61, { fib: 70, laid: 0.01, mott: 0.022 });
  const coral = painted([216, 86, 60], 62, { dir: 1.3, contrast: 0.13 }), coralD = painted([182, 64, 50], 63, { dir: 0.5, contrast: 0.13 });
  const denim = painted([52, 76, 122], 64, { dir: 1.5, contrast: 0.14, strokes: 100, wid: [6, 22] });
  const sneaker = kraft([234, 228, 212], 65, { fib: 120, laid: 0.02 });
  const hairA = painted([58, 40, 34], 66, { dir: 0.9, contrast: 0.25, strokes: 110, wid: [5, 16] });
  const shirt = stripes(kraft([236, 232, 218], 67, { fib: 140, laid: 0.015 }), [78, 112, 170], { pitch: 18, w: 4.5, a: 0.85 });
  const olive = painted([124, 116, 72], 68, { dir: 1.5, contrast: 0.12 });
  const brown = painted([104, 66, 44], 69, { dir: 0.2, contrast: 0.14 });
  const hairB = painted([206, 132, 58], 70, { dir: 0.7, contrast: 0.2, strokes: 110, wid: [5, 16] });

  const A = new Puppet({ kind: 'A', dir: 1, torso: 190, bw: 62, fw: 56, belly: 6, thigh: 165, shin: 160, thighW: [29, 23], shinW: [22, 16], uarm: 120, farm: 110, uarmW: [24, 20], farmW: [20, 16.5],
    shN: [2, -156], shF: [22, -154], skinStock, stocks: { top: coral, topD: coralD, bottom: denim, shoe: sneaker, hair: hairA }, cuff: [70, 98, 150], cuffTop: [180, 62, 48], sole: [250, 246, 236], lace: [200, 62, 48],
    headD: 'M -50 -66 C -54 -118 -24 -150 14 -150 C 52 -150 72 -122 72 -84 C 72 -64 70 -44 62 -30 C 52 -8 32 4 10 4 C -26 4 -48 -24 -50 -66 Z',
    noseD: 'M -4 -14 Q 24 -2 20 10 Q 12 20 -4 14 Z', noseC: [66, -72], eyes: [[30, -88], [58, -90]], brows: [[30, -113], [59, -114]], mouthC: [45, -34], earC: [-14, -70], cheekC: [14, -50],
    chestPaint: (g) => { g.fillStyle = rgb([176, 60, 46], 0.85); g.fillRect(-90, 12, 180, 30); g.strokeStyle = 'rgba(0,0,0,0.15)'; g.lineWidth = 1.5; for (let x = -70; x < 70; x += 6) { g.beginPath(); g.moveTo(x, 13); g.lineTo(x, 32); g.stroke(); } },
    hair: (mk, st) => {
      const core = [222, 208, 196];
      mk('hairBack', { d: 'M -30 -150 C -66 -142 -72 -96 -64 -62 C -60 -44 -50 -32 -38 -30 C -40 -56 -34 -80 -22 -96 Z', stock: st.hair, edge: 'torn', res: 3, core }, 13.2);
      mk('hair', { d: 'M 71 -110 Q 86 -134 66 -150 Q 66 -176 36 -172 Q 18 -192 -10 -178 Q -40 -188 -52 -158 Q -78 -142 -66 -108 Q -70 -86 -52 -78 C -42 -90 -32 -92 -24 -94 C -6 -98 6 -110 12 -132 C 26 -118 50 -108 71 -110 Z', stock: st.hair, edge: 'torn', res: 3, core }, 16.6);
      [[-40, -150, -0.75, 1.25], [-8, -164, -0.25, 1.35], [28, -162, 0.3, 1.3], [56, -140, 0.95, 1.05], [40, -124, 1.75, 0.95]].forEach(([x, y, r, sc], k) => { const m = mk('tuft' + k, { d: `M ${-17 * sc} ${8 * sc} Q ${-24 * sc} ${-14 * sc} ${-4 * sc} ${-31 * sc} Q ${4 * sc} ${-37 * sc} ${9 * sc} ${-33 * sc} Q ${5 * sc} ${-22 * sc} ${18 * sc} ${-12 * sc} Q ${22 * sc} ${1 * sc} ${9 * sc} ${9 * sc} Z`, stock: st.hair, edge: 'torn', res: 3, core, seed: 400 + k }, 16.9 + k * 0.08); m.userData.t = [x, y, r]; });
      mk('earPencil', { d: rrect(-3.6, -74, 7.2, 74, 2), fill: [240, 196, 70], res: 3, coreW: 0.4, paint: (g) => { g.fillStyle = 'rgb(226,140,140)'; g.fillRect(-5, -76, 10, 9); g.fillStyle = 'rgb(170,176,180)'; g.fillRect(-5, -67, 10, 6); g.fillStyle = 'rgb(226,190,150)'; g.beginPath(); g.moveTo(-4, -9); g.lineTo(4, -9); g.lineTo(0, 1); g.fill(); g.fillStyle = 'rgb(50,46,50)'; g.beginPath(); g.moveTo(-1.6, -3); g.lineTo(1.6, -3); g.lineTo(0, 1); g.fill(); } }, 17.5);
    },
    placeHair: (me, hd, o, place, at) => { const p = at(hd, 0, 0); place('hairBack', p[0], p[1], hd.r); place('hair', p[0], p[1], hd.r); for (let k = 0; k < 5; k++) { const m = me.P['tuft' + k], [x, y, r] = m.userData.t, q = at(hd, x, y); place('tuft' + k, q[0], q[1], hd.r + me.dir * (r + (o.tuft || 0) * (0.7 + 0.25 * k))); }
      const q = at(hd, 10, -84); place('earPencil', q[0], q[1], hd.r - me.dir * 1.27, 1, 1, !o.pencilOff); },
  }, addMesh);

  const B = new Puppet({ kind: 'B', dir: -1, torso: 164, bw: 68, fw: 62, belly: 16, thigh: 138, shin: 138, thighW: [31, 25], shinW: [24, 18], uarm: 94, farm: 90, uarmW: [26, 22], farmW: [20, 17], bareArms: true,
    shN: [0, -132], shF: [22, -130], skinStock, stocks: { top: shirt, topD: shirt, bottom: olive, shoe: brown, hair: hairB }, cuff: [112, 104, 62], cuffTop: [236, 232, 218], sole: [60, 40, 30], lace: [70, 44, 30],
    headD: 'M -56 -62 C -58 -112 -26 -142 12 -142 C 52 -142 76 -112 76 -76 C 76 -40 56 4 12 6 C -30 6 -54 -22 -56 -62 Z',
    noseD: 'M -4 -12 Q 14 -18 22 -4 Q 24 12 8 14 Q -2 14 -4 12 Z', noseC: [70, -66], eyes: [[32, -84], [61, -86]], brows: [[32, -108], [62, -109]], mouthC: [46, -30], earC: [-16, -64], cheekC: [14, -44],
    chestPaint: (g) => { g.strokeStyle = 'rgba(60,80,120,0.5)'; g.lineWidth = 1.6; g.beginPath(); g.moveTo(34, -150); g.quadraticCurveTo(52, -60, 40, 30); g.stroke(); g.fillStyle = 'rgba(250,250,244,0.95)'; for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(40 + 6 * Math.sin(k * 0.8), -118 + k * 36, 3.6, 0, 7); g.fill(); } g.strokeStyle = 'rgba(60,80,120,0.45)'; g.strokeRect(-34, -112, 34, 34); },
    hair: (mk, st) => {
      mk('hairBack', { d: 'M -40 -136 C -66 -120 -66 -84 -60 -58 C -56 -46 -50 -40 -44 -40 C -44 -62 -40 -84 -30 -100 Z', stock: st.hair, edge: 'torn', res: 3, core: [240, 222, 196] }, 13.2);
      mk('hair', { d: 'M 76 -100 C 82 -134 50 -162 10 -160 C -32 -158 -66 -130 -62 -86 C -54 -92 -46 -98 -34 -102 C -8 -104 18 -110 40 -124 C 50 -110 64 -102 76 -100 Z', stock: st.hair, edge: 'torn', res: 3, core: [240, 222, 196] }, 16.6);
      const m = mk('tuft0', { d: 'M -22 6 Q -14 -26 20 -30 Q 34 -18 26 2 Q 6 -6 -22 6 Z', stock: st.hair, edge: 'torn', res: 3, core: [240, 222, 196], seed: 410 }, 16.9); m.userData.t = [44, -140, 0];
    },
    placeHair: (me, hd, o, place, at) => { const p = at(hd, 0, 0); place('hairBack', p[0], p[1], hd.r); place('hair', p[0], p[1], hd.r); const m = me.P.tuft0, [x, y, r] = m.userData.t, q = at(hd, x, y); place('tuft0', q[0], q[1], hd.r + me.dir * (r + (o.tuft || 0))); },
  }, addMesh);
  return { A, B };
}
