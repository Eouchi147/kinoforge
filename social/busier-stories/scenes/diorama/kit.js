// kit.js: palette, matte toy materials (with a soft rim), rounded geometry helpers, easing and key tracks, two-bone IK.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export const DEG = Math.PI / 180;
export const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);

// ------------------------------------------------------------------ palette: six colours plus ink and skin
export const PAL = {
  night: 0x2b2a5e, nightDeep: 0x1d1c42,   // 1 indigo (background, trousers, ink)
  wall: 0x7479c9, wallDeep: 0x565aa6,     //   its lighter tint for the walls
  cream: 0xf5e8cc, creamDim: 0xdccdaa,    // 2 cream (trim, paper, fridge)
  coral: 0xe9614a, coralDeep: 0xc4472f,   // 3 coral (hoodie, rug, the red box)
  mustard: 0xf4b73e, mustardDeep: 0xd8962a, // 4 mustard (lamp, accents, cereal)
  teal: 0x2a9d8f, tealDeep: 0x1d7a70,     // 5 teal (cabinets, sweater, plant)
  wood: 0xc98c58, woodDeep: 0xa36c3f,     // 6 wood (floor, table)
  blue: 0x3e4fb8, blueDeep: 0x2c3a94,     //   the blue box (indigo family)
  ink: 0x1f1c3d, skin: 0xf3c6a2, skinDeep: 0xe2a584,
  hairA: 0x2a2440, hairB: 0x8a5632,
};
export const hex = (c) => '#' + new THREE.Color(c).getHexString();

// ------------------------------------------------------------------ materials
const RIM = `float rimF = pow(1.0 - saturate(dot(normalize(normal), normalize(vViewPosition))), 2.6);
  outgoingLight += uRimCol * uRimK * rimF * (0.3 + 0.7 * saturate(normal.y * 0.6 + 0.5));`;
export function matte(color, o = {}) {
  const m = new THREE.MeshStandardMaterial({ color, roughness: o.rough ?? 0.86, metalness: 0, ...(o.extra || {}) });
  const rimCol = new THREE.Color(o.rimCol ?? 0xaab6ff), rimK = o.rim ?? 0.22;
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uRimCol = { value: rimCol }; sh.uniforms.uRimK = { value: rimK };
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uRimCol; uniform float uRimK;')
      .replace('#include <opaque_fragment>', RIM + '\n#include <opaque_fragment>');
  };
  m.customProgramCacheKey = () => 'matte-rim';
  return m;
}
export const glow = (color, k = 1) => { const m = new THREE.MeshBasicMaterial({ color }); m.color.multiplyScalar(k); m.toneMapped = false; return m; };

