// cast.js: the people and the props that move. Home economists are generic frontal paper figures (no likeness):
// a body, a head that nods, lids that blink, a mouth that speaks, two arms cut in two pieces each. Also the red desk
// phone and its handset, the turkey (raw, golden, frozen in its wrap), the question slips and the ring marks.
import * as THREE from 'three';
import { piece, ellipse, circle, rrect, limb, poly, rect } from './paper.js';
import { ST, C, art, lay, pat, add, grp, rng, rgb, shade, mixc, lerp, put } from './kit.js';

const circles = (list) => list.map(([x, y, r]) => circle(x, y, r, 22)).join('');
const ring = (cx, cy, R, r, a0, a1, n) => { const L = []; for (let k = 0; k < n; k++) { const a = lerp(a0, a1, n === 1 ? 0.5 : k / (n - 1)); L.push([cx + R * Math.cos(a), cy + R * Math.sin(a), r]); } return L; };
// six 1981 hairdos: [behind the face, over the forehead]
const HAIR = {
  perm: [circles([...ring(0, -4, 52, 25, Math.PI * 0.86, Math.PI * 2.14, 11), ...ring(0, -10, 30, 26, Math.PI, Math.PI * 2, 5)]), circles(ring(0, -6, 43, 12, Math.PI * 1.2, Math.PI * 1.8, 6))],
  bob: ['M -56 -18 C -62 -84 62 -84 56 -18 L 58 42 Q 44 54 36 32 L -36 32 Q -44 54 -58 42 Z', 'M -45 -10 C -46 -60 46 -60 45 -10 C 30 -24 -30 -24 -45 -10 Z'],
  feather: ['M -50 -10 C -58 -80 58 -80 50 -10 C 72 10 78 42 62 58 C 54 42 48 32 44 22 L -44 22 C -48 32 -54 42 -62 58 C -78 42 -72 10 -50 -10 Z', 'M 0 -55 C -30 -58 -49 -38 -46 -2 C -38 -26 -22 -37 0 -41 C 22 -37 38 -26 46 -2 C 49 -38 30 -58 0 -55 Z'],
  flip: ['M -50 -6 C -58 -82 58 -82 50 -6 L 54 50 C 60 66 76 66 84 54 C 80 80 52 86 40 66 L 36 30 L -36 30 L -40 66 C -52 86 -80 80 -84 54 C -76 66 -60 66 -54 50 Z', 'M -20 -56 C 20 -63 49 -40 46 0 C 36 -24 14 -39 -18 -39 C -30 -37 -40 -24 -45 -2 C -50 -34 -40 -51 -20 -56 Z'],
  curl: [circles([...ring(0, -8, 46, 17, Math.PI * 0.95, Math.PI * 2.05, 11), ...ring(0, -12, 26, 20, Math.PI, Math.PI * 2, 4)]), circles(ring(0, -4, 44, 9, Math.PI * 1.22, Math.PI * 1.78, 7))],
  afro: [circle(0, -16, 78, 60), 'M -43 -14 C -41 -54 41 -54 43 -14 C 30 -33 -30 -33 -43 -14 Z'],
};
const FACE = 'M -43 -8 C -45 -60 45 -60 43 -8 C 43 30 22 56 0 56 C -22 56 -43 30 -43 -8 Z';
function paintHead(g, S) {
  const sk = ST.skin[S.skin], skc = [[238, 196, 160], [222, 172, 130], [156, 106, 76]][S.skin], hs = ST.hair[S.hair], [hb, hf] = HAIR[S.style];
  lay(g, hb, hs, { sh: 0.34 });
  if (S.style === 'perm' || S.style === 'curl' || S.style === 'afro') { g.save(); g.clip(new Path2D(hb)); const r = rng(S.id * 7 + 1); g.strokeStyle = 'rgba(255,236,210,0.16)'; g.lineWidth = 2; for (let k = 0; k < 60; k++) { const x = -90 + r() * 180, y = -100 + r() * 150; g.beginPath(); g.arc(x, y, 5 + r() * 5, r() * 6, r() * 6 + 3.4); g.stroke(); } g.restore(); }
  lay(g, ellipse(-44, 4, 8, 13) + ellipse(44, 4, 8, 13), shade(skc, 0.88), { sh: 0.2, off: 1 });
  lay(g, FACE, sk, { sh: 0.3 });
  g.fillStyle = 'rgba(228,112,104,0.3)'; for (const s of [-1, 1]) { g.beginPath(); g.arc(s * 26, 20, 10.5, 0, 7); g.fill(); }
  for (const s of [-1, 1]) {
    lay(g, ellipse(s * 18, -2, 8.6, 9.6), [250, 247, 238], { sh: 0.22, off: 0.8, core: 0 });
    g.fillStyle = 'rgb(40,30,46)'; g.beginPath(); g.arc(s * 18, -1, 5.2, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,0.95)'; g.beginPath(); g.arc(s * 18 - 1.7, -3, 1.5, 0, 7); g.fill();
    lay(g, s < 0 ? 'M -28 -19 Q -18 -25 -9 -20 L -9 -16.5 Q -18 -21 -28 -15 Z' : 'M 28 -19 Q 18 -25 9 -20 L 9 -16.5 Q 18 -21 28 -15 Z', shade(S.browC || [70, 46, 36], 1), { sh: 0.12, off: 0.6, core: 0 });
  }
  lay(g, 'M -3 2 Q -8 20 -5 22 Q 0 26 6 22 Q 8 18 3 2 Z', shade(skc, 0.92), { sh: 0.2, off: 1, core: 0.2 });
  lay(g, 'M -13 34 Q 0 46 13 34 Q 0 39 -13 34 Z', [152, 54, 66], { sh: 0, core: 0 });
  lay(g, hf, hs, { sh: 0.3, off: 1.6 });
  if (S.glasses) { g.strokeStyle = 'rgb(60,40,52)'; g.lineWidth = 2.6; for (const s of [-1, 1]) { g.beginPath(); g.ellipse(s * 18, -1, 14.5, 13.5, 0, 0, 7); g.stroke(); } g.beginPath(); g.moveTo(-4, -3); g.quadraticCurveTo(0, -6, 4, -3); g.stroke(); }
  if (S.pearls) for (const s of [-1, 1]) lay(g, circle(s * 45, 20, 4.4, 14), [246, 240, 226], { sh: 0.3, off: 0.8, core: 0 });
}
function paintBody(g, S) {
  const skc = [[238, 196, 160], [222, 172, 130], [156, 106, 76]][S.skin], bl = ST.blouse[S.blouse];
  lay(g, 'M -15 -34 L 15 -34 L 17 8 Q 0 20 -17 8 Z', shade(skc, 0.9), { sh: 0 });
  lay(g, 'M -84 42 C -84 14 -50 4 -22 -2 Q 0 16 22 -2 C 50 4 84 14 84 42 L 78 250 L -78 250 Z', bl, { sh: 0.3 });
  g.strokeStyle = 'rgba(0,0,0,0.12)'; g.lineWidth = 1.6; g.beginPath(); g.moveTo(0, 16); g.lineTo(0, 250); g.stroke();
  const col = S.collar || 'v', cc = S.collarC || ST.white;
  if (col === 'v') { lay(g, 'M 0 26 L -34 -4 L -14 -10 Z', cc, { off: 1.2 }); lay(g, 'M 0 26 L 34 -4 L 14 -10 Z', cc, { off: 1.2 }); }
  if (col === 'bow') { lay(g, 'M 0 20 L -36 4 L -34 36 Z', cc, { off: 1.2 }); lay(g, 'M 0 20 L 36 4 L 34 36 Z', cc, { off: 1.2 }); lay(g, 'M -6 14 L 6 14 L 14 62 L 0 56 L -14 62 Z', cc, { off: 1.2 }); lay(g, circle(0, 20, 7, 16), cc, { off: 1 }); }
  if (col === 'round') { lay(g, 'M -26 -4 Q 0 34 26 -4 L 20 -8 Q 0 20 -20 -8 Z', cc, { off: 1.2 }); }
  if (col === 'pearl') { for (let k = 0; k < 9; k++) { const a = Math.PI * (0.12 + 0.76 * k / 8); lay(g, circle(Math.cos(a) * 24, -4 + Math.sin(a) * 26, 3.6, 12), [246, 240, 226], { sh: 0.3, off: 0.8, core: 0 }); } }
  for (const y of [70, 104, 138]) { g.fillStyle = 'rgba(40,24,30,0.5)'; g.beginPath(); g.arc(0, y, 2.6, 0, 7); g.fill(); }
}
const HAND = 'M -11 -8 L 11 -8 C 16 2 20 12 17 22 C 12 32 -10 32 -15 22 C -19 12 -16 0 -11 -8 Z';
/** a seated home economist. pose({ nod, tilt, lid, talk, R: { e, h, r }, L: { e, h, r } }): elbows and hands in the figure's own px */
export function bust(S) {
  const g = new THREE.Group(), R = S.res || 2, skc = [[238, 196, 160], [222, 172, 130], [156, 106, 76]][S.skin];
  add(g, art([-96, -38, 96, 256], (c) => paintBody(c, S), { res: R }), 0, 0, 0, 0);
  const hg = grp(g, 0, -62, 2); add(hg, art([-104, -112, 104, 98], (c) => paintHead(c, S), { res: R }), 0, 0, 0, 0);
  const lid = (f) => art([-32, -16, 32, 12], (c) => { for (const s of [-1, 1]) { const cx = s * 18, y = -12.4 + 20.8 * f;
    c.save(); c.beginPath(); c.rect(cx - 12, -16, 24, y + 16); c.clip(); c.fillStyle = rgb(shade(skc, 0.93)); c.beginPath(); c.ellipse(cx, -2, 9.6, 10.6, 0, 0, 7); c.fill(); c.restore();
    c.strokeStyle = 'rgba(60,36,40,0.9)'; c.lineWidth = 1.8; c.lineCap = 'round'; c.beginPath();
    if (f >= 1) c.ellipse(cx, -2, 9.4, 10.2, 0, 0.25, Math.PI - 0.25); else { const xw = 9.4 * Math.sqrt(Math.max(0, 1 - ((y + 2) / 10.4) ** 2)); c.moveTo(cx - xw, y); c.lineTo(cx + xw, y); } c.stroke(); } }, { res: R, shadow: false });
  const calm = add(hg, lid(0.3), 0, 0, 0, 0.3), shut = add(hg, lid(1), 0, 0, 0, 0.3);
  const talk = add(hg, art([-18, 26, 18, 52], (c) => { c.fillStyle = rgb(skc); c.fillRect(-16, 30, 32, 14); lay(c, 'M-9.5,35.2 Q0,38.6 9.5,35.2 Q8.4,45.4 0,45.4 Q-8.4,45.4 -9.5,35.2 Z', [120, 40, 52], { sh: 0, core: 0 }); c.fillStyle = 'rgb(214,110,110)'; c.beginPath(); c.ellipse(0, 43.2, 4.6, 1.9, 0, 0, 7); c.fill(); }, { res: R, shadow: false }), 0, 0, 0, 0.3);
  const arm = {};
  for (const s of [-1, 1]) { const k = s < 0 ? 'L' : 'R';
    arm[k] = { u: add(g, piece({ d: limb(90, 22, 18), stock: ST.blouse[S.blouse], prot: 1.4 }), 0, 0, 0, 1), f: add(g, piece({ d: limb(100, 17, 13), stock: ST.blouse[S.blouse], prot: 1.2 }), 0, 0, 0, 3),
      h: add(g, piece({ d: HAND, fill: skc, res: 3, core: [252, 236, 220], paint: (c) => { c.fillStyle = 'rgb(244,238,224)'; c.fillRect(-20, -10, 40, 7); c.strokeStyle = 'rgba(150,96,70,0.45)'; c.lineWidth = 1.4; for (const x of [-6, 0, 6]) { c.beginPath(); c.moveTo(x, 18); c.lineTo(x + 0.6, 28); c.stroke(); } } }), 0, 0, 0, 18) }; }
  const between = (m, a, b, L, z) => { const dx = b[0] - a[0], dy = b[1] - a[1]; put(m, a[0], a[1], Math.atan2(-dx, dy), z, 1, Math.hypot(dx, dy) / L); };
  g.pose = (o) => {
    put(hg, (o.tilt || 0) * 26, -62 + (o.nod || 0) * 9, o.tilt || 0, 2);
    const l = o.lid || 0; shut.visible = l > 0.75; calm.visible = l > 0.25 && l <= 0.75; talk.visible = !!o.talk;
    for (const s of [-1, 1]) { const k = s < 0 ? 'L' : 'R', A = o[k] || {}, e = A.e || [s * 90, 118], h = A.h || [s * 54, 162], sh = [s * 68, 32];
      between(arm[k].u, sh, e, 90, 1); between(arm[k].f, e, h, 100, 3); put(arm[k].h, h[0], h[1], A.r === undefined ? Math.atan2(-(h[0] - e[0]), h[1] - e[1]) : A.r, A.z === undefined ? 18 : A.z); }
  };
  g.pose({});
  return g;
}
export const CAST = [
  { id: 1, skin: 0, hair: 0, style: 'perm', blouse: 0, collar: 'bow', collarC: null, browC: [120, 62, 36] },
  { id: 2, skin: 1, hair: 1, style: 'bob', blouse: 1, collar: 'pearl', glasses: true, browC: [40, 32, 36] },
  { id: 3, skin: 0, hair: 2, style: 'feather', blouse: 2, collar: 'v', browC: [150, 120, 80] },
  { id: 4, skin: 1, hair: 3, style: 'flip', blouse: 3, collar: 'v', pearls: true, browC: [70, 44, 32], res: 3 },
  { id: 5, skin: 0, hair: 4, style: 'curl', blouse: 4, collar: 'round', glasses: true, browC: [160, 130, 80] },
  { id: 6, skin: 2, hair: 5, style: 'afro', blouse: 5, collar: 'v', browC: [30, 24, 28] },
];
// a small baked figure on a call (the experts on the tiers, the callers in their windows)
export function mini(seed, { phone = true, res = 2, glow = false } = {}) {
  const r = rng(seed * 53 + 9), sk = r() * 3 | 0, skc = [[238, 196, 160], [222, 172, 130], [156, 106, 76]][sk], hs = ST.hair[r() * 6 | 0], bl = ST.blouse[r() * 6 | 0], st = r() * 4 | 0, side = r() < 0.5 ? -1 : 1;
  return art([-52, -78, 52, 62], (g) => {
    const back = [circle(0, -34, 33, 30), 'M -30 -30 C -34 -74 34 -74 30 -30 L 32 2 L -32 2 Z', circles(ring(0, -32, 24, 13, Math.PI * 0.9, Math.PI * 2.1, 9)), 'M -27 -30 C -30 -70 30 -70 27 -30 Z'][st];
    lay(g, back, hs, { sh: 0.3, off: 1.4 });
    lay(g, 'M -8 -8 L 8 -8 L 9 8 L -9 8 Z', shade(skc, 0.9), { sh: 0 });
    lay(g, 'M -46 30 C -46 10 -26 4 -10 0 Q 0 8 10 0 C 26 4 46 10 46 30 L 44 62 L -44 62 Z', bl, { sh: 0.28, off: 1.4 });
    lay(g, 'M -24 -30 C -25 -60 25 -60 24 -30 C 24 -10 12 6 0 6 C -12 6 -24 -10 -24 -30 Z', ST.skin[sk], { sh: 0.28, off: 1.2 });
    lay(g, ['M -25 -32 C -24 -62 24 -62 25 -32 C 14 -46 -14 -46 -25 -32 Z', 'M -25 -30 C -26 -62 26 -62 25 -30 C 16 -40 -16 -40 -25 -30 Z', circles(ring(0, -30, 23, 7, Math.PI * 1.2, Math.PI * 1.8, 5)), 'M -10 -56 C 14 -60 27 -46 25 -26 C 18 -40 4 -46 -12 -46 C -18 -44 -22 -38 -25 -28 C -28 -44 -22 -54 -10 -56 Z'][st], hs, { sh: 0.25, off: 1 });
    g.fillStyle = 'rgb(40,30,46)'; for (const s of [-1, 1]) { g.beginPath(); g.arc(s * 9.5, -26, 2.7, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(228,112,104,0.3)'; for (const s of [-1, 1]) { g.beginPath(); g.arc(s * 14, -15, 5.5, 0, 7); g.fill(); }
    g.strokeStyle = 'rgb(152,54,66)'; g.lineWidth = 2; g.lineCap = 'round'; g.beginPath(); g.moveTo(-6, -10); g.quadraticCurveTo(0, -5, 6, -10); g.stroke();
    if (phone) { g.save(); g.translate(side * 27, -18); g.rotate(side * 0.16); lay(g, rrect(-6, -24, 12, 48, 6) + circle(0, -22, 8.5, 16) + circle(0, 22, 8.5, 16), ST.red, { sh: 0.3, off: 1.2 }); g.restore();
      g.save(); g.translate(side * 29, -8); lay(g, 'M -9 -8 L 9 -8 Q 13 4 9 12 Q 0 16 -9 12 Q -13 4 -9 -8 Z', skc, { sh: 0.25, off: 1 }); g.restore(); }
  }, { res, glow });
}

// ---- the 1981 desk phone: a red body with a rotary dial; the handset is its own piece
export function phoneBase(res = 2) {
  return art([-58, -66, 58, 6], (g) => {
    lay(g, 'M -50 0 L -40 -44 Q -38 -52 -28 -52 L 28 -52 Q 38 -52 40 -44 L 50 0 Z', ST.red, { sh: 0.34 });
    for (const s of [-1, 1]) lay(g, rrect(s * 34 - 9, -64, 18, 16, 5), ST.redD, { off: 1.2 });
    lay(g, circle(0, -24, 19, 30), [240, 230, 208], { off: 1.2 }); g.fillStyle = rgb(shade(C.red, 0.7)); for (let k = 0; k < 9; k++) { const a = -Math.PI * 0.9 + k * 0.62; g.beginPath(); g.arc(Math.cos(a) * 13, -24 + Math.sin(a) * 13, 2.6, 0, 7); g.fill(); }
    lay(g, circle(0, -24, 6, 16), ST.redD, { off: 0.8, core: 0.2 });
  }, { res });
}
export function handset(res = 2) {   // lies along x, its grip at the origin
  return art([-62, -20, 62, 22], (g) => { lay(g, 'M -56 -6 Q -56 -14 -46 -14 L 46 -14 Q 56 -14 56 -6 L 56 12 Q 56 18 46 18 L 34 18 Q 28 18 26 8 Q 24 0 14 0 L -14 0 Q -24 0 -26 8 Q -28 18 -34 18 L -46 18 Q -56 18 -56 12 Z', ST.red, { sh: 0.34 });
    g.strokeStyle = 'rgba(255,220,210,0.4)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-40, -9); g.lineTo(40, -9); g.stroke(); }, { res });
}
// ring marks: short gold dashes fanning from both sides of a ringing phone
export function ringMarks(r = 60, col = C.gold) {
  return art([-r - 34, -r - 34, r + 34, 10], (g) => { for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { const a = -Math.PI / 2 + s * (0.55 + k * 0.36); g.save(); g.translate(Math.cos(a) * r, Math.sin(a) * r); g.rotate(a + Math.PI / 2); lay(g, 'M -3 0 L 3 0 L 2 -24 L -2 -24 Z', col, { sh: 0.25, off: 1, core: 0 }); g.restore(); } }, { res: 2, shadow: false });
}
export function slip(seed = 1) {
  const r = rng(seed * 17 + 3);
  return art([-28, -34, 28, 34], (g) => { lay(g, poly([[-22 + r() * 3, -28], [22, -29 + r() * 3], [23 - r() * 3, 28], [-23, 29 - r() * 3]]), ST.cream, { sh: 0.34 }); g.font = '900 46px "Playfair Display"'; g.textAlign = 'center'; g.fillStyle = rgb(C.plum); g.fillText('?', 0, 17); }, { res: 2 });
}

// ---- the turkey: seen from its back end, a dome with a drumstick at each side. kind: raw | gold | frozen
export function turkey(kind, res = 2) {
  const body = 'M -122 44 C -140 -14 -92 -78 0 -80 C 92 -78 140 -14 122 44 C 112 58 -112 58 -122 44 Z';
  const leg = (s) => `M ${s * 36} 34 C ${s * 24} -6 ${s * 62} -40 ${s * 100} -68 C ${s * 108} -80 ${s * 124} -92 ${s * 136} -82 C ${s * 150} -80 ${s * 152} -64 ${s * 144} -58 C ${s * 152} -48 ${s * 148} -36 ${s * 136} -36 C ${s * 128} 6 ${s * 112} 50 ${s * 70} 56 C ${s * 50} 56 ${s * 40} 48 ${s * 36} 34 Z`;
  return art([-176, -112, 176, 76], (g) => {
    if (kind === 'frost') { const all = new Path2D(body); all.addPath(new Path2D(leg(-1))); all.addPath(new Path2D(leg(1))); g.clip(all); const r = rng(31); g.fillStyle = 'rgba(244,250,255,0.62)'; g.fillRect(-176, -112, 352, 190); for (let q = 0; q < 700; q++) { g.fillStyle = `rgba(255,255,255,${0.4 + 0.6 * r()})`; g.beginPath(); g.arc(-170 + r() * 340, -108 + r() * 180, 1 + r() * 3.2, 0, 7); g.fill(); } return; }
    const raw = kind !== 'gold', bs = [240, 204, 184], st = raw ? bs : ST.gold;
    lay(g, body, st, { sh: 0.34 });
    g.save(); g.clip(new Path2D(body));
    if (raw) { g.fillStyle = 'rgba(255,238,226,0.55)'; g.beginPath(); g.ellipse(0, -44, 62, 24, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(196,140,128,0.5)'; g.lineWidth = 2.4; g.beginPath(); g.moveTo(0, -80); g.quadraticCurveTo(5, -20, 0, 56); g.stroke();
      const r = rng(5); g.fillStyle = 'rgba(206,150,136,0.35)'; for (let k = 0; k < 70; k++) { g.beginPath(); g.arc(-120 + r() * 240, -70 + r() * 120, 1.3, 0, 7); g.fill(); } }
    else { const gr = g.createRadialGradient(0, -52, 10, 0, 0, 160); gr.addColorStop(0, 'rgba(255,226,150,0.8)'); gr.addColorStop(0.45, 'rgba(226,150,60,0.0)'); gr.addColorStop(1, 'rgba(120,56,20,0.55)'); g.fillStyle = gr; g.fillRect(-176, -112, 352, 190);
      g.strokeStyle = 'rgba(132,66,24,0.34)'; g.lineWidth = 3; g.lineCap = 'round'; for (const x of [-22, 22]) { g.beginPath(); g.moveTo(x * 0.7, -70); g.quadraticCurveTo(x * 1.2, -10, x, 44); g.stroke(); } }
    g.restore();
    for (const s of [-1, 1]) { const p = lay(g, leg(s), raw ? shade(bs, 0.95) : ST.gold, { sh: 0.4, off: 2.6 });
      g.save(); g.clip(p); if (raw) { g.fillStyle = 'rgba(255,238,226,0.5)'; g.beginPath(); g.ellipse(s * 76, -8, 20, 34, s * 0.7, 0, 7); g.fill(); }
      else { const gr = g.createLinearGradient(s * 40, -60, s * 120, 40); gr.addColorStop(0, 'rgba(255,224,150,0.7)'); gr.addColorStop(1, 'rgba(120,56,20,0.5)'); g.fillStyle = gr; g.fillRect(-176, -112, 352, 190); } g.restore();
      if (!raw) { g.save(); g.translate(s * 136, -66); g.rotate(s * 0.9); lay(g, 'M -15 -8 L 15 -8 L 14 14 L 9 6 L 4.5 14 L 0 6 L -4.5 14 L -9 6 L -14 14 Z', ST.white, { off: 1.2 }); g.restore(); } }
    if (kind === 'frozen') {   // the same bird in its shop wrap: a pale film, a net, a blank label, a clip
      const all = new Path2D(body); all.addPath(new Path2D(leg(-1))); all.addPath(new Path2D(leg(1)));
      g.save(); g.clip(all); g.fillStyle = 'rgba(214,232,244,0.36)'; g.fillRect(-176, -112, 352, 190); g.strokeStyle = 'rgba(120,156,180,0.34)'; g.lineWidth = 1.3; for (let q = -380; q < 380; q += 22) { g.beginPath(); g.moveTo(q, -112); g.lineTo(q + 170, 80); g.stroke(); g.beginPath(); g.moveTo(q + 170, -112); g.lineTo(q, 80); g.stroke(); }
      g.strokeStyle = 'rgba(255,255,255,0.7)'; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath(); g.moveTo(-84, -40); g.quadraticCurveTo(-50, -70, -8, -72); g.stroke(); g.restore();
      g.strokeStyle = 'rgba(244,250,255,0.9)'; g.lineWidth = 2; g.stroke(all);
      lay(g, rrect(-46, -14, 92, 46, 6), ST.white, { off: 1.2 }); g.fillStyle = rgb(C.gold, 0.85); g.fillRect(-34, -3, 68, 6); g.fillRect(-26, 11, 52, 6);
      lay(g, rrect(124, -94, 30, 12, 4), ST.steel, { off: 1 }); }
  }, { res });
}
export function cakeStand(res = 2) {
  return art([-190, -30, 190, 96], (g) => { lay(g, 'M -26 0 L 26 0 L 34 70 Q 60 76 70 90 L -70 90 Q -60 76 -34 70 Z', ST.white, { sh: 0.3 }); lay(g, rrect(-176, -22, 352, 26, 10), ST.white, { sh: 0.34 }); g.fillStyle = rgb(C.gold, 0.7); g.fillRect(-166, -6, 332, 3); }, { res });
}
export { rect };
