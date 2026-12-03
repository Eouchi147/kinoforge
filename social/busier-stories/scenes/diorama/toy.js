// toy.js: the two founders as chunky vinyl toys. Capsule body, big head, a face drawn on a canvas that wraps the head
// (dot eyes that look, blink, squeeze and smile, brows, a mouth with shapes), IK arms with mitten hands, IK legs that
// bend when they sit. Local frame: forward +z, up +y, the character's left is +x.
import * as THREE from 'three';
import { PAL, hex, matte, mesh, sph, cyl, cap, rbox, at, V3, DEG, ik2, span, clamp, lerp, ctex, canvas } from './kit.js';

const FS = 320;                     // face canvas size (covers 110 x 110 degrees of the head)
const PPD = FS / 110;               // pixels per degree

export const faceDefaults = () => ({ look: [0, 0], blink: 0, wide: 1, happy: 0, squeeze: 0, browL: [0, 0], browR: [0, 0], mouth: { w: 16, c: 0, o: 0, skew: 0 }, blush: 0 });

function drawFace(g, f, cfg) {
  g.clearRect(0, 0, FS, FS);
  const cx = FS / 2, ey = FS / 2 + 14, ex = 21.5 * PPD;
  const ink = hex(PAL.ink), brow = cfg.brow;
  // cheeks
  g.fillStyle = `rgba(233,97,74,${0.2 + 0.3 * f.blush})`;
  for (const s of [-1, 1]) { g.beginPath(); g.ellipse(cx + s * (ex + 26), ey + 34, 21, 12, 0, 0, 7); g.fill(); }
  // eyes
  const lx = clamp(f.look[0], -1, 1) * 15, ly = -clamp(f.look[1], -1, 1) * 11;
  for (const s of [-1, 1]) {
    const x = cx + s * ex + lx, y = ey + ly;
    const closed = Math.max(f.happy, f.squeeze);
    if (closed > 0.5) {
      g.strokeStyle = ink; g.lineWidth = 8; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath();
      if (f.squeeze >= f.happy) { g.moveTo(x - s * 14, y - 11); g.lineTo(x + s * 6, y); g.lineTo(x - s * 14, y + 11); }   // > <
      else { g.moveTo(x - 17, y + 6); g.quadraticCurveTo(x, y - 20, x + 17, y + 6); }                                     // happy arcs
      g.stroke(); continue;
    }
    const open = (1 - f.blink) * (1 - closed * 0.6);
    const rx = 15.5 * (0.9 + 0.1 * f.wide), ry = 20 * f.wide * open;
    if (open < 0.2) { g.strokeStyle = ink; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath(); g.moveTo(x - 16, y + 2); g.quadraticCurveTo(x, y + 11, x + 16, y + 2); g.stroke(); continue; }
    g.fillStyle = ink; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill();
    g.fillStyle = 'rgba(255,255,255,0.96)'; g.beginPath(); g.ellipse(x - 5 - lx * 0.12, y - ry * 0.38, 5.2, Math.min(5.2, ry * 0.4), 0, 0, 7); g.fill();
    g.fillStyle = 'rgba(255,255,255,0.6)'; g.beginPath(); g.ellipse(x + 5.5, y + ry * 0.36, 2.4, Math.min(2.4, ry * 0.3), 0, 0, 7); g.fill();
  }
  // brows: [raise, angle]; angle > 0 lifts the inner end (worry), < 0 drops it (resolve)
  g.strokeStyle = brow; g.lineWidth = 9; g.lineCap = 'round';
  for (const s of [-1, 1]) {
    const b = s < 0 ? f.browR : f.browL; const y = ey - 40 - b[0] * 17 + ly * 0.4, x = cx + s * ex + lx * 0.5, a = b[1] * 11;
    g.beginPath(); g.moveTo(x - s * 17, y - a); g.quadraticCurveTo(x, y - 3 - Math.abs(a) * 0.2, x + s * 18, y + a); g.stroke();
  }
  // mouth
  const m = f.mouth, mx = cx + (m.skew || 0) * 12 + lx * 0.35, my = ey + 50 + ly * 0.3, w = m.w, c = m.c, o = m.o;
  g.lineJoin = 'round'; g.lineCap = 'round';
  if (o < 0.06) {
    g.strokeStyle = ink; g.lineWidth = 7; g.beginPath(); g.moveTo(mx - w, my - c * 6 + (m.skew || 0) * 5); g.quadraticCurveTo(mx, my + c * 17, mx + w, my - c * 6 - (m.skew || 0) * 5); g.stroke();
  } else {
    const top = c > 0 ? c * 5 : c * 12, bot = 8 + o * 34 + Math.max(0, c) * 8;
    const path = () => { g.beginPath(); g.moveTo(mx - w, my - c * 5); g.quadraticCurveTo(mx, my + top, mx + w, my - c * 5); g.quadraticCurveTo(mx + w * 0.92, my + bot * 0.95, mx, my + bot); g.quadraticCurveTo(mx - w * 0.92, my + bot * 0.95, mx - w, my - c * 5); g.closePath(); };
    path(); g.fillStyle = '#4a1a30'; g.fill();
    g.save(); path(); g.clip();
    g.fillStyle = hex(PAL.coral); g.beginPath(); g.ellipse(mx, my + bot + 3, w * 0.68, bot * 0.5, 0, 0, 7); g.fill();
    if (c > 0.35 && o > 0.25) { g.fillStyle = hex(PAL.cream); g.fillRect(mx - w, my - 14, w * 2, 14 + bot * 0.24); }
    g.restore();
    path(); g.strokeStyle = ink; g.lineWidth = 5.5; g.stroke();
  }
}