// ------------------------------------------------------------------ geometry helpers (everything rounded: the toy look)
export function mesh(geom, mat, { cast = true, recv = true } = {}) { const m = new THREE.Mesh(geom, mat); m.castShadow = cast; m.receiveShadow = recv; return m; }
export const rbox = (w, h, d, r, mat, o) => mesh(new RoundedBoxGeometry(w, h, d, 4, Math.min(r, w / 2 - 1e-3, h / 2 - 1e-3, d / 2 - 1e-3)), mat, o);
export const sph = (r, mat, o, ws = 28, hs = 20) => mesh(new THREE.SphereGeometry(r, ws, hs), mat, o);
export const cyl = (rt, rb, h, mat, o, seg = 28) => mesh(new THREE.CylinderGeometry(rt, rb, h, seg), mat, o);
export const cap = (r, len, mat, o) => mesh(new THREE.CapsuleGeometry(r, len, 10, 24), mat, o);
export function at(m, x, y, z, rx = 0, ry = 0, rz = 0) { m.position.set(x, y, z); m.rotation.set(rx, ry, rz); return m; }
// a pill shaped slab (rounded rectangle extruded, bevelled): table tops, rugs, tags
export function slab(w, d, h, r, mat, o, bevel = 0.02) {
  const s = new THREE.Shape(); const x = -w / 2, y = -d / 2; r = Math.min(r, w / 2, d / 2);
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0); s.lineTo(x + w, y + d - r); s.absarc(x + w - r, y + d - r, r, 0, Math.PI / 2);
  s.lineTo(x + r, y + d); s.absarc(x + r, y + d - r, r, Math.PI / 2, Math.PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5);
  const g = new THREE.ExtrudeGeometry(s, { depth: h - 2 * bevel, bevelEnabled: true, bevelThickness: bevel, bevelSize: bevel, bevelSegments: 3, curveSegments: 10 });
  g.rotateX(-Math.PI / 2); g.translate(0, -h / 2 + bevel, 0); return mesh(g, mat, o);
}
export function canvas(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); if (draw) draw(g, w, h); return c; }
export function ctex(c, { srgb = true } = {}) { const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
// soft dark blob laid on a surface: the cheap ambient occlusion under every object
let _blobTex = null;
export function blob(w, d, opacity = 0.34, color = 0x16122e) {
  if (!_blobTex) _blobTex = ctex(canvas(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 4, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.55, 'rgba(255,255,255,0.55)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); }), { srgb: false });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshBasicMaterial({ color, alphaMap: _blobTex, transparent: true, opacity, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }));
  m.rotation.x = -Math.PI / 2; m.renderOrder = 2; return m;
}
// additive glow sprite (lamp bulb, TV, window): cheaper than a bloom pass on the CPU
let _glowTex = null;
export function halo(size, color, opacity = 0.6) {
  if (!_glowTex) _glowTex = ctex(canvas(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.25, 'rgba(255,255,255,0.45)'); r.addColorStop(0.6, 'rgba(255,255,255,0.1)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); }));
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: _glowTex, color, transparent: true, opacity, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }));
  s.scale.set(size, size, 1); s.renderOrder = 5; return s;
}

// ------------------------------------------------------------------ easing and key tracks
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const E = {
  lin: (t) => t,
  io: (t) => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
  io2: (t) => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2,
  o: (t) => 1 - Math.pow(1 - t, 3), o5: (t) => 1 - Math.pow(1 - t, 5),
  i: (t) => t * t * t, i2: (t) => t * t,
  back: (t) => { const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); },
  back2: (t) => { const c = 3.2; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); },
  spring: (t) => 1 - Math.exp(-6.5 * t) * Math.cos(11 * t) * (1 - t) - 0 * t,
  hold: () => 0,
};
// key track: [[time, value, ease of the move INTO this key], ...]; value is a number or an array of numbers
export function key(keys, t) {
  if (t <= keys[0][0]) return keys[0][1];
  const n = keys.length; if (t >= keys[n - 1][0]) return keys[n - 1][1];
  let i = 1; while (keys[i][0] < t) i++;
  const a = keys[i - 1], b = keys[i]; const u = (E[b[2] || 'io'])((t - a[0]) / (b[0] - a[0]));
  if (Array.isArray(a[1])) return a[1].map((v, k) => v + (b[1][k] - v) * u);
  return a[1] + (b[1] - a[1]) * u;
}
// damped kick: 0 before t0, then a decaying wobble that starts at 1 (cos) or at 0 (sin)
export const kick = (t, t0, f = 3, damp = 5, sine = false) => t < t0 ? 0 : Math.exp(-damp * (t - t0)) * (sine ? Math.sin(2 * Math.PI * f * (t - t0)) : Math.cos(2 * Math.PI * f * (t - t0)));
// bump: 0 -> 1 -> 0 around t0 (rise a, fall b)
export const bump = (t, t0, a = 0.08, b = 0.3) => t < t0 - a ? 0 : t < t0 ? sstep(t0 - a, t0, t) : 1 - sstep(t0, t0 + b, t);
export function rng(seed = 1) { let a = seed >>> 0; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export const wob = (t, s = 0) => 0.5 * Math.sin(t * 1.0 + s) + 0.3 * Math.sin(t * 2.3 + s * 1.7 + 1.1) + 0.2 * Math.sin(t * 4.1 + s * 0.3 + 2.2);

// ------------------------------------------------------------------ two-bone IK (toy arms may stretch a little so a hand always reaches its prop)
const _d = V3(), _n = V3(), _p = V3();
export function ik2(S, T, l1, l2, pole, elbow) {
  _d.copy(T).sub(S); let L = Math.max(_d.length(), 1e-4); _n.copy(_d).divideScalar(L);
  const max = (l1 + l2) * 0.995; let s = 1; if (L > max) s = L / max; const a1 = l1 * s, a2 = l2 * s;
  const a = (a1 * a1 - a2 * a2 + L * L) / (2 * L); const h = Math.sqrt(Math.max(0, a1 * a1 - a * a));
  _p.copy(pole).addScaledVector(_n, -pole.dot(_n)); if (_p.lengthSq() < 1e-6) _p.set(0, -1, 0); _p.normalize();
  elbow.copy(S).addScaledVector(_n, a).addScaledVector(_p, h); return s;
}
const _y = V3(0, 1, 0), _q = new THREE.Quaternion(), _v = V3();
// place a unit cylinder (height 1 along y) between two points
export function span(m, a, b) { _v.copy(b).sub(a); const L = Math.max(_v.length(), 1e-4); m.position.copy(a).addScaledVector(_v, 0.5); m.quaternion.setFromUnitVectors(_y, _v.divideScalar(L)); m.scale.y = L; }