export class Toy {
  constructor(scene, c) {
    this.c = c; this.scene = scene;
    const top = matte(c.top), topD = matte(c.topDeep), legsM = matte(c.legs), skin = matte(c.skin, { rim: 0.3, rimCol: 0xffd9c0 }), hair = matte(c.hair, { rough: 0.7 }), shoe = matte(c.shoe), cream = matte(PAL.cream);
    this.mats = { top, skin };
    const root = this.root = new THREE.Group(); scene.add(root);
    const pelvis = sph(c.bodyR * 0.99, legsM); pelvis.scale.set(1, 0.7, 0.96); pelvis.position.y = -0.03; root.add(pelvis);
    const torso = this.torso = new THREE.Group(); root.add(torso);
    const H = c.bodyL + 2 * c.bodyR; this.neckY = H - 0.2;
    const body = cap(c.bodyR, c.bodyL, top); body.position.y = H / 2 - 0.1; torso.add(body);
    // a slightly wider hem at the waist: reads as a garment, not a pill
    const hem = mesh(new THREE.TorusGeometry(c.bodyR * 0.93, 0.055, 12, 36), topD); hem.rotation.x = Math.PI / 2; hem.position.y = 0.03; hem.scale.z = 1; torso.add(hem);
    if (c.hoodie) {
      const hood = sph(0.27, topD); hood.scale.set(1.2, 0.72, 0.78); hood.position.set(0, this.neckY + 0.0, -0.21); torso.add(hood);
      const ring = mesh(new THREE.TorusGeometry(0.2, 0.075, 12, 30), topD); ring.rotation.x = Math.PI / 2 - 0.25; ring.position.set(0, this.neckY + 0.0, 0.0); torso.add(ring);
      for (const s of [-1, 1]) { const st = cyl(0.017, 0.017, 0.2, cream, { cast: false }); at(st, s * 0.075, this.neckY - 0.19, c.bodyR * 0.9, 0.12, 0, s * -0.05); torso.add(st); const bead = sph(0.028, cream, { cast: false }, 12, 8); bead.position.set(s * 0.08, this.neckY - 0.3, c.bodyR * 0.95); torso.add(bead); }
      const pocket = rbox(0.34, 0.17, 0.08, 0.04, topD, { cast: false }); pocket.position.set(0, 0.2, c.bodyR - 0.03); torso.add(pocket);
    }
    if (c.collar) {
      const ring = mesh(new THREE.TorusGeometry(0.19, 0.055, 12, 30), topD); ring.rotation.x = Math.PI / 2 - 0.2; ring.position.set(0, this.neckY + 0.0, 0.0); torso.add(ring);
      for (const s of [-1, 1]) { const col = rbox(0.17, 0.045, 0.12, 0.02, cream, { cast: false }); at(col, s * 0.09, this.neckY - 0.01, 0.2, 0.5, s * 0.35, s * -0.5); torso.add(col); }
    }
    // head
    const head = this.head = new THREE.Group(); head.position.y = this.neckY; torso.add(head);
    const R = c.headR; const skull = this.skull = sph(R, skin, {}, 40, 28); skull.scale.set(1.05, 0.95, 1.0); skull.position.set(0, R * 0.8, 0.03); head.add(skull);
    for (const s of [-1, 1]) { const ear = sph(0.085, skin, { cast: false }, 14, 10); ear.scale.set(0.6, 1, 0.85); ear.position.set(s * R * 0.98, -0.03, -0.02); skull.add(ear); }
    const nose = sph(0.052, matte(c.skinDeep ?? PAL.skinDeep, { rim: 0.2 }), { cast: false }, 14, 10); nose.position.set(0, -0.045, R * 1.0); skull.add(nose);
    // face decal shell
    this.fc = canvas(FS, FS); this.fg = this.fc.getContext('2d'); this.ftex = ctex(this.fc);
    const a = 55 * DEG; const fgeo = new THREE.SphereGeometry(R * 1.006, 32, 32, Math.PI / 2 - a, 2 * a, Math.PI / 2 - a, 2 * a);
    const fmat = new THREE.MeshStandardMaterial({ map: this.ftex, transparent: true, roughness: 0.6, depthWrite: false });
    const face = new THREE.Mesh(fgeo, fmat); face.renderOrder = 3; skull.add(face);
    this.browCol = hex(c.hair);
    // hair
    if (c.hairStyle === 'swoop') {
      const capG = new THREE.SphereGeometry(R * 1.045, 36, 16, 0, Math.PI * 2, 0, Math.PI * 0.5);
      const hc = mesh(capG, hair); hc.rotation.x = -0.42; hc.position.set(0, 0.0, -0.01); skull.add(hc);
      const back = sph(R * 0.98, hair); back.scale.set(1.04, 0.9, 0.75); back.position.set(0, -0.04, -R * 0.33); skull.add(back);
      const q = [[0.02, 0.84, 0.5, 0.2], [0.17, 0.88, 0.43, 0.185], [0.3, 0.86, 0.3, 0.16], [-0.14, 0.82, 0.46, 0.17], [0.4, 0.78, 0.14, 0.13], [-0.29, 0.76, 0.34, 0.14]];
      for (const [x, y, z, r] of q) { const s = sph(r, hair, {}, 16, 12); s.position.set(x * R * 2, y * R, z * R * 1.9); skull.add(s); }
    } else {
      const dirs = [[0, 1, 0.1], [0.5, 0.86, 0.2], [-0.5, 0.86, 0.2], [0.28, 0.82, 0.62], [-0.28, 0.82, 0.62], [0.85, 0.52, 0.1], [-0.85, 0.52, 0.1], [0.72, 0.62, 0.48], [-0.72, 0.62, 0.48], [0.5, 0.7, -0.5], [-0.5, 0.7, -0.5], [0, 0.78, -0.62], [0.82, 0.25, -0.5], [-0.82, 0.25, -0.5], [0.3, 0.3, -0.92], [-0.3, 0.3, -0.92], [0, 0.55, -0.85], [0.95, 0.2, -0.12], [-0.95, 0.2, -0.12], [0, 0.93, 0.42], [0.6, -0.05, -0.8], [-0.6, -0.05, -0.8], [0, 0.0, -1]];
      dirs.forEach(([x, y, z], i) => { const v = V3(x, y, z).normalize(); const r = 0.15 + 0.03 * ((i * 7) % 3) / 2; const s = sph(r, hair, {}, 14, 10); s.position.copy(v.multiplyScalar(R * 0.97)); skull.add(s); });
    }
    // arms and legs live in world space and are solved every frame
    const limbs = this.limbs = new THREE.Group(); scene.add(limbs);
    const seg = (r, m) => { const x = cyl(r, r, 1, m, {}, 18); limbs.add(x); return x; };
    const ball = (r, m) => { const x = sph(r, m, {}, 18, 12); limbs.add(x); return x; };
    this.arm = {}; this.leg = {};
    for (const s of ['L', 'R']) {
      const sleeve = c.sleeve ? matte(c.sleeve) : top;
      this.arm[s] = { sh: ball(c.armR * 1.12, top), up: seg(c.armR, top), el: ball(c.armR, sleeve), lo: seg(c.armR, sleeve), cuff: seg(c.armR * 1.18, c.collar ? cream : topD), hand: ball(c.handR, skin), thumb: ball(c.handR * 0.45, skin), elbow: V3(), S: V3() };
      this.arm[s].hand.scale.set(1, 0.9, 1);
      this.leg[s] = { up: seg(c.legR, legsM), kn: ball(c.legR, legsM), lo: seg(c.legR * 0.95, legsM), shoe: cap(c.legR * 1.08, 0.17, shoe), sole: null, knee: V3(), H: V3() };
      limbs.add(this.leg[s].shoe);
    }
    this.face = faceDefaults(); this._faceKey = '';
  }
  // p: { hip:V3, yaw, lean:[pitch,twist,roll], stretch, head:[yaw,pitch,roll], headUp, shrug:[L,R], handL:V3, handR:V3, poleL:V3, poleR:V3, footL:V3, footR:V3, footYaw, face }
  update(p) {
    const c = this.c, root = this.root, torso = this.torso;
    root.position.copy(p.hip); root.rotation.y = p.yaw;
    torso.rotation.set(p.lean[0], p.lean[1], p.lean[2], 'YXZ'); const st = p.stretch ?? 1, inv = 1 / Math.sqrt(st); torso.scale.set(inv, st, inv);
    this.head.rotation.set(-p.head[1], p.head[0], p.head[2], 'YXZ'); this.head.position.y = this.neckY + (p.headUp || 0);
    const hs = p.headSquash ?? 1; this.head.scale.set(1 / Math.sqrt(hs), hs, 1 / Math.sqrt(hs));
    root.updateMatrixWorld(true);
    const fwd = V3(Math.sin(p.yaw), 0, Math.cos(p.yaw)), left = V3(Math.cos(p.yaw), 0, -Math.sin(p.yaw));
    for (const s of ['L', 'R']) {
      const sg = s === 'L' ? 1 : -1, A = this.arm[s];
      const shrug = (p.shrug ? p.shrug[s === 'L' ? 0 : 1] : 0);
      A.S.set(sg * (c.bodyR - 0.015), this.neckY - 0.1 + shrug, 0.01); torso.localToWorld(A.S);
      const T = s === 'L' ? p.handL : p.handR; const pole = (s === 'L' ? p.poleL : p.poleR) || V3(0, -1, 0).addScaledVector(left, sg * 0.7).addScaledVector(fwd, -0.45);
      ik2(A.S, T, c.upper, c.lower, pole, A.elbow);
      A.sh.position.copy(A.S); span(A.up, A.S, A.elbow); A.el.position.copy(A.elbow); span(A.lo, A.elbow, T);
      const dir = V3().copy(T).sub(A.elbow).normalize(); const cuffA = V3().copy(T).addScaledVector(dir, -c.handR * 1.35), cuffB = V3().copy(T).addScaledVector(dir, -c.handR * 0.7); span(A.cuff, cuffA, cuffB);
      A.hand.position.copy(T); A.hand.quaternion.copy(A.lo.quaternion);
      const side = V3().crossVectors(dir, V3(0, 1, 0)); if (side.lengthSq() < 1e-4) side.copy(left); side.normalize();
      const tdir = (s === 'L' ? p.thumbL : p.thumbR) || V3(0, 0.75, 0).addScaledVector(left, -sg * 0.5).addScaledVector(dir, 0.25);
      A.thumb.position.copy(T).addScaledVector(tdir.clone().normalize(), c.handR * 0.82);
      // legs
      const Lg = this.leg[s]; Lg.H.set(sg * c.bodyR * 0.52, -0.05, 0.05); root.localToWorld(Lg.H);
      const F = s === 'L' ? p.footL : p.footR; const ankle = V3(F.x, F.y + c.legR * 1.05, F.z);
      const lp = V3(0, 0.5, 0).addScaledVector(fwd, 1).addScaledVector(left, sg * 0.12);
      ik2(Lg.H, ankle, c.thigh, c.shin, lp, Lg.knee);
      span(Lg.up, Lg.H, Lg.knee); Lg.kn.position.copy(Lg.knee); span(Lg.lo, Lg.knee, ankle);
      const fy = p.yaw + (p.footYaw || 0) * sg; Lg.shoe.position.set(F.x + Math.sin(fy) * 0.085, F.y + c.legR * 1.08, F.z + Math.cos(fy) * 0.085); Lg.shoe.rotation.set(Math.PI / 2, 0, -fy, 'YXZ'); Lg.shoe.rotation.set(0, fy, 0); Lg.shoe.rotateX(Math.PI / 2);
    }
    const f = p.face; const k = JSON.stringify(f);
    if (k !== this._faceKey) { this._faceKey = k; drawFace(this.fg, f, { brow: this.browCol }); this.ftex.needsUpdate = true; }
  }
  // world position of a point given in head space (for look targets, sparks)
  headWorld(v = V3(0, this.c.headR * 0.8, 0)) { return this.head.localToWorld(v.clone()); }
}
